import numpy as np,gzip,json,re
from scipy.spatial import cKDTree
import scipy.sparse as sp
M='ext/mpfb2/src/mpfb/data/'
V=[];UV=[];G={};g=None
for l in open(M+'3dobjs/base.obj'):
    t=l.split()
    if not t: continue
    if t[0]=='v': V.append([float(x) for x in t[1:4]])
    elif t[0]=='vt': UV.append([float(x) for x in t[1:3]])
    elif t[0]=='g': g=t[1];G.setdefault(g,[])
    elif t[0]=='f': G[g].append([tuple(int(x) for x in p.split('/')[:2]) for p in t[1:]])
V=np.array(V);UV=np.array(UV)
def tg(p,w):
    for l in gzip.open(M+'targets/'+p+'.target.gz','rt'):
        t=l.split()
        if len(t)==4 and t[0][0]!='#': V[int(t[0])]+=w*np.array([float(x) for x in t[1:]])
R='macrodetails/'
tg(R+'african-male-young',.6);tg(R+'caucasian-male-young',.3);tg(R+'asian-male-young',.1)
mu={'maxmuscle':.62,'averagemuscle':.38};we={'averageweight':.86,'minweight':.14}
for m,a in mu.items():
    for w,b in we.items():
        tg(R+f'universal-male-young-{m}-{w}',a*b);tg(R+f'height/male-young-{m}-{w}-maxheight',a*b*.42);tg(R+f'proportions/male-young-{m}-{w}-idealproportions',a*b*.75)
def gv(n): return np.unique([p[0]-1 for f in G[n] for p in f])
ground=V[gv('joint-ground')].mean(0)[1];V[:,1]-=ground
rig=json.load(open(M+'rigs/standard/rig.cmu_mb.json'));wj=json.load(open(M+'rigs/standard/weights.cmu_mb.json'))['weights']
order=['Hips','LHipJoint','LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase','RHipJoint','RightUpLeg','RightLeg','RightFoot','RightToeBase','LowerBack','Spine','Spine1','Neck','Neck1','Head','LeftShoulder','LeftArm','LeftForeArm','LeftHand','LeftFingerBase','LeftHandFinger1','LThumb','RightShoulder','RightArm','RightForeArm','RightHand','RightFingerBase','RightHandFinger1','RThumb']
def jp(e):
    if e['strategy']=='CUBE': return V[gv(e['cube_name'])].mean(0)
    if e['strategy']=='MEAN': return V[e['vertex_indices']].mean(0)
    if e['strategy']=='VERTEX': return V[e['vertex_index']]
    raise Exception(e)
head=np.array([jp(rig[b]['head']) for b in order]);tail=np.array([jp(rig[b]['tail']) for b in order]);par=[order.index(rig[b]['parent']) if rig[b]['parent'] else -1 for b in order]
W=np.zeros((len(V),len(order)))
for b,l in wj.items():
    for i,w in l: W[i,order.index(b)]=w
W/=np.maximum(W.sum(1,keepdims=True),1e-9)
def lap(n,F):
    A=sp.lil_matrix((n,n))
    for f in F:
        for a,b in zip(f,f[1:]+f[:1]): A[a,b]=1;A[b,a]=1
    A=A.tocsr();d=np.maximum(np.asarray(A.sum(1)).ravel(),1);return sp.diags(1/d)@A,d
if __name__=='__main__':
    B=V[gv('body')];print('height m',np.ptp(B[:,1])/10);[print(b,h.round(2)) for b,h in zip(order,head)]
    for n in('body','helper-tights','helper-skirt','helper-hair','helper-l-eye'): v=V[gv(n)];print(n,len(v),len(G[n]),v.min(0).round(2),v.max(0).round(2))
