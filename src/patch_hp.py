import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("/* center-hung scoreboard */",open("hp.js").read()+"/* center-hung scoreboard */")
# build it with the renderer
r(" g3Arena(g,A,qvao,ivao);\n"," g3Arena(g,A,qvao,ivao);if(hpOn())hpNeed(()=>{if(ARC!==A||A.gl!==g||gl.isContextLost())return;try{hpInit(g,A);}catch(e){console.warn(e);g.hp=null;}});\n")
r("gl.deleteTexture(g.jer);g.jer=g.tex(g3Jerseys(A));","gl.deleteTexture(g.jer);g.jer=g.tex(g3Jerseys(A));if(g.hp){gl.deleteTexture(g.hp.jer);g.hp.jer=g.tex(hpJerseys(A,g.hp.jw));}")
# pose after the hands are known, before the ball
r("q.hL=g3V.mix(q.hL,L,m);q.hR=g3V.mix(q.hR,R_,m);q.rz=q.z;q.air=air;});","q.hL=g3V.mix(q.hL,L,m);q.hR=g3V.mix(q.hR,R_,m);q.rz=q.z;q.air=air;});if(g.hp)hpPose(dt);")
r("if(s.t<t0||!s.h2){p=W(q,HB);s.h2=p.slice();}else{","if(s.t<t0||!s.h2){p=W(q,HB);s.h2=p.slice();}else if(g.hp&&(s.fl||s.t<t0+.12)){p=hpBallShot(s,s.h2,t0);}else{")
r("if(has&&h.shB){p=W(h,h.shB);snap=1;}","if(g.hp&&h.hpb){p=h.hpb;snap=1;}else if(has&&h.shB){p=W(h,h.shB);snap=1;}")
# the shot resolves when the real ball does
r("if(f>=1){A.state=\"live\";b.shot=null;const q=s.by;","if(f>=1&&s.t>=(s.T2||0)){A.state=\"live\";b.shot=null;const q=s.by;")
r("b.vx=(lx-b.x)/.75;b.vy=(ly-b.y)/.75;}else{","b.vx=(lx-b.x)/.75;b.vy=(ly-b.y)/.75;if(s.end&&!s.made){[b.x,b.z,b.y]=s.end.p;[b.vx,b.vz,b.vy]=s.end.v;}}else{")
r("airb:kind!==\"dunk\"","arc:formOf(q).arc,airb:kind!==\"dunk\"")
# draw
r("A.P.forEach((q,i)=>{if(g3Follow()&&g.eye&&q!==A.P[A.ctrl]","A.P.forEach((q,i)=>{if(g.hp){q.tp=q.hpt+(q.hp?0:0);return;}if(g3Follow()&&g.eye&&q!==A.P[A.ctrl]")
r("nP=g.n;g3Extras(g);","nP=g.n;g3Extras(g);if(g.hp)hpUpload(g);")
r("return;\n  g3Body(g,{x:r.x","return;\n  (g.hp?hpExtra:g3Body)(g,{x:r.x")
r("K.sh,120);g3Body(g,{x:bs?","K.sh,120);(g.hp&&g.hq?hpExtra:g3Body)(g,{x:bs?")
r(">.55;g3Body(g,{x:cx",">.55;(g.hp&&g.hq?hpExtra:g3Body)(g,{x:cx")
r("if(!g.lo){ip(1);DI(nP);}","if(!g.lo){ip(1);DI(nP);if(g.hp)hpDraw(g,1);}")
r("gl.uniform1f(U.uSA,g.hq?.26:.34);DI(g.n);","gl.uniform1f(U.uSA,g.hq?.26:.34);DI(g.n);if(g.hp)hpDraw(g,2,.16,-.34,g.hq?.26:.34,true);")
r("gl.uniform2f(U.uSh,x,y);gl.uniform1f(U.uSA,.12);DI(nP);","ip(2);gl.uniform2f(U.uSh,x,y);gl.uniform1f(U.uSA,.12);DI(nP);if(g.hp)hpDraw(g,2,x,y,.12);")
r("DI(g.n-nP);}else DI(g.n);","DI(g.n-nP);}else DI(g.n);if(g.hp){hpDraw(g,0);gl.useProgram(g.ip.p);}")
# replays keep the skeletons
r("s.n=g.n;s.nP=nP;","s.n=g.n;s.nP=nP;if(g.hp){const hn=g.hp.n*372;if(!s.hb||s.hb.length<hn)s.hb=new Float32Array(hn);s.hb.set(g.hp.bone.subarray(0,hn));s.hn=g.hp.n;}else s.hn=0;")
r("g.n=a.n;g.rbp=","if(g.hp&&a.hn){const n=a.hn*372,B=g.hp.bone,q=b.hn===a.hn?b.hb:a.hb;for(let k=0;k<n;k++)B[k]=a.hb[k]+(q[k]-a.hb[k])*f;g.hp.n=a.hn;}g.n=a.n;g.rbp=")
r("nP=g3RpFrame(g);g3Cam(dt);","nP=g3RpFrame(g);g3Cam(dt);if(g.hp)hpUpload(g);")
# defenders leave their feet when there is a shot to contest, not at random
r("if(hasB&&q.team===1&&!b.shot&&R()<dt*.1)q.vz=12;","if(hasB&&q.team===1&&!b.shot&&R()<dt*(A.gl&&A.gl.hp?(A.aDown&&performance.now()-A.aT>200?2.4:0):.1))q.vz=12;")
r("if(A.cpuShoot>0){A.cpuShoot-=dt;","if(A.cpuShoot>0){A.cpuShoot-=dt*(A.gl&&A.gl.hp?1.18:1);")
r("function arcSetup(","function hpWarm(){if(hpOn()&&typeof WebGL2RenderingContext!=='undefined')try{hpNeed(()=>{});}catch(e){}}\nfunction arcSetup(")
r("d<(a.team!==c.team?1.9:1.5)&&d>0","d<(a.team!==c.team?A.gl&&A.gl.hp?2.12:1.9:1.5)&&d>0");r("R1=opp?1.9:1.5","R1=opp?A.gl&&A.gl.hp?2.12:1.9:1.5")
r("else if(g.sc>.55)g.sc=Math.max(.55,g.sc-.15);}","else if(g.sc>.55)g.sc=Math.max(.55,g.sc-.15);else if(g.hp&&m>36){g.hp=null;A.P.forEach(q=>{q.hp=null;q.hpb=null;});arcSay('Switched to the classic players to keep the game smooth.');}}")
# contact
r("const h=A.ball.h,opp=a.team!==c.team,","const h=A.ball.h,opp=a.team!==c.team;if(opp)hpBump(a,c,dx/d,dy/d);const ")
# slower, fuller releases to match the recorded jump
for a,b in((".41,lead",".56,lead"),(".48,lead",".62,lead"),(".44,lead",".60,lead"),(".35,lead",".47,lead"),("Barely leaves the floor, pushes it from the chest\",rt:.52","Barely leaves the floor, pushes it from the chest\",rt:.62"),("Loads it behind his head\",rt:.52","Loads it behind his head\",rt:.66"),(".47,lead:.24,jump:-1.2",".62,lead:.24,jump:-1.2")): r("rt:"+a if a[0]=="." else a,"rt:"+b if b[0]=="." else b)
r('<button class="btn sm arc-fs" id="arcFull">','<button class="btn sm arc-fs" id="arcHp">${hpOn()?"Players: New":"Players: Classic"}</button><button class="btn sm arc-fs" id="arcFull">')
r('document.getElementById("arcGfx").onclick=g3QBtn;','document.getElementById("arcGfx").onclick=g3QBtn;document.getElementById("arcHp").onclick=hpBtn;')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok hp")
