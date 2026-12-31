# sew the uniform, drape it on the body, bend him over, and write down where every point of cloth ends up
from base import *
import bpy,time
from scipy.spatial.transform import Rotation as Ro
OUT='/home/claude/pm/'
d=np.load('d.npy');XB=shape(d)
def sub1(P,T,A):                       # split every triangle in four
    E=np.sort(np.r_[T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]],1);u,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.ravel();n=len(P);m=len(T)
    a,b,c=n+inv[:m],n+inv[m:2*m],n+inv[2*m:]
    return np.r_[P,(P[u[:,0]]+P[u[:,1]])/2],np.r_[np.c_[T[:,0],a,c],np.c_[a,T[:,1],b],np.c_[c,b,T[:,2]],np.c_[a,b,c]],np.r_[A,(A[u[:,0]]+A[u[:,1]])/2]
def part(k):
    q=np.where(PT==k)[0];T=I0[np.isin(I0[:,0],q)]-q[0];return q,T
# ---- poses: joint angles in radians, x turns forward
def fk(rot):
    G=np.repeat(np.eye(3)[None],31,0);h=head.copy()
    for i in range(31):
        r=rot.get(order[i]);L=Ro.from_euler('xyz',r).as_matrix() if r is not None else np.eye(3)
        if par[i]<0: G[i]=L
        else: G[i]=G[par[i]]@L;h[i]=h[par[i]]+G[par[i]]@(head[i]-head[par[i]])
    return G,h
def lbs(P,w,rot):
    G,h=fk(rot);t=h-np.einsum('bij,bj->bi',G,head);M=np.einsum('nb,bij->nij',w,G);T=w@t;return np.einsum('nij,nj->ni',M,P)+T,M,T
def unlbs(Q,w,rot):
    _,M,T=lbs(Q,w,rot);return np.linalg.solve(M,(Q-T)[...,None])[...,0]
FLEX=dict(LeftUpLeg=(-1.30,0,.06),RightUpLeg=(-1.30,0,-.06),LeftLeg=(1.35,0,0),RightLeg=(1.35,0,0))
BENT=dict(LowerBack=(.22,0,0),Spine=(.20,0,0),Spine1=(.16,0,0),LeftArm=(-.35,-.25,-.35),RightArm=(-.35,.25,.35),LeftUpLeg=(-.7,0,0),RightUpLeg=(-.7,0,0))
u=np.unique(BT);mp=-np.ones(len(V),int);mp[u]=np.arange(len(u));BT_=mp[BT];SC=.1
cv=lambda p:np.c_[p[:,0],-p[:,2],p[:,1]]*SC
ic=lambda p:np.c_[p[:,0],p[:,2],-p[:,1]]/SC
def drape(P,T,rest,pin,poses,name,settle=70,move=36,hold=50,mass=.18,bend=.25,ten=14,fr=6.,q=9,gap=.0035,self_=True):
    """poses: list of (label, rot). starts at rest, returns cloth points at the end of each"""
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.gravity=(0,0,-9.81);sc.render.fps=30
    B=XB[u];Wb=W[u]
    me=bpy.data.meshes.new('body');me.from_pydata(cv(B).tolist(),[],BT_.tolist());bo=bpy.data.objects.new('body',me);sc.collection.objects.link(bo)
    # body motion as a string of shapes
    bo.shape_key_add(name='k0');keys=[];prev={};fr0=settle;K=8;seq=[]
    for lb,rot in poses:
        if rot:
            for i in range(1,K+1):
                e=i/K;e=e*e*(3-2*e);r={b:np.array(prev.get(b,(0,0,0)))*(1-e)+np.array(rot.get(b,(0,0,0)))*e for b in set(prev)|set(rot)}
                kb=bo.shape_key_add(name=f'{lb}{i}',from_mix=False);kb.data.foreach_set('co',cv(lbs(B,Wb,r)[0]).ravel());seq.append(kb)
            prev=rot
    sk_=me.shape_keys;sk_.use_relative=False;sk_.eval_time=0
    ends=[];f=1+settle;ends.append(f)
    if seq:
        sk_.eval_time=sk_.key_blocks[0].frame;sk_.keyframe_insert('eval_time',frame=f);kI=0
        for lb,rot in poses:
            if not rot: continue
            for i in range(1,K+1): sk_.eval_time=seq[kI].frame;kI+=1;sk_.keyframe_insert('eval_time',frame=f+move*i/K)
            f+=move;sk_.keyframe_insert('eval_time',frame=f+hold);f+=hold;ends.append(f)
    bpy.context.view_layer.objects.active=bo;bo.modifiers.new('c','COLLISION');bo.collision.thickness_outer=gap;bo.collision.thickness_inner=.02;bo.collision.cloth_friction=fr;bo.collision.damping=.3
    mc=bpy.data.meshes.new('cl');mc.from_pydata(cv(P).tolist(),[],T.tolist());co=bpy.data.objects.new('cl',mc);sc.collection.objects.link(co)
    co.shape_key_add(name='Basis');rk=co.shape_key_add(name='rest',from_mix=False);rk.data.foreach_set('co',cv(rest).ravel());rk.value=0
    vg=co.vertex_groups.new(name='pin')
    for i in np.where(pin>0)[0]: vg.add([int(i)],float(pin[i]),'REPLACE')
    m=co.modifiers.new('cloth','CLOTH');s=m.settings;s.quality=q;s.mass=mass*(len(P)and 1)/1.0*.0+.0025;s.air_damping=2.0;s.tension_stiffness=ten;s.compression_stiffness=ten;s.shear_stiffness=ten*.35;s.bending_stiffness=bend;s.tension_damping=6;s.compression_damping=6;s.shear_damping=6;s.bending_damping=1.0;s.bending_model='ANGULAR'
    s.vertex_group_mass='pin';s.pin_stiffness=1.0;s.rest_shape_key=rk
    c=m.collision_settings;c.use_collision=True;c.collision_quality=3;c.distance_min=gap;c.use_self_collision=self_;c.self_distance_min=.0022;c.self_friction=4
    m.point_cache.frame_start=1;m.point_cache.frame_end=ends[-1]+1;sc.frame_start=1;sc.frame_end=ends[-1]+1
    R=[];t0=time.time()
    for fr_ in range(1,ends[-1]+1):
        sc.frame_set(fr_)
        if fr_<9 or fr_%10==0:
            ev=co.evaluated_get(bpy.context.evaluated_depsgraph_get());a=np.empty(len(ev.data.vertices)*3);ev.data.vertices.foreach_get('co',a);print(fr_,'%.0fs'%(time.time()-t0),np.abs(ic(a.reshape(-1,3))-P).max(0).round(3),flush=True)
        if fr_ in ends:
            ev=co.evaluated_get(bpy.context.evaluated_depsgraph_get());me_=ev.to_mesh();a=np.empty(len(P)*3);me_.vertices.foreach_get('co',a);R.append(ic(a.reshape(-1,3)));ev.to_mesh_clear();print(name,'frame',fr_,'%.0fs'%(time.time()-t0),R[-1].min(0).round(2),R[-1].max(0).round(2),flush=True)
    return R

