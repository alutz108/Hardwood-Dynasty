import numpy as np,json
from bvh import fk
from body import V,gv,head,tail,par,order,W
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
from scipy.spatial.transform import Rotation as Ro
ix=order.index;nb=31;FPS=60;BR=1.2
nrm=lambda v:v/np.linalg.norm(v)
def frame(a,b): a=nrm(np.array(a,float));b=np.array(b,float);b=nrm(b-a*(a@b));return np.stack([a,b,np.cross(a,b)],1)
UP=np.array([0,1.,0]);FW=np.array([0,0,1.])
def aligns(names,off):
    so={};n=len(names)
    kid={'LeftUpLeg':'LeftLeg','LeftLeg':'LeftFoot','LeftFoot':'LeftToeBase','LeftArm':'LeftForeArm','LeftForeArm':'LeftHand'}
    A=[np.eye(3) for _ in order]
    for S,s in(('Left',1),('Right',-1)):
        T=lambda a:head[ix(S+a)]
        def al(b,dt,st,ds,ss): A[ix(b)]=frame(ds,ss)@frame(dt,st).T
        o=lambda c:off[names.index(S+c)]
        th='LThumb' if S=='Left' else 'RThumb'
        al(S+'UpLeg',T('Leg')-T('UpLeg'),FW,o('Leg'),FW);al(S+'Leg',T('Foot')-T('Leg'),FW,o('Foot'),FW);al(S+'Foot',T('ToeBase')-T('Foot'),UP,o('ToeBase'),UP)
        A[ix(S+'ToeBase')]=frame([o('ToeBase')[0],0,o('ToeBase')[2]],UP)@frame((T('ToeBase')-T('Foot'))*[1,0,1],UP).T
        u=T('ForeArm')-T('Arm');f=T('Hand')-T('ForeArm');su=o('ForeArm');al(S+'Arm',u,np.cross(u,f),su,np.cross(su,FW))
        t=head[ix(th)]-T('Hand');fd=T('HandFinger1')-T('Hand');tl=tail[ix(th)]-T('Hand');sth=FW
        st=FW if abs(sth[2])<.2*np.linalg.norm(sth)+1e-6 else sth*[0,0,1]
        al(S+'ForeArm',f,tl,o('Hand'),st)
        for b in(S+'Hand',S+'FingerBase',S+'HandFinger1',th): al(b,fd,tl,o('Hand'),st)
    return A
SOLE={}
for S,s in(('Left',1),('Right',-1)):
    a=head[ix(S+'Foot')];t=head[ix(S+'ToeBase')];d=nrm((t-a)*[1,0,1]);SOLE[S]=([a*[1,0,1]-d*.75,t*[1,0,1]],[t*[1,0,1]+d*.95])
PALM={}
for S,s in(('Left',1),('Right',-1)):
    h=head[ix(S+'Hand')];f=nrm(head[ix(S+'HandFinger1')]-h);t=tail[ix(S[0]+'Thumb')]-h;n=nrm(np.cross(f,t));n=n if n@np.array([-s,-.6,0])>0 else -n;PALM[S]=(h+f*.75,n)
def retarget(fn,flip=False):
    names,sp,off,R,P,fps=fk(fn);R=R[1:];P=P[1:];A=aligns(names,off)
    st=int(round(fps/FPS));R=R[::st];P=P[::st];F=len(P);G=np.zeros((F,nb,3,3))
    ll=lambda a,b,c,X:np.linalg.norm(X[ix(b)]-X[ix(a)])+np.linalg.norm(X[ix(c)]-X[ix(b)])
    sl=np.linalg.norm(off[names.index('LeftLeg')])+np.linalg.norm(off[names.index('LeftFoot')]);tl=ll('LeftUpLeg','LeftLeg','LeftFoot',head);k=tl/sl
    for i,b in enumerate(order): G[:,i]=R[:,names.index(b.replace('HandFinger1','HandIndex1'))]@A[i]
    hip=P[:,0]*k;return G,hip,k
