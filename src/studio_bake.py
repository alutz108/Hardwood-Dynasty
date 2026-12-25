import numpy as np,json,base64,sys
from human import *
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import scipy.sparse as sp
rng=np.random.RandomState(3)
unit=lambda v:np.asarray(v,float)/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
sst=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(v,float)-a)/(b-a),0,1))
def tri(F): return np.array([[f[0],f[1],f[2]] for f in F]+[[f[0],f[2],f[3]] for f in F if len(f)==4])
def normals(P,T):
    n=np.zeros_like(P);c=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for k in range(3): np.add.at(n,T[:,k],c)
    return unit(n)
def lapm(n,F):
    F=np.asarray(F);a=F.ravel();b=np.roll(F,-1,1).ravel();A=sp.coo_matrix((np.ones(len(a)*2),(np.r_[a,b],np.r_[b,a])),shape=(n,n)).tocsr();A.data[:]=1
    return sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
def smooth(P,F,n,k=.5,lock=None):
    L=lapm(len(P),F)
    for _ in range(n):
        Q=P+(L@P-P)*k
        if lock is not None: Q[lock]=P[lock]
        P=Q
    return P
def sub(Q,*As):
    """catmull-clark style split; first array is positions and is smoothed"""
    Q=np.asarray(Q);n=len(As[0]);E={};ed=[];qe=np.zeros_like(Q)
    for i,f in enumerate(Q):
        for j in range(4):
            k=(min(f[j],f[(j+1)%4]),max(f[j],f[(j+1)%4]))
            if k not in E: E[k]=n+len(ed);ed.append(k)
            qe[i,j]=E[k]
    ed=np.array(ed);fc=n+len(ed)+np.arange(len(Q));N=np.concatenate([np.stack([Q[:,j],qe[:,j],fc,qe[:,j-1]],1) for j in range(4)])
    out=[]
    for A in As: out.append(np.concatenate([A,A[ed].mean(1),A[Q].mean(1)]))
    return (N,*out)
def ccsmooth(P,Q,n0,bd=None):
    """one gentle pass so the split faces turn round"""
    L=lapm(len(P),Q);R=P+(L@P-P)*.5
    if bd is not None: R[bd]=P[bd]
    return R
def clip(P,T,A,f):
    P=list(P);A=list(A);f=list(f);out=[];C={}
    def cut(a,b):
        k=(min(a,b),max(a,b))
        if k not in C: t=f[a]/(f[a]-f[b]);P.append(P[a]+(P[b]-P[a])*t);A.append(A[a]+(A[b]-A[a])*t);f.append(0.);C[k]=len(P)-1
        return C[k]
    for t in T:
        s=[f[i]>0 for i in t]
        if all(s): out.append(list(t))
        elif any(s):
            k=[i for i in range(3) if s[i]!=s[(i+1)%3] and s[i]!=s[(i+2)%3]][0];a,b,c=t[k],t[(k+1)%3],t[(k+2)%3]
            if s[k]: out.append([a,cut(a,b),cut(a,c)])
            else: x,y=cut(a,b),cut(a,c);out+=[[x,b,c],[x,c,y]]
    P=np.array(P);A=np.array(A);T=np.array(out);u,inv=np.unique(T,return_inverse=True);return P[u],inv.reshape(-1,3),A[u]
def rel(F): u,inv=np.unique(np.asarray(F),return_inverse=True);return u,inv.reshape(-1,np.asarray(F).shape[1])
def frame(a,b): a=unit(a);b=unit(np.asarray(b,float)-a*np.dot(a,b));return np.stack([a,b,np.cross(a,b)],1)
bx=BN.index
def bonesW(V,G_):
    """bone matrices from world rotations (missing ones follow the parent)"""
    J={b:jp(V,rig[b]['head']) for b in BN};T={};Gw={}
    def get(b):
        if b in T: return T[b]
        p=rig[b]['parent']
        if p: get(p);g=G_.get(b,Gw[p]);x=T[p]@np.r_[J[b],1]
        else: g=G_.get(b,np.eye(3));x=np.r_[J[b],1]
        M=np.eye(4);M[:3,:3]=g;M[:3,3]=x[:3]-g@J[b];T[b]=M;Gw[b]=g;return M
    return np.stack([get(b) for b in BN]),J