def clean(st,T,A,nf,seed=1,weld=False):           # an even weave over the same surface; A carried along
    bpy.ops.wm.read_factory_settings(use_empty=True);me=bpy.data.meshes.new('a');me.from_pydata(st.tolist(),[],T.tolist());o=bpy.data.objects.new('a',me);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.objects.active=o;o.select_set(True)
    import bmesh;bm=bmesh.new();bm.from_mesh(me)
    if weld: bmesh.ops.remove_doubles(bm,verts=[v for v in bm.verts if v.is_boundary],dist=.04);bmesh.ops.dissolve_degenerate(bm,dist=.002,edges=bm.edges)
    bmesh.ops.triangulate(bm,faces=bm.faces);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);S1=np.array([tuple(v.co) for v in bm.verts]);bm.verts.index_update();T1=np.array([[v.index for v in f.verts] for f in bm.faces]);bm.free()
    bpy.ops.object.quadriflow_remesh(mode='FACES',target_faces=nf,use_preserve_boundary=True,use_preserve_sharp=False,use_mesh_symmetry=False,seed=seed);m=o.data
    P=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',P);P=P.reshape(-1,3);Q=[list(p.vertices) for p in m.polygons]
    if len(Q[0])==4: T2=q2t(np.array(Q))
    else:
        from gpytoolbox import remesh_botsch
        P,T2=remesh_botsch(S1.astype(float),T1.astype(np.int32),i=14,h=.115,project=True);T2=T2.astype(int)
    E_=np.sort(np.r_[T2[:,[0,1]],T2[:,[1,2]],T2[:,[2,0]]],1);print('edge use',np.unique(np.unique(E_,axis=0,return_counts=True)[1],return_counts=True),'loose',len(P)-len(np.unique(T2)))
    return P,T2,bary(P,st,T,A)
