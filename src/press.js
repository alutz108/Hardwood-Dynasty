/* ============ full-court pressure, and how to beat it ============ */
const DPRESS={off:["None","Get back and set up."],
 man:["Full-court man","Pick up everybody. Turns the dribbler and wears him down without many layups."],
 run:["Run and jump","Man press, but the next defender jumps the dribbler and they switch. Speeds up shaky guards."],
 face:["Deny the inbound","Face-guard every guard and try for a five-second call. Best late when you need the ball. A long pass over the top beats it."],
 d1211:["Diamond trap","1-2-1-1. Trap the first pass in the corner and gamble for steals. Break it and it's a layup."],
 d221:["2-2-1 slow-down","Safe zone press. Gives ground and burns shot clock more than it steals."],
 d131:["Half-court trap","1-3-1. Let them bring it up, then trap just past half court with the line as a helper."]};
const PRW={make:["After makes","Press whenever you score."],all:["Every trip","Also turn and pick them up after misses and steals. Tires you out faster."],trail:["Only when behind","Save your legs until you need it."]};
const PRC={man:.010,run:.012,face:.012,d1211:.012,d221:.006,d131:.007};
const PRSAY={man:"picks up full court",run:"is running and jumping",face:"is denying the inbound",d1211:"sets the diamond trap",d221:"shows a 2-2-1 press",d131:"is waiting to trap at half court"};
const PRTIP={man:"Clear out and let your best handler bring it up.",run:"Keep your head up. When the second man jumps, his man is open.",face:"Everyone's covered tight. Look long.",d1211:"Don't dribble into the corner. Look middle, then reverse it.",d221:"Reverse it and hit the middle.",d131:"Stay out of the corners past half court. Pass over the top."};
function arcPressing(t){const A=ARC,k=A.d[t].press;if(!A.prOn||A.off===t||k==="off")return null;if(k==="d131"){const h=A.ball.h||A.ball.pass&&A.ball.pass.to||A.ball;return mir(1-t,h.x)<64&&!A.p131?k:null;}return A.crossed?null:k;}
/* will this team press on the next inbound */
function arcWill(t){const A=ARC,D=A.d[t];if(D.press==="off")return null;if(t===0&&(UI.pwhen||"make")==="trail"&&A.score[0]>=A.score[1])return null;return D.press;}
/* after a miss or a steal only a man press can pick up in time */
function arcPrLive(off,x){const A=ARC,t=1-off,k=A.d[t].press,all=t===0?UI.pwhen==="all":A.d0.pall;A.prOn=!!(all&&(k==="man"||k==="run")&&mir(off,x)<34&&A.leg[t]>.5);A.rj=null;A.p131=0;}
/* what the press is giving up */
function arcPrMark(){const A=ARC,c=A.prC;if(!c)return;A.prC=null;const S=A.prS[c.t],z=S[c.k]||(S[c.k]={n:0,p:0,to:0});z.n++;z.p+=A.score[1-c.t]-c.s0;}
function arcPrStart(off){const A=ARC;if(!A.prS)A.prS=[{},{}];arcPrMark();A.prOn=!!arcWill(1-off);A.rj=null;A.p131=0;A.bk=null;if(A.prOn)A.prC={t:1-off,k:A.d[1-off].press,s0:A.score[off]};}
/* the last man back never lets anybody behind him */
function arcSafe(q,off,bx,by,spd){let m=null;for(const z of ARC.P)if(z.team===off&&z!==ARC.ball.h&&(!m||mir(off,z.x)>mir(off,m.x)))m=z;const dx=m?mir(off,m.x):60,x=Math.min(88,Math.max(bx+16,dx-(dx-bx>30?3.5:1))),y=m?25+(m.y-25)*.62+(by-25)*.10:25;arcGo(q,mir(off,x),y,spd*1.05);return true;}
/* getting back: first man stops the ball, second man guards the rim, everyone else runs to his man's inside shoulder */
function arcBack(q,spd){const A=ARC,b=A.ball,off=1-q.team;if(A.state!=="live"||!(A.brk>0||A.bt9>0)||arcPressing(q.team))return false;const H=b.h||b.pass&&b.pass.to;if(!H||H.team!==off)return false;const rim=rimOf(off),d=dirOf(off),L=Math.hypot(H.x-rim,H.y-25)||1;if(L<7||A.pl)return false;
 const ahead=A.P.filter(z=>z.team===q.team&&Math.hypot(z.x-rim,z.y-25)<L+1).length;if(ahead>=4&&L<34&&!(A.bt9>0))return false;
 const O=A.P.filter(z=>z.team===q.team).sort((a,c)=>Math.hypot(a.x-rim,a.y-25)-Math.hypot(c.x-rim,c.y-25)),goal=O.filter(z=>Math.hypot(z.x-rim,z.y-25)<L),stop=goal.length>1?goal.slice(0,3).sort((a,c)=>arcD2(a,H)-arcD2(c,H))[0]:goal[0]||O[0],rp=O.find(z=>z!==stop);
 if(q===stop){const help=A.P.filter(z=>z.team===off&&z!==H&&Math.hypot(z.x-rim,z.y-25)<L+3).length,g=goal.length<2&&help>0&&L>17?Math.min(L-7,11):clamp(arcD2(q,H)*.32,2.2,5);arcMove(q,H.x+(rim-H.x)/L*g+H.vx*.12,H.y+(25-H.y)/L*g+H.vy*.12,spd*1.14);return true;}
 if(q===rp){let t=null;for(const z of A.P)if(z.team===off&&z!==H){const e=Math.hypot(z.x-rim,z.y-25);if(e<20&&(!t||e<t.e))t={z,e};}const px=t?rim+(t.z.x-rim)*.55:rim-d*4,py=t?25+(t.z.y-25)*.55:25;arcMove(q,px,py,spd*1.18);return true;}
 const rest=O.filter(z=>z!==stop&&z!==rp),M=A.P.filter(z=>z.team===off&&z!==H).sort((a,c)=>Math.hypot(a.x-rim,a.y-25)-Math.hypot(c.x-rim,c.y-25)),m=M[Math.min(M.length-1,rest.indexOf(q)+1)]||M[0],e=Math.hypot(m.x-rim,m.y-25)||1;arcMove(q,m.x+(rim-m.x)/e*Math.min(e*.4,5),m.y+(25-m.y)/e*Math.min(e*.4,5),spd*1.2);return true;}
