# the pieces the game uses now (final sculpted mesh), and the open body model they came from
import numpy as np,json,re,base64,os,sys,gzip
os.chdir('/home/claude/proto');sys.path.insert(0,'/home/claude/proto')
_a=sys.argv;sys.argv=['x']
from body import *
from scipy.spatial import cKDTree
sys.argv=_a;os.chdir('/home/claude/pm')
MP='/home/claude/proto/'+M
dt=np.dtype([('p','<u2',3),('part','u1'),('pad','u1'),('n','i1',4),('uv','<i2',4),('si','u1',4),('sw','u1',4),('d','i1',6),('pad2','u1',2)])
D=json.load(open('dump.json'));lo,hi=np.array(D['lo']),np.array(D['hi'])
s_=open('/home/claude/fo/players2.js').read();HPA=json.loads(re.search(r'=\s*(\{.*\})',s_,re.S).group(1));m_=HPA['m']
rec0=np.frombuffer(base64.b64decode(HPA['mesh']),dt,m_['nv']);b1=base64.b64decode(D['mesh']);rec1=np.frombuffer(b1,dt,m_['nv'])
I0=np.frombuffer(b1,'<u2',m_['i0'],m_['nv']*m_['st']).reshape(-1,3).astype(int);I1=np.frombuffer(b1,'<u2',m_['i1'],m_['nv']*m_['st']+m_['i0']*2).reshape(-1,3).astype(int)
un=lambda r:lo+(hi-lo)*r['p']/65535
P0=un(rec0);P1=un(rec1);PT=rec0['part'];N1=rec1['n'][:,:3]/127.
WT=np.zeros((len(P0),31));
for k in range(4): np.add.at(WT,(np.arange(len(P0)),rec0['si'][:,k]),rec0['sw'][:,k]/255.)
sk=PT==0;bv=gv('body');tr=cKDTree(V[bv]);dd,nn=tr.query(P0[sk]);SV=bv[nn];assert dd.max()<.01,dd.max()
def tdelta(files):
    d=np.zeros((len(V),3))
    for p,w in files:
        for l in gzip.open(MP+'targets/'+p+'.target.gz','rt'):
            t=l.split()
            if len(t)==4 and t[0][0]!='#': d[int(t[0])]+=w*np.array([float(x) for x in t[1:]])
    return d
def jpts(X):
    def jp(e):
        if e['strategy']=='CUBE': return X[gv(e['cube_name'])].mean(0)
        if e['strategy']=='MEAN': return X[e['vertex_indices']].mean(0)
        return X[e['vertex_index']]
    return np.array([jp(rig[b]['head']) for b in order])
BF=np.array([[p[0]-1 for p in f] for f in G['body'] if len(f)==4]);BT=np.r_[BF[:,[0,1,2]],BF[:,[0,2,3]]]
def vnorm(X,T):
    n=np.zeros_like(X);c=np.cross(X[T[:,1]]-X[T[:,0]],X[T[:,2]]-X[T[:,0]])
    for k in range(3): np.add.at(n,T[:,k],c)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
SS=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
# the same re-cut the game does to the trunk
PCT=np.array([[11.2,.87,.80],[12.3,.845,.775],[13.4,.855,.785],[14.4,.92,.845],[15.4,.98,.905],[16.5,1,.945],[17.6,1,1]])
tor=[order.index(n) for n in ['Hips','LowerBack','Spine','Spine1','LHipJoint','RHipJoint','Neck']]
def recut(X,W_):
    X=X.copy();y=X[:,1];ax=np.abs(X[:,0]);sg=np.where(X[:,0]<0,-1,1);w=W_[:,tor].sum(1)
    a=(y>11)&(y<17.7)&(ax<2.3);fx=1+(np.interp(y,PCT[:,0],PCT[:,1])-1)*w;fz=1+(np.interp(y,PCT[:,0],PCT[:,2])-1)*w
    b=~a&(y>6.35)&(y<7.6)&(ax>.5)&(ax<2.4);y1=6.35+(y-6.35)*2.35
    X[a,0]*=fx[a];X[a,2]=.36+(X[a,2]-.36)*fz[a]
    return X

# real men, measured: a 6'6" 206 lb player is about 33 inches around the waist, not 25. [height on the body, wider, deeper]
RPT=np.array([[10.2,1,1],[10.6,1.0,1.04],[11.0,1.02,1.10],[11.5,1.055,1.19],[12.0,1.085,1.24],[12.5,1.125,1.27],[13.0,1.155,1.30],[13.5,1.205,1.31],[14.0,1.205,1.235],[14.5,1.115,1.185],[15.0,1.035,1.13],[15.6,1.01,1.07],[16.3,.98,1.03],[17.0,.975,1.0],[17.6,1,1]])
_arm=[i for i,n in enumerate(order) if re.search('Arm|Hand|Finger|Thumb',n)]
def repro(X,W_):
    X=X.copy();y=X[:,1];w=1-np.clip(W_[:,_arm].sum(1)/np.maximum(W_.sum(1),1e-6),0,1);w=w*SS(2.75,2.35,np.abs(X[:,0]))*(y>10.2)*(y<17.6)
    fx=1+(np.interp(y,RPT[:,0],RPT[:,1])-1)*w;fz=1+(np.interp(y,RPT[:,0],RPT[:,2])-1)*w;X[:,0]*=fx;X[:,2]=.36+(X[:,2]-.36)*fz;return X
V0c=recut(V,W);P1o=P1;P1=P1.copy();P1[sk]+=(repro(V0c,W)-V0c)[SV];_c=(PT==2)|(PT==3);P1[_c]=repro(P1o,WT)[_c]
def shape(d): return repro(recut(V+d,W),W)
