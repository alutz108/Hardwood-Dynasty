/* ============ transition: who runs, who crashes, who gets back ============ */
const ORUN={auto:["Coach's style","Runs as much as your offense and your players say you should."],push:["Push everything","Fill the lanes every time, even after they score. Easy points, tired legs."],pick:["When it's there","Run on steals and long rebounds. Pull it out if they're back."],walk:["Walk it up","Set up every trip and protect the ball."]};
const OREB={auto:["Coach's style","Depends on your offense, your rebounders and how much they like to run."],crash:["Crash the glass","Four go get it. More second chances, more fast breaks against you."],bal:["Balanced","Two or three go, the guards get back."],back:["Get back","One man goes, four sprint back. Nothing easy for them."]};
try{const v=JSON.parse(localStorage.getItem("hdOff")||"[]");if(ORUN[v[3]])UI.orun=v[3];if(OREB[v[4]])UI.oreb=v[4];}catch(e){}
const arcAvg=(t,k,f)=>{const L=ARC.P.filter(q=>q.team===t&&(!f||f(q)));return L.reduce((s,q)=>s+q.r[k],0)/(L.length||1);};
function arcLate(t){const A=ARC,d=A.score[t]-A.score[1-t];return A.per>=2&&A.clock<Math.min(100,A.mins*14)?(d>0?1:d<-2?-1:0):0;}
/* 0 never runs, 1 runs every time */
function arcRunR(t){const A=ARC,u=t===0?UI.orun||"auto":"auto";if(u!=="auto")return {push:.95,pick:.5,walk:.05}[u];const l=arcLate(t),v={run:.95,spc:.62,mot:.5,post:.34,slow:.1}[arcSys(t)]+clamp((arcAvg(t,"spd")-70)/80,-.12,.12)-(A.leg[t]<.55?.2:0);return clamp(l>0?Math.min(v,.15):l<0?Math.max(v,.8):v,0,1);}
/* 0 everybody gets back, 1 everybody crashes */
function arcGlassR(t){const u=t===0?UI.oreb||"auto":"auto";if(u!=="auto")return {crash:.95,bal:.5,back:.05}[u];return clamp({run:.55,spc:.22,mot:.48,post:.82,slow:.12}[arcSys(t)]+clamp((arcAvg(t,"reb",q=>q.i>=2)-70)/45,-.2,.22)-(arcRunR(1-t)>.75?.15:0)-(arcLate(t)>0?.3:0),0,1);}
/* the shot is up: pick who goes to the glass and who turns and runs */
function arcShotRoles(s){if(s.ro)return s.ro;const A=ARC,off=s.by.team,g=arcGlassR(off),n=g>.75?4:g>.36?3:g>.16?2:1,rim=s.rim,L=A.P.filter(q=>q.team===off).map(q=>[q,q.r.reb+(q.p.ht||78)*.8+(q.i>=3?14:q.i===2?5:-6)-Math.hypot(q.x-rim,q.y-25)*1.1-(q===s.by?12:0)]).sort((a,b)=>b[1]-a[1]).map(z=>z[0]),go=L.slice(0,n),bk=L.slice(n).sort((a,b)=>(a.x-b.x)*dirOf(off));s.ro={g,go,bk,lk:null};
 /* a running team sneaks a guard out early */
 const t=1-off,r=arcRunR(t);if(r>.7&&R()<(r-.55)*1.1){const c=A.P.filter(q=>q.team===t&&q.i<=2&&A.P[q.man]!==s.by&&A.P[q.man]&&!go.includes(A.P[q.man])&&!(t===0&&q===A.P[A.ctrl])).sort((a,b)=>b.r.spd-a.r.spd)[0];if(c)s.ro.lk=c;}return s.ro;}
