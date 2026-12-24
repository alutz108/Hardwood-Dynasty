import numpy as np,json,gzip
from body import *
from scipy.ndimage import distance_transform_edt,gaussian_filter
from PIL import Image
J={b:head[i] for i,b in enumerate(order)};ix=order.index
def tri(F): return np.array([t for f in F for t in ([f[0],f[1],f[2]],[f[0],f[2],f[3]]) if len(f)==4]+[f for f in F if len(f)==3]).reshape(-1,3)
def normals(P,T,w=None):
    n=np.zeros_like(P);c=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for k in range(3): np.add.at(n,T[:,k],c)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
def clip(P,T,A,f):   # keep f>0, cutting triangles; A: attribute matrix
    P=list(P);A=list(A);f=list(f);out=[];C={}
    def cut(a,b):
        k=(min(a,b),max(a,b))
        if k not in C:
            t=f[a]/(f[a]-f[b]);P.append(P[a]+(P[b]-P[a])*t);A.append(A[a]+(A[b]-A[a])*t);f.append(0.);C[k]=len(P)-1
        return C[k]
    for t in T:
        s=[f[i]>0 for i in t]
        if all(s): out.append(list(t))
        elif any(s):
            k=[i for i in range(3) if s[i]!=s[(i+1)%3] and s[i]!=s[(i+2)%3]][0];a,b,c=t[k],t[(k+1)%3],t[(k+2)%3]
            if s[k]: out.append([a,cut(a,b),cut(a,c)])
            else: x,y=cut(a,b),cut(a,c);out+= [[x,b,c],[x,c,y]]
    P=np.array(P);A=np.array(A);T=np.array(out);u,inv=np.unique(T,return_inverse=True);return P[u],inv.reshape(-1,3),A[u]
def sub(P,Q,A):      # one smooth quad subdivision
    E={};P=list(P);A=list(A);N=[]
    def m(a,b):
        k=(min(a,b),max(a,b))
        if k not in E: P.append((P[a]+P[b])/2);A.append((A[a]+A[b])/2);E[k]=len(P)-1
        return E[k]
    for f in Q:
        P.append(np.mean([P[i] for i in f],0));A.append(np.mean([A[i] for i in f],0));c=len(P)-1;e=[m(f[i],f[(i+1)%4]) for i in range(4)]
        for i in range(4): N.append([f[i],e[i],c,e[i-1]])
    return np.array(P),N,np.array(A)
def smooth(P,F,n,k=.5,lock=None):
    L,_=lap(len(P),[list(f) for f in F])
    for _ in range(n):
        Q=P+(L@P-P)*k
        if lock is not None: Q[lock]=P[lock]
        P=Q
    return P
def rel(F): u,inv=np.unique(np.array(F),return_inverse=True);return u,inv.reshape(-1,len(F[0])).tolist()
out={}
Tg=[[p[0]-1 for p in f] for f in G['helper-tights']]
def fold(w):   # garments follow big bones only
    w=w.copy()
    for a,b in (('LeftLeg','LeftUpLeg'),('RightLeg','RightUpLeg'),('LeftFoot','LeftUpLeg'),('RightFoot','RightUpLeg'),('LeftForeArm','LeftArm'),('RightForeArm','RightArm')): w[:,ix(b)]+=w[:,ix(a)];w[:,ix(a)]=0
    return w
u,Q=rel(Tg);TP=V[u];TW=W[u];TP,Q,TW=sub(TP,Q,TW)
def arms(P):  # signed: >0 body side of the armhole
    r=np.full(len(P),9.)
    for s,n in((1,'LeftArm'),(-1,'RightArm')):
        o=J[n]+np.array([-s*.42,0,0]);d=np.array([s*.86,-.10,0]);d/=np.linalg.norm(d);d2=-((P-o)@d);r=np.minimum(r,np.where((P[:,0]*s>2.75)&(P[:,1]<14.9),-1,d2+1.3*np.maximum(0,15.5-P[:,1])**2))
    return r
