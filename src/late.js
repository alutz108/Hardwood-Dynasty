/* ============ the last minute: score, clock and what a coach would do ============ */
const LATE_O={auto:["Auto","Your team holds for the last shot when you're tied or ahead, and hunts a three when you need one."],hold:["Hold for last shot","Nobody runs anything until about 9 seconds are left. Then your best scorer gets it."],quick:["Go quick","First good shot. Use it when you're down two scores."],three:["Get a three","Plays for your shooters. They won't look for a two."]};
const LATE_D={auto:["Auto","Stays on shooters when you're up three. Nobody fouls unless you do it."],str:["Straight up","Guard your man and get one stop."],no3:["No threes","Stay glued to shooters and let them have a two."],foul:["Foul now","The man closest to the ball fouls right away to stop the clock."],up3:["Foul up 3","In the bonus, foul before they can shoot a three."]};
const arcLT=k=>ARC.lt&&ARC.lt[k]||"auto";
const arcMg=t=>ARC.score[t]-ARC.score[1-t];
/* the part of the game where every trip matters */
const arcCrunch=()=>ARC.per>=2&&ARC.clock<Math.min(60,ARC.mins*9)&&Math.abs(arcMg(0))<=Math.max(4,ARC.clock*.16+3);
/* less game clock than shot clock: this is the last trip */
const arcLastTrip=()=>ARC.clock<33&&ARC.clock<=ARC.shot+.6;
function arcHoldEnd(t){const A=ARC,m=arcMg(t),c=A.clock,o=t===0?arcLT("o"):"auto";if(o==="quick"||o==="three")return false;const go=A.goT||(A.goT=t===0?9:7.6+R()*2.2);if(o==="hold")return c<=A.shot?c>go:A.shot>7;
 if(arcLastTrip()&&(A.per===1||m>=-2))return c>go;if(A.per>=2&&m>0&&c<Math.min(75,A.mins*12))return A.shot>8;return false;}
/* milk it: stand out top with the best handler, and only move it when somebody gets into him */
function arcHoldOut(h,dt,rim,d,con,sp){const A=ARC;A.hoP=(A.hoP||0)-dt;const bs=A.P.filter(q=>q.team===1&&q!==h&&!q.scr).map(q=>({q,r:arcRead(h,q)})).filter(z=>z.r.r<.22&&z.r.con>3.5).sort((a,b)=>b.q.r.drb-a.q.r.drb)[0];if(A.hoP<=0&&bs&&(con<2.3||h.i>1&&bs.q.r.drb>h.r.drb+6||A.hT>7)){A.hoP=1.4;A.lf9=h;h.dv9=0;arcPassTo(h,bs.q);return;}
 if(con<3&&R()<dt*.8)arcDrib(h,dirOf(1)*-.6,(R()-.5)*2.4);if(A.ball.h!==h)return;const y=25+clamp(h.y-25,-7,7),x=rim-dirOf(1)*(con<3?33:30);arcMove(h,x,y+Math.sin((A.clk9||0)*.9)*3,sp*(con<3?.8:.4));}
/* go now: two scores down, or a two for one */
function arcHurry(t){const A=ARC,m=arcMg(t),c=A.clock;if(t===0&&arcLT("o")!=="auto")return arcLT("o")==="quick";if(A.per>=2&&c<Math.min(60,A.mins*9)&&(m<=-4||m===-3&&c<14||m<0&&c<9))return true;return A.mins>=4&&c>33&&c<46&&A.shot>12&&(A.per===1||Math.abs(m)<=8);}
function arcNeed3(t){const A=ARC,m=arcMg(t),c=A.clock;if(t===0&&arcLT("o")!=="auto")return arcLT("o")==="three";return A.per>=2&&(m===-3&&c<15||m<-3&&m>=-6&&c<7);}
const arcE3=(t,k)=>arcNeed3(t)?(k==="three"?1.42:.42):1;
/* stay on shooters: the defense plays up and drops the doubles, then goes back to what it was doing */
function arcNo3(t){const A=ARC,m=arcMg(t),c=A.clock,d=t===0?arcLT("d"):"auto";if(A.off===t||A.per<2)return d==="no3"&&A.off!==t;return d==="no3"||d==="auto"&&m===3&&c<18;}
function arcNo3Tick(){const A=ARC;[0,1].forEach(t=>{const D=A.d[t],W=arcNo3(t),S0=A.n3||(A.n3=[null,null]);if(W&&!S0[t]&&(t===1||arcLT("d")==="no3"||!arcIsZone(D.set))){S0[t]={set:D.set,dbl:D.dbl};D.set="deny";D.dbl="off" in DDBL?"off":Object.keys(DDBL)[0];arcMen();}else if(!W&&S0[t]&&A.off!==1-t){D.set=S0[t].set;D.dbl=S0[t].dbl;S0[t]=null;arcMen();}});}
/* fouling on purpose, for both teams */
function arcFoulPlan(t){const A=ARC,h=A.ball.h,m=arcMg(t),c=A.clock;if(!h||h.team===t||A.state!=="live"||A.ft||c<1)return false;const up3=()=>m===3&&c<8&&A.tf[t]+1>=arcBN()[0]&&A.crossed&&Math.hypot(h.x-rimOf(h.team),h.y-25)>21&&h.z<=0&&!(h.team===0&&A.aDown);
 if(t===0){const d=arcLT("d");return d==="foul"?true:d==="up3"&&up3();}if(A.per<2)return false;if(up3()){if(A.f3===undefined)A.f3=R()<.55;return A.f3;}const lim=Math.min(45,A.mins*7);return m<0&&-m<=Math.max(4,c*.34+3)&&c<=lim&&!(c>A.shot+14);}
