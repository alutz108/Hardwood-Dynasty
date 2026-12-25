/* ============ dunks: real steps, a real jump, a body that works the whole way, and a landing ============ */
Object.assign(DUNKS,{dbl:{t:.6,hang:.5,two:1,bump:.9,say:"double-clutches it and slams it home"},long:{t:.7,hang:.2,bump:.8,say:"takes off from way out and throws it down"}});
const DKG=38,DK2={two:1,drop:1,dbl:0},DKB={one:.22,two:.18,tom:.50,wind:.78,cradle:.78,rev:.55,spin:.92,dbl:.72,long:.62,drop:.14};
const DKF=["tom","wind","cradle","spin","rev","dbl","long"];
const dkTop=q=>Math.max(1.1,10.2-(q.p.ht||78)/12*1.09);
/* steps to the spot, how high, how long. Worked out once, when he decides to go */
function dkPlan(q,ty,rim,put){const D=DUNKS[ty]||DUNKS.one,d0=dirOf(q.team);let ux=rim-q.x,uy=25-q.y,d=Math.hypot(ux,uy)||.01;ux/=d;uy/=d;if(ux*d0<.22){ux=.22*d0;uy=(uy<0?-1:1)*Math.sqrt(1-.0484);}const k=q.r.dnk,sp=Math.hypot(q.vx,q.vy),two=!!DK2[ty],top=dkTop(q),P={ty,ux,uy,x:q.x,y:q.y,z:q.z,top,two,d0,ex:rim-ux*1.28,ey:25-uy*1.28,a1:Math.atan2(uy,ux)};
 if(put){P.tg=0;P.ta=D.t;P.air=1;P.gx=q.x;P.gy=q.y;P.v0=0;return dkDone(P);}
 const to=Math.min(d,two?3.6+clamp((k-60)/40,0,1)*1.1:ty==="long"?9.2:5.0+clamp((k-60)/40,0,1)*2.0+(DKB[ty]>.5?.6:0)),gd=Math.max(0,d-to),v=clamp(sp*1.02,12.5,18);P.gx=q.x+(rim-q.x)/d*gd;P.gy=q.y+(25-q.y)/d*gd;P.gd=gd;P.tg=clamp(gd>.7?gd/v+.05:two?.24:.20,two?.22:.17,.62);
 const zp=top+(DKB[ty]||.25)+clamp((k-66)/50,0,.6)*.35;P.zp=zp;P.v0=Math.sqrt(2*DKG*zp);P.ta=P.v0/DKG+Math.sqrt(2*(zp-top)/DKG);return dkDone(P);}