nk=np.array([0,18.35,.55])
def neck(P): q=(P-nk)/np.array([1.22,1.62,1.40]);return (np.linalg.norm(q,axis=1)-1)*1.2
# --- jersey
P=smooth(TP.copy(),Q,5,.6);n=normals(P,tri(Q));y=P[:,1]
loose=.13+.17*np.clip((15.6-y)/3,0,1)*np.clip((y-12.1)/1.2,0,1);P=P+n*loose[:,None]
f=np.minimum.reduce([arms(P),neck(P),y-11.35]);A=np.c_[TW,np.minimum(arms(P),neck(P))]
P,T,A=clip(P,tri(Q),A,f);P=smooth(P,T,2,.4,lock=A[:,-1]<.05);out['jersey']=(P,T,A[:,:31],A[:,31:32])
# --- shorts
P=smooth(TP.copy(),Q,6,.6);n=normals(P,tri(Q));y=P[:,1];hem=6.75
for s,a,b in((1,'LeftUpLeg','LeftLeg'),(-1,'RightUpLeg','RightLeg')):
    m=(P[:,0]*s>=0)&(y<11.6);t=np.clip((J[a][1]-P[:,1])/(J[a][1]-J[b][1]),0,1.2)[:,None];c=J[a]+(J[b]-J[a])*t;d=P-c;d[:,1]=0;L=np.linalg.norm(d,axis=1,keepdims=True);d/=np.maximum(L,1e-6)
    inn=np.clip(-d[:,0]*s,0,1);go=(.18+.62*np.clip(t[:,0],0,1))*(1-.72*inn);P[m]+=(d*go[:,None])[m]
m=y>=11.6;P[m]+=n[m]*.31
f=np.minimum(12.25-y,y-hem);f=np.minimum(f,np.where((np.abs(P[:,0])>3.9)&(y>9),-1,9));side=np.abs(P[:,0])
A=np.c_[fold(TW),y-hem,12.25-y];P,T,A=clip(P,tri(Q),A,f);lock=(A[:,31]<.03)|(A[:,32]<.03);P=smooth(P,T,3,.4,lock=lock);out['shorts']=(P,T,A[:,:31]/A[:,:31].sum(1,keepdims=True),A[:,31:33])
# --- skin: body minus what cloth hides
allf=[f for g in G for f in G[g]];lipd=json.load(gzip.open(M+'uv_layers/lips_solid.json.gz'));lipf={int(k) for k in lipd}
BF=G['body'];B=[[p[0]-1 for p in f] for f in BF]
hid=np.zeros(len(V),bool);hid|=(V[:,1]>7.05)&(V[:,1]<12.6)&(np.abs(V[:,0])<3.6)&(W[:,[ix('LeftHand'),ix('RightHand'),ix('LeftForeArm'),ix('RightForeArm'),ix('LeftHandFinger1'),ix('RightHandFinger1'),ix('LThumb'),ix('RThumb'),ix('LeftFingerBase'),ix('RightFingerBase')]].sum(1)<.05)
hid|=(V[:,1]>=12.5)&(V[:,1]<17.9)&(arms(V)>.30)&(neck(V)>.30);hid|=V[:,1]<.95
keep=[i for i,f in enumerate(B) if not all(hid[f])]
key={};pv=[];pu=[];faces=[]
for i in keep:
    q=[]
    for a,b in BF[i]:
        if (a,b) not in key: key[(a,b)]=len(pv);pv.append(a-1);pu.append(UV[b-1])
        q.append(key[(a,b)])
    faces.append(q)
bn=normals(V,tri(B));pv=np.array(pv);out['skin']=(V[pv],tri(faces),W[pv],np.array(pu),bn[pv])
# --- skin paint
S=1024;pos=np.zeros((S,S,3));hit=np.zeros((S,S),bool);lip=np.zeros((S,S))
for i,f in enumerate(BF):
    for t in ([0,1,2],[0,2,3]):
        a=np.array([UV[f[k][1]-1] for k in t])*[S,S];a[:,1]=S-a[:,1];p=V[[f[k][0]-1 for k in t]];lo=np.floor(a.min(0)).astype(int)-1;hi=np.ceil(a.max(0)).astype(int)+1;lo=np.maximum(lo,0);hi=np.minimum(hi,S-1)
        X,Y=np.meshgrid(np.arange(lo[0],hi[0]+1),np.arange(lo[1],hi[1]+1));d=np.linalg.det(np.c_[a[1]-a[0],a[2]-a[0]])
        if abs(d)<1e-9: continue
        u1=((X+.5-a[0,0])*(a[2,1]-a[0,1])-(Y+.5-a[0,1])*(a[2,0]-a[0,0]))/d;v1=((a[1,0]-a[0,0])*(Y+.5-a[0,1])-(a[1,1]-a[0,1])*(X+.5-a[0,0]))/d;m=(u1>=-.02)&(v1>=-.02)&(u1+v1<=1.02)
        q=p[0]+u1[...,None]*(p[1]-p[0])+v1[...,None]*(p[2]-p[0]);pos[Y[m],X[m]]=q[m];hit[Y[m],X[m]]=1
        if i in lipf: lip[Y[m],X[m]]=1