def closest(P,V_,T):                   # nearest point on a surface: triangle and weights
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    B=BVHTree.FromPolygons([Vector(v) for v in V_],[tuple(int(i) for i in t) for t in T]);k=[];c=[]
    for p in P: h=B.find_nearest(Vector(p));c.append(h[0]);k.append(h[2])
    k=np.array(k);c=np.array([tuple(x) for x in c]);a,b,d=V_[T[k,0]],V_[T[k,1]],V_[T[k,2]];v0,v1,v2=b-a,d-a,c-a;d00=(v0*v0).sum(1);d01=(v0*v1).sum(1);d11=(v1*v1).sum(1);d20=(v2*v0).sum(1);d21=(v2*v1).sum(1);D=np.maximum(d00*d11-d01*d01,1e-12);v=(d11*d20-d01*d21)/D;w=(d00*d21-d01*d20)/D
    b=np.clip(np.c_[1-v-w,v,w],0,1);return k,b/b.sum(1,keepdims=True)
def bary(P,V_,T,A):
    k,b=closest(P,V_,T);return (A[T[k]]*b[...,None]).sum(1)
def q2t(Q): return np.r_[Q[:,[0,1,2]],Q[:,[0,2,3]]]
def edgeloops(T):
    E=np.sort(np.r_[T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]],1);u,c=np.unique(E,axis=0,return_counts=True);return u[c==1]
def hemfix(P,T,e,wd,n=14):             # the binding holds its line: smooth along the edge, ease in from it
    P=P.copy();b=edgeloops(T);L,_=lap(len(P),T.tolist());on=np.zeros(len(P),bool);on[b.ravel()]=1
    nb={};[ (nb.setdefault(a,[]).append(c),nb.setdefault(c,[]).append(a)) for a,c in b]
    i=np.array([k for k in nb if len(nb[k])==2]);j=np.array([nb[k] for k in i])
    for _ in range(n): Q=P.copy();Q[i]=P[i]*.5+P[j].mean(1)*.5;P=Q
    w=(1-SS(0,wd,e))[:,None]*.8;w[on]=0
    for _ in range(8): P=P+(L@P-P)*w
    return P
def vint(y,y0,f):                      # stretch the pattern lengthwise by f(y), no sudden steps
    g=np.linspace(y.min(),y0,400);h=np.r_[0,np.cumsum((f(g[1:])+f(g[:-1]))/2*np.diff(g))];return np.where(y<y0,y0-(h[-1]-np.interp(y,g,h)),y)
