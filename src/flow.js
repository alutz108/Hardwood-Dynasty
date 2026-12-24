/* ============ flow: weight, spacing, planted feet ============ */
/* speed changes ramp in and out; hard turns cost speed */
function arcSteer(q,vx,vy){const A=ARC,dt=A.dt||.016;if(!(dt>0)||q.biT>0||q.mvT>0&&q.mvV&&A.ball.h===q)return;const me=q===A.P[A.ctrl],sp=Math.hypot(q.vx,q.vy),K=me?12:9;let ax=(vx-q.vx)*K,ay=(vy-q.vy)*K,mx;
 if(q.z>0)mx=14;else{const ux=sp>.5?q.vx/sp:0,uy=sp>.5?q.vy/sp:0,f=ax*ux+ay*uy,brake=f<0&&sp>1,sq=q.r.spd;mx=brake?56+sq*.16:(46+sq*.24)*(1-.42*Math.min(1,sp/24));if(sp>4){const l=ay*ux-ax*uy,L=(me?62:52)+sq*.12,l2=clamp(l,-L,L),f2=clamp(f,-(56+sq*.16),mx);ax=ux*f2-uy*l2;ay=uy*f2+ux*l2;mx=me?98:70;}else if(me)mx*=1.12;}
 const a=Math.hypot(ax,ay);if(a>mx){ax*=mx/a;ay*=mx/a;}const e=1-Math.exp(-dt*(me?34:22));q.acx=(q.acx||0)+(ax-(q.acx||0))*e;q.acy=(q.acy||0)+(ay-(q.acy||0))*e;q.vx+=q.acx*dt;q.vy+=q.acy*dt;if(vx===0&&vy===0&&Math.hypot(q.vx,q.vy)<.25){q.vx=q.vy=q.acx=q.acy=0;}}
/* run with a moving target instead of chasing where it was, ease in, and rest once there */
function arcMove(q,tx,ty,spd){const A=ARC,dt=Math.max(.001,A.dt||.016),now=A.clk9||0,T=q.tg9||(q.tg9={t:-9});if(now-T.t>.12){T.vx=T.vy=0;T.rest=false;}else{const jx=tx-T.x,jy=ty-T.y,j=Math.hypot(jx,jy),e=1-Math.exp(-dt*8);if(j<Math.max(.6,30*dt)){T.vx+=(jx/dt-T.vx)*e;T.vy+=(jy/dt-T.vy)*e;}else{T.vx*=.6;T.vy*=.6;}}T.t=now;T.x=tx;T.y=ty;
 spd=Math.min(spd,25);const dx=tx-q.x,dy=ty-q.y,d=Math.hypot(dx,dy)||.001,tv=Math.hypot(T.vx,T.vy);if(tv<1.2){if(d<(T.rest?1.5:.45)){T.rest=true;arcSteer(q,0,0);return;}}T.rest=false;
 const v=Math.min(spd,d*3.4,Math.sqrt(64*d));let wx=dx/d*v+T.vx*.92,wy=dy/d*v+T.vy*.92;const w=Math.hypot(wx,wy);if(w>spd){wx*=spd/w;wy*=spd/w;}arcSteer(q,wx,wy);}