def fkT(G,hip):
    X=np.zeros((len(G),nb,3))
    for i in range(nb): X[:,i]=hip if par[i]<0 else X[:,par[i]]+np.einsum('fij,j->fi',G[:,par[i]],head[i]-head[par[i]])
    return X
def pts(G,X,S):
    a=[X[:,ix(S+'Foot')]+np.einsum('fij,j->fi',G[:,ix(S+'Foot')],p-head[ix(S+'Foot')]) for p in SOLE[S][0]]
    return np.stack(a+[X[:,ix(S+'ToeBase')]+np.einsum('fij,j->fi',G[:,ix(S+'ToeBase')],p-head[ix(S+'ToeBase')]) for p in SOLE[S][1]],1)
def rotto(a,b):
    a=a/np.linalg.norm(a,axis=1,keepdims=True);b=b/np.linalg.norm(b,axis=1,keepdims=True);v=np.cross(a,b);s=np.linalg.norm(v,axis=1);an=np.arctan2(s,(a*b).sum(1));return Ro.from_rotvec(v/np.maximum(s,1e-9)[:,None]*an[:,None]).as_matrix()
def ik(G,X,S,D):
    h,k,a=(ix(S+n) for n in('UpLeg','Leg','Foot'));H=X[:,h];K=X[:,k];Q=X[:,a];T=Q+D;l1=np.linalg.norm(K-H,axis=1);l2=np.linalg.norm(Q-K,axis=1);v=T-H;d=np.linalg.norm(v,axis=1);dm=np.minimum(d,(l1+l2)*.998);v=v/d[:,None];T=H+v*dm[:,None]
    ca=np.clip((l1**2+dm**2-l2**2)/(2*l1*dm),-1,1);pole=K-H;pole=pole-v*(pole*v).sum(1)[:,None];pl=np.linalg.norm(pole,axis=1,keepdims=True);fwd=np.einsum('fij,j->fi',G[:,h],FW);fwd=fwd-v*(fwd*v).sum(1)[:,None];pole=np.where(pl>.15,pole/np.maximum(pl,1e-9),fwd/np.linalg.norm(fwd,axis=1,keepdims=True))
    K2=H+v*(l1*ca)[:,None]+pole*(l1*np.sqrt(1-ca**2))[:,None];G[:,h]=rotto(K-H,K2-H)@G[:,h];G[:,k]=rotto(Q-K,T-K2)@G[:,k]
