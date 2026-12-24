/* ============ zone defense: everybody moves on the pass, by where the ball is ============ */
/* all spots are feet from the baseline and feet off the middle, + is the ball side. b: takes the ball, t: traps it, g: gap or elbow, p: paint, x: denies the next pass */
const ZR={
 z23:{/* 0 and 1 up top, 2 and 3 on the wings, 4 in the middle */
  top:s=>[[22,s*4,"b"],[17.5,-s*5,"g"],[11.5,-s*14,"x"],[11.5,s*14,"x"],[9.5,0,"p"]],
  wing:s=>[[20,s*17,"b"],[15.5,s*1,"g"],[8,-s*6,"p"],[8.5,s*15,"x"],[6.8,s*5,"p"]],
  corner:s=>[[17,s*14,"x"],[13.5,s*3,"g"],[6,-s*3,"p"],[4,s*20,"b"],[5,s*8.5,"p"]],
  high:s=>[[19,s*6,"t"],[19,-s*6,"t"],[6.5,-s*9,"p"],[6.5,s*9,"p"],[13.5,0,"b"]],
  low:s=>[[13.5,s*7,"g"],[15,-s*2,"g"],[5,-s*3,"p"],[9,s*17,"x"],[4,s*10,"b"]]},
 z32:{/* 0 up top, 1 and 2 on the wings, 3 and 4 down low */
  top:s=>[[24,s*2,"b"],[19,-s*13,"x"],[19,s*13,"x"],[8.5,-s*6.5,"p"],[8.5,s*6.5,"p"]],
  wing:s=>[[17,s*2,"g"],[13.5,-s*8,"g"],[20,s*17,"b"],[6,-s*2.5,"p"],[7,s*10,"x"]],
  corner:s=>[[13,s*2.5,"g"],[8,-s*7,"g"],[17,s*15,"x"],[5.5,s*6,"p"],[4,s*19.5,"b"]],
  high:s=>[[20,0,"t"],[15,-s*10,"g"],[15,s*10,"g"],[5.5,-s*4,"p"],[13,s*1,"b"]],
  low:s=>[[13,s*3,"g"],[9,-s*8,"g"],[14,s*13,"x"],[5,-s*1,"p"],[4,s*10,"b"]]},
 z131:{/* 0 runs the baseline, 1 is one wing, 2 the point, 3 the other wing, 4 the middle */
  top:s=>[[5,s*2,"p"],[18.5,-s*14.5,"x"],[27,s*2,"b"],[18.5,s*14.5,"x"],[15,0,"g"]],
  wing:s=>[[6,s*14,"x"],[10,-s*3.5,"p"],[21,s*13,"t"],[19,s*18,"b"],[13,s*5,"g"]],
  corner:s=>[[4,s*20,"b"],[6,-s*2,"p"],[16,s*7,"g"],[9,s*20,"t"],[6,s*8,"p"]],
  high:s=>[[5,0,"p"],[11,-s*9,"g"],[20,s*3,"g"],[11,s*9,"g"],[13,0,"b"]],
  low:s=>[[4,s*13,"t"],[7,-s*4,"p"],[15,s*3,"g"],[11,s*15,"x"],[4,s*8,"b"]]},
 box1:{/* 0 and 1 up top, 2 and 3 down low. the fifth man chases their scorer */
  top:s=>[[20,s*4,"b"],[17,-s*6,"g"],[9,-s*8,"p"],[9,s*8,"p"]],
  wing:s=>[[19.5,s*16,"b"],[15,s*1,"g"],[7,-s*3,"p"],[7.5,s*10,"x"]],
  corner:s=>[[15,s*10,"g"],[11,s*0,"g"],[5.5,s*3,"p"],[4,s*19,"b"]],
  high:s=>[[18.5,s*5,"t"],[16.5,-s*5,"g"],[6,-s*5,"p"],[12.5,s*1.5,"b"]],
  low:s=>[[13,s*5,"g"],[11,-s*4,"g"],[5,-s*1,"p"],[4,s*10,"b"]]}};