function arcEase(q,vx,vy,dt,cap){const dx=vx-q.vx,dy=vy-q.vy,d=Math.hypot(dx,dy),m=cap*dt;if(d<=m){q.vx=vx;q.vy=vy;}else{q.vx+=dx/d*m;q.vy+=dy/d*m;}q.acx=q.acy=0;}
/* the perimeter is a curve: 0 is the top, +-1.45 the corners */
function arcRing(off,th,r){const a=Math.abs(th),x=a>1.18?86-(1.45-a)*22:88.75-Math.cos(th)*r,y=a>1.18?25+Math.sign(th)*22.4:25+Math.sin(th)*r;return [mir(off,Math.min(88,x)),clamp(y,2.6,47.4)];}
function arcTh(off,x,y){return clamp(Math.atan2(y-25,Math.max(.5,88.75-mir(off,x))),-1.45,1.45);}
function arcOpenTh(off,q,h){const O=ARC.P.filter(z=>z.team===off&&z!==q&&z.ring&&!z.cut).map(z=>z.th||0);if(h)O.push(arcTh(off,h.x,h.y));let best=0,bs=-9;for(let t=-1.4;t<=1.41;t+=.2){const s=Math.min(...O.map(o=>Math.abs(o-t)),2)-Math.abs(t)*.05+R()*.12;if(s>bs){bs=s;best=t;}}return best;}
function arcSpot(q,off,dt){const A=ARC,b=A.ball,h=b.h||(b.pass?b.pass.to:null),zd=A.d[1-off].set;if(A.cutT===undefined)A.cutT=1.5;
 if(q.i===1){A.cutT-=dt;if(A.cutT<=0){A.cutT=1.5+R()*1.4;const c=A.P.filter(z=>z.team===off&&z!==h&&!z.scr&&!z.cut);if(c.length){A.cutT=2.2+R()*2;const z=R()<.55?c.slice().sort((a,b)=>b.r.dnk-a.r.dnk)[0]:pick(c);if(z.r.dnk>=58&&R()<.55)arcCut(z);else z.cut={t:1.7,s:z.y>25?-1:1};}}}
 /* a passer does not stand and watch */
 if(b.pass&&b.pass!==A.gg9){A.gg9=b.pass;const z=b.pass.from;if(z&&z.team===off&&!b.pass.lob&&A.crossed&&!z.scr&&!z.cut&&Math.hypot(z.x-rimOf(off),z.y-25)>15){if(R()<.36)z.cut={t:1.7,s:z.y>25?-1:1};else{z.mo=0;}}}
 if(q.cut){const c=q.cut;c.t-=dt;if(c.t<=0){q.cut=null;q.th=arcOpenTh(off,q,h);q.mo=2;}else if(c.k){const el=2.5-c.t;if(c.k==='base'){const near=Math.abs(q.y-25)<9.5;return near?[mir(off,88.5),25+c.sd*4.2,1.25]:[mir(off,91.2),25+c.sd*8.6,1.32];}if(c.k==='back'){if(el<.42)return [mir(off,Math.max(60,mir(off,c.x)-4)),c.y+c.sd*2,1.0];if(!c.go){c.go=1;const D=arcNearest(q,1-q.team);if(D&&Math.hypot(D.x-q.x,D.y-q.y)<9&&R()<.62)D.lag=.55;arcSfx('squeak');}}return [mir(off,87),25+c.sd*2.6,1.36];}else return [mir(off,c.t>.85?84.5:85),25+(c.t>.85?-c.s*1:c.s*12),c.t>.85?1.08:.85];}
 const zone=zd in DZ,big=q.i===4&&(q.r.thr||0)<70;q.mo=(q.mo===undefined?R()*2:q.mo)-dt;
 /* one big works the lane: dunker spot away from the ball, then flashes to the elbow */
 if(big||zone&&q.i===3){q.ring=false;const by=h?h.y:25,hd=h?Math.hypot(h.x-rimOf(off),h.y-25):25;if(q.sd9===undefined)q.sd9=q.i===4?1:-1;if(q.mo<=0){q.fl9=!q.fl9&&hd>18&&R()<.6;q.mo=q.fl9?1.5+R()*1.1:2+R()*2.4;if(Math.abs(by-25)>3)q.sd9=by>25?-1:1;}if(zone&&q.i===3)return [mir(off,zd==='z32'?77:75.5),25+clamp((by-25)*.35,-6,6),.8];return q.fl9?[mir(off,75.5),25+(by>25?5.5:-5.5),.95]:[mir(off,hd<14?89.5:87.5),25+q.sd9*(hd<14?11.5:9),hd<17?.8:.42];}
 /* everyone else spaces off the ball and each other */
 q.ring=true;if(q.th===undefined)q.th=[0,-.85,.85,-1.4,1.4][q.i];let F=0,gap=9;for(const z of A.P)if(z.team===off&&z!==q&&(z===h||z.ring&&!z.cut)){const t=z===h?arcTh(off,z.x,z.y):z.th||0,w=z===h?(Math.hypot(z.x-rimOf(off),z.y-25)<17?.8:1.15):1;const d=q.th-t,a=Math.abs(d);gap=Math.min(gap,a);if(a<.95)F+=(d>=0?1:-1)*(.95-a)*w;}
 q.th=clamp(q.th+clamp(F*.6,-.30,.30)*dt,-1.43,1.43);
 /* squeezed into a corner: clear out through the lane */
 if(gap<.28&&A.state==='live'&&!A.pr){q.sq9=(q.sq9||0)+dt;if(q.sq9>.55){q.sq9=0;q.cut={t:1.7,s:q.th>0?-1:1};}}else q.sq9=0;
 if(q.mo<=0){const u=R();q.mk9=u<.26?'v':u<.72?'d':'h';q.mo=q.mk9==='v'?.62:q.mk9==='d'?1.6+R()*1.6:1+R()*1.4;q.dr9=(R()-.5)*.62;if(q.mk9!=='v'&&q.pv9){q.pv9=0;}}
 const v=q.mk9==='v',r=(zone?24.6:24)+(q.mk9==='d'?1.2:0)-(v?6.5:0),p=arcRing(off,clamp(q.th+(q.mk9==='d'?q.dr9:0),-1.45,1.45),r);if(v&&Math.abs(q.th)>1.1)p[0]+=(rimOf(off)-p[0])*.1,p[1]+=(25-p[1])*.28;const far=Math.hypot(p[0]-q.x,p[1]-q.y);return [p[0],p[1],far>10?.85:v?.72:q.mk9==='h'?.30:.36];}
