# Classic camera: behind the ball, between Behind low and Behind high, players big in the picture
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r('["Sideline high",36,78]];','["Sideline high",36,78],["Classic",20,60]];')
r("(+v||0)%5;}return UI.arcCam;}","(+v||0)%6;}return UI.arcCam;}")
r("A.gl.cam%5<2);}","(A.gl.cam%6<2||A.gl.cam%6===5));}")
r("cm=G3_CAMS[g.cam%5]","cm=G3_CAMS[g.cam%6]")
r("A.gl.cam=UI.arcCam=(A.gl.cam+1)%5;","A.gl.cam=UI.arcCam=(A.gl.cam+1)%6;")
r("A.gl.cam=(A.gl.cam+d+4)%5;arcCam();","A.gl.cam=(A.gl.cam+d+5)%6;arcCam();")
r("const hi=g.cam%5===1,","const hi=g.cam%6===1,kl=g.cam%6===5,")
r("dw=ibv?(port?31:23)+(hi?5:0):hi?","dw=ibv?(port?31:23)+(hi?5:kl?2:0):kl?(off?18.5+clamp(sp-12,0,12)*.1:21)+(port?6:0):hi?")
r("let hh=ibv?(port?17:hi?23:13.5)","let hh=ibv?(port?17:hi?23:kl?15.5:13.5)")
r("(g.fd-23)*.2:hi?","(g.fd-23)*.2:kl?(off?13.2:14.6)+(port?3:0):hi?")
r("c:[g.fp[0]+c*(hi?10:12),(hi?.4:port?2.6:1.9)","c:[g.fp[0]+c*(hi?10:kl?10.5:12),(hi?.4:kl?1.3:port?2.6:1.9)")
r("g.fp[1]+s*12],fv:(port?60:hi?52:47)","g.fp[1]+s*(kl?10.5:12)],fv:(port?60:hi?52:kl?45:47)")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok classiccam")
