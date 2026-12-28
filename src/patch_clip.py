# Measured from the NCAA Basketball 10 clip: where their TV camera stands and what it looks at, a crowd as bright as the floor with people right in front of the lens, everybody moving on one tap of L1, and a small stat tab over the score
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- the camera: center court, 32 feet up, 52 feet off the sideline, long lens, aimed just short of the basket ----------
r("const sk=g.shk?Math.sin(g.t*60)*g.shk*.3:0,ru=1-Math.abs(g.tvu),e=[47-g.tvu*11,29+g.tvz*.15,86],c=[47+g.tvu*24+g.tvx,3.4+sk,22.6+g.tvz];g.yaw=Math.atan2(c[2]-e[2],c[0]-e[0]);return {e,c,fv:(port?.70:.425)+.05*ru-.075*g.tvk};}",
"const sk=g.shk?Math.sin(g.t*60)*g.shk*.3:0,ru=1-Math.abs(g.tvu),as=g.cv.width/Math.max(1,g.cv.height),e=port?[47-g.tvu*11,29+g.tvz*.15,86]:[47-g.tvu*1.2,32+g.tvz*.08,101.8],c=port?[47+g.tvu*24+g.tvx,3.4+sk,22.6+g.tvz]:[47+g.tvu*33.4+g.tvx,3.4+sk,26.6+g.tvz];g.yaw=Math.atan2(c[2]-e[2],c[0]-e[0]);return {e,c,fv:port?.70+.05*ru-.075*g.tvk:(.332+.022*ru-.012*g.tvk)*Math.pow(clamp(1.78/as,1,1.5),.7)};}")
r("fx=(H9[0]-(47+u*24))*(.30+.16*clamp((H9[1]-30)/14,0,1))","fx=(H9[0]-(47+u*24))*(port?.30+.16*clamp((H9[1]-30)/14,0,1):.36)")
# ---------- the crowd: lit like the game they came to see ----------
r("gl.uniform1f(s.u.uDim,clamp(g.dimv*1.05+.10+g.ex*.18,.45,1.15));","gl.uniform1f(s.u.uDim,lkC()&&!A9show()?clamp(g.dimv*.42+.74+g.ex*.10,.98,1.20):clamp(g.dimv*1.05+.10+g.ex*.18,.45,1.15));")
r("c=mix(c,vec3(dot(c,vec3(.3,.59,.11))),uCl*.34);o=vec4(c*uDim*vL*(1.-.30*uCl),1);","c=mix(c,vec3(dot(c,vec3(.3,.59,.11))),uCl*-.10);c=max(c,0.);c=mix(c,c*c*1.2,uCl*.42);o=vec4(c*uDim*mix(vL,max(vL,.70),uCl),1);")
# ---------- the people between you and the floor ----------
r("const A9show=()=>",r"""/* a row of fans along the near sideline, photographed from behind. You see the backs of their heads and their hands go up */
const VC_VS=`#version 300 es
precision highp float;layout(location=0) in vec2 aQ;layout(location=1) in vec4 aP;layout(location=2) in float aC;uniform mat4 uVP;uniform vec3 uEye;uniform float uT,uEx,uDn;out vec2 vU;out float vL;
void main(){float ph=aP.w,up=step(1.-clamp(uEx*.95,0.,.95),fract(ph*7.31+floor(uT*(.4+ph*.35)+ph*9.)*.377));vec2 f=normalize(aP.xz-uEye.xz),r=vec2(-f.y,f.x);float b=up*abs(sin(uT*(5.+ph*2.4)+ph*40.))*(.10+uEx*.55)+sin(uT*1.1+ph*30.)*.03;vec3 P=vec3(aP.x+r.x*(aQ.x-.5)*5.2,aP.y-.25+aQ.y*7.8+b-uDn*(.8+ph*.4),aP.z+r.y*(aQ.x-.5)*5.2);gl_Position=uVP*vec4(P,1.);vU=vec2((aC+aQ.x)/8.,(up+aQ.y)/2.);vL=.70+.12*fract(ph*13.7);}`;
const VC_FS=`#version 300 es
precision highp float;in vec2 vU;in float vL;uniform sampler2D uTex;out vec4 o;void main(){vec4 t=texture(uTex,vU);if(t.a<.45)discard;vec3 c=t.rgb/max(t.a,.5);o=vec4(mix(c,c*c*1.2,.5)*vL,1);}`;
function vcInit(g,A){const gl=g.gl,h=g.hp;g.vc=null;if(!h||!g.spr)return;const CW=256,CH=384,N=8,W=CW*N,H=CH*2,tx=gl.createTexture(),v=A.vn;gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tx);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,W,H,0,gl.RGBA,gl.UNSIGNED_BYTE,null);const f=gl.createFramebuffer(),d=gl.createRenderbuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,tx,0);gl.bindRenderbuffer(gl.RENDERBUFFER,d);gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT24,W,H);gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,d);
 gl.viewport(0,0,W,H);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.DEPTH_TEST);gl.disable(gl.BLEND);gl.depthMask(true);const vp=g.vp,eye=g.eye,list=h.list,n0=h.n,save=h.par.slice();lkUse(g,h.pr,false);const O=new Float32Array(16);O[0]=2/5.2;O[5]=2/7.8;O[10]=-2/40;O[14]=-1;O[15]=1;O[13]=-(3.9-.25)*2/7.8;g.eye=[0,3.6,20];g.vp=g3Mul(O,g3Look([0,0,20],[0,0,0]));const LL=crLooks(A,g),PK=[31,2,34,37,8,39,15,42];
 for(let i=0;i<N;i++){const o9=LL[PK[i]],r=10+i,u=o9.u;hpPar(h,r,{skin:o9.skin,cell:-1,base:o9.col.map(x=>clamp(x*(.92+u*.16)+.02,0,1)),hs:[.02,.16,.36,.08,.30][o9.hs],trim:o9.pants,flag:o9.flag,hair:o9.hair,fat:o9.fat,shoe:o9.shoe,m1:u*1.4-.5,m2:((i*37)%10)/8-.5,lh:1,x:(()=>{const x=new Array(48).fill(0);x[0]=[11,3,15,13,1,12,6,2][i];x[1]=i%4===3?1:0;x[2]=.8;x[4]=.16;x[5]=.09;x[6]=.05;return x;})()});
  for(let k=0;k<2;k++){const H9=5.55+u*.7,q={i:r},c=k?"":["clap","","hips","clap","","cross_arms","clap",""][i],w=i%3,ik=k?(w===0?{L:[-.95,1.20*H9,.35],R:[.95,1.20*H9,.35]}:w===1?{L:[-.35,1.24*H9,.30],R:[1.15,1.12*H9,.35]}:{L:[-1.25,1.10*H9,.30],R:[.40,1.24*H9,.30]}):null,o={row:r,H:H9,x:0,y:0,z:0,ang:-Math.PI/2+(u-.5)*.8,vx:0,vy:0,hand:1,mode:"loco",set:"free",look:null,ik,cut:true};hpAnimate(q,.02,o);if(c)q.hp.ov={c,f:(i*11)%40,r:0,loop:1,q:99};hpAnimate(q,.05,o);hpAnimate(q,.05,o);if(ik){hpAnimate(q,.2,o);hpAnimate(q,.2,o);}
   h.n=HP_ROWS;gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,h.tb);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,93,HP_ROWS,gl.RGBA,gl.FLOAT,h.bone);gl.bindTexture(gl.TEXTURE_2D,h.tk);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,26,HP_ROWS,gl.RGBA,gl.FLOAT,h.par);h.dirty=0;gl.viewport(i*CW,k*CH,CW,CH);h.list=[[r],[]];hpDraw(g,0);}}
 gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.deleteFramebuffer(f);gl.deleteRenderbuffer(d);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tx);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);g.vp=vp;g.eye=eye;h.list=list;h.n=n0;h.par.set(save);h.ex={};h.dirty=1;
 /* thick at the two ends, thin in the middle where the floor has to stay open */const D=[],R0=Math.random,yb=v.raised?-2.1:0;for(let x=-9;x<104;x+=1.75+R0()*1.1){const mid=x>31&&x<63;if(R0()<(mid?.72:.10))continue;const z=56.4+R0()*2.4;D.push(x,yb-(mid?.5:0),z,R0(),Math.floor(R0()*8));}
 const p=gl.createProgram();[[gl.VERTEX_SHADER,VC_VS],[gl.FRAGMENT_SHADER,VC_FS]].forEach(([k,s])=>{const x=gl.createShader(k);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw new Error("near row "+gl.getShaderInfoLog(x));gl.attachShader(p,x);});gl.linkProgram(p);const vao=gl.createVertexArray();gl.bindVertexArray(vao);let b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,1,1,0,0,1,1,0,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(D),gl.STATIC_DRAW);gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,4,gl.FLOAT,false,20,0);gl.vertexAttribDivisor(1,1);gl.enableVertexAttribArray(2);gl.vertexAttribPointer(2,1,gl.FLOAT,false,20,16);gl.vertexAttribDivisor(2,1);gl.bindVertexArray(null);
 const u={};["uVP","uEye","uT","uEx","uDn","uTex"].forEach(n=>u[n]=gl.getUniformLocation(p,n));g.vc={p,u,vao,tx,n:D.length/5};}
/* they duck when the ball comes over to their side */
function vcDraw(g){const s=g.vc,A=ARC;if(!s||g.cam%8!==7||g.rp||A.show||A.intro>0||A.ft||(g.lv||0)>2||UI.noNear||g.cw<700||!g.eye||g.eye[2]<80)return;const gl=g.gl,b=g.bp||[47,5,25],me=A.P[A.ctrl],z=Math.max(b[2],me&&me.ry||25),w=clamp((z-39)/6,0,1)*3.1;s.dn=(s.dn||0)+(w-(s.dn||0))*(1-Math.exp(-g.dt*(w>(s.dn||0)?7:2)));gl.useProgram(s.p);gl.uniformMatrix4fv(s.u.uVP,false,g.vp);gl.uniform3fv(s.u.uEye,g.eye);gl.uniform1f(s.u.uT,g.t);gl.uniform1f(s.u.uEx,clamp(g.ex*.9,0,1));gl.uniform1f(s.u.uDn,s.dn);gl.uniform1i(s.u.uTex,0);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,s.tx);gl.bindVertexArray(s.vao);gl.drawArraysInstanced(gl.TRIANGLES,0,6,s.n);gl.bindVertexArray(null);}
const A9show=()=>""")
r("try{lkCrowd(g,A);}catch(e){","try{lkCrowd(g,A);}catch(e){".replace("try{lkCrowd(g,A);}","try{lkCrowd(g,A);try{vcInit(g,A);}catch(e){console.warn(e);g.vc=null;gl.bindFramebuffer(gl.FRAMEBUFFER,null);}}"),s.count("try{lkCrowd(g,A);}catch(e){"))
r("if(g.hp){hpDraw(g,0);gl.useProgram(g.ip.p);}","if(g.hp){hpDraw(g,0);vcDraw(g);gl.useProgram(g.ip.p);}")
# ---------- one tap and everybody moves ----------
r(" pnr:{n:\"High screen\",",""" /* motion. + is the side the ball is on. e the man on the block, d the other big, c the man away from the ball, a the last guard */
 mo1:{n:"Motion",ph:[
  {m:{e:[[85,-4,1.1],[79.5,9.5,1.18]],c:[[89.9,-9,1.12],[90.2,5,1.12],[87.5,21.8,1.05]],d:[74.8,-6.5,.8],a:[69.5,-15,.85]},rd:"ec",to:3.4},
  {m:{e:[81.5,9,.5],a:[68,-11,.5]},rd:"ec",to:1.4,hold:1}]},
 mo2:{n:"Motion",ph:[
  {m:{d:[84.2,-16.6,1.12],c:[88,-21,.8],a:[68,13,.7],e:[87.5,8.5,.7]},w:"d",to:1.9},
  {m:{c:[[82.6,-14.4,1.15],[73,-17.2,1.22],[69,-13.5,1.05]],d:[84.2,-16.6,.6,"s"]},rd:"c",w:"c",to:2.6},
  {m:{d:[[87,-5,1.15],[86.5,-8.5,.7]],c:[69,-14.5,.5]},rd:"dc",to:1.6}]},
 mo3:{n:"Motion",ph:[
  {m:{a:[66.5,17.2,.95],e:[88.6,-10.5,.9],c:[72.5,-17.5,.8],d:[74.5,-4,.7]},w:"a",to:1.5},
  {m:{a:[[77,12.5,1.25],[87,3.2,1.36]],c:[68.5,-13,.8]},rd:"a",to:1.9},
  {m:{a:[[89.8,-8,.95],[87.5,-21.6,.95]],c:[67.5,-8,.75],e:[84.5,-9,.8]},rd:"ec",to:1.8}]},
 mo4:{n:"Motion",ph:[
  {m:{d:[75.2,5.6,1.18],e:[88.4,-10.2,.95],a:[87.5,21.8,.9],c:[71,-17.5,.85]},rd:"da",to:2.8,hold:1},
  {m:{h:[[79,11.5,1.18],[87.5,3.5,1.3],[88.8,-9.5,.8]],e:[[84,-7,1.05],[83,-8.5,.5]],a:[[84,19,.8],[72,17.5,1.0]],c:[69,-13,.7]},rd:"hea",to:3.4,hold:1}]},
 mo5:{n:"Motion",ph:[
  {m:{d:[85.6,.8,1.12],e:[86.6,-9.5,.85],a:[70,16.5,.8],c:[70.5,-17.5,.8]},w:"d",to:1.7},
  {m:{e:[[89.2,.4,1.15],[84,8.8,1.22]],d:[85.6,.8,.6,"s"]},rd:"e",w:"e",to:2.1},
  {m:{d:[[78,-3,1.1],[75.4,-1.5,1.0]],e:[83.6,8.8,.5]},rd:"ed",to:1.7}]},
 pnr:{n:"High screen",""")