/* the ball is up: box out, crash, or get back */
function arcCrash(q,spd){const A=ARC,s=A.ball.shot;if(!s||s.kind==='dunk'||s.t<.22||q===s.by&&s.t<.7||q.dk||!A.crossed)return false;const off=s.by.team,rim=s.rim,d=dirOf(off);if(q.team===off){if(q.i<2){arcMove(q,mir(off,q.i?58:52),25+(q.y-25)*.55,spd*.62);return true;}const a=Math.atan2(q.y-25,(q.x-rim)*-d||.1),r=q.i===2?9.5:6;arcMove(q,rim-d*Math.cos(a)*r,25+Math.sin(a)*r,spd*.9);return true;}
 const m=A.P[q.man]||s.by,md=Math.hypot(m.x-rim,m.y-25)||1;if(md>19&&q.i<1){arcMove(q,rim-d*15,25+(m.y-25)*.4,spd*.6);return true;}const r=clamp(md-3,4.5,q.i<2?12:7.5);arcMove(q,rim+(m.x-rim)/md*r,25+(m.y-25)/md*r,spd*.88);return true;}
/* critically damped springs */
function flS(o,k,t,w,dt){const v=k+'_v',x=o[k],V=((o[v]||0)+w*w*(t-x)*dt)/(1+2*w*dt+w*w*dt*dt);o[v]=V;o[k]=x+V*dt;return o[k];}
function flA(o,k,t,w,dt){flS(o,k,o[k]+Math.atan2(Math.sin(t-o[k]),Math.cos(t-o[k])),w,dt);return o[k];}
/* a foot that is down stays down; a standing player who turns takes a small step */
function hpFeet(st,dt,sp,on){const {BI}=HP,X=st.X,k=st.k,c=Math.cos(st.ya),s=Math.sin(st.ya);if(HP.gy===undefined){const P=hpBuf(),t={G:[],X:[]};hpSamp(HP.CL.idleN,0,P);hpFK(P,t);HP.gy=Math.min(t.X[BI.LeftToeBase][1],t.X[BI.RightToeBase][1]);HP.ga=Math.min(t.X[BI.LeftFoot][1],t.X[BI.RightFoot][1]);}
 const F=st.ft||(st.ft={Left:{x:0,z:0,s:0},Right:{x:0,z:0,s:0}}),lim=sp<2.5?.42:clamp(.55+sp*.05,.6,1.35);for(const S of["Left","Right"]){const f=F[S],o=F[S==="Left"?"Right":"Left"],a=X[BI[S+"Foot"]],t=X[BI[S+"ToeBase"]],ct=on&&(st.ry||0)<.15&&Math.min(t[1]-HP.gy,a[1]-HP.ga)<(sp<2.5?.7:.42),wx=st.x+(a[0]*c+a[2]*s)*k,wz=st.y+(-a[0]*s+a[2]*c)*k;
  if(!on||f.wx!==undefined&&Math.hypot(wx-f.wx,wz-f.wz)>3){f.on=0;f.x=f.z=0;f.s=0;}f.wx=wx;f.wz=wz;
  if(f.on){const x=f.lx-wx,z=f.lz-wz,m=Math.hypot(x,z);if(!ct||m>lim&&(sp>2.5||!(o.s>0)||m>lim*1.9)){f.on=0;f.s=ct&&sp<5?.20:0;f.sx=f.x;f.sz=f.z;}else{f.x=x;f.z=z;}}
  if(!f.on){if(f.s>0){f.s=Math.max(0,f.s-dt);const u=f.s/.20,e=u*u*(3-2*u);f.x=f.sx*e;f.z=f.sz*e;}else{const e=Math.exp(-dt*(sp>9?17:12));f.x*=e;f.z*=e;}if(ct&&!(f.s>0)&&Math.hypot(f.x,f.z)<(sp<2.5?.12:.5)){f.on=1;f.lx=wx+f.x;f.lz=wz+f.z;}}
  const up=f.s>0?Math.sin((1-f.s/.20)*Math.PI)*Math.min(.9,1.6*Math.hypot(f.sx,f.sz)):0;if(Math.hypot(f.x,f.z)>.004||up)hpLeg(st,S,[a[0]+(f.x*c-f.z*s)/k,a[1]+up,a[2]+(f.x*s+f.z*c)/k]);}}
