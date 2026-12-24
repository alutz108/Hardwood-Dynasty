import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
def body(name):
    i=s.index("function "+name+"(");d=0
    for j in range(s.index("{",i),len(s)):
        if s[j]=="{":d+=1
        elif s[j]=="}":
            d-=1
            if d==0:return i,j+1
i,j=body("arcFoul")
s=s[:i]+"""function arcFoul(defTeam,fouled,kind){const A=ARC;gpBuzz(180,.5);arcSfx('whistle');A.tf[defTeam]++;const n=A.tf[defTeam],who=fouled,B=arcBN(),by=A.flB&&A.flB.team===defTeam?A.flB:arcNearest(who,defTeam);A.flB=null;arcPF(by);
 if(n>=B[1]){arcSay(`Foul on ${arcName(by)}. Double bonus: ${arcName(who)} shoots two.`,"FOUL");arcFtStart(who,2);}
 else if(n>=B[0]){arcSay(`Foul on ${arcName(by)}. ${arcName(who)} shoots one-and-one.`,"FOUL");arcFtStart(who,2,{one:1});}
 else{arcSay(`Foul on ${arcName(by)} (${n} team foul${n===1?"":"s"}). ${defTeam===0?A.o.name:A.u.name} ball.`,"FOUL");arcOut(who.team,who.x,who.y,{foul:1});}}"""+s[j:]
i=s.index("function arcAfterFT(");s=s[:i]+open("bench.js").read()+open("ft.js").read()+s[i:]
r(".slice(0,8);});arcTipSetup();arcBind();",".slice(0,8);});arcRoster(ARC);arcTipSetup();arcBind();")
r("function bxTeam(t){const L=ARC.P.filter(q=>q.team===t).map(bx)","function bxTeam(t){const L=(ARC.ros?ARC.ros[t]:ARC.P.filter(q=>q.team===t)).map(bx)")
i,j=body("endCard");c=s[i:j].replace("A.P.slice()","A.ros.flat()").replace("A.P.filter(q=>q.team===t)","A.ros[t].slice()");assert c!=s[i:j];s=s[:i]+c+s[j:]
for n in("shHalf","showHalf"):
    i,j=body(n) if "function "+n+"(" in s else (0,0);c=s[i:j].replace("A.P.filter(q=>q.team===t)","A.ros[t]").replace("A.P.filter(q=>q.team===0)","A.ros[0]").replace("A.P.filter(q=>q.team===1)","A.ros[1]");s=s[:i]+c+s[j:]
