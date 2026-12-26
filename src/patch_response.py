import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
# --- even time steps
r('const A=ARC;if(!A)return;const dt=Math.min(.05,(now-A.last)/1000);A.last=now;const rp=','const A=ARC;if(!A)return;const dt=fsTime(A,now);const rp=')
r('else{arcStep(dt);if(ARC!==A)return;g3Dunk(dt);}}if(A.gl){A.gl.raw=','else{fsPad();const n9=dt>.021?2:1;for(let k9=0;k9<n9;k9++){if(k9&&(A.show||A.showW||A.result||A.dm||A.paused||A.gl&&A.gl.rp))break;arcStep(dt/n9);if(ARC!==A)return;g3Dunk(dt/n9);}}}if(A.gl){A.gl.raw=')
k=s.index("function arcLoop(now){")
s=s[:k]+r'''/* ============ how it feels in your hands ============ */
/* browsers hand out uneven frames. Spread the time out so nobody stutters; what is borrowed gets paid back */
function fsTime(A,now){const raw=clamp((now-A.last)/1000,0,.05);A.last=now;if(!(raw>0))return 0;A.fe=A.fe===undefined?raw:A.fe+(raw-A.fe)*.1;let dt=Math.abs(raw-A.fe)<A.fe*.5?A.fe:raw;A.fdb=clamp((A.fdb||0)+raw-dt,-.05,.05);const c=clamp(A.fdb*.2,-.002,.002);A.fdb-=c;return Math.max(.001,Math.min(.05,dt+c));}
/* the freshest stick position there is, right before the players move */
function fsPad(){if(!GP.use||!GP.on||!ARC||ARC.ft)return;const p=gpPad();if(!p)return;const a=padStick(p.axes[0],p.axes[1]);if(Math.hypot(a[0],a[1])>.02){ARC.joy={x:a[0],y:a[1],on:true};GP.mv=true;}}
const RSP={soft:{n:"Heavy",d:"More weight, slower to start and stop",w:.80,f:28},real:{n:"Normal",d:"Quick first step, still has weight",w:.95,f:44},quick:{n:"Quick",d:"Snappy, closest to an arcade game",w:1.14,f:60}};
function rspLvl(){if(!UI.rspL){const v=lsGet("hdResp");UI.rspL=RSP[v]?v:"real";}return UI.rspL;}
/* the man you control: straight to what the stick asks for, within what legs can do */
function fsSteer(q,vx,vy,dt){const A=ARC,L=RSP[rspLvl()],sq=q.r.spd,sp=Math.hypot(q.vx,q.vy),ux=sp>.5?q.vx/sp:0,uy=sp>.5?q.vy/sp:0,still=vx===0&&vy===0,W=(A.cls?L.w:L.w*1.12)*clamp(1-arcBd(q).m*.012,.94,1.04),gl=still&&q.ctG>0?.42:1;let ax=(vx-q.vx)*14,ay=(vy-q.vy)*14;
 if(sp>3){let f=ax*ux+ay*uy,l=ay*ux-ax*uy;const up=W*(46+sq*.24)*(1-.42*Math.min(1,sp/24)),dn=W*(62+sq*.18)*gl,lt=W*(68+sq*.16);f=clamp(f,-dn,up);l=clamp(l,-lt,lt);ax=ux*f-uy*l;ay=uy*f+ux*l;const m=Math.hypot(ax,ay),M=W*100;if(m>M){ax*=M/m;ay*=M/m;}}else{const m=Math.hypot(ax,ay),M=W*(60+sq*.26);if(m>M){ax*=M/m;ay*=M/m;}}
 const e=1-Math.exp(-dt*L.f);q.acx=(q.acx||0)+(ax-(q.acx||0))*e;q.acy=(q.acy||0)+(ay-(q.acy||0))*e;q.vx+=q.acx*dt;q.vy+=q.acy*dt;if(still&&Math.hypot(q.vx,q.vy)<.35)q.vx=q.vy=q.acx=q.acy=0;}
/* the stick that aimed the pass doesn't drag the man who catches it */
function fsDir(d){const A=ARC,G=A.aimG;if(!G)return d;G.t-=A.dt||.016;const same=d.m>.3&&(d.x*G.x+d.y*G.y)/(d.m||1)>.64;if(A.ball.pass){G.t=Math.max(G.t,.26);return d;}if(G.t<=0||!same||A.ball.h!==G.to){A.aimG=null;return d;}return {x:0,y:0,m:0};}
/* on the ball, your feet find the angle a little. You still have to move */
function fsSlide(q,d,s){const A=ARC,h=A.ball.h;let x=d.x*s,y=d.y*s;if(A.off!==1||!h||h.team!==1||!A.crossed||q.z>0||h.post||q.lag>0)return [x,y];const D=arcD2(q,h);if(D>6.5||arcNearest(h,0)!==q)return [x,y];const rim=rimOf(1),L=Math.hypot(rim-h.x,25-h.y)||1,gx=h.x+(rim-h.x)/L*2.7-q.x,gy=h.y+(25-h.y)/L*2.7-q.y;let ax=gx*3+h.vx,ay=gy*3+h.vy;const m=Math.hypot(ax,ay);if(m>s){ax*=s/m;ay*=s/m;}if(ax*x+ay*y<=0)return [x,y];return [x*.74+ax*.26,y*.74+ay*.26];}
/* press it a hair early and it still counts */
function fsBuf(dt){const A=ARC,b=A.ball,me=A.P[A.ctrl];A.P.forEach(q=>{if(q.ctG>0)q.ctG-=dt;const t=(q.stuck>0?.2:1)*(q.lag>0?.32:1);q.lgK=q.lgK===undefined?t:q.lgK+(t-q.lgK)*(1-Math.exp(-dt*(t<q.lgK?16:9)));});
 if(A.state!=="live"||A.off!==0){A.bufS=A.bufP=A.bufD=null;return;}if(b.h===me&&me){if(A.bufS){A.bufS=null;if(!A.aDown)arcA(true);}else if(A.bufP){const p=A.bufP;p.w-=dt;if(p.w<=0){A.bufP=null;A.pk=p.k;arcPassFrom(me,p.d.m?p.d:null);A.pk=null;}}}
 if(A.bufP&&(A.bufP.t-=dt)<=0)A.bufP=null;if(A.bufD){const d=A.bufD;d.t-=dt;if(b.h!==me||d.q!==me||d.t<=0)A.bufD=null;else if(!(me.mcd>0)){A.bufD=null;arcDrib(me,d.x,d.y,d.f);}}}
'''+s[k:]
r('(q.z>0?.5:1)*(q.stuck>0?.2:1)*(q.lag>0?.32:1)*','(q.z>0?.5:1)*(q.lgK===undefined?1:q.lgK)*')
# --- steering
r('const me=q===A.P[A.ctrl],sp=Math.hypot(q.vx,q.vy),K=me?12:9;','const me=q===A.P[A.ctrl],sp=Math.hypot(q.vx,q.vy),K=me?12:9;if(me&&q.team===0&&!(q.z>0)){fsSteer(q,vx,vy,dt);return;}')
r('const me=A.P[A.ctrl],dir=arcKeyDir2(),tb=A.keys.Shift&&A.turbo[0]>.05;','fsBuf(dt);const me=A.P[A.ctrl],dir=fsDir(arcKeyDir2()),tb=A.keys.Shift&&A.turbo[0]>.05;')
r('arcSteer(q,dir.x*s,dir.y*s);}else arcAI(q,dt);','const W9=fsSlide(q,dir,s);arcSteer(q,W9[0],W9[1]);}else arcAI(q,dt);')
# --- catching
r("b.pass=null;b.h=to;to.oob=0;if(to.team===0)A.ctrl=A.P.indexOf(to);if(lob)","b.pass=null;b.h=to;to.oob=0;if(to.team===0){A.ctrl=A.P.indexOf(to);to.ctG=.34;}if(lob)")
r("A.oopTo=null;if(lb)arcSay(","A.oopTo=null;if(q.team===0){const d9=arcKeyDir2();A.aimG=d9.m>.3?{x:d9.x/d9.m,y:d9.y/d9.m,to,t:.26}:null;}if(lb)arcSay(")
# --- presses that came a little early
r('if(down){if(me.z>0)return;if(A.gl&&A.md9','if(down&&A.off===0&&A.ball.pass&&A.ball.pass.to.team===0&&!A.ball.pass.lob){A.bufS=1;A.bufP=null;return;}if(!down)A.bufS=null;\n if(down){if(me.z>0)return;if(A.gl&&A.md9')
r('if(A.off!==0||A.ball.h!==me||A.state!=="live")return;A.pk=k;','if(A.off===0&&A.state==="live"&&A.ball.pass&&A.ball.pass.to.team===0&&!A.ball.pass.lob&&k!=="l"){A.bufP={k,d:arcKeyDir2(),t:.5,w:.07};A.bufS=null;return;}if(A.off!==0||A.ball.h!==me||A.state!=="live")return;A.pk=k;')
r('if(!A||A.paused||A.state!=="live"||A.ball.h!==q||q.z>0||q.mcd>0||A.aDown||A.cpuShoot>0)return;const human=q.team===0,','if(q.team===0&&q.mcd>0&&q.mcd<.30&&A&&A.state==="live"&&A.ball.h===q&&!A.aDown){A.bufD={q,x:dx,y:dy,f:force,t:.34};return;}if(!A||A.paused||A.state!=="live"||A.ball.h!==q||q.z>0||q.mcd>0||A.aDown||A.cpuShoot>0)return;const human=q.team===0,')
r('q.mcd=q.mvD+(A.cls?.34:.12);','q.mcd=q.mvD+(A.cls?(human?.22:.34):.12);')
# --- run out of a dribble move the moment it is finished
r('const f=1-q.mvT/q.mvD,[fx,fy]=q.mvF,k=q.mvK,[a,b]=q.mvV,sg=q.mvS;let F=a,S=b;','const f=1-q.mvT/q.mvD,[fx,fy]=q.mvF,k=q.mvK,[a,b]=q.mvV,sg=q.mvS;if(q.team===0&&f>.80&&k!=="step"&&!q.mvA&&arcKeyDir2().m>.5){q.mvT=0;return;}let F=a,S=b;')
r('{t:"Shooting",v:SHL','{t:"Player response",v:RSP[rspLvl()].n,s:RSP[rspLvl()].d,lr:d=>{const K=Object.keys(RSP),i=K.indexOf(rspLvl());UI.rspL=K[(i+(d<0?-1:1)+3)%3];lsSet("hdResp",UI.rspL);}},{t:"Shooting",v:SHL')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok response")
