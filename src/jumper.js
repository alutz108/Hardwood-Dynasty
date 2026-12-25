/* ============ jump shots: feet, momentum, lean and a landing for every kind of shot. The release timing never changes ============ */
/* k = how hard it is for a 75 shooter (great ones lose less), say/n = what it gets called */
const JMS={set:{k:0,say:"knocks down the jumper",n:"Jumper"},catch:{k:-.03,say:"catches and fires",n:"Catch and shoot"},pull:{k:.085,say:"pulls up and buries it",n:"Pull-up"},side:{k:.125,say:"hits it drifting away",n:"Jumper on the move"},
 step:{k:.07,say:"steps back and drains it",n:"Step-back"},fade:{k:.09,say:"hits the fadeaway",n:"Fadeaway"},leg:{k:.10,say:"leans back on one leg and drops it in",n:"One-legged fade"},turn:{k:.09,say:"turns and fades it in",n:"Turnaround"},deep:{k:.04,say:"from way downtown",n:"Deep jumper"},hook:{k:0,say:"drops in the hook",n:"Hook shot"}};
const jmRat=q=>{const d=Math.hypot(rimOf(q.team)-q.x,25-q.y);return d>21.5?q.r.thr:q.r.mid;};
/* what kind of shot is this? Read off how he is moving when he picks it up */
function jmPick(q){const A=ARC,rim=rimOf(q.team),dx=rim-q.x,dy=25-q.y,d=Math.hypot(dx,dy)||.01,ux=dx/d,uy=dy/d,rx=-uy,ry=ux,sp=Math.hypot(q.vx,q.vy),al=q.vx*ux+q.vy*uy,lt=q.vx*rx+q.vy*ry,me=q.team===0,k=me&&q===A.P[A.ctrl]?arcKeyDir2():{m:0,x:0,y:0},kl=k.x*rx+k.y*ry,post=q.post||q.ps9>0,big=q.i>=3||(q.p.ht||78)>=81,con=arcContest(q),J={t:0,u:0,ux,uy,v0:[q.vx,q.vy],va:[0,0],sg:0,rel:0,rt:formOf(q).rt,d},fd=me&&A.md9;
 const step=q.mvK==="step"&&performance.now()-(q.mvL||0)<800;let ty="set";
 if(post&&!fd&&d<11.5)ty="hook";else if(post&&d<18)ty="turn";
 else if(fd||!me&&d>5&&d<18&&con<3.3&&q.r.mid>=70&&R()<.22+(q.r.mid-70)*.012)ty=big&&q.r.mid>=68||q.r.mid>=84&&R()<.35?"leg":"fade";
 else if(step)ty="step";else if(sp>6.5)ty=al>sp*.62?"pull":"side";else if(q.asT>1.0)ty="catch";else if(d>25.5)ty="deep";
 if(ty==="fade"||ty==="leg"||ty==="turn"){const l=clamp(Math.abs(kl)>.4?kl:me?0:(R()-.5)*1.4,-1,1),b=ty==="leg"?4.6:5.6;J.sg=l;J.va=[(-ux+rx*l*.8)*b,(-uy+ry*l*.8)*b];if(ty==="turn"){J.sg=Math.abs(l)>.3?l:(q.sd<0?1:-1);J.spin=J.sg>0?1:-1;}}
 else if(ty==="pull"){const c=clamp(.20-(q.r.mid-70)*.002,.10,.24);J.va=[q.vx*c,q.vy*c];}
 else if(ty==="side"){J.va=[q.vx*.30,q.vy*.30];J.sg=lt>0?1:-1;}
 else if(ty==="step"){J.va=[-ux*3.2,-uy*3.2];}
 else if(ty==="deep"){J.va=[ux*2.6,uy*2.6];}
 else if(ty==="catch"){J.va=[ux*.9,uy*.9];J.hop=1;}
 else if(ty==="hook"){J.va=[ux*2.0,uy*2.0];}
 J.ty=ty;return J;}
/* every tick: start one, keep its clock, end it */
function jmTick(dt){const A=ARC,b=A.ball;if(!A.gl||!A.gl.hp)return;if(A.ft){A.P.forEach(q=>{q.jm=null;});return;}A.P.forEach(q=>{const sh=b.h===q&&A.state==="live"&&(q.team===0?A.aDown&&A.P[A.ctrl]===q:A.cpuShoot>0),J=q.jm;if(sh&&(!J||J.rel)){if(!q.dk)q.jm=jmPick(q);return;}if(!J)return;if(sh){J.t=q.team===0?(performance.now()-A.aT)/1000:J.rt+.02-A.cpuShoot;J.u=clamp(J.t/J.rt,0,1.9);return;}
  if(q.dk){q.jm=null;return;}if(!J.rel){if(b.shot&&b.shot.by===q){J.rel=1;J.t=0;}else{q.jm=null;return;}}else J.t+=dt;if(J.t>.62||b.h===q)q.jm=null;});}
