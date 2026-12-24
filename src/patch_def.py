import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("/* ============ pick and roll ============ */",open("defense.js").read()+"/* ============ pick and roll ============ */")
r('.arc-bar{display:flex;','''.arc-dm{position:absolute;inset:0;z-index:20;background:rgba(4,8,16,.62);display:flex;align-items:center;justify-content:center;padding:10px}.arc-dm-in{background:#0f1a30;color:#fff;border:1px solid #36507f;border-radius:10px;padding:12px 14px;width:min(760px,100%);max-height:100%;overflow:auto;font-size:14px}.arc-dm-h{display:flex;justify-content:space-between;align-items:center;font-size:19px}.arc-dm-s{margin:4px 0 8px;color:#b9c6df;font-size:13px}.arc-dm-r{padding:7px 8px;border-radius:8px;border:1px solid transparent}.arc-dm-r.on{border-color:#ffbd1a;background:#15233f}.arc-dm-r.dim .arc-dm-c{opacity:.45}.arc-dm-n{font-weight:700;margin-bottom:5px}.arc-dm-c{display:flex;flex-wrap:wrap;gap:6px}.arc-dm-c button{background:#1b2b4b;color:#fff;border:1px solid #36507f;border-radius:6px;padding:0 11px;min-height:36px;font:inherit;font-weight:600;cursor:pointer}.arc-dm-c button.on{background:#ffbd1a;color:#14181f;border-color:#ffbd1a}.arc-dm-t{color:#b9c6df;font-size:13px;margin-top:5px;min-height:17px}.arc-dm-l{display:flex;gap:10px;align-items:center;font-size:13px;color:#b9c6df;padding:6px 8px 0;flex-wrap:wrap}.arc-dm-l i{flex:1;min-width:90px;height:8px;background:#22304a;border-radius:4px;overflow:hidden}.arc-dm-l u{display:block;height:100%}@media (pointer:coarse){.arc-dm-c button{min-height:42px}}
.arc-bar{display:flex;''')
# state
r("sch:[schemeOf(u),schemeOf(o)],","d:[UI.dcall?{...UI.dcall}:arcDBase(u),arcDBase(o)],d0:arcDBase(o),dbt:[null,null],zb:[null,null],leg:[1,1],lg:[[],[]],tot:[{t:0,p:0,m:0},{t:0,p:0,m:0}],prOn:false,dm:null,")
r('if(A.sch[tm]!=="man")return null;','if(arcIsZone(A.d[tm].set))return null;')
r('document.getElementById("arcD").onclick=()=>{const L=["man","zone","press"];A.sch[0]=L[(L.indexOf(A.sch[0])+1)%3];arcLabels();arcSay(`Defense: ${A.sch[0]==="man"?"man-to-man":A.sch[0]==="zone"?"2-3 zone":"full-court press"}.`);};','document.getElementById("arcD").onclick=()=>arcDMenu(!A.dm);')
r('"D: "+A.sch[0].toUpperCase()','"D: "+DSETS[A.d[0].set][1]')
# press only after an inbound
r('press=A.sch[1-team]==="press";if(soft)','press=A.d[1-team].press!=="off";if(team===0)arcCoach();A.prOn=A.d[1-team].press!=="off";A.dbt=[null,null];if(soft)')
r('if(press){const m=A.P[q.man];q.x=m.x+d*2;q.y=m.y+(q.i%2?1.5:-1.5);if(m.i===3){q.x=mir(team,4);q.y=30;}}','if(A.prOn){const s=arcPressSpot(1-team,team,q);q.x=mir(team,s[0]);q.y=s[1];}')
r('if(press)arcSay(`${team===0?A.o.name:A.u.name} picks up full court!`);','if(A.coSay&&team===0){arcSay(A.coSay);A.coSay=null;}else if(A.prOn)arcSay(`${team===0?A.o.name:A.u.name} ${A.d[1-team].press==="man"?"picks up full court":A.d[1-team].press==="d221"?"shows a 2-2-1 press":"sets the trap"}!`);')
r("function arcHalfSet(team){arcPlace(team,()=>{const A=ARC,","function arcHalfSet(team){arcPlace(team,()=>{const A=ARC;A.prOn=false;A.dbt=[null,null];if(team===0){arcCoach();if(A.coSay){arcSay(A.coSay);A.coSay=null;}}const ")
r("arcMove(q,mir(t,p[0]),p[1],arcSpd(q)*(q.team===t?1.25:1.1));","if(q.team!==t&&A.d[1-t].press!=='off'){const s=arcPressSpot(1-t,t,q);arcGo(q,mir(t,s[0]),s[1],arcSpd(q)*1.15);return;}arcMove(q,mir(t,p[0]),p[1],arcSpd(q)*(q.team===t?1.25:1.1));")
r("if(ch){arcPrEnd();arcMen();","if(ch){A.prOn=false;arcPrEnd();arcMen();")
r("const A=ARC;arcPrEnd();arcMen();A.brk=5;","const A=ARC;A.prOn=false;arcPrEnd();arcMen();A.brk=5;")
r('A.sch[1-to.team]==="press"&&!A.crossed','arcPressing(1-to.team)')
# defenders
i=s.index(" const sch=A.sch[q.team],h=b.h,rim=rimOf(off);");j=s.index("const m=A.P[q.man];if(!m)return;const hasB=b.h===m",i)
s=s[:i]+" const h=b.h,rim=rimOf(off);if(arcDefend(q,h,b,rim,off,spd,dt))return;"+s[j:]
i=s.index("if(A.dbl>0&&q.team===0&&h&&h.team===1){const on=");j=s.index("if(!h||h.team!==off||!A.crossed)return false;",i);s=s[:i]+s[j:]
r("*(q.lag>0?.32:1);}","*(q.lag>0?.32:1)*(.92+.08*ARC.leg[q.team]);}")
r("arcPrTick(dt);A.dbl=","arcPrTick(dt);arcLegs(dt);A.dbl=")
r("arcScore(q,s.pts,big,","arcLog(q,s);arcScore(q,s.pts,big,");r("else{b.free=true;const dd=dirOf(q.team),","else{arcLog(q,s);b.free=true;const dd=dirOf(q.team),")
r("A.tos[0]--;","A.tos[0]--;A.leg=A.leg.map(v=>Math.min(1,v+.25));");r("A.tf=[0,0];arcSay(\"Halftime.","A.tf=[0,0];A.leg=[1,1];arcSay(\"Halftime.")
r("R()<.2*(b.pass.k==='b'","R()<.115*(b.pass.k==='b'")
r("(pressed?1.4:1)){b.pass=null;","(pressed?{man:1.2,d1211:2.1,d221:.45}[pressed]:1)*(b.pass.trp?1.7:1)){b.pass=null;")
r("t:0,dur:lb?oo.T:","trp:A.P.filter(z=>z.team!==q.team&&arcD2(z,q)<4.4).length>1,t:0,dur:lb?oo.T:")
r("const trap=def.length>=2?1.6:1;","const trap=(def.length>=2?1.9:1)*(({man:1.5,d1211:2.2})[arcPressing(1-h.team)]||1);")
r("if((b.h.x-47)*dirOf(A.off)>0)A.crossed=true;","if((b.h.x-47)*dirOf(A.off)>0){const pk=arcPressing(1-A.off);A.crossed=true;if(pk&&A.P.filter(z=>z.team!==A.off&&(z.x-b.h.x)*dirOf(A.off)>0).length<=3)A.brk=pk==='d221'?0:3;A.prOn=false;}")
r("let s=open*2-d*.3+","let s=(q.team===1&&t===arcStar(1)&&open>3.2&&A.crossed?7:0)+open*2-d*.3+")
r("const thief=A.P.find(z=>z.team!==to.team&&","if(b.pass.trp&&f>.38&&!b.pass.tk&&!b.pass.lob){b.pass.tk=1;const pr=arcPressing(1-to.team),fr=b.pass.from,z=A.P.filter(z=>z.team!==to.team&&arcD2(z,fr)>5).sort((u,v)=>arcD2(u,b)-arcD2(v,b))[0];if(z&&arcD2(z,b)<15&&R()<({d1211:.24,man:.10,d221:.07}[pr]||.045)*clamp(1.9-fr.r.pas/78+(z.r.stl-60)/160,.35,1.7)){b.pass=null;arcTurnover(z,\"PICKED!\",`${arcName(fr)} throws it away out of the trap. ${arcName(z)} has it!`);return;}}const thief=A.P.find(z=>z.team!==to.team&&")
r("R()<dt*.07*trap","R()<dt*.06*trap")
# offense answers: press break, zone spacing, beating the trap
r("if(q.i){const tgt=[null,[50,42],[50,8],[56,32],[58,18]][q.i];","if(q.i&&arcPressing(1-off)){const H=b.h||b,bx=mir(off,H.x),o=H.y>25?-1:1,T=[null,[bx+1,25+o*13],[bx+15,25+o*1],[bx+22,25-o*19],[74,25+o*14]][q.i];arcGo(q,mir(off,Math.min(80,T[0])),T[1],spd);return;}if(q.i){const tgt=[null,[50,42],[50,8],[56,32],[58,18]][q.i];")
r("let [x,y]=S0[q.i];if(h){","let [x,y]=S0[q.i];const zd=A.d[1-off].set;if(zd in DZ){if(q.i===3){x=zd==='z32'?77:75.5;y=25+(h?clamp((h.y-25)*.35,-6,6):0);}}else if(A.dbt[1-off]&&q.i<3){x+=1;}if(h){")
r("const pg=A.P.find(q=>q.team===ib.team&&q.i===0);ib.oob=0;","let pg=A.P.find(q=>q.team===ib.team&&q.i===0);if(A.prOn){const d=ib.team===0?arcKeyDir2():{m:0},v=q=>Math.min(arcContest(q),8)-arcD2(q,ib)*.10+(q.i?0:2.5)+(d.m?((q.x-ib.x)*d.x+(q.y-ib.y)*d.y)/arcD2(q,ib)*9:0);pg=A.P.filter(q=>q.team===ib.team&&q.i<3).sort((a,c)=>v(c)-v(a))[0];}ib.oob=0;")
r("if(arcPnrCpu(h,dt))return;","if(arcPnrCpu(h,dt))return;{const tr=A.P.filter(z=>z.team===0&&arcD2(z,h)<4.6).length>1||A.dbt[0]&&A.dbt[0].by&&arcD2(A.dbt[0].by,h)<6;A.trT=tr?(A.trT||0)+dt:0;if(A.trT>.95-h.r.pas/160){A.trT=-.3;arcPassFrom(h,null);return;}if(A.crossed&&A.d[0].set in DZ&&A.shot>6){A.zpT=(A.zpT===undefined?.9:A.zpT)-dt;if(A.zpT<=0){A.zpT=.8+R()*.9;const dd=Math.hypot(h.x-rimOf(1),h.y-25);if(dd>10&&!(arcContest(h)>4.2&&h.r.thr>=62&&dd<25.5)){arcPassFrom(h,null);return;}}}}")
r("if(A.crossed&&(A.shot<4||(d<7&&R()<.7)","const lane=A.brk>0&&d>7&&A.shot>4&&A.P.filter(z=>z.team===0&&Math.hypot(z.x-rim,z.y-25)<d-1).length<=1;if(lane&&con>3){A.cpuT=.2;return;}if(A.crossed&&(A.shot<4||(d<7&&R()<.7)")
# menu wiring
r("run=!A.paused&&!A.result&&!rp;","run=!A.paused&&!A.result&&!rp&&!A.dm;")
r("A.kd=e=>{if(!ARC)return;","A.kd=e=>{if(!ARC)return;if(A.dm){const N={ArrowUp:'u',ArrowDown:'d',ArrowLeft:'l',ArrowRight:'r'}[e.key];if(N){arcDNav(N);e.preventDefault();}else if(/^(Escape|Enter|b|B)$/.test(e.key)&&!e.repeat){arcDMenu(false);e.preventDefault();}return;}if((e.key==='b'||e.key==='B')&&!e.repeat){arcDMenu(true);return;}")
r('if(A.paused){if(GP.shoot!==null','if(A.dm){GP.shoot=null;if(hit(12))arcDNav("u");if(hit(13))arcDNav("d");if(hit(14))arcDNav("l");if(hit(15))arcDNav("r");if(hit(0)||hit(1))arcDMenu(false);return;}\n if(A.paused){if(GP.shoot!==null')
r("function arcSkip(){","function arcOppD(){const D=ARC.d[1];return DSETS[D.set][0]+(D.press!=='off'?' + press':'')+(D.dbl!=='off'&&!arcIsZone(D.set)?' + double':'');}\nfunction arcSkip(){")
r("${b(A.tf[1])}`;}","${b(A.tf[1])}${A.off===0&&innerWidth>760?` · VS ${arcOppD().toUpperCase()}`:\"\"}`;}")
r('row("D-pad left","Change your defense","Change your defense")','row("D-pad left","Defense menu: sets, presses, doubles","Defense menu: sets, presses, doubles")')
r("G how you defend screens,","G how you defend screens, B defense menu,");r("L screen/switch · ","L screen/switch · B defense menu · ")
r('A.dbl=2.4;arcSay("Double team!");','A.dbl=2.4;A.dbt[0]=null;arcSay(A.crossed?"Double team!":"Wait until they cross half court to double.");if(!A.crossed)A.dbl=0;')
r('${n("l1")} double team ·','${n("l1")} double team · D-pad left defense menu ·')
assert "A.sch" not in s,s[s.index("A.sch")-80:][:200]
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok def")
