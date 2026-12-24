/* ============ guarding the ball: slide, cut him off, ride him, recover ============ */
/* above 0 the ball handler is quicker than his man */
function arcQk(h,D){return clamp((h.r.drb*.5+h.r.spd*.5-D.r.pdf*.6-D.r.spd*.4)/26,-1.3,1.3);}
/* a defender sees where the ball is going a beat late. good ones see it sooner. so a jab or a crossover moves him the wrong way for real */
function arcSee(q,h,dt,user){let S=q.ob9;const t=ARC.clk9||0;if(!S||S.h!==h||t-S.t>.35)S=q.ob9={h,vx:h.vx,vy:h.vy,t};S.t=t;const tau=clamp(.25-(q.r.pdf*.65+q.r.spd*.35-52)*.0044,.06,.25)*(user?.72:1)*(q.rdg>0?.35:1),k=1-Math.exp(-dt/tau);S.vx+=(h.vx-S.vx)*k;S.vy+=(h.vy-S.vy)*k;return S;}
/* where to be: between him and the rim, a step ahead of where he is headed */
function arcOnBall(q,h,dt,spd,user){const A=ARC;if(!h||q.z>0||h.post||A.state!=="live"||!A.crossed||A.brk>0||arcPressing(q.team))return false;const rim=rimOf(h.team),L=Math.hypot(rim-h.x,25-h.y)||1,fx=(rim-h.x)/L,fy=(25-h.y)/L,S=arcSee(q,h,dt,user),v=Math.hypot(S.vx,S.vy),to=(S.vx*fx+S.vy*fy),set=A.d[q.team].set,qk=arcQk(h,q);
 let c=user?2.75:(L>27?4.6:L>13?3.15+qk*.55-(L<26&&L>20?clamp((h.r.thr-68)*.028,-.7,.6):0):2.6)+(set==="pack"?.7:set==="deny"?-.35:0);c=clamp(c,2.45,Math.max(2.45,L-2.2));
 let ux=fx,uy=fy;if(v>4&&to>-2){const w=clamp((v-4)/12,0,.62);ux=fx*(1-w)+S.vx/v*w;uy=fy*(1-w)+S.vy/v*w;const m=Math.hypot(ux,uy)||1;ux/=m;uy/=m;}
 const dx=q.x-h.x,dy=q.y-h.y,front=dx*fx+dy*fy,beat=front<.3&&Math.hypot(dx,dy)<9,dd9=Math.hypot(dx,dy),r=to>5&&front>dd9*.55&&L<24?clamp(dd9,2.2,c):c+clamp(to,0,16)*.05;let gx=h.x+ux*r+S.vx*.13,gy=h.y+uy*r+S.vy*.13;
 /* chest to chest: slide sideways with him, give up ground only grudgingly */
 if(!beat&&to>2&&dd9<3.05&&front>dd9*.5&&!(q.lag>.1)){const lt=-dx*fy+dy*fx,sv=-S.vx*fy+S.vy*fx,m9=clamp(-lt*.9+sv*.22,-3.5,3.5),gv=clamp(.16+qk*.13+(arcStr(h)-arcStr(q,true))*.05,.02,.5)*Math.max(0,to)*.3;gx=q.x-fy*m9+fx*gv;gy=q.y+fx*m9+fy*gv;}
 if(beat){/* turn and run to a spot ahead of him */const k=Math.min(L-1.5,4.2);gx=h.x+fx*k+S.vx*.2;gy=h.y+fy*k+S.vy*.2;}
 if(user){const d=arcKeyDir2();if(d.m){gx+=d.x*2;gy+=d.y*2;}}
 const slide=.86+(q.r.pdf-65)*.0042,rush=user&&A.keys.Shift&&A.turbo[0]>.05;arcMove(q,gx,gy,spd*(beat?1.13:q.rdg>0?1.12:rush?1.14:user?Math.max(slide,.93)+.03:slide));q.gd9=1;return true;}