function arcZReg(u,w,o){const a=Math.abs(w),m=o?1.3:0,k=o||"";if(u<(k==="corner"?13:11)&&a>(k==="corner"?13:14.5))return "corner";if(a<(k==="high"?9.5:8)&&u<(k==="high"?22.5:21)&&u>(k==="high"?9.5:11))return "high";if(u<=11&&a<=14.5)return "low";return a>(k==="wing"?8.5:10.5)?"wing":"top";}
function arcZoneTick(t){const A=ARC,Z=A.zn||(A.zn=[null,null]),now=A.clk9||0;let z=Z[t];if(z&&z.at===now)return z;const k=A.d[t].set,off=1-t,b=A.ball,h=b.h,to=b.pass?b.pass.to:null,bl=to&&!(b.pass.lob)?to:h||b,rim=rimOf(off),base=rim>47?94:0,sg=rim>47?-1:1,u=(bl.x-base)*sg,w=bl.y-25;
 if(!z||z.k!==k)z=Z[t]={k,r:"top",s:w>=0?1:-1,by:null,sp:{}};z.at=now;const r=arcZReg(u,w,z.r);if(r!==z.r){z.r=r;z.ch=now;}if(Math.abs(w)>(z.r==="top"||z.r==="high"?3.2:1))z.s=w>=0?1:-1;z.bl=bl;z.u=u;z.w=w;
 const T=A.P.filter(q=>q.team===t);let L=T,chase=null;if(k==="box1"){const st=arcStar(off);const cv=q=>q.r.pdf+q.r.spd*.4-(q.i>3?14:0)-arcD2(q,st)*.9+(q===z.chase&&z.po===A.poN?14:0);chase=T.slice().sort((a,c)=>cv(c)-cv(a))[0];z.po=A.poN;z.chase=chase;z.star=st;L=T.filter(q=>q!==chase);}else z.chase=null;
 const R0=ZR[k][z.r](z.s),R=R0;
 /* slot i lives on the low side of the floor when the ball is there. pick the assignment that asks for the least running */
 const fix=(k==="z23"?[[0,1],[2,3],[4]]:k==="z32"?[[0],[1,2],[3,4]]:k==="z131"?[[0],[1,3],[2],[4]]:[[0,1],[2,3]]);z.sp={};
 for(const g of fix){const P=g.map(i=>L[i]).filter(Boolean),S=g.map(i=>R[i]);if(P.length<2){if(P[0])z.sp[P[0].i]=S[0];continue;}const X=(q,s)=>{const o=z.of&&z.of[q.i]===s[2]?1.6:0;return Math.hypot((q.x-base)*sg-s[0],q.y-25-s[1])-o;},a=X(P[0],S[0])+X(P[1],S[1]),c=X(P[0],S[1])+X(P[1],S[0]);if(a<=c){z.sp[P[0].i]=S[0];z.sp[P[1].i]=S[1];}else{z.sp[P[0].i]=S[1];z.sp[P[1].i]=S[0];}}
 z.of={};for(const i in z.sp)z.of[i]=z.sp[i][2];
 /* nearest man bumps out to the ball until the man whose job it is gets there */
 const main=L.find(q=>z.sp[q.i]&&z.sp[q.i][2]==="b"),dm=main?arcD2(main,bl):99,near=L.slice().sort((a,c)=>arcD2(a,bl)-arcD2(c,bl))[0];z.by=main;z.bump=dm>7&&near&&near!==main&&arcD2(near,bl)<dm-3.5&&near.i!==(k==="z131"?-1:4)?near:null;
 /* bad shooting teams get the lane packed */z.pk=clamp((64-A.P.filter(q=>q.team===off).reduce((a,q)=>a+q.r.thr,0)/5)*.016,-.05,.26);z.rim=rim;z.base=base;z.sg=sg;return z;}
