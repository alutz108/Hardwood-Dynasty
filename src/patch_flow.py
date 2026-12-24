import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(name,lines):
    global s
    L=s.split("\n");i=[k for k,l in enumerate(L) if l.startswith("function "+name+"(")];assert len(i)==1,(name,i);del L[i[0]:i[0]+lines];s="\n".join(L)
cut("arcSteer",1);cut("arcMove",1);cut("arcSpot",3)
r("/* center-hung scoreboard */",open("flow.js").read()+"/* center-hung scoreboard */")
r("function arcStep(dt){const A=ARC,b=A.ball;A.dt=dt;","function arcStep(dt){const A=ARC,b=A.ball;A.dt=dt;A.clk9=(A.clk9||0)+dt;")
# moves and bumps ramp instead of snapping
r("q.vx=q.bix*(q.biT/.34+.15);q.vy=q.biy*(q.biT/.34+.15);}","arcEase(q,q.bix*(q.biT/.34+.15),q.biy*(q.biT/.34+.15),dt,150);}")
r(" q.vx=fx*F-fy*S;q.vy=fy*F+fx*S;"," arcEase(q,fx*F-fy*S,fy*F+fx*S,dt,175);")
r('if(q.scr.ph==="set"){q.vx=q.vy=0;','if(q.scr.ph==="set"){arcSteer(q,0,0);')
r("if(A.brk>0&&q.i&&A.state","if(arcCrash(q,spd))return;if(A.brk>0&&q.i&&A.state")
r("const h=b.h,rim=rimOf(off);if(arcDefend(","const h=b.h,rim=rimOf(off);if(arcCrash(q,spd))return;if(arcDefend(")
r("if(close.includes(q)){arcMove(q,b.x,b.y,spd);return;}","if(close.includes(q)){const u=clamp((b.z-6)*.06+(b.vz>0?b.vz*.035:0),0,.45);arcMove(q,b.x+(b.vx||0)*u,b.y+(b.vy||0)*u,spd);return;}")
r("q.post?.55:tb?1.38:1)","q.post?.55:tb?1.33:1)")
# walls and bodies: lose the speed into them instead of vibrating
r("q.y=clamp(q.y+q.vy*dt,1,49);if(q.z>0||q.vz>0)","q.y=clamp(q.y+q.vy*dt,1,49);if(q.y<=1&&q.vy<0||q.y>=49&&q.vy>0)q.vy=0;if(q.x<=(q.oob?-2:1)&&q.vx<0||q.x>=(q.oob?96:93)&&q.vx>0)q.vx=0;if(q.z>0||q.vz>0)")
r("push=R1-d,ux=dx/d,uy=dy/d;","push=(R1-d)*(1-Math.exp(-dt*(scrA||scrC?40:13))),ux=dx/d,uy=dy/d,cl=(a.vx-c.vx)*ux+(a.vy-c.vy)*uy;if(cl>0&&!a.dk&&!c.dk){const e=cl*(1-Math.exp(-dt*9));if(!scrA){a.vx-=ux*e*wa;a.vy-=uy*e*wa;}if(!scrC){c.vx+=ux*e*(1-wa);c.vy+=uy*e*(1-wa);}}")
# computer sets up before it attacks
r("if(A.cpuT>0){if(h.cpuLn","if(A.crossed&&!A.wasX9)A.su9=A.brk>0?0:.5+R()*1.1;A.wasX9=A.crossed;A.su9=Math.max(0,(A.su9||0)-dt);if(A.su9>0&&d>17&&con>2.6){if(h.cpuLn===undefined)h.cpuLn=(R()-.5)*16;arcMove(h,mir(1,65.5),25+h.cpuLn*.9,arcSpd(h)*.55);return;}\n if(A.cpuT>0){if(h.cpuLn")
r("[44,10],[30,30],[38,22]][q.i];arcMove(q,","[44,10],[30,30],[38,22]][q.i];if(!q.i)arcMove(q,")
r("q.vx=q.vy=0;q.stuck=0;q.dk=null;","if(!A.soft)q.vx=q.vy=0;q.stuck=0;q.dk=null;")
# drawing: no lag behind the real position, facing eases
r("const k=1-Math.exp(-dt*20);if(q.rx===undefined","const k=1-Math.exp(-dt*(q.dk?22:15));if(q.rx===undefined")
r("const ox=q.rx,oy=q.ry;q.rx+=(q.x-q.rx)*k;","const ox=q.rx,oy=q.ry;if(!q.dk&&A.state!=='intro'&&!(A.intro>0)){q.rx+=q.vx*dt;q.ry+=q.vy*dt;}q.rx+=(q.x-q.rx)*k;")
r("const vk=1-Math.exp(-dt*9),px0","const vk=1-Math.exp(-dt*18),px0")
r("else if(has&&(sp<5||q.mcd>0))want=","else if(has&&((q.fw9=sp<(q.fw9?6.6:4.4))||q.mcd>0))want=")
r("else if(sp>(off||q.fb?6:15))want=","else if(q.rn9=sp>(off||q.fb?6:15)-(q.rn9?1.6:-.8))want=")
r("else q.ang=g3Turn(q.ang,want,1-Math.exp(-dt*(shooting?17:11)));","else{flA(q,'ang',want,shooting?24:15,dt);q.angK=1;}if(!q.angK)q.ang_v=0;q.angK=0;")
# camera
r("const k=1-Math.exp(-dt*7.5);g.fp[0]+=(P[0]-g.fp[0])*k;g.fp[1]+=(P[1]-g.fp[1])*k;g.yaw=g3Turn(g.yaw,want,1-Math.exp(-dt*(tm===g.ptm?3.2:3.2)));","const fv=g.fv9||(g.fv9={vx:0,vy:0}),e9=1-Math.exp(-dt*5);fv.vx+=((me.svx||0)-fv.vx)*e9;fv.vy+=((me.svy||0)-fv.vy)*e9;g.fpx=g.fp[0];g.fpy=g.fp[1];flS(g,'fpx',P[0]+fv.vx*.2,6.8,dt);flS(g,'fpy',P[1]+fv.vy*.2,6.8,dt);g.fp[0]=g.fpx;g.fp[1]=g.fpy;flA(g,'yaw',want,4.6,dt);")
r("if(cut){g.fp=P.slice();g.yaw=want;","if(cut){g.fp=P.slice();g.yaw=want;g.fpx_v=g.fpy_v=g.yaw_v=0;")
r("g.fx+=(tx-g.fx)*(1-Math.exp(-dt*2.6));g.fz+=(tz-g.fz)*(1-Math.exp(-dt*2));","flS(g,'fx',tx,4.4,dt);flS(g,'fz',tz,3.6,dt);")
r(" return {e:[ex,hh,ez],c:[g.fp[0]"," if(cut||g.hh9===undefined){g.hh9=hh;g.hh9_v=0;}else hh=flS(g,'hh9',hh,5.5,dt);\n return {e:[ex,hh,ez],c:[g.fp[0]")
# bodies
r('if(m.c==="spin"){yaw=m.y0+P.r;}','if(m.c==="spin"){yaw=m.y0+P.r;}else hpRunLegs(st,P,sp,k,hand,dt,m);')
r("av=Math.abs(vl)/(Math.abs(vl)+Math.abs(vf)+.01)","av=Math.abs(vl)/(Math.abs(vl)+Math.abs(vf)+.01),l0=clamp((av-.30)/.35,0,1),sl=st.sl=sm(st.sl||0,l0*l0*(3-2*l0)*(vl<0?-1:1),9)")
r('const cl=CL[vl<0?"slide":"slideL"],J=CL.jogD,','const J=CL.jogD,')
r("w=clamp(sp/4.2,0,1);st.sph=","cl=CL[sl<0?'slide':'slideL'],w=st.wd=sm(st.wd||0,clamp(sp/4.2,0,1),14);st.sph=")
r("const l=clamp((av-.30)/.35,0,1);hpMix(st.A,st.B,l*l*(3-2*l));","hpMix(st.A,st.B,Math.abs(sl));")
r("if(sp>.6){const J=","if(sp>.6||st.wd>.02){const J=")
r("hpMix(st.A,st.B,clamp((sp-15)/3,0,1));","hpMix(st.A,st.B,st.wr=sm(st.wr||0,clamp((sp-15)/3,0,1),12));")
r("st.bk=Math.abs(df)>=1.75;}else st.bk=false;if(st.ya!==undefined){const w=hpWrap(want-st.ya);want=st.ya+clamp(w,-dt*11,dt*11);}","st.bk=Math.abs(df)>=(st.bk?1.55:1.95);want=st.bk?mv+Math.PI:mv;}else st.bk=false;if(st.ya!==undefined){const w=hpWrap(want-st.ya),W=sp>2.2?15:9;st.yv=((st.yv||0)+W*W*w*dt)/(1+2*W*dt+W*W*dt*dt);want=st.ya+st.yv*dt;}")
r("cad=sp<=vj?60/J.n*clamp(u,.5,1.1):lerpN(60/J.n,60/Rn.n,w)*clamp(sp/lerpN(vj,vr,w),.8,1.42);","cad=sp<=vj?60/J.n*clamp(u,.45,1.1):Math.min(2.3,sp/lerpN(vj*J.n/60,vr*Rn.n/60,w));")
r("st[b]+=(-st[a]*190-st[b]*17)*dt;","st[b]+=((st['l'+a]||0)*190-st[a]*190-st[b]*19)*dt;")
r(" /* bumps, lean, head */"," {const fl=o.mode==='loco'||o.mode==='mv',e=1-Math.exp(-dt*11),ax=st.px9===undefined||o.cut?0:(o.vx-st.px9)/dt,az=st.px9===undefined||o.cut?0:(o.vy-st.pz9)/dt;st.px9=o.vx;st.pz9=o.vy;st.fx9=(st.fx9||0)+(clamp(ax,-90,90)-(st.fx9||0))*e;st.fz9=(st.fz9||0)+(clamp(az,-90,90)-(st.fz9||0))*e;const g9=fl?.0042:0,m=Math.hypot(st.fx9,st.fz9)*g9,q9=m>.23?.23/m:1;st.lkx=st.fx9*g9*q9;st.lkz=st.fz9*g9*q9;if(fl&&sp>3){const br=-(st.fx9*o.vx+st.fz9*o.vy)/sp;st.br9=clamp(br*.028,0,1.1);}else st.br9=0;st.cr=sm(st.cr,Math.max(wantC,st.br9),10);}\n /* bumps, lean, head */")
r(" st.cr=sm(st.cr,wantC,10);if(!st.last)"," if(!st.last)")
r(" /* hands: targets come in feet"," st.x=o.x;st.y=o.y;hpFeet(st,dt,sp,(o.mode==='loco'||o.mode==='mv'||o.mode==='shot')&&!o.cut&&!(o.z>.05));\n /* hands: targets come in feet")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok flow")