function arcMustFoul(dt){const A=ARC,h=A.ball.h;A.mf9=null;for(const t of[0,1]){if(!h||h.team===t||!arcFoulPlan(t))continue;let D=arcNearest(h,t);if(t===0&&D===A.P[A.ctrl]&&arcD2(D,h)>4)D=A.P.filter(q=>q.team===0&&q!==D).sort((a,b)=>arcD2(a,h)-arcD2(b,h))[0]||D;A.mf9=D;if(D&&arcD2(D,h)<3.6&&h.z<=0&&R()<dt*1.8){A.flB=D;arcSay(`${arcName(D)} fouls on purpose.`);arcFoul(t,h,"int");}return;}}
/* the other coach saves a timeout for this */
function arcLateTO(){const A=ARC,m=arcMg(1);return A.per>=2&&A.tos[1]>0&&A.clock<=Math.min(32,A.mins*6)&&A.clock>1.4&&m<=0&&m>=-6&&!(A.lto&&A.lto-A.clock<7);}
function arcLateTOSay(){const A=ARC;A.tos[1]--;A.lto=A.clock;A.mk9=0;A.rn=[0,0];A.leg=A.leg.map(v=>Math.min(1,v+.25));arcRest(.14);arcSfx("whistle");const m=arcMg(1);arcSay(`${A.o.name} uses a timeout to set up ${m===0?"the last shot":m===-3?"a three":"a play"}.`,"TIMEOUT");if(A.gl)A.gl.exT=1;}
function arcLateTick(dt){const A=ARC,b=A.ball,h=b.h;arcNo3Tick();if(A.lhP!==A.poN){A.lhP=A.poN;A.goT=0;A.lhW=0;if(h&&h.team===1&&A.brk<=0)A.toW=.35;}if(A.toW>0&&h&&h.team===1){A.toW-=dt;if(A.toW<=0&&A.clock<13&&h.z<=0&&arcLateTO()){const x=h.x,y=h.y;arcOut(1,x,y,{cut:1,wait:1.4});arcLateTOSay();return true;}}
 /* time to go: call the play */
 if(h&&A.crossed&&arcLastTrip()){const H=arcHoldEnd(h.team);if(A.lhW&&!H){A.plT=0;A.pcT=99;if(h.team===0&&arcLT("o")!=="quick")A.goN=1.6;}A.lhW=H?1:0;}if(A.goN>0)A.goN-=dt;return false;}
/* ---- your assistant's read of it, one line */
function arcAdvice(){const A=ARC,m=arcMg(0),c=Math.ceil(A.clock),off=(A.state==="dead"&&A.nx!==null&&A.nx!==undefined?A.nx:A.off)===0,last=arcLastTrip(),u=m>0?`Up ${m}`:m<0?`Down ${-m}`:"Tied",bon=A.tf[0]+1>=arcBN()[0],fb=GP.use?`${gpAct("mod")} + ${gpAct("steal")}`:"press B, then Foul now";
 if(A.per===1){if(!last||c<1||!off)return null;return c>10?"Last shot of the half. Hold it and go at 9.":c>3?"Go now.":"Shoot it!";}if(!arcCrunch()||c<1)return null;
 if(off){if(c<=3)return m>0?null:"Shoot it!";if(m>0)return `${u}. Use the clock and make them foul you.`;if(m===0)return last?(c>10?"Tied. Hold for the last shot and go at 9.":"Go now. Get it to your scorer."):"Tied. Take a good one.";if(m>=-2)return last?(c>12?`${u}. One good shot wins it. Go by 10.`:"Go now. Attack the rim."):`${u}. No rush, get a good look.`;if(m===-3)return c<16?"Down 3. You need a three.":"Down 3. Quick two or a clean three.";return `${u}. Two scores, so go fast.`;}
 if(m>=1&&m<=2)return `${u}. One stop. Don't foul.`;if(m===3)return c<9&&bon?"Up 3. Foul before they shoot, or don't let a three go up.":"Up 3. No threes.";if(m>3)return `${u}. No threes and no fouls.`;if(m===0)return "Tied. One stop.";return last||m<-3?`${u}. Foul now: ${fb}.`:`${u}. Get a stop. You have time.`;}
function arcTips(){if(UI.tips9===undefined)UI.tips9=lsGet("hdTips")!=="0";return UI.tips9;}
function arcLateHud(c,g){const A=ARC;if(!arcTips()||A.result||A.ft||A.state==="tip")return;const s=arcAdvice();if(!s)return;const sm=g.cw<600,px=sm?13:17,go=A.goN>0||/^(Go now|Shoot)/.test(s);c.font=g3Font(800,px);const w=Math.min(g.cw-20,c.measureText(s).width+94),x=g.cw/2-w/2,y=sm?52:20,h=sm?28:34;c.globalAlpha=1;c.fillStyle="rgba(10,15,26,.92)";c.fillRect(x,y,w,h);c.fillStyle=go?"#3df08a":"#ffbd1a";c.fillRect(x,y,64,h);c.fillStyle="#14181f";c.font=g3Font(900,sm?11:13);c.textAlign="center";c.textBaseline="middle";c.fillText("BENCH",x+32,y+h/2+1);c.fillStyle="#fff";c.font=g3Font(800,px);c.textAlign="left";c.fillText(s,x+76,y+h/2+1,w-86);}
