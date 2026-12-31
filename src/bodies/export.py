# players3.js: same skeleton and motion, new body, new clothes
from cloth import *
from PIL import Image
import io
zs=np.load('shorts.npz');zj=np.load('jersey.npz');AT=np.load('atlas.npy');AT=np.load('atlas.npy');skao=np.load('skao.npy');CS=2.0
d=np.load('d.npy');rec=rec1.copy();P=P1.copy();N=N1.copy()
S_=np.where(sk)[0];P[S_]=P1o[S_]+(XB-V0c)[SV]
# shading comes from a harder sculpt than the outline: deeper cuts between muscles
X=XB.copy();L,_=lap(len(V),BF.tolist());Q=X.copy()
for _ in range(10): Q=Q+(L@Q-Q)*.6
KU=float(os.environ.get('KU','1.1'));KM=float(os.environ.get('KM','.9'))
hw_=SS(17.6,18.2,V[:,1])[:,None];nB=vnorm(X+(d*KM+0)*(1-hw_)+(X-Q)*(KU*(1-hw_)+.45*hw_),BT);nA=vnorm(recut(V,W),BT);n=N[S_]+(nB[SV]-nA[SV]);N[S_]=n/np.linalg.norm(n,axis=1,keepdims=True)
# skin that is under cloth sits a little deeper, so nothing pokes through when he reaches
from mathutils.bvhtree import BVHTree
from mathutils import Vector
cv9=np.zeros(len(S_))
for z,pk in((zj,2),(zs,3)):
    B9=BVHTree.FromPolygons([Vector(v) for v in z['s0']],[tuple(int(i) for i in t) for t in z['T']]);eg=np.unique(edgeloops(z['T']));te=cKDTree(z['s0'][eg])
    for i in range(len(S_)):
        q=B9.ray_cast(Vector(P[S_[i]]-n[i]*.12),Vector(n[i]),.75)
        if q[0] is not None: cv9[i]=max(cv9[i],SS(.04,.38,te.query(np.array(q[0]))[0]))
print('under cloth',(cv9>.1).sum());P[S_]-=n*(cv9*.17)[:,None]
so=np.where(PT==4)[0];_,k=tr.query(P0[so]);P[so]+=d[bv[k]]
# the plain build, kept beside the athlete's: fans, coaches and cheerleaders wear this one
RG=.27;dd9=np.clip(np.round((P1[S_]-P[S_])/RG*15),-15,15).astype(int)+16;print('back to plain, worst',np.abs(P1[S_]-P[S_]).max());rec['uv'][S_,3]=(dd9[:,0]+dd9[:,1]*32+dd9[:,2]*1024)-16384
rec['p']=np.clip((P-lo)/(hi-lo)*65535,0,65535).round();rec['n'][:,:3]=(N*127).round()
D8=np.zeros((len(P),6))
for z,rot in((zs,FLEX),(zj,BENT)):
    if 1:
        q=z['q'];T=z['T'];f=lambda X:(X[T[z['gk']]]*z['gb'][...,None]).sum(1);w_=WT[q]/WT[q].sum(1,keepdims=True);a=f(z['s0']);b=unlbs(f(z['s1']),w_,rot)
        if rot is BENT: k9=(SS(12.35,11.95,P1[q][:,1])*.11)[:,None];rd=np.c_[a[:,0],0*a[:,0],a[:,2]-.3];a=a-rd/np.maximum(np.linalg.norm(rd,axis=1,keepdims=True),.1)*k9;b=b-rd/np.maximum(np.linalg.norm(rd,axis=1,keepdims=True),.1)*k9
        D8[q,:3]=a-P1[q];D8[q,3:]=b-a;print('reach',np.abs(D8[q]).max(0).round(2),'over',(np.abs(D8[q])>CS).sum())
c=(PT==2)|(PT==3);rec['d'][c]=np.clip((D8[c]/CS*127).round(),-127,127)
b0=np.frombuffer(b1,np.uint8);mesh=rec.tobytes()+b1[m_['nv']*m_['st']:];assert len(mesh)==len(b1)
import zlib
FC=json.load(open('/home/claude/fo/faces.json'));fb=base64.b64decode(FC['b']);nu,ks=FC['n'],FC['k'];cav0=np.frombuffer(fb,'u1',ks,nu*14+ks)
cv_=((X-Q)*vnorm(X,BT)).sum(1)[SV];hd=SS(17.7,18.3,V[SV][:,1]);cav=np.clip(cv_/.075,-1,1)*127+128;cav=cav*(1-hd)+cav0*hd
lit=np.r_[(skao*255).round().astype('u1'),cav.round().astype('u1')].tobytes();assert ks==len(S_)
g=Image.fromarray((np.concatenate([AT[...,i] for i in range(3)],0)*255).round().astype('u1'),'L');bf=io.BytesIO();g.save(bf,'JPEG',quality=86);print('maps KB',len(bf.getvalue())//1024)
e=lambda x:base64.b64encode(x).decode();o=dict(HPA);o['mesh']=e(mesh);o['v3']=1;o['lit']=e(lit);o['cs']=CS;o['rg']=RG;o['cl']=e(bf.getvalue())
if os.path.exists('skin3.jpg'): o['skin']=e(open('skin3.jpg','rb').read())
js='/* Player body: MakeHuman/MPFB (CC0). Motion: data obtained from mocap.cs.cmu.edu. */\nwindow.HPA='+json.dumps(o,separators=(',',':'))+';\n'
open('/home/claude/fo/players4.js','w').write(js);print('file KB',len(js)//1024)