# shooting fouls
r("if(s.foul){A.tf[1-q.team]++;const r=arcFTs(q,1,false);arcSay(`And one! ${r.m?\"Converts the free throw.\":\"Misses the free throw.\"}`,\"AND ONE!\");}","if(s.foul){A.tf[1-q.team]++;arcPF(s.flr);arcSfx('whistle');}")
r("A.mk9=s.foul?0:1;A.next=()=>arcInbound(1-q.team);","A.mk9=s.foul?0:1;A.next=()=>arcInbound(1-q.team);if(s.foul){arcSay(`${arcName(q)} scores and gets fouled! One more coming.`,\"AND ONE!\");arcFtStart(q,1,{and:1,wait:1.6});}")
r("const r=arcFTs(q,s.pts,false);arcSay(`Fouled on the shot. ${arcName(q)} makes ${r.m} of ${s.pts}.`,\"FOUL\");arcAfterFT(q.team,r);}","arcPF(s.flr);arcSfx('whistle');arcSay(`Fouled on the shot. ${arcName(q)} gets ${s.pts===3?\"three\":\"two\"}.`,\"FOUL\");arcFtStart(q,s.pts);}")
r("sx:q.x,sy:q.y,kind,foul,rim};","sx:q.x,sy:q.y,kind,foul,flr:foul?blocker||arcNearest(q,1-q.team):null,rim};")
# charges and over the back are on somebody too
r("A.tf[h.team]++;","A.tf[h.team]++;arcPF(h);",2)
r("if(ok){A.tf[1]++;","if(ok){A.tf[1]++;arcPF(h);")
r("A.ovb=1;arcFoul(w.team,v,\"back\");","A.ovb=1;A.flB=w;arcFoul(w.team,v,\"back\");")
r("if(A.gl&&A.tf[w.team]<7)arcSay(`Over the back","if(A.gl&&A.tf[w.team]<arcBN()[0])arcSay(`Over the back")
r("b=f=>f>=10?\" · DOUBLE BONUS\":f>=7?\" · BONUS\":\"\"","b=f=>f>=arcBN()[1]?\" · DOUBLE BONUS\":f>=arcBN()[0]?\" · BONUS\":\"\"")
# the step
r("if(A.intro>0){A.intro-=dt;b.x=47;b.y=25;b.z=10;return;}A.P.forEach(q=>{q.lag=Math.max(0,(q.lag||0)-dt);q.mcd=Math.max(0,(q.mcd||0)-dt);q.mvT=Math.max(0,(q.mvT||0)-dt);});arcLabels();","if(A.intro>0){A.intro-=dt;b.x=47;b.y=25;b.z=10;return;}A.P.forEach(q=>{q.lag=Math.max(0,(q.lag||0)-dt);q.mcd=Math.max(0,(q.mcd||0)-dt);q.mvT=Math.max(0,(q.mvT||0)-dt);});arcLabels();if(A.ft){arcSub();arcFtStep(dt);return;}arcFatigue(dt);if(A.state==='live')arcMustFoul(dt);")
# subs at whistles
i,j=body("arcOut");c=s[i:j];k=c.index("{")+1;s=s[:i]+c[:k]+"if(ARC.ros)arcSubs(null,o&&(o.cut||o.fresh));"+c[k:]+s[j:]
i,j=body("arcInbound");c=s[i:j];k=c.index("if(arcRunTO(team))return;")+len("if(arcRunTO(team))return;");s=s[:i]+c[:k]+"if(ARC.ros&&(ARC.fo9||!ARC.mk9))arcSubs();"+c[k:]+s[j:]
r("A.leg=A.leg.map(v=>Math.min(1,v+.25));","A.leg=A.leg.map(v=>Math.min(1,v+.25));arcRest(.14);",3)
r("A.tf=[0,0];A.leg=[1,1];arcSay(\"Halftime.","A.tf=[0,0];A.leg=[1,1];arcRest(.4);arcSay(\"Halftime.")
# tired players
r("function arcSpd(q){return ","function arcSpd(q){return (1-.14*arcTired(q))*")
r("const p=(1+eS*(kind===","const p=(1-.13*arcTired(q))*(1+eS*(kind===")
r("-D.r.spd*.4)/26,-1.3,1.3);}","-D.r.spd*.4)/26+(arcTired(D)-arcTired(h))*.35,-1.3,1.3);}")
r("*(1-arcSk(me,'spd')*.09):.18)*dt","*(1-arcSk(me,'spd')*.09)*(1+.5*arcTired(me)):.18*(1-.5*arcTired(me)))*dt")
r("c=clamp(c,2.45,Math.max(2.45,L-2.2));","if(q.e&&arcFL()-q.e.pf===1&&!user)c+=.8;c=clamp(c,2.45,Math.max(2.45,L-2.2));")
i,j=body('arcAI');c=s[i:j];k=c.index('{')+1;s=s[:i]+c[:k]+"if(ARC.mf9===q&&ARC.ball.h&&ARC.state==='live'&&!(q.stuck>0)){const h=ARC.ball.h,v=arcSpd(q)*1.08,L=arcD2(q,h)||1;arcSteer(q,(h.x-q.x)/L*v,(h.y-q.y)/L*v);return;}"+c[k:]+s[j:]
# line is quiet: no plays, passes or moves
def guard(n,x="return;"):
    global s
    i,j=body(n);c=s[i:j];k=c.index("{")+1;s=s[:i]+c[:k]+"if(ARC&&ARC.ft){"+x+"}"+c[k:]+s[j:]
