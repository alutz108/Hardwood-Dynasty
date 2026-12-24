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
def loop(name,fn,rng,lo,hi,a0,a1,still=False,S='Right',bl=10):
    G,h=load(fn,*rng);e,a,n=loopfind(G,h,lo,hi,a0,a1);print(name,'err %.2f start %d len %d'%(e,a,n));g,hh,_,_,v=mkloop(G,h,a,n,[],still,bl);c,r=peaks(g,hh,S);B=loopball(g,hh,S,c,r,v);save(name,g,hh,np.c_[np.zeros(n),np.zeros(n),np.arange(n)/FPS*(0 if still else v)],np.zeros(n),B,loop=1,v=0 if still else round(float(v),2))
loop('idle','06_12',(180,560),75,105,10,250,still=True)
loop('jog','06_03',(60,263),40,60,12,150)
loop('run','102_05',(0,55),34,42,6,14,bl=6)
def act(name,fn,rng,con,rel=None,face=0,sm=8,hoop=None):
    G,h=load(fn,*rng);y=yaw(G);G,h=spin(G,h,np.full(len(G),face-y[0] if hoop is None else hoop));h=h-h[0]*[1,0,1];y=yaw(G);ry=gaussian_filter1d(y,sm,mode='nearest');t=len(y)-1
    root=np.c_[gaussian_filter1d(h[:,0],sm,mode='nearest'),np.zeros(len(h)),gaussian_filter1d(h[:,2],sm,mode='nearest')]
    e=np.minimum(np.arange(len(h)),np.arange(len(h))[::-1]);w=np.clip(e/(2*sm),0,1)[:,None];ho=h*[1,0,1];root=root*w+ho*(1-w);ry=ry*w[:,0]+y*(1-w[:,0])
    B=ballpath(G,h,[(S,a-rng[0],b-rng[0]) for S,a,b in con]);last=min(con[-1][2]-rng[0],len(G)-1)
    Gl,hl=spin(G,h-root,-ry);M=RY(-ry);Bl=np.einsum('fij,fj->fi',M,B-root);first=con[0][1]-rng[0];Bl[:max(first,0)]=Bl[max(first,0)];
    Bl[last+1:]=Bl[last]
    save(name,Gl,hl,root,ry,Bl,loop=0,rel=(rel-rng[0]) if rel else -1)
act('cross','102_14',(4,97),[('Right',4,13),('Right',22,32),('Left',51,75),('Left',90,97)])
act('spin','102_11',(4,86),[('Right',4,22),('Left',42,62),('Left',78,86)])
act('shot','124_05',(108,262),[('Right',108,132),('Both',160,199)],rel=199)
act('layup','124_06',(108,262),[('Right',108,133),('Both',158,190),('Right',191,203)],rel=203)
blob=b'';man={'fps':FPS,'clips':{}}
for n,c in C.items():
    q=(c['q']*32767).round().astype('<i2').tobytes();p=np.c_[c['h'],c['root'],c['b']].astype('<f4').tobytes();o=len(blob);blob+=p;o2=len(blob);blob+=q
    while len(blob)%4: blob+=b'\0'
    man['clips'][n]={'n':len(c['q']),'p':o,'q':o2,**{k:c[k] for k in('loop','rel','v','ph') if k in c}}
open('lab/motion.bin','wb').write(blob);json.dump(man,open('lab/motion.json','w'));print(len(blob)//1024,'KB')
