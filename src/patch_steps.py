# Footwork under contact. A man who is bumped, backing down, holding his ground or guarding now takes real steps: one foot stays nailed to the floor while the other picks up and moves, instead of both gliding with his body
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("/* a move on the run: legs keep running, the recording drives the upper body */","""/* where his feet are when he is just standing in this stance, in body space */
function stpRest(c){const {CL,BI}=HP,M=HP.rs9||(HP.rs9={});if(M[c])return M[c];const P=hpBuf(),t={G:[],X:[]};hpSamp(CL[c],0,P);hpFK(P,t);const a=t.X[BI.LeftFoot],b=t.X[BI.RightFoot];return M[c]={Left:[a[0]-P.h[0],a[2]-P.h[2]],Right:[b[0]-P.h[0],b[2]-P.h[2]]};}
function stpFeet(st,o,dt,sp){const {BI}=HP,X=st.X,k=st.k,c=Math.cos(st.ya),s=Math.sin(st.ya),w=st.fwk,R=stpRest(o.set==="def"?"stance":o.set==="ball"?"idle":"idleN"),F=st.fs9||(st.fs9={Left:{u:1},Right:{u:1}}),T=clamp(.235-.016*sp,.125,.235),vx=o.vx,vy=o.vy,wide=(o.set==="def"?.86:1)*(1+(o.set==="def"?.04:.18)*(o.wd||0)),E={};
 for(const S of["Left","Right"]){const f=F[S],a=X[BI[S+"Foot"]];if(f.x===undefined||st.fwN){f.x=st.x+(a[0]*c+a[2]*s)*k;f.z=st.y+(-a[0]*s+a[2]*c)*k;f.u=1;}const l0=R[S][0]*wide,l2=R[S][1],ld=T*.55+.07;f.dx=st.x+(l0*c+l2*s)*k+vx*ld;f.dz=st.y+(-l0*s+l2*c)*k+vy*ld;E[S]=Math.hypot(f.dx-f.x,f.dz-f.z);if(E[S]>3.2){f.x=f.dx;f.z=f.dz;f.u=1;E[S]=0;}}st.fwN=0;
 const th=.23+Math.min(.30,.055*sp);if(F.Left.u>=1&&F.Right.u>=1){const S=E.Left>=E.Right?"Left":"Right";if(E[S]>th){const f=F[S];f.u=0;f.x0=f.x;f.z0=f.z;f.h=clamp(.13+E[S]*.22,.15,.36);}}
 for(const S of["Left","Right"]){const f=F[S],a=X[BI[S+"Foot"]];let up=0;if(f.u<1){f.u=Math.min(1,f.u+dt/T);const e=f.u*f.u*(3-2*f.u);f.x=f.x0+(f.dx-f.x0)*e;f.z=f.z0+(f.dz-f.z0)*e;up=Math.sin(f.u*Math.PI)*f.h/k;}
  const dx=f.x-st.x,dz=f.z-st.y,t=[(dx*c-dz*s)/k,HP.ga+up,(dx*s+dz*c)/k];hpLeg(st,S,[a[0]+(t[0]-a[0])*w,a[1]+(t[1]-a[1])*w,a[2]+(t[2]-a[2])*w]);}}
/* a move on the run: legs keep running, the recording drives the upper body */""")
r("hpFeet(st,dt,sp,(o.mode==='loco'||o.mode==='mv'||o.mode==='shot')&&!o.cut&&!(o.z>.05));","{const on9=o.stp&&o.mode==='loco'&&!o.cut&&!(o.z>.05)&&HP.ga!==undefined&&sp<(st.fwk>0?o.stp+1.2:o.stp);if(on9&&!(st.fwk>0))st.fwN=1;st.fwk=o.cut?0:clamp((st.fwk||0)+(on9?dt/.13:-dt/.16),0,1);if(st.fwk>0)stpFeet(st,o,dt,sp);hpFeet(st,dt,sp,(o.mode==='loco'||o.mode==='mv'||o.mode==='shot')&&!o.cut&&!(o.z>.05)&&!(st.fwk>0));}")
# who gets it: speed up to which he steps instead of using the walking recording
r("frTick(q,o,dt,H,shooting,has);const r=hpAnimate(q,Math.max(dt,1e-4),o);q.hpt=r.top;","frTick(q,o,dt,H,shooting,has);if(o.mode==='loco'&&!A.eh)o.stp=q.biT>0?10:q.ig||q.post||q.pdf9||(q.hpB||0)>g.t+.0?6.4:o.set==='def'||tiHas(q)?4.6:o.set==='ball'&&A.crossed?3.2:q.bxo||q.scr||q.slT>0?4.2:0;const r=hpAnimate(q,Math.max(dt,1e-4),o);q.hpt=r.top;")
r('forearm in his back, other hand looking for the ball */o.set="def";o.low=.35;o.cr=Math.max(o.cr,2.5);o.wd=1.1;','forearm in his back, other hand looking for the ball */o.set="def";o.low=.25;o.cr=Math.max(o.cr,1.5);o.wd=.7;')
open("index_fo.html","w").write(s)
print("ok steps")