def shorts():
    q,T=part(3);P=P1[q].copy();w=WT[q];w=w/w.sum(1,keepdims=True);HEM=6.35
    y=P[:,1];y0=y.min();sg=np.where(P[:,0]<0,-1.,1.);P[:,1]=np.where(y<10.6,10.6-(10.6-y)*(10.6-HEM)/(10.6-y0),y);y=P[:,1]
    tf=lambda y:np.clip((11.2-y)/(11.2-HEM),0,1);ccx=lambda y:1.36+.26*tf(y);ccz=lambda y:.10+.20*tf(y)
    dx=P[:,0]*sg-ccx(y);dz=P[:,2]-ccz(y);L=np.hypot(dx,dz);inn=np.clip(-dx/np.maximum(L,.01),0,1);ang=np.arctan2(dz,dx)
    armw=W[u][:,[order.index(n) for n in('LeftArm','LeftForeArm','LeftHand','LeftFingerBase','LeftHandFinger1','LThumb')]].sum(1);bl=XB[u];bl=bl[(bl[:,0]>.05)&(bl[:,1]>5.6)&(bl[:,1]<12.6)&(armw<.05)]
    ba=np.arctan2(bl[:,2]-ccz(bl[:,1]),bl[:,0]-ccx(bl[:,1]));br=np.hypot(bl[:,2]-ccz(bl[:,1]),bl[:,0]-ccx(bl[:,1]));R0=np.zeros(len(P))
    for i in range(len(P)):
        k=(np.abs(bl[:,1]-y[i])<.32)&(np.abs(np.angle(np.exp(1j*(ba-ang[i]))))<.35);R0[i]=br[k].max() if k.any() else 0
    st=P.copy();e=np.minimum(np.abs(y-HEM),12.25-y).clip(0);tb=cKDTree(XB[u]);bn=vnorm(XB,BT)[u];Lp,_=lap(len(st),T.tolist())
    oi=np.where(sg>0,1.,-1.);mid=np.abs(P[:,0])<.03
    for it in range(14):
        dd,k=tb.query(st,k=5);g=((st[:,None]-XB[u][k])*bn[k]).sum(2).min(1);mv=bn[k[:,0]]*np.clip(.15-g,-.02,.12)[:,None];mv[:,1]*=.3;st+=mv
        st=st+(Lp@st-st)*(.35*(e>.05))[:,None];x=st[:,0]*oi;st[:,0]=np.where(mid,0,oi*np.maximum(x,.05*SS(10.6,9.6,st[:,1])));b_=y-HEM<.05;st[b_,1]=HEM
    # hang from the widest part of the hip and thigh, not along the leg
    yb=np.linspace(HEM,10.9,40);ab=np.linspace(-np.pi,np.pi,49);RE=np.zeros((40,48))
    for iy in range(39,-1,-1):
        m=np.abs(bl[:,1]-yb[iy])<.2;c_=np.histogram(ba[m],ab)[0]
        for ia in range(48):
            k=m&(np.abs(np.angle(np.exp(1j*(ba-(ab[ia]+ab[ia+1])/2))))<.2);RE[iy,ia]=br[k].max() if k.any() else 0
        if iy<39: RE[iy]=np.maximum(RE[iy],RE[iy+1]*.995)
    from scipy.ndimage import gaussian_filter1d as gf,map_coordinates as mc_
    RE=gf(gf(RE,1.5,axis=1,mode='wrap'),1.5,axis=0,mode='nearest')
    y=st[:,1];X=np.abs(st[:,0])-ccx(y);Z=st[:,2]-ccz(y);L=np.hypot(X,Z);an=np.arctan2(Z,X);R_=mc_(np.c_[RE,RE[:,:1]],[np.clip((y-HEM)/(10.9-HEM)*39,0,39),((an+np.pi)/(2*np.pi)*48-.5)%48],order=1);t=tf(y);dn=SS(10.7,9.6,y);inn=np.clip(-X/np.maximum(L,.01),0,1)
    fr_=1+.10*np.clip(Z/np.maximum(L,.01),-.3,1)
    R2=np.maximum(L,(R_+.13+.20*t)*fr_);R2=L+(R2-L)*dn;xx=ccx(y)+X/np.maximum(L,.01)*R2;lim=.07+.10*t;xx=np.where(np.abs(st[:,0])<.02,0,np.maximum(xx,np.minimum(np.abs(st[:,0]),lim)));st[:,0]=oi*xx;st[:,2]=ccz(y)+Z/np.maximum(L,.01)*R2
    for _ in range(3): st=st+(Lp@st-st)*(.35*(e>.05))[:,None]
    y=st[:,1];X=np.abs(st[:,0])-ccx(y);Z=st[:,2]-ccz(y);L=np.hypot(X,Z);an=np.arctan2(Z,X)*np.where(st[:,0]<0,1,1);t=tf(y)
    pl=np.sin(an*6+.8+.9*np.sin(an*2+.5)+(st[:,0]<0)*1.1+.35*y)*.6+np.sin(an*3.0+2.1-.25*y)*.4;R2=L*1+FA*t**.9*pl*SS(-.02,.35,xx:=np.abs(st[:,0]))
    st[:,0]=np.where(st[:,0]<0,-1,1)*np.maximum(ccx(y)+X/np.maximum(L,.01)*R2,np.minimum(np.abs(st[:,0]),.06));st[:,2]=ccz(y)+Z/np.maximum(L,.01)*R2
    y=st[:,1];xx=np.abs(st[:,0]);cx_=ccx(y);g=1+.05*SS(12.0,11.2,y)+FL*tf(y)**.6;rs=st.copy();xr=cx_+(xx-cx_)*g;xr=np.where(xx<cx_,np.maximum(xr,xx*.55),xr);rs[:,0]=np.where(st[:,0]<0,-xr,xr);rs[:,2]=ccz(y)+(st[:,2]-ccz(y))*g;rs[:,1]=vint(y,11.9,lambda v:1+.05*SS(11.9,10.5,v))
    A=np.c_[rs,P1[q],w,e];C,TT,A2=clean(st,T,A,6500,weld=True);print('shorts',len(C),len(TT),C.min(0).round(2),C.max(0).round(2),flush=True)
    a_=np.linalg.norm(np.cross(C[TT[:,1]]-C[TT[:,0]],C[TT[:,2]]-C[TT[:,0]]),axis=1);a2=np.linalg.norm(np.cross(A2[TT[:,1],:3]-A2[TT[:,0],:3],A2[TT[:,2],:3]-A2[TT[:,0],:3]),axis=1);print('areas',a_.min(),a2.min(),np.percentile(a2/a_,[0,1,50,99,100]).round(2),flush=True)
    pin=np.where(C[:,1]>12.25-.42,1.,0);ws=A2[:,6:37];ws/=ws.sum(1,keepdims=True);e2=A2[:,37]
    R=drape(C,TT,A2[:,:3],pin,[('n',None),('flex',FLEX)],'shorts',bend=BD,ten=13,q=7,self_=False,settle=64,move=34,hold=34)
    R=[hemfix(r,TT,np.abs(C[:,1]-HEM),.35) for r in R];k,b=closest(st,C,TT)
    Lc,_=lap(len(C),TT.tolist());wc=(SS(8.6,10.2,C[:,1])*.75)[:,None];r1=R[1]           # the crease at the hip: big folds only
    for _ in range(26): r1=r1+(Lc@r1-r1)*wc
    R[1]=r1
    np.savez(OUT+'shorts.npz',q=q,T=TT,C=C,ref=A2[:,3:6],w=ws,s0=R[0],s1=R[1],u1=unlbs(R[1],ws,FLEX),st=st,gT=T,gk=k,gb=b,e=e2)