function dkDone(P){P.T=P.tg+P.ta;return P;}
/* where the old hand paths are, 0 to 1: the first .18 is on the floor */
const dkF=k=>k.pl?(k.t<k.pl.tg?.18*k.t/Math.max(.01,k.pl.tg):.18+.82*Math.min(1,(k.t-k.pl.tg)/k.pl.ta)):Math.min(1,k.t/k.T);
/* hold the button through the takeoff and he shows off; tap it and he just gets two */
function dkShow(q,k){const A=ARC,s=A.ball.shot;if(q.team!==0||!A.shH||k.pl.air||k.pl.two&&q.i>=3&&q.r.dnk<80||!s||s.by!==q||s.kind!=="dunk"||DKF.includes(k.ty))return;const r=q.r.dnk,con=arcContest(q),far=Math.hypot(k.rim-q.x,25-q.y)>8;if(r<70||con<2.2)return;const L=r>=86?["wind","spin","cradle","dbl"].concat(far&&r>=88?["long"]:[]):r>=78?["wind","dbl","tom","rev"]:["tom","dbl"],ty=pick(L.filter(x=>x!==A.ldt))||L[0];A.ldt=ty;const gx=k.pl.gx,gy=k.pl.gy,tg=k.pl.tg,x0=k.pl.x,y0=k.pl.y,P=dkPlan(q,ty,k.rim);P.tg=k.t;P.gx=q.x;P.gy=q.y;P.x=x0;P.y=y0;dkDone(P);k.pl=P;k.ty=ty;k.T=P.T;s.dty=ty;s.dur=s.t+P.ta;if(s.made&&R()<(con<4?.14:.045)+Math.max(0,84-r)*.006){s.made=false;k.made=false;}}
/* the shot blocker who meets him up there */
function dkMeet(q,k,dt){const A=ARC,P=k.pl,s=A.ball.shot,V=s&&s.by===q&&s.vic;if(!V||V.dk||V===A.P[A.ctrl]||k.t>=k.T)return;const sd=k.vs||(k.vs=((V.x-k.rim)*-P.uy+(V.y-25)*P.ux)<0?-1:1),tx=k.rim-P.ux*1.9-P.uy*1.25*sd,ty=25-P.uy*1.9+P.ux*1.25*sd,dx=tx-V.x,dy=ty-V.y,d=Math.hypot(dx,dy);V.stuck=Math.max(V.stuck||0,.12);V.vx=V.vy=0;const m=Math.min(d,15*dt);if(d>.05){V.x+=dx/d*m;V.y+=dy/d*m;}const jt=k.t-(k.T-.34);if(jt>0){V.z=Math.min(2.1,8.6*jt-9*jt*jt);V.vz=1;}}
function dkStep(q,k,dt){const P=k.pl,A=ARC,t=k.t;q.vx=q.vy=0;q.vz=0;if(dt)dkMeet(q,k,dt);
 if(t<P.tg){const u=t/P.tg;q.x=P.x+(P.gx-P.x)*u;q.y=P.y+(P.gy-P.y)*u;q.z=0;q.ap="g";return;}
 if(!k.up){k.up=1;arcSfx("squeak");dkShow(q,k);if(k.pl!==P)return dkStep(q,k,0);
  /* does he hang on it */
  const D=DUNKS[k.ty]||DUNKS.one,big=q.i>=3,pw=R()<(D.two?.92:big?.72:DKF.includes(k.ty)?.40:.46)+(A.ball.shot&&A.ball.shot.vic?.4:0);k.hang=pw?D.hang*(.85+R()*.45)+(A.ball.shot&&A.ball.shot.vic?.22:0):0;k.hang=Math.min(k.hang,.80);if(k.ty==="spin"||k.ty==="long")k.hang=Math.min(k.hang,.3);}
 if(t<k.T){const e=(t-P.tg)/P.ta,a=t-P.tg;q.x=P.gx+(P.ex-P.gx)*e;q.y=P.gy+(P.ey-P.gy)*e;q.z=P.air?P.z*(1-e)+P.top*Math.sin(e*1.5708)+Math.sin(e*Math.PI)*(DUNKS[k.ty]||DUNKS.one).bump:Math.max(0,P.v0*a-DKG*a*a/2);q.ap="a";return;}
 /* at the rim */
 const h=t-k.T,H=(q.p.ht||78)/12;if(!k.st){k.st=1;const mv=Math.min(9,Math.hypot(P.ex-P.gx,P.ey-P.gy)/P.ta);k.sw0=clamp(mv/9,.25,1);if(A.gl&&k.made){A.gl.rs=A.gl.rs||[0,0];A.gl.rs[k.rim>47?1:0]=k.hang>.1?q.i>=3?1.6:1.2:.8;}if(!k.made)k.hang=0;}
 if(h<k.hang){const u=clamp(h/.20,0,1),e=u*u*(3-2*u),zh=clamp(10.02-1.235*H,.6,4),A1=.50*k.sw0*clamp(k.hang/.5,.6,1.1);k.ph=A1*Math.sin(h*3.6)*Math.exp(-h*.35);q.z=P.top+(zh-P.top)*e+Math.abs(Math.sin(k.ph))*.55;const f=-1.28+(-.72+1.28)*e+Math.sin(k.ph)*3.6;q.x=k.rim+P.ux*f;q.y=25+P.uy*f;q.ap="h";k.zd=q.z;k.xd=q.x;k.yd=q.y;k.vd=Math.cos(h*3.6)*A1*3.6*2.6;return;}
 /* coming down */
 if(k.fd===undefined){k.fd=t;if(k.zd===undefined){k.zd=q.z;k.xd=q.x;k.yd=q.y;const v0=P.air?0:Math.max(-3.5,P.v0-DKG*P.ta);k.vz=k.made?v0:-1;k.vd=k.made?2.6:-1.6;}else k.vz=0;const z=k.zd;k.ft=(k.vz+Math.sqrt(k.vz*k.vz+2*30*z))/30;}
 const g=t-k.fd,w=Math.min(g,k.ft);let nx=k.xd+P.ux*clamp(k.vd,-3,3.4)*w,ny=k.yd+P.uy*clamp(k.vd,-3,3.4)*w;if(!(k.hang>0)){const l=dkS(w/Math.max(.1,k.ft))*2.1*(k.ls||(k.ls=Math.abs(q.y-25)>.6&&Math.abs(P.uy)>.3?(P.uy<0?-1:1)*(P.ux>0?1:-1):q.sd<0?-1:1));nx+=P.uy*l;ny-=P.ux*l;}const lim=k.d>0?Math.min(nx,k.rim+3.4):Math.max(nx,k.rim-3.4);q.x=lim;q.y=clamp(ny,1.5,48.5);
 if(g<k.ft){q.z=Math.max(0,k.zd+k.vz*g-15*g*g);q.ap="f";return;}q.z=0;q.ap="l";if(!k.ld){k.ld=1;arcSfx("body",.35);}const L=k.made?.46:.20;k.lt=(g-k.ft)/.46;if(g-k.ft>=L){q.dk=null;q.sw=0;q.pz=0;}}
