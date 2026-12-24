from motion import *
RY=lambda a:Ro.from_rotvec(np.atleast_1d(np.asarray(a,float))[:,None]*UP).as_matrix()
def yaw(G): f=np.einsum('fij,j->fi',G[:,0],FW)+np.einsum('fij,j->fi',G[:,ix('Spine1')],FW);return np.unwrap(np.arctan2(f[:,0],f[:,2]))
def spin(G,h,a):  # rotate world by angle array
    M=RY(np.asarray(a));return M[:,None]@G,np.einsum('fij,fj->fi',M,h)
def load(fn,a,b):
    G,h,k=retarget(f'bvh/{fn}.bvh');G=flat(G,h) if fn[:3] in('06_','124') else G;G,h=plant(G,h);return G[a:b],h[a:b]
def slerp(A,B,t): 
    q=Ro.from_matrix(np.swapaxes(A,-1,-2)@B).as_rotvec();return A@Ro.from_rotvec(q*t).as_matrix()
def loopfind(G,h,lo,hi,a0,a1):
    X=fkT(G,h);X=X-X[:,:1]*[1,0,1];y=yaw(G);best=None
    L=np.einsum('fij,fnj->fni',RY(-y),X);v=np.gradient(L,axis=0)*8
    for a in range(a0,a1):
        for n in range(lo,hi):
            if a+n+1>=len(G): continue
            e=np.linalg.norm(L[a]-L[a+n],axis=1).mean()+.6*np.linalg.norm(v[a]-v[a+n],axis=1).mean()
            if best is None or e<best[0]: best=(e,a,n)
    return best
def mkloop(G,h,a,n,con,still=False,bl=10):
    y=yaw(G);pre=min(bl,a);idx=np.arange(a-pre,a+n+1);G=G[idx];h=h[idx];y=y[idx]
    ty=y[-1]-y[pre];t=(np.arange(len(idx))-pre)/n
    if still: ref=y[pre]+ty*t
    else: d=h[-1]-h[pre];ref=np.full(len(idx),np.arctan2(d[0],d[2]))
    G,h=spin(G,h,-ref);v=(h[-1]-h[pre])/n;root=np.zeros((len(idx),3));root=v*(np.arange(len(idx))-pre)[:,None]*[1,0,1]+h[pre]*[1,0,1];h=h-root
    con=[(S,c-a+pre,r-a+pre) for S,c,r in con];B=ballpath(G,h+root*[0,0,1]*0+0,con)
    g=G[pre:pre+n].copy();hh=h[pre:pre+n].copy();b=B[pre:pre+n].copy()
    for i in range(pre):   # last frames ease into the frames that come before the first
        w=(i+1)/(pre+1);w=w*w*(3-2*w);j=n-pre+i;q=G[i];g[j]=slerp(g[j],q,w);hh[j]=hh[j]*(1-w)+h[i]*w
    return g,hh,con,pre,v[2]*FPS
C={}
NB_={}
def save(name,G,h,root,ry,B,**k):
    if k.get('loop'): X=fkT(G,h);d=X[:,ix('LeftToeBase'),2]-X[:,ix('RightToeBase'),2];c=np.fft.rfft(d)[1];k['ph']=round(float((-np.angle(c)/(2*np.pi))%1),4)
    loc=[G[:,i] if par[i]<0 else np.swapaxes(G[:,par[i]],-1,-2)@G[:,i] for i in range(nb)];q=np.stack([Ro.from_matrix(l).as_quat() for l in loc],1)
    for i in range(1,len(q)): s=np.sign((q[i]*q[i-1]).sum(1));s[s==0]=1;q[i]*=s[:,None]
    C[name]=dict(q=q,h=h,root=np.c_[root[:,0],root[:,2],ry],b=B,**k);print(name,len(q),k)
def loopball(g,h,S,c,r,v):   # one or more dribbles inside a loop, unrolled three times
    n=len(g);G3=np.concatenate([g]*3);H3=np.concatenate([h]*3)+0;con=[]
    for m in range(3): con+=[(S if isinstance(S,str) else S[i],a+m*n,b+m*n) for i,(a,b) in enumerate(zip(c,r))]
    H=H3.copy();return ballpath(G3,H,con)[n:2*n]