r("function arcPlEnd(){","""const isMo=k=>k[0]==="m"&&k[1]==="o";
/* the five of them, by where they're standing right now */
function moCast(t,h,sg){const M=ARC.P.filter(q=>q.team===t&&q!==h),v=q=>(q.y-25)*sg,rd=q=>Math.hypot(q.x-rimOf(t),q.y-25),bg=q=>(q.i>=3?12:0)+((q.p.ht||78)-78)*1.1,take=f=>{const q=M.slice().sort((a,b)=>f(b)-f(a))[0];M.splice(M.indexOf(q),1);return q;},e=take(q=>bg(q)-rd(q)*.35),d=take(q=>bg(q)*.8-Math.abs(rd(q)-16)*.2),c=take(q=>-v(q)+q.r.thr*.05);return {h,e,d,c,a:M[0]};}
function moRun(t,quiet){const A=ARC,h=A.ball.h;if(!h||h.team!==t||A.state!=="live"||A.off!==t||!A.crossed||A.ball.shot)return false;if(arcIsZone(A.d[1-t].set)){const L=["over","hilo","zscr"].map(k=>[k,arcFit(t,k,h)+(A.moL===k?-12:0)]).sort((a,b)=>b[1]-a[1]);A.moL=L[0][0];return arcRun(L[0][0],1);}
 const v=h.y-25,sg=Math.abs(v)>3.5?Math.sign(v):Math.sign(A.P.reduce((s,q)=>s+(q.team===t&&q!==h?q.y-25:0),0))||1,R9=moCast(t,h,sg),dy=A.d[1-t].set==="deny",D=q=>{const z=arcNearest(q,1-t);return z?arcD2(z,q):9;},rt={mo1:R9.e.r.fin*.6+R9.c.r.thr*.4+3,mo2:R9.c.r.thr+R9.d.r.idf*.08-3,mo3:(R9.a.r.spd+R9.a.r.fin)/2+(dy?14:0)+(D(R9.a)<3.6?5:-3),mo4:(R9.d.r.pas+R9.d.r.mid)/2+4,mo5:R9.e.r.fin+arcMQ(R9.e).b*8-3},U=A.moU||(A.moU=[]),K=Object.keys(rt),w=K.map(k=>Math.exp(rt[k]/9)*(U[0]===k?.04:U[1]===k?.35:1)*(h.i>=3&&k==="mo4"?.1:1));let s=R()*w.reduce((a,c)=>a+c,0),i=0;while(i<w.length-1&&(s-=w[i])>0)i++;const k=K[i];U.unshift(k);U.length=Math.min(U.length,3);
 arcPlEnd();if(A.pr)arcPrEnd();A.P.forEach(q=>{if(q.team===t){q.cut=null;q.scr=null;}});A.pl={k,t,R:R9,sg,ph:-1,pt:0,T:{},w:{},t0:A.clk9||0,rd:0};A.cutT=3;A.lp=null;arcPhase(0,1);return true;}
/* L1: they start moving a beat later, so a quick icon pass still goes to the man you saw */
function moTap(){const A=ARC;if(!A||A.ft||A.paused||A.off!==0||A.state!=="live"||A.ball.h!==A.P[A.ctrl]||!A.crossed||A.P[A.ctrl].post)return false;A.moQ=.28;if(!UI.moN&&UI.moN!==0)UI.moN=+(lsGet("hdMo")||0);UI.moN++;if(UI.moN<12)lsSet("hdMo",String(UI.moN));return true;}
function moTick(dt){const A=ARC;if(A.moQ>0){A.moQ-=dt;if(A.ball.h!==A.P[A.ctrl]||A.state!=="live"||A.aDown)A.moQ=0;else if(A.moQ<=0)moRun(0);}
 const h=A.ball.h,idle=A.state==="live"&&A.off===0&&A.crossed&&h&&h===A.P[A.ctrl]&&!A.pl&&!A.pr&&!(A.brk>0)&&!h.post&&!A.aDown&&!arcPressing(1)&&Math.hypot(h.x-rimOf(0),h.y-25)>17;A.moI=idle?(A.moI||0)+dt:0;}
/* the reminder: small, off to the side, and it goes away for good once you've got it */
function moHud(c,g){const A=ARC;if(!(A.moI>2.4)||!GP.use&&!A.kb||A.dm||A.ft||g.cw<700)return;if(UI.moN===undefined)UI.moN=+(lsGet("hdMo")||0);if(UI.moN>=6||(A.moC||0)>=4&&A.moI<2.45)return;if(!A.moS){A.moS=1;A.moC=(A.moC||0)+1;}const e=A.moI-2.4;if(e>3.2)return;const N=tvNow(),a=clamp(Math.min(e*5,(3.2-e)*4),0,1),k=clamp(g.cw/1180,.85,1.5),x=Math.round(g.cw*.035),y=Math.round(g.chh*.60),w=138*k,h=38*k,b=GP.use?gpAct("icon"):"N";c.save();c.globalAlpha=a*.95;c.fillStyle="rgba(8,12,20,.88)";c.fillRect(x,y,w,h);c.fillStyle=N.ac;c.fillRect(x,y,3*k,h);c.textBaseline="middle";c.textAlign="left";c.font=g3Font(700,12*k);c.fillStyle="#fff";c.fillText("TAP",x+11*k,y+12*k);const tw=c.measureText("TAP").width;c.font=g3Font(900,12*k);const bw=c.measureText(b).width+9*k;c.fillStyle="#f4f5f7";c.fillRect(x+16*k+tw,y+4.5*k,bw,15*k);c.fillStyle="#10141c";c.fillText(b,x+20.5*k+tw,y+12.5*k);c.font=g3Font(700,12*k);c.fillStyle="#c9d2df";c.fillText("TO START MOTION",x+11*k,y+28*k);c.restore();}
function arcPlEnd(){""")
r("function arcPlTick(dt){const A=ARC,b=A.ball,off=A.off;","function arcPlTick(dt){moTick(dt);const A=ARC,b=A.ball,off=A.off;if(!(A.moI>0))A.moS=0;")
r('if(p.k==="back"&&p.ph===2&&!p.bc){','if((p.k==="back"&&p.ph===2||p.k==="mo3"&&p.ph===1)&&!p.bc){')
r('if(p.k!=="over"&&p.k!=="hilo"){arcPlEnd();return;}p.R9=1;','if(p.k==="mo4"&&c==="d"&&p.ph===0){arcPhase(1);p.R9=1;return;}if(p.k!=="over"&&p.k!=="hilo"&&!isMo(p.k)){arcPlEnd();return;}p.R9=1;')
r('p.k==="flex"?"c":"a"],D=tg','p.k==="flex"||p.k==="mo2"?"c":p.k==="mo5"?"e":"a"],D=tg')
# the coach and the computer use it too
r("if(A.cls&&d>20&&d<31&&A.shot>9&&!arcIsZone(A.d[1-t].set)){const u=R();","if(A.cls&&d>18&&A.shot>10&&!arcIsZone(A.d[1-t].set)&&R()<(t?.34:.46)&&moRun(t))return;if(A.cls&&d>20&&d<31&&A.shot>9&&!arcIsZone(A.d[1-t].set)){const u=R();")
# a screen in motion slows his man down, it doesn't flatten him
r("D.stuck=clamp(.58+(S0.r.idf-D.r.pdf)/150+arcBd(S0).m*.015+((S0.p.ht||80)-(D.p.ht||76))*.02,.34,1.05);","D.stuck=clamp(.58+(S0.r.idf-D.r.pdf)/150+arcBd(S0).m*.015+((S0.p.ht||80)-(D.p.ht||76))*.02,.34,1.05)*(isMo(p.k)?.62:1);")
# buttons
r('if(hits("icon")){GP.icon=GP.icon>now?0:now+2600;return;}','if(hits("icon")){if(off&&moTap()){GP.icon=now+2600;return;}GP.icon=GP.icon>now?0:now+2600;return;}')
r("const q=arcMates()[n],me=A.P[A.ctrl];if(!q)return;","const q=arcMates()[n],me=A.P[A.ctrl];if(!q)return;A.moQ=0;")
r('if(k==="x"&&!e.repeat)A.off===0?arcWalk():arcBoxBtn();','if(k==="x"&&!e.repeat)A.off===0?arcWalk():arcBoxBtn();if(k==="n"&&!e.repeat)moTap();')
r('icon:["Icon pass","Then press the button over a teammate. On defense it picks your player"]','icon:["Motion / icon pass","Tap it and your teammates start cutting and screening. Tap again for more. Their pass buttons show too, so press the one over the open man. On defense it picks your player"]')
r("arcHeatHud(c,g,me,h);arcLateHud(c,g);","arcHeatHud(c,g,me,h);moHud(c,g);arcLateHud(c,g);")
# the name at the top is for plays you called, not for motion
r("if(ARC.off!==0||ARC.state!==\"live\"||ARC.dm||!p||p.t!==0)return;if(p.k9===undefined)","if(ARC.off!==0||ARC.state!==\"live\"||ARC.dm||!p||p.t!==0||isMo(p.k))return;if(p.k9===undefined)")
# ---------- the little tab over the score: team numbers while they run their offense, and now and then a word from the coach ----------
r('<div class="v-x"><span class="v-ev"></span><span class="v-cr"></span></div>`;','<div class="v-x"><span class="v-ev"></span><span class="v-cr"></span></div><div class="v-st" aria-live="off"></div>`;')
r(".tvb .v-x{font-size:.98em}",""".tvb .v-st{position:absolute;left:0;right:0;bottom:calc(100% + .4em);display:block;background:rgba(8,12,20,.92);border-top:.16em solid var(--ac);border-radius:.18em;padding:.42em .7em .5em;opacity:0;transform:translateY(.7em);transition:opacity .22s ease,transform .22s ease;min-width:12em}
.tvb .v-st.on{opacity:1;transform:none}.tvb .v-st b{display:block;font-size:.82em;font-weight:800;letter-spacing:.06em;color:#c9d2df;margin-bottom:.36em}.tvb .v-st div{display:flex;justify-content:space-between;align-items:center;gap:1em}.tvb .v-st span{display:flex;align-items:center;gap:.42em;font-size:1.02em;font-weight:700}.tvb .v-st u{text-decoration:none;font-size:1.28em;font-weight:800}.tvb .v-st i{width:.3em;height:1.1em;display:inline-block;border-radius:.05em}.tvb .v-st p{margin:0;font-size:1.02em;line-height:1.18;font-weight:600;white-space:normal}
.tvb:not(.tv-cl) .v-st{right:auto}.tvb.tv-rw .v-st{bottom:auto;top:calc(100% + .4em)}
@media (prefers-reduced-motion:reduce){.tvb .v-st{transition:none}}
.tvb .v-x{font-size:.98em}""")
r("const tvOrd=n=>","""/* what goes in the tab */
function vsRows(){const a=bxTeam(0),b=bxTeam(1),f=(m,n)=>m+"/"+n;return [["REBOUNDS",a.reb,b.reb],["FIELD GOALS",f(a.fgm,a.fga),f(b.fgm,b.fga)],["ASSISTS",a.ast,b.ast],["3-POINTERS",f(a.tpm,a.tpa),f(b.tpm,b.tpa)],["TURNOVERS",a.to,b.to],["STEALS",a.stl,b.stl]].concat([a,b].every(z=>z.fga>5)?[["SHOOTING",Math.round(a.fgm/a.fga*100)+"%",Math.round(b.fgm/b.fga*100)+"%"]]:[]);}
function vsCoach(V){const mk=V.sh&&V.sh.made,c=V.con,k=GP.use?gpAct("icon"):"N",L=[];if(V.sh&&!V.bk){if(V.ps>=4)L.push(mk?"Love the ball movement.":"Good possession. Those shots will fall.");if(c>5.2)L.push(mk?"That's the look we want.":"Good look. Keep shooting it.");if(V.ps<1&&c<3.2&&!mk)L.push("Too much one on one. Move it around.");if(V.sc>21&&c<3.6&&!mk)L.push("No hurry. Make them guard us.");if((UI.moN||0)<4&&V.ps<2&&!mk)L.push("Tap "+k+" and get everybody cutting.");}return L.length?L[0]:null;}
function vsTick(el){const A=ARC,V=A.vs9||(A.vs9={nx:55+Math.random()*25,i:Math.floor(Math.random()*3),n:0,u:0,ps:0,co:40}),b=A.ball,t=A.clk9||0,e=el.querySelector(".v-st");if(!e)return;const put=h=>{if(V.h!==h){V.h=h;if(h)e.innerHTML=h;e.classList.toggle("on",!!h);}};
 if(A.off===0&&A.state==="live"){if(b.pass&&b.pass!==V.lp){V.lp=b.pass;if(A.crossed&&b.pass.from.team===0)V.ps++;}}if(b.shot&&b.shot!==V.ls){V.ls=b.shot;if(b.shot.by&&b.shot.by.team===0){V.sh=b.shot;V.con=arcContest(b.shot.by);V.sc=A.shot;V.bk=A.brk>0;}}
 if(V.po!==A.poN){V.po=A.poN;if(V.was===0&&t>V.co&&!V.n&&!UI.noTab){const m=vsCoach(V);if(m){V.n=-1;V.u=t+3.6;V.co=t+70+Math.random()*40;V.nx=Math.max(V.nx,t+18);put(`<b>COACH</b><p>${esc(m)}</p>`);}}V.ps=0;V.sh=null;}V.was=A.off;
 const ok=(A.state==="live"||A.state==="shot")&&!A.ft&&!A.show&&!A.pm&&!(A.gl&&A.gl.rp);if(!ok&&(A.ft||A.show)){V.n=0;put("");return;}
 if(V.n===0&&t>V.nx&&A.state==="live"&&A.crossed&&A.shot<26&&A.shot>13&&!(A.brk>0)){const s=bxTeam(0).fga+bxTeam(1).fga;if(s<8){V.nx=t+15;return;}V.n=3;V.u=0;}
 if(V.n>0&&t>=V.u){if(V.u){V.n--;}if(V.n>0){V.u=t+2.5;const R9=vsRows(),q=R9[V.i++%R9.length],T9=[A.u,A.o],ho=A.vn&&A.vn.t?(A.home?0:1):0,w=j=>`<span><i style="background:#${T9[j].c1}"></i>${esc(T9[j].ab)} <u>${q[j+1]}</u></span>`;put(`<b>${q[0]}</b><div>${w(1-ho)}${w(ho)}</div>`);}else{V.nx=t+75+Math.random()*45;put("");}}
 if(V.n<0&&t>=V.u){V.n=0;put("");}}
const tvOrd=n=>""")
r("/* the line under the score */","vsTick(el);\n /* the line under the score */")
r('["icon","icon pass"]','["icon","motion / icons"]')
r('[n("icon"),"Icon pass"]','[n("icon"),"Get everybody moving. Pass buttons show too"]')
r('"R1 sprint, L1 icon pass, R2 for advanced moves, R3 to switch players."','"R1 sprint, L1 motion and icon pass, R2 for advanced moves, R3 to switch players."')
r('"The first layout: R2 turbo, R1 icon pass, L1 screen or double team."','"The first layout: R2 turbo, R1 motion and icon pass, L1 screen or double team."')
r("G best play or how you defend screens,","N motion, G best play or how you defend screens,")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok clip")