/* a move on the run: legs keep running, the recording drives the upper body */
function hpRunLegs(st,P,sp,k,hand,dt,m){const w=clamp((sp-4)/5,0,1)*clamp(Math.min(m.f-(m.f0===undefined?m.f0=m.f:m.f0),m.e-m.f)/7+.15,0,1);const {CL,BI}=HP,J=CL["jog"+hand],Rn=CL["run"+hand],vj=J.v*k,vr=Rn.v*k,u=clamp((sp-vj)/(vr-vj),0,1);st.ph=(st.ph+Math.min(2.3,sp/(vj*J.n/60*(1-u)+vr*Rn.n/60*u))*dt+1)%1;if(w<=0)return;const A=st.A;hpSamp(J,(st.ph+J.ph)*J.n,A);if(u>0){hpSamp(Rn,(st.ph+Rn.ph)*Rn.n,st.B);hpMix(A,st.B,u);}
 {const g=(Z,b)=>{const i=BI[b]*4;return HQ.nl([Z.q[i],Z.q[i+1],Z.q[i+2],Z.q[i+3]],[Z.q[i],Z.q[i+1],Z.q[i+2],Z.q[i+3]],0);},h0=g(P,'Hips'),h1=HQ.nl(h0,g(A,'Hips'),w),lb=HQ.mul(HQ.mul(HQ.inv(h1),h0),g(P,'LowerBack'));P.q.set(h1,BI.Hips*4);P.q.set(lb,BI.LowerBack*4);}
 for(const S of["Left","Right"])for(const b of[S[0]+"HipJoint",S+"UpLeg",S+"Leg",S+"Foot",S+"ToeBase"]){const i=BI[b]*4;let s=0;for(let j=0;j<4;j++)s+=P.q[i+j]*A.q[i+j];s=s<0?-1:1;for(let j=0;j<4;j++)P.q[i+j]=P.q[i+j]*(1-w)+s*A.q[i+j]*w;}for(let j=0;j<3;j++)P.h[j]+=(A.h[j]-P.h[j])*w;}