def peaks(g,h,S,d=18):
    X=fkT(np.concatenate([g]*3),np.concatenate([h]*3));y=gaussian_filter1d(X[:,ix(S+'Hand'),1],2);p,_=find_peaks(y,distance=d,prominence=.8);n=len(g);p=[int(i) for i in p if n<=i<2*n];ev=[events(np.concatenate([g]*3),np.concatenate([h]*3),S,i) for i in p];print('  peaks',[i-n for i in p],[(a-n,b-n) for a,b in ev]);return [a-n for a,b in ev],[b-n for a,b in ev]
def loop(name,fn,rng,lo,hi,a0,a1,still=False,S='Right',bl=10,flex=.8,swing=.5):
    G,h=load(fn,*rng);e,a,n=loopfind(G,h,lo,hi,a0,a1);print(name,'err %.2f start %d len %d'%(e,a,n));g,hh,_,_,v=mkloop(G,h,a,n,[],still,bl)
    z=np.zeros(n);g3=np.concatenate([g]*3);h3=np.concatenate([hh]*3);z3=np.zeros(3*n);level(g3,z3);tighten(g3,h3,S,z3,z3+1);relax(g3,h3,'Left',z3,z3+.88,flex,swing);g=g3[n:2*n]
    q3=np.concatenate([g]*3);am=0.05 if still else .16 if v<30 else .62;q_=2*np.pi*(np.arange(3*n)%n)/n;X_=fkT(q3,h3);d_=X_[:n,ix('LeftToeBase'),2]-X_[:n,ix('RightToeBase'),2];p_=np.angle(np.fft.rfft(d_)[1]);lp=-am*np.cos(q_+p_)+(.12 if am>.3 else 0);rp=am*np.cos(q_+p_)+(.12 if am>.3 else 0);fx=.35 if still else .6 if v<30 else 1.45;relax(q3,h3,'Right',z3,z3+1,fx,phi=rp,wide=.16);relax(q3,h3,'Left',z3,z3+1,fx,phi=lp,wide=.16);NB_[name]=(q3[n:2*n],hh)
    c,r=peaks(g,hh,S);B=loopball(g,hh,S,c,r,v);save(name,g,hh,np.c_[np.zeros(n),np.zeros(n),np.arange(n)/FPS*(0 if still else v)],np.zeros(n),B,loop=1,v=0 if still else round(float(v),2))
loop('idle','06_12',(180,560),75,105,10,250,still=True)
loop('jog','06_03',(60,263),40,60,12,150)
loop('run','102_05',(0,55),34,42,6,14,bl=6)
def act(name,fn,rng,con,rel=None,face=0,sm=8,hoop=None,arms=None,ks=1,lev=.5):
    G,h=load(fn,*rng);h[:,1]=np.where(h[:,1]>11.4,11.4+(h[:,1]-11.4)*ks,h[:,1]);y=yaw(G);G,h=spin(G,h,np.full(len(G),face-y[0] if hoop is None else -y[hoop[0]-rng[0]:hoop[1]-rng[0]].mean()));h=h-h[0]*[1,0,1];y=yaw(G);ry=gaussian_filter1d(y,sm,mode='nearest');t=len(y)-1
    root=np.c_[gaussian_filter1d(h[:,0],sm,mode='nearest'),np.zeros(len(h)),gaussian_filter1d(h[:,2],sm,mode='nearest')]
    e=np.minimum(np.arange(len(h)),np.arange(len(h))[::-1]);w=np.clip(e/(2*sm),0,1)[:,None];ho=h*[1,0,1];root=root*w+ho*(1-w);ry=ry*w[:,0]+y*(1-w[:,0])
    cn=[(S,a-rng[0],b-rng[0]) for S,a,b in con];n=len(G);level(G,ry,lev)
    for S in('Right','Left'):
        e=env(n,[(a-11,b+9) for q,a,b in cn if q==S]);
        if e.max()>0: tighten(G,h,S,ry,e)
        relax(G,h,S,ry,(1-e)*.86,.85)
    if arms: BB=arms(G,h,ry,rng[0])
    B=ballpath(G,h,cn)
    if arms: k=next(a for S,a,b in cn if S=='Both');B=ballpath(G,h,[c for c in cn if c[0]!='Both' and c[1]<k]+[('Both',k,rel-rng[0])]);j=max(0,k-1);B[k:]=BB[k:];q=[c for c in cn if c[0]=='Right' and c[1]<k];B[q[-1][2]+1:k]=bounce(B[q[-1][2]],BB[k],k-q[-1][2]-1);con=[c for c in con if c[0]!='Both' and c[1]<rng[0]+k]+[('Both',k+rng[0],rel)]
    last=min(con[-1][2]-rng[0],len(G)-1)
    Gl,hl=spin(G,h-root,-ry);M=RY(-ry);Bl=np.einsum('fij,fj->fi',M,B-root);first=con[0][1]-rng[0];Bl[:max(first,0)]=Bl[max(first,0)];
    Bl[last+1:]=Bl[last]
    save(name,Gl,hl,root,ry,Bl,loop=0,rel=(rel-rng[0]) if rel else -1)