/* spots before the ball comes in: feet from their baseline, feet across */
function arcPressSpot(t,off,q){const A=ARC,k=A.d[t].press;if(k==="d221")return [[25,16],[25,34],[45,14],[45,36],[63,25]][q.i];if(k==="d1211")return [[16,20],[25,40],[25,9],[41,25],[60,25]][q.i];if(k==="d131")return [[45,25],[53,40],[53,10],[56,25],[77,25]][q.i];const m=A.P[q.man];return [[17,22],[35,41],[35,9],[8,28],[56,29]][m.i];}
function arcPressMove(q,h,off,spd){const A=ARC,t=q.team,k=arcPressing(t);if(!k)return false;const d=dirOf(off),X=x=>mir(off,x),b=A.ball,go=(x,y,s)=>{arcGo(q,X(x),y,spd*(s||1));return true;};
 if(A.state==="inbound"){const m=A.P[q.man],ib=b.h,zone=k[0]==="d";if(zone&&q.i===4)return arcSafe(q,off,8,ib.y,spd);if(zone)return go(...arcPressSpot(t,off,q),1.05);
  if(m===ib){/* his man is out of bounds: bother the pass, or roam on the point guard */
   if(k==="face"){const g=A.P.find(z=>z.team===off&&z.i===0);arcGo(q,g.x+d*2.4,g.y+(g.y>25?1.5:-1.5),spd*1.05);return true;}return go(3.4,ib.y+(25-ib.y)*.10,1.05);}
  if(k==="face"){const L=arcD2(ib,m)||1,g=mir(off,m.x)>40?-3.5:2.0;arcGo(q,m.x+(ib.x-m.x)/L*g,m.y+(ib.y-m.y)/L*g,spd*1.07);return true;}
  arcGo(q,m.x+d*2.0,m.y+(ib.y-m.y)*.08,spd*1.05);return true;}
 const bl=h||b.pass&&b.pass.to||b,bx=X(bl.x),by=bl.y,qx=X(q.x),s=by>25?1:-1,big=q.i===4;
 /* read the pass in the air */
 if(b.pass){const to=b.pass.to;if(arcNearest(to,t)===q){const u=clamp(b.pass.t/b.pass.dur,0,1),rem=(1-u)*b.pass.dur,go2=q.r.stl+q.r.spd*.5>104&&arcD2(q,to)<9&&b.pass.dur>.55,x=go2?to.x-d*1.2+(b.pass.sx-to.x)*.05:to.x+d*2.2,y=go2?to.y+(b.pass.sy-to.y)*.06:to.y+(25-to.y)*.04;arcGo(q,x+to.vx*rem*.6,y+to.vy*rem*.6,spd*(1.06+q.r.pdf/900));return true;}}
 if(k==="man"||k==="run"||k==="face"){const m=A.P[q.man];if(!m)return false;
  if(k==="run"&&h&&A.rj){const J=A.rj;if(q===J.by){const g=clamp(arcD2(q,h)*.4,1.5,5);arcGo(q,h.x+d*g+h.vx*.18,h.y+h.vy*.18,spd*1.16);return true;}if(q===J.on&&J.t>.35){const o=A.P[J.by.man];arcGo(q,o.x+(h.x-o.x)*.2,o.y+(h.y-o.y)*.2,spd*1.08);return true;}}
  if(m===h){/* turn him toward the sideline */const bt=qx<bx+1,lead=bt?.38:.12;arcGo(q,h.x+d*(bt?4:2.4)+h.vx*lead,h.y+h.vy*lead+(25-h.y)*(bt?.12:.05),spd*((bt?1.22:1.0)+(q.r.pdf-68)/600));return true;}
  if(big)return arcSafe(q,off,bx,by,spd);
  const ah=X(m.x)-bx;if(ah<-6){return go(bx+9,25+(m.y-25)*.4,1);}arcGo(q,m.x+(bl.x-m.x)*.15+d*(ah>16?2.6:1.2),m.y+(bl.y-m.y)*.15,spd);return true;}
 const L=A.P.filter(z=>z.team===t);
 if(k==="d131"){const cor=bx>46&&Math.abs(by-25)>10;if(bx<44||!h)return go(...[[Math.max(43,Math.min(50,bx+7)),25+(by-25)*.5],[53,38+(s<0?-9:0)],[53,12+(s>0?9:0)],[57,25+(by-25)*.35],[76,25+(by-25)*.2]][q.i],1);
  const w=s>0?1:2;if(q.i===0){arcGo(q,h.x-d*(cor?.6:-2.2),h.y+(cor?-s*2.0:0),spd*1.08);return true;}if(q.i===w){if(cor||Math.abs(by-25)>6){arcGo(q,h.x+d*2.0,h.y+s*.5,spd*1.12);return true;}return go(bx+7,25+s*11,1);}
  if(q.i===3)return go(bx+11,25+(by-25)*.45,1.02);if(big)return arcSafe(q,off,bx,by,spd);return go(Math.min(78,bx+15),25-s*7,1);}
 /* zone presses: anybody the ball has passed sprints home */
 if(qx<bx-5&&!(Math.abs(by-25)>12&&arcD2(q,bl)<8&&k==="d1211")){return go(Math.min(82,bx+(q.i<3?13:18)),25+[-7,8,-8,3,0][q.i],1.16);}
 if(big)return arcSafe(q,off,bx,by,spd);
 if(k==="d1211"){const edge=Math.abs(by-25)>7.5,deep=bx<40,R0=L.filter(z=>z.i!==4).sort((a,c)=>arcD2(a,bl)-arcD2(c,bl)),T=R0.slice(0,2);
  if(edge&&deep&&T.includes(q)){const tp=T[0],oth=T.find(z=>z!==q);/* one cuts off the sideline ahead, one closes from the middle */const out=(q.y-oth.y)*s>0;arcGo(q,h?h.x+d*(out?1.9:.9)+h.vx*.10:bl.x+d*1.5,h?h.y+(out?s*.7:-s*2.0)+h.vy*.10:bl.y-(out?0:s*2),spd*1.09);return true;}
  if(!edge||!deep){if(q===R0[0]){arcGo(q,bl.x+d*3.2,bl.y+(25-bl.y)*.05,spd*1.04);return true;}const r=R0.indexOf(q);return go(Math.min(66,bx+(r===1?12:r===2?14:21)),r===1?25+s*11:r===2?25-s*9:25,1.02);}
  /* the other two sit in the passing lanes: up the line and the middle */
  const li=R0.indexOf(q)===2,c=A.P.filter(z=>z.team===off&&z!==h&&X(z.x)>bx-3).sort((a,c)=>arcD2(a,bl)-arcD2(c,bl)),ln=c.filter(z=>(z.y-25)*s>6)[0],md=c.filter(z=>z!==ln)[0],m=(li?ln:md)||md||ln;if(!m)return go(bx+14,li?25+s*17:25,1);arcGo(q,m.x+(bl.x-m.x)*.34,m.y+(bl.y-m.y)*.34,spd*1.05);return true;}
 const side=s>0?1:0,trap=h&&bx>27&&Math.abs(by-25)>13;if(q.i<2){if(trap&&q.i===side){arcGo(q,h.x+d*1.5,h.y-s*1.6,spd*1.06);return true;}return go(bx+(q.i===side?5.5:8.5),q.i===side?by+(25-by)*.10:25-s*5);}
 const s2=q.i-2;if(trap&&s2===side&&bx>33){arcGo(q,h.x+d*2.2,h.y+s*1.2,spd*1.06);return true;}return go(Math.min(64,bx+(s2===side?15:20)),s2===side?25+s*13:25);}