/* his momentum: brake through the gather, float in the air, stick the landing */
function jmDrive(q){const J=q.jm;if(!J)return false;if(ARC.ft||ARC.state!=='live'&&ARC.state!=='shot'){q.jm=null;return false;}let vx,vy;if(!J.rel){const u=clamp(J.u/.52,0,1),e=1-(1-u)*(1-u);vx=J.v0[0]*(1-e)+J.va[0]*e;vy=J.v0[1]*(1-e)+J.va[1]*e;if(J.hop&&J.u<.6){const h=Math.sin(J.u/.6*Math.PI)*2.6;vx+=J.ux*h;vy+=J.uy*h;}}else{const e=1-dkS((J.t-.24)/.20);vx=J.va[0]*e;vy=J.va[1]*e;}
 /* he knows where the line is */if(J.d>21.9){const rx=rimOf(q.team)-q.x,ry=25-q.y,d=Math.hypot(rx,ry)||1,a=(vx*rx+vy*ry)/d;if(a>0&&d-a*.16<22.1){const c=a*(d<22.05?1:.8);vx-=rx/d*c;vy-=ry/d*c;}}
 const nx=q.x+vx*.12,ny=q.y+vy*.12;if(nx<1.2||nx>92.8)vx=0;if(ny<1.2||ny>48.8)vy=0;q.vx=vx;q.vy=vy;q.acx=q.acy=0;return true;}
/* ---- legs and lean, on top of the recorded shot. p: 0 start, 1 leaves the floor, 2 lets it go, 3 lands, 4 done
   [weight, lean back(-)/forward, tilt right, twist, L hip, L out, L knee, L toe, R hip, R out, R knee, R toe] */