function arcZone(q,h,b,spd,rim){const A=ARC,t=q.team,z=arcZoneTick(t),k=z.k,off=1-t,bl=z.bl,user=q===A.P[A.ctrl]&&t===0;
 if(q===z.chase){const st=z.star;if(h===st){if(arcOnBall(q,h,A.dt||.016,spd))return true;}const L=Math.hypot(rim-st.x,25-st.y)||1,Lb=Math.hypot(bl.x-st.x,bl.y-st.y)||1,far=clamp((Lb-14)/30,0,.10);arcGo(q,st.x+(rim-st.x)/L*1.3+(bl.x-st.x)/Lb*2.1+(bl.x-st.x)*far,st.y+(25-st.y)/L*1.3+(bl.y-st.y)/Lb*2.1+(bl.y-st.y)*far,spd*1.12);return true;}
 /* and when he does catch it, a second man jumps at him */
 if(k==="box1"&&h===z.star&&z.u<27&&h.team!==t){const n=A.P.filter(z9=>z9.team===t&&z9!==z.chase&&z9.i<4||z9===q&&z9!==z.chase).sort((a,c)=>arcD2(a,h)-arcD2(c,h))[0];if(n===q){const Lh=Math.hypot(rim-h.x,25-h.y)||1,fx=(rim-h.x)/Lh,fy=(25-h.y)/Lh,ch=z.chase,w=(ch.y-h.y)*fx-(ch.x-h.x)*fy>0?-1:1;arcGo(q,h.x+fx*1.6-fy*2.2*w,h.y+fy*1.6+fx*2.2*w,spd*1.16);return true;}}
 let s=z.sp[q.i];if(!s)return false;const out=z.u>33,L=Math.hypot(rim-bl.x,25-bl.y)||1,fx=(rim-bl.x)/L,fy=(25-bl.y)/L,flying=!h&&b.pass;
 const onStar=k==="box1"&&h===z.star,ballD=!onStar&&(z.bump===q||q===z.by&&!z.bump);if(onStar&&(s[2]==="b"||s[2]==="t"))s=[Math.max(6,s[0]*.72),s[1]*.55,"g"];
 /* somebody got through the front line: the closest inside man steps up */
 if(h&&!out&&!flying&&L<21&&L>3){const on=z.by,ob=on?(on.x-h.x)*fx+(on.y-h.y)*fy:9,to=h.vx*fx+h.vy*fy;if((ob<.4||on&&on.lag>.2)&&to>5){const I=A.P.filter(z9=>z9.team===t&&z9!==on&&z9!==z.chase&&!(z9.stuck>0)&&((z9.x-h.x)*fx+(z9.y-h.y)*fy)>.5).sort((a,c)=>Math.hypot(a.x-h.x-fx*3,a.y-h.y-fy*3)-Math.hypot(c.x-h.x-fx*3,c.y-h.y-fy*3))[0];if(I===q){const g=clamp(L*.36,2,5.5);arcGo(q,h.x+fx*g,h.y+fy*g,spd*1.16);if(q.z<=0&&arcD2(q,h)<4&&h.z>.2&&R()<(A.dt||.016)*(4+q.r.blk/15))q.vz=12.6;return true;}}}
 if(ballD&&!out){const Bt=flying?b.pass.to:h||bl,d=arcD2(q,Bt),thr=Bt.r?Bt.r.thr:60;
  if(!flying&&h&&h.team!==t&&d<8&&!h.post&&arcOnBall(q,h,A.dt||.016,spd*.98))return true;
  const c=L>19?2.5+clamp((66-thr)*.13,0,3.6):2.3;arcGo(q,Bt.x+(rim-Bt.x)/L*c,Bt.y+(25-Bt.y)/L*c,spd*(d>9?1.25:d>4.5?1.15:.97));return true;}
 if(s[2]==="t"&&!out&&h){/* second man in the trap, on the open side */const w=(q.y-h.y)*fx-(q.x-h.x)*fy>0?1:-1,g=k==="z131"?1:.8;arcGo(q,h.x+fx*1.2-fy*2*w*g,h.y+fy*1.2+fx*2*w*g,spd*(k==="z131"?1.12:1.02));return true;}
 /* everybody else: your spot, then shade to whoever is standing in your area */
 let u=s[0],v=s[1];if(out){const T=ZR[k].top(z.s)[A.P.filter(z9=>z9.team===t&&z9!==z.chase).indexOf(q)]||s;u=T[0];v=T[1];}
 let x=z.base+z.sg*u,y=25+v;const pk=z.pk*(s[2]==="p"?.4:1);x+=(rim-x)*pk;y+=(25-y)*pk;
 const reach={x:9,g:8.5,p:7.5,t:7}[s[2]]||8;let m=null;for(const o of A.P)if(o.team===off&&o!==bl&&o!==(z.star||0)){const d=Math.hypot(o.x-x,o.y-y),rd=Math.hypot(o.x-rim,o.y-25);if(d>reach)continue;let near=0;for(const e in z.sp){const o2=z.sp[e];if(+e!==q.i&&o2[2]!=="b"&&Math.hypot(o.x-(z.base+z.sg*o2[0]),o.y-25-o2[1])<d-1)near=1;}if(near)continue;const v9=(rd<9?4:rd>19?clamp((o.r.thr-64)*.22,-3,4):1.2)-d*.35;if(!m||v9>m.v)m={o,v:v9,rd};}
 if(m&&!out){const o=m.o,Lo=m.rd||1,c=m.rd<9?1.9:3.1,gx=o.x+(rim-o.x)/Lo*c+(bl.x-o.x)*.08,gy=o.y+(25-o.y)/Lo*c+(bl.y-o.y)*.08,w=m.rd<9?.92:clamp(.50+(o.r.thr-66)*.013,.12,.72)*(s[2]==="x"?1.12:s[2]==="p"?.55:.9);x+=(gx-x)*w;y+=(gy-y)*w;}
 q.zp9=[x,y];const d=Math.hypot(q.x-x,q.y-y),rx=now=>now-(z.ch||0)<.12+Math.max(0,72-q.r.pdf)*.004;arcGo(q,x,y,spd*(rx(A.clk9||0)?.55:d>7?1.10:d>3?1.0:.8));return true;}
