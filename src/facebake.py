import numpy as np,json,base64,re,sys,gzip
sys.argv=['x']
from body import *
from scipy.spatial import cKDTree
import scipy.sparse as sp
s=open('/home/claude/fo/players2.js').read();D=json.loads(re.search(r'=\s*(\{.*\})',s,re.S).group(1));m=D['m'];b=base64.b64decode(D['mesh'])
dt=np.dtype([('p','<u2',3),('part','u1'),('pad','u1'),('n','i1',4),('uv','<i2',4),('si','u1',4),('sw','u1',4),('d','i1',6),('pad2','u1',2)]);rec=np.frombuffer(b,dt,m['nv']);lo,hi=np.array(m['lo']),np.array(m['hi']);P=lo+(hi-lo)*rec['p']/65535;N=rec['n'][:,:3]/127.;pt=rec['part']
I0=np.frombuffer(b,'<u2',m['i0'],m['nv']*m['st']).reshape(-1,3)
E='expression/units/caucasian/'
def delta(fs):
    d=np.zeros((len(V),3))
    for p,w in fs:
        for l in gzip.open(M+'targets/'+p+'.target.gz','rt'):
            t=l.split()
            if len(t)==4 and t[0][0]!='#': d[int(t[0])]+=w*np.array([float(x) for x in t[1:]])
    return d
bv=gv('body');tr=cKDTree(V[bv]);dd,nn=tr.query(P,k=1)
MO=[delta([(E+'eye-left-closure',1),(E+'eye-right-closure',1)]),delta([(E+'mouth-open',1.)]),delta([(E+'mouth-retraction',.55),(E+'mouth-upward-retraction',.65),(E+'mouth-parling',.9),(E+'mouth-depression-retraction',.35),(E+'eye-left-slit',.55),(E+'eye-right-slit',.55),(E+'nose-left-elevation',.8),(E+'nose-right-elevation',.8)]),delta([(E+'eyebrows-left-down',1.),(E+'eyebrows-right-down',1.)])]
sk=(pt==0);out=[]
for d in MO: q=d[bv[nn]];q[~sk|(dd>.05)]=0;out.append(q)
print('nv',m['nv'],'skin',sk.sum(),'dist',dd[sk].max(),[np.abs(o).max(0).round(3) for o in out],[int((np.abs(o).max(1)>.002).sum()) for o in out])
# shade from nearby body and how hollow or raised each spot is
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
F=np.array([[p[0]-1 for p in f] for f in G['body'] if len(f)==4]);tri=np.r_[F[:,[0,1,2]],F[:,[0,2,3]]];B=BVHTree.FromPolygons([Vector(v) for v in V],[tuple(int(i) for i in t) for t in tri])
rs=np.random.RandomState(2);R_=rs.randn(72,3);R_/=np.linalg.norm(R_,axis=1,keepdims=True);ao=np.ones(len(P))
for i in np.where(sk)[0]:
    o=Vector(P[i]+N[i]*.03);h=t=0
    for r in R_:
        c=r@N[i]
        if c<=.05: continue
        t+=c;q=B.ray_cast(o,Vector(r),2.2)
        if q[0] is not None: h+=c*(1-q[3]/2.2*.8)
    ao[i]=1-h/max(t,1e-6)
A=sp.lil_matrix((len(V),len(V)))
a=np.r_[F.ravel()];c=np.roll(F,-1,1).ravel();A=sp.coo_matrix((np.ones(len(a)*2),(np.r_[a,c],np.r_[c,a])),shape=(len(V),)*2).tocsr();A.data[:]=1;L=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
Q=V.copy()
for _ in range(14): Q=Q+(L@Q-Q)*.6
vn=np.zeros_like(V);cr=np.cross(V[tri[:,1]]-V[tri[:,0]],V[tri[:,2]]-V[tri[:,0]]);[np.add.at(vn,tri[:,k],cr) for k in range(3)];vn/=np.maximum(np.linalg.norm(vn,axis=1,keepdims=True),1e-9)
cv=((V-Q)*vn).sum(1);cv=cv[bv[nn]];cv[~sk]=0;print('cav pct',np.percentile(cv[sk],[2,20,50,80,98]).round(3))
# x mirrors, so keep x too: three bytes a move
sc=[float(np.abs(o).max()) for o in out];mv=np.concatenate([(o/s_*127).round().astype('i1') for o,s_ in zip(out,sc)],1)
use=np.where(np.abs(mv).max(1)>1)[0].astype('<u2');print('moving',len(use));lit=np.c_[(ao*255).round().astype('u1'),(np.clip(cv/.08,-1,1)*127+128).round().astype('u1')]
import zlib
blob=use.tobytes()+mv[use].T.tobytes()+lit[:sk.sum()].T.tobytes() if sk[:sk.sum()].all() else None
print('raw',len(blob),'z',len(zlib.compress(blob,9)))
# teeth: their own little mesh, riding on the head and the jaw
tr2=[];tp=[];tf=[];tm=[]
for g_ in('helper-upper-teeth','helper-lower-teeth'):
    u=gv(g_);ix_={int(v):i+len(tp) for i,v in enumerate(u)}
    for f in G[g_]:
        q=[ix_[p[0]-1] for p in f];tr2+=[[q[0],q[1],q[2]]]+([[q[0],q[2],q[3]]] if len(q)==4 else [])
    tp+=[V[v] for v in u];tm+=[np.concatenate([np.clip(d[v]/s_,-1,1) for d,s_ in zip(MO,sc)]) for v in u]
tp=np.array(tp);tm=(np.array(tm)*127).round().astype('i1');tr2=np.array(tr2);tn=np.zeros_like(tp);cr=np.cross(tp[tr2[:,1]]-tp[tr2[:,0]],tp[tr2[:,2]]-tp[tr2[:,0]]);[np.add.at(tn,tr2[:,k],cr) for k in range(3)];tn/=np.maximum(np.linalg.norm(tn,axis=1,keepdims=True),1e-9)
tr_=np.zeros(len(tp),dt);tr_['p']=((tp-lo)/(hi-lo)*65535).round();tr_['part']=7;tr_['n'][:,:3]=(tn*127).round();hb=[b_['n'] for b_ in m['bones']].index('Head');tr_['si'][:,0]=hb;tr_['sw'][:,0]=255
si_=np.where(sk&(P[:,1]>18.5)&(P[:,1]<19.05)&(np.abs(P[:,0])<.42)&(P[:,2]>1.0))[0];_,q_=cKDTree(P[si_]).query(tp,k=12);tr_['d']=rec['d'][si_[q_]].astype(float).mean(1).round();print('shift',tr_['d'].mean(0));print('teeth',len(tp),len(tr2),tp.min(0).round(2),tp.max(0).round(2))
T3=dict(tv=base64.b64encode(tr_.tobytes()).decode(),ti=(tr2+m['nv']).astype(int).ravel().tolist(),tm=base64.b64encode(tm.tobytes()).decode(),tn=len(tp))
open('/home/claude/fo/faces.json','w').write(json.dumps({'n':int(len(use)),'k':int(sk.sum()),'s':[round(x,5) for x in sc],'b':base64.b64encode(blob).decode(),**T3}))
f=(pt==0)&(P[:,1]>18.7)&(P[:,1]<19.2)&(np.abs(P[:,0])<.35);print('mouth z',np.percentile(P[f][:,2],[0,20,50,80,100]).round(2),'y of lips',P[f][np.abs(out[1][f]).max(1)>.1][:,1].min())
for e in 'lr': g_=gv(f'helper-{e}-eye');print(e,V[g_].mean(0).round(3),np.ptp(V[g_],0).round(3))
