import numpy as np,gzip,json,os
M='/home/claude/proto/ext/mpfb2/src/mpfb/data/'
_V=[];_UV=[];G={};g=None
for l in open(M+'3dobjs/base.obj'):
    t=l.split()
    if not t: continue
    if t[0]=='v': _V.append([float(x) for x in t[1:4]])
    elif t[0]=='vt': _UV.append([float(x) for x in t[1:3]])
    elif t[0]=='g': g=t[1];G.setdefault(g,[])
    elif t[0]=='f': G[g].append([tuple(int(x)-1 for x in p.split('/')[:2]) for p in t[1:]])
V0=np.array(_V);UV=np.array(_UV)
_c={}
def tgt(p):
    if p not in _c:
        D=np.zeros_like(V0)
        for l in gzip.open(M+'targets/'+p+'.target.gz','rt'):
            t=l.split()
            if len(t)==4 and t[0][0]!='#': D[int(t[0])]+=[float(x) for x in t[1:]]
        _c[p]=D
    return _c[p]
def gv(n): return np.unique([p[0] for f in G[n] for p in f])
rig=json.load(open(M+'rigs/standard/rig.cmu_mb.json'));wj=json.load(open(M+'rigs/standard/weights.cmu_mb.json'))['weights']
BN=[b for b in rig]
def jp(V,e):
    if e['strategy']=='CUBE': return V[gv(e['cube_name'])].mean(0)
    if e['strategy']=='MEAN': return V[e['vertex_indices']].mean(0)
    return V[e['vertex_index']]
W=np.zeros((len(V0),len(BN)))
for b,l in wj.items():
    if b in BN:
        for i,w in l: W[i,BN.index(b)]=w
W/=np.maximum(W.sum(1,keepdims=True),1e-9)
def shape(P):
    """macro body from race, age, sex, muscle, weight plus face detail targets"""
    V=V0.copy();s=P['sex'];R='macrodetails/'
    for r,a in P['race'].items():
        for ag,b in P['age'].items(): V+=a*b*tgt(R+f'{r}-{s}-{ag}')
    for ag,b in P['age'].items():
        for m,c in P['mus'].items():
            for w,d in P['wt'].items():
                k=b*c*d;V+=k*tgt(R+f'universal-{s}-{ag}-{m}-{w}')
                V+=k*P.get('ideal',.6)*tgt(R+f'proportions/{s}-{ag}-{m}-{w}-idealproportions')
    for t,w in P.get('det',{}).items(): V+=w*tgt(t)
    return V
def rot(ax,a):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);c,s=np.cos(a),np.sin(a);x,y,z=ax
    return np.array([[c+x*x*(1-c),x*y*(1-c)-z*s,x*z*(1-c)+y*s],[y*x*(1-c)+z*s,c+y*y*(1-c),y*z*(1-c)-x*s],[z*x*(1-c)-y*s,z*y*(1-c)+x*s,c+z*z*(1-c)]])
def pose(V,rots):
    """linear blend skinning; rots = {bone: world rotation about its head}"""
    J={b:jp(V,rig[b]['head']) for b in BN};T={}
    def get(b):
        if b in T: return T[b]
        p=rig[b]['parent'];A=get(p) if p else np.eye(4)
        L=np.eye(4)
        if b in rots: L[:3,:3]=rots[b];L[:3,3]=J[b]-rots[b]@J[b]
        T[b]=A@L;return T[b]
    X=np.stack([get(b) for b in BN]);H=np.c_[V,np.ones(len(V))]
    Q=np.einsum('vb,bij->vij',W,X);return np.einsum('vij,vj->vi',Q,H)[:,:3],T,J
EX='expression/units/caucasian/'
if __name__=='__main__':
    print([ (b,rig[b]['parent']) for b in BN]);
    for n in list(G)[:0]: pass
    print({n:len(gv(n)) for n in G if not n.startswith('joint')});h=gv('helper-hair');print(V0[h].min(0),V0[h].max(0),V0[gv('body')].max(0),V0[gv('helper-l-eye')].mean(0),np.ptp(V0[gv('helper-l-eye')],0))
    print(sorted(os.listdir(M+'targets/nose'))[:50],sorted(os.listdir(M+'targets/chin')),sorted(os.listdir(M+'targets/head')),sorted(os.listdir(M+'targets/cheek')),sorted(os.listdir(M+'targets/mouth')),sorted(os.listdir(M+'targets/eyes'))[:40],sorted(os.listdir(M+'targets/neck')))