/* your own spot when you drive a zone defender yourself */
function arcZoneHud(c,g,me){const A=ARC;if(A.off!==1||A.state!=="live"||!me||!arcIsZone(A.d[0].set)||!A.crossed||!me.zp9||A.dm)return;const z=A.zn&&A.zn[0];if(!z||z.by===me||z.bump===me||Math.hypot(me.x-me.zp9[0],me.y-me.zp9[1])<3.2)return;const r=1.8;let ok=1;c.beginPath();for(let i=0;i<=20;i++){const a=i/20*6.2832,v=g3Pt([me.zp9[0]+Math.cos(a)*r,.05,me.zp9[1]+Math.sin(a)*r]);if(v[2]<=1)ok=0;i?c.lineTo(v[0],v[1]):c.moveTo(v[0],v[1]);}if(!ok)return;c.strokeStyle="rgba(111,177,255,.85)";c.lineWidth=3;c.setLineDash([7,6]);c.stroke();c.setLineDash([]);const v=g3Pt([me.zp9[0],.05,me.zp9[1]]);c.font=g3Font(900,12);c.textAlign="center";c.textBaseline="middle";c.lineWidth=4;c.strokeStyle="rgba(6,10,18,.85)";c.strokeText("YOUR SPOT",v[0],v[1]);c.fillStyle="#9ccaff";c.fillText("YOUR SPOT",v[0],v[1]);}
/* ============ zone offense: flash the middle, move it, find the gaps ============ */
const arcOdd=k=>k==="z32"||k==="z131";
function arcZOff(off){const A=ARC,k=A.d[1-off].set,Z=A.zo||(A.zo=[null,null]);let z=Z[off];if(z&&z.k===k&&z.po===A.poN)return z;const M=A.P.filter(q=>q.team===off),L=M.filter(q=>q.i>=2),hp=L.slice().sort((a,b)=>(b.r.mid+b.r.pas*.8+(b.i===3?6:b.i===4?0:-4))-(a.r.mid+a.r.pas*.8+(a.i===3?6:a.i===4?0:-4)))[0],lo=M.filter(q=>q!==hp&&q.i>=2).sort((a,b)=>(b.i*8+b.r.dnk*.3-b.r.thr*.25)-(a.i*8+a.r.dnk*.3-a.r.thr*.25))[0];return Z[off]={k,po:A.poN,hp,lo,t:0};}
/* feet from their baseline, feet off the middle, speed. s is the ball side */
function arcZoneSpot(q,off,h,dt){const A=ARC,Z=arcZOff(off),rim=rimOf(off);if(!h)return null;const u=mir(off,h.x),w=h.y-25,s=Math.abs(w)>2.5?(w>0?1:-1):(Z.ls||1);Z.ls=s;const aw=Math.abs(w),deep=94-u,reg=arcZReg(deep,w,Z.r);Z.r=reg;const odd=arcOdd(Z.k),sh=q.r.thr;q.ring=false;q.cut=null;
 const P=A.P.filter(z=>z.team===off&&z!==h&&z!==Z.hp&&z!==Z.lo).sort((a,b)=>(a.y-b.y)*s);/* first is farthest from the ball side */
 const go=(x,y,v)=>[mir(off,x),25+y,v];
 if(q===Z.hp){/* find the hole in the middle. dive when it goes to the corner or the block */if(reg==="corner"||reg==="low")return go(84.5,s*(reg==="low"?-3.5:4.5),1.12);if(h===Z.lo)return go(82,-s*2,1.1);q.flT=(q.flT||0)-dt;if(q.flT<=0){q.flT=.45;let b=null;for(const x of[73.5,76.5])for(const y of[-5.5,-2.5,0,2.5,5.5]){let o=9;for(const z of A.P)if(z.team!==off)o=Math.min(o,Math.hypot(mir(off,z.x)-x,z.y-25-y));const v=o-arcLaneRisk(h,{x:mir(off,x),y:25+y},h.r.pas,off)*6-Math.abs(y-(reg==="wing"?s*3:0))*.12-Math.hypot(mir(off,q.x)-x,q.y-25-y)*.10;if(!b||v>b[0])b=[v,x,y];}q.flP=[b[1],b[2]];}return go(q.flP[0],q.flP[1],Math.hypot(mir(off,q.x)-q.flP[0],q.y-25-q.flP[1])>4?1.12:.7);}
 if(q===Z.lo){/* short corner behind the zone, a shooter goes all the way out. ball at the foul line means dive */if(h===Z.hp||reg==="high"){const y=q.y-25;return go(87,(y>0?1:-1)*3.6,1.24);}if(sh>=67&&!(odd&&reg==="top"))return go(88,s*(reg==="corner"?-9:21.6),reg==="wing"?1.05:.85);return go(88.4,(reg==="top"?-s:reg==="corner"?-s*.55:s)*10.8,.95);}
 const i=P.indexOf(q);if(i<0)return null;let x,y;const n=P.length;
 if(odd){/* two up top, shooters in the corners */if(reg==="corner"){x=[72.5,68.5][i];y=[-s*17,s*13.5][i];}else if(reg==="wing"||reg==="top"){x=i===0?(reg==="top"?66.5:70.5):87.6;y=i===0?(reg==="top"&&aw<3?-s*10:-s*11):(n>1?(sh>=P[0].r.thr-14?s*21.8:s*21.8):-s*18);if(i===1&&Z.lo&&Z.lo.r.thr>=67){x=71;y=-s*18.5;if(P[0]){/* lo has the ball side corner */}}}else{x=[86,86][i];y=[-s*21.8,s*21.8][i];}}
 else{/* point and two wings against two guards */if(reg==="top"){x=70.6;y=(i===0?-1:1)*s*17.6;}else if(reg==="wing"){x=[73.5,66][i];y=[-s*18.4,-s*2.5][i];}else if(reg==="corner"){x=[72,69][i];y=[-s*17.5,s*14.5][i];}else if(reg==="high"){x=[79,79][i];y=[-s*21,s*21][i];}else{x=[71,70][i];y=[-s*17,s*16][i];}}
 if(n>=3){/* a big has it: far side, top, near side */const T3=odd?{top:[[87,-21.8],[66,0],[87,21.8]],wing:[[72,-18.5],[66,-1],[87.4,21.8]],corner:[[72.5,-17.5],[66.3,-1],[70,15.5]],high:[[86.6,-21.8],[65.8,0],[86.6,21.8]],low:[[73,-18],[66,0],[75,20.5]]}[reg]:{top:[[70.6,-17.6],[65.8,0],[70.6,17.6]],wing:[[73.5,-18.4],[66,-2],[87,21.8]],corner:[[72.5,-17.5],[66.3,-1],[70,15.5]],high:[[79.5,-21.4],[65.8,0],[79.5,21.4]],low:[[73,-18],[66,0],[75,20.5]]}[reg];const t=T3[Math.min(i,2)];x=t[0];y=t[1]*s;}
 if(x===undefined){x=66;y=-s*8;}
 /* slide a few feet either way to stand in the gap, where the passer can see you */
 q.gpT=(q.gpT||0)-dt;if(q.gpT<=0||!q.gp||Math.hypot(q.gp[2]-x,q.gp[3]-y)>4){q.gpT=.4+R()*.2;const out=Math.hypot(88.75-x,y)>17,th=Math.atan2(y,Math.max(.5,88.75-x));let b=null;for(const e of[0,-.13,.13,-.26,.26]){let p;if(out&&Math.abs(th)<1.2){const r9=24.2;p=[88.75-Math.cos(th+e)*r9,Math.sin(th+e)*r9];}else p=[clamp(x-Math.abs(e)*13,60,90),clamp(y,-22,22)];if(Math.abs(p[1])>21.9)p[1]=Math.sign(p[1])*21.9;let o=12;for(const z of A.P)if(z.team!==off)o=Math.min(o,Math.hypot(mir(off,z.x)-p[0],z.y-25-p[1]));const v=o-arcLaneRisk(h,{x:mir(off,p[0]),y:25+p[1]},h.r.pas,off)*6-Math.abs(e)*5;if(!b||v>b[0])b=[v,p[0],p[1]];}q.gp=[b[1],b[2],x,y];}
 const d=Math.hypot(mir(off,q.x)-q.gp[0],q.y-25-q.gp[1]);return go(q.gp[0],q.gp[1],d>9?1.08:d>3?.92:.45);}
/* how much a pass helps against a zone beyond the shot itself */
function arcZPass(h,q){const A=ARC,off=h.team,k=A.d[1-off].set;if(!arcIsZone(k)||!A.crossed||A.brk>0)return 0;const Z=arcZOff(off),clk=A.shot;let v=0;if(clk>8&&arcLaneRisk(h,q,h.r.pas,off)<.30){if(q===Z.hp&&mir(off,q.x)<80&&arcContest(q)>3)v+=.20;if(h===Z.hp&&q===Z.lo)v+=.10;const far=Math.abs(q.y-h.y)>18;if(far&&arcContest(q)>5)v+=.08;}return v;}
const ZTIP={z23:"They're in a 2-3 zone. Get it to the foul line or move it to the wings.",z32:"They're in a 3-2 zone. Attack the corners and the middle.",z131:"That's a 1-3-1. Don't sit in the corner with it. Look opposite and behind.",box1:"Box-and-one on your best scorer. Let the other four beat them."};
function arcZTip(){const A=ARC,k=A.d[1].set;if(A.off!==0||!A.crossed||A.state!=="live"||A.brk>0||!arcIsZone(k))return;if(A.zt9===k)return;A.zt9=k;arcSay(ZTIP[k]);}
