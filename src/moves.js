/* ============ more moves: gaits, passes, catches, finishes, reactions ============ */
/* walk, jog and sprint are three recordings; stride length sets the step rate so feet match the floor */
function hpLoco(st,P,N,hand,sp,k,dt){const {CL}=HP,J=CL[N?"walkN":"jog"+hand],M=CL[N?"midN":"mid"+hand],Rn=CL[N?"runN":"run"+hand],I=CL[N?"idleN":"idle"+hand],vj=J.v*k,vm=M.v*k,vr=Rn.v*k,sl=c=>Math.abs(c.v)*c.n/60*k,sm=x=>x*x*(3-2*x),w1=sm(clamp((sp-vj*1.15)/(vm*.86-vj*1.15),0,1)),w2=sm(clamp((sp-vm)/(vr-vm),0,1));
 st.sw=(st.sw||0)+((st.sdd&&!N?1:0)-(st.sw||0))*(1-Math.exp(-dt*9));st.bw=(st.bw||0)+((st.bk&&!N?1:0)-(st.bw||0))*(1-Math.exp(-dt*9));
 const L=(sl(J)*(1-w1)+sl(M)*w1)*(1-w2)+sl(Rn)*w2,cad=Math.min(2.35,Math.max(sp/L,sp>.5?.42:0));st.ph=(st.ph+(st.bk&&N?-1:1)*cad*dt+1)%1;hpSamp(J,(st.ph+J.ph)*J.n,P);if(w1>0){hpSamp(M,(st.ph+M.ph)*M.n,st.A);hpMix(P,st.A,w1);}if(w2>0){hpSamp(Rn,(st.ph+Rn.ph)*Rn.n,st.A);hpMix(P,st.A,w2);}
 if(st.bw>.02){const B=CL["back"+hand];st.pb=((st.pb||0)+sp/sl(B)*dt)%1;hpSamp(B,st.pb*B.n,st.A);hpMix(P,st.A,st.bw);}
 if(st.sw>.02){const B=CL["sideR"+hand],own=hand?-1:1,dir=(st.sdg||1)*own;st.pd=((st.pd||0)+dir*sp/(Math.abs(B.vx)*B.n/60*k)*dt+1)%1;hpSamp(B,st.pd*B.n,st.A);hpMix(P,st.A,st.sw);}
 if(sp<vj){hpSamp(I,st.it*(N?.55:1),st.A);const e=1-clamp(sp/vj*1.15,0,1);hpMix(P,st.A,sm(e));}}
/* arms and chest laid over whatever the legs are doing */
const HPUP=["Spine","Spine1","Neck","Neck1","LeftShoulder","LeftArm","LeftForeArm","LeftHand","LeftFingerBase","LeftHandFinger1","LThumb","RightShoulder","RightArm","RightForeArm","RightHand","RightFingerBase","RightHandFinger1","RThumb"];
function hpOver(st,P,dt){const v=st.ov;if(!v)return;const c=HP.CL[v.c];if(!c){st.ov=null;return;}v.f+=dt*60*(v.r||1);if(v.loop&&v.f>=c.n-1)v.f-=c.n-1;const end=v.e||c.n-1;v.w=v.stop?Math.max(0,(v.w||0)-dt*5):Math.min(1,(v.w||0)+dt*(v.q||14));const o=v.loop?1:clamp((end-v.f)/(v.o||9),0,1),w=v.w*o*o*(3-2*o);if(!v.loop&&v.f>=end||v.stop&&v.w<=0){st.ov=null;return;}hpSamp(c,v.f,st.C);v.ww=w;
 for(const b of HPUP){const i=HP.BI[b]*4;let s=0;for(let j=0;j<4;j++)s+=P.q[i+j]*st.C.q[i+j];s=s<0?-1:1;for(let j=0;j<4;j++)P.q[i+j]=P.q[i+j]*(1-w)+s*st.C.q[i+j]*w;}}
