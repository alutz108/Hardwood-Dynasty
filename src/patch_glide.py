# Movement that flows: momentum carries from one motion into the next, turns wind up and settle, arms travel instead of jumping
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function hpAnimate(q,dt,o){","""/* when the motion changes, keep the speed every joint already had and let the difference die away, instead of freezing the old pose and fading it out */
const GLN=31;
function glRV(a,i,b,j,out,k){/* the turn that takes b to a, as an axis times an angle */const ax=a[i],ay=a[i+1],az=a[i+2],aw=a[i+3],bx=-b[j],by=-b[j+1],bz=-b[j+2],bw=b[j+3];let x=aw*bx+ax*bw+ay*bz-az*by,y=aw*by-ax*bz+ay*bw+az*bx,z=aw*bz+ax*by-ay*bx+az*bw,w=aw*bw-ax*bx-ay*by-az*bz;if(w<0){x=-x;y=-y;z=-z;w=-w;}const m=Math.hypot(x,y,z),f=m>1e-6?2*Math.atan2(m,w)/m:2;out[k]=x*f;out[k+1]=y*f;out[k+2]=z*f;}
function glAdd(P,i,x,y,z){const m=Math.hypot(x,y,z);if(m<1e-5)return;const h=m/2,f=Math.sin(h)/m,rx=x*f,ry=y*f,rz=z*f,rw=Math.cos(h),q=P.q,a=q[i],b=q[i+1],c=q[i+2],d=q[i+3];q[i]=rw*a+rx*d+ry*c-rz*b;q[i+1]=rw*b-rx*c+ry*d+rz*a;q[i+2]=rw*c+rx*b-ry*a+rz*d;q[i+3]=rw*d-rx*a-ry*b-rz*c;}
function glStart(st,P,bd,dt9){if(!st.last||!st.l2)return false;const G=st.gl9||(st.gl9={x:new Float32Array(GLN*3+6),v:new Float32Array(GLN*3+6),o:new Float32Array(GLN*3+6),p:hpBuf()});
 /* how fast he was moving */const d=st.ldt||1/60;for(let i=0;i<GLN;i++)glRV(st.last.q,i*4,st.l2.q,i*4,G.o,i*3);for(let j=0;j<3;j++){G.o[GLN*3+j]=st.last.h[j]-st.l2.h[j];G.o[GLN*3+3+j]=st.last.b[j]-st.l2.b[j];}
 for(let i=0;i<GLN*3+6;i++)G.v[i]=G.o[i]/d;for(let i=0;i<GLN;i++)glRV(st.last.q,i*4,P.q,i*4,G.x,i*3);for(let j=0;j<3;j++){G.x[GLN*3+j]=st.last.h[j]-P.h[j];G.x[GLN*3+3+j]=st.last.b[j]-P.b[j];}
 {const e=Math.min(dt9||0,.034);for(let i=0;i<GLN*3+6;i++)G.x[i]+=clamp(G.v[i],-14,14)*e;}hpCopy(G.p,P);G.n=0;G.t=0;G.w=3.4/bd;G.on=1;return true;}
function glStep(st,P,dt){const G=st.gl9;if(!G||!G.on)return;const N=GLN*3+6,w=G.w;if(G.n===1){/* now the new motion has a speed too: only the difference carries */const o=G.o;for(let i=0;i<GLN;i++)glRV(P.q,i*4,G.p.q,i*4,o,i*3);for(let j=0;j<3;j++){o[GLN*3+j]=P.h[j]-G.p.h[j];o[GLN*3+3+j]=P.b[j]-G.p.b[j];}const d=Math.max(dt,.004);for(let i=0;i<N;i++){const lim=i<GLN*3?14:60;G.v[i]=clamp(G.v[i]-o[i]/d,-lim,lim);}}
 if(G.n>0){G.t+=dt;if(G.t*w>7.5){G.on=0;return;}}G.n++;const t=G.t,e=Math.exp(-w*t),k=G.n>1?1:0;for(let i=0;i<GLN;i++){const a=i*3;glAdd(P,i*4,(G.x[a]+(G.v[a]*k+w*G.x[a])*t)*e,(G.x[a+1]+(G.v[a+1]*k+w*G.x[a+1])*t)*e,(G.x[a+2]+(G.v[a+2]*k+w*G.x[a+2])*t)*e);}for(let j=0;j<3;j++){const a=GLN*3+j,b=a+3;P.h[j]+=(G.x[a]+(G.v[a]*k+w*G.x[a])*t)*e;P.b[j]+=(G.x[b]+(G.v[b]*k+w*G.x[b])*t)*e;}}
function hpAnimate(q,dt,o){""")
# blends
r("/^mv/.test(key)?.10:/^(shot|lay|dunk|jump)/.test(st.key)?.26:.17;st.y9=st.ya;}st.key=key;}","/^mv/.test(key)?.12:/^(shot|lay|dunk|jump)/.test(st.key)?.28:.24;st.y9=st.ya;st.glo=!o.cut&&o.mode!=='dunk'&&o.mode!=='lay'&&glStart(st,P,st.bd,dt);if(!st.glo&&st.gl9)st.gl9.on=0;}st.key=key;}")
r(" if(st.bl>0){st.bl-=dt;const t=clamp(st.bl/st.bd,0,1),e=t*t*(3-2*t);hpMix(P,st.sn,e);}"," if(o.cut&&st.gl9)st.gl9.on=0;glStep(st,P,dt);if(st.bl>0){st.bl-=dt;if(!st.glo){const t=clamp(st.bl/st.bd,0,1),e=t*t*(3-2*t);hpMix(P,st.sn,e);}}")
r("if(!st.last)st.last=hpBuf();hpCopy(st.last,P);","if(!st.last)st.last=hpBuf();else{if(!st.l2)st.l2=hpBuf();hpCopy(st.l2,st.last);}st.ldt=Math.max(dt,.004);hpCopy(st.last,P);")
# turning: wind up, turn, settle
r("m=o.mode===\"mv\"?60:o.mode===\"dunk\"&&o.rot?60:o.mode===\"shot\"?22:14;st.ya+=clamp(w,-m*dt,m*dt);}","m=o.mode===\"mv\"?60:o.mode===\"dunk\"&&o.rot?60:o.mode===\"shot\"?22:14;if(o.mode==='loco'){const W=21,v=((st.yr||0)+W*W*w*dt)/(1+2*W*dt+W*W*dt*dt);st.yr=clamp(v,-10,10);st.ya+=st.yr*dt;}else{const a=clamp(w,-m*dt,m*dt);st.yr=clamp(a/Math.max(dt,.004),-10,10);st.ya+=a;}}")
# lean: softer spring, eased target
r("e=1-Math.exp(-dt*11),ax=st.px9","e=1-Math.exp(-dt*9),ax=st.px9")
r("st[b]+=((st['l'+a]||0)*190-st[a]*190-st[b]*19)*dt;","st[b]+=((st['l'+a]||0)*105-st[a]*105-st[b]*17)*dt;")
r('st.wL=sm(st.wL,tL,o.frt?70:o.mode==="dunk"?40:16);st.wR=sm(st.wR,tR,o.frt?70:o.mode==="dunk"?40:16);','if(o.mode==="loco"&&!o.cut){const W=17;for(const [n,t] of [["wL",tL],["wR",tR]]){const v=((st[n+"v"]||0)+W*W*(t-st[n])*dt)/(1+2*W*dt+W*W*dt*dt);st[n+"v"]=v;st[n]=clamp(st[n]+v*dt,0,1);}}else{st.wLv=st.wRv=0;st.wL=sm(st.wL,tL,o.frt?70:o.mode==="dunk"?40:16);st.wR=sm(st.wR,tR,o.frt?70:o.mode==="dunk"?40:16);}')
# getting into a low stance takes a moment
r("if(o.low){hpSamp(CL.stance,st.it*.7,st.A);hpMix(P,st.A,o.low);}","st.lw=sm(st.lw||0,o.low||0,9);if(st.lw>.02){hpSamp(CL.stance,st.it*.7,st.A);hpMix(P,st.A,st.lw);}")
# hands travel to where they're needed
r("if(ik){if(ik.L)st.L=ik.L;if(ik.R)st.R=ik.R;st.ie=ik;}","if(ik){const ez=o.mode==='loco'&&!ik.B&&!o.cut?1-Math.exp(-dt*15):1;for(const S of['L','R'])if(ik[S]){const T=ik[S],V=st[S];if(ez<1&&V&&(S==='L'?st.wL:st.wR)>.12)st[S]=[V[0]+(T[0]-V[0])*ez,V[1]+(T[1]-V[1])*ez,V[2]+(T[2]-V[2])*ez];else st[S]=T;}st.ie=ik;}")
r('S.ov={c:"catch",f:5,r:1.05+Math.hypot(h.svx||0,h.svy||0)*.05,hold:1,q:40,o:10}','S.ov={c:"catch",f:5,r:1.05+Math.hypot(h.svx||0,h.svy||0)*.05,hold:1,q:17,o:14}')
r("e:hi?46:44,hold:1,q:40,o:10}","e:hi?46:44,hold:1,q:20,o:14}")
# posture between walk, jog and run changes over a stride, not in a blink
r("w1=sm(clamp((sp-vj*1.15)/(vm*.86-vj*1.15),0,1)),w2=sm(clamp((sp-vm)/(vr-vm),0,1));","gr=(n,t,up,dn)=>{const v=st[n]===undefined?t:st[n];return st[n]=v+clamp((t-v)*(1-Math.exp(-dt*11)),-dt*dn,dt*up);},w1=gr('gw1',sm(clamp((sp-vj*1.15)/(vm*.86-vj*1.15),0,1)),4.6,3.6),w2=gr('gw2',sm(clamp((sp-vm)/(vr-vm),0,1)),4.2,3.4);")
r("if(sp<vj){hpSamp(I,st.it*(N?.55:1),st.A);const e=1-clamp(sp/vj*1.15,0,1);hpMix(P,st.A,sm(e));}}","{const e=gr('gwi',sp<vj?sm(1-clamp(sp/vj*1.15,0,1)):0,5,6.5);if(e>.01){hpSamp(I,st.it*(N?.55:1),st.A);hpMix(P,st.A,e);}}}")
# a defender breaking into or out of a sprint
r("if(sp>15){const Rn=CL.runN;","if(sp>15||(st.wr||0)>.02){const Rn=CL.runN;")
r("hpMix(st.A,st.B,st.wr=sm(st.wr||0,clamp((sp-15)/3,0,1),12));","hpMix(st.A,st.B,st.wr=sm(st.wr||0,clamp((sp-15)/3,0,1),7));")
# leaving the floor: no hitch when the lift starts or ends
r("c.lf9.push(i<80||i>117?0:Math.max(0,Math.min(t.X[B.LeftToeBase][1],t.X[B.RightToeBase][1])-.4));}","c.lf9.push(i<74||i>122?0:Math.max(0,Math.min(t.X[B.LeftToeBase][1],t.X[B.RightToeBase][1])-.4)*dkS(clamp((i-74)/13,0,1))*(1-dkS(clamp((i-112)/10,0,1))));}")
# let go early and the arms still finish the stroke
r("q.hk9=q.jm?q.jm.ty","q.fr9=50;q.hk9=q.jm?q.jm.ty")
r("if(q.pmp>0&&!jf){o.clip='pump';","if(!jf)q.fr9=o.f;else if(q.fr9<96.5){const u=clamp(1-rel/.13,0,1);o.f=Math.max(q.fr9,o.f-(97-q.fr9)*u*u);}if(q.pmp>0&&!jf){o.clip='pump';")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok glide")