/* ---- the body. Angles in degrees for a right-hander: he jumps off his left and drives his right knee.
   [pelvis pitch, roll, spine pitch, twist, side, head, L hip, L out, L knee, L toe, R hip, R out, R knee, R toe] */
const DKP={
 plant1:[-9,3,6,-6,0,-8, 30,5,38,0, -14,6,78,30],plant2:[34,0,14,0,0,-22, 72,12,94,0, 70,12,92,0],
 one:[[0,[5,0,-5,-6,0,-16,-20,5,8,48,74,8,98,24]],[.32,[0,-2,-9,-16,0,-20,-24,8,40,44,64,10,94,30]],[.68,[3,-3,-14,-20,-4,-22,-10,10,66,42,40,13,82,36]],[1,[17,2,15,14,4,4,26,11,58,32,30,14,54,32]]],
 two:[[0,[3,0,-4,0,0,-18,-6,7,8,50,-3,7,10,50]],[.34,[-3,0,-14,0,0,-22,-14,10,74,46,-9,10,68,46]],[.72,[-7,0,-22,0,0,-24,-20,13,100,46,-14,13,92,46]],[1,[22,0,27,0,0,6,52,14,84,30,44,14,76,30]]],
 tom:[[0,[5,0,-6,-8,0,-16,-22,5,8,48,76,8,98,24]],[.36,[-4,-3,-18,-22,-4,-20,-28,12,72,46,42,15,98,38]],[.70,[-12,-4,-28,-28,-6,-16,-34,15,106,48,-10,18,108,48]],[1,[25,2,27,15,4,6,38,13,62,30,42,15,50,30]]],
 wind:[[0,[5,0,-4,-8,0,-14,-22,6,8,48,74,9,92,24]],[.30,[2,-3,2,-20,-4,-14,-34,18,30,46,72,20,58,30]],[.62,[-3,-7,-10,-32,-8,-16,-38,27,46,48,56,29,34,34]],[.82,[0,-4,-16,-20,-6,-16,-24,24,56,46,46,26,48,34]],[1,[20,2,20,17,4,4,0,18,62,34,38,20,58,32]]],
 cradle:[[0,[5,0,-3,-6,0,-12,-18,6,10,48,74,9,96,24]],[.32,[8,-2,14,-18,-2,-4,48,15,96,34,74,16,108,34]],[.62,[8,3,16,18,3,-6,58,17,108,36,64,18,110,36]],[.82,[0,1,-10,8,0,-16,24,15,98,40,36,16,98,40]],[1,[18,2,20,12,3,4,20,13,70,32,34,14,62,32]]],
 rev:[[0,[5,0,-3,0,0,-12,-18,5,10,48,72,8,98,24]],[.36,[2,0,-4,0,0,-18,-16,9,54,44,62,11,98,34]],[.72,[-9,0,-16,0,0,-30,-14,13,84,46,8,15,92,44]],[1,[-15,0,-24,0,0,-36,-14,14,66,40,4,15,60,38]]],
 spin:[[0,[5,0,2,10,0,-8,-16,4,10,48,70,7,98,24]],[.28,[6,0,8,14,0,-4,18,4,80,42,72,6,108,34]],[.64,[5,0,4,4,0,-10,36,5,96,40,46,6,102,38]],[1,[15,1,16,8,2,4,14,11,62,32,28,12,56,32]]],
 dbl:[[0,[4,0,-6,0,0,-16,-18,5,8,48,72,8,96,24]],[.36,[-3,0,-14,0,0,-22,-14,11,66,44,46,13,94,36]],[.64,[10,0,28,0,0,-12,66,14,110,34,70,14,112,34]],[.84,[-4,0,-8,0,0,-20,30,14,96,40,34,14,96,40]],[1,[14,0,16,0,0,2,10,14,70,34,14,14,66,34]]],
 long:[[0,[8,0,-4,-6,0,-18,-26,5,6,50,70,8,88,24]],[.30,[13,-2,-8,-10,-3,-26,-36,9,14,50,60,11,66,32]],[.70,[18,-2,-10,-12,-3,-30,-34,11,30,50,28,13,56,38]],[1,[24,2,14,10,3,-6,-10,12,50,40,12,14,46,36]]],
 hang:[2,0,-6,0,0,2,6,9,30,46,14,9,44,46],tuck:[6,0,14,0,0,6,78,12,106,34,72,12,100,34],fall:[3,0,2,0,0,8,12,9,20,34,18,9,28,34],
 land:[36,0,14,0,0,-6,70,15,92,0,64,15,86,0],up:[4,0,3,0,0,0,8,6,14,0,6,6,12,0]};
