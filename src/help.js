/* ============ help and recover, drive and kick ============ */
/* is somebody getting to the rim with his man beaten */
function arcTeamHelpTick(dt){const A=ARC,b=A.ball,h=b.h,H0=A.hp9;A.P.forEach(q=>q.hd9=null);
 if(b.pass&&b.pass!==A.hpP){A.hpP=b.pass;if(H0&&!b.pass.lob&&b.pass.from.team===H0.off){const to=b.pass.to;arcRematch(1-H0.off,to);A.xo9={t:1.6,to,off:H0.off};A.plT=Math.max(A.plT||0,1.5);if(H0.by&&H0.by.team===1&&H0.off===0&&A.P[H0.by.mn9]===to)arcSay(`${arcName(b.pass.from)} draws the help and finds ${arcName(to)}!`);A.hp9=null;}}
 if(A.xo9&&((A.xo9.t-=dt)<=0||A.state!=="live"||A.off!==A.xo9.off))A.xo9=null;
 if(!h||A.state!=="live"||!A.crossed||A.pr||h.post||A.brk>0||arcIsZone(A.d[1-h.team].set)||arcPressing(1-h.team)||arcDb(1-h.team)){if(!(b.shot&&H0))A.hp9=null;return;}
 const t=1-h.team,rim=rimOf(h.team),L=Math.hypot(rim-h.x,25-h.y)||1,fx=(rim-h.x)/L,fy=(25-h.y)/L,to=h.vx*fx+h.vy*fy,on=A.P.find(z=>z.team===t&&A.P[z.man]===h);if(!on){A.hp9=null;return;}
 const dx=on.x-h.x,dy=on.y-h.y,d=Math.hypot(dx,dy),fr=dx*fx+dy*fy,beat=L<24&&(fr<.4||d>3.8||on.lag>.25||on.stuck>0||on.ank>0)&&(to>6||L<11);
 if(!beat){if(H0){H0.k=(H0.k||0)+dt;if(H0.k>.35||H0.h!==h)A.hp9=null;}if(!A.hp9)return;}
 let H=A.hp9;if(!H||H.h!==h){H=A.hp9={h,off:h.team,on,t:0,by:null,k:0};A.P.forEach(z=>{z.mn9=z.man;});}if(beat)H.k=0;H.t+=dt;const S=A.d[t].set,me=A.P[A.ctrl];
 /* who steps up: closest to the lane, best inside, and not off a shooter one pass away */
 const vd=Math.max(9,to),meet=z=>{const v=arcSpd(z)*1.16;let M=2.1;for(let r=Math.min(11,L-2.2);r>2.1;r-=.6){const e=Math.hypot(z.x-(rim-fx*r),z.y-(25-fy*r));if(e/v+(Math.hypot(z.vx,z.vy)<6&&e>2?.16:0)<=(L-r-1.7)/vd){M=r;break;}}return M;},M=H.by?meet(H.by):Math.min(7,Math.max(2.1,L-6));H.mx=rim-fx*M;H.my=25-fy*M;
 if(!H.by){let bs=1e9,by=null;A.P.forEach(z=>{if(z.team!==t||z===on||z===me&&t===0||z.stuck>0||z.lag>.3)return;const m=A.P[z.man],md=m?Math.hypot(m.x-rim,m.y-25):20,strong=m&&(m.y-25)*(h.y-25)>0&&md>18;const s=Math.hypot(z.x-H.mx,z.y-H.my)-(z.r.idf-68)*.07-(z.i>=3?1.5:0)+(strong?3+(m.r.thr-66)*.09:m&&md>18?(m.r.thr-70)*.05:0);if(s<bs){bs=s;by=z;}});
  if(by&&H.t>clamp(.26-(by.r.idf*.6+by.r.pdf*.4-60)*.0065,.07,.30)*(S==="pack"?.55:S==="deny"?1.35:1))H.by=by;}
 if(!H.by)return;const by=H.by,bm=A.P[by.man];by.hd9=[H.mx,H.my,1.2,"h"];
 /* somebody has to take the man he left. he drops in front of the rim and splits the difference */
 const rest=A.P.filter(z=>z.team===t&&z!==on&&z!==by&&!(z===me&&t===0));if(bm&&rest.length){const bd=Math.hypot(bm.x-rim,bm.y-25);const c=rest.map(z=>{const m=A.P[z.man];return [z,arcD2(z,bm)+(m&&Math.hypot(m.x-rim,m.y-25)>19?(m.r.thr-66)*.07:0)];}).sort((a,c)=>a[1]-c[1])[0][0];H.dn=c;if(H.t>.22+Math.max(0,74-c.r.pdf)*.006){if(bd<15){const Lb=bd||1;c.hd9=[bm.x+(rim-bm.x)/Lb*Math.min(2.6,Lb*.45),bm.y+(25-bm.y)/Lb*Math.min(2.6,Lb*.45),1.12,"d"];}else{const m=A.P[c.man]||bm;c.hd9=[(bm.x+m.x)/2+(rim-(bm.x+m.x)/2)*.22,(bm.y+m.y)/2+(25-(bm.y+m.y)/2)*.22,1.05,"z"];}}
  /* the man who got beat peels off to the shooter nobody has, and the last one leans that way */
  const u=A.P[c.man];if(u&&u!==h&&u!==bm){const Lu=Math.hypot(rim-u.x,25-u.y)||1,at=k=>[u.x+(rim-u.x)/Lu*k,u.y+(25-u.y)/Lu*k];if(arcD2(by,h)<7&&d>2.6&&!(on===me&&t===0)&&H.t>.3){const g=at(Math.min(6,Lu*.3));on.hd9=[g[0],g[1],1.16,"p"];}
   else{const z=rest.filter(z=>z!==c).sort((a,c)=>arcD2(a,u)-arcD2(c,u))[0],m=z&&A.P[z.man];if(m&&arcD2(m,u)<27){const g=at(Lu*.3),w=.42;z.hd9=[(m.x+(rim-m.x)*.24)*(1-w)+g[0]*w,(m.y+(25-m.y)*.24)*(1-w)+g[1]*w,1.0,"z"];}}}}
}
/* the ball is out: everybody takes the nearest open man, shooter first */
function arcRematch(t,to){const A=ARC,D=A.P.filter(z=>z.team===t),O=A.P.filter(z=>z.team!==t),me=A.P[A.ctrl];let best=1e9,bp=null;const c=D.map(z=>O.map(o=>{const d=arcD2(z,o),run=Math.max(0,d-3);return run*run*(o===to?1.7:Math.hypot(o.x-rimOf(o.team),o.y-25)<10?1.35:1)+Math.max(0,(o.p.ht||78)-(z.p.ht||78)-4)*4+(z.lag>0?40*z.lag:0);}));const P=[0,1,2,3,4],go=(i,s)=>{if(s>=best)return;if(i===5){best=s;bp=P.slice();return;}for(let j=i;j<5;j++){[P[i],P[j]]=[P[j],P[i]];go(i+1,s+c[i][P[i]]);[P[i],P[j]]=[P[j],P[i]];}};go(0,0);if(bp){D.forEach((z,i)=>{z.man=A.P.indexOf(O[bp[i]]);});A.swT=A.clk9||0;A.P.forEach(q=>{q.mm9=null;});}}
/* where a helper goes. true when he has a job */
function arcTeamHelp(q,h,rim,spd,dt){const A=ARC,J=q.hd9;if(!J)return false;const d=Math.hypot(q.x-J[0],q.y-J[1]);if(J[3]==="h"){const hd=arcD2(q,h);/* get there, then get square */if(d<.9&&hd>2.6)arcSteer(q,0,0);else arcMove(q,J[0],J[1],spd*(d>1.6?J[2]:.9));if(q.z<=0&&hd<4&&(h.z>.2||h.team===0&&A.aDown&&Math.hypot(rim-h.x,25-h.y)<8)&&R()<dt*(5+q.r.blk/14))q.vz=12.4+Math.max(0,q.r.blk-60)*.05;return true;}arcMove(q,J[0],J[1],spd*(d>2?J[2]:.7));return true;}
/* closing out: sprint, then chop the feet. come in too hot and he goes by you */
function arcCloseout(q,m,rim,spd){const A=ARC,d=arcD2(q,m),L=Math.hypot(rim-m.x,25-m.y)||1,near=L<14,shy=clamp((m.r.thr-64)/22,0,1),c=near?2.2:2.5+(1-shy)*2.2;arcMove(q,m.x+(rim-m.x)/L*c,m.y+(25-m.y)/L*c,spd*(d>9?1.22:d>5?1.10:.92));return true;}
/* ---- offense: your man looked away, so move ---- */
function arcDriveOn(off){const A=ARC,h=A.ball.h;if(!h||h.team!==off||A.state!=="live"||A.pr||!A.crossed)return false;const rim=rimOf(off),L=Math.hypot(rim-h.x,25-h.y)||1,to=((rim-h.x)*h.vx+(25-h.y)*h.vy)/L;if(L<24&&(to>7||A.hp9)){h.dvT=.7;return true;}return false;}
/* shooters slide to where the passer can see them and nobody else is */
function arcRelocate(q,off,dt){const A=ARC,h=A.ball.h,rim=rimOf(off);if(!h||q===h||q.cut)return null;const hd=Math.hypot(h.x-rim,h.y-25);
 if(!q.ring){/* the big: if his man left, get to the rim and show your hands. if not, clear to the far side */const m=A.P.find(z=>z.team!==off&&A.P[z.man]===q),left=m&&(m.hd9&&m.hd9[3]==="h"||arcD2(m,q)>5.5),s=Math.abs(h.y-25)>1.5?-Math.sign(h.y-25):(q.y>25?1:-1);return left?[mir(off,87.6),25+s*4.6,1.05]:[mir(off,88.5),25+s*8.6,.85];}
 q.rlT=(q.rlT||0)-dt;if(q.rlT<=0||q.rth===undefined){q.rlT=.22+R()*.12;const t0=arcTh(off,q.x,q.y);let b=null;for(const e of[0,-.28,.28,-.55,.55]){const th=clamp(t0+e,-1.44,1.44),p=arcRing(off,th,24.3);let o=9;for(const z of A.P)if(z.team!==off&&z.stuck<=0){o=Math.min(o,Math.hypot(z.x+z.vx*.25-p[0],z.y+z.vy*.25-p[1]));}let g=9;for(const z of A.P)if(z.team===off&&z!==q&&z!==h&&z.ring)g=Math.min(g,Math.hypot(z.x-p[0],z.y-p[1]));const v=o-arcLaneRisk(h,{x:p[0],y:p[1]},h.r.pas,off)*7-Math.abs(e)*3.2-Math.max(0,11-g)*.45;if(!b||v>b[0])b=[v,th];}q.rth=b[1];}
 q.th=q.rth;const p=arcRing(off,q.rth,24.3);return [p[0],p[1],Math.hypot(p[0]-q.x,p[1]-q.y)>1.2?.92:.3];}