def skin(P,Wt,X): return np.einsum('vij,vj->vi',np.einsum('vb,bij->vij',Wt,X),np.c_[P,np.ones(len(P))])[:,:3]
FW=np.array([0,0,1.]);UP=np.array([0,1.,0])
def armpose(V,L,R,lean=0,twist=0):
    """each arm: upper dir, forearm dir, hand forward, back-of-hand normal, finger curl"""
    J={b:jp(V,rig[b]['head']) for b in BN};G_={};B=rot([1,0,0],lean)@rot([0,1,0],twist)
    for b in('LowerBack','Spine','Spine1'): G_[b]=rot([1,0,0],lean*.6)@rot([0,1,0],twist)
    G_['Neck']=rot([1,0,0],lean*.3);G_['Neck1']=G_['Head']=np.eye(3)
    for S,s,a in(('Left',1,L),('Right',-1,R)):
        m=np.array([s,1,1]);u0=J[S+'ForeArm']-J[S+'Arm'];f0=J[S+'Hand']-J[S+'ForeArm'];h0=J[S+'FingerBase']-J[S+'Hand'];pl=np.cross(u0,f0);pl=unit(pl)
        u=unit(np.array(a[0])*m);f=unit(np.array(a[1])*m);hn=np.cross(u,f)
        G_[S+'Shoulder']=G_['Spine1']@rot([0,0,1],s*-.05)
        G_[S+'Arm']=frame(u,hn)@frame(u0,pl).T;G_[S+'ForeArm']=frame(f,hn)@frame(f0,pl).T
        # the back of the hand in the rest pose
        v=gv('body');k=v[W[v][:,[bx(S+'Hand'),bx(S+'FingerBase')]].sum(1)>.55];c=V[k]-V[k].mean(0);_,_,vt=np.linalg.svd(c,full_matrices=False);bn_=vt[2];bn_=bn_*np.sign(bn_[1]*1. if abs(bn_[1])>.2 else -bn_[0]*s)
        hd=frame(np.array(a[2])*m,np.array(a[3])*m)@frame(h0,bn_).T;G_[S+'Hand']=hd;fa=G_[S+'ForeArm']
        ax=unit(np.cross(np.array(a[2])*m,np.array(a[3])*m));
        G_[S+'FingerBase']=rot(ax,-a[4]*.5)@hd;G_[S+'HandFinger1']=rot(ax,-a[4]*1.3)@hd;G_[S[0]+'Thumb']=rot(ax,-a[4]*.3)@hd
        # roll the forearm part of the way toward the hand
    return G_
def bvh(P,T): return BVHTree.FromPolygons([Vector(p) for p in P],[tuple(int(i) for i in t) for t in T])
def front(B,x,y,z0=6):
    h=B.ray_cast(Vector((float(x),float(y),z0)),Vector((0,0,-1)));return h[0].z if h[0] is not None else None
EXU=['mouth-open','smile','pucker','blink','brow']
def morphs(sex):
    E=EX;D={}
    D['open']=.62*tgt(E+'mouth-open')
    D['wide']=.55*tgt(E+'mouth-corner-puller')+.30*tgt(E+'mouth-retraction')
    D['o']=.55*tgt(E+'mouth-pursing')+.35*tgt(E+'mouth-protusion')
    D['blink']=tgt(E+'eye-left-closure')+tgt(E+'eye-right-closure')
    D['brow']=.7*(tgt(E+'eyebrows-left-up')+tgt(E+'eyebrows-right-up'))
    return [D[k] for k in('open','wide','o','blink','brow')]
lipu=np.array(__import__('PIL.Image',fromlist=['x']).open(M+'textures/mpfb_lips.jpg')).astype(float)/255
earu=np.array(__import__('PIL.Image',fromlist=['x']).open(M+'textures/mpfb_ears.jpg')).astype(float)/255
def uvsample(im,uv): h,w=im.shape;return im[np.clip(((1-uv[:,1])*h).astype(int),0,h-1),np.clip((uv[:,0]*w).astype(int),0,w-1)]
vuv=np.zeros((len(V0),2))
for f in G['body']:
    for a,b in f: vuv[a]=UV[b]
