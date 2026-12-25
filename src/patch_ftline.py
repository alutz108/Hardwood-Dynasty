s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("function jmBody(st,q,o,P,c){");s=s[:i]+open("ftline.js").read()+s[i:]
r("if(o.clip!=='pump'&&q.p&&!ARC.show)jmBody(st,q,o,P,c);","if(o.clip!=='pump'&&q.p&&!ARC.show)jmBody(st,q,o,P,c);if(o.ftl)ftBody(st,q,o,P);")
r('o.clip=q.hk9?"hook":HPF[fm.k]||"shot";','o.ftl=A.ft&&A.ft.q===q||jf&&g.ls&&g.ls.ft;if(o.ftl)q.hk9=false;o.clip=q.hk9?"hook":HPF[fm.k]||"shot";')
# square to the rim the whole way, and the same stance while he waits
r("hpSamp(c,o.f,P);yaw+=P.r;if(o.clip!=='pump'","hpSamp(c,o.f,P);if(!o.ftl)yaw+=P.r;if(o.clip!=='pump'")
r(" if(st.key!==key){if(st.key){hpCopy("," if(o.ftb&&o.mode==='loco'&&sp<1)ftBody(st,q,{f:-o.ftb},P);if(st.key!==key){if(st.key){hpCopy(")
r("else if(shooting||jf){q.kd9=null;","else if(A.ft&&A.ft.q===q&&has&&A.ft.ph==='set'&&A.ft.w>.95&&!shooting){/* a couple of dribbles, then he sets his feet and finds the rim */q.kd9=null;q.hk8=0;q.hk9=false;o.mode='shot';o.ftl=true;o.clip=HPF[fm.k]||'shot';o.f=50;}\n  else if(shooting||jf){q.kd9=null;")
r("}const r=hpAnimate(q,Math.max(dt,1e-4),o);q.hpt=r.top;q.hpMode=o.mode;","}if(A.ft&&A.ft.q===q&&!o.ftl)o.ftb=has?30:9;const r=hpAnimate(q,Math.max(dt,1e-4),o);q.hpt=r.top;q.hpMode=o.mode;")
r("put(q,74.4,25);","put(q,73.5,25);")
r("F.w>(F.i?.75:1.15)","F.w>(F.i?1.45:1.75)")
import re
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok ftline")
