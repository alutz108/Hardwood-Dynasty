# Behind high: higher, looking down more
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("hi?(off?16.5:18)+(port?4:0)","hi?(off?22.6:24)+(port?4:0)")
r("(port?17:hi?17:13.5)","(port?17:hi?23:13.5)")
r("c:[g.fp[0]+c*(hi?11:12)","c:[g.fp[0]+c*(hi?10:12)")
r("hi?(off?23:26)+(port?5:0)","hi?(off?22.5:25)+(port?5:0)")
r("fv:(port?60:47)*Math.PI/180","fv:(port?60:hi?52:47)*Math.PI/180")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok hicam")