LIP=uvsample(lipu,vuv);EAR=uvsample(earu,vuv)
def build(P,name):
    V=shape(P)+P.get('wake',.45)*(tgt(EX+'eye-left-opened-up')+tgt(EX+'eye-right-opened-up'))+.16*tgt(EX+'mouth-corner-puller');MO=morphs(P['sex']);parts=[];J={b:jp(V,rig[b]['head']) for b in BN};fem=P['sex']=='female'
    ec=[V[gv(f'helper-{s}-eye')].mean(0) for s in 'lr'];er=np.ptp(V[gv('helper-l-eye')][:,0])/2;eye=(ec[0]+ec[1])/2;top=V[gv('body')][:,1].max();hh=top-eye[1]
    A_=armpose(V,*P['A'],lean=P.get('lean',.05));B_=armpose(V,*P['B'],lean=P.get('lean',.05)+.02)
    XA,_=bonesW(V,A_);XB,_=bonesW(V,B_)
    hw=np.zeros(len(BN));hw[bx('Head')]=1;hw[bx('Neck1')]=.62;hw[bx('Neck')]=.22
    def add(part,Pr,Tr,Wt,mo=None,col=None,rest=None,Nr=None):
        """rest geometry in, posed vertices with deltas out"""
        a=skin(Pr,Wt,XA);b=skin(Pr,Wt,XB);n=normals(a,Tr) if Nr is None else unit(skin(Nr,Wt,XA)-skin(Nr*0,Wt,XA));m=np.zeros((5,len(Pr),3)) if mo is None else mo
        parts.append(dict(part=part,p=a,n=n,g=b-a,t=Tr,w=(Wt@hw),m=m,r=Pr if rest is None else rest,c=np.ones((len(Pr),3)) if col is None else col));return a
    # ---- head, neck and hands
    BF=np.array([[p[0] for p in f] for f in G['body'] if len(f)==4]);yn=J['Neck'][1]
    hands=[bx(S+b) for S in('Left','Right') for b in('Hand','FingerBase','HandFinger1')]+[bx('LThumb'),bx('RThumb')]
    ish=W[:,hands].sum(1)>.30;fc=BF[(V[BF][:,:,1].min(1)>yn-(1.5 if fem else .55))&(np.abs(V[BF][:,:,0]).max(1)<1.9)]
    u,Q=rel(fc);Pp=V[u];Wt=W[u];mm=[d[u] for d in MO];at=np.c_[LIP[u],EAR[u],vuv[u]];n0=len(Pp)
    Q2,Pp,Wt,at,*mm=sub(Q,Pp,Wt,at,*mm);Pp=Pp+(lapm(len(Pp),Q2)@Pp-Pp)*.35;Wt=Wt/Wt.sum(1,keepdims=True)
    add(0,Pp,tri(Q2),Wt,np.stack(mm),np.c_[at[:,:2],np.zeros(len(Pp))]);HB=bvh(Pp,tri(Q2));face=(Pp,tri(Q2))
    fc=BF[ish[BF].all(1)];u,Q=rel(fc);add(1,V[u],tri(Q),W[u]/W[u].sum(1,keepdims=True))
    # ---- teeth, tongue, lashes, eyes
    for g_,pt in(('helper-upper-teeth',2),('helper-lower-teeth',2),('helper-tongue',3),('helper-l-eyelashes-2',4),('helper-r-eyelashes-2',4)):
        u,Q=rel([[p[0] for p in f] for f in G[g_] if len(f)==4]);w=np.zeros((len(u),len(BN)));w[:,bx('Head')]=1;add(pt,V[u],tri(Q),w,np.stack([d[u] for d in MO]))
    n=22;th=np.linspace(0,np.pi,n+1);ph=np.linspace(0,2*np.pi,n*2,endpoint=False);S_=np.array([[np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)] for a in th for b in ph]);T_=[]
    for i in range(n):
        for j in range(2*n): a,b=i*2*n+j,i*2*n+(j+1)%(2*n);T_+=[[a,a+2*n,b+2*n],[a,b+2*n,b]]
    for c in ec: w=np.zeros((len(S_),len(BN)));w[:,bx('Head')]=1;add(5,S_*er*1.0+c,np.array(T_),w,None,None,rest=S_)
    # ---- clothes, cut in the rest pose
    TF=np.array([[p[0] for p in f] for f in G['helper-tights'] if len(f)==4]);TF=TF[V[TF][:,:,1].min(1)>-1.2];u,Q=rel(TF);TP=V[u];TW=W[u]
    Q,TP,TW=sub(Q,TP,TW);TP=smooth(TP,Q,5 if not fem else 3,.5);nr=normals(TP,tri(Q));sh=J['LeftArm'];
    # shoulders are padded and squared, the waist is taken in, sleeves hang loose
    pad=np.exp(-((np.abs(TP[:,0])-abs(sh[0])*1.02)**2/.30+(TP[:,1]-sh[1]-.30)**2/.22+(TP[:,2]-sh[2])**2/.8))
    y=TP[:,1];ars=TW[:,[bx(S+b) for S in('Left','Right') for b in('Arm','ForeArm','Hand')]].sum(1)
    base=TP+nr*((.115 if not fem else .085)+-.005*ars)[:,None];base[:,1]+=pad*(.20 if not fem else .13);base[:,0]+=np.sign(base[:,0])*pad*(.17 if not fem else .08)
    base=smooth(base,Q,3,.5);Q3,JP,JW=Q,base,TW.copy();JP=smooth(JP,Q3,1,.5);JW/=JW.sum(1,keepdims=True)
    # wrinkles where the arm bends and along the side
    nj=normals(JP,tri(Q3));el=np.minimum(np.linalg.norm(JP-J['LeftForeArm'],axis=1),np.linalg.norm(JP-J['RightForeArm'],axis=1));k=np.exp(-(el/.85)**2);ph_=JP[:,1]*9+JP[:,0]*4+np.sin(JP[:,2]*5)*1.3
    JP+=nj*(np.sin(ph_)*.035*k+.012*np.sin(JP[:,1]*5.5+np.abs(JP[:,0])*7)*np.exp(-((np.abs(JP[:,0])-1.35)/.5)**2)*(ars[:0].sum()==0))[:,None]
    wr=J['LeftHand'];lx=np.linalg.norm(J['LeftHand']-J['LeftForeArm'])
    def alongarm(Pv): return np.maximum(((Pv*[1,1,1]-J['LeftForeArm'])@unit(J['LeftHand']-J['LeftForeArm'])),((Pv-J['RightForeArm'])@unit(J['RightHand']-J['RightForeArm'])))*np.where(np.abs(Pv[:,0])>abs(J['LeftForeArm'][0])*.8,1,0)
    ny=J['Neck'][1]*.62+J['Neck1'][1]*.38;nz=J['Neck'][2]*.5+J['Neck1'][2]*.5
    B0=bvh(JP,tri(Q3));yb=P.get('btn',2.75);ytop=sh[1]+.62;nkx=.56 if not fem else .60
    vx=lambda yy:np.interp(yy,[yb,yb+1.1,ytop-.7,ytop+.5],[.0,.27,nkx-.06,nkx+.02])   # half width of the V
    fz=nj[:,2]
    fV=np.where((JP[:,2]>nz-.05)&(np.abs(JP[:,0])<1.5),np.abs(JP[:,0])-vx(JP[:,1])-np.where(JP[:,1]<yb,-9,0),9)
    neckc=np.linalg.norm((JP-np.array([0,ny+.05,nz+.05]))/np.array([.80,.62,.80]),axis=1)-1
    fJ=np.minimum.reduce([np.where(JP[:,1]>yb,fV,9),np.where(JP[:,1]>sh[1]-.4,neckc*.8,9),(lx*.94-alongarm(JP))])
    jP,jT,jA=clip(JP,tri(Q3),np.c_[JW,JP],fJ);jW=jA[:,:len(BN)];jW/=jW.sum(1,keepdims=True);add(6,jP,jT,jW)
    lx2=lx*1.035
    # shirt: the chest that shows, and cuffs
    sP=smooth(TP+nr*(.045+.02*ars)[:,None],Q,1);Q4,sP,sW=Q,sP,TW.copy();sW/=sW.sum(1,keepdims=True);al=alongarm(sP);cuff=(np.abs(sP[:,0])>abs(J['LeftForeArm'][0]))
    chest=np.minimum.reduce([1.35-np.abs(sP[:,0]),sP[:,1]-yb+.4,sP[:,2]-nz+.25,(np.linalg.norm((sP-np.array([0,ny+(.05 if not fem else -.15),nz+.05]))/np.array([.62,.62,.62] if not fem else [.70,1.75,1.3]),axis=1)-1)])
    f=np.where(cuff,np.minimum(al-lx*.80,lx2-al),chest);sP,sT,sA=clip(sP+normals(sP,tri(Q4))*np.where(cuff,.055,0)[:,None],tri(Q4),sW,f);add(7,sP,sT,sA/sA.sum(1,keepdims=True))
    bod=np.zeros(len(BN));
    kd=cKDTree(JP)
    def drape(X_): d,i=kd.query(X_,k=4);w=1/np.maximum(d,1e-4);w/=w.sum(1,keepdims=True);return np.einsum('ik,ikb->ib',w,JW[i])
    def sheet(fn,ns,nt,off,part,B,puff=.0,seam=0,thick=.035,mirror=True,zf=None):
        """a flat pattern piece laid over the chest from in front"""
        for sg in((1,-1) if mirror else(1,)):
            s=np.linspace(0,1,ns);t=np.linspace(0,1,nt);X=np.zeros((ns,nt,3))
            for i,a in enumerate(s):
                for j,b in enumerate(t):
                    x_,y_=fn(a,b);z=front(B,x_,y_)
                    X[i,j]=[x_*sg,y_,(z if z is not None else np.nan)]
            for i in range(ns):
                q=X[i,:,2];
                if np.isnan(q).all(): X[i,:,2]=X[i-1,:,2] if i else nz+.6
                elif np.isnan(q).any(): g_=~np.isnan(q);X[i,:,2]=np.interp(np.arange(nt),np.arange(nt)[g_],q[g_])
            X[:,:,2]=gaussian_filter(X[:,:,2],(1.2,1.0));bulge=np.sin(np.pi*np.clip(t,0,1))**.6
            X[:,:,2]+=off+puff*bulge[None]*np.ones((ns,1));Pv=X.reshape(-1,3);q=[]
            for i in range(ns-1):
                for j in range(nt-1): a=i*nt+j;q.append([a,a+1,a+nt+1,a+nt] if sg>0 else [a,a+nt,a+nt+1,a+1])
            # give it an edge
            q=np.array(q);n_=len(Pv);Bk=Pv.copy();Bk[:,2]-=thick+.03;ring=[i*nt for i in range(ns)]+[(ns-1)*nt+j for j in range(1,nt)]+[i*nt+nt-1 for i in range(ns-2,-1,-1)]+[j for j in range(nt-2,0,-1)]
            Pv=np.r_[Pv,Pv[ring],Bk[ring]];m=len(ring);e=[[n_+i,n_+(i+1)%m,n_+m+(i+1)%m,n_+m+i] for i in range(m)]
            if sg<0: e=[f_[::-1] for f_ in e]
            Tq=tri(np.r_[q,np.array(e)]);
            if normals(Pv,Tq)[:n_,2].mean()<0: Tq=Tq[:,::-1]
            tt=np.r_[np.tile(t,ns),np.ones(2*m)];ss_=np.r_[np.repeat(s,nt),np.ones(2*m)];cc=np.zeros((len(Pv),3));cc[:,0]=np.where(tt>.93,1,0)*seam;add(part,Pv,Tq,drape(Pv),col=cc)
    # lapels
    wl=P.get('lapel',.66);yk=ytop-.92
    def lap(a,b):
        yy=yb+.02+(ytop-.22-yb)*a;w=np.interp(yy,[yb,yb+.7,yk-.10,yk-.02,yk+.03,yk+.30,ytop],[.10,wl*.66,wl*1.02,wl*.98,wl*.60,wl*.80,wl*.62]);x=vx(yy)-.035+b*w;return x,yy+b*w*np.interp(yy,[yb,yk-.02,yk+.03,ytop],[.05,.22,.10,-.18])
    sheet(lap,90,15,.080,8,B0,puff=.055,seam=1)
    if fem: pass
    else:
        # collar points and tie sit on the shirt
        Bs=bvh(np.r_[sP,V],np.r_[sT,tri(BF)+len(sP)]);yc=ny-.16
        def cz(a,b): # collar leaf
            x=.05+a*.56;y_=yc-.06+.26*a+(b-1)*np.interp(a,[0,.45,1],[.13,.40,.26]);return x+b*0-(1-b)*np.interp(a,[0,.45,1],[-.12,.04,.0]),y_
        sheet(cz,16,7,.13,9,Bs,puff=.02)
        yk2=yc-.10
        sheet(lambda a,b:((b-.5)*np.interp(a,[0,.12,.8,1],[.30,.34,.235,.20]),yk2+.10-a*.34),12,9,.15,10,Bs,puff=.12,mirror=False)
        sheet(lambda a,b:((b-.5)*np.interp(a,[0,.1,1],[.17,.27,.52]),yk2-.20-a*(yk2-yb+.2)),40,9,.085,10,Bs,puff=.05,mirror=False)
    if not fem:
        # stand of the collar around the neck, and the jacket collar behind it
        for part,r0,r1,y0,y1,sp_ in((9,.0,.05,-.16,.17,1.0),(8,.13,.10,-.30,-.02,.74)):
            s=np.linspace(-1,1,61)*np.pi*sp_;t=np.linspace(0,1,6);X=[]
            nb=V[gv('body')];
            for a in s:
                d=np.array([np.sin(a),0,-np.cos(a)])
                for b in t:
                    yy=ny+y0+(y1-y0)*b+ .13*(-np.cos(a)*-1)*0+.12*np.cos(a)*(1 if part==9 else 1.1);o=np.array([0,yy,nz+.02]);h=HB.ray_cast(Vector(o),Vector(d));r=(h[0]-Vector(o)).length if h[0] is not None else .55;r=min(r,.78)
                    X.append(o+d*(r+.045+r0+(r1-r0)*b))
            X=np.array(X).reshape(61,6,3);X=np.stack([gaussian_filter(X[:,:,k],(2,.8),mode='nearest') for k in range(3)],-1).reshape(-1,3);q=[[i*6+j,i*6+j+1,(i+1)*6+j+1,(i+1)*6+j] for i in range(60) for j in range(5)];Tq=tri(q);
            if ((X-X.mean(0))*normals(X,Tq)).sum(1).mean()<0: Tq=Tq[:,::-1]
            w=np.zeros((len(X),len(BN)));w[:,bx('Neck')]=.75;w[:,bx('Spine1')]=.25;add(part,X,Tq,w)
    # ---- hair
    hl=P['hair'];Pp,Tf=face;nn=normals(Pp,Tf);th=np.arctan2(np.abs(Pp[:,0]),Pp[:,2]-(eye[2]-.75));yy=(Pp[:,1]-eye[1])/hh
    line=np.interp(th,np.radians([0,28,48,62,74,84,97,112,135,180]),hl['line']);earm=np.maximum(at[:,1],0)
    f=(yy-line)*hh;f=np.where(earm>.25,-.05,f);f=np.minimum(f,np.where(Pp[:,1]<J['Neck1'][1],-1,9))
    k=np.isfinite(f);L=lapm(len(Pp),Q2)
    Hp,Ht,Ha=clip(Pp,Tf,np.c_[nn,f,Pp],f+.0)
    hn=unit(Ha[:,:3]);hf=np.clip(Ha[:,3],0,9);
    H=hl['h'](Hp,hf,eye,hh,top)      # length of the hair at each point
    if hl.get('beard'):
        pass
    w=np.zeros((len(Hp),len(BN)));w[:,bx('Head')]=1;wn=np.array([W[u_] for u_ in [0]]);
    cmb=hl['comb'](Hp,eye,hh)
    a=add(11,Hp,Ht,w,None,np.c_[H,np.clip(hf*4,0,1),np.zeros(len(Hp))],Nr=hn);parts[-1]['m'][0]=cmb
    if fem:
        # long hair: one sculpted mass that frames the face and rests on the shoulders
        cy=eye[1]+.30*hh;cz=eye[2]-.98;ns,nt=74,120;cut=J['Neck1'][1]-.62;TH=np.linspace(-np.pi,np.pi,nt+1)
        def ray(o,d):
            h=HB.ray_cast(Vector(o),Vector(d),4);return (h[0]-Vector(o)).length if h[0] is not None else np.nan
        def surf(k):
            X=np.zeros((ns,nt+1,3));Y=np.zeros((ns,nt+1));sA=np.linspace(0,1,ns)
            for i,a_ in enumerate(sA):
                e_=max(0,1-a_/.36)*np.pi/2
                for j,t_ in enumerate(TH):
                    d=np.array([np.sin(t_)*np.cos(e_),np.sin(e_),np.cos(t_)*np.cos(e_)]);yl=cy if a_<.36 else cy-(cy-cut-.10*np.cos(t_))*(a_-.36)/.64
                    q=ray([0,yl,cz],d);Y[i,j]=q if np.isfinite(q) else .8;X[i,j]=d;X[i,j,1]=np.sin(e_)
            Y=gaussian_filter(np.concatenate([Y[:,:-1]]*3,1),(1.6,2.2),mode='nearest')[:,nt:2*nt+1]
            for i,a_ in enumerate(sA):
                e_=max(0,1-a_/.36)*np.pi/2;q=np.clip((a_-.36)/.64,0,1);
                for j,t_ in enumerate(TH):
                    s_=abs(np.sin(t_));full=.90-.02*np.cos(t_*2);R=Y[i,j]
                    if a_>=.36: R=max(R*(1-sst(.15,.55,q)),0)+sst(.15,.55,q)*(full+.10*np.sin(np.pi*q)*s_);R=max(R,Y[i,j]) if q<.75 else R
                    th=.11+.07*sst(0,.36,a_)+.05*np.sin(np.pi*q)-.10*sst(.82,1,q)
                    if a_<.36: th-=.05*np.exp(-((np.sin(t_)*np.cos(e_)*R-.26)/.05)**2)*(np.cos(t_)>-.2)
                    th+=.016*np.sin(t_*23+q*3)+.010*np.sin(t_*41-q*5)
                    yl=cy if a_<.36 else cy-(cy-cut-.10*np.cos(t_))*(a_-.36)/.64
                    d=np.array([np.sin(t_)*np.cos(e_),np.sin(e_),np.cos(t_)*np.cos(e_)]);X[i,j]=np.array([0,yl,cz])+d*(R+th*k)
            return X.reshape(-1,3)
        qd=np.array([[i*(nt+1)+j,i*(nt+1)+j+1,(i+1)*(nt+1)+j+1,(i+1)*(nt+1)+j] for i in range(ns-1) for j in range(nt)])
        for k_,k in enumerate((1.,.25)):
            X=surf(k);t_=np.abs(np.arctan2(X[:,0],X[:,2]-cz));yy=(X[:,1]-eye[1])/hh;ln=np.interp(np.degrees(t_)+np.where(X[:,0]>.26,0,-6),[0,18,34,48,62,72,180],[.92,.88,.70,.42,.12,-9,-9])
            f=np.maximum((yy-ln)*hh*.8,(t_-np.radians(np.interp(yy,[-2.4,-1.4,-.6,.2,.6],[54,58,66,64,50])))*.85);f=np.where(X[:,1]>cy+.9*hh,9,f)
            hq,ht,hA=clip(X,tri(qd),np.zeros((len(X),1)),f)
            if ((hq-hq.mean(0))*normals(hq,ht)).sum(1).mean()<0: ht=ht[:,::-1]
            if k_: ht=ht[:,::-1]
            w=np.zeros((len(hq),len(BN)));kk=.55+.45*sst(cut,cut+1.0,hq[:,1]);w[:,bx('Head')]=kk;w[:,bx('Neck')]=1-kk;add(12,hq,ht,w)
    # ---- glasses
    if P.get('glasses'):
        for sg,c in((1,ec[0]),(-1,ec[1])):
            m=44;t=np.linspace(0,2*np.pi,m,endpoint=False);X=[];rr=[(-.022,-.02),(.022,-.02),(.022,.02),(-.022,.02)]
            for a in t:
                sx,sy=np.sign(np.cos(a))*abs(np.cos(a))**.72,np.sign(np.sin(a))*abs(np.sin(a))**.72
                for r_,z_ in rr: X.append(c+[sx*(.30+r_)+sg*.02,sy*(.215+r_)-.02,er+.20+z_-.10*max(0,sx*sg)**2])
            q=[[i*4+j,((i+1)%m)*4+j,((i+1)%m)*4+(j+1)%4,i*4+(j+1)%4] for i in range(m) for j in range(4)];X=np.array(X);w=np.zeros((len(X),len(BN)));w[:,bx('Head')]=1;Tq=tri(q);add(13,X,Tq,w)
        def bar(a,b,r=.02):
            a,b=np.array(a),np.array(b);d=unit(b-a);p=unit(np.cross(d,[0,1,.01]));q=np.cross(d,p);X=np.array([a+p*r*x+q*r*y for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]+[b+p*r*x+q*r*y for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]);w=np.zeros((8,len(BN)));w[:,bx('Head')]=1;add(13,X,tri([[i,(i+1)%4,4+(i+1)%4,4+i] for i in range(4)]),w)
        z=ec[0][2]+er+.20;bar([-.02-ec[0][0]*.0-(ec[0][0]-.30),ec[0][1]+.05,z],[ec[0][0]-.28,ec[0][1]+.05,z])
        for sg in(1,-1): bar([sg*(ec[0][0]+.34),ec[0][1]+.06,z-.10],[sg*(ec[0][0]+.44),ec[0][1]+.03,ec[0][2]-1.0])
    xf=lambda b,p:(XA[bx(b)]@np.r_[p,1])[:3];return dict(name=name,parts=parts,eye=eye,er=er,ec=[xf('Head',c) for c in ec],neck=xf('Neck1',J['Neck1']),head=xf('Head',J['Head']),top=top,V=V,hh=hh,sh=sh)