def jersey():
    q,T=part(2);P=P1[q].copy();w=WT[q];w=w/w.sum(1,keepdims=True);n=vnorm(P,T);tb=cKDTree(XB[u]);bn=vnorm(XB,BT)[u];e=rec0['uv'][q,0]/32767*20.
    st=P+n*.03;by=np.zeros(len(P),bool)
    for _ in range(8):
        dd,k=tb.query(st,k=4);g=((st[:,None]-XB[u][k])*bn[k]).sum(2).min(1);tg=np.where(st[:,1]<12.7,.08,.13+.03*SS(16.4,17.2,st[:,1])+.10*SS(12.7,14.0,st[:,1])*SS(16.4,15.2,st[:,1]));st+=bn[k[:,0]]*np.clip(tg-g,-.10*SS(16.6,15.6,st[:,1]),.2)[:,None]
    Lp,_=lap(len(st),T.tolist())
    for _ in range(4): st=st+(Lp@st-st)*.35
    y=st[:,1];cz=.30;ed=SS(.05,.8,e);an=np.arctan2(st[:,0],st[:,2]-cz);fw=SS(16.0,13.6,y)*SS(11.9,12.7,y)*ed;L=np.hypot(st[:,0],st[:,2]-cz)
    pl=np.sin(an*9+1.0*np.sin(an*2+.7)+(y-13)*.55*np.sign(st[:,0]))*.55+np.sin(an*5+2.+(y-13)*.8)*.45;f_=1+JA*fw*(pl+.35)/np.maximum(L,.3);st[:,0]*=f_;st[:,2]=cz+(st[:,2]-cz)*f_
    g=1+(.04*SS(17.4,16.4,y)+.06*SS(16.2,14.6,y)+EW*SS(14.8,13.2,y))*ed
    rs=st.copy();rs[:,0]*=g+.02*SS(14.8,13.6,y)*ed;rs[:,2]=cz+(st[:,2]-cz)*(1+(g-1)*.75);rs[:,1]=vint(y,16.4,lambda v:1+.02*SS(16.4,15.4,v)+EL*SS(14.6,13.0,v))
    A=np.c_[rs,P1[q],w,e];C,TT,A2=clean(st,T,A,9000);print('jersey',len(C),len(TT),C.min(0).round(2),C.max(0).round(2),flush=True)
    pin=np.where(C[:,1]<11.95,1.,0);ws=A2[:,6:37];ws/=ws.sum(1,keepdims=True)
    R=drape(C,TT,A2[:,:3],pin,[('n',None),('bent',BENT)],'jersey',bend=BD,ten=13,q=7,self_=False,settle=70,move=34,hold=34)
    R=[hemfix(r,TT,A2[:,37],.45) for r in R];k,b=closest(st,C,TT)
    np.savez(OUT+'jersey.npz',q=q,T=TT,C=C,ref=A2[:,3:6],w=ws,s0=R[0],s1=R[1],u1=unlbs(R[1],ws,BENT),st=st,gT=T,gk=k,gb=b,e=A2[:,37])
BD=float(os.environ.get('BD','.7'));FL=float(os.environ.get('FL','.12'));FA=float(os.environ.get('FA','.17'));JA=float(os.environ.get('JA','.10'));EW=float(os.environ.get('EW','.05'));EL=float(os.environ.get('EL','.06'))
if __name__=='__main__': {'s':shorts,'j':jersey}[sys.argv[1]]()