/* run and jump: when the dribbler gets going, the next man leaves to surprise him */
function arcRunJump(dt){const A=ARC,t=1-A.off,h=A.ball.h;A.rjC=Math.max(0,(A.rjC||0)-dt);if(arcPressing(t)!=="run"||!h){if(A.rj&&!h)arcRjEnd();return;}
 if(A.rj){A.rj.t+=dt;if(A.rj.h!==h||A.rj.t>1.25){arcRjEnd();}return;}const sp=Math.hypot(h.vx,h.vy),d=dirOf(A.off),on=A.P.find(z=>z.team===t&&A.P[z.man]===h);if(!on||A.rjC>0||sp<8||h.vx*d<3)return;
 const by=A.P.filter(z=>z.team===t&&z!==on&&z.i!==4&&!(t===0&&z===A.P[A.ctrl])&&(z.x-h.x)*d>1&&arcD2(z,h)<18).sort((a,b)=>arcD2(a,h)-arcD2(b,h))[0];if(!by)return;A.rj={by,on,h,t:0};A.rjC=2.4;arcSfx("squeak");if(h.team===0)arcSay(`${arcName(by)} is jumping you! His man is open.`);}
function arcRjEnd(){const A=ARC,J=A.rj;A.rj=null;if(!J||A.crossed)return;const a=J.by.man;J.by.man=J.on.man;J.on.man=a;}
/* ---- breaking it */
const OBRKS={auto:["Read the press","Your team picks the right answer to whatever they show."],pass:["Pass through it","One man behind the ball, one in the middle, one up the line, one deep."],clear:["Clear it out","Everybody leaves. Your best handler takes his man one on one."],deep:["Throw over it","Two men run long and look for the layup behind the press."]};
function arcBkSty(off){const A=ARC,k=A.d[1-off].press,u=off===0?UI.obrk||"auto":"auto";if(u!=="auto")return u;return k==="man"?"clear":k==="face"?"deep":"pass";}
function arcBkSpots(off){const A=ARC,b=A.ball,H=b.h||b.pass&&b.pass.to||b,bx=mir(off,H.x),k=arcBkSty(off),B=A.bk||(A.bk={s:H.y>25?1:-1,g:{}});if(Math.abs(H.y-25)>5)B.s=H.y>25?1:-1;const s=B.s,min=A.crossed?50:4,hot=A.P.filter(z=>z.team!==off&&arcD2(z,H)<7).length>1;
 const S={rev:[Math.max(min,bx-(A.crossed?1:6)),25-s*7],mid:[Math.max(min+3,bx+13),25-s*1],side:[Math.max(min+4,bx+16),25+s*20.5],deep:[Math.min(86,Math.max(62,bx+34)),25-s*15]};
 if(k==="clear"&&!hot){S.rev=[Math.max(min,bx-2),25-s*17];S.mid=[Math.max(56,bx+20),25-s*3];S.side=[Math.max(62,bx+22),25+s*21];S.deep=[85,25-s*16];}else if(k==="deep"&&!A.crossed){S.deep=[86,25-s*13];S.side=[Math.max(58,bx+28),25+s*19];}return S;}
