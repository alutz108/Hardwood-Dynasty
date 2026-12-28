# The big man game: a low, wide base, bodies banging, the ball brought in with two hands, a turn over the shoulder, a fake, and up through people
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- the gather ----------
r("/* the computer's post player */\nfunction arcCpuPost(","""/* ---- both hands on it: he picks it up, turns to the rim, maybe shows it, then goes up ---- */
function igGo(h,d,fc){const A=ARC;if(h.ig||A.shot<1.1||h.z>0)return false;const D=arcNearest(h,1-h.team),dd=D?arcD2(D,h):9;if(dd>4.6&&!fc)return false;if(arcBeat(h)&&dd>3.3&&h.r.dnk>=66&&d<6)return false;h.ig={t:0,p:'turn',T:.36+Math.max(0,74-h.r.fin)*.004+R()*.12,n:0};h.vx*=.3;h.vy*=.3;return true;}
function igCpu(h,dt,rim,d){const A=ARC,G=h.ig;h.ps9=.3;h.post=true;G.t+=dt;arcSteer(h,0,0);if(h.pmp>0)return;const two=A.P.filter(z=>z.team!==h.team&&arcD2(z,h)<4.8&&!(z.bit9>0)).length>1,up=()=>{h.ig=null;h.pT=0;if(d<6.6){h.ps9=0;const D=arcOnBody(h),e=D?arcEdge(h,D):1;A.nodk=e<.4&&!(D&&D.bit9>0)||R()<.35?1:0;arcShoot(h,.42+R()*.42,false,true);}else{h.ps9=.8;arcJump(h);}};
 if(A.shot<.9||A.clock<.8||G.n>14){up();return;}
 if(G.p==='turn'){if(G.t<G.T)return;/* they came to him: somebody is open */if(two&&!G.k&&A.shot>3){G.k=1;let b=null;A.P.forEach(q=>{if(q.team===h.team&&q!==h){const r=arcRead(h,q);if(!b||r.v>b.v)b=r;}});if(b&&b.v>.98&&b.r<.3&&R()<.25+h.r.pas/170){h.ig=null;h.pT=0;h.post=false;h.ps9=0;arcPassTo(h,b.q);return;}}
  const D=arcOnBody(h,4.2);if(D&&G.n<2&&R()<(G.n?.22:.30)+(h.r.fin-65)*.008+(two?.10:0)){G.n++;G.p='show';arcPump(h);return;}up();return;}
 if(G.p==='show'){const z=h.pfB;h.pfB=null;if(z&&z.bit9>0&&d>2.6){/* he bit: step past him */const L=d||1,fx=(rim-h.x)/L,fy=(25-h.y)/L,sd=-(z.x-h.x)*fy+(z.y-h.y)*fx>0?-1:1;h.vx=fx*7.5-fy*sd*5;h.vy=fy*7.5+fx*sd*5;G.p='step';G.t=0;return;}G.p='turn';G.t=0;G.T=.10+R()*.12;return;}
 if(G.p==='step'){const L=d||1;if(d>2.4)arcSteer(h,(rim-h.x)/L*7,(25-h.y)/L*7);if(G.t>.24)up();}}
/* everybody around the ball when it's in the paint, and the men fighting for position before it gets there */
function igTick(dt){const A=ARC,b=A.ball,h=b.h,live=A.state==='live';A.P.forEach(q=>{if(q.ig&&(h!==q||!live))q.ig=null;q.igB=(q.igB||0)*Math.exp(-dt*5.5);q.igu=Math.max(0,(q.igu||0)-dt);});if(h!==A.igH){A.igH=h;if(h&&h===A.P[A.ctrl]&&h.team===0)h.igA=igBig(h)&&A.crossed&&!(A.brk>0)&&!A.fb&&igIn(h)?1:0;}
 {const s9=b.shot,sh=s9&&s9.kind!=='dunk'&&s9.t<.42&&A.state==='shot'?s9.by:null;if(sh&&rd9(sh)<12)A.P.forEach(z=>{if(z.team!==sh.team&&z.z<=0&&!z.dc&&arcD2(z,sh)<4.0)z.igu=.24;});}
 if(!live||!h)return;if(h.ig||h.post&&h.pmp>0||(h.post||h.ps9>0)&&(h.team?A.cpuShoot>0:A.aDown))A.P.forEach(z=>{if(z.team!==h.team&&arcD2(z,h)<4.3)z.igu=.22;});
 A.P.forEach(q=>{if(q.team===A.off&&q!==h&&q.slT>0&&rd9(q)<11){const D=arcOnBody(q,3.6);if(D&&D!==A.P[A.ctrl])D.pdf9=1;}});}
const igBig=q=>q.i>=3||(q.p.ht||78)>=80;
function igIn(q){const d=rd9(q);return d<14.5&&d>2.6&&!!arcOnBody(q,5);}
/* your big catches it on the block with a man on his back: he's already posting up. Pull away from the rim to turn and face */
function igAuto(me,rd,dt){const A=ARC;if(!me.igA)return false;if(A.ball.h!==me||A.state!=='live'||rd>17||me.z>0){me.igA=0;return false;}const d=arcKeyDir2(),L=rd||1,to=d.m>.3?(d.x*(rimOf(0)-me.x)+d.y*(25-me.y))/L/d.m:0;me.igQ=d.m>.5&&(to<-.35||Math.abs(to)<.35&&A.keys.Shift)?(me.igQ||0)+dt:0;if(me.igQ>.13||me.fcT>0){me.igA=0;return false;}return true;}
/* the computer's post player */
function arcCpuPost(""")
r("function arcCpuPost(h,dt,rim,d,con){const A=ARC;","function arcCpuPost(h,dt,rim,d,con){const A=ARC;if(h.ig){igCpu(h,dt,rim,d);return true;}")
r("if(arcPostFin(h,d)){h.pT=0;h.ps9=0;arcShoot(h,.38+R()*.4,false,true);return true;}","if(arcPostFin(h,d)){if(igGo(h,d))return true;h.pT=0;h.ps9=0;arcShoot(h,.38+R()*.4,false,true);return true;}")
r("arcPassTo(h,o.q);return true;}h.ps9=.8;arcJump(h);return true;}","arcPassTo(h,o.q);return true;}if(igGo(h,d,1))return true;h.ps9=.8;arcJump(h);return true;}")
r("if(h.rbT>.22){arcSteer(h,0,0);return;}if(h.mvT>0)return;","if(h.ig){igCpu(h,dt,rimOf(1),Math.hypot(h.x-rimOf(1),h.y-25));return;}if(h.rbT>.22){arcSteer(h,0,0);return;}if(h.rbT>0&&h.i>=2&&A.crossed&&!h.igR){h.igR=1;const d9=Math.hypot(h.x-rimOf(1),h.y-25);if(d9<7&&arcContest(h)<4.2&&R()<.62&&igGo(h,d9)){h.ig.T=.12;return;}}if(!(h.rbT>0))h.igR=0;if(h.mvT>0)return;")
r("if(A.state==='dead')return;arcPostTick(dt);","if(A.state==='dead')return;arcPostTick(dt);igTick(dt);")
r("me.post=!!(A.l2&&A.off===0","me.post=!!((A.l2||igAuto(me,rd,dt))&&A.off===0")
r("if(!h||!h.post||A.state!==\"live\"||h.z>0||h.mvT>0||A.aDown&&!h.team)return;const D=arcOnBody(h);if(!D)return;D.pdf9=1;","if(!h||!h.post||A.state!==\"live\"||h.z>0||h.mvT>0||A.aDown&&!h.team)return;const D=arcOnBody(h);if(!D)return;D.pdf9=1;if(h.ig)return;")
r("const win=R()<clamp(.50+e*.24,.06,.94);","h.igB=1;const win=R()<clamp(.50+e*.24,.06,.94);")
# ---------- asking for it ----------
r("if(m.b<.35||q.r.fin<56||hd<15)return false;","const say9=m.b<.35&&hhC()&&q.i>=3&&q.r.fin>=62&&Math.abs(h.y-25)>4&&h.i<3;if(!say9&&(m.b<.35||q.r.fin<56)||hd<15)return false;if(say9&&!(q.slT>0)&&((q.slC||0)>(A.clk9||0)||hhBusy(q)))return false;")
r("q.slT=5;q.sl9=1;","q.slT=say9?3.4:5;q.sl9=1;q.slC=(A.clk9||0)+(say9?8+R()*5:5);if(say9)hhTake(q,1.4);")
r("  if(clk<2.6&&d<30){d<7?","  /* the big has his man sealed: throw it in there */\n  if(cm&&!su&&!late&&h.i<3&&!p&&!A.pr){const z=A.P.find(q=>q.team===1&&q!==h&&q.slT>0&&q.slT<4.4&&Math.hypot(rim-q.x,25-q.y)<9.8&&Math.hypot(q.vx,q.vy)<5);if(z){const r9=arcRead(h,z);if(r9.r<.52&&R()<.42+h.r.pas/400){A.lf9=h;A.pk=\"b\";arcPassTo(h,z);A.pk=null;return;}}}\n  if(clk<2.6&&d<30){d<7?")
# ---------- how it looks ----------
r("q.ttT=0;const w=q.ttT>0?1:0;","q.ttT=0;const w=q.ttT>0||q.ig?1:0;")
r("const tt=ttHold(q,dt,sp,S&&S.ov);{","const tt=ttHold(q,dt,sp,S&&S.ov);{/* the post: low and wide, leaning back into him */const w8=(q.post||q.ig)&&!(q.mvT>0)&&!(q.z>0)?1:0;q.igW=(q.igW||0)+(w8-(q.igW||0))*(1-Math.exp(-dt*7));if(q.igW<.02)q.igW=0;if(q.igW){o.wd=Math.max((o.wd||0)*.5,(.86-.42*clamp((sp-1)/3,0,1))*q.igW);o.cr=Math.max(o.cr,2.5*q.igW);o.ln=(q.ig?.16:-.17-.36*(q.igB||0))*q.igW;}")
r("if(tt>.02&&!(q.mvT>0)){const s9=","if(tt>.02&&q.ig){o.ik={L:[-.34,.60*H,.86],R:[.34,.60*H,.86],eL:[-1,.02,.05],eR:[1,.02,.05],dL:[.35,.6,.65],dR:[-.35,.6,.65],w:tt};}else if(q.igW>.05&&!(q.mvT>0)&&!(S&&S.ov)){/* off arm keeps the defender away from the ball */o.ik=q.sd>0?{L:[-1.10,.52*H,-.42],eL:[-.9,-.1,-.6],w:.85*q.igW}:{R:[1.10,.52*H,-.42],eR:[.9,-.1,-.6],w:.85*q.igW};}else if(tt>.02&&!(q.mvT>0)){const s9=")
r("else if(q.pdf9&&q.z<=0){o.set=\"def\";o.low=.35;o.cr=Math.max(o.cr,.95);o.ik={L:[-.26,.68*H,.98],R:q===A.P[A.ctrl]&&A.hu?[.7,1.2*H,.5]:[.95,.72*H,.75],eL:[-.95,-.15,.2],dL:[.85,.25,.3],w:.92};}","""else if(q.igu>0&&!off&&q.z<=0&&live){/* straight up, no foul */o.set="def";o.low=.12;o.cr=Math.max(o.cr,.35);o.wd=.6;const s8=(q.i+q.team)%2?.10:0;o.ik={L:[-.55,(1.16-s8)*H,.42],R:[.55,(1.06+s8)*H,.42],eL:[-.9,-.1,.1],eR:[.9,-.1,.1],dL:[0,1,.1],dR:[0,1,.1],w:.95,ez:14};}
   else if(q.pdf9&&q.z<=0){/* forearm in his back, other hand looking for the ball */o.set="def";o.low=.35;o.cr=Math.max(o.cr,2.5);o.wd=1.1;o.ln=.15+.10*(h&&h.igB||0);o.ik={L:[-.05,.47*H,1.30],R:q===A.P[A.ctrl]&&A.hu?[.7,1.2*H,.5]:[1.35,.50*H,1.15],eL:[-1,-.25,-.1],eR:[.8,-.5,-.2],dL:[.95,.15,.2],w:.92};}""")