for k_ in('idle','jog','run'): g_,h_=NB_[k_];n_=len(g_);save(k_+'N',g_,h_,np.zeros((n_,3)),np.zeros(n_),np.tile([-2.,11,2.],(n_,1)),loop=1,v=C[k_]['v'])
act('cross','102_14',(4,97),[('Right',4,13),('Right',22,32),('Left',51,75),('Left',90,97)])
act('soft','06_12',(52,128),[('Right',56,72),('Left',98,120)])
act('spin','102_11',(4,86),[('Right',4,22),('Left',42,62),('Left',78,86)])
K=lambda o,*k:[(a-o,v) for a,v in k]
def mkjump(st=(-1.0,3.45,2.15),hang=(-1.0,3.95,1.95),fin=(-.85,6.15,2.85),pole=(-.22,-.75,.70),cat=(-.8,-3.9,2.9),chin=(-1.0,1.6,2.75),up=.62,lean=0,gh=1,rnset=(0,.86,.50),rfset=(0,.45,-.88)):
    def jumper(G,h,y,o):
        n=len(G);t=np.arange(n)+o;k=np.interp(t,[156,166,240,258],[0,up,up,0])
        T=yw(y)@np.repeat(Ro.from_rotvec([lean,0,0]).as_matrix()[None],n,0) if lean else yw(y);kl=np.interp(t,[176,196,226,250],[0,1,1,0])
        for b in('LowerBack','Spine','Spine1','Neck'): G[:,ix(b)]=slerpR(slerpR(G[:,ix(b)],yw(y),k),T,kl*(.8 if lean else 0))
        md=tuple((np.array(cat)+np.array(chin))/2+np.array([0,-.2,.2]));hg=np.array(hang);sm=np.array(st);f=np.array(fin)
        ball=K(o,(156,cat),(164,tuple(np.array(cat)*.7+np.array(chin)*.3)),(173,md),(180,chin),(186,st),(192,tuple(sm*.4+hg*.6)),(197,hang),(204,fin))
        rn=K(o,(156,(.10,.55,.62)),(173,(.02,.68,.60)),(186,rnset),(197,rnset),(204,(0,.12,1)),(208,(0,-.93,.10)),(262,(0,-.95,0)))
        rf=K(o,(156,(0,.35,.80)),(173,(0,.62,.10)),(180,(0,.60,-.55)),(186,rfset),(197,rfset),(204,(0,1,.05)),(208,(.05,-.30,.95)),(262,(0,-.35,.95)))
        hold=K(o,(204,tuple(f+[-.03,-.65,-.75])),(208,tuple(f+[-.03,-.40,-.35])),(222,tuple(f+[-.05,-.85,-.05])),(233,(-1.2,1.2,3.2)),(247,(-2.2,-4.5,2.2)))
        guide=K(o,(200,tuple(hg+[1.95,.05,.35])),(210,tuple(hg+[2.15,-.25,.55])),(221,tuple(hg+[2.3,-.95,.75])),(234,(1.8,-1.6,2.7)),(247,(2.4,-4.8,2.0)))
        w=np.interp(t,[152,158,240,254],[0,1,1,0]);return shootarms(G,h,y,ball,rn,rf,(200 if gh else 203)-o,guide,204-o,hold,w,w,pole=pole)
    return jumper
