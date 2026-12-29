/* ============ player builds: size, reach, skills, shot and moves that belong together ============
   each row: height, weight, reach, thirteen skills, style, frame, shot, dunk, dribble, jumper, how rare */
const LBF="tank bug und2 long1 bigg comb lank strw wing thick skin mob undb strb".split(" "),LBM="pure rise std quick set cat side high".split(" ");
/* what an average player at each spot looks like next to his overall, and how much players differ */
const LBA={G:{r:[2.5,-7.6,2.4,-1.6,-11.6],m:[4.8,1.9,9.6,3.8,-6.9,-13.5,-2.8,-13.7,.5,-18.3,-12,6.3,74.3],s:[8,9.5,7,9,7.5,10,9,6.5,8,6.5,8,9,8]},
 W:{r:[1.1,0,-2,1.1,-2.9],m:[-.3,-.8,-.2,-.6,1.4,.9,3.1,-.4,-1.9,-3.2,-3.8,2.4,71.3],s:[8.5,10,8,9,8,10,9,7,8,8,8.5,8.5,8]},
 B:{r:[-10.7,2.3,-9.7,-3.5,4.4],m:[-11,-18.5,-13.8,-8.8,1.8,-2,-3.8,8.2,-9,3.6,6.2,-5.3,65.1],s:[10.5,12.5,9,10,8,10,8.5,8,8,10,8.5,9.5,11]}};
/* thirteen skills into the five the season runs on: shooting, inside, playmaking, defense, rebounding */
const lb5=(P,x)=>[x[0]*.5+x[1]*.5,x[4]*.65+x[5]*.35,x[3]*.7+x[2]*.3,P==="B"?x[6]*.25+x[7]*.45+x[9]*.3:x[6]*.65+x[7]*.15+x[8]*.2,x[10]];
let LBT=null;
function lbAll(){if(LBT)return LBT;LBT={};for(const P of POS){const L=LBR[P].split(" ").map((s,n)=>{const v=[];for(let i=0;i<13;i++)v.push(+s.substr(7+i*2,2));const t=s.slice(33),h=+s.slice(0,2);return {n,P,ht:h,wt:+s.slice(2,5),ws:+s.slice(5,7)-3,v,ar:ARCH[P][+t[0]][0],bt:LBF[t.charCodeAt(1)-97],fm:LBM[+t[2]],dk:t[3],mv:t[4],jp:t[5],k:t[6]};});
  L.forEach(e=>{e.bmi=e.wt*703/e.ht/e.ht;const f=lb5(P,e.v),o=f.reduce((a,x,i)=>a+x*WT[P][i],0);e.z=e.v.map((x,i)=>i===12?x:x-o);});
  for(let i=0;i<13;i++){const m=L.reduce((a,e)=>a+e.z[i],0)/L.length,s=Math.sqrt(L.reduce((a,e)=>a+(e.z[i]-m)**2,0)/L.length)||1;L.forEach(e=>e.z[i]=clamp((e.z[i]-m)/s,-2.6,2.6));}
  LBT[P]=L;}return LBT;}
function lbOf(p){if(!p||p.lb===undefined||p.lb===null)return null;const L=lbAll()[POSMAP[p.pos]||p.pos];return L&&L[p.lb]||null;}
const lbK=(k,o)=>k==="S"?(o>=80?2.4:o>=70?1.3:o>=60?.65:.35):k==="R"?(o>=75?.45:1.15):1;
function lbPick(P,ht,o){return wpick(lbAll()[P],e=>{const d=Math.abs(e.ht-ht);return lbK(e.k,o)*(Math.exp(-d*d/2.2)+1e-5);});}
/* give him a build. His overall doesn't move, only what it's made of */
function lbBuild(p){const P=POSMAP[p.pos]||p.pos,A=LBA[P],o=p.ovr||60;if(!p.ht){const h=HTR[P]||[76,80];p.ht=ri(h[0],h[1]);}
 const e=lbPick(P,p.ht,Math.max(o,(p.pot||0)-10)),dv=e.z.map((z,i)=>z*A.s[i]+gauss()*(i===12?3.5:2.8)),f=lb5(P,dv),c=f.reduce((a,x,i)=>a+x*WT[P][i],0);
 p.lb=e.n;p.arch=e.ar;p.bt=e.bt;const x={};XK.forEach((k,i)=>x[k]=k==="ft"?clamp(Math.round(A.m[12]+dv[12]),32,96):clamp(Math.round(o+A.m[i]+dv[i]-c),20,99));
 const r=A.r.map((b,i)=>b+(f[i]-c)*.8+gauss()*1.5),w=r.reduce((a,v,i)=>a+v*WT[P][i],0);p.r=r.map(v=>clamp(Math.round(o+v-w),20,99));const n=calcOvr(p);if(n!==o){const i=WT[P].indexOf(Math.max(...WT[P]));p.r[i]=clamp(p.r[i]+Math.round((o-n)/WT[P][i]),20,99);}
 p.x=x;return x;}
/* nobody wants the same guy twice on one roster */
function lbUniq(t){const n=new Set();t.roster.forEach(p=>{X(p);if(p.real||p.lb===undefined)return;for(let i=0;i<4&&n.has(p.pos+p.lb);i++){delete p.x;delete p.arch;lbBuild(p);}n.add(p.pos+p.lb);});}
/* somebody whose numbers are already known: find the build that fits him and leave his skills alone */
function lbNear(p){const P=POSMAP[p.pos]||p.pos,A=LBA[P],x=X(p),o=p.ovr||60,z=XK.map((k,i)=>k==="ft"?0:clamp((x[k]-o-A.m[i])/A.s[i],-2.6,2.6)),L=lbAll()[P];let b=null,bs=1e9;L.forEach(e=>{let s=((e.ht-(p.ht||78))/1.2)**2*4+R()*4;for(let i=0;i<12;i++)s+=(z[i]-e.z[i])**2;if(s<bs){bs=s;b=e;}});p.lb=b.n;p.bt=b.bt;p.arch=b.ar;}
/* on the floor: a man goes to what he does best */
const lbQ=q=>q.lb9!==undefined?q.lb9:(q.lb9=lbOf(q.p));
function lbShot(h,d,con){const e=lbQ(h);if(!e)return 0;return d>25&&d<29.5&&e.jp==="d"&&h.r.thr>=74?.16:d>6&&d<21&&con>3&&(e.jp==="p"||e.jp==="f"||e.jp==="l")&&h.r.mid>=70?.045:h.asT>0&&e.jp==="c"&&con>4?.04:0;}
function lbMove(q,cross,chain,d9){const e=lbQ(q);if(!e||e.mv==="x")return null;const u=R();if(e.mv==="s")return u<.42?"spin":null;if(e.mv==="h")return u<.34?"hes":null;if(e.jp==="s"&&d9>15&&d9<27&&u<.24)return "step";if(!cross)return null;return chain%3===0&&u<.7?(e.mv==="b"?"legs":e.mv==="k"?"back":null):null;}
function lbDunk(q,d,con,big,open,sp){const e=lbQ(q),k=q.r.dnk;if(!e||R()<.42)return null;if(e.dk==="t")return "two";if(e.dk==="o"||e.dk==="n")return "one";if(e.dk==="r")return k>=68&&con>3&&d<9?"rev":null;if(e.dk==="h"||e.dk==="p")return k>=72?"tom":null;return null;}