/* right man for each job, decided when the ball changes hands */
function arcBkRole(q,off){const A=ARC,b=A.ball,H=b.h||b.pass&&b.pass.to;if(!A.bk)arcBkSpots(off);const B=A.bk;if(B.h!==H||!B.r){B.h=H;const S=arcBkSpots(off),M=A.P.filter(z=>z.team===off&&z!==H);B.r=new Map();const sk={rev:z=>z.r.pas*.10+z.r.drb*.06,mid:z=>z.r.pas*.12+((z.p.ht||78)-76)*.8,side:z=>z.r.drb*.08+z.r.pas*.05,deep:z=>z.r.spd*.06+z.r.fin*.08};for(const r of["rev","mid","side","deep"]){let best=null,bv=1e9;for(const z of M){const p=S[r],v=Math.hypot(mir(off,z.x)-p[0],z.y-p[1])*.8-sk[r](z);if(v<bv){bv=v;best=z;}}if(best){B.r.set(best,r);M.splice(M.indexOf(best),1);}}B.g={};}return B.r.get(q);}
/* slide to the gap the defense is leaving */
function arcBkMove(q,off,spd,dt){const A=ARC;if(!arcPressing(1-off)||A.state!=="live")return false;const r=arcBkRole(q,off);if(!r)return false;const S=arcBkSpots(off)[r],B=A.bk,H=A.ball.h||A.ball.pass&&A.ball.pass.to||A.ball,g=B.g[r]||(B.g[r]={t:0,x:0,y:0});g.t-=dt;
 if(g.t<=0&&r!=="deep"){g.t=.28;let bs=-1e9;for(const dx of[-5,0,5])for(const dy of[-6,0,6]){const p={x:mir(off,clamp(S[0]+dx,A.crossed?49:3,88)),y:clamp(S[1]+dy,3,47)},c=Math.min(...A.P.filter(z=>z.team!==off).map(z=>arcD2(z,p))),v=Math.min(c,9)-arcLaneRisk(H,p,70,off)*7-Math.hypot(dx,dy)*.22-(dx===g.x&&dy===g.y?-1.2:0);if(v>bs){bs=v;g.nx=dx;g.ny=dy;}}g.x=g.nx;g.y=g.ny;}
 arcMove(q,mir(off,clamp(S[0]+g.x,A.crossed?49:3,88)),clamp(S[1]+g.y,2.5,47.5),spd*(r==="deep"?1.15:1.08));return true;}
