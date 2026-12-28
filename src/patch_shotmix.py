# You can tell who you're playing. Each offense hunts its own shots, and each defense gambles as much as its coach does
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function arcCpuOffense(dt){","""/* how much each system wants a three, in points of expected value */
function idT3(sy,q,con){return (({spc:.205,run:.10,mot:.02,post:-.18,slow:-.015})[sy]||0)*(q.r.thr>=64?1:q.r.thr>=56?.5:sy==="post"||sy==="slow"?1:-.2);}
/* aggressiveness: a value for each level, for whoever is coaching */
function agV(t,L){const A=ARC,g=A.ag9||(A.ag9=[agOf(A.u),agOf(A.o)]);return L[g[t]-1];}
/* the computer goes for the ball too. Reaching and missing leaves him behind the play */
function cpuR(dt){const A=ARC,h=A.ball.h;if(!A.gl||!A.gl.hp||!h||h.team!==0||A.state!=="live"||A.ft||h.z>0||A.aDown||h.ig||A.shot>28.5)return;A.rcC=(A.rcC||0)-dt;if(A.rcC>0)return;const z=arcNearest(h,1);if(!z||z.z>0||z.stuck>0||z.lag>0||arcD2(z,h)>3.3)return;const mv=h.mvT>0||h.pr8>0,vs=Math.hypot(h.vx,h.vy);if(z.e&&arcFL()-z.e.pf<=1)return;if(R()>dt*agV(1,[.04,.10,.20,.36,.60])*(mv?1.5:1)*(vs<4?1.25:1)*(h.post?.6:1))return;A.rcC=2.2+R()*2;z.pas=.24;const p=clamp((.075+(z.r.stl-60)/480-(h.r.drb-65)/700)*(h.post?.6:1)*(mv?1.35:1),.02,.24),u=R();if(u<p){if(R()<.45)arcTurnover(z,"PICKED!",`${arcName(z)} takes it from ${arcName(h)}!`);else{arcSay(`${arcName(z)} knocks it loose!`,"LOOSE BALL");arcLoose(z,h.vx*.4+(R()-.5)*16,h.vy*.4+(R()<.5?-1:1)*(5+R()*10),3+R()*5);}}else if(u>.87)arcFoul(1,h,"reach");else{z.lag=Math.max(z.lag||0,.50);z.pas=.3;}}
function arcCpuOffense(dt){""")
# ---- shot selection
r("+(d>21.5?(h.r.thr-68)*.006:(h.r.mid-74)*.006-.08)+(b.pass?0:h.asT>0?.05:0)","+(d>21.5?(h.r.thr-68)*.006+idT3(sy,h,con)*(con>4?1:.45):(h.r.mid-74)*.006-.08-(sy===\"spc\"?.09:0))+(b.pass?0:h.asT>0?.05:0)")
r("-(h.i>=3?(66-Math.min(66,h.r.drb))*.012:0)-(arcNeed3(1)?.9:0);","-(h.i>=3?(66-Math.min(66,h.r.drb))*.012:0)-(arcNeed3(1)?.9:0)-({spc:.05,post:.03}[sy]||0);")
r("if(q===arcStar(1)&&r.con>3.4)r.v+=.06;","if(q===arcStar(1)&&r.con>3.4)r.v+=.06;if(r.d>21.5&&r.d<26&&r.con>3.6)r.v+=idT3(sy,q,r.con)*.62;else if(sy===\"post\"&&q.i>=3&&r.d<12)r.v+=.11;")
r("sNow>=T+(cm&&d>21.5&&A.shot>6?.16+(con<6.2?.16:0):0)","sNow>=T+(cm&&d>21.5&&A.shot>6?(.16+(con<6.2?.16:0))*({spc:.35,run:.55,mot:.9,post:1.15}[sy]||1):0)")
r("if(r9.r<.52&&R()<.42+h.r.pas/400)","if(r9.r<.52&&R()<(.42+h.r.pas/400)*({post:1.5,spc:.65}[sy]||1))")
# ---- threes on the break: spread the floor on the run, and pitch it back to the trailer
r("-rk*1.3-(D>34?.12:0);if(c>3.4&&rk<.42","-rk*1.3-(D>34?.12:0)+(rd>21.5&&q.r.thr>=64&&c>4.6?({spc:.42,run:.27,mot:.10}[arcSys(1)]||0):0);if(c>3.4&&rk<.42")
r(" if(d>21){const D=arcNearest(h,0),dd=arcD2(D,h),y="," {const z=F.tr,y9=arcSys(1);if(z&&z!==h&&(y9===\"spc\"||y9===\"run\")&&d<20&&d>6&&z.r.thr>=64&&N.D>=2&&!(F.tr9)){const e=Math.hypot(z.x-rim,z.y-25);if(e>21.6&&e<25.5&&arcContest(z)>5&&arcLaneRisk(h,z,h.r.pas,1)<.3){F.tr9=1;if(R()<(y9===\"spc\"?.75:.5)){A.lf9=h;arcPassTo(h,z);return true;}}}if((y9===\"spc\"||y9===\"run\")&&d>21.7&&d<24.6&&con>5.5&&h.r.thr>=68&&N.D>=2&&!F.pu9){F.pu9=1;if(R()<(y9===\"spc\"?.6:.34)){arcJump(h);return true;}}}\n if(d>21){const D=arcNearest(h,0),dd=arcD2(D,h),y=")
# spread teams fill the corners on the run instead of cutting to the rim
r("q.fbc=!F.sec&&(D===0||fin>q.r.thr+9&&F.N&&F.N.D<=F.N.O-1)?2:1;}","q.fbc=!F.sec&&(D===0||fin>q.r.thr+9&&F.N&&F.N.D<=F.N.O-1)?2:1;if(q.fbc===2&&D>0&&q.r.thr>=64&&arcSys(t)===\"spc\")q.fbc=1;else if(q.fbc===2&&q.r.thr>=70&&F.rim&&q!==F.rim&&R()<({spc:.8,run:.45}[arcSys(t)]||0))q.fbc=1;}")
# an open man off the break or a kick-out: shoot it if that's what they do
r("-(fast&&d<21&&A.shot>16?.26:0)","-(fast&&d<21&&A.shot>16?.26:0)+(d>21.5&&con>6&&h.asT>0&&h.r.thr>=66?({spc:.12,run:.10}[sy]||0):0)")
# ---- aggressiveness on the floor
r("if(def.length&&R()<dt*(h.team?.075:.062)*","if(def.length&&R()<dt*(h.team?.075:.048)*agV(1-h.team,[.70,.85,1,1.18,1.38])*")
r("else if(def.length&&h.team===0&&R()<dt*.03)arcFoul(1,h,\"reach\");","else if(def.length&&h.team===0&&R()<dt*.017*agV(1,[.6,.8,1,1.25,1.5]))arcFoul(1,h,\"reach\");")
r("if(thief&&f>.2&&f<.85&&R()<(b.pass.from.team?.082:.058)*","if(thief&&f>.2&&f<.85&&R()<(b.pass.from.team?.082:.058)*agV(thief.team,[.72,.86,1,1.2,1.42])*")
r("*(ps.trp?1.5:1)*(ps.inb?.6:1);if(R()>=p)continue;","*(ps.trp?1.5:1)*(ps.inb?.6:1)*agV(z.team,[.78,.9,1,1.14,1.3]);if(R()>=p)continue;")
r("+(set===\"pack\"?.7:set===\"deny\"?-.35:0);if(q.e&&","+(set===\"pack\"?.7:set===\"deny\"?-.35:0)+(user?0:agV(q.team,[.45,.2,0,-.18,-.34]));if(q.e&&")
r("+clamp((arcAvg(t,\"reb\",q=>q.i>=2)-70)/45,-.2,.22)-","+clamp((arcAvg(t,\"reb\",q=>q.i>=2)-70)/45,-.2,.22)+agV(t,[-.16,-.07,0,.09,.18])-")
r("+clamp((arcAvg(t,\"spd\")-70)/80,-.12,.12)-","+clamp((arcAvg(t,\"spd\")-70)/80,-.12,.12)+agV(t,[-.06,-.03,0,.04,.08])-")
# an all-out team that doesn't press for a living still picks you up now and then
r("function arcWill(t){const A=ARC,D=A.d[t];","function arcWill(t){const A=ARC,D=A.d[t];if(t===1&&A.d0&&A.d0.kP9&&A.leg[1]>.5){const on=(A.score[0]*7+A.score[1]*5+A.per)%4===0;if(on&&D.press===\"off\"){D.press=A.d0.kP9;D.kP=1;}else if(!on&&D.kP){D.press=\"off\";D.kP=0;}}")
r("if(k===3)o.set=\"deny\";o.pall=(t.id||0)%3!==1;}return o;}","if(k===3)o.set=\"deny\";o.pall=(t.id||0)%3!==1;}else if(d!==\"Pack line\"&&t.id!==S.user&&agOf(t)===5)o.kP9=(t.id||0)%2?\"man\":\"run\";return o;}")
r("if(b.pass){b.pass.t+=dt;if(b.pass.lob)arcOopFly(dt);","cpuR(dt);if(A.state==='dead')return;if(b.pass){b.pass.t+=dt;if(b.pass.lob)arcOopFly(dt);")
# simulated box scores match
r('{"Pace and space":1.25,"Run and gun":1.15,"Motion":1,"Post-centric":.75,"Grind it out":.9}','{"Pace and space":1.4,"Run and gun":1.12,"Motion":1,"Post-centric":.74,"Grind it out":.88}')
open("index_fo.html","w").write(s)
print("ok shotmix")