DKP.drop=DKP.two;DKP.oop2=DKP.put=DKP.two;DKP.oop1=DKP.one;DKP.oopt=DKP.tom;DKP.oopr=DKP.rev;
/* smooth through the keys, no stops at each one */
function dkCurve(K,u){const n=K.length;if(u<=0)return K[0][1].slice();if(u>=1)return K[n-1][1].slice();let i=0;while(i<n-2&&u>=K[i+1][0])i++;const a=K[i],b=K[i+1],p=K[Math.max(0,i-1)],q=K[Math.min(n-1,i+2)],h=b[0]-a[0],t=(u-a[0])/h,t2=t*t,t3=t2*t;return a[1].map((v,j)=>{const w=b[1][j],m0=i?(w-p[1][j])/(b[0]-p[0])*h:(w-v)*.9,m1=i<n-2?(q[1][j]-v)/(q[0]-a[0])*h:(w-v)*1.1;return v*(2*t3-3*t2+1)+m0*(t3-2*t2+t)+w*(3*t2-2*t3)+m1*(t3-t2);});}
const dkMx=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),dkS=u=>{u=clamp(u,0,1);return u*u*(3-2*u);};
/* write one pose into the skeleton. s is his shooting hand, gr puts his feet on the floor */
function dkPut(P,V,s,o){const {BI}=HP,r=Math.PI/180,m=s<0,L=V.slice(6,10),Rr=V.slice(10,14),l=m?Rr:L,rr=m?L:Rr,sg=m?-1:1,set=(n,q)=>{const i=BI[n]*4;P.q[i]=q[0];P.q[i+1]=q[1];P.q[i+2]=q[2];P.q[i+3]=q[3];},ax=HQ.ax,M=HQ.mul;for(let i=0;i<31;i++){P.q[i*4]=P.q[i*4+1]=P.q[i*4+2]=0;P.q[i*4+3]=1;}
 set("Hips",M(ax(0,0,1,V[1]*r*sg),ax(1,0,0,V[0]*r)));[["LowerBack",.34],["Spine",.34],["Spine1",.32]].forEach(([b,w])=>set(b,M(ax(0,1,0,V[3]*r*w*sg),M(ax(0,0,1,-V[4]*r*w*sg),ax(1,0,0,V[2]*r*w)))));set("Neck1",ax(1,0,0,V[5]*r*.4));set("Head",ax(1,0,0,V[5]*r*.6));
 const leg=(S,a,d)=>{const toe=o.gr?(a[0]-a[2]-V[0])*.92:a[3];set(S+"UpLeg",M(ax(0,0,1,(a[1]-5)*r*d),ax(1,0,0,-a[0]*r)));set(S+"Leg",ax(1,0,0,a[2]*r));set(S+"Foot",M(ax(0,1,0,8*r*d),ax(1,0,0,toe*r)));set(S+"ToeBase",ax(1,0,0,(o.gr?0:a[3]*.25)*r));};leg("Left",l,1);leg("Right",rr,-1);
 set("LeftShoulder",ax(0,0,1,(o.sL||0)*r));set("RightShoulder",ax(0,0,1,-(o.sR||0)*r));P.h[0]=0;P.h[1]=11.54;P.h[2]=.07;P.r=0;}