/* getting it in bounds */
function arcInbSpot(q,off,t){const A=ARC,k=A.d[1-off].press,sty=arcBkSty(off),e=Math.max(0,.9-A.timer);if(k==="face"){/* stack at the elbow, then break */const c=e<.75?[[19,25],[21.5,25],[24,25],0,[26.5,25]]:[[8,12],[13,40],[44,11],0,[72,29]];return e<.75?c[q.i]:e<2.6?c[q.i]:[[14,37],[6,18],[30,25],0,[84,20]][q.i];}
 if(k[0]==="d")return [[9,17],[14,41],[31,25],0,[60,14]][q.i];if(sty==="deep")return [[12,20],[40,43],[62,10],0,[84,25]][q.i];return [[11,22],[17,40],[48,10],0,[60,32]][q.i];}
function arcInbRead(ib){const A=ARC,off=ib.team,u=off===0?arcKeyDir2():{m:0};let best=null;for(const q of A.P){if(q.team!==off||q===ib)continue;const con=arcContest(q),D=arcD2(q,ib),r=arcLaneRisk(ib,q,ib.r.pas,off),ah=mir(off,q.x);if(D>62)continue;let v=.42+clamp((con-2.2)/5,-.3,.55)-r*.9-(D>26?(D-26)*.006:0)+(q.r.drb-66)*.006+(q.i===0?.12:0)+(ah>45&&con>8?.45:0);if(u.m)v+=((q.x-ib.x)*u.x+(q.y-ib.y)*u.y)/(D||1)*1.1;if(!best||v>best.v)best={q,v,con,r,D};}return best;}
function arcInbTick(dt){const A=ARC,ib=A.ball.h;if(!A.prOn||!ib)return false;const e=.9-A.timer;/* seconds since he got it */
 if(e>=5){arcSfx("whistle");arcSay(`Five seconds! ${ib.team===0?A.o.name:A.u.name} ball.`,"FIVE SECONDS");const t=1-ib.team;if(A.prC){const S=A.prS[t],z=S[A.prC.k]||(S[A.prC.k]={n:0,p:0,to:0});z.to++;}A.state="dead";A.timer=1.2;A.nx=null;A.next=()=>arcHalfSet(t);return true;}
 if(ib.team===1&&e>.8){const b=arcInbRead(ib);if(b&&b.v>(e<1.6?.42:e<3?.28:e<4.3?.12:-9)){arcDoInbound();return true;}if(e>3.4&&A.tos[1]>0&&(!b||b.v<.05)&&R()<dt*3){arcCpuTO();return true;}}return false;}
