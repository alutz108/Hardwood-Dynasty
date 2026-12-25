import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("function formOf(q){");s=s[:i]+open("ftroutine.js").read()+s[i:]
r("L=ftLeg(q,o.f),set=","L=o.L||ftLeg(q,o.f),set=")
r("if(o.ftl)ftBody(st,q,o,P);if(q.jm)yaw+=jmYaw(q);ry=0;ik=null;","if(o.ftl){if(o.frt)frBody(st,q,o,P);else ftBody(st,q,o,P);}if(q.jm)yaw+=jmYaw(q);ry=0;if(!o.frt)ik=null;")
r('o.mode==="dunk"?40:16','o.frt?70:o.mode==="dunk"?40:16',2)
r("A.ft.ph==='set'&&A.ft.w>.95&&!shooting","A.ft.ph==='set'&&!shooting")
r("if(A.ft&&A.ft.q===q&&!o.ftl)o.ftb=has?30:9;","if(A.ft&&A.ft.q===q&&!o.ftl)o.ftb=has?30:9;frTick(q,o,dt,H,shooting,has);")
r(":hpW(T,B);q.hpb=w;",":o.frt?frBall(o,hpW(T,B)):hpW(T,B);q.hpb=w;")
r("const k=snap||b.free||b.made?","const k=h&&h.frw>.3?1:snap||b.free||b.made?")
r("g.bs=(g.bs||0)+dt*(b.shot?","g.bs=(g.bs||0)+dt*(h&&h.frS!=null?h.frS*dirOf(h.team):b.shot?")
r("F.w>(F.i?1.45:1.75)","F.w>frGo(q)")
# the player card
i=s.index("function formRow(p,mine){");j=s.index("\n",i);L=s[i:j];assert L.endswith('</div>`;}'),L[-40:]
s=s[:i]+L[:-1]+"}"+s[j:]
s=s[:i]+L[:-2]+"+frRow(p,mine);}"+s[j:]
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok ftroutine")
