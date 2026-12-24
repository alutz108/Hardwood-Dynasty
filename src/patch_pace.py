import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
i=s.index("function arcFeelSet(");s=s[:i]+open("pace.js").read()+s[i:]
# the calmer game is now the one everybody gets
r('const AFEEL={now:["Current","Quick first steps and fast breaks. The way it plays today."],cls:["Classic",','const AFEEL={cls:["Real basketball","Teams walk it up, run their offense and work for a good shot. Sprinting is something you choose. The way it should play."],now:["Arcade","Everybody runs all the time. Fast breaks and quick shots."],zzz:["",')
r(',zzz:["","Slower and heavier, like the college games from around 2010. Players take time to get going, bodies stop you, and the other team works for a good shot."]','')
r('const v=lsGet("hdFeel");UI.feel=AFEEL[v]?v:"now";','const v=lsGet("hdFeel2");UI.feel=AFEEL[v]?v:"cls";')
r('lsSet("hdFeel",v)','lsSet("hdFeel2",v)')
r("(ARC.cls?q.team===ARC.off?.9:.955:1)","(ARC.cls?arcTempo(q):1)")
r("tb?(A.cls?1.25:1.31)","tb?(A.cls?1.33:1.31)")
r("const W=A.cls?q.team===A.off?.80:.95:1;","const W=A.cls?q.team===A.off?.74:.88:1;")
r("const sp=arcSpot(q,off,dt);arcMove(q,sp[0],sp[1],spd*sp[2]);return;}","const sp=arcSpot(q,off,dt);arcMove(q,sp[0],sp[1],spd*sp[2]*arcRelax(q));return;}")
r("A.cutT=(2.2+R()*2)*(","A.cutT=(A.cls?1.65:1)*(2.2+R()*2)*(")
r("if(R()<({mot:.5,spc:.2,slow:.3}[arcSys(off)]||.36))","if(R()<({mot:.5,spc:.2,slow:.3}[arcSys(off)]||.36)*(A.cls?.65:1))")
r("function arcBrk(t,k){","function arcBrk(t,k){if(arcNoBreak(t,k||'miss')){ARC.fb=null;return 0;}")
r('sp*(A.brk>0||arcPressing(0)?1.2:sy==="slow"?.72:.88)','sp*(A.brk>0||arcPressing(0)||A.bc<4.5?1.2:(sy==="slow"?.72:.88)*(A.cls?.80:1))')
r("A.brk>0?1.2","A.brk>0?1.2",0)
i=s.index("function arcBrk(t,k){");j=s.index("return 3+v*4.4;",i);s=s[:j]+"return (3+v*4.4)*(ARC.cls?1.25:1);"+s[j+15:]
r("A.brk=Math.max(4,arcBrk(by.team,'steal'))","A.brk=Math.max(A.cls?6.5:4,arcBrk(by.team,'steal'))")
# they run something before they shoot, at every game length
r("({8:.8,10:1.05,20:1.5}[A.mins]||0)+(A.cls?.3:0)","A.cls?1.5:({8:.8,10:1.05,20:1.5}[A.mins]||0)")
# fewer balls just popping loose
r("R()<dt*(h.team?.085:.07)*trap","R()<dt*(h.team?.085:.07)*(A.cls?.72:1)*trap")
# a beat to get the ball in
r("A.timer=.9;A.shot=30;A.bc=10;A.crossed=false;","A.timer=A.cls?1.25:.9;A.shot=30;A.bc=10;A.crossed=false;")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok pace")