/* the ball between his two hands, in court feet */
function hpHold(S){const X=S.X,a=X[HP.BI.LeftHandFinger1],b=X[HP.BI.RightHandFinger1];return hpW(S,[(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2]);}
/* what just happened, and who should react */
function hpEvents(g,A,dt){const b=A.ball,h=b.h;if(b.pass&&b.pass!==g.ps9){g.ps9=b.pass;const f=b.pass.from,S=f.hp;f.ptg=b.pass.to;if(S&&!b.pass.o){S.mv=null;S.ov={c:b.pass.k==="b"?"passB":b.pass.lob||b.pass.k==="l"||f.oob?"passO":"passC",f:5,r:1.15,hold:1,q:30,o:14};}}
 if(b.pass&&b.pass.t<.10&&b.pass.from.hp&&b.pass.from.hp.ov&&b.pass.from.hp.ov.hold&&!b.pass.o&&b.pass.from.hp.X.length)b.pass.hx=hpHold(b.pass.from.hp);
 if(h!==g.hd9){const S=h&&h.hp;if(S&&A.state==="live"&&!h.dk){if(g.hw9==="p")S.ov={c:"catch",f:5,r:1.05+Math.hypot(h.svx||0,h.svy||0)*.05,hold:1,q:40,o:10};else if(g.hw9==="f"){const hi=g.hz9>5.5;S.ov={c:"rebG",f:hi?2:22,r:hi?1:1.5,e:hi?46:44,hold:1,q:40,o:10};}}g.hd9=h;}g.hw9=b.pass?"p":b.free?"f":"x";if(b.free)g.hz9=b.z;
 g.clT=Math.max(0,(g.clT||0)-dt);const dead=A.state==="dead";if(dead&&!g.dd9){g.dd9=1;A.P.forEach(q=>{const u=Math.random();q.rc9=u<.16?"hips":u<.34&&g.clT>0&&g.clTm===q.team?"clap":null;});}if(!dead)g.dd9=0;
 A.P.forEach(q=>{const S=q.hp;if(!S)return;const sp=Math.hypot(q.svx||0,q.svy||0);q.pk9=Math.max(sp,(q.pk9||0)-22*dt);
  if(q.fs9){q.fs9-=dt;if(q.fs9<=0&&!S.ov&&h!==q)S.ov={c:"fist",f:0,r:1.1,o:12,q:9};if(q.fs9<=0)q.fs9=0;}
  if(dead&&q.rc9&&!S.ov&&sp<3&&q.z<=0&&!q.dk&&!(q.fol>0))S.ov={c:q.rc9,f:Math.random()*20,r:q.rc9==="hips"?.5:1.1,loop:1,q:4,rc:1};if(S.ov&&S.ov.rc&&(!dead||sp>6))S.ov.stop=1;
  if(S.ov&&S.ov.hold&&h!==q&&!(b.pass&&b.pass.from===q)&&S.ov.f<12)S.ov=null;if(S.ov&&(h===q&&(q.mvT>0||q.dk||A.aDown&&A.P[A.ctrl]===q&&performance.now()-A.aT>60||A.cpuShoot>0&&q.team===1)||q.dk))S.ov=null;
  /* a defender flying at the ball chops his feet and throws a hand up */
  if(q.team!==A.off&&A.state==="live"&&!S.mv&&q.z<=0&&sp<8&&q.pk9>13&&h&&arcD2(q,h)<8&&!(q.stuck>0)){S.mv={c:"dstop",f:6,e:58,r:1.35,h:arcD2(q,h)<6?1:-1,id:"ds"+(S.dn=(S.dn||0)+1)%2,nb:1};q.pk9=0;}if(S.mv&&S.mv.nb&&(sp>8.5||q.z>0||h===q||q.team===A.off))S.mv=null;});}
/* which finish, which move */
function hpLayPick(q,c){const A=ARC,wide=Math.abs(q.y-25)>7,u=Math.random();return c<3.2?(u<.42?"lay_float":u<.62?"lay_finger":"layup"):wide?(u<.55?"lay_finger":"layup"):(u<.38?"lay_finger":u<.48?"lay_float":"layup");}
function hpMove(q,S,sp){const k=q.mvK,H=q.mvH;if(k==="spin")return {c:"spin",f:8,e:76,r:1.75,h:H,y0:Math.PI/2-Math.atan2(25-q.ry,rimOf(q.team)-q.rx)};if(k==="legs")return {c:"legs",f:12,e:62,r:1.75,h:-H};if(k==="hes")return {c:"burst",f:2,e:50,r:1.5,h:H};if(k==="cross"){if(sp>8.5||q.cb>0)return {c:"cross",f:16,e:62,r:1.55,h:H};if(q.p.id%2||sp>4)return {c:"evade",f:12,e:62,r:1.7,h:H};}return {c:"soft",f:8,e:56,r:1.75,h:H,k};}
