import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
def cut(name):
    global s
    i=s.index("function "+name+"(");d=0
    for j in range(s.index("{",i),len(s)):
        if s[j]=="{":d+=1
        elif s[j]=="}":
            d-=1
            if d==0:break
    s=s[:i]+s[j+1:]
cut("arcZone")
i=s.index("const arcAvg=");s=s[:i]+open("zone.js").read()+s[i:]
r("if(A.po9!==off||A.state===\"inbound\"){A.po9=off;","if(A.po9!==off||A.state===\"inbound\"){A.po9=off;A.poN=(A.poN||0)+1;")
r("if(!A.crossed||A.state!==\"live\"||arcPressing(q.team))return false;const rim=rimOf(1-q.team);","if(!A.crossed||A.state!==\"live\"||arcPressing(q.team)||arcIsZone(A.d[q.team].set))return false;const rim=rimOf(1-q.team);")
r("arcTeamHelpTick(dt);arcBody(dt);","arcTeamHelpTick(dt);arcZTip();arcBody(dt);")
# offense
r("if(A.cutT===undefined)A.cutT=1.5;","if(A.cutT===undefined)A.cutT=1.5;if(arcIsZone(zd)&&A.crossed&&A.state==='live'&&!A.pl&&!A.pr&&!(A.brk>0)&&!A.fb){const g=arcZoneSpot(q,off,h,dt);if(g)return g;}")
r("v:(Math.max(e,.72)+post)*(1-r)-r*.75-.04}","v:(Math.max(e,.72)+post)*(1-r)-r*.75-.04+arcZPass(h,q)}")
r("-(fast&&d<21&&A.shot>16?.26:0)","-(fast&&d<21&&A.shot>16?.26:0)-(arcIsZone(A.d[0].set)&&A.shot>10&&con<3.6&&d>17?.24:0)")
r("&&d<(MQ.b>.35?18.5:13.5)&&d>2.8","&&d<(MQ.b>.35?18.5:13.5)&&!(arcIsZone(A.d[0].set)&&d>10)&&d>2.8")
r("if(A.plT>0||t===1&&arcHold()||d<17||A.shot<9||h.i>2&&h.r.drb<62)return;","if(A.plT>0||t===1&&arcHold()||d<17||A.shot<9||h.i>2&&h.r.drb<62)return;if(arcIsZone(A.d[1-t].set)&&R()<.5){A.plT=4.2;return;}")
# two more zone busters
r(" pnr:{n:\"High screen\"",""" hilo:{n:"High-low",d:"Zone buster. A big flashes to the foul line, catches it, and the other one dives behind the zone.",ph:[
  {m:{h:[66,6,.6],d:[75.5,0,1.1],e:[88.4,-10.5],a:[71,18],c:[72,-18.5]},w:"da",rd:"d",to:2.6,cue:"High-low. Get it to {d} at the foul line."},
  {m:{h:[66,7,.4],e:[86.8,-3.4,1.26],a:[84,21.6,.9],c:[84,-21.6,.9]},rd:"eac",to:2.6,hold:1,cue:"{e} dives. Drop it in!"}]},
 zscr:{n:"Screen the wing",d:"Zone buster. A big screens the back of the zone and your shooter slides to the corner behind it.",ph:[
  {m:{h:[66,-6,.6],a:[72,16.5],c:[70.5,-18.5],d:[75.5,-2],e:[82,8,.95]},w:"ae",to:2.3,cue:"Screen the wing. {a} is the shooter."},
  {m:{h:[66.5,-1,.5],a:[87.6,21.9,1.3],c:[72,-18.5,.5],d:[75.5,2,.5],e:[83.5,14,1.0,"s"]},rd:"ae",to:2.8,hold:1}]},
 pnr:{n:"High screen\"""".replace('screen\\"','screen"'))
r('"lob","over","pnr"]','"lob","over","hilo","zscr","pnr"]')
r("over:R.a,pnr:R.e}[k]","over:R.a,hilo:R.d,zscr:R.a,pnr:R.e}[k]")
r("if(z&&k!==\"over\")v-=k===\"stagger\"||k===\"elev\"?6:k===\"pnr\"||k===\"lob\"?8:16;","if(z&&k!==\"over\"&&k!==\"hilo\"&&k!==\"zscr\")v-=k===\"stagger\"||k===\"elev\"?13:k===\"pnr\"?11:k===\"lob\"?15:18;")
r("-8,18):20,pnr:()=>","-8,18):20,hilo:()=>z?r(R.d).mid*.3+r(R.d).pas*.25+Math.max(r(R.e).dnk,r(R.e).fin)*.45+(D===\"z23\"||D===\"box1\"?5:D===\"z131\"?-4:1):18,zscr:()=>z?r(R.a).thr*1.03+(D===\"z23\"?2:-1):18,pnr:()=>")
r("(k===\"pnr\"||k===\"over\"?q.r.mid*.2:0)","(k===\"pnr\"||k===\"over\"?q.r.mid*.2:k===\"hilo\"?q.r.mid*.4+q.r.pas*.4:0)")
r("if(k===\"stagger\"||k===\"elev\")R.a=","if(k===\"stagger\"||k===\"elev\"||k===\"zscr\")R.a=")
r("if(p.k===\"post\"&&c===\"e\"){p.got=1;","if(p.k===\"hilo\"&&c===\"d\"&&p.ph===0){arcPhase(1);p.R9=1;return;}if(p.k===\"post\"&&c===\"e\"){p.got=1;")
r("if(p.k!==\"over\"){arcPlEnd();return;}","if(p.k!==\"over\"&&p.k!==\"hilo\"){arcPlEnd();return;}")
# against box and one, run it for somebody else. not the man they chase
r("const M=ARC.P.filter(q=>q.team===t&&q!==h),R={h},top=","const bx9=ARC.d[1-t].set===\"box1\"?arcStar(t):null,M=ARC.P.filter(q=>q.team===t&&q!==h),R={h},top=")
r("const shooter=q=>q.r.thr-(q.i===4?6:0);","const shooter=q=>q.r.thr-(q.i===4?6:0)-(q===bx9?40:0);")
# coaches throw a zone at teams that can't shoot, as a change-up
r("if(n(\"t\")>=4)w.set=","{const ts=arcAvg(0,\"thr\");if(w.set===\"man\"&&L.filter(z=>z.k===\"t\").length<3&&(ts<60&&A.coN%3===2||ts<65&&(A.o.id||0)%3===0&&A.coN%5===4))w.set=(A.o.id||0)%4===1?\"z32\":\"z23\";}if(n(\"t\")>=4)w.set=")
# hud and help
r("arcGlassHud(c,g);","arcGlassHud(c,g);arcZoneHud(c,g,me);")
r('<p class="sm"><b>Rebounds:</b>','<p class="sm"><b>Against a zone:</b> your bigs flash to the foul line and behind the zone, and shooters stand in the gaps. Get it to the middle, then look low or to the corners. Playing zone yourself, let go of the stick and your man covers his spot, or steer him to the blue ring.</p><p class="sm"><b>Rebounds:</b>')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok zone")
