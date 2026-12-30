/* ============ the back of the backboard is solid, buttons don't carry over, and a man in the air can't guard you ============ */
/* is the glass between this spot and the rim? Same answer for you and the computer */
function bbIn(x,y,tm){const rim=rimOf(tm),d0=dirOf(tm),u=(x-rim)*d0;if(u<=1.2)return false;return Math.abs(y-25)*1.25/u<4.0;}
/* close to the middle he has to come around it. Out wide one slide toward the court clears it */
const bbNear=q=>bbIn(q.x,q.y,q.team)&&Math.abs(q.y-25)<6.8;
/* the way out front, on the side he's already on */
function bbWay(q){const d0=dirOf(q.team),s=Math.abs(q.y-25)>.6?(q.y>25?1:-1):q.vy<0?-1:1;return {x:rimOf(q.team)-d0*2.2,y:25+s*7.5,s};}
/* starting level with the glass or behind it, every layup steps out in front first */
const bbLow=q=>(q.x-rimOf(q.team))*dirOf(q.team)>.9;
/* wrap-around layup: steps out from behind the glass, goes up in front of it */
function bbLay(q,P,D){const rim=P.rim,d0=P.d0,s=bbWay(q).s,sp=Math.hypot(q.vx,q.vy);P.bb=1;P.eu=0;P.gx=rim+d0*.45;P.gy=25+s*3.9;const ax=P.gx-q.x,ay=P.gy-q.y,gd=Math.hypot(ax,ay);P.gd=gd;P.ux=ax/(gd||1);P.uy=ay/(gd||1);P.tg=clamp(gd/clamp(sp,10.5,16)+.06,.24,.78);const rx=rim-d0*1.35,ry=25+s*2.35;P.ex=P.gx+(rx-P.gx)/D.ra;P.ey=P.gy+(ry-P.gy)/D.ra;P.hd=-s*d0>0?1:-1;}
/* a loose ball bounces off the glass too, either side of it */
function bbBall(b,x0){for(const r of RIMX){const sd=r>47?1:-1,bx=r+sd*1.25,R=.42;if(Math.abs(b.y-25)>3.25||b.z<8.7||b.z>12.9)continue;const s0=(x0-bx)>=0?1:-1;if((b.x-bx)*s0<R&&Math.abs(x0-bx)<4){b.x=bx+s0*R;if(b.vx*s0<0){const v=Math.abs(b.vx);b.vx=s0*v*.62;if(v>4)arcSfx("rim",clamp(v/30,.12,.5));}}}}
/* a lob from under the basket goes over the corner of the glass, not through it */
function bbPass(p,a,e,f){for(const r of RIMX){const sd=r>47?1:-1,bx=r+sd*1.25,A9=(a[0]-bx)*sd,E9=(e[0]-bx)*sd;if(A9*E9>=0)continue;const fc=A9/(A9-E9);if(fc<.06||fc>.97||Math.abs(a[2]+(e[2]-a[2])*fc-25)>3.5)continue;return fc;}return 0;}
function bbArc(p,a,e,f,T,s){if(f<.02||s.bbc===undefined||s.o&&s.bbk!==e[1]+a[1]){s.bbk=e[1]+a[1];s.bbd=0;s.bbc=bbPass(p,a,e,f);if(s.bbc){const c=s.bbc,z=s.bbz=a[1]+(e[1]-a[1])*c+(s.o?4*c*(1-c)*32.2*T*T/8:s.lob?5.5*Math.sin(c*Math.PI):s.k==="l"?4.2*Math.sin(c*Math.PI):.7*Math.sin(c*Math.PI));s.bbd=z>8.5&&z<13.5?(z<10.2?8.45-z:13.55-z):0;}}if(!s.bbc||!s.bbd)return;const w=f<s.bbc?f/s.bbc:(1-f)/(1-s.bbc),k=w*w*(3-2*w);p[1]+=s.bbd*k;}
/* ---- two quick presses of one button: when the ball changes hands in between, the second one belonged to the play that just ended */
const dbW=600;
function dbHit(K,i,now){const A=ARC,L=K[i];K[i]={t:now,o:A.off};return !!(L&&L.o===1&&A.off===0&&now-L.t<dbW);}
function dbPads(B){const R={};if(!ARC)return R;const K=GP.dt9||(GP.dt9={}),now=performance.now();for(let i=0;i<8;i++)if(B[i]&&!GP.prev[i]&&dbHit(K,i,now))R[i]=1;return R;}
function dbKey(k){return !!ARC&&/^[jkiu]$/.test(k)&&dbHit(ARC.dt9||(ARC.dt9={}),k,performance.now());}
/* the press belongs to the man who had the ball when you pushed it */
function dbOwn(){const A=ARC,h=A.ball.h,me=A.P[A.ctrl];if(!A.aDown||A.ft)return;if(A.aOwn?h!==A.aOwn||me!==A.aOwn:h&&h===me){A.aDown=0;A.fn9=0;A.aOwn=null;}}
/* nobody heaves it from his own end by accident: down there you have to mean it */
function dbFar(me){const A=ARC;return Math.hypot(rimOf(0)-me.x,25-me.y)>36&&A.clock>2.5&&A.shot>1.5&&A.aJ===0&&me.z<=0;}
/* ---- names on the floor: last name, and the first initial when two men on the team share it */
function gnm(p,tm){const A=ARC,k="n"+tm,M=A&&(A.gn9&&A.gn9[k]&&A.gn9[k].R===((tm?A.o:A.u).roster||[]).length?A.gn9[k]:((A.gn9=A.gn9||{})[k]=(()=>{const L=((tm?A.o:A.u).roster||[]),C={};L.forEach(z=>{const u=(z.ln||"").toUpperCase();(C[u]=C[u]||[]).push(z);});return {R:L.length,C};})()));const u=(p.ln||"").toUpperCase(),S=M&&M.C[u];if(!S||S.length<2)return u;const f=(p.fn||"").toUpperCase(),same=S.filter(z=>z!==p&&z.id!==p.id);let n=1;while(n<f.length&&n<4&&same.some(z=>(z.fn||"").toUpperCase().slice(0,n)===f.slice(0,n)))n++;return `${f.slice(0,n)}. ${u}`;}
/* ---- he left his feet: go by him. Your feet are on the floor and his aren't, or he just landed from biting */
function fbyOn(h,z){return h.z<=0&&!h.dk&&!z.dk&&(z.z>.10||z.bit9>0);}
function fby(h,z,dt){/* he gets brushed out of the lane, you don't lose a step */const dx=z.x-h.x,dy=z.y-h.y,d=Math.hypot(dx,dy)||.01,R1=1.7;if(d>=R1)return;const sp=Math.hypot(h.vx,h.vy);let nx=dx/d,ny=dy/d;if(sp>2){const ux=h.vx/sp,uy=h.vy/sp,s=(-dx*uy+dy*ux)>=0?1:-1;nx=nx*.35-uy*s*.95;ny=ny*.35+ux*s*.95;const m=Math.hypot(nx,ny)||1;nx/=m;ny/=m;}const k=(R1-d)*(1-Math.exp(-dt*12));z.x+=nx*k;z.y+=ny*k;}