function arcGetBack(q,s,spd){const A=ARC,r=arcShotRoles(s),off=s.by.team;if(q===r.lk){arcMove(q,mir(q.team,mir(q.team,q.x)<30?44:62),q.y>25?44:6,spd*(s.t>s.dur*.45?1.05:.5));return true;}if(q.team!==off)return false;const k=r.bk.indexOf(q);if(k<0)return false;const X=[[17,25],[29,25],[37,25],[43,25]][k],w=k?clamp(q.y-25,-9,9):0;arcMove(q,mir(off,r.g<.36?X[0]:X[0]+(r.g>.75?22:12)),25+w,spd*(r.g<.36?1.14:.92));return true;}
/* ---- the break ---- */
function arcFbStart(t,h,kind){const A=ARC;A.fb=null;if(!h)return;const run=arcRunR(t),M=A.P.filter(q=>q.team===t),big=h.i>=3||h.r.drb<60;let hd=h,out=null;if(big){out=M.filter(q=>q!==h&&q.i<=2).sort((a,b)=>(b.r.drb+b.r.pas*.5-arcD2(b,h)*1.1)-(a.r.drb+a.r.pas*.5-arcD2(a,h)*1.1))[0];hd=out||h;}
 const rest=M.filter(q=>q!==hd),bg=rest.filter(q=>q.i>=3).sort((a,b)=>(b.r.spd+(b===h?-20:0)+mir(t,b.x)*.5)-(a.r.spd+(a===h?-20:0)+mir(t,a.x)*.5));let rm=bg[0]||null,tr=bg[1]||null;const w=rest.filter(q=>q!==rm&&q!==tr).sort((a,b)=>a.y-b.y);if(w.length>2)tr=tr||w.splice(1,1)[0];
 if(run>.72)A.leg[t]=clamp(A.leg[t]-.02*(4/A.mins),.3,1);A.fb={t,run,kind,hd,out,L:w[0],R:w[1],rim:rm,tr,at:0,sec:0,n:0};A.P.forEach(q=>{if(q.team===t){q.fbc=0;q.cut=null;q.scr=null;}});}
function arcFbRole(q){const F=ARC.fb;return !F||F.t!==q.team?null:q===F.L?"L":q===F.R?"R":q===F.rim?"rim":q===F.tr?"tr":q===F.out?"out":null;}
/* men between the ball and the rim, and men running with it */
function arcFbNum(F,H){const A=ARC,d=dirOf(F.t);let D=0,O=1;A.P.forEach(q=>{if(q===H)return;const u=(q.x-H.x)*d;if(q.team!==F.t){if(u>-1.5)D++;}else if(u>-6)O++;});return {D,O};}
function arcFbTick(dt){const A=ARC,F=A.fb,b=A.ball,h=b.h;if(A.brk9>0&&!(A.brk>0)&&h&&A.crossed&&A.state==="live"&&!arcIsZone(A.d[1-h.team].set)&&!arcPressing(1-h.team))arcRematch(1-h.team,h);A.brk9=A.brk;
 if(!F)return;if(A.off!==F.t||A.state==="dead"||A.state==="inbound"||A.pl||A.pr||b.shot){A.fb=null;return;}F.at+=dt;const H=h||b.pass&&b.pass.to;if(!H)return;
 if(H!==F.hd&&h===H){/* whoever has it now is the ball handler. the old one takes his lane */const r=arcFbRole(H),o=F.hd;F.hd=H;if(r&&r!=="out")F[r]=o;if(H===F.out||r==="out")F.out=null;}
 const N=arcFbNum(F,H);F.N=N;if(F.sec){F.sec-=dt;if(F.sec<=0)A.fb=null;return;}
 if(!(A.brk>0)){A.fb=null;return;}
 const walk=F.run<.28&&N.D>=2&&F.kind!=="steal"||F.run<.7&&N.D>=3&&N.D>=N.O&&F.at>1.1;
 if(A.crossed&&N.D>=4||walk&&A.crossed||walk&&F.run<.28){A.brk=0;/* they're back. runners flow right into something, everybody else pulls it out */if(F.run>.55&&A.shot>17&&A.crossed){F.sec=2.3;A.plT=Math.max(A.plT||0,2.4);A.cutT=Math.max(A.cutT||0,2.2);if(F.t===1&&F.tr&&F.tr!==h&&h===F.hd&&h.i<3&&R()<.55&&Math.hypot(h.x-rimOf(1),h.y-25)>19){A.sc9=F.tr;arcCallScreen(h,null,true);}}else A.fb=null;}}
