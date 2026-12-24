import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
r("arcScram(dt);arcTeamHelpTick(dt);","arcScram(dt);arcFbTick(dt);arcTeamHelpTick(dt);")
# old one out
i=s.index("function arcBack(q,spd){");k=0;j=s.index("{",i+20)
import re as _r
depth=0
for j in range(s.index("{",i),len(s)):
    if s[j]=="{":depth+=1
    elif s[j]=="}":
        depth-=1
        if depth==0:break
s=s[:i]+s[j+1:]
i=s.index("function arcTeamHelpTick(");s=s[:i]+open("fbreak.js").read()+s[i:]
r("A.state!=="+'"live"'+"||!A.crossed||A.brk>0||arcPressing(q.team))return false;const rim=rimOf(h.team)","A.state!=="+'"live"'+"||!A.crossed||A.brk>0&&!q.tb9||arcPressing(q.team))return false;const rim=rimOf(h.team)")
# every change of possession sets the lanes
r("function arcBrk(t){return {run:7,slow:3.2}[arcSys(t)]||5;}","function arcBrk(t,k){const v=arcRunR(t);arcFbStart(t,ARC.ball.h,k||'miss');return 3+v*4.4;}")
r("A.brk=arcBrk(by.team);","A.brk=Math.max(4,arcBrk(by.team,'steal'));")
r("A.state=\"live\";arcPassTo(ib,pg);A.pk=null;}","A.state=\"live\";arcPassTo(ib,pg);A.pk=null;arcFbInb(ib,pg);}")
# crash or get back
r("||q.dk||!A.crossed)return false;const off=s.by.team,rim=s.rim,d=dirOf(off);{const g=arcGuess(q,s);","||q.dk||!A.crossed)return false;const off=s.by.team,rim=s.rim,d=dirOf(off);if(arcGetBack(q,s,spd))return true;{const g=arcGuess(q,s);")
r("if(q.team===off){if(q.i<2){arcMove(q,mir(off,q.i?58:52),25+(q.y-25)*.55,spd*.62);return true;}const a=","if(q.team===off){const a=")
# finish speed on the break: the ball never outruns the man without it
r("sp*(fast?1.28:1.2));return;}","sp*(fast?1.17:1.2));return;}")
r("sp*1.25);return;}","sp*1.13);return;}")
# everybody is already turning around while the ball goes through the net
r("arcSpd(q)*(q.team===t?1.25:1.1));});}","arcSpd(q)*(q.team===t?1.25:1.24+(1-arcGlassR(1-t))*.1));});}")
# no free deep man after a make
r("const O=[[11,22],[34,42],[34,8],[-1.2,30],[56,30]],Z=","const O=[[11,22],[34,42],[34,8],[-1.2,30],[arcRunR(t)>.72?36:56,30]],Z=")
# lanes
r("if(!A.pl&&A.brk>0&&q.i&&A.state!==\"inbound\"){","if(!A.pl&&A.state!==\"inbound\"&&arcFbMove(q,spd))return;if(!A.pl&&A.brk>0&&q.i&&A.state!==\"inbound\"&&!A.fb){")
r("if(arcPressCpu(h,dt,sp))return;","if(arcPressCpu(h,dt,sp))return;if(arcFbBall(h,dt,sp))return;")
r("+(b.pass?0:h.asT>0?.05:0):d<=5.5?","+(b.pass?0:h.asT>0?.05:0)-(fast&&d<21&&A.shot>16?.26:0):d<=5.5?")
# quick throw-in for teams that run after makes
r("A.crossed=false;A.ctrl=team===0?A.P.indexOf(ib)","A.crossed=false;if(!A.prOn&&arcRunR(team)>.72)A.timer=.7;A.ctrl=team===0?A.P.indexOf(ib)")
r("const t=[0,[40,42],[40,8],0,[62,30]][q.i];arcMove(q,mir(A.off,t[0]),t[1],arcSpd(q)*.9);","const go9=arcRunR(A.off)>.72,t=(go9?[0,[46,46],[46,4],0,[44,29]]:[0,[40,42],[40,8],0,[62,30]])[q.i];arcMove(q,mir(A.off,t[0]),t[1],arcSpd(q)*(go9?1.05:.9));")
# you can see who is open up the floor
r("ball.h!==me||!A.crossed)return;/* who is open */","ball.h!==me||!(A.crossed||A.brk>0))return;/* who is open */")
# playbook rows
r('["obrk","Against a press",OBRKS]]','["obrk","Against a press",OBRKS],["orun","Fast break",ORUN],["oreb","When we shoot",OREB]]')
r("A.dm.r===(i===2?3:i)","A.dm.r===(i<2?i:i+1)")
r("A.dm.r={osys:0,oauto:1,obrk:3}[b.dataset.or]","A.dm.r={osys:0,oauto:1,obrk:3,orun:4,oreb:5}[b.dataset.or]")
r("JSON.stringify([UI.osys,UI.oauto,UI.obrk])","JSON.stringify([UI.osys,UI.oauto,UI.obrk,UI.orun,UI.oreb])")
r('m.r=d==="d"?(m.r===0?1:3):m.r===3?1:m.r===1?0:2;','m.r=d==="d"?(m.r===0?1:m.r===1?3:Math.min(5,m.r+1)):m.r===3?1:m.r>3?m.r-1:m.r===1?0:2;')
r("OROWS()[m.r===3?2:m.r]","OROWS()[m.r>2?m.r-1:m.r]")
r('L[v][1]}</div></div>`;}).join("")}\n <div class="arc-dm-r"><div class="arc-dm-n">What your five','v==="auto"&&k==="orun"?`Right now: ${arcRunR(0)>.72?"push it every chance":arcRunR(0)>.3?"run when it is there":"walk it up"}.`:v==="auto"&&k==="oreb"?`Right now: ${arcGlassR(0)>.75?"four crash the glass":arcGlassR(0)>.36?"three go, two get back":arcGlassR(0)>.16?"two go, three get back":"one goes, four get back"}.`:L[v][1]}</div></div>`;}).join("")}\n <div class="arc-dm-r"><div class="arc-dm-n">What your five')
r('<p class="sm"><b>Rebounds:</b>','<p class="sm"><b>Fast breaks:</b> after a steal or a rebound, two teammates sprint wide to the corners, one big runs to the rim and the other trails for a jumper. If a big gets the board, throw it out to a guard first. Watch for OPEN up the floor and throw it ahead. In the playbook you pick how much you run, and whether your team crashes the glass or gets back.</p><p class="sm"><b>Rebounds:</b>')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok fb")
