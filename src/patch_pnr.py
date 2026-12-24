import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
i=s.index("function arcCallScreen(h){");j=s.index("coming to set a screen.`);}",i)+len("coming to set a screen.`);}")
s=s[:i]+'''/* ============ pick and roll ============ */
const PNR={auto:"Auto",drop:"Drop",switch:"Switch",hedge:"Hedge",blitz:"Blitz",under:"Go under"};
const arcD2=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);
function arcMen(){ARC.P.forEach(q=>q.man=q.team===0?5+q.i:q.i);}
/* how the defense plays it: the coach's scheme first, then the matchup */
function arcCov(h,sc,dh,ds){const A=ARC,tm=dh.team;if(A.sch[tm]!=="man")return null;if(tm===0&&A.pnr0&&A.pnr0!=="auto")return A.pnr0;const st=styleOf(tm?A.o:A.u).def,r=R(),even=Math.abs((dh.p.ht||78)-(ds.p.ht||80))<=3;if(st==="Switch everything")return r<.85?"switch":"hedge";if(st==="Pack line")return h.r.thr<66&&r<.5?"under":"drop";if(h.r.thr<58)return r<.6?"under":"drop";if(even&&r<.5)return "switch";if(sc.r.thr>=74)return r<.5?"switch":"hedge";if(h.r.thr>=80||h.r.mid>=84)return r<.35?"blitz":r<.75?"hedge":"drop";return r<.62?"drop":r<.92?"hedge":"switch";}
function arcCallScreen(h,dir){const A=ARC;if(A.pr&&A.pr.h===h&&(A.pr.ph==="go"||A.pr.ph==="set")){if(h.team===0){A.pr.pop=!A.pr.pop;arcSay(`${arcName(A.pr.s)} will ${A.pr.pop?"pop out for a jumper":"roll to the rim"}.`);}return;}
 const rim=rimOf(h.team),L=Math.hypot(rim-h.x,25-h.y)||1,F=[(rim-h.x)/L,(25-h.y)/L],N=[-F[1],F[0]];const mates=A.P.filter(q=>q.team===h.team&&q!==h&&!q.cut).sort((a,b)=>((b.i>=3?7:0)-arcD2(b,h)/7)-((a.i>=3?7:0)-arcD2(a,h)/7));const sc=mates[0];if(!sc)return;let dh=A.P.find(z=>z.team!==h.team&&A.P[z.man]===h)||arcNearest(h,1-h.team),ds=A.P.find(z=>z.team!==h.team&&A.P[z.man]===sc&&z!==dh)||A.P.filter(z=>z.team!==h.team&&z!==dh).sort((a,b)=>arcD2(a,sc)-arcD2(b,sc))[0];
 /* side: where you point, otherwise the side with more room */
 let sd=0;if(dir&&dir.m){const l=dir.x*N[0]+dir.y*N[1];if(Math.abs(l)>.35)sd=Math.sign(l);}if(!sd){const room=k=>Math.min(...A.P.filter(z=>z!==h&&z!==dh&&z!==sc&&z!==ds).map(z=>Math.hypot(z.x-(h.x+F[0]*6+N[0]*9*k),z.y-(h.y+F[1]*6+N[1]*9*k))))-(Math.abs(h.y+N[1]*9*k-25)>21?8:0);sd=room(1)>=room(-1)?1:-1;}
 sc.scr={ph:"go",t:3,d:dh};A.cutT=Math.max(A.cutT||0,3.5);A.pr={h,s:sc,dh,ds,sd,N:N.map(v=>v*sd),F,ph:"go",t:0,rt:0,cov:arcCov(h,sc,dh,ds),pop:sc.r.thr>=70&&(sc.r.thr>sc.r.dnk-4||R()<.4),tag:null};if(h.team===0)arcSay(`${arcName(sc)} comes to set the screen. ${A.pr.pop?"He'll pop.":"He'll roll."}`);}
function arcPrEnd(){const A=ARC,p=A.pr;if(!p)return;if(p.s.scr)p.s.scr=null;A.pr=null;}
/* one place that watches the play develop */
function arcPrTick(dt){const A=ARC,p=A.pr,b=A.ball;if(!p)return;p.t+=dt;const live=A.state==="live"&&A.off===p.h.team;if(!live||p.t>8||p.ph!=="roll"&&b.h!==p.h||p.ph==="roll"&&p.rt>3){arcPrEnd();return;}
 const {h,s:sc,dh,ds,N}=p,rim=rimOf(h.team),L=Math.hypot(rim-h.x,25-h.y)||1,F=[(rim-h.x)/L,(25-h.y)/L];
 if(p.ph==="go"){const tx=dh.x+N[0]*1.9+(h.x-dh.x)*.22,ty=dh.y+N[1]*1.9+(h.y-dh.y)*.22;p.tx=tx;p.ty=clamp(ty,2,48);if(Math.hypot(sc.x-tx,sc.y-ty)<1.1||p.t>2.6){p.ph="set";p.st=0;p.sx=sc.x;p.sy=sc.y;}}
 else if(p.ph==="set"){p.st+=dt;const rx=h.x-sc.x,ry=h.y-sc.y,la=rx*N[0]+ry*N[1],fw=rx*F[0]+ry*F[1],near=Math.hypot(rx,ry);const slip=(p.cov==="hedge"||p.cov==="blitz")&&p.st>.25&&arcD2(ds,h)<4.2&&sc.r.pas+sc.r.spd>118&&R()<dt*.7;
  if(la>.5&&near<7||slip||p.st>2.6||la<-5&&fw>1){p.ph="roll";p.rt=0;p.slip=slip;p.used=la>.5&&!slip;if(slip&&h.team===0)arcSay(`${arcName(sc)} slips the screen!`);if(p.used&&near<3.6&&p.cov!=="under"&&p.cov!=="switch"&&arcD2(dh,sc)<3.4&&!(dh.stuck>0)){const q=clamp(.66+((sc.p.ht||80)-(dh.p.ht||76))*.02+(sc.r.idf-dh.r.pdf)/170,.35,1.25);dh.stuck=q;if(h.team===0)arcSay(`${arcName(sc)} wipes out ${arcName(dh)} with the screen!`);}
   if(p.cov==="switch"&&!p.sw){p.sw=1;const a=dh.man;dh.man=ds.man;ds.man=a;const gap=(ds.p.ht||80)-(h.p.ht||75);if(h.team===0)arcSay(gap>=5?"They switch it. You have a big on you: attack!":"They switch the screen.");}}}
 else p.rt+=dt;}
function arcOpenRoll(){const A=ARC,p=A.pr;if(!p||p.ph!=="roll"||p.rt<.25)return false;const d=Math.min(...A.P.filter(z=>z.team!==p.s.team).map(z=>arcD2(z,p.s)));return d>(p.pop?5:3.7);}
/* the screener */
function arcPrScreener(q){const A=ARC,p=A.pr;if(!p||p.s!==q)return false;const off=q.team,rim=rimOf(off),spd=arcSpd(q);if(p.ph==="go"){arcMove(q,p.tx===undefined?p.dh.x:p.tx,p.ty===undefined?p.dh.y:p.ty,spd*1.12);return true;}
 if(p.ph==="set"){if(q.scr)q.scr.ph="set";arcSteer(q,0,0);return true;}if(q.scr)q.scr.ph="roll";const N=p.N;if(p.pop&&!p.slip){const a=Math.atan2(q.y-25,q.x-rim),R0=q.r.thr>=62?24.1:16.5;if(p.px===undefined){let ang=Math.atan2(p.sy-25,(p.sx-rim)*-dirOf(off));const turn=-(N[1]>0?1:-1)*.42;ang=clamp(ang+turn,-1.15,1.15);p.px=rim-dirOf(off)*Math.cos(ang)*R0;p.py=clamp(25+Math.sin(ang)*R0,3,47);}arcMove(q,p.px,p.py,spd*1.05);}
 else{const deep=Math.hypot(rim-q.x,25-q.y)<5;arcMove(q,rim-dirOf(off)*(deep?2.6:3),25-N[1]*2.6,spd*(p.rt<.22?.7:1.24));}return true;}
/* the two defenders in the action, plus the weak-side man who tags the roller */
function arcPnrD(q,dt,spd,rim){const A=ARC,p=A.pr;if(!p||!p.cov||q.team===p.h.team)return false;const {h,s:sc,dh,ds,N,cov}=p,to=(a,k)=>[a.x+(rim-a.x)*k,a.y+(25-a.y)*k];
 if(q===ds&&cov!=="switch"){if(p.ph!=="roll"){if(cov==="hedge"||cov==="blitz"){if(p.ph==="set")arcMove(q,sc.x+N[0]*1.4,sc.y+N[1]*1.4,spd);else{const t=to(sc,.10);arcMove(q,t[0],t[1],spd);}}else{const t=to(sc,cov==="under"?.16:.34);arcMove(q,t[0],t[1],spd*.95);}return true;}
  if(p.slip){const t=to(sc,.25);arcMove(q,t[0],t[1],spd*1.02);return true;}
  if(cov==="blitz"&&p.rt<1.7){const L=arcD2(h,q)||1;arcMove(q,h.x+N[0]*1.7,h.y+N[1]*1.7,spd*1.1);return true;}
  if(cov==="hedge"&&p.rt<.75){const Lr=Math.hypot(rim-h.x,25-h.y)||1;arcMove(q,h.x+(rim-h.x)/Lr*2.1+N[0]*2.0,h.y+(25-h.y)/Lr*2.1+N[1]*2.0,spd*1.12);return true;}
  if(cov==="drop"||cov==="under"){const beat=arcD2(dh,h)>3.6,hd=Math.hypot(rim-h.x,25-h.y);if(beat&&hd<25&&A.ball.h===h){const gap=clamp((hd-5)*.60,2.1,9),g=to(h,Math.min(.9,gap/Math.max(gap,hd))),sh=hd>13&&!p.pop?.16:.04;arcMove(q,g[0]+(sc.x-g[0])*sh+h.vx*.10,g[1]+(sc.y-g[1])*sh+h.vy*.10,spd*1.22);if(q.z<=0&&arcD2(q,h)<4&&h.z>.15&&R()<dt*9)q.vz=13;return true;}}
  const t=to(sc,p.pop?.12:.30);arcMove(q,t[0],t[1],spd*1.08);return true;}
 if(q===dh&&cov!=="switch"){if(cov==="under"&&p.ph!=="go"&&p.rt<.7){const L=Math.hypot(rim-sc.x,25-sc.y)||1;arcMove(q,sc.x+(rim-sc.x)/L*2.6+N[0]*2.2,sc.y+(25-sc.y)/L*2.6+N[1]*2.2,spd*1.08);return true;}
  if(p.ph==="roll"){const c=A.ball.h===h?h:A.P[q.man]||h,L=Math.hypot(rim-c.x,25-c.y)||1;arcMove(q,c.x+(rim-c.x)/L*2.4+c.vx*.12,c.y+(25-c.y)/L*2.4+c.vy*.12,spd*1.10);return true;}return false;}
 if(p.ph==="roll"&&!p.pop&&p.rt>.30&&q!==dh&&q!==ds&&(cov==="blitz"||cov==="hedge"||cov==="drop")&&Math.hypot(rim-sc.x,25-sc.y)<15&&arcD2(ds,sc)>4){if(!p.tag){const c=A.P.filter(z=>z.team===q.team&&z!==dh&&z!==ds&&A.P[z.man]!==h).sort((a,b)=>Math.hypot(a.x-rim,a.y-25)-Math.hypot(b.x-rim,b.y-25))[0];p.tag=c;p.tagOk=c&&R()<.40+(c.r.idf-50)/160;}if(p.tag===q&&p.tagOk){const t=to(sc,.42);arcMove(q,t[0],t[1],spd*1.1);return true;}}
 return false;}
/* the computer's ball handler reads the coverage */
function arcPnrCpu(h,dt){const A=ARC,p=A.pr;if(!p||p.h!==h)return false;const rim=rimOf(h.team),d=Math.hypot(rim-h.x,25-h.y),N=p.N,sc=p.s,sp=arcSpd(h);if(A.shot<4)return false;if(p.ph==="go"){arcMove(h,h.x-N[0]*1.2,h.y-N[1]*1.2,sp*.3);return true;}if(p.ph==="set"){if(p.st<.22){arcSteer(h,0,0);return true;}arcMove(h,sc.x+N[0]*2.5+p.F[0]*1.6,sc.y+N[1]*2.5+p.F[1]*1.6,sp*1.2);return true;}
 const con=arcContest(h);if(d<8.4&&con>3.4||d<4.5)return false;const op=arcOpenRoll(),sd=Math.hypot(rim-sc.x,25-sc.y);p.rd=(p.rd||0)-dt;if(p.rd<=0){p.rd=.26;const shoot=()=>{A.cpuShoot=formOf(h).rt+.02;h.csJ=0;A.cpuT=.6;return true;};if(p.cov==="switch"&&p.rt>.35&&p.ds.r.spd+6<h.r.spd&&con<6&&R()<.5){A.pr=null;if(sc.scr)sc.scr=null;arcDrib(h,(R()-.5)*2,(R()-.5)*2);A.cpuT=.7;return true;}if((p.cov==="drop"||p.cov==="under")&&con>2.9&&d>9.5&&d<20.5&&p.rt>.3&&!(p.pop&&sc.r.thr>=74&&p.rt<1.3)&&R()<.10+h.r.mid/210)return shoot();const pass=k=>{A.pk=k;arcPassTo(h,sc);A.pk=null;return true;};if((A.oopCd||0)<=0&&!p.pop){const o=arcOop(h,sc);if(o&&o.open&&R()<.5){A.oopCd=38;A.oopTo={to:sc,o};return pass("l");}}
  if(op&&!p.pop&&sd<14&&(con<5||d<17)&&R()<.70)return pass("b");if(p.tag&&p.tagOk&&con<5&&R()<.5){const c=A.P[p.tag.man];if(c&&c!==h&&c!==sc&&arcD2(p.tag,c)>7){A.pk="c";arcPassTo(h,c);A.pk=null;return true;}}if(p.pop&&p.px!==undefined&&Math.hypot(sc.x-p.px,sc.y-p.py)<4.5&&Math.min(...A.P.filter(z=>z.team!==h.team).map(z=>arcD2(z,sc)))>4.2&&sc.r.thr>=62&&R()<.75)return pass("c");if((p.cov==="blitz"||con<2.6)&&p.rt>.3&&R()<.5){if(op)return pass("b");arcPassFrom(h,null);return true;}
  if(p.cov==="under"&&h.r.thr>=64&&d>21.7&&d<26.5&&con>2.7&&R()<.85||con>3.3&&(d>21.6&&d<25.5&&h.r.thr>=62&&R()<(p.cov==="under"?.75:.4)||d<19&&d>9&&R()<.12+h.r.mid/330)){A.cpuShoot=formOf(h).rt+.02;h.csJ=0;A.cpuT=.6;return true;}}
 if(d<8.4&&A.shot<14){arcPassFrom(h,null);return true;}arcMove(h,rim-dirOf(h.team)*2,25+N[1]*Math.min(7,d*.3),sp*(con<3.8&&d<17?.45:1.08));return true;}'''+s[j:]