D2=('head/','cheek/')
def T_(**k): return k
rest=((.22,-.90,.38),(-.62,-.20,.76),(-.86,-.06,.50),(.05,1,.25),.75)
open_=((.36,-.74,.56),(-.10,.42,.90),(.10,.50,.86),(-.45,-.30,.60),.25)
def short(top_,side,fr=1):
    def h(P,f,eye,hh,top):
        y=(P[:,1]-eye[1])/hh;return (side+(top_-side)*sst(.45,.80,y))*sst(0,.10,f)*(1+.25*sst(.2,.8,(P[:,2]-eye[2]+.9))*fr)
    return h
def part_(sgn):
    def c(P,eye,hh):
        y=(P[:,1]-eye[1])/hh;x=P[:,0]*sgn;d=np.stack([sgn*np.where(x>-.45,1.,-.6),np.full(len(P),-.15),np.full(len(P),-.35)],1);s=np.stack([np.zeros(len(P)),np.full(len(P),-.9),np.full(len(P),-.45)],1);k=sst(.45,.75,y)[:,None];return d*k+s*(1-k)
    return c
back=lambda P,eye,hh:np.stack([np.sign(P[:,0])*.10,np.where((P[:,1]-eye[1])/hh>.6,.12,-.7),np.full(len(P),-1.)],1)
curl=lambda P,eye,hh:np.zeros((len(P),3))
AGE=lambda o:{'young':1-o,'old':o}
CAST={
'gil':dict(sex='male',race={'caucasian':1.},age=AGE(.38),mus={'averagemuscle':1.},wt={'averageweight':1.},ideal=.5,det={'head/head-rectangular':.5,'chin/chin-prominent-incr':.5,'chin/chin-width-incr':.35,'nose/nose-scale-depth-incr':.2,'cheek/l-cheek-bones-incr':.4,'cheek/r-cheek-bones-incr':.4},A=(rest,rest),B=(rest,open_),
  hair=dict(line=[.70,.74,.66,.50,.30,-.10,.05,.02,-.45,-.62],h=short(.24,.09),comb=part_(1))),
'darnell':dict(sex='male',race={'african':1.},age=AGE(.55),mus={'averagemuscle':1.},wt={'averageweight':.45,'maxweight':.55},ideal=.3,det={'head/head-square':.4,'nose/nose-scale-horiz-incr':.2},A=(rest,rest),B=(rest,open_),glasses=1,
  hair=dict(line=[.78,.80,.72,.56,.34,-.02,.05,.02,-.42,-.58],h=short(.05,.035,0),comb=curl)),
'tess':dict(sex='female',race={'african':.45,'caucasian':.55},age=AGE(.14),mus={'averagemuscle':1.},wt={'averageweight':1.},ideal=.8,det={'head/head-oval':.5,'cheek/l-cheek-bones-incr':.5,'cheek/r-cheek-bones-incr':.5,'mouth/mouth-lowerlip-volume-incr':.3,'mouth/mouth-upperlip-volume-incr':.25,'eyes/l-eye-scale-incr':.25,'eyes/r-eye-scale-incr':.25},A=(rest,rest),B=(rest,open_),len=4.55,lapel=.50,btn=1.9,
  hair=dict(line=[.72,.72,.64,.50,.32,.10,.05,.02,-.45,-.62],h=short(.12,.08,0),comb=lambda P,eye,hh:np.stack([np.sign(P[:,0]-.12)*.9,np.full(len(P),-.5),np.full(len(P),-.5)],1))),
'rocco':dict(sex='male',race={'caucasian':.8,'asian':.2},age=AGE(.12),mus={'maxmuscle':.55,'averagemuscle':.45},wt={'averageweight':1.},ideal=.8,det={'head/head-diamond':.3,'chin/chin-width-incr':.5,'nose/nose-hump-incr':.35,'chin/chin-cleft-incr':.4},A=(rest,rest),B=(rest,open_),
  hair=dict(line=[.66,.70,.62,.48,.30,-.12,.05,.02,-.45,-.62],h=short(.24,.07),comb=back)),
}
def ao(allP,allN,B,n=40,dist=3.0):
    r=rng.randn(n,3);r=unit(r);out=np.ones(len(allP))
    for i,(p,q) in enumerate(zip(allP,allN)):
        o=Vector(p+q*.02);h=0;t=0
        for d in r:
            c=d@q
            if c<=0: continue
            t+=c;hit=B.ray_cast(o,Vector(d),dist)
            if hit[0] is not None: h+=c*(1-hit[3]/dist*.7)
        out[i]=1-h/max(t,1e-6)
    return out
