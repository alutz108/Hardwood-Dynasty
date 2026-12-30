# v139: solid backboard from behind, no carried-over buttons, floor names without positions, driving past a man who bit on the fake
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("/* ============ the horn ============ */\n",open("/home/claude/fo/touch.js").read()+"/* ============ the horn ============ */\n")
# ---- 1. the glass
r("let hits=0,tH=0,py=p[1],evs=[];for(let i=1;i<1400;i++){py=p[1];","let hits=0,tH=0,py=p[1],evs=[],bk=(p[0]-bx)*sd>.05;for(let i=1;i<1400;i++){py=p[1];")
r("if(Math.abs(p[2]-25)<3.05&&p[1]>9.4&&p[1]<13.2){const e=(bx-p[0])*sd;if(e<R&&e>-.2){",
  "const wz9=Math.abs(p[2]-25)<3+R*.7&&p[1]>9-R*.7&&p[1]<12.9;if(!wz9)bk=(p[0]-bx)*sd>.05;else if(bk&&(p[0]-bx)*sd<R+.12){/* off the back of it: that ball is dead */p[0]=bx+sd*(R+.12);hpHit(v,w,[sd,0,0],.55,.35);evs.push([i*h,\"glass\",9]);if(keep)path.push(p.slice());return {in:0,bk:1,t:i*h,tH:i*h,hits:hits+1,p,v,w,path,evs};}\n  if(!bk&&Math.abs(p[2]-25)<3.05&&p[1]>9.4&&p[1]<13.2){const e=(bx-p[0])*sd;if(e<R&&e>-.2){")