# hooks
r("&&d>21&&d<25&&R()<.4)))","&&d>21&&d<25.8&&R()<.45)))")
r("[86,5],[86,45]];if(A.cutT===undefined)","[86,2.7],[86,47.3]];if(A.cutT===undefined)")
r("y=clamp(y+s*8,4.5,45.5);x=x<80?x-3:x-4;","y=clamp(y+s*8,2.7,47.3);x=x<80?x-3:x-4;")
r("R()<(bigIn||arcAhead(q)?.9:.6))","R()<(con<3.5&&q.r.dnk<76&&q.i<3?.12:bigIn||arcAhead(q)?.9:.6))")
r("if(q.scr){q.scr.t-=dt;const h=b.h;","if(arcPrScreener(q))return;if(q.scr){q.scr.t-=dt;const h=b.h;")
r("if(arcHelp(q,h,rim,off,spd,dt))return;","if(arcPnrD(q,dt,spd,rim))return;if(arcHelp(q,h,rim,off,spd,dt))return;")
r("function arcExtras(dt){const A=ARC,b=A.ball,me=A.P[A.ctrl];","function arcExtras(dt){const A=ARC,b=A.ball,me=A.P[A.ctrl];arcPrTick(dt);")
r("if(scrA&&c.team!==a.team&&!c.stuck){c.stuck=.8;if(a.team===0||c.team===0)arcSay(`${arcName(a)} sets the screen!`);}if(scrC&&a.team!==c.team&&!a.stuck){a.stuck=.8;if(a.team===0||c.team===0)arcSay(`${arcName(c)} sets the screen!`);}","if(scrA&&c.team!==a.team&&!c.stuck&&!(A.pr&&A.pr.ds===c))c.stuck=A.pr&&A.pr.dh===c&&(A.pr.cov===\"under\"||A.pr.cov===\"switch\")?.12:.34;if(scrC&&a.team!==c.team&&!a.stuck&&!(A.pr&&A.pr.ds===a))a.stuck=A.pr&&A.pr.dh===a&&(A.pr.cov===\"under\"||A.pr.cov===\"switch\")?.12:.34;")
r("if(A.off===0&&A.ball.h&&A.ball.h.team===0)arcCallScreen(A.ball.h);","if(A.off===0&&A.ball.h&&A.ball.h.team===0)arcCallScreen(A.ball.h,arcKeyDir2());")
r(" const rim=rimOf(1),d=Math.hypot(h.x-rim,h.y-25),con=arcContest(h);A.cpuT-=dt;A.cpuScrT-=dt;"," if(arcPnrCpu(h,dt))return;const rim=rimOf(1),d=Math.hypot(h.x-rim,h.y-25),con=arcContest(h);A.cpuT-=dt;A.cpuScrT-=dt;")
r("if(A.crossed&&A.cpuScrT<=0&&d<34&&R()<.35){arcCallScreen(h);A.cpuScrT=5;}","if(A.crossed&&A.cpuScrT<=0&&d<33&&d>15&&!(A.brk>0)&&A.shot>8&&R()<.5){arcCallScreen(h);A.cpuScrT=7+R()*4;return;}")
r("q.scr=null;q.oob=0;q.z=0;","q.scr=null;q.man=q.team===0?5+q.i:q.i;q.oob=0;q.z=0;");r("A.ball.made=0;A.nx=null;","A.ball.made=0;A.pr=null;A.nx=null;")
r("function arcTurnover(by,big,txt){const A=ARC;","function arcTurnover(by,big,txt){const A=ARC;arcPrEnd();arcMen();")
r("if(ch){A.brk=5;","if(ch){arcPrEnd();arcMen();A.brk=5;")
# a rolling big is a lob target; the roller and popper have hands ready
r("||A.brk>0)&&(to.vx*ux","||A.brk>0||A.pr&&A.pr.s===to&&A.pr.ph==='roll'&&!A.pr.pop)&&(to.vx*ux")
# markers over the screener, and mismatch call
r("if(A.off===0&&h===me&&!ic&&A.state==='live'){const o=","if(A.pr&&A.pr.s===q&&!ic&&A.off===0){const P=A.pr,op=arcOpenRoll(),tx=op?'OPEN':P.pop?'POP':'ROLL',bx=clamp(p[0],34,g.cw-34),by=p[1]-36;c.font=g3Font(900,13);const w=c.measureText(tx).width+12;c.fillStyle=op?'#3df08a':'rgba(8,12,20,.85)';c.fillRect(bx-w/2,by-9,w,18);c.fillStyle=op?'#0b1a10':'#fff';c.fillText(tx,bx,by+.5);}else if(A.off===0&&h===me&&!ic&&A.state==='live'){const o=")
# your own coverage
r("function arcCharge(){",'''function arcPnrBtn(){const A=ARC;if(!A)return;const K=Object.keys(PNR);A.pnr0=K[(K.indexOf(A.pnr0||"auto")+1)%K.length];UI.pnr0=A.pnr0;const b=document.getElementById("arcPnr");if(b)b.textContent="Screens: "+PNR[A.pnr0];const T={auto:"Your team reads each screen on its own.",drop:"Drop: the big protects the rim and gives up the mid-range.",switch:"Switch: trade men on every screen. Watch for mismatches.",hedge:"Hedge: the big jumps out, then recovers.",blitz:"Blitz: trap the ball. The roller will be open.",under:"Go under: take away the drive and give up the three."};arcSay(T[A.pnr0]);}
function arcCharge(){''')
r('if(hit(14)||hit(15))document.getElementById("arcD").click();','if(hit(14))document.getElementById("arcD").click();if(hit(15))arcPnrBtn();')
r('${row("D-pad left/right","Change your defense","Change your defense")}','${row("D-pad left","Change your defense","Change your defense")}${row("D-pad right","","How you defend screens")}')
r('"Call a screen","Double team"','"Call a screen: point the stick to pick the side, press again for roll or pop","Double team"')
r("L screen or switch,","L screen or switch (press again for roll or pop), G how you defend screens,")
r('if(k==="o"&&!e.repeat)arcCallOop();','if(k==="o"&&!e.repeat)arcCallOop();if(k==="g"&&!e.repeat)arcPnrBtn();')
r('<button class="btn sm" id="arcCamB">','<button class="btn sm arc-fs" id="arcPnr">Screens: ${PNR[UI.pnr0||"auto"]}</button><button class="btn sm" id="arcCamB">')
r('document.getElementById("arcCamB").onclick=arcCam;','document.getElementById("arcCamB").onclick=arcCam;A.pnr0=UI.pnr0||"auto";document.getElementById("arcPnr").onclick=arcPnrBtn;')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok pnr")