/* keep feet out of the floor, and on it when they should be */
function dkFeet(P,st,ry,gr){hpFK(P,st);const X=st.X,B=HP.BI,lo=Math.min(X[B.LeftFoot][1]-.85,X[B.RightFoot][1]-.85,X[B.LeftToeBase][1]-.29,X[B.RightToeBase][1]-.29)+(gr?0:ry);if(gr)P.h[1]-=lo;else if(lo<0)P.h[1]-=lo;}
function dkBody(st,q,o,P,dt){const k=q.dk,pl=k.pl,s=q.sd<0?-1:1,ty=k.ty||"one",K=DKP[ty]||DKP.one,D=DUNKS[ty]||DUNKS.one,{CL}=HP,t=k.t,H=o.H,up=v=>clamp((v-.80*H)/(.32*H),0,1);let V,gr=false;const sh={sR:(s>0?1:0)*24*up(q.hR[1])+(D.two?20*up(q.hL[1]):0),sL:(s<0?1:0)*24*up(q.hR[1])+(D.two?20*up(q.hL[1]):0)};if(s<0&&D.two)sh.sR=sh.sL;
 const pt=pl.two?DKP.plant2:DKP.plant1;
 if(q.ap==="g"||t<pl.tg){/* the last steps, then the plant */const w=pl.two?.21:.15,u=dkS((t-(pl.tg-w))/w),Rn=CL.run,v=pl.gd>.7?(pl.gd/pl.tg):0,T1=.40;gr=u>.5;if(v){if(k.ph0===undefined){k.ph0=st.ph||0;const c=60/Rn.n*clamp(v/(Rn.v*st.k),.85,1.35),n=c*(pl.tg-w*.4);/* arrive on the right foot */const want=s>0?.02:.52;let e=((want-(k.ph0+n))%1+1.5)%1-.5;k.cd=c*(1+clamp(e/Math.max(.2,n),-.35,.35));}st.ph=(k.ph0+k.cd*t+1)%1;hpSamp(Rn,(st.ph+Rn.ph)*Rn.n,P);}else hpSamp(CL.idle,0,P);
  if(u>0){const Q=st.A,low=pt.slice();dkPut(Q,low,s,{...sh,gr:1});dkFeet(Q,st,0,true);hpMix(P,Q,u);}return;}
 const a=(t-pl.tg)/pl.ta;
 if(t<k.T){V=dkCurve(K,pl.air?.34+a*.66:a);}
 else{const E=K[K.length-1][1],h=t-k.T;let hv=null;if(k.hang>0&&k.fd===undefined){const ph=k.ph||0,big=q.i>=3||ty==="drop"||k.hang>.75,tk=Math.max(0,Math.sin(clamp(h/Math.max(.35,k.hang),0,1)*Math.PI))*(big?.85:.45);hv=dkMx(DKP.hang,DKP.tuck,tk);hv[0]-=ph*57*.95;hv[6]+=Math.max(0,ph)*48;hv[10]+=Math.max(0,ph)*40;V=dkMx(E,hv,dkS(h/.22));k.lv=V;}
  else if(q.ap!=="l"){const from=k.lv||(k.lv=E.slice()),u=dkS((t-k.fd)/Math.max(.12,k.ft*.8));V=dkMx(from,DKP.fall,u);if(k.fall0===undefined)k.fall0=1;k.lf=V;}
  else{const u=clamp(k.lt,0,1);gr=true;V=u<.30?dkMx(k.lf||DKP.fall,DKP.land,dkS(u/.30)*(k.made?1:.7)):dkMx(DKP.land,DKP.up,dkS((u-.30)/.70));if(u<.12){gr=false;}}}
 dkPut(P,V,s,{...sh,gr});dkFeet(P,st,(o.z||0)/st.k,gr);}
