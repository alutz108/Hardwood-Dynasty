import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("function arcAhead(q){");s=s[:i]+open("jumper.js").read()+s[i:]
r("function arcExtras(dt){const A=ARC,b=A.ball,me=A.P[A.ctrl];","function arcExtras(dt){const A=ARC,b=A.ball,me=A.P[A.ctrl];jmTick(dt);")
r("if(!(dt>0)||q.biT>0||q.mvT>0&&q.mvV&&A.ball.h===q)return;","if(!(dt>0)||q.biT>0||q.mvT>0&&q.mvV&&A.ball.h===q)return;if(q.jm&&jmDrive(q))return;")
# body
r("{const c=CL[o.clip]||CL.shot;hpSamp(c,o.f,P);yaw+=P.r;ry=0;ik=null;key+=o.clip;}","{const c=CL[o.clip]||CL.shot;hpSamp(c,o.f,P);yaw+=P.r;if(o.clip!=='pump'&&q.p&&!ARC.show)jmBody(st,q,o,P,c);if(q.jm)yaw+=jmYaw(q);ry=0;ik=null;key+=o.clip;}")
r("if(!q.hk8){q.hk8=1;q.hk9=(q.post","if(!q.hk8){q.hk8=1;q.hk9=q.jm?q.jm.ty==='hook':(q.post")
# odds
r("fd9=q.team===0&&A.md9&&!q.post&&!fin&&!lob","fd9=(q.jm?['fade','leg','turn'].includes(q.jm.ty):q.team===0&&A.md9&&!q.post)&&!fin&&!lob")
r(" if(fd9)base*=.92;"," if(fd9&&!q.jm)base*=.92;if(!fty&&!lob&&!fin)base*=jmK(q,kind);")
r("A.ball.shot={by:q,dkp,fnp,fty,","A.ball.shot={by:q,dkp,fnp,fty,jty:!fty&&q.jm&&(kind==='mid'||kind==='three')?q.jm.ty:null,")
# help
r('"Driving: floater. Standing: fadeaway"','"Driving: floater. Standing: fadeaway. Hold the stick to pick which way he fades"')
r("or keep holding to hang and switch hands.","or keep holding to hang and switch hands. <b>Jump shots:</b> get your feet set. Pulling up at a sprint or shooting on the move is harder, and good shooters feel it less.")
# words
r('s.pts===3?"buries the three":s.fty','s.pts===3?s.jty&&!["set","deep"].includes(s.jty)?JMS[s.jty].say.replace(" it"," the three"):s.jty==="deep"?"buries it from way downtown":"buries the three":s.fty')
r('"finishes at the rim":"knocks down the jumper"','"finishes at the rim":s.jty?JMS[s.jty].say:"knocks down the jumper"')
r('else{v=1;n="Jumper";}if(s.foul)','else{v=1;n="Jumper";}if(s.jty&&!["set","catch","deep"].includes(s.jty)){v+=.5;n=JMS[s.jty].n+(s.pts===3?" three":"");}if(s.foul)')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok jumper")
