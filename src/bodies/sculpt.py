from base import *
R='macrodetails/'
def macro(mu,we,hh=.42,pp=.75):
    L=[]
    for m,a in mu.items():
        for w,b in we.items(): L+=[(R+f'universal-male-young-{m}-{w}',a*b),(R+f'height/male-young-{m}-{w}-maxheight',a*b*hh),(R+f'proportions/male-young-{m}-{w}-idealproportions',a*b*pp)]
    return L
old=macro({'maxmuscle':.62,'averagemuscle':.38},{'averageweight':.86,'minweight':.14})
new=macro({'maxmuscle':1.12,'averagemuscle':-.12},{'averageweight':.92,'minweight':.08})
ex=[]
for s in 'lr': ex+=[(f'arms/{s}-upperarm-shoulder-muscle-incr',.55),(f'arms/{s}-upperarm-muscle-incr',.45),(f'arms/{s}-lowerarm-muscle-incr',.50),(f'legs/{s}-lowerleg-muscle-incr',.55),(f'legs/{s}-upperleg-muscle-incr',.35)]
ex+=[('torso/torso-vshape-incr',.45),('torso/torso-muscle-dorsi-incr',.35),('torso/torso-muscle-pectoral-incr',.40)]
d=tdelta(new)-tdelta(old)+tdelta([(k,w) for k,w in ex if os.path.exists(MP+'targets/'+k+'.target.gz')])
X=V+d;J0=jpts(V);J1=jpts(X);d=d-W@(J1-J0)          # joints stay where the skeleton is
f=1-SS(17.6,18.5,V[:,1])*.75;hand=W[:,[order.index(n) for n in('LeftHand','RightHand','LeftFingerBase','RightFingerBase','LeftHandFinger1','RightHandFinger1','LThumb','RThumb')]].sum(1);f*=1-hand*.7
d*=f[:,None];d=(d+d[np.argsort(0*np.arange(len(d)),kind='stable')])/2
# the head: a grown man's jaw, brow and neck
fl=[('neck/neck-scale-horiz-incr',.95),('neck/neck-scale-depth-incr',.70),('neck/neck-back-scale-depth-incr',.35),('chin/chin-width-incr',.55),('chin/chin-bones-incr',.55),('chin/chin-prominent-incr',.35),('chin/chin-height-incr',.22),('head/head-square',.28),('head/head-age-incr',.30),('eyebrows/eyebrows-trans-forward',.55),('eyebrows/eyebrows-trans-down',.45),('forehead/forehead-scale-vert-decr',.30),('mouth/mouth-scale-horiz-incr',.25),('nose/nose-scale-depth-incr',.20),('nose/nose-hump-incr',.20),('mouth/mouth-lowerlip-volume-incr',.2)]
fl+=[(f'cheek/{s}-cheek-bones-incr',.45) for s in 'lr']+[(f'cheek/{s}-cheek-inner-decr',.35) for s in 'lr']+[(f'eyes/{s}-eye-eyefold-down',.45) for s in 'lr']+[(f'eyes/{s}-eye-bag-incr',.25) for s in 'lr']
miss=[k for k,_w in fl if not os.path.exists(MP+'targets/'+k+'.target.gz')];print('missing',miss)
df=tdelta([(k,w) for k,w in fl if k not in miss]);y_=V[:,1];df*=(SS(17.0,17.7,y_)*(1-SS(20.25,20.6,y_)))[:,None];ey=gv('helper-l-eye');df=df-df[ey].mean(0)*0
print('face',np.abs(df[bv]).max(0).round(3),'eye shift',df[ey].mean(0).round(3));d=d+df
print('move',np.abs(d[bv]).max(0),{b:np.linalg.norm(d[bv][W[bv].argmax(1)==i],axis=1).mean().round(3) for i,b in enumerate(order) if (W[bv].argmax(1)==i).any()})
np.save('d.npy',d)
if __name__=='__main__':
    from rend import scene
    Xn=recut(V+d,W);Xo=recut(V,W);u=np.unique(BT);mp=-np.ones(len(V),int);mp[u]=np.arange(len(u));T=mp[BT];O=[]
    c,s_=np.cos(.75),np.sin(.75);Rm=np.array([[c,0,s_],[0,1,0],[-s_,0,c]])
    for i,(X,yw) in enumerate(((Xo,0),(Xn,0),(Xo,1),(Xn,1))): Y=X@Rm.T if yw else X;O.append((str(i),(Y+[i*3.4-5.1,0,0])[u],T,(.35,.2,.13),None))
    scene(O,'/tmp/claude-0/s/262365429612/scratchpad/sc2.png',cam=(0,19,36),at=(0,18.6,.5),fov=21,res=(1500,560),spl=28)
