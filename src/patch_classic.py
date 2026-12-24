import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
C=open("classic.js").read()
i=s.index("function arcSetup(){");j=s.index("\n",i);old=s[i:j]
k=old.index("<b>Controls:</b>");C=C.replace("@@HELP@@\n",old[k:]+"\n");assert "arcgo" not in old[k:]
s=s[:i]+C+s[j+1:]
r('if(a==="arcgo"){UI.arcMins=+v;','if(a==="arcset"){if(el.dataset.k==="mins"){UI.arcMins=+v;lsSet("hdMins",v);}else arcFeelSet(v);const y=document.querySelector(".modal .sheet"),t=y?y.scrollTop:0;arcSetup();const y2=document.querySelector(".modal .sheet");if(y2)y2.scrollTop=t;return;}\n if(a==="arcgo"){UI.arcMins=+v;')
r("mins=(opts&&opts.mins)||UI.arcMins||4;","mins=(opts&&opts.mins)||arcMinsPref();")
r("arrow:1,cpuScrT:3};","arrow:1,cpuScrT:3,cls:arcFeel()==='cls'};")
# in-game switch
r('<button class="btn sm arc-fs" id="arcFull">','<button class="btn sm arc-fs" id="arcFeelB">Feel: ${AFEEL[arcFeel()][0]}</button><button class="btn sm arc-fs" id="arcFull">')
r('document.getElementById("arcHp").onclick=hpBtn;','document.getElementById("arcHp").onclick=hpBtn;document.getElementById("arcFeelB").onclick=arcFeelBtn;')
# weight
r("function arcSpd(q){return (11.7+q.r.spd*.078)","function arcSpd(q){return (ARC.cls?q.team===ARC.off?.9:.955:1)*(11.7+q.r.spd*.078)")
r("q.post?.55:tb?1.31:1)","q.post?.55:tb?(A.cls?1.25:1.31):1)")
r("mx=brake?56+sq*.16:(40+sq*.21)*(1-.44*Math.min(1,sp/24));","const W=A.cls?q.team===A.off?.80:.95:1;mx=W*(brake?56+sq*.16:(40+sq*.21)*(1-.44*Math.min(1,sp/24)));")
r("L=(me?62:52)+sq*.12,","L=W*((me?62:52)+sq*.12),");r("mx=me?98:70;}","mx=W*(me?98:70);}")
r("1-Math.exp(-dt*(me?34:22));q.acx","1-Math.exp(-dt*(me?34:22)*(A.cls?.7:1));q.acx")
r("arcEase(q,fx*F-fy*S,fy*F+fx*S,dt,175);","if(A.cls){F*=.84;S*=.86;}arcEase(q,fx*F-fy*S,fy*F+fx*S,dt,A.cls?140:175);")
r("q.mcd=q.mvD+.12;","q.mcd=q.mvD+(A.cls?.34:.12);")
# bodies stop you
r(".25,.7):.78,wa=",".25,.7):A.cls?.9:.78,wa=")
# possessions
r("p=A.pl,P=p&&PLAYS[p.k].ph[p.ph];\n if(A.hb9","p=A.pl,P=p&&PLAYS[p.k].ph[p.ph],HD=arcHold();\n if(A.hb9")
r("if(h.i>=3&&d<13.5&&d>2.8&&A.brk<=0&&","if(h.i>=3&&!(HD&&d>6)&&d<13.5&&d>2.8&&A.brk<=0&&")
r("-urg*.52-(late?.2:0)-(fast?.28:0),","-urg*.52-(late?.2:0)-(fast?.28:0)+(HD?.34:0),")
r("if(A.plT>0||d<17||A.shot<9","if(A.plT>0||t===1&&arcHold()||d<17||A.shot<9")
r("if((A.oopCd||0)<=0&&bp){const c=arcOopBest(h,null);","if((A.oopCd||0)<=0&&bp&&!(HD&&R()<.85)){const c=arcOopBest(h,null);")
r("else if(dv>T-.10&&d>7||","else if(dv>T-(HD?.02:.10)&&d>7&&!(HD&&lanes.n>.35)||")
r("if(d<8.2&&(h.dv9>0||fast||d<4.6)){","if(d<8.2&&(h.dv9>0||fast||d<4.6)&&!(HD&&con<3&&d>3)){")
r("dur:lb?oo.T:Math.max(.25","dur:lb?oo.T:(A.cls?1.1:1)*Math.max(.25")
# clock
r("A.nx=1-q.team;A.next=","A.nx=1-q.team;A.mk9=s.foul?0:1;A.next=")
r('A.rn=[0,0];A.leg=A.leg.map(v=>Math.min(1,v+.25));arcSfx("whistle");arcSay(`${A.o.name} takes','A.rn=[0,0];A.mk9=0;A.leg=A.leg.map(v=>Math.min(1,v+.25));arcSfx("whistle");arcSay(`${A.o.name} takes')
r(" if(A.state===\"dead\"){A.timer-=dt;"," arcRunClock(dt);\n if(A.state===\"dead\"){A.timer-=dt;")
r("A.per++;A.clock=60;","A.per++;A.clock=Math.max(60,A.mins*15);")
r("A.clock<A.mins*60*.32,w=","A.clock<Math.min(240,A.mins*60*.32),w=")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok classic")