guard("arcB","arcFtSkip();return;");guard("arcPassK","arcFtSkip();return;");guard("arcX","if(ARC.ft.t)arcFtSkip();return;")
for n in("arcDrib","arcIcon","arcQuick","arcCallOop","arcTimeout","arcDMenu","arcFoulBtn","arcWalk","arcHelpSw","arcBoxBtn","arcCharge","arcDouble","arcPnrBtn","arcPlHud"): guard(n)
i,j=body("arcA");c=s[i:j];k=c.index("{")+1;s=s[:i]+c[:k]+"if(ARC&&ARC.ft&&!ARC.paused&&(ARC.ft.t===0||!ARC.ft.live)){if(ARC.ft.t===0)arcFtBtn(down);return;}"+c[k:]+s[j:]
# camera, words
r("g.eye=e;g.look=c;g.fov=fv;","if(!g.rp&&!A.show){const F=arcFtCam(e,c,port);if(F){e=F.e;c.splice(0,3,...F.c);fv+=((port?.80:.62)-fv)*F.k;}if(!A.ft&&A.ftk>0)A.ftk=Math.max(0,A.ftk-dt*1.7);}g.eye=e;g.look=c;g.fov=fv;")
r("arcGlassHud(c,g);","arcFtHud(c,g);arcBenchHud(c,g,Math.min(.05,g.dt||.016));arcGlassHud(c,g);")
r("c.fillStyle=\"#ffbd1a\";c.fillRect(x,y,bw*A.turbo[0],4);","c.fillStyle=\"#ffbd1a\";c.fillRect(x,y,bw*A.turbo[0],4);if(me.e){const en=me.e.en;c.fillStyle=\"rgba(0,0,0,.55)\";c.fillRect(x-1,y+5,bw+2,4);c.fillStyle=en>.65?\"#3df08a\":en>.4?\"#ffd45a\":\"#ff6a5a\";c.fillRect(x,y+6,bw*en,2);}")
# real numbers go in the season
r("if(g.force){hs=g.force.hs;","ARCBOX=null;if(g.force){ARCBOX=g.force.box||null;hs=g.force.hs;")
i,j=body("makeBox");c=s[i:j];k=c.index("{")+1;s=s[:i]+c[:k]+"const AB=ARCBOX&&arcBoxIn(t,pts);if(AB)return AB;"+c[k:]+s[j:]
r("const g=A.g;g.force=A.home?{hs:fs[0],as:fs[1]}:{hs:fs[1],as:fs[0]};","const g=A.g;g.force=A.home?{hs:fs[0],as:fs[1]}:{hs:fs[1],as:fs[0]};if(!quit)g.force.box=arcBoxFin();")
# buttons
r('<button class="btn sm" id="arcD">D: MAN</button>','<button class="btn sm" id="arcD">D: MAN</button><button class="btn sm" id="arcSubB">Subs</button>')
r('document.getElementById("arcD").onclick=()=>arcDMenu(!A.dm);','document.getElementById("arcD").onclick=()=>arcDMenu(!A.dm);document.getElementById("arcSubB").onclick=()=>arcSubMenu(!(A.dm&&A.dm.sub));')
r("if(A.dm){const N={ArrowUp:'u',ArrowDown:'d',ArrowLeft:'l',ArrowRight:'r'}[e.key];","if(A.dm&&A.dm.sub){const N={ArrowUp:'u',ArrowDown:'d',ArrowLeft:'l',ArrowRight:'r'}[e.key];if(N){arcSubNav(N);e.preventDefault();}else if(e.key==='Enter'){if(!e.repeat)arcSubPick();e.preventDefault();}else if(/^(Escape|r|R)$/.test(e.key)&&!e.repeat)arcSubMenu(false);return;}if((e.key==='r'||e.key==='R')&&!e.repeat&&!A.dm){arcSubMenu(true);return;}if(A.dm){const N={ArrowUp:'u',ArrowDown:'d',ArrowLeft:'l',ArrowRight:'r'}[e.key];")
r(" if(A.dm){gpLet(false);"," if(A.dm&&A.dm.sub){gpLet(false);if(hit(12))arcSubNav(\"u\");if(hit(13))arcSubNav(\"d\");if(hit(14))arcSubNav(\"l\");if(hit(15))arcSubNav(\"r\");if(hit(0))arcSubPick();if(hit(3))arcSubAuto();if(hit(1))arcSubMenu(false);return;}\n if(A.dm){gpLet(false);")
r("if(hit(1))document.getElementById(\"arcQuit\").click();return;}\n const now","if(hit(2)){arcSubMenu(true);return;}if(hit(1))document.getElementById(\"arcQuit\").click();return;}\n const now")
r("${gpName(\"opt\")} to resume · ${gpName(\"o\")} to quit","${gpName(\"opt\")} to resume · ${gpName(\"s\")} substitutions · ${gpName(\"o\")} to quit",2)
# shooting your own free throws works even when the pad thinks you are on defense
r("else if(off){\n  if(hits(\"shoot\"))","else if(A.ft){if(hits(\"shoot\")&&A.ft.t===0){GP.shoot=M.shoot;arcA(true);}if(hits(\"pass\")||hits(\"sw\")&&A.ft.t===1)arcFtSkip();if(A.ft.live&&hits(\"block\")){GP.shoot=M.block;arcA(true);}}\n else if(off){\n  if(hits(\"shoot\"))")
r("G best play or how you defend screens,","G best play or how you defend screens, R substitutions,")
r('<p class="sm"><b>Rebounds:</b>','<p class="sm"><b>Fouls and subs:</b> five fouls and a player is out, fewer in short games. Pause and press ${n("s")} to see energy and fouls and make subs, or let your staff do it. The thin bar under your man is his energy. Tired players are slower and shoot worse. At the line, hold ${gpAct("shoot")} and let go at the top of the shot.</p><p class="sm"><b>Rebounds:</b>')
s=s.replace("</style>",""".arc-dm-in.sb{max-width:900px}.sb-g{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:8px 0}@media(max-width:700px){.sb-g{grid-template-columns:1fr}}.sb-r{display:grid;grid-template-columns:30px 1fr 62px auto;align-items:center;gap:8px;width:100%;text-align:left;background:#1b2b4b;color:#eef3fb;border:2px solid transparent;border-radius:7px;padding:4px 9px;margin:3px 0;font:inherit;cursor:pointer;min-height:44px}.sb-r.on{border-color:#ffbd1a}.sb-r.pk{background:#2c4272}.sb-r.dim{opacity:.5}.sb-p{font-weight:900;color:#ffbd1a;font-size:13px}.sb-n b{display:block;font-size:14.5px;line-height:1.2}.sb-n small{color:#a9b8d0;font-size:12px}.sb-e{height:8px;background:#0b1322;border-radius:4px;overflow:hidden}.sb-e i{display:block;height:100%}.sb-f{font-size:12.5px;font-weight:700;white-space:nowrap}.sb-f.hot{color:#ff8a7a}.sb-r em{grid-column:2/-1;font-style:normal;font-weight:800;font-size:12px;color:#3df08a}
</style>""",1)
# contact at the rim gets called
r("foul=kind!==\"three\"&&con<2.4&&R()<.14+sz*.10;","fD=blocker||arcNearest(q,1-q.team),foul=R()<arcFoulP(q,fD,kind,d,con,sz);")
r("made:R()<clamp(p,.03,.97)","made:R()<clamp(foul?p*.62:p,.03,.97)")
r("if(R()<.018)arcFoul(D.team,h,\"reach\")","if(R()<.030*arcSoftD(D)*arcFlK()){A.flB=D;arcFoul(D.team,h,\"reach\");}")
r("R()<(late?.10:.045)+(D===me&&A.keys.Shift?.03:0)","R()<((late?.13:.06)+(D===me&&A.keys.Shift?.03:0))*arcSoftD(D)")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok bench")