/* where the runners go. x is feet from their own baseline, the rim is at 88.75 */
function arcFbMove(q,spd){const A=ARC,F=A.fb;if(!F||F.t!==q.team||q===A.ball.h||q.z>0)return false;const r=arcFbRole(q);if(!r)return false;const t=F.t,H=A.ball.h||A.ball.pass&&A.ball.pass.to||A.ball,X=mir(t,q.x),hx=mir(t,H.x),hy=H.y,go=(x,y,s)=>{arcMove(q,mir(t,clamp(x,3,91)),clamp(y,2.6,47.4),spd*s);return true;},v=F.sec?1.05:1.18+.20*F.run;
 if(r==="out"){const side=H.y>25?1:-1,near=X>hx+16;return go(near?hx+13:Math.max(X,hx+9),25+side*15,near?.8:1.12);}
 if(r==="L"||r==="R"){const s=r==="L"?-1:1,y=25+s*21.8;if(X<61)return go(X+(Math.abs(q.y-y)>7?9:17),y,v);if(!q.fbc){const fin=q.r.fin*.5+q.r.dnk*.5,D=A.P.filter(z=>z.team!==t&&(z.x-q.x)*dirOf(t)>-1&&Math.abs(z.y-q.y)<13).length;q.fbc=!F.sec&&(D===0||fin>q.r.thr+9&&F.N&&F.N.D<=F.N.O-1)?2:1;}
  if(q.fbc===2&&X<84){const rimBusy=F.rim&&F.rim!==q&&mir(t,F.rim.x)>78&&F.rim.y>25===s>0;return rimBusy?go(87.6,25+s*22,v):go(86.6,25+s*3.4,v);}return q.fbc===2&&X>=84&&!F.sec?go(87,25+s*4.5,.8):go(87.6,25+s*22,v);}
 if(r==="rim"){const s=hy>25?-1:1;if(X<70)return go(X+16,25+s*5.5,v);const on=arcNearest(q,1-t),front=on&&arcD2(on,q)<4;return go(front&&F.sec?84:86.8,25+s*(F.sec?6.5:3.2),v);}
 /* trailer: a few steps behind, ready for the pop or the dive */
 const s=hy>25?-1:1;if(hx<62||X<hx-20)return go(Math.max(X+3,hx-12),25+s*7,1.0+.12*F.run);return q.r.thr>=62?go(65.5,25+s*9.5,1.05):go(74.5,25+s*6,1.0);}
/* transition defense: stop the ball, somebody at the rim, everybody else sprints to the nearest runner */
function arcBack(q,spd){const A=ARC,b=A.ball,t=q.team,off=1-t;if(A.state!=="live"||!(A.brk>0||A.bt9>0)||arcPressing(t))return false;const H=b.h||b.pass&&b.pass.to;if(!H||H.team!==off||A.pl)return false;const rim=rimOf(off),d=dirOf(off),L=Math.hypot(H.x-rim,H.y-25)||1,fx=(rim-H.x)/L,fy=(25-H.y)/L,disc=1.24+(1-arcGlassR(t))*.10+clamp(arcAvg(t,"spd")-70,-10,10)*.003;
 const rd=z=>Math.hypot(z.x-rim,z.y-25),T=A.P.filter(z=>z.team===t),goal=T.filter(z=>rd(z)<L+1&&!(z.stuck>0)).sort((a,c)=>rd(a)-rd(c));
 /* the ball: the man already in front of it who can get to it first, but never the last man unless he's the only one */
 const cand=goal.length>1?goal.slice(1):goal,stop=cand.slice().sort((a,c)=>(arcD2(a,H)-(a===b.sb9?3:0))-(arcD2(c,H)-(c===b.sb9?3:0)))[0]||T.slice().sort((a,c)=>rd(a)-rd(c))[0];b.sb9=stop;const rp=goal.find(z=>z!==stop)||null;
 if(q===stop){if(goal.length&&L<27&&A.crossed){q.tb9=1;const ok=arcOnBall(q,H,A.dt||.016,spd*1.06);q.tb9=0;if(ok)return true;}const ds=arcD2(q,H),ahead=(q.x-H.x)*fx+(q.y-H.y)*fy>1,g=!ahead?Math.min(L-2,8):goal.length<2&&L>20?Math.min(L-6,13):clamp(ds*.42,2.6,9);arcMove(q,H.x+fx*g+H.vx*.22,H.y+fy*g+H.vy*.22,spd*(ahead&&ds<9?1.0:disc));return true;}
 if(q===rp){/* guards the rim, steps up if the ball gets loose */const sb=stop?(stop.x-H.x)*fx+(stop.y-H.y)*fy:-9;let r=null;for(const z of A.P)if(z.team===off&&z!==H){const e=rd(z);if(e<17&&(!r||e<r.e))r={z,e};}if(L<19&&(sb<.6||!r&&L<13)){const g=clamp(L*.42,2,6);arcMove(q,H.x+fx*g,H.y+fy*g,spd*1.16);if(q.z<=0&&arcD2(q,H)<4&&H.z>.2&&R()<(A.dt||.016)*(5+q.r.blk/14))q.vz=12.6;return true;}const px=r?rim+(r.z.x-rim)*.5+(H.x-rim)*.06:rim-d*4.5,py=r?25+(r.z.y-25)*.5+(H.y-25)*.06:25+(H.y-25)*.1;arcMove(q,px,py,spd*disc);return true;}
 /* the rest: rim runners first, then whoever is closest to a shot */
 const rest=T.filter(z=>z!==stop&&z!==rp),M=A.P.filter(z=>z.team===off&&z!==H).map(z=>[z,rd(z)-(z.r.thr>=70&&Math.abs(z.y-25)>13?5:0)-z.vx*d*.25]).sort((a,c)=>a[1]-c[1]).map(z=>z[0]),skip=rp&&M[0]&&rd(M[0])<17?1:0,used=[];let mine=null;for(const m of M.slice(skip)){const z=rest.filter(z=>!used.includes(z)).sort((a,c)=>arcD2(a,m)-arcD2(c,m))[0];if(!z)break;used.push(z);if(z===q)mine=m;}
 const m=mine||A.P[q.man];if(!m)return false;const e=rd(m)||1,g=Math.min(e*.4,e>19?4.2:3);arcMove(q,m.x+(rim-m.x)/e*g+m.vx*.18,m.y+(25-m.y)/e*g+m.vy*.18,spd*(arcD2(q,m)>6?disc+.02:1.05));return true;}