/* the hands once the ball is gone: on the rim, then out for balance */
function dkHands(q,H,s,L,Rr){const k=q.dk,pl=k.pl;if(!pl)return null;const t=k.t,two=!!(DUNKS[k.ty]||DUNKS.one).two||k.ty==="tom"&&q.i>=3,mid=(a,c,u)=>a.map((v,i)=>v+(c[i]-v)*u);
 if(t<k.T){if(two||t<pl.tg)return null;/* the free arm works too */const a=(t-pl.tg)/pl.ta,out=k.ty==="long"?[-.95*s,.72*H,.95]:["wind","cradle"].includes(k.ty)?[-1.35*s,.92*H,.35]:k.ty==="tom"?[-1.15*s,.96*H,.62]:[-1.0*s,.90*H,.60],dn=[-1.05*s,.56*H,-.35];if(a<.30||k.ty==="spin"&&a<.55)return null;const w=dkS((a-.30)/.25),z=dkS((a-.70)/.30);return {L:mid(mid(L,out,w),dn,z),R:Rr,eL:[-.8*s,-.5,-.35]};}
 const c=Math.cos(q.ang),n=Math.sin(q.ang),loc=(x,y,z)=>{const dx=x-q.rx,dy=y-q.ry;return [-n*dx+c*dy,z-(q.z||0),c*dx+n*dy];},px=-pl.uy,py=pl.ux,at=w=>loc(k.rim-pl.ux*.72+px*w,25-pl.uy*.72+py*w,10.04),h=t-k.T;
 const flip=c*pl.ux+n*pl.uy<0?-1:1;
 if(k.hang>0&&k.fd===undefined){const a=at((two?.40:.06)*s*flip),b=at(-.40*s*flip),e=dkS(h/.10),g=dkS((h-.30)/.25);return {R:mid(Rr,a,e),L:two?mid(L,b,e):q.i>=3&&k.hang>.6?mid([-1.0*s,.60*H,.25],b,g):[-1.05*s,.62*H,.35+Math.sin(h*7)*.15],w:[0,-.35,.94],eR:[.75*s,.2,.5],eL:two?[-.75*s,.2,.5]:[-.8*s,-.5,-.2],B:a.map((v,i)=>v+[0,-.5,.1][i])};}
 const f=t-(k.fd||t),e=dkS(f/.22),l=q.ap==="l"?dkS(k.lt*1.5):0,r0=k.hR9||(k.hR9=k.hang>0?at((two?.40:.06)*s*flip):Rr.slice()),l0=k.hL9||(k.hL9=k.hang>0&&two?at(-.40*s*flip):[-1.0*s,.60*H,.2]);return {R:mid(mid(r0,[1.15*s,.80*H,.55],e),[.72*s,.46*H,.72],l),L:mid(mid(l0,[-1.2*s,.78*H,.5],e),[-.72*s,.46*H,.72],l),w:null,eR:[.8*s,-.5,-.3],eL:[-.8*s,-.5,-.3]};}
/* the man he dunked on: knocked back onto the floor, then up again */
function dkFloor(st,q,o,P){const t=q.kd9.t,F=[[0,[-6,0,-4,0,0,10,20,12,40,0,34,14,46,0]],[.20,[-30,2,10,0,0,20,58,16,62,0,72,16,54,0]],[.42,[-26,0,14,0,0,18,82,20,58,0,92,18,34,0]],[1,[-22,0,16,0,0,14,84,20,62,0,90,18,40,0]]],u=clamp(t/.95,0,1);const V=dkCurve(F,u);if(t<1.0){dkPut(P,V,1,{});const h=t<.42?11.2-(11.2-2.35)*Math.pow(t/.42,1.7):2.35;P.h[1]=h;}else{const g=dkS((t-1.0)/.62);const W=g<.5?dkMx(V,DKP.land,g*2):dkMx(DKP.land,DKP.up,g*2-1);dkPut(P,W,1,{gr:1});const y0=P.h[1];dkFeet(P,st,0,true);P.h[1]=2.35+(P.h[1]-2.35)*dkS((t-1.0)/.30);}}
