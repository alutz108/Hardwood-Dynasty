# Don't draw people the camera can't see
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("if(!q&&d<7)continue;(r<10&&d<","if(!q&&d<7)continue;if(r>=10&&!hpSeen(g,x,z))continue;(r<10&&d<")
r("function hpUpload(g){","""function hpSeen(g,x,z){const m=g.vp;if(!m)return true;let L=0,R=0,T=0,B=0,N=0;for(const y of[0,7])for(const e of[-2.6,2.6]){const X=m[0]*(x+e)+m[4]*y+m[8]*z+m[12],Y=m[1]*(x+e)+m[5]*y+m[9]*z+m[13],W=m[3]*(x+e)+m[7]*y+m[11]*z+m[15];if(W<.5){N++;continue;}if(X<-W*1.06)L++;if(X>W*1.06)R++;if(Y<-W*1.06)B++;if(Y>W*1.06)T++;}return N<4&&L+N<4&&R+N<4&&T+N<4&&B+N<4;}
function hpUpload(g){""")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok cull")
