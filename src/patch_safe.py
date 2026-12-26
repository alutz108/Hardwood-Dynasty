# The freeze: one bad line in the drawing stopped the whole loop. Fix the line, and never let one error stop the game
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r('ch=(P.rd||[]).find(','ch=[...(P.rd||[])].find(')
r("function arcLoop(now){const A=ARC;if(!A)return;","""function arcLoop(now){const A=ARC;if(!A)return;A.lpS=0;try{arcLoop1(now);if(A.lpS)A.er9=0;}catch(e){A.er9=(A.er9||0)+1;if(A.er9<3||A.er9%300===0){console.warn("game loop",e);lsSet("hdErr",String(e&&e.stack||e).slice(0,600));}
 if(ARC!==A)return;/* the same thing over and over: drop whatever was on screen and start a fresh possession */if(A.er9===90||A.er9===240)try{A.show=null;A.showW=0;A.cu=null;A.cc=null;A.dm=null;A.ft=null;if(A.gl){A.gl.rp=null;A.gl.fade=0;}if(!A.result)arcHalfSet(A.off===1?1:0);}catch(x){}
 if(!A.lpS)A.raf=requestAnimationFrame(arcLoop);}}
function arcLoop1(now){const A=ARC;if(!A)return;""")
r("arcClkEl();}else arcDraw();A.raf=requestAnimationFrame(arcLoop);}","arcClkEl();}else arcDraw();A.lpS=1;A.raf=requestAnimationFrame(arcLoop);}")
# the words and tags are never worth stopping for
r("\n g3Hud(oc,hdp);}","\n try{g3Hud(oc,hdp);}catch(e){if(!g.hudE){g.hudE=1;console.warn('hud',e);lsSet('hdErr',String(e&&e.stack||e).slice(0,600));}}}")
r("catch(e){L.length=0;return true;}const av","catch(e){L.length=0;return true;}const dr=()=>{while(L.length)try{gl.deleteSync(L.shift());}catch(e){}};const av")
r("if(now-(g.dn9||0)>300){L.length=0;return true;}","if(now-(g.dn9||0)>300){dr();return true;}")
# crowd close-ups run on the game's own time, not on how many pictures got drawn
r('if(A.state==="dead"){A.timer-=dt;if(A.ibs)','if(A.state==="dead"){if(A.cc&&A.cc.t>0){A.cc.w9=(A.cc.w9||0)+dt;if(A.cc.w9>A.cc.T+.2)A.cc=null;}A.timer-=dt;if(A.ibs)')
# eight minute halves unless he picks something else
r('const v=+lsGet("hdMins");UI.arcMins=AMINS.some(m=>m[0]===v)?v:4;','const v=+lsGet("hdMins8");UI.arcMins=AMINS.some(m=>m[0]===v)?v:8;')
r('lsSet("hdMins",v)','lsSet("hdMins8",v)',2)
r('[4,"Standard"],[6,"Longer"],[8,"8 minutes"]','[4,"Short"],[6,"Medium"],[8,"Standard"]')
r("UI.arcMins=+v;UI.modal=null;","UI.arcMins=+v;lsSet('hdMins8',v);UI.modal=null;")
r('m>=8?`${m*2} minutes of game clock.`:m===4?"The standard game.":m===2?"A quick one.":"A little longer than standard."','m===8?"The standard game. 16 minutes of game clock.":m>8?`${m*2} minutes of game clock.`:m===2?"A quick one.":"A little shorter than standard."')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok safe")