if __name__=='__main__':
    names=sys.argv[1:] or list(CAST);man=[];blob=b''
    def put(a):
        global blob
        while len(blob)%4: blob+=b'\0'
        o=len(blob);k=a.itemsize;q=a.reshape(len(a),-1).astype('<u%d'%k);d=np.diff(q,axis=0,prepend=np.zeros((1,q.shape[1]),q.dtype));u=d.view('u1').reshape(len(a),-1);blob+=u.T.tobytes();return [o,k,u.shape[1]]
    for nm in names:
        C=build(CAST[nm],nm);ps=[q for q in C['parts']];P=np.concatenate([q['p'] for q in ps]);N=np.concatenate([q['n'] for q in ps]);off=np.cumsum([0]+[len(q['p']) for q in ps]);T=np.concatenate([q['t']+o for q,o in zip(ps,off)]);pt=np.concatenate([np.full(len(q['p']),q['part']) for q in ps])
        g=np.concatenate([q['g'] for q in ps]);w=np.concatenate([q['w'] for q in ps]);R=np.concatenate([q['r'] for q in ps]);Cc=np.concatenate([q['c'] for q in ps]);Mm=np.concatenate([q['m'] for q in ps],1)
        # shade from nearby surfaces; fast version on a third of the points, spread by nearest neighbour
        solid=np.isin(pt[T[:,0]],[0,1,6,7,8,9,10,12]);B=bvh(P,T[solid]);sel=rng.permutation(len(P))[:len(P)//3];a_=ao(P[sel],N[sel],B);A=np.ones(len(P))
        for q in np.unique(pt):
            m=pt==q;s=pt[sel]==q
            if s.any(): d,i=cKDTree(P[sel][s]).query(P[m],k=min(5,s.sum()));A[m]=a_[s][i].mean(1) if i.ndim>1 else a_[s][i]
        # order by part so hair can be drawn on its own
        o=np.argsort(pt[T[:,0]],kind='stable');T=T[o];tp=pt[T[:,0]];rg={int(q):[int(np.argmax(tp==q)*3),int((tp==q).sum()*3)] for q in np.unique(tp)}
        _,fi=np.unique(T.ravel(),return_index=True);od=np.zeros(len(P),int)-1;fs=np.full(len(P),10**9);fs[T.ravel()[fi]]=fi;od=np.argsort(fs,kind='stable');od=od[fs[od]<10**9];inv=np.zeros(len(P),int);inv[od]=np.arange(len(od));T=inv[T];P,N,g,w,R,Cc,A,pt=[z[od] for z in(P,N,g,w,R,Cc,A,pt)];Mm=Mm[:,od]
        lo=P.min(0);hi=P.max(0);print(nm,len(P),len(T),rg,'eye',C['eye'].round(3),'bounds',lo.round(2),hi.round(2),flush=True)
        q8=lambda a:(np.clip(a,-1,1)*127).round().astype('i1');ms=max(np.abs(Mm[1:]).max(),np.abs(Mm[0]).max(),1e-6);gs=max(np.abs(g).max(),1e-6)
        ms=[float(max(np.abs(m_[pt!=11]).max(),1e-6)) for m_ in Mm];MM=[np.where((pt==11)[:,None],m_,m_/s_) for m_,s_ in zip(Mm,ms)]
        i16=lambda a,s:(np.clip(a/s,-1,1)*32767).round().astype('<i2')
        # interleaved record: pos3 i16, w u8.. kept simple as separate streams
        ctr=(lo+hi)/2;ex=float((hi-lo).max()/2);rc=np.array([0,5,0.]);re=8.
        man.append(dict(n=nm,nv=len(P),ni=int(T.size),rg=rg,ctr=ctr.round(5).tolist(),ex=ex,gs=float(gs),ms=ms,eye=C['eye'].round(4).tolist(),er=float(C['er']),ec=[c.round(4).tolist() for c in C['ec']],hh=float(C['hh']),neck=C['neck'].round(4).tolist(),head=C['head'].round(4).tolist(),top=float(C['top']),sh=C['sh'].round(3).tolist(),
          p=put(np.c_[i16(P-ctr,ex),(np.clip(w,0,1)*32767).astype('<i2')]),nr=put(np.c_[q8(N),pt.astype('i1')]),r=put(np.c_[i16(np.where(np.isin(pt,[5])[:,None],R*re+rc,R)-rc,re),(A*32767).astype('<i2')]),g=put(np.c_[i16(g,gs),np.zeros(len(P),'<i2')]),c=put(np.c_[(np.clip(Cc,0,1)*255).astype('u1'),np.zeros(len(P),'u1')]),
          m=[put(np.c_[q8(m_),np.zeros(len(P),'i1')]) for m_ in MM],i=put(T.reshape(-1,3).astype('<u4' if len(P)>65535 else '<u2')),i32=int(len(P)>65535)))
    import zlib;raw=len(blob);blob=zlib.compress(blob,9)
    open('studio.js','w').write('/* Studio cast: MakeHuman/MPFB base body (CC0), clothes and hair made for this game. */\nwindow.STUA='+json.dumps(dict(c=man,b=base64.b64encode(blob).decode()))+';\n');print(raw//1024,len(blob)//1024,'KB')