r("else{arcLog(q,s);b.free=true;const dd=dirOf(q.team),sd0=","else if(s.fl&&s.fl.bk){arcLog(q,s);A.ltq=q;b.free=true;if(s.end)[b.x,b.z,b.y]=s.end.p,[b.vx,b.vz,b.vy]=s.end.v;arcSfx('whistle');arcSay(`${arcName(q)} hits the back of the backboard. Out of bounds.`);arcOut(1-q.team,s.sx,s.sy,{});}\n   else{arcLog(q,s);b.free=true;const dd=dirOf(q.team),sd0=")
r("if(A.gl){const W=b.made?[1,93,1,49]:[-9,103,-7,57];b.x=clamp(","if(A.gl){const W=b.made?[1,93,1,49]:[-9,103,-7,57],x09=b.x;b.x=clamp(")
r("b.y=clamp(b.y+(b.vy||0)*dt,W[2],W[3]);}if(b.z===fl)","b.y=clamp(b.y+(b.vy||0)*dt,W[2],W[3]);if(!b.made)bbBall(b,x09);}if(b.z===fl)")
r("function dkOK(q,d,con){","function dkOK(q,d,con){if(bbIn(q.x,q.y,q.team)||bbLow(q)&&Math.abs(q.y-25)<6)return false;")
r(' if(q.z>.3)return "lay";if(q.post||sp<6&&d<4.8)return big',' if(q.z>.3)return "lay";if(bbIn(q.x,q.y,q.team))return "rvl";if(q.post||sp<6&&d<4.8)return big')
r(" if(q.z>.3){P.tg=0;P.gx=q.x;P.gy=q.y;P.gd=0;"," if(!D.fl&&!(q.z>.3)&&bbLow(q))bbLay(q,P,D);\n if(q.z>.3){P.tg=0;P.gx=q.x;P.gy=q.y;P.gd=0;")
r("P.a0=P.gd>.7?Math.atan2(uy,ux):P.a1;P.ra=D.ra;","P.a0=P.gd>.7?Math.atan2(P.uy,P.ux):P.a1;P.ra=D.ra;")
r("function arcPutback(q){const A=ARC,","function arcPutback(q){if(bbIn(q.x,q.y,q.team))return false;const A=ARC,")
r("function arcJump(h){const A=ARC;","function arcJump(h){const A=ARC;if(bbNear(h)&&h.z<=0){h.ig=null;arcShoot(h,.5+R()*.3,false,true);return;}")
r("function lyCpuFlt(h,dt,d,con){if(d<5.6","function lyCpuFlt(h,dt,d,con){if(bbIn(h.x,h.y,h.team)||d<5.6")
# wherever he lets a layup go, it's on the front side of the glass
r(" if(d0>0?P.ex>rim+3:P.ex<rim-3)P.ex=rim+d0*3;"," if(!D.fl&&(P.gx+(P.ex-P.gx)*D.ra-rim)*d0>.35)P.ex=P.gx+(rim-d0*.5-P.gx)/D.ra;\n if(d0>0?P.ex>rim+3:P.ex<rim-3)P.ex=rim+d0*3;")
# the computer doesn't stand back there with it
r("if(h.mvT>0)return;if(A.gl&&A.gl.hp&&arcPumpCpu(","if(h.mvT>0)return;if(A.crossed&&bbIn(h.x,h.y,1)&&!h.post){const w9=bbWay(h),c9=arcContest(h),d9=Math.hypot(h.x-rimOf(1),h.y-25);if(bbNear(h)&&d9<7&&(A.shot<1.6||A.clock<1.2||R()<dt*(c9>3?5:1.4))){arcShoot(h,.55+R()*.3,false,true);return;}arcMove(h,w9.x,w9.y,arcSpd(h));return;}if(A.gl&&A.gl.hp&&arcPumpCpu(")
# a jumper from the deep corner: he slides out where he can see the rim while he gathers
r(" const nx=q.x+vx*.12,ny=q.y+vy*.12;if(nx<1.2"," if(!J.rel&&q.z<=0&&bbIn(q.x,q.y,q.team)){vx=-dirOf(q.team)*8.5;vy*=.4;}\n const nx=q.x+vx*.12,ny=q.y+vy*.12;if(nx<1.2")
r("else p[1]+=Math.sin(f*Math.PI)*(s.lob?5.5:pk==='l'?4.2:.7);snap=1;}","else p[1]+=Math.sin(f*Math.PI)*(s.lob?5.5:pk==='l'?4.2:.7);if(s.o||pk!=='b')bbArc(p,a,e,f,g.hp&&s.dur>.2?s.dur-.10:s.dur,s);snap=1;}")
# ---- 2. names
r("t=HC?me.p.ln.toUpperCase():`${jnum(me.p)} ${me.p.ln.toUpperCase()}`","t=HC?gnm(me.p,me.team):`${jnum(me.p)} ${gnm(me.p,me.team)}`")
r("q=['PG','SG','SF','PF','C'][me.i]+'  '+t;nmTag(c,g,p[0],y,q,me,","q=t;nmTag(c,g,p[0],y,q,me,")
r("nmTag(c,g,p[0],Math.max(30,p[1]-9),h.p.ln.toUpperCase(),h,","nmTag(c,g,p[0],Math.max(30,p[1]-9),gnm(h.p,h.team),h,")
r("pill(p[0],p[1]-2,`${jnum(h.p)} ${h.p.ln.toUpperCase()}`","pill(p[0],p[1]-2,`${jnum(h.p)} ${gnm(h.p,h.team)}`")
r('c.fillText(ic?gpName(GPI[arcMates().indexOf(q)][1]):["PG","SG","SF","PF","C"][q.i],p[0],p[1]-6.5)','c.fillText(ic?gpName(GPI[arcMates().indexOf(q)][1]):String(jnum(q.p)),p[0],p[1]-6.5)')
r("pill(`${jnum(q.p)} ${q.p.ln.toUpperCase()}`,pt[0],pt[1]-12","pill(`${jnum(q.p)} ${gnm(q.p,q.team)}`,pt[0],pt[1]-12")
r("nm=`#${jnum(e.p)} ${e.p.ln.toUpperCase()}`","nm=`#${jnum(e.p)} ${gnm(e.p,e.team)}`")
r("`#${jnum(N.e.p)} ${N.e.p.ln.toUpperCase()}`","`#${jnum(N.e.p)} ${gnm(N.e.p,N.e.team)}`")
# ---- 3. buttons
r("function arcA(down){if(ARC)ARC.shH=down?1:0;","function arcA(down){if(ARC)ARC.shH=down?1:0;if(ARC&&!down&&!ARC.ft&&(ARC.paused||ARC.state!=='live'&&ARC.state!=='shot')){/* letting go always counts, even on a dead ball */ARC.aDown=0;ARC.aOwn=null;ARC.fn9=0;ARC.bufS=null;return;}")
r("A.aDown=1;A.aT=performance.now();me.mvT=0;A.aJ=0;A.fn9=1;return;}","A.aDown=1;A.aOwn=me;A.aT=performance.now();me.mvT=0;A.aJ=0;A.fn9=1;return;}",1)
r("A.fn9=0;A.aDown=1;A.aT=performance.now();me.mvT=0;A.aJ=0;if(A.ball.h!==me){","A.fn9=0;A.aDown=1;A.aOwn=A.ball.h===me?me:null;A.aT=performance.now();me.mvT=0;A.aJ=0;if(A.ball.h!==me){")
r(" if(down){if(me.z>0)return;"," if(down){if(me.z>0)return;if(A.ball.h===me&&A.state===\"live\"&&(A.clk9||0)-(me.gb9===undefined?-9:me.gb9)<.32&&Math.hypot(rimOf(0)-me.x,25-me.y)>14)return;if(A.ball.h===me&&A.state===\"live\"&&bbNear(me)&&A.gl&&A.gl.hp){A.md9=false;me.mvT=0;if(Math.hypot(me.vx,me.vy)<5){A.aDown=1;A.aOwn=me;A.aT=performance.now();A.aJ=0;A.fn9=1;return;}A.aDown=0;arcShoot(me,.76+R()*.2,false,true);return;}")
r(' else if(A.aDown){A.aDown=0;if(A.ball.h===me&&A.state==="live"){',' else if(A.aDown){A.aDown=0;if(A.ball.h===me&&A.aOwn===me&&A.state==="live"){if(dbFar(me)){A.fn9=0;return;}')
r("function arcExtras(dt){const A=ARC,b=A.ball,me=A.P[A.ctrl];","function arcExtras(dt){const A=ARC,b=A.ball,me=A.P[A.ctrl];dbOwn();")
r("function gpLet(){GP.shoot=null;}","function gpLet(){GP.shoot=null;if(ARC&&!ARC.ft){ARC.aDown=0;ARC.bufS=null;}}")
r("hits=a=>!dq(a)&&hit(M[a]);if(!GP.use)return;","SK9=dbPads(B),hits=a=>!dq(a)&&hit(M[a])&&!SK9[M[a]];if(!GP.use)return;")
r('if(k==="e"&&!e.repeat)arcMoveBtn();if(k==="q"','if(!e.repeat&&dbKey(k)){A.kb=1;return;}if(k==="e"&&!e.repeat)arcMoveBtn();if(k==="q"')
r("&&!A.ball.pass.lob&&k!==\"l\"){A.bufP={","&&!A.ball.pass.lob&&k!==\"l\"){/* right on top of the last one: that was one pass, not two */if(A.ball.pass.t<.20)return;A.bufP={")
r("if(near){b.free=false;b.h=near;","if(near){b.free=false;b.h=near;near.gb9=A.clk9||0;")
r("A.ball.h=by;A.ball.pass=null;A.ball.free=false;","A.ball.h=by;by.gb9=A.clk9||0;A.ball.pass=null;A.ball.free=false;")
# ---- 4. by a man in the air
r("const dx=c.x-a.x,dy=c.y-a.y,d=Math.hypot(dx,dy);const gz9=","const dx=c.x-a.x,dy=c.y-a.y,d=Math.hypot(dx,dy);if(b9.h&&a.team!==c.team&&A.state==='live'&&(b9.h===a&&fbyOn(a,c)||b9.h===c&&fbyOn(c,a))){b9.h===a?fby(a,c,dt):fby(c,a,dt);continue;}const gz9=")
r("if(z.team===h.team||z.z>0||z.stuck>0||z.biT>0)return;const d=arcD2(z,h);if(d<bd)","if(z.team===h.team||z.z>0||z.stuck>0||z.biT>0||z.bit9>0)return;const d=arcD2(z,h);if(d<bd)")
r("z.lag=.62;z.bit9=.75;","z.lag=1.0;z.bit9=.95;")
r("q.pmp=Math.max(0,(q.pmp||0)-dt);","q.pmp=Math.max(0,(q.pmp||0)-dt);if(q===me&&q.team===0&&q.pmp>0&&q.pmp<.33&&!A.aDown&&!q.post&&arcKeyDir2().m>.4)/* he's gone: put it on the floor */q.pmp=0;")
open(P,"w").write(s);print("touch ok")
