# everything the game needs: new body points, cloth moves (standing, bent), fold and shade maps, contact shade on skin
from cloth import *
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from scipy.ndimage import gaussian_filter,distance_transform_edt
from PIL import Image
import io,zlib
KN=float(os.environ.get('KN','2.6'));NS=int(os.environ.get('NS','7'))
zs=np.load('shorts.npz');zj=np.load('jersey.npz')
rs_=np.random.RandomState(3);RAY=rs_.randn(90,3);RAY/=np.linalg.norm(RAY,axis=1,keepdims=True)
def occ(P,N,meshes,far=2.0,eps=.03,both=False):
    B=[BVHTree.FromPolygons([Vector(v) for v in a],[tuple(int(i) for i in t) for t in b]) for a,b in meshes];o=np.ones(len(P))
    for i in range(len(P)):
        p=Vector(P[i]+N[i]*eps);h=t=0.
        for r in RAY:
            c=r@N[i]
            if c<=.05: continue
            t+=c;best=None;rv=Vector(r)
            for b in B:
                q=b.ray_cast(p,rv,far)
                if q[0] is not None and (best is None or q[3]<best): best=q[3]
            if best is not None: h+=c*(1-best/far*.85)
        o[i]=1-h/max(t,1e-6)
    return o
def exn(P,T,k):                        # push the folds harder than they are, against the same shape ironed flat
    L,_=lap(len(P),T.tolist());b=np.unique(edgeloops(T));P=P.copy()
    for i in range(NS): q=P+(L@P-P)*(.6 if i%2==0 else -.62)*1.0 if False else P+(L@P-P)*.55;q[b]=P[b];P=q
    Q=P.copy()
    for _ in range(60): q=Q+(L@Q-Q)*.6;q[b]=Q[b];Q=q
    n=vnorm(P,T);m=vnorm(Q,T);e=m+(n-m)*k;return e/np.linalg.norm(e,axis=1,keepdims=True)
def back(n,w,rot):                     # posed normals back to the resting frame
    _,M,_t=lbs(np.zeros((len(n),3)),w,rot);r=np.einsum('nji,nj->ni',M,n);return r/np.linalg.norm(r,axis=1,keepdims=True)
def raster(a,y,T,val,Wd,Hd,ylo,yhi,mask):
    im=np.zeros((Hd,Wd,val.shape[1]));hit=np.zeros((Hd,Wd),bool);X=(a+np.pi)/(2*np.pi)*Wd;Y=(yhi-y)/(yhi-ylo)*Hd
    for t in T[mask]:
        x=X[t].copy();v=Y[t]
        if np.ptp(x)>Wd/2: x[x<Wd/2]+=Wd
        x0,x1=int(np.floor(x.min()))-1,int(np.ceil(x.max()))+1;y0,y1=max(0,int(np.floor(v.min()))-1),min(Hd-1,int(np.ceil(v.max()))+1)
        if y1<y0: continue
        GX,GY=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5);D=(x[1]-x[0])*(v[2]-v[0])-(x[2]-x[0])*(v[1]-v[0])
        if abs(D)<1e-9: continue
        b1=((GX-x[0])*(v[2]-v[0])-(x[2]-x[0])*(GY-v[0]))/D;b2=((x[1]-x[0])*(GY-v[0])-(GX-x[0])*(v[1]-v[0]))/D;m=(b1>=-.02)&(b2>=-.02)&(b1+b2<=1.02)
        if not m.any(): continue
        q=val[t[0]]*(1-b1-b2)[...,None]+val[t[1]]*b1[...,None]+val[t[2]]*b2[...,None];xi=(GX[m]-.5).astype(int)%Wd;yi=(GY[m]-.5).astype(int);im[yi,xi]=q[m];hit[yi,xi]=1
    big=np.concatenate([im]*3,1);bh=np.concatenate([hit]*3,1);ix_=distance_transform_edt(~bh,return_distances=False,return_indices=True);im=big[ix_[0],ix_[1]][:,Wd:2*Wd];return im,hit.mean()
def chart(ref,c,n,ao,T,mask,Wd,Hd,ylo,yhi):
    a=np.arctan2(ref[:,0]-c[0],ref[:,2]-c[1]);r=np.c_[np.sin(a),0*a,np.cos(a)];t=np.c_[np.cos(a),0*a,-np.sin(a)]
    v=np.c_[(n*t).sum(1),n[:,1],(n*r).sum(1),ao];im,cv_=raster(a,ref[:,1],T,v,Wd,Hd,ylo,yhi,mask)
    p=8;im=np.concatenate([im[:,-p:],im,im[:,:p]],1);im=np.stack([gaussian_filter(im[...,k],.55) for k in range(4)],-1)[:,p:-p];l=np.linalg.norm(im[...,:3],axis=2);im[...,:3]/=np.maximum(l,.05)[...,None];return im,cv_