const JMP={
 set:[[0,[0,0,0,0,16,8,30,0,22,8,30,0]],[1.0,[0,0,0,0,4,7,10,38,8,7,12,38]],[2,[.35,-1,0,0,0,8,16,44,8,8,18,42]],[2.8,[.7,0,0,0,10,8,16,14,14,8,20,14]],[3.25,[.85,5,0,0,38,10,54,0,42,10,54,0]],[4,[0,0,0,0,12,8,20,0,14,8,22,0]]],
 catch:[[0,[.3,3,0,0,8,6,18,0,14,6,30,0]],[.28,[1,3,0,0,38,6,28,0,-10,7,50,18]],[.66,[.9,2,0,0,42,9,66,0,46,9,64,0]],[1,[.4,0,0,0,4,7,10,38,8,7,12,38]],[2,[.4,-2,0,0,2,8,18,44,12,8,20,42]],[2.8,[.7,0,0,0,12,8,18,14,18,8,22,14]],[3.25,[.85,6,0,0,38,10,54,0,44,10,56,0]],[4,[0,0,0,0,12,8,20,0,14,8,22,0]]],
 pull:[[0,[.5,2,0,0,26,6,34,0,-8,6,62,20]],[.26,[1,-10,0,-8,48,8,34,-8,2,7,66,18]],[.62,[1,-9,0,-4,46,10,72,0,58,10,66,0]],[1,[.9,-7,0,0,8,8,16,40,16,8,18,38]],[1.5,[.9,-8,0,2,-4,9,30,44,14,9,28,42]],[2,[.9,-9,0,4,8,10,24,42,26,10,26,40]],[2.8,[.9,-5,0,0,24,10,28,12,32,10,32,12]],[3.25,[1,5,0,0,46,12,64,0,50,12,62,0]],[4,[0,0,0,0,12,8,20,0,14,8,22,0]]],
 side:[[0,[.5,2,4,0,20,8,34,0,2,8,54,16]],[.28,[1,-3,-11,6,20,14,52,10,34,26,30,0]],[.64,[1,-3,-8,4,42,12,66,0,48,16,58,0]],[1,[1,-4,3,2,6,6,16,40,10,14,16,38]],[2,[1,-5,8,-4,6,-4,26,44,18,22,20,42]],[2.8,[1,-3,5,0,16,2,28,14,24,20,24,12]],[3.25,[1,5,-4,0,42,10,60,0,46,22,54,0]],[4,[0,0,0,0,12,8,20,0,14,8,22,0]]],
 step:[[0,[.6,-6,0,0,40,10,40,0,14,8,50,10]],[.30,[1,-4,0,4,56,12,50,-4,26,10,74,0]],[.64,[1,-2,0,0,46,11,72,0,46,11,72,0]],[1,[1,-7,0,0,6,8,14,40,12,9,14,38]],[2,[1,-12,0,4,4,10,32,44,34,11,24,38]],[2.8,[1,-8,0,0,14,10,26,16,34,11,30,14]],[3.25,[1,3,0,0,40,12,60,0,50,13,56,0]],[4,[0,0,0,0,12,8,20,0,14,8,22,0]]],
 fade:[[0,[.4,0,0,0,24,9,42,0,28,9,42,0]],[.62,[1,2,0,-6,48,11,76,0,52,11,74,0]],[1,[1,-9,0,-2,4,8,12,42,20,10,28,36]],[1.5,[1,-15,0,4,-4,9,20,46,42,12,54,30]],[2,[1,-18,0,6,2,9,18,46,54,13,58,26]],[2.8,[1,-13,0,0,14,9,20,18,48,13,50,16]],[3.25,[1,-3,0,0,44,11,58,0,40,14,44,0]],[4,[0,0,0,0,12,8,20,0,14,8,22,0]]],
 leg:[[0,[.4,0,0,0,24,9,42,0,28,9,42,0]],[.60,[1,-2,0,-10,46,8,66,0,34,10,60,10]],[1,[1,-9,0,-12,2,6,8,44,64,12,84,24]],[2,[1,-15,-3,-10,-4,6,8,48,84,14,88,18]],[2.8,[1,-10,0,-4,14,7,18,18,58,14,70,18]],[3.25,[1,0,0,0,44,10,58,0,38,13,60,10]],[4,[0,0,0,0,12,8,20,0,14,8,22,0]]],
 deep:[[0,[.3,2,0,0,18,9,34,0,24,9,34,0]],[.62,[1,6,0,0,58,12,86,0,62,12,84,0]],[1,[.8,3,0,0,2,8,10,42,6,8,12,42]],[2,[.9,-4,0,0,16,10,18,42,24,10,20,40]],[2.8,[.9,-3,0,0,28,10,24,10,32,10,26,10]],[3.25,[1,8,0,0,50,12,66,0,52,12,64,0]],[4,[0,0,0,0,12,8,20,0,14,8,22,0]]],
 hook:[[0,[.4,4,0,0,26,10,44,0,26,10,44,0]],[.60,[1,4,0,0,44,11,64,0,30,11,72,14]],[1,[1,0,-5,0,2,7,8,44,56,13,80,24]],[2,[1,-2,-10,0,0,8,12,46,58,15,74,22]],[2.8,[.9,2,-4,0,16,9,20,14,38,12,48,14]],[3.25,[1,7,0,0,42,11,58,0,40,12,58,0]],[4,[0,0,0,0,12,8,20,0,14,8,22,0]]]};