function arcCpuTO(){const A=ARC;A.tos[1]--;A.leg=A.leg.map(v=>Math.min(1,v+.25));arcSfx("whistle");arcSay(`${A.o.name} calls timeout to get out of the press.`,"TIMEOUT");A.state="dead";A.timer=1;A.nx=null;A.next=()=>arcHalfSet(1);}
/* the computer's ball handler against pressure */
function arcPressCpu(h,dt,sp){const A=ARC,off=h.team;if(!arcPressing(1-off))return false;const d=dirOf(off),bx=mir(off,h.x),D=A.P.filter(z=>z.team!==off),near=D.filter(z=>arcD2(z,h)<4.8).length,soon=D.filter(z=>{const L=arcD2(z,h)||1;return L<11&&((h.x-z.x)*(z.vx-h.vx)+(h.y-z.y)*(z.vy-h.vy))/L>3;}).length,trap=near>1,calm=clamp((h.r.pas+h.r.drb-110)/70,0,1);
 A.trT=trap?(A.trT||0)+dt:Math.max(0,(A.trT||0)-dt*2);h.bk9=(h.bk9||0)-dt;
 if(h.bk9<=0){h.bk9=.13+(1-calm)*.16+R()*.10;let b=null;for(const q of A.P){if(q.team!==off||q===h)continue;const con=arcContest(q),r=arcLaneRisk(h,q,h.r.pas+(trap?-6:0),off),qx=mir(off,q.x),L=arcD2(q,h);if(L>52)continue;const past=D.filter(z=>mir(off,z.x)>qx).length;let v=.40-(L>25?(L-25)*(trap?.034:.020)*(1.5-h.r.pas/140):0)+clamp((qx-bx)/40,-.3,1)*.55+clamp((con-3)/6,-.45,.9)*.45-r*1.25+(q.r.drb-66)*.009+(past<=1&&con>5?.3:0)+(R()-.5)*(1-calm)*.35;if(!b||v>b.v)b={q,v,L,r};}
  const need=(trap?.36:soon>1||soon&&near?.50:.74)-A.trT*.45-(A.bc<3&&!A.crossed?.25:0);if(b&&b.v>need&&A.hT>.18+(1-calm)*.2){A.pk=b.L>27||b.L>20&&(trap||b.r>.15)?"l":trap&&b.L<14?"b":null;arcPassTo(h,b.q);A.pk=null;A.trT=0;return true;}
  if(A.trT>1.3&&A.tos[1]>0&&R()<.30){arcCpuTO();return true;}
  /* pick a lane to dribble: ahead, open floor, away from the corners */
  let bs=-1e9,ba=h.ba9||0;for(const a of[0,.45,-.45,.95,-.95,1.5,-1.5,2.6,-2.6]){const ux=Math.cos(a)*d,uy=Math.sin(a),x=h.x+ux*8,y=h.y+uy*8;if(y<2.5||y>47.5||mir(off,x)<2||A.crossed&&mir(off,x)<49)continue;let c=9;for(const z of D){const zx=z.x+z.vx*.25,zy=z.y+z.vy*.25;c=Math.min(c,Math.hypot(zx-x,zy-y),Math.hypot(zx-h.x-ux*4,zy-h.y-uy*4)*1.35);}const ed=Math.abs(y-25),v=Math.cos(a)*1.25+Math.min(c,8)/8*2.1-(ed>15?(ed-15)*.09:0)-(Math.abs(a-ba)<.1?-.35:0);if(v>bs){bs=v;h.ba9=a;}}
  if(near&&!trap&&R()<.10+(h.r.drb-55)/220){arcDrib(h,Math.cos(h.ba9)*d,Math.sin(h.ba9),R()<(h.r.drb-68)/140?"spin":undefined);if(A.ball.h!==h)return true;}}
 const a=h.ba9||0;arcMove(h,h.x+Math.cos(a)*d*9,clamp(h.y+Math.sin(a)*9,3,47),sp*(trap?.8:near?1.02:1.2));return true;}