YS=(6.9,12.35);YJ=(11.25,18.05);SA=(1.30,.32);JAx=(0.,.35)
def pack(im): return np.stack([im[...,0]*.5+.5,im[...,1]*.5+.5,im[...,3]],-1)
def inset(im,W2,H2,p=6):               # leave a rim so far-off views do not pick up the neighbour
    from PIL import Image as I_
    a=np.concatenate([im[:,-40:],im,im[:,:40]],1);H,W_,_c=a.shape;s=(W2-2*p)/im.shape[1];o=[]
    for k in range(3):
        g=I_.fromarray((a[...,k]*65535).astype(np.int32).astype('float32'),mode='F').resize((int(round(W_*s)),H2-2*p),I_.LANCZOS);g=np.asarray(g)/65535.;x0=int(round(40*s))-p;g=g[:,x0:x0+W2];o.append(np.pad(g,((p,p),(0,0)),mode='edge'))
    return np.clip(np.stack(o,-1),0,1)
if __name__=='__main__':
    Bt=BT_;body0=XB[u];T3=zs['T'];T2=zj['T']
    pose={0:None,1:FLEX};posj={0:None,1:BENT};AT=np.zeros((512,1024,3))
    for st_,(ks,kj) in enumerate((('s0','s0'),('s1','s1'))):
        rS=pose[st_];rJ=posj[st_];bS=lbs(body0,W[u],rS)[0] if rS else body0;bJ=lbs(body0,W[u],rJ)[0] if rJ else body0
        # shorts: folds and shade
        P=zs[ks];n=exn(P,T3,KN);n0=vnorm(P,T3);ao=occ(P,n0,[(bS,Bt),(P,T3)]+([(zj['s0'],T2)] if st_==0 else []),far=1.6);nr=back(n,zs['w'],rS) if rS else n;ref=zs['ref']
        if st_==1:                      # squatting: keep the seat smooth, it is one big stretched surface
            f=SS(8.7,10.1,ref[:,1]);ao=ao*(1-f*.8)+.9*f*.8;Lc,_=lap(len(P),T3.tolist());Q=P.copy()
            for _ in range(40): Q=Q+(Lc@Q-Q)*.6
            n2=back(vnorm(Q,T3),zs['w'],rS);nr=nr*(1-f*.85)[:,None]+n2*(f*.85)[:,None];nr/=np.linalg.norm(nr,axis=1,keepdims=True)
        for h,sg in enumerate((1,-1)):
            m=(ref[T3][:,:,0]*sg).mean(1)>-.02;im,cv_=chart(ref,(sg*SA[0],SA[1]),nr,ao,T3,m,256,256,*YS);print('shorts',st_,h,'cover %.2f ao %.2f'%(cv_,ao.mean()),flush=True);AT[st_*256:st_*256+256,h*256:h*256+256]=inset(pack(im),256,256)
        P=zj[kj];n=exn(P,T2,KN);n0=vnorm(P,T2);ao=occ(P,n0,[(bJ,Bt),(P,T2)]+([(zs['s0'],T3)] if st_==0 else []),far=1.6);nr=back(n,zj['w'],rJ) if rJ else n;ref=zj['ref']
        im,cv_=chart(ref,JAx,nr,ao,T2,np.ones(len(T2),bool),512,256,*YJ);print('jersey',st_,'cover %.2f ao %.2f'%(cv_,ao.mean()),flush=True);AT[st_*256:st_*256+256,512:1024]=inset(pack(im),512,256)
    np.save('atlas.npy',AT);Image.fromarray((AT*255).astype('u1')).save('/tmp/claude-0/s/262365429612/scratchpad/atlas.png')
    # contact shade on the skin, with the uniform on
    d=np.load('d.npy');q=np.where(sk)[0];Pn=P1o[q]+(XB-V0c)[SV];no=vnorm(XB,BT)[SV];st=time.time();ao=occ(Pn,N1[q],[(body0,Bt),(zs['s0'],T3),(zj['s0'],T2)],far=2.2);np.save('skao.npy',ao);print('skin ao',ao.mean(),time.time()-st)