def lay(G,h,y,o):
    n=len(G);t=np.arange(n)+o
    ball=K(o,(148,(-1.1,-4.6,2.7)),(160,(-.9,-4.0,2.9)),(174,(-1.0,-2.2,2.9)),(185,(-1.1,1.2,2.7)),(194,(-1.15,3.2,2.6)),(203,(-.9,5.5,3.1)))
    rn=K(o,(148,(.2,.4,.6)),(174,(0,.7,.55)),(194,(0,.85,.45)),(203,(0,.45,.9)),(210,(0,-.4,.9)),(262,(0,-.9,.2)))
    rf=K(o,(148,(0,-.3,.95)),(174,(0,.3,.8)),(194,(0,.45,-.8)),(203,(0,.9,-.4)),(210,(0,.9,.45)),(262,(0,-.35,.95)))
    hold=K(o,(203,(-.9,5.0,2.4)),(210,(-.9,5.1,2.7)),(220,(-1.2,2.8,2.9)),(236,(-2.2,-4.2,2.3)))
    guide=K(o,(186,(1.4,-1.0,2.8)),(198,(1.7,-2.2,2.6)),(215,(2.2,-3.2,2.2)),(236,(2.4,-4.8,2.0)))
    w=np.interp(t,[144,157,236,252],[0,1,1,0]);return shootarms(G,h,y,ball,rn,rf,186-o,guide,203-o,hold,w,w)
act('shot','124_05',(108,262),[('Right',108,132),('Both',158,204)],rel=204,hoop=(188,206),arms=mkjump(),lev=.35)
act('layup','124_06',(108,262),[('Right',108,133),('Both',158,203)],rel=203,arms=lay,ks=.74,lev=.35)
F=lambda nm,ks,**k: act('shot_'+nm,'124_05',(108,262),[('Right',108,132),('Both',158,204)],rel=204,hoop=(188,206),arms=mkjump(**k),ks=ks,lev=.35)
F('rise',1.30,st=(-1.0,3.6,1.95),hang=(-1.0,4.25,1.70),fin=(-.85,6.35,2.55),lean=-.17)
F('std',.95,st=(-1.15,2.9,2.4),hang=(-1.15,3.35,2.2),fin=(-.95,5.95,3.1),pole=(-.45,-.8,.55))
F('quick',.62,st=(-1.0,2.5,2.55),hang=(-1.0,2.9,2.45),fin=(-.9,5.7,3.3),pole=(-.40,-.85,.5),cat=(-.8,-2.6,3.0))
F('set',.20,st=(-.7,1.2,2.9),hang=(-.7,1.7,2.85),fin=(-.6,5.3,3.5),pole=(-.95,-.6,.25),chin=(-.7,-.1,2.9),gh=0)
F('cat',.90,st=(-1.0,3.6,.9),hang=(-1.0,3.8,.15),fin=(-.9,5.9,3.0),pole=(-.45,.05,1),lean=-.08)
F('side',.80,st=(-2.5,2.2,2.2),hang=(-2.4,2.9,2.0),fin=(-1.7,5.7,3.1),pole=(-1,-.35,.25),cat=(-1.8,-4.6,2.2),chin=(-2.4,0,2.4))
# ---------- defender
def parm(G,hip,S,y,u,f,hf,hn,w):
    n=len(G);Y=yw(y);W=lambda v:np.einsum('fij,fj->fi',Y,unit(np.asarray(v,float) if np.ndim(v)==2 else np.tile(np.asarray(v,float),(n,1))));setarm(G,S,W(u),W(f),handR(S,W(hf),W(hn)),w*np.ones(n),.3)
def darms(G,h,y,up=None,w=.82):
    for S,s in(('Left',1),('Right',-1)): parm(G,h,S,y,(s*.66,-.66,.34),(s*.60,.12,.78),(s*.42,.62,.62),(0,-.35,.95),w)
    if up is not None: parm(G,h,'Right',y,(-.24,.94,.22),(-.05,.99,.14),(0,1,.12),(0,-.12,1),up)