for(const k in JMP)JMP[k].forEach(e=>{if(e[0]===3.25){const v=e[1];[4,6,8,10].forEach(i=>v[i]*=.70);}e[0]/=4;});JMP.turn=JMP.fade;
/* where we are in the shot, from the recording's own frame count */
const jmP=f=>f<82?(f-50)/32:f<97?1+(f-82)/15:f<114?2+(f-97)/17:3+(f-114)/20;
/* how far off the floor the recording has him */
function jmLift(c,f){if(!c.lf9){const P=hpBuf(),t={G:[],X:[]},B=HP.BI;c.lf9=[];for(let i=0;i<c.n;i++){hpSamp(c,i,P);hpFK(P,t);c.lf9.push(i<80||i>117?0:Math.max(0,Math.min(t.X[B.LeftToeBase][1],t.X[B.RightToeBase][1])-.4));}}const i=clamp(f,0,c.n-1.01),a=Math.floor(i);return c.lf9[a]+(c.lf9[a+1]-c.lf9[a])*(i-a);}
const JMARM=["LeftShoulder","LeftArm","LeftForeArm","LeftHand"],JMARR=["RightShoulder","RightArm","RightForeArm","RightHand"];
function jmBody(st,q,o,P,c){const J=q.jm,fm=formOf(q),f=o.f,p=clamp(jmP(f),0,4),{BI}=HP,r=Math.PI/180,ax=HQ.ax,M=HQ.mul,arm=(L,B,w)=>{for(const b of L)for(let j=0;j<4;j++){const e=BI[b]*4+j;P.q[e]=w>=1?B.q[e]:P.q[e]*(1-w)+B.q[e]*w;}};
 /* after the release: a shooter leaves his hand up there, the guide hand drops away first */
 if(f>97){const rel=(f-97)/66,h=clamp(fm.hold*.92,.24,.62),B=st.B;hpSamp(c,97+66*(rel<.15?rel:rel<h?.15+(rel-.15)*.12:.15+(h-.15)*.12+(rel-h)*1.9),B);arm(JMARR,B,1);hpSamp(c,97+66*rel*1.45,B);arm(JMARM,B,1);}
 if(!J||J.off)return;let K=JMP[J.ty]||JMP.set;const V=dkCurve(K,p/4),m=J.ty==="side"&&J.sg<0;V[0]=clamp(V[0],0,1);if(m){V[2]*=-1;V[3]*=-1;[V[4],V[5],V[6],V[7],V[8],V[9],V[10],V[11]]=[V[8],V[9],V[10],V[11],V[4],V[5],V[6],V[7]];}
 const w=V[0];if(w<.01)return;if(["fade","leg","turn"].includes(J.ty))V[2]+=clamp(J.sg,-1,1)*clamp((p-.7)*8,0,8)*(p<2.8?1:Math.max(0,1-(p-2.8)*2));
 /* the ball stays in the hand he moved */
 const R0=BI.RightHand;hpFK(P,st);const g=st.G[R0],rb=HQ.rot(HQ.inv(g),g3V.sub(P.b,st.X[R0])),lk=jmLift(c,f);
 hpPre(P,"Hips",M(ax(0,0,1,V[2]*r*w),ax(1,0,0,V[1]*r*w)));hpPre(P,"Spine",M(ax(0,1,0,V[3]*r*w),ax(1,0,0,-V[1]*.28*r*w)));hpPre(P,"Head",ax(1,0,0,-V[1]*.45*r*w));
 const set=(n,b)=>{const i=BI[n]*4,s=P.q[i]*b[0]+P.q[i+1]*b[1]+P.q[i+2]*b[2]+P.q[i+3]*b[3]<0?-1:1;for(let j=0;j<4;j++)P.q[i+j]=P.q[i+j]*(1-w)+s*b[j]*w;},gr=lk<.05;
 const hp=V[1];for(const [S,a,d] of[["Left",V.slice(4,8),1],["Right",V.slice(8,12),-1]]){set(S+"UpLeg",M(ax(0,0,1,(a[1]-5)*r*d-V[2]*r*.6),ax(1,0,0,-(a[0]+hp*.5)*r)));set(S+"Leg",ax(1,0,0,a[2]*r));set(S+"Foot",M(ax(0,1,0,8*r*d),ax(1,0,0,(gr?(a[0]-a[2]-hp*.5)*.9:a[3])*r)));set(S+"ToeBase",ax(1,0,0,(gr?0:a[3]*.25)*r));}
 const y0=P.h[1];dkFeet(P,st,0,true);P.h[1]+=lk*({pull:1.08,step:1.06,leg:.92,set:1,side:.95}[J.ty]||1);P.h[1]=y0*(1-w)+P.h[1]*w;
 hpFK(P,st);if(f<=97.5){const b=g3V.add(st.X[R0],HQ.rot(st.G[R0],rb));for(let j=0;j<3;j++)P.b[j]=b[j];}}
/* which way he turns on a hook or a turnaround */
function jmYaw(q){const J=q.jm;if(!J)return 0;const p=J.rel?2+J.t/.26:Math.min(2,J.u<.7?J.u/.7:1+(J.u-.7)/.3);if(J.ty==="hook")return -.95*dkS(p/.7)*(1-dkS((p-2.5)/1));if(J.ty==="turn"&&p<1)return J.spin*2.6*(1-dkS(p/.92));return 0;}
/* feet set or on the move: it matters now, and good shooters feel it less */
function jmK(q,kind){const J=q.jm;if(!J||!ARC.gl||kind!=="three"&&kind!=="mid")return 1;const D=JMS[J.ty],r=jmRat(q);let k=1-(D.k>0?D.k*clamp(1-(r-75)/40,.35,1.7):D.k);if(J.ty==="pull"&&Math.hypot(...J.v0)>15)k-=.035*clamp(1-(r-75)/40,.4,1.6);return k*1.035;}