idx=distance_transform_edt(~hit,return_distances=False,return_indices=True);pos=pos[idx[0],idx[1]]
rs=np.random.RandomState(4);x,y,z=pos[...,0],pos[...,1],pos[...,2];C=np.ones((S,S,3))
no=gaussian_filter(rs.randn(S,S),5);no/=no.std();fi=gaussian_filter(rs.randn(S,S),.8);fi/=fi.std();C*=(1+.012*no+.010*fi)[...,None]
sst=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def mix(m,c):
    global C;C=C*(1-m[...,None])+np.array(c)*m[...,None]
head_=y>18.0
eye=np.array([.33,19.55,1.45]);ax_=np.abs(x)
mix(gaussian_filter(lip,1.3)*.62,[.80,.60,.56])
mix(np.exp(-((ax_-.33)**2/.05+(y-19.55)**2/.022))*(z>.9)*.45,[.55,.48,.46])
bx=np.clip((ax_-.10)/.56,0,1);by=19.83+.09*np.sin(bx*2.3)-.05*bx;strand=.9;mix((1-sst(.012,.062,np.abs(y-by)))*(sst(.07,.14,ax_)*(1-sst(.58,.70,ax_)))*(z>.9)*strand*.80,[.10,.075,.065])
hl=np.interp(z,[-1,-.45,.2,.42,.62,.78,.86,1.05,1.3,2],[18.65,18.75,18.95,19.2,19.35,19.35,19.95,20.12,20.30,20.36]);hd=(y-hl)*(y>18.5)
hair=sst(.0,.10,hd)*(.55+.45*sst(.1,.9,hd));mix(hair*(.93+.07*np.clip(fi,-1,1))*head_,[.085,.07,.065])
jaw=(y>17.95)&(y<19.0)&(z>.55);bd=(1-sst(18.42,18.62,y))*sst(.9,1.3,z)+.22*((ax_<.42)&(y>18.90)&(y<19.02)&(z>1.5));bd=np.maximum(bd,.55*(1-sst(18.6,19.35,y))*sst(.42,.6,z)*(1-sst(.9,1.1,z)));mix(np.clip(bd,0,1)*(1-np.clip(gaussian_filter(lip,4)*2,0,1))*jaw*(.42),[.17,.13,.12])
palm=0
Image.fromarray((np.clip(gaussian_filter(C,(.5,.5,0)),0,1)*255).astype(np.uint8)).save('lab/skin.jpg',quality=90)
# --- hair shell
hb=[pv[f].tolist() for f in faces if all(V[pv[f],1]>18.5)];u,Q=rel(hb);HP=V[u];HN=bn[u];HW=W[u];hz=HP[:,2];hh=HP[:,1]-np.interp(hz,[-1,-.45,.2,.42,.62,.78,.86,1.05,1.3,2],[18.65,18.75,18.95,19.2,19.35,19.35,19.95,20.12,20.30,20.36])
hq,Q2,hA=sub(HP,Q,np.c_[HW,HN,hh]);HN=hA[:,31:34];hh=hA[:,34];g=.02+.26*np.clip((hh-.25)/.9,0,1)**.8;ear=(np.abs(hq[:,0])>.78)&(hq[:,1]<19.75);hh=np.where(ear,-1,hh)
P,T,A=clip(hq+HN*g[:,None],tri(Q2),np.c_[hA[:,:31],hh],hh-.22);P=smooth(P,T,2,.5,lock=A[:,31]<.24);out['hair']=(P,T,A[:,:31],A[:,31:32])
# --- eyes
for side in 'lr':
    fs=G[f'helper-{side}-eye'];ps=[];k={};fc=[]
    for f in fs:
        q=[]
        for a,b in f:
            if a not in k:k[a]=len(ps);ps.append(a-1)
            q.append(k[a])
        fc.append(q)
    ps=np.array(ps);c=V[ps].mean(0);out['eye'+side]=(V[ps],tri(fc),W[ps],(V[ps]-c)[:,:2])