/* what the computer does with it */
function arcFbBall(h,dt,sp){const A=ARC,F=A.fb;if(!F||F.t!==1||F.sec||!(A.brk>0)||F.hd!==h&&h!==F.tr&&h!==F.rim&&!F.out)return false;const rim=rimOf(1),d=Math.hypot(h.x-rim,h.y-25),con=arcContest(h),N=F.N||arcFbNum(F,h);F.pt=(F.pt||0)-dt;
 /* outlet first */
 if(F.out&&h!==F.out){if(h.rbT>.12){arcSteer(h,0,0);return true;}const o=F.out,oc=arcContest(o);F.ow=(F.ow||0)+dt;if(oc>3&&arcLaneRisk(h,o,h.r.pas,1)<.34&&arcD2(h,o)>5){arcPassTo(h,o);return true;}if(F.ow<1.1&&con<7){arcMove(h,h.x+dirOf(1)*3,h.y+(h.y>25?3:-3),sp*.55);return true;}F.out=null;F.hd=h;}
 /* somebody is out in front */
 if(F.pt<=0){F.pt=.16;let b=null;for(const k of["L","R","rim"]){const q=F[k];if(!q||q===h)continue;const up=(q.x-h.x)*dirOf(1),D=arcD2(q,h),c=arcContest(q),rd=Math.hypot(q.x-rim,q.y-25);if(up<7&&d>24||D>50||D<7)continue;const gs=A.P.filter(z=>z.team===0&&Math.hypot(z.x-rim,z.y-25)<rd-1&&arcD2(z,q)<11).length,rk=arcLaneRisk(h,q,h.r.pas,1),v=(rd<24?arcRead(h,q).e:.95)+(gs?0:.35)+clamp((c-4)/16,-.2,.25)-rk*1.3-(D>34?.12:0);if(c>3.4&&rk<.42&&(!b||v>b.v))b={q,v,D,rk};}
  const mine=d<25?arcLane(h).v+(N.D===0?.5:0):N.D===0?1.9:.72+(N.O-N.D)*.12;if(b&&b.v>mine+.06&&R()<.35+h.r.pas/150){A.pk=b.D>28||b.rk>.22?"l":d<20?"b":"c";if(b.D>22)arcSay(`${arcName(h)} throws ahead to ${arcName(b.q)}!`);arcPassTo(h,b.q);A.pk=null;return true;}}
 if(d>21){const D=arcNearest(h,0),dd=arcD2(D,h),y=dd<7&&(D.x-h.x)*dirOf(1)>0?clamp(h.y+(h.y>=D.y?6:-6),9,41):25+clamp(h.y-25,-7,7)*.6,x=h.x+dirOf(1)*9;if(dd<5&&!(h.mcd>0)&&h.r.drb>=64&&(D.x-h.x)*dirOf(1)>0&&R()<dt*2.4)arcDrib(h,dirOf(1)*.5,h.y>=D.y?1:-1);arcMove(h,x,y,sp*(1.05+.10*F.run));return true;}
 return false;}
/* a scorer's team that likes to run throws it in and goes */
function arcFbInb(ib,pg){const A=ARC,t=ib.team;if(A.prOn||arcRunR(t)<.72||A.leg[t]<.45)return;const bk=A.P.filter(z=>z.team!==t&&mir(t,z.x)>48).length;if(bk>=4||bk===3&&R()<.5)return;A.brk=2.4;A.bt9=Math.max(A.bt9||0,1.4);arcFbStart(t,pg,"make");}