/* what happens when the drive runs into a body */
function arcBody(dt){const A=ARC,h=A.ball.h;A.P.forEach(q=>{q.bdS=Math.max(0,(q.bdS||0)-dt);q.bdC=Math.max(0,(q.bdC||0)-dt);q.rdg=Math.max(0,(q.rdg||0)-dt);q.rdS=0;q.rd9=0;});if(!h||A.state!=="live"||h.post||h.z>0||h.dk||!A.crossed||A.ibs||h.team===0&&A.aDown)return;if(h.wlM!==h.mvL||h.wlH!==A.hb9&&h.team)h.wl9=0;h.wlM=h.mvL;h.wlH=A.hb9;const sp=Math.hypot(h.vx,h.vy);if(sp<6)return;const ux=h.vx/sp,uy=h.vy/sp,rim=rimOf(h.team),L=Math.hypot(rim-h.x,25-h.y)||1,fx=(rim-h.x)/L,fy=(25-h.y)/L;if(ux*fx+uy*fy<.15)return;
 let D=null,bd=2.95;A.P.forEach(z=>{if(z.team===h.team||z.z>0||z.stuck>0||z.biT>0)return;const d=arcD2(z,h);if(d<bd){bd=d;D=z;}});if(!D)return;const f=((D.x-h.x)*ux+(D.y-h.y)*uy)/(bd||1),sd=-(D.x-h.x)*uy+(D.y-h.y)*ux>0?1:-1,e=arcStr(h)-arcStr(D,true),qk=arcQk(h,D),me=A.P[A.ctrl],mvs=h.mvT>0;
 if(f>.66&&bd<2.7){if(h.bdC>0||mvs&&!(D.rdg>0))return;h.bdC=.55;A.bd8=(A.bd8||0)+1;const dv=Math.hypot(D.vx,D.vy),late=D.lag>.12,tb=h.team===0?A.keys.Shift&&A.turbo[0]>.05:sp>14;
  /* he was set and got run over, or he slid in late */
  if(!late&&sp>13&&dv<3.2&&R()<.05+Math.max(0,D.r.idf+D.r.pdf-140)*.0012){D.ank=.8;A.tf[h.team]++;arcThud(h,D,1);arcSay(`${arcName(D)} beat him to the spot. ${arcName(h)} is called for the charge!`,"CHARGE!");arcSfx("whistle");if(h===me||D===me)gpBuzz(260,.8);arcOut(D.team,h.x,h.y,{});return;}
  if((late||dv>11)&&R()<(late?.10:.045)+(D===me&&A.keys.Shift?.03:0)){arcThud(h,D,.8);arcFoul(D.team,h,"block");return;}
  const go=clamp((late?.72:.30)+qk*.19+e*.07+(tb?.05:0)-(D===me&&A.l2?.07:0)-(L<7?-.12:0),.06,.93)*(D.rdg>0&&!late?.6:1)*(h.wl9>0?Math.pow(.6,h.wl9):1);
  if(R()<go){/* gets a shoulder by him */D.lag=Math.max(D.lag||0,.20+.10*Math.max(0,qk));D.vx+=(-uy*sd)*5;D.vy+=(ux*sd)*5;h.vx*=.82;h.vy*=.82;h.vx+=uy*sd*4.5;h.vy-=ux*sd*4.5;arcThud(h,D,.45);h.bdC=.9;}
  else{/* walled off */h.vx*=.12;h.vy*=.12;h.bdS=.42+Math.max(0,-e)*.05;h.wl9=Math.min(3,(h.wl9||0)+1);h.wlM=h.mvL;D.vx*=.4;D.vy*=.4;arcThud(D,h,.6);if(D===me){arcSay("You cut him off!");}else if(h===me&&R()<.35)arcSay(`${arcName(D)} cuts you off.`);
   if(h.team===1){h.dv9=0;A.iso9=null;h.ctr9=R()<.18+h.r.drb/230?.16:0;}}
  return;}
 if(f>-.25&&f<=.66){/* shoulder to shoulder: the defender rides his hip and steers him wide */D.rd9=1;h.rd9=1;h.rdS=clamp(.90+e*.035+qk*.03-(D===me&&A.l2?.03:0),.80,.98);const a=clamp(5.5-e*1.6-qk*1.5,1,9)*dt;h.vx+=uy*sd*a;h.vy-=ux*sd*a;if(!(D.thC>(A.clk9||0))){D.thC=(A.clk9||0)+.5;arcThud(D,h,.22);A.bd8=(A.bd8||0)+1;if(R()<.018)arcFoul(D.team,h,"reach");}}}
/* he read the move: he's already going the right way */
function arcMirror(h,D,sg){const rim=rimOf(h.team),L=Math.hypot(rim-h.x,25-h.y)||1,fx=(rim-h.x)/L,fy=(25-h.y)/L,k=8+(D.r.pdf-60)*.09;D.rdg=.55;D.vx+=-fy*sg*k-fx*1.5;D.vy+=fx*sg*k-fy*1.5;}
/* the computer's answer after he's been walled off */
function arcCounter(h,dt){if(!(h.ctr9>0))return false;h.ctr9-=dt;if(h.ctr9>0)return true;h.ctr9=0;const D=arcNearest(h,0);if(!D||h.mcd>0)return false;const rim=rimOf(1),L=Math.hypot(rim-h.x,25-h.y)||1,fx=(rim-h.x)/L,fy=(25-h.y)/L,sd=(-(D.x-h.x)*fy+(D.y-h.y)*fx)>0?-1:1;arcDrib(h,fx*.3-fy*sd,fy*.3+fx*sd,R()<.45?"spin":undefined);if(h.mvT>0)h.dv9=1.1;return h.mvT>0;}