# --- socks
sk=[pv[f].tolist() for f in faces if any((V[pv[f],1]>.7)) and all(V[pv[f],1]<3.4)];u,Q=rel(sk);SP=V[u]+bn[u]*.055;P,T,A=clip(SP,tri(Q),np.c_[W[u],SP[:,1]],2.55-SP[:,1]);out['socks']=(P,T,A[:,:31],A[:,31:32])
# --- shoes: lofted
def shoe(s,foot,toe,leg):
    b=gv('body');b=b[(V[b,1]<1.7)&(V[b,0]*s>.8)];F=V[b];lo=F[F[:,1]<.7];a=J[toe]-J[foot];a[1]=0;a/=np.linalg.norm(a);r=np.array([a[2],0,-a[0]]);o=J[foot]*[1,0,1];S0=(lo-o)@a;X=(lo-o)@r;n=26;m=24;L0,L1=S0.min()-.14,S0.max()+.17;ss=np.linspace(0,1,n);PP=[];AA=[];WW=[]
    zs=L0+(L1-L0)*(.5-.5*np.cos(np.pi*ss));hw=[];cx=[];hs=[]
    for zz in zs:
        k=np.abs(S0-np.clip(zz,S0.min()+.25,S0.max()-.35))<.28;xl,xh=X[k].min(),X[k].max();hw.append((xh-xl)/2+.11);cx.append((xh+xl)/2);kk=np.abs((F-o)@a-np.clip(zz,S0.min()+.2,S0.max()-.3))<.25;hs.append(min(F[kk,1].max()+.12,1.62) if zz<.42 else F[kk,1].max()+.15)
    hw,cx,hs=[gaussian_filter(np.array(v),1.3,mode='nearest') for v in(hw,cx,hs)]
    e=(ss*n);rd=np.sqrt(np.clip(1-np.clip(1-(zs-L0)/.55,0,1)**2.2,0,1));rd=np.minimum(rd,np.sqrt(np.clip(1-np.clip(1-(L1-zs)/.85,0,1)**2.0,0,1)));rh=np.clip(.32+.68*np.minimum(1,(L1-zs)/.95)**.6,0,1)
    for i in range(n):
        for j in range(m):
            t=2*np.pi*j/m;c_,s_=np.cos(t),np.sin(t);px=np.sign(c_)*abs(c_)**.62*hw[i]*max(rd[i],.03);H=hs[i]*rh[i];yy=np.interp(s_,[-1,-.75,0,1],[-.0,.0,.36,H]);nar=1-.42*np.clip((yy-.42)/1.1,0,1);tr=.16*np.clip((zs[i]-(L1-.9))/.9,0,1)**2
            PP.append(o+a*zs[i]+r*(cx[i]+px*nar)+np.array([0,yy+tr+.0,0]));AA.append([yy,(zs[i]-L0)/(L1-L0),c_]);w=np.zeros(31);q=np.clip((zs[i]-1.45)/.5,0,1);lw=np.clip((yy-1.15)/.6,0,.45);w[ix(toe)]=q;w[ix(foot)]=(1-q)*(1-lw);w[ix(leg)]=(1-q)*lw;WW.append(w)
    T=[]
    for i in range(n-1):
        for j in range(m): a0,b0,c0,d0=i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j;T+=[[a0,b0,c0],[a0,c0,d0]]
    for i in(0,n-1):
        PP.append(np.mean(PP[i*m:i*m+m],0));AA.append(np.mean(AA[i*m:i*m+m],0));WW.append(WW[i*m]);c=len(PP)-1
        for j in range(m): T.append([c,i*m+(j+1)%m,i*m+j] if i==0 else [c,i*m+j,i*m+(j+1)%m])
    P=np.array(PP);T=np.array(T);N=normals(P,T);
    if ((P-P.mean(0))*N).sum(1).mean()<0: T=T[:,::-1]
    return P,T,np.array(WW),np.array(AA)
out['shoeL']=shoe(1,'LeftFoot','LeftToeBase','LeftLeg');out['shoeR']=shoe(-1,'RightFoot','RightToeBase','RightLeg')
for k,v in out.items(): print(k,len(v[0]),len(v[1]))
print('tris',sum(len(v[1]) for v in out.values()))
blob=b'';man={'bones':[{'n':b,'p':par[i],'h':head[i].round(4).tolist()} for i,b in enumerate(order)],'mesh':{}}
def put(a):
    global blob
    while len(blob)%4: blob+=b'\0'
    o=len(blob);blob+=a.tobytes();return [o,a.size]
for k,v in out.items():
    P,T,Wt=v[0],v[1],v[2];uv=v[3];N=v[4] if len(v)>4 else normals(P,T);si=np.argsort(-Wt,1)[:,:4];sw=np.take_along_axis(Wt,si,1);sw/=np.maximum(sw.sum(1,keepdims=True),1e-9)
    man['mesh'][k]={'pos':put(P.astype('<f4')),'nor':put((N*32767).astype('<i2')),'uv':put(uv.astype('<f4')),'uvn':uv.shape[1],'si':put(si.astype('u1')),'sw':put((sw*65535).round().astype('<u2')),'ix':put(T.astype('<u4' if len(P)>65535 else '<u2'))}
open('lab/body.bin','wb').write(blob);json.dump(man,open('lab/body.json','w'));print(len(blob)//1024,'KB')