def dsave(name,g,h,v,**k): n=len(g);save(name,g,h,np.zeros((n,3)),np.zeros(n),np.tile([0,11,2.],(n,1)),loop=1,v=round(float(v),2),**k)
G,h=load('102_25',100,149);e,a,n=loopfind(G,h,24,40,1,12);print('stance err %.2f len %d'%(e,n));g,hh,_,_,v=mkloop(G,h,a,n,[],True,8);z=np.zeros(n);level(g,z,.7);gu=g.copy();darms(g,hh,z);dsave('stance',g,hh,0);darms(gu,hh,z,up=1);dsave('stanceU',gu,hh,0)
G,h=load('102_27',18,85);e,a,n=loopfind(G,h,18,42,4,28);g,hh,_,_,v=mkloop(G,h,a,n,[],False,8);y0=yaw(g).mean();g,hh=spin(g,hh,np.full(n,-y0));z=np.zeros(n);print('slide err %.2f len %d moves x %.1f z %.1f dm/s'%(e,n,v*np.sin(-y0),v*np.cos(-y0)));level(g,z,.7);darms(g,hh,z);dsave('slide',g,hh,v)
g_,h_=NB_['jog'];g_=g_.copy();z=np.zeros(len(g_));darms(g_,h_,z);dsave('jogD',g_,h_,C['jog']['v'])
def cont(G,h,y,o):
    n=len(G);t=np.arange(n)+o;up=np.interp(t,[166,180,226,246],[0,1,1,0]);k=np.interp(t,[156,166,240,258],[0,.5,.5,0])
    for b in('LowerBack','Spine','Spine1','Neck'): G[:,ix(b)]=slerpR(G[:,ix(b)],yw(y),k)
    darms(G,h,y,up=up,w=1);c=np.zeros((n,3))+[0,14,2];return c
def contest():
    G,h=load('124_05',160,256);y=yaw(G);ref=y[26:46].mean();G,h=spin(G,h,np.full(len(G),-ref));h=h-h[0]*[1,0,1];y=gaussian_filter1d(yaw(G),8,mode='nearest');cont(G,h,y,160);n=len(G);r=np.c_[gaussian_filter1d(h[:,0],8,mode='nearest'),np.zeros(n),gaussian_filter1d(h[:,2],8,mode='nearest')]
    g,hl=spin(G,h-r,-y);save('contest',g,hl,r*0,y*0,np.tile([0,14,2.],(n,1)),loop=0,rel=-1)
contest()
# seated on the bench
G=np.repeat(np.eye(3)[None,None],2,0).repeat(nb,1).copy();h=np.array([[0,5.7,0.]]*2);z=np.zeros(2);bend=lambda a:Ro.from_rotvec([a,0,0]).as_matrix()
for b in('LowerBack','Spine','Spine1'): G[:,ix(b)]=bend(.22)
for S,s_ in(('Left',1),('Right',-1)):
    T=lambda a:head[ix(S+a)];u=T('Leg')-T('UpLeg');l=T('Foot')-T('Leg');G[:,ix(S+'UpLeg')]=frame([s_*.22,-.06,1],UP)@frame(u,FW).T;G[:,ix(S+'Leg')]=frame([s_*.03,-1,.02],FW)@frame(l,FW).T
    for r_ in(0,): pass
    parm(G,h,S,z,(s_*.25,-.80,.55),(-s_*.12,-.42,.90),(-s_*.15,-.25,.95),(0,-1,0),1)
save('sit',G,h,np.zeros((2,3)),z,np.zeros((2,3)),loop=1,v=0)
exec(open('moves2.py').read())
blob=b'';man={'fps':FPS,'clips':{}}
for n,c in C.items():
    q=(c['q']*32767).round().astype('<i2').tobytes();p=np.c_[c['h'],c['root'],c['b']].astype('<f4').tobytes();o=len(blob);blob+=p;o2=len(blob);blob+=q
    while len(blob)%4: blob+=b'\0'
    man['clips'][n]={'n':len(c['q']),'p':o,'q':o2,**{k:c[k] for k in('loop','rel','v','vx','ph') if k in c}}
open('lab/motion.bin','wb').write(blob);json.dump(man,open('lab/motion.json','w'));print(len(blob)//1024,'KB')
