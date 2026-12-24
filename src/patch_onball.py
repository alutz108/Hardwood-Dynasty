import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
i=s.index("function arcStr(");s=s[:i]+open("onball.js").read()+s[i:]
r("arcScram(dt);arcPostTick(dt);","A.P.forEach(q=>{q.gd9=0;});arcScram(dt);arcBody(dt);if(A.state==='dead')return;arcPostTick(dt);")
# speed after contact
r("function arcSpd(q){return ","function arcSpd(q){return (q.bdS>0?.34:q.rdS>0&&ARC.ball.h===q?q.rdS:1)*")
# your man when you hold the stance button
r("function arcLock(q,dt){const A=ARC,h=A.ball.h;if(!A.l2||A.off!==1||!h||h.team!==1||q.z>0||q.chg>0)return false;","function arcLock(q,dt){const A=ARC,h=A.ball.h;if(!A.l2||A.off!==1||!h||h.team!==1||q.z>0||q.chg>0)return false;if(!(q.lag>0)&&arcOnBall(q,h,dt,arcSpd(q),true))return true;")
# everybody else on the ball
r("const bl=h||b,hasB=h===m;","const bl=h||b,hasB=h===m;if(hasB&&!A.pr&&arcOnBall(q,m,dt,spd))return true;")
# he reads the move, or he doesn't
r("clamp(.46+G9.g*.20-","clamp(.33+arcQk(q,d)*.16+G9.g*.16-")
r("q.mvA=at;at.sg=sg;","q.mvA=at;if(!at.r)d.rdg=.5;at.sg=sg;")
r("const d=at.d;if(!at.r)return;","const d=at.d;if(!at.r){arcMirror(q,d,at.sg);return;}")
r("function arcSpd(q){return (q.bdS>0?.34:","function arcSpd(q){return (q.bdS>0?.2:")
r("(A.cls?.9:.78)-(opp&&h","(h&&h.bdS>0?.98:A.cls?.9:.78)-(opp&&h")
# chest room
r("(A.ball.h===a||A.ball.h===c)&&!a.dk&&!c.dk?.38:0;","(A.ball.h===a||A.ball.h===c)&&!a.dk&&!c.dk?.38:a.team!==c.team&&A.crossed&&A.state==='live'&&(A.ball.h===a||A.ball.h===c)&&!a.dk&&!c.dk&&a.z<=0&&c.z<=0?.5:0;")
# wall at the rim: a man squared up in front makes it a tough finish
r("if(eS&&fin&&d<7){const D=arcOnBody(q,3.4);if(D)","if(fin&&d<9&&!lob){const D=arcOnBody(q,3.3);if(D&&!(D.lag>.1)&&!(D.stuck>0)&&!(D.biT>0))base*=.84-clamp(D.r.idf-68,-10,24)*.003;}if(eS&&fin&&d<7){const D=arcOnBody(q,3.4);if(D)")
# counters
r("if(h.rbT>.22){arcSteer(h,0,0);return;}if(h.mvT>0)return;","if(h.rbT>.22){arcSteer(h,0,0);return;}if(h.mvT>0)return;if(arcCounter(h,dt))return;")
# poses: arm bar on the hip, off arm up to protect the ball
r("   else if(q.pdf9&&q.z<=0){","   else if(q.rd9&&!has&&q.z<=0){o.set=\"def\";o.low=.2;o.ik={L:[-.30,.64*H,.92],R:[.80,.60*H,.80],eL:[-.95,-.15,.2],dL:[.85,.25,.3],w:.85};}\n   else if(q.pdf9&&q.z<=0){")
r("else o.ik={L:T};o.ik.w=.9;}","else o.ik={L:T};o.ik.w=.9;}else if(!q.post&&!(q.mvT>0)&&!(S&&S.ov)&&arcShield(q)){o.ik=q.sd>0?{L:[-.98,.60*H,.62],eL:[-.9,-.2,-.2],w:.8}:{R:[.98,.60*H,.62],eR:[.9,-.2,-.2],w:.8};}")
i=s.index("function arcCounter(");s=s[:i]+"function arcShield(q){const D=arcNearest(q,1-q.team),d=D?arcD2(D,q):9;return q.sh9=d<(q.sh9?3.7:3.1);}\n"+s[i:]
r("On defense hold ${gpAct(\\\"hold\\\")} to hold your ground","On defense hold ${gpAct(\\\"hold\\\")} to hold your ground") if False else None
r('<p class="sm"><b>Rebounds:</b>','<p class="sm"><b>Guarding the ball:</b> hold ${gpAct("hold")} to get in a stance and stay between your man and the rim. Lean with the left stick to take away a side. Beat him to the spot and he runs into your chest. If he gets to your hip you ride him wide. ${gpAct("sprint")} helps you recover, but you foul more. With the ball, turbo into a set defender gets you stood up, so move him first with a dribble move.</p><p class="sm"><b>Rebounds:</b>')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok onball")