def plant(G,hip,air=None):
    X=fkT(G,hip);PS={S:pts(G,X,S) for S in SOLE};lo=np.minimum(PS['Left'][:,:,1].min(1),PS['Right'][:,:,1].min(1));base=np.percentile(lo,25);hip=hip-UP*base;lo=lo-base;ga=lo<.8;t=np.arange(len(lo));e=np.interp(t,t[ga],lo[ga])*np.where(ga,1,.3);hip=hip-UP*(gaussian_filter1d(e,3,mode='nearest')+.06)[:,None]
    X=fkT(G,hip)
    for S in SOLE:
        p=pts(G,X,S);D=np.zeros((len(G),3));vel=np.linalg.norm(np.gradient(p[:,:,[0,2]],axis=0),axis=2)*FPS;c=(p[:,1,1]<.42)&(vel[:,1]<9)&(gaussian_filter1d(p[:,:,1].min(1),1)<.4)
        i=0
        while i<len(c):
            if c[i]:
                j=i
                while j+1<len(c) and c[j+1]: j+=1
                if j-i>=3: anc=p[(i+j)//2,1];D[i:j+1,0]=anc[0]-p[i:j+1,1,0];D[i:j+1,2]=anc[2]-p[i:j+1,1,2];D[i:j+1,1]=-p[i:j+1,:,1].min(1)
                i=j+1
            else: i+=1
        pen=-p[:,:,1].min(1);D[:,1]=np.maximum(D[:,1],np.maximum(pen,0));D=gaussian_filter1d(D,2.0,axis=0,mode='nearest');D[:,1]=np.maximum(D[:,1],pen);ik(G,X,S,D)
    return G,hip
def palms(G,X):
    return {S:(X[:,ix(S+'Hand')]+np.einsum('fij,j->fi',G[:,ix(S+'Hand')],PALM[S][0]-head[ix(S+'Hand')]),np.einsum('fij,j->fi',G[:,ix(S+'Hand')],PALM[S][1])) for S in PALM}
def under(pm,S,w=.55):
    p,n=pm[S];d=n*w+np.array([0,-1.,0])*(1-w);d/=np.linalg.norm(d,axis=1,keepdims=True);return p+d*(BR+.12)
def hands(pm):   # held in two hands
    a,b=pm['Left'],pm['Right'];return (a[0]+a[1]*BR*.75+b[0]+b[1]*BR*.75)/2
def bounce(p0,p1,n):   # leaves one hand, hits the floor, meets the next
    o=np.zeros((n,3));T=n/FPS;h0=p0[1]-BR;h1=p1[1]-BR;g=98.;f=clampf(h0,h1);tf=T*f;v0=(h0-.5*g*tf*tf)/tf;tu=T-tf;vu=(h1+.5*g*tu*tu)/tu
    for i in range(n):
        t=(i+1)/FPS*(n/(n+1));u=t/T;y=h0-v0*t-.5*g*t*t if t<tf else vu*(t-tf)-.5*g*(t-tf)**2;o[i]=[p0[0]+(p1[0]-p0[0])*u,BR+max(0,y),p0[2]+(p1[2]-p0[2])*u]
    return o
clampf=lambda a,b:np.clip(a/(a+b+1e-9)*.94,.35,.62)
def ballpath(G,hip,con,loop=False,rel=None):
    """con: list of (hand, catch frame, release frame)"""
    X=fkT(G,hip);pm=palms(G,X);F=len(G);B=np.zeros((F,3));src=lambda S:hands(pm) if S=='Both' else under(pm,S)
    for (S,c,r) in con: B[max(c,0):min(r,F-1)+1]=src(S)[max(c,0):min(r,F-1)+1]
    for a,b in zip(con,con[1:]):
        r,c=a[2],b[1]
        if c-r>1: B[r+1:c]=bounce(B[r],src(b[0])[c],c-r-1)
    return B
def events(G,hip,S,pk):   # around a hand peak: catch on the way up, release on the way down
    X=fkT(G,hip);y=gaussian_filter1d(X[:,ix(S+'Hand'),1],1.5);v=np.gradient(y);c=pk
    while c>0 and v[c-1]>v[c]-1e-4 or c>0 and v[c]<.02: c-=1
    r=pk
    while r<len(y)-1 and (v[r+1]<v[r]+1e-4 or v[r]>-.02): r+=1
    return c,min(r+2,len(y)-1)

def flat(G,hip):   # these two actors' ankles were recorded with a small tilt: level the planted foot
    X=fkT(G,hip)
    for S in SOLE:
        p=pts(G,X,S);v=np.linalg.norm(np.gradient(p[:,1],axis=0),axis=1)*FPS;c=v<2.5;d=p[c,1]-p[c,0];a=np.median(np.arctan2(d[:,1],np.linalg.norm(d[:,[0,2]],axis=1)));print('  level',S,np.degrees(a).round(1),c.sum())
        s=nrm((head[ix(S+'ToeBase')]-head[ix(S+'Foot')])*[1,0,1]);R=Ro.from_rotvec(np.cross(UP,s)*a).as_matrix()
        for b in('Foot','ToeBase'): G[:,ix(S+b)]=G[:,ix(S+b)]@R
    return G
