# Laptop mode aims for a steady 60 instead of being happy near 50, and doesn't keep testing a sharper picture
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const slow=Math.max(g.lap?20.5:19.5,G.cap*1.3);","const slow=Math.max(g.lap?17.6:19.5,G.cap*1.3);")
r("if(m<Math.max(18.5,G.cap*1.06)&&G.n>0","if(m<Math.max(g.lap?17.05:18.5,G.cap*1.06)&&G.n>0")
r("if(G.up){G.up=0;G.hold=40;}","if(G.up){G.up=0;G.hold=g.lap?150:40;}")
# in laptop mode the bottom two sharpness steps did nothing: a floor held the picture at the third one
r("Math.min(1,Math.sqrt(5.4e5/(cw*chh","Math.min(1,Math.sqrt((g.lap?4.2e5:5.4e5)/(cw*chh")
# crisper edges the smaller the picture gets
r("c+=(c-e)*.24;c*=vec3(.955","c+=(c-e)*uT;c*=vec3(.955")
r("gl.uniform2f(u.uPx,1/w,1/h);full(null,w,h);gl.activeTexture","gl.uniform2f(u.uPx,1/w,1/h);gl.uniform1f(u.uT,.24+.5*Math.max(0,.8-(g.sc||1)));full(null,w,h);gl.activeTexture")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok steady60")