r("{o.cr=Math.max(o.cr,.9);const u=(q.slS||1)*dirOf(q.team)>0;o.ik=u?{L:[-.95,1.0*H,.8],R:[1.1,.6*H,-.1],w:.9}:{R:[.95,1.0*H,.8],L:[-1.1,.6*H,-.1],w:.9};}","{o.cr=Math.max(o.cr,2.3);o.wd=1.1;o.ln=-.12;const u=(q.slS||1)*dirOf(q.team)>0;o.ik=u?{L:[-.85,.86*H,1.25],R:[1.15,.50*H,-.35],eL:[-.8,-.4,.1],eR:[.9,-.1,-.6],w:.92}:{R:[.85,.86*H,1.25],L:[-1.15,.50*H,-.35],eR:[.8,-.4,.1],eL:[-.9,-.1,-.6],w:.92};}")
r(" if(lean)for(const[b,w]of"," st.ln9=sm(st.ln9||0,o.mode==='loco'?o.ln||0:0,10);if(Math.abs(st.ln9)>.004)lean+=st.ln9;\n if(lean)for(const[b,w]of")
r("if(q.post&&has&&!shooting&&!(q.mvT>0))want=","if(q.post&&has&&!q.ig&&!shooting&&!(q.mvT>0))want=")
# knees go out over the feet when he widens his base
r("function hpLeg(st,S,T){const {BI}=HP,","function hpLeg(st,S,T,kx){const {BI}=HP,")
r("p=g3V.add(p,fw,1.2);const dt=p[0]","p=g3V.add(p,fw,1.2);if(kx)p[0]+=kx;const dt=p[0]")
r("if(o.wd){/* feet under his shoulders, one a little ahead */const s9=a[0]<b[0]?-1:1,","let kx9=0;if(o.wd){/* feet under his shoulders, one a little ahead */const s9=a[0]<b[0]?-1:1;kx9=s9*o.wd*3.4;const ")
r("P.h[1]-=cr;hpFK(P,st);hpLeg(st,\"Left\",a);hpLeg(st,\"Right\",b);P.h[1]+=cr;","P.h[1]-=cr;hpFK(P,st);hpLeg(st,\"Left\",a,kx9);hpLeg(st,\"Right\",b,-kx9);P.h[1]+=cr;")
# throw it inside more often
r("if(u<(t?.38:.25)){arcCallScreen","if(u<(t?.34:.25)){arcCallScreen");r("if(t&&u<.60){/* throw it inside */","if(t&&u<.70){/* throw it inside */")
r("if(b&&b.v>.8){h.pT=0;h.post=false;h.ps9=0;arcPassTo(h,b.q);return true;}}\n if(h.mvT>0)","if(b&&b.v>(A.cls?.97:.8)){h.pT=0;h.post=false;h.ps9=0;arcPassTo(h,b.q);return true;}}\n if(h.mvT>0)")
r("if(Z&&Z.e&&Z.e.r.fin>=64){arcRun('post',1);return;}","if(Z&&Z.e&&Z.e.r.fin>=58){arcRun('post',1);return;}")
r("&&(h.r.fin>=(MQ.b>.35?56:64)||p&&p.k===\"post\"&&p.R.e===h)&&","&&(h.r.fin>=(MQ.b>.35?56:59)||p&&p.k===\"post\"&&p.R.e===h)&&")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok inside")
