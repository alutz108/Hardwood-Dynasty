import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(name):
    global s
    L=s.split("\n");i=[k for k,l in enumerate(L) if l.startswith("function "+name+"(")];assert len(i)==1,(name,i);i=i[0];j=i+1
    while not re.match(r"(async )?function |const |let |/\*",L[j]) : j+=1
    del L[i:j];s="\n".join(L)
for n in("arcPressing","arcPressSpot"):cut(n)
# arcPressMove holds a comment line inside, cut it by hand
i=s.index("function arcPressMove(");j=s.index("/* one door for every defender without the ball */");s=s[:i]+s[j:]
L=s.split("\n");i=[k for k,l in enumerate(L) if l.startswith("const DPRESS=")];assert len(i)==1;del L[i[0]];s="\n".join(L)
r("/* ============ offense: skills, decisions, playbook ============ */",open("press.js").read()+"/* ============ offense: skills, decisions, playbook ============ */")
# no more celebrating
r("if(by){by.cel=bigp?1.5:.7;","if(by){")
# when a press starts and stops
r('press=A.d[1-team].press!=="off";if(team===0)arcCoach();A.prOn=A.d[1-team].press!=="off";','press=0;arcPrMark();if(team===0)arcCoach();arcPrStart(team);')
r('A.d[1-team].press==="man"?"picks up full court":A.d[1-team].press==="d221"?"shows a 2-2-1 press":"sets the trap"}!`','PRSAY[A.d[1-team].press]}!${team===0?" "+PRTIP[A.d[1-team].press]:""}`')
r("if(q.team!==t&&A.d[1-t].press!=='off')","if(q.team!==t&&arcWill(1-t))")
r("arcHalfSet(team){arcPlace(team,()=>{const A=ARC;A.prOn=false;","arcHalfSet(team){arcPlace(team,()=>{const A=ARC;if(A.prS)arcPrMark();A.prOn=false;")
r("if(ch){A.prOn=false;","if(ch){if(A.prS)arcPrMark();arcPrLive(near.team,near.x);")
r("function arcTurnover(by,big,txt){const A=ARC;A.prOn=false;","function arcTurnover(by,big,txt){const A=ARC;if(A.prC&&A.prC.t===by.team&&A.prOn){const S=A.prS[by.team],z=S[A.prC.k]||(S[A.prC.k]={n:0,p:0,to:0});z.to++;}if(A.prS)arcPrMark();arcPrLive(by.team,by.x);")
r("A.brk=pk==='d221'?0:3;A.prOn=false;","A.brk=pk==='d221'?0:3;if(pk!=='d131')A.prOn=false;")
r("if(arcRotate(q,spd))return;if(arcDefend(","if(arcBack(q,spd))return;if(arcRotate(q,spd))return;if(arcDefend(")
r("if(pk!=='d131')A.prOn=false;","if(pk!=='d131')A.prOn=false;if(pk)A.bt9=2.6;")
r("if(pk&&A.P.filter(z=>z.team!==A.off&&(z.x-b.h.x)*dirOf(A.off)>0).length<=3)","if(pk&&A.P.filter(z=>z.team!==A.off&&(z.x-b.h.x)*dirOf(A.off)>0).length<A.P.filter(z=>z.team===A.off&&(z.x-b.h.x)*dirOf(A.off)>-3).length)")
r(".91+q.r.drb*.0006",".72+q.r.drb*.0033")
r("*(.86+q.r.pas/490))","*(.86+q.r.pas/490)*(Math.hypot(to.x-q.x,to.y-q.y)>27?clamp(1.3-Math.hypot(to.x-q.x,to.y-q.y)/90,.68,1):1))")
r("function arcDoInbound(){const A=ARC,ib=A.ball.h;if(!ib||A.state!==\"inbound\")return;","function arcDoInbound(){const A=ARC,ib=A.ball.h;if(!ib||A.state!==\"inbound\"||A.prOn&&A.timer>.25)return;")
r("if(q.team!==t&&arcWill(1-t)){","if(q.team!==t&&A.P[q.man]&&A.P[q.man].i!==3&&arcWill(1-t)==='face'){const m=A.P[q.man],bx=mir(t,-1.2),L=Math.hypot(bx-m.x,30-m.y)||1,g=mir(t,m.x)>45?-3:2.2;arcGo(q,m.x+(bx-m.x)/L*g,m.y+(30-m.y)/L*g,arcSpd(q)*1.3);return;}if(q.team!==t&&arcWill(1-t)){")
# inbound under pressure
r("A.timer-=dt;A.P.forEach(q=>{if(q.team!==A.off)arcAI(q,dt);","A.timer-=dt;if(arcInbTick(dt))return;A.P.forEach(q=>{if(q.team!==A.off)arcAI(q,dt);else if(A.prOn&&q!==b.h){if(q===A.P[A.ctrl])return;const p=arcInbSpot(q,A.off);arcMove(q,mir(A.off,p[0]),p[1],arcSpd(q)*1.08);}")
r("if(A.timer<=0&&(A.off===1||A.timer<-2.5)){arcDoInbound();return;}","if(!A.prOn&&A.timer<=0&&(A.off===1||A.timer<-2.5)){arcDoInbound();return;}")
i=s.index("if(A.prOn){const d=ib.team===0?arcKeyDir2():{m:0},v=q=>");j=s.index("ib.oob=0;A.state=\"live\";arcPassTo(ib,pg);",i);s=s[:i]+"if(A.prOn){const b=arcInbRead(ib);if(b){pg=b.q;A.pk=b.D>24?'l':null;}}"+s[j:]
r("ib.oob=0;A.state=\"live\";arcPassTo(ib,pg);","ib.oob=0;A.state=\"live\";arcPassTo(ib,pg);A.pk=null;")
# offense: spread the floor against pressure
r("if(!A.pl&&A.brk>0&&q.i&&A.state","if(arcBkMove(q,off,spd,dt))return;if(!A.pl&&A.brk>0&&q.i&&A.state")
i=s.index("if(q.i&&arcPressing(1-off)){const H=b.h||b,bx=mir(off,H.x)");j=s.index("return;}",i)+8;s=s[:i]+s[j:]
r(" /* bring it up */\n if(!A.crossed){"," if(arcPressCpu(h,dt,sp))return;\n /* bring it up */\n if(!A.crossed){")
r("if(!h||A.state!==\"live\"||!A.crossed||A.brk>0||A.pr){return;}","if(!h||A.state!==\"live\"||!A.crossed||A.brk>0||A.pr||arcPressing(1-h.team)){return;}")
r("arcPrTick(dt);arcPlTick(dt);","arcPrTick(dt);arcRunJump(dt);A.bt9=A.state==='live'?Math.max(0,(A.bt9||0)-dt):0;if(A.crossed&&A.prOn&&A.d[1-A.off].press==='d131'&&b.h&&mir(A.off,b.h.x)>64)A.p131=1;arcPlTick(dt);")
# odds inside a press
r("({d1211:.24,man:.10,d221:.07}[pr]||.045)","({d1211:.20,run:.13,d131:.17,man:.08,face:.08,d221:.07}[pr]||.045)")
r("{man:1.2,d1211:2.1,d221:.45}[pressed]","({man:.8,run:1.0,face:1.0,d1211:1.4,d221:.55,d131:1.2}[pressed]||1)")
r("({man:1.5,d1211:2.2})[arcPressing(1-h.team)]||1","({man:1.2,run:1.9,d1211:2.3,d131:1.7})[arcPressing(1-h.team)]||1")
r("{man:.010,d1211:.012,d221:.006}[p]","PRC[p]")
# other benches
r('else if(d==="Full-court press"){o.press=["man","d1211","d221","d1211"][k];if(k===3)o.set="deny";}','else if(d==="Full-court press"){o.press=["man","d1211","d221","run","d131","run","d1211"][(t.id||0)%7];if(k===3)o.set="deny";o.pall=(t.id||0)%3!==1;}')
r('w.press="d1211";else if(df>=14)w.press="off";','w.press=A.per>=2&&A.clock<40?"face":arcPrPick();else if(df>=14)w.press="off";else if(w.press!=="off"){const z=A.prS&&A.prS[1][D.press];if(z&&z.n>=3&&z.p/z.n>1.25&&z.to/z.n<.25)w.press=arcPrPick();else if(D.press!=="off")w.press=D.press;}')
r('goes to a ${w.press==="man"?"full-court man press":w.press==="d221"?"2-2-1 press":"trapping diamond press"}!','changes to ${({man:"full-court man",run:"a run-and-jump press",face:"denying the inbound",d1211:"a diamond trap",d221:"a 2-2-1 press",d131:"a half-court trap"})[w.press]}!')
r("[b.vx,b.vz,b.vy]=s.end.v;","[b.vx,b.vz,b.vy]=s.end.v;{const m=Math.hypot(b.vx,b.vy,b.vz);if(!(m<26)){const k=m?26/m:0;b.vx*=k;b.vy*=k;b.vz*=k;}b.z=Math.min(b.z,14);}")
# menus
r('["press","After a basket",DPRESS],','["press","Press",DPRESS],["pwhen","When to press",PRW],')
r('return k==="pnr"?A.pnr0||"auto":A.d[0][k];','return k==="pnr"?A.pnr0||"auto":k==="pwhen"?UI.pwhen||"make":A.d[0][k];')
r('else{A.d[0][k]=v;UI.dcall=','else if(k==="pwhen")UI.pwhen=v;else{A.d[0][k]=v;UI.dcall=')
r('off=(k==="dbl"||k==="pnr")&&arcIsZone(A.d[0].set);','off=(k==="dbl"||k==="pnr")&&arcIsZone(A.d[0].set)||k==="pwhen"&&A.d[0].press==="off",ps=k==="press"&&A.prS&&A.prS[0][v];')
r('"Man-to-man defenses only."','k==="pwhen"?"Pick a press first.":"Man-to-man defenses only."');r('L[v][L[v].length-1]}</div>`','L[v][L[v].length-1]+(ps&&ps.n?` So far: ${ps.to} turnover${ps.to===1?"":"s"} and ${ps.p} points allowed on ${ps.n} tr${ps.n===1?"y":"ies"}.`:"")}</div>`')
r('["oauto","Sets",OAUTO]]','["oauto","Sets",OAUTO],["obrk","Against a press",OBRKS]]')
r('UI[k]||(k==="osys"?"auto":"on")','UI[k]||(k==="oauto"?"on":"auto")')
r('A.dm.r=b.dataset.or==="osys"?0:1;','A.dm.r={osys:0,oauto:1,obrk:3}[b.dataset.or];')
r('<div class="arc-dm-r${A.dm.r===i?" on":""}"><div class="arc-dm-n">${n}</div><div class="arc-dm-c">${Object.keys(L).map(o=>`<button data-or','<div class="arc-dm-r${A.dm.r===(i===2?3:i)?" on":""}"><div class="arc-dm-n">${n}</div><div class="arc-dm-c">${Object.keys(L).map(o=>`<button data-or')
r('m.r=d==="d"?1:m.r===1?0:2;','m.r=d==="d"?(m.r===0?1:3):m.r===3?1:m.r===1?0:2;');r('=OROWS()[m.r],','=OROWS()[m.r===3?2:m.r],')
r('JSON.stringify([UI.osys,UI.oauto])','JSON.stringify([UI.osys,UI.oauto,UI.obrk])');r('if(OAUTO[v[1]])UI.oauto=v[1];','if(OAUTO[v[1]])UI.oauto=v[1];if(OBRKS[v[2]])UI.obrk=v[2];')
r(' arcPlHud(c,g,me); ',' arcPlHud(c,g,me);arcPrHud(c,g,me); ')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok press")
