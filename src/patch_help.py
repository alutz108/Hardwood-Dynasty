import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
i=s.index("function arcQk(");s=s[:i]+open("help.js").read()+s[i:]
r("arcScram(dt);arcBody(dt);","arcScram(dt);arcTeamHelpTick(dt);arcBody(dt);")
# defense: jobs first, then your own man
r("if(!c&&arcHelp(q,h,rim,off,spd,dt))return true;","if(!c&&h&&(arcTeamHelp(q,h,rim,spd,dt)||!A.hp9&&arcHelp(q,h,rim,off,spd,dt)))return true;")
r("if(!h||A.pr)return false;const L=Math.hypot(rim-h.x,25-h.y)||1,to=","if(!h||A.pr||A.hp9||q.hd9)return false;const L=Math.hypot(rim-h.x,25-h.y)||1,to=")
r("const L=Math.hypot(rim-m.x,25-m.y)||1;arcMove(q,m.x+(rim-m.x)/L*2.6,m.y+(25-m.y)/L*2.6,spd*(1.02+q.r.pdf/700));return true;}return false;}","return arcCloseout(q,m,rim,spd*(.97+q.r.pdf/1500));}return false;}")
# help side: two passes away you sag toward the lane and the ball
r("arcMove(q,m.x+(rim-m.x)*f,m.y+(25-m.y)*f,spd*(hasB?1:.85)*(.93+q.r.pdf/1000));","{const sg=hasB||!h||!A.crossed||A.state!=='live'||A.ibs||h.oob?0:clamp((arcD2(h,m)-15)/70,0,.26)*(1-clamp((G-72)/40,0,.5)),px=m.x+(rim-m.x)*f,py=m.y+(25-m.y)*f,tx=rim+(h?(h.x-rim)*.32:0),ty=25+(h?(h.y-25)*.32:0);arcMove(q,px+(tx-px)*sg,py+(ty-py)*sg,spd*(hasB?1:.85)*(.93+q.r.pdf/1000));}")
# the open man shows up sooner on a drive
r("ok=r.v>(q.op9>0?.93:1.0)&&(r.d<12","ok=r.v>(q.op9>0?.93:1.0)-(A.hp9&&A.hp9.by?.13:0)&&(r.d<12")
r('<p class="sm"><b>Rebounds:</b>','<p class="sm"><b>Drive and kick:</b> beat your man and a second defender steps up. Your shooters slide to open spots and your big gets to the rim. Look for the green OPEN tag and pass before you run into the help. On defense your teammates rotate for you, so if you get beat, chase him from behind or switch to the open shooter with ${gpAct("sw")}.</p><p class="sm"><b>Rebounds:</b>')
# inbounds lob: everybody in the gym sees it coming
r("bad=clamp(.20-f.r.pas/520,.02,.15)+","bad=clamp(.20-f.r.pas/520,.02,.15)+(f.oob?.36:0)+")
# offense: relocate on the drive
r(" const zone=zd in DZ,sy9=arcSys(off),big="," if(!(zd in DZ)&&arcDriveOn(off)){if(q.i===4&&q.ring===undefined)q.ring=false;const g=arcRelocate(q,off,dt);if(g)return g;}else q.rth=undefined;\n const zone=zd in DZ,sy9=arcSys(off),big=")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok help")