/* the other coach picks a press that fits his team, and drops one that isn't working */
function arcPrPick(){const A=ARC,av=(t,k,n)=>A.P.filter(q=>q.team===t&&q.i<(n||3)).reduce((a,q)=>a+q.r[k],0)/(n||3),qk=av(1,"spd")-68,st=av(1,"stl")-62,sh=68-av(0,"drb"),ps=68-av(0,"pas"),V={man:av(1,"pdf")-68+qk*.4,run:qk+sh*.7+2,d1211:st*.8+ps*.9+sh*.4,d221:3-qk*.5,d131:((av(1,"blk",5)-60)*.4+ps*.5)};const S=A.prS?A.prS[1]:{};for(const k in V){const z=S[k];if(z&&z.n>=2)V[k]-=(z.p/z.n-1.0)*9*Math.min(1,z.n/4)-z.to/z.n*8;V[k]+=(((A.o.id||1)*({man:3,run:7,d1211:11,d221:13,d131:17})[k])%7)-3;}return Object.keys(V).sort((a,b)=>V[b]-V[a])[0];}
/* on-screen help against pressure */
function arcPrHud(c,g,me){const A=ARC;if(A.dm)return;const small=g.cw<600,pill=(t,x,y,bg,fg,z)=>{c.font=g3Font(900,z||13);const w=c.measureText(t).width+14,h=(z||13)*1.5;x=clamp(x,w/2+4,g.cw-w/2-4);c.fillStyle=bg;c.fillRect(x-w/2,y-h/2,w,h);c.fillStyle=fg;c.textAlign="center";c.textBaseline="middle";c.fillText(t,x,y+.5);};
 if(A.state==="inbound"&&A.off===0&&A.prOn){const e=.9-A.timer;if(e>1.6)pill(`${Math.max(1,Math.ceil(5-e))} TO INBOUND`,g.cw/2,24,e>3.5?"#ff5a4a":"rgba(8,12,20,.85)","#fff",small?14:17);}
 const k=arcPressing(1-A.off);if(!k||A.state!=="live"&&A.state!=="inbound")return;if(A.off===0){if(A.state==="live"){pill(DPRESS[k][0].toUpperCase(),g.cw/2,22,"rgba(8,12,20,.85)","#ffd675",small?13:15);}
  if(A.state==="live"&&A.ball.h===me&&me.tp){const n=A.P.filter(z=>z.team&&arcD2(z,me)<8.5);if(n.length>1){const p=g3Pt([me.rx,me.tp+2.2,me.ry]);if(p[2]>0)pill("TRAP! MOVE IT",p[0],Math.max(48,p[1]-16),"#ff5a4a","#fff",small?13:15);}
   A.P.forEach(q=>{if(q.team||q===me||q.rx===undefined)return;const con=arcContest(q),r=arcLaneRisk(me,q,me.r.pas,0),ok=con>(q.op9>.5?5:6.2)&&r<.24&&arcD2(q,me)<50;q.op9=clamp((q.op9||0)+(ok?.12:-.10),0,1);if(q.op9<.5)return;const pt=g3Pt([q.rx,(q.tp||7)+.4,q.ry]);if(pt[2]<=0)return;pill("OPEN",pt[0],Math.max(48,pt[1]-36),"#3df08a","#0b1a10");});}}
 else if(A.state==="live"&&A.ball.h){const n=A.P.filter(z=>z.team===0&&arcD2(z,A.ball.h)<5).length;if(n>1)pill("TRAPPED",g.cw/2,22,"#3df08a","#0b1a10",small?13:15);}}
