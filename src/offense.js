/* ============ offense: skills, decisions, playbook ============ */
/* a skill symbol does something on the court: 3 gold, 2 silver, 1 bronze */
const SKX={thr:"Contests bother his threes less. Plays run for him, and defenders have to stay attached.",mid:"Contests bother his pull-ups less.",fin:"Finishes through contact at the rim.",dnk:"Goes up for lobs and dunks over people more often.",drb:"His moves freeze defenders more, and he is harder to strip.",pas:"Passes get there faster and are harder to pick off. Teammates shoot better right off his pass.",reb:"Reaches rebounds other players can't.",pdf:"His contests hurt jump shots more, and moves fool him less.",idf:"His contests hurt shots at the rim more.",stl:"Better odds on every steal try.",blk:"Better odds on every block.",spd:"Turbo lasts longer."};
function arcSk(q,k){if(!q.sk9){q.sk9={};try{skillsOf(q.p).forEach(b=>q.sk9[b.k]=3-b.t);}catch(e){}}return q.sk9[k]||0;}
/* how much a contest hurts: who is contesting, and who is shooting */
function arcCF(q,kind,con){const u=clamp((4.5-con)/4.5,0,1);if(!u)return 1;const D=arcNearest(q,1-q.team),rim=kind==="lay"||kind==="dunk",r=D?(rim?D.r.idf:D.r.pdf):68,s=D?arcSk(D,rim?"idf":"pdf"):0,o=arcSk(q,kind==="three"?"thr":kind==="mid"?"mid":"fin");return 1-u*clamp(.35*(1+(r-68)/85)+s*.02-o*.03,.16,.55);}
/* what this shot is worth to this player, in points */
function arcEP(q,x,y,con,rimmed){const rim=rimOf(q.team),d=Math.hypot(rim-x,25-y),r=q.r,Q=.72+.38*.62;let b,rat,k;if(rimmed||d<5.5){k="lay";b=d<7||rimmed?.55:.46;rat=Math.max(r.fin,r.dnk-6);if(r.dnk>=66&&con>3)b=.68;}else if(d<=21.5){k="mid";b=.43+Math.max(0,9-d)*.022;rat=r.mid;}else{k="three";b=.35;rat=r.thr;if(d>25)b*=clamp(1-(d-25)*.09,.15,1);}const u=clamp((4.5-con)/4.5,0,1),cf=1-u*clamp(.35-arcSk(q,k==="three"?"thr":k==="mid"?"mid":"fin")*.03,.2,.4);return b*1.12*(.42+rat/100*.92)*cf*Q*(k==="three"?3:2)*(q.hot>=3?1.1:1);}
/* what kind of player he is, read from his ratings */
function arcRole(q){if(q.role9)return q.role9;const r=q.r,big=q.i>=3||(q.p.ht||78)>=81,L=[["Floor general",r.pas*1.04+(q.i<2?5:-8)],["Sharpshooter",r.thr*1.06+(q.i<3?2:0)],["Slasher",(r.fin+r.spd+r.dnk)/3*1.06+(big?-7:2)],["Shot creator",(r.drb+r.mid+r.fin)/3*1.05+(big?-8:1)],["Post scorer",big?(r.fin*1.2+r.mid*.3+r.idf*.1)/1.6*1.03+2:0],["Rim runner",big?(r.dnk*1.3+r.spd*.5)/1.8*1.06:0],["Stretch big",big&&r.thr>=66?r.thr*1.12:0],["Lockdown defender",(r.pdf*1.3+r.stl*.3)/1.6*.99],["Rim protector",big?(r.blk+r.idf)/2*.99+1:0]];return q.role9=L.sort((a,b)=>b[1]-a[1])[0][0];}
/* ---- systems: your coaching philosophy, on the floor */
const OSYS={auto:["Coach's style","Uses your coaching philosophy and this game's plan."],mot:["Motion","Constant cutting and passing. Best with good passers."],spc:["Five out","Everybody behind the arc, open lane, hunt threes."],run:["Run","Push it on every stop and shoot early."],post:["Inside-out","Feed the block first, then kick out to shooters."],slow:["Grind","Work the clock for one good shot."]};
const OAUTO={on:["Coach calls sets","A set starts each trip when there's no fast break. You can always go your own way."],off:["Only when I call","Teammates stay in motion until you call something."]};
const OMAP={"Motion":"mot","Pace and space":"spc","Run and gun":"run","Post-centric":"post","Grind it out":"slow"},OGP={"Push the pace":"run","Milk the clock":"slow","Feed the post":"post","Hunt threes":"spc"};
function arcSys(t){const A=ARC;if(t===0){const v=UI.osys||"auto";if(v!=="auto")return v;const gp=S.gp&&S.gp.gid===(A.g&&A.g.id)?S.gp:null;if(gp&&OGP[gp.off])return OGP[gp.off];}return OMAP[styleOf(t?A.o:A.u).off]||"mot";}
const OPACE={mot:1,spc:.95,run:.55,post:1.05,slow:1.5};
function arcBrk(t){return {run:7,slow:3.2}[arcSys(t)]||5;}
/* ---- the plays. x: feet from the far baseline side (rim is 88.75), v: feet from the middle, + is the strong side */
const PLAYS={
 horns:{n:"Horns",d:"Both bigs at the elbows. One screens and rolls, the other pops for a jumper.",ph:[
  {m:{h:[63.5,0,.7],d:[74.5,-7.5],e:[74.5,7.5],a:[87.5,22.3],c:[87.5,-22.3]},w:"de",to:2.4,cue:"Horns. Bigs at the elbows."},
  {pr:"e",m:{d:[67,-11,.8]},rd:"dac",to:6,cue:"{e} screens and rolls. {d} pops."}]},
 stagger:{n:"Double",d:"Your best shooter runs off two screens for a three.",ph:[
  {m:{h:[65,-5,.6],a:[87.5,-7],d:[81.5,7,.95,"s"],e:[75.5,13,.95,"s"],c:[84,-21.5]},w:"ade",to:2.8,cue:"Double. {a} is the shooter."},
  {m:{h:[65,2,.4],a:[[83.6,9.5,1.25],[77.5,16,1.25],[70.5,18.2,1.15]],d:[81.5,7,.6,"s"],e:[75.5,13,.6,"s"]},w:"a",to:2.6,rd:"a",cue:"{a} is coming off the screens!"},
  {m:{a:[70,18.5,.5],e:[86,4,1.15],d:[79,-7,.8]},rd:"ae",to:1.8}]},
 flex:{n:"Flex",d:"A baseline screen frees a cutter for a layup, then a down screen frees the screener.",ph:[
  {m:{h:[66,-8,.6],c:[87,21.5],e:[86,9.5,.95,"s"],d:[74,7],a:[70,18.5]},w:"ced",to:2.6,cue:"Flex. {c} cuts along the baseline."},
  {m:{c:[[89.3,11,1.2],[87,-1.5,1.25]],e:[86,9.5,.6,"s"]},w:"c",to:2,rd:"c",cue:"{c} is cutting!"},
  {m:{c:[87.5,-21,.85],d:[82.5,9.5,1,"s"],e:[86.5,7,.4]},w:"d",to:1.2,rd:"c"},
  {m:{e:[[77,9,1.15],[68.5,8,1.15]],d:[82.5,9.5,.6,"s"]},rd:"ed",to:2.2,cue:"{e} pops off the down screen."}]},
 post:{n:"Post up",d:"Clear a side and throw it to your best inside scorer on the block.",ph:[
  {m:{h:[70,14,.8],e:[84,8.5,1],a:[87,-22],c:[66,-11],d:[75,-6]},w:"e",to:2.6,cue:"Post up. Get it to {e} on the block."},
  {m:{h:[70,16,.4],e:[83.6,8,.4]},rd:"e",to:3,post:"e",cue:"{e} is sealing. Feed him!"}]},
 iso:{n:"Clear out",d:"Your best scorer gets a side to himself.",ph:[
  {m:{h:[65,-3,.7],a:[67.5,11,1.05],c:[87.5,-22.3],d:[68,-15],e:[89,-11.5]},w:"cde",to:2.2,cue:"Clear out for {a}.",rd:"a",hs:1},
  {m:{h:[66,-7,.6],a:[67.5,11,.9],c:[87.5,-22.3,.4],e:[89,-11.5,.4],d:[69,-17,.4]},rd:"a",to:5,hold:1}]},
 loop:{n:"Loop",d:"Your star curls over two elbow screens to the far wing, then a big brings him a ball screen.",ph:[
  {m:{h:[64,-2,.6],a:[70,-18.5],d:[74.5,-6.5,.95,"s"],e:[74.5,6.5,.95,"s"],c:[87.5,-22]},w:"ade",to:2.6,cue:"Loop. {a} goes over the top."},
  {m:{h:[64,2,.4],a:[[71.6,-8,1.2],[71.6,8,1.2],[69.5,18,1.1]],d:[74.5,-6.5,.6,"s"],e:[74.5,6.5,.6,"s"]},w:"a",to:2.8,rd:"a",cue:"{a} is coming across!"},
  {m:{a:[69,18,.5],d:[87,-8,.9],e:[78,8,.6]},rd:"a",to:1.4,ba:"e"}]},
 back:{n:"Backdoor",d:"Bring the big to the elbow, then cut behind an overplaying defense.",ph:[
  {m:{h:[65,-8,.6],a:[68,17],e:[74.5,7,1.05],d:[89,-11.5],c:[70,-19.5]},w:"ae",to:2.5,rd:"e",hb:1,cue:"Backdoor. Hit {e} at the elbow."},
  {m:{e:[74.5,7,.4],a:[66,18.5,.7]},rd:"e",to:1.6,hb:1},
  {m:{a:[[72,16,1],[80,10,1.3],[87,3,1.35]],h:[68,-12,.7]},rd:"a",to:2.2,hold:1,cue:"{a} is going backdoor!"}]},
 elev:{n:"Elevator",d:"Your shooter runs between two bigs, who close the doors behind him.",ph:[
  {m:{h:[65,-9,.6],a:[86.5,4],d:[75.5,.6,.95],e:[75.5,8,.95],c:[87.5,-22]},w:"ade",to:2.6,cue:"Elevator. {a} comes up the middle."},
  {m:{a:[[76,4.3,1.3],[66.3,9.5,1.25]],d:[75.5,.9,.6],e:[75.5,7.7,.6]},w:"a",to:2,cue:"{a} is coming!",shut:"a"},
  {m:{a:[66.3,9.5,1.15],d:[75.2,3.2,1.1,"s"],e:[75.2,5.6,1.1,"s"]},rd:"a",to:1.8,door:1},
  {m:{d:[86.5,-4,1.1],e:[70,12,.9]},rd:"da",to:1.4}]},
 lob:{n:"Back screen",d:"A big blindsides the defender and your leaper goes up for the lob.",ph:[
  {m:{h:[65,-6,.6],a:[70,14],d:[76,12.5,1,"s"],e:[88.5,-11.5],c:[87,-22]},w:"ad",to:2.5,cue:"Back screen for {a}. Look up top."},
  {m:{a:[[76,16,1.15],[85,8,1.36],[88,3,1.36]],d:[76,12.5,.6,"s"]},rd:"a",lob:1,to:1.9,cue:"{a} is going up!"},
  {m:{d:[67.5,10,1],a:[88.5,11,.7]},rd:"d",to:1.6}]},
 over:{n:"Overload",d:"Zone buster. Put four on one side and throw it over the top.",ph:[
  {m:{h:[66,7,.6],a:[70.5,18.5],c:[87.5,22.3],d:[75,1.5],e:[88.5,-10]},w:"acd",to:2.4,cue:"Overload one side of the zone."},
  {m:{h:[66,5,.4],e:[88.8,10,.85],d:[75.5,3,.4],c:[87.5,22.3,.5],a:[70,18,.5]},rd:"adce",to:2.4,hold:1},
  {m:{c:[[90.5,6,1.1],[87.5,-22,1.1]],e:[87,8,.4],d:[74.5,-3,.6]},rd:"cdae",to:3,hold:1,cue:"{c} runs the baseline to the other corner."}]},
 pnr:{n:"High screen",d:"Four shooters spread out, one big comes up to screen.",ph:[
  {m:{h:[64,0,.6],a:[70,18.5],c:[87.5,-22.3],d:[87.5,22.3],e:[72,-4]},w:"e",to:2.2,cue:"Spread it out. {e} brings the screen."},
  {pr:"e",m:{},rd:"acd",to:6}]}};
const PLORD=["horns","stagger","flex","post","iso","loop","back","elev","lob","over","pnr"];
/* who does what: by skill, not by position */
function arcCast(t,h,k){const M=ARC.P.filter(q=>q.team===t&&q!==h),R={h},top=(L,f)=>L.slice().sort((a,b)=>f(b)-f(a))[0],take=q=>{M.splice(M.indexOf(q),1);return q;},big=q=>(q.i>=3?14:0)+((q.p.ht||78)-78)*1.2,sc=q=>Math.max(q.r.thr*1.02,q.r.mid,q.r.fin)+(q.r.thr+q.r.mid+q.r.fin)/6;
 const shooter=q=>q.r.thr-(q.i===4?6:0);
 if(k==="stagger"||k==="elev")R.a=take(top(M,shooter));else if(k==="iso"||k==="loop")R.a=take(top(M.filter(q=>q.i<4),q=>sc(q)+q.r.drb*.25));else if(k==="lob")R.a=take(top(M.filter(q=>q.i<4),q=>q.r.dnk+q.r.spd*.3));else if(k==="back")R.a=take(top(M.filter(q=>q.i<4),q=>q.r.spd+q.r.fin));
 if(k==="post")R.e=take(top(M,q=>q.r.fin*1.1+q.r.mid*.3+big(q)));else if(k==="back")R.e=take(top(M,q=>q.r.pas+big(q)));else if(k==="pnr"||k==="horns")R.e=take(top(M,q=>big(q)*1.2+Math.max(q.r.dnk,q.r.thr)*.6));else R.e=take(top(M,q=>big(q)+q.r.idf*.2));
 R.d=take(top(M,q=>k==="horns"?big(q)+q.r.thr*.35:big(q)+(k==="pnr"||k==="over"?q.r.mid*.2:0)));if(!R.a)R.a=take(top(M,shooter));R.c=M[0];return R;}
/* how well a play fits these five against this defense */
function arcFit(t,k,h){const A=ARC,R=arcCast(t,h,k),z=arcIsZone(A.d[1-t].set),D=A.d[1-t].set,sy=arcSys(t),r=q=>q.r;let v=({horns:()=>(r(h).drb+Math.max(r(R.e).dnk,r(R.e).fin)+r(R.d).mid)/3,stagger:()=>r(R.a).thr*1.06-2,flex:()=>(r(R.c).fin+r(R.e).mid+r(h).pas)/3+1,post:()=>r(R.e).fin*.98-3+((R.e.p.ht||80)-81)*.8,iso:()=>(()=>{const a=Math.max(...["fin","mid","thr"].map(n=>r(R.a)[n]))*.6+r(R.a).drb*.4;return a+1;})(),loop:()=>Math.max(r(R.a).thr,r(R.a).mid)*.7+r(R.a).drb*.3+1,back:()=>(r(R.e).pas+r(R.a).fin+r(R.a).spd)/3,elev:()=>r(R.a).thr*1.05-3,lob:()=>r(R.a).dnk*.75+r(h).pas*.27-3,over:()=>z?(r(R.a).thr+r(R.c).thr+r(R.d).mid)/3+clamp((A.P.filter(q=>q.team===t).reduce((x,q)=>x+q.r.thr,0)/5-60)*1.6,-8,18):20,pnr:()=>(r(h).drb+r(h).fin+Math.max(r(R.e).dnk,r(R.e).thr))/3+3})[k]();
 if(z&&k!=="over")v-=k==="stagger"||k==="elev"?6:k==="pnr"||k==="lob"?8:16;if(k==="back")v+=D==="deny"?14:-9;if(D==="deny"&&k==="lob")v+=6;if(D==="pack"&&(k==="stagger"||k==="elev"))v+=6;if(D==="pack"&&k==="post")v-=6;if(A.d[1-t].dbl==="star"&&(k==="iso"||k==="loop"))v-=9;
 v+=({spc:{stagger:5,elev:4,pnr:5,iso:1,post:-7},post:{post:11,flex:3,horns:3,iso:-3},mot:{flex:6,back:4,stagger:2,iso:-7},run:{pnr:5,horns:2,flex:-5},slow:{flex:4,post:4,loop:3,horns:2}}[sy]||{})[k]||0;
 const st=A.ps&&A.ps[t][k];if(st&&st.n)v+=clamp((st.p/st.n-1)*9,-9,9)*Math.min(1,st.n/3);const df=A.score[t]-A.score[1-t],late=A.per>=2&&A.clock<45;if(late&&df<=-3&&(k==="stagger"||k==="elev"))v+=12;if(late&&Math.abs(df)<=2&&(k==="iso"||k==="loop"||k==="pnr"))v+=8;return v;}
function arcBest(t,h,n){return PLORD.map(k=>[k,arcFit(t,k,h)]).sort((a,b)=>b[1]-a[1]).slice(0,n||PLORD.length);}
/* ---- running a play */
function arcRun(k,quiet){const A=ARC,h=A.ball.h;if(!h||A.state!=="live"||A.off!==h.team){return false;}const t=h.team;arcPlEnd();if(A.pr)arcPrEnd();A.P.forEach(q=>{if(q.team===t){q.cut=null;q.scr=null;}});const R=arcCast(t,h,k),a=R.a,ay=(k==="post"||k==="flex"||k==="horns"?R.e:a).y-25,sg=k==="stagger"||k==="loop"?(ay>0?-1:1):Math.abs(ay)>3?Math.sign(ay):R0sg();A.pl={k,t,R,sg,ph:-1,pt:0,T:{},w:{},t0:A.clk9||0,rd:0};A.brk=0;A.cutT=3;A.lp={k,t,at:A.clk9||0,n:0};if(!A.ps)A.ps=[{},{}];const z=A.ps[t][k]||(A.ps[t][k]={n:0,p:0,m:0});A.lp.z=z;arcPhase(0,quiet);return true;}
function R0sg(){return R()<.5?-1:1;}
function arcNm(s){const p=ARC.pl;return s.replace(/\{(\w)\}/g,(m,c)=>arcName(p.R[c]));}
function arcPhase(n,quiet){const A=ARC,p=A.pl,P=PLAYS[p.k].ph[n];if(!P){arcPlEnd();return;}p.ph=n;p.pt=0;for(const c in P.m){p.T[c]=P.m[c];p.w[c]=0;}if(P.pr){const s=p.R[P.pr];if(A.ball.h&&A.ball.h!==s){A.P.forEach(q=>{if(q.team===p.t)q.scr=null;});A.sc9=s;arcCallScreen(A.ball.h,{x:0,y:p.sg*.9,m:1},1);A.sc9=null;p.pr=1;}}if(P.cue&&p.t===0)arcSay(arcNm(P.cue));}
function arcPlEnd(){const A=ARC,p=A.pl;if(!p)return;A.P.forEach(q=>{if(q.team===p.t&&(!A.pr||A.pr.s!==q)){q.scr=null;if(q.i!==undefined)q.th=arcTh(p.t,q.x,q.y);}});if(A.lp)A.lp.at=A.clk9||0;A.pl=null;A.plT=p.t?2.2+R()*1.6:99;}
function arcPlSpot(p,c,w){const T=p.T[c];if(!T)return null;const m=Array.isArray(T[0])?T[Math.min(w===undefined?p.w[c]||0:w,T.length-1)]:T;return [mir(p.t,m[0]),25+p.sg*m[1],m[2]||.95,m[3]];}
function arcPlRole(q){const p=ARC.pl;if(!p||p.t!==q.team)return null;for(const c in p.R)if(p.R[c]===q)return c;return null;}
function arcPlTick(dt){const A=ARC,b=A.ball,off=A.off;if(A.po9!==off||A.state==="inbound"){A.po9=off;A.pl&&arcPlEnd();A.plT=undefined;A.crT=0;}
 const h=b.h,p=A.pl;if(!p){arcPlAuto(dt);return;}if(A.state!=="live"||b.shot||b.free||p.t!==off||A.shot<2.5){arcPlEnd();return;}
 p.pt+=dt;const P=PLAYS[p.k].ph[p.ph];
 /* screens connect: the defender chasing a cutter runs into the big */
 for(const c in p.R){const q=p.R[c];if(q===h||q.scr||Math.hypot(q.vx,q.vy)<7)continue;const D=A.P.find(z=>z.team!==p.t&&A.P[z.man]===q);if(!D||(D.scd||0)>A.clk9||arcIsZone(A.d[1-p.t].set)&&arcD2(D,q)>7)continue;for(const e in p.R){const S0=p.R[e];if(S0.scr&&S0.scr.ph==="set"&&arcD2(S0,q)<4.6&&arcD2(D,S0)<6.2){D.scd=A.clk9+1.3;D.stuck=clamp(.58+(S0.r.idf-D.r.pdf)/150+((S0.p.ht||80)-(D.p.ht||76))*.02,.34,1.05);D.lag=Math.max(D.lag||0,D.stuck+.12);hpBump(D,S0,(S0.x-D.x)/(arcD2(D,S0)||1),(S0.y-D.y)/(arcD2(D,S0)||1));if(p.t===0&&D.stuck>.8)arcSay(`${arcName(S0)} levels ${arcName(D)} with the screen!`);break;}}}
 /* cutting behind a defender who is overplaying */
 if(p.k==="back"&&p.ph===2&&!p.bc){p.bc=1;const a=p.R.a,D=A.P.find(z=>z.team!==p.t&&A.P[z.man]===a);if(D&&arcD2(D,a)<8){const over=A.d[1-p.t].set==="deny";if(over||R()<.5-(D.r.pdf-68)/160)D.lag=over?.85:.5;arcSfx("squeak");}}
 /* the ball moved: follow it if that is part of the play */
 const ho=h||b.pass&&b.pass.to;if(ho!==p.R.h&&!(p.holder===ho)){const c=arcPlRole(ho);p.holder=ho;if(h||b.pass){if(p.k==="back"&&c==="e"&&p.ph<2){arcPhase(2);return;}if(p.k==="iso"&&c==="a"){p.ph=1;p.pt=0;p.T.h=[66,-7,.7];p.T.c=[87.5,-22.3,.5];p.got=1;return;}if(p.k==="post"&&c==="e"){p.got=1;p.pt=0;p.T.h=[66,3,.7];return;}if(p.k==="loop"&&c==="a"){arcPlEnd();if(h){A.sc9=p.R.e;arcCallScreen(h,null,1);A.sc9=null;}else A.nxS={h:ho,s:p.R.e,t:1.2};return;}if(p.k!=="over"){arcPlEnd();return;}p.R9=1;}}
 if(P.shut&&(p.w.a||0)>=1&&mir(p.t,p.R.a.x)<74.8){arcPhase(p.ph+1);return;}if(P.door&&!p.dr){p.dr=1;const a=p.R.a,D=A.P.find(z=>z.team!==p.t&&A.P[z.man]===a);if(D&&arcD2(D,a)<9&&mir(p.t,D.x)>71){D.stuck=clamp(.75+(p.R.e.r.idf-D.r.pdf)/150,.45,1.1);D.lag=D.stuck+.15;if(p.t===0)arcSay("The doors close!");}}
 if(P.pr){if(!A.pr&&p.pt>.3)arcPlEnd();return;}
 for(const c in p.T)if(c!=="h"||p.R.h!==ho){const T=p.T[c],q=p.R[c];if(Array.isArray(T[0])&&(p.w[c]||0)<T.length-1){const s=arcPlSpot(p,c);if(Math.hypot(q.x-s[0],q.y-s[1])<2.6)p.w[c]=(p.w[c]||0)+1;}}
 const there=c=>{const T=p.T[c],q=p.R[c];if(!T||q===ho)return true;const s=arcPlSpot(p,c);return (!Array.isArray(T[0])||p.w[c]>=T.length-1)&&Math.hypot(q.x-s[0],q.y-s[1])<2.7;};
 const to=(p.got?p.k==="iso"?5.5:3.2:P.to);if(p.pt>to||p.pt>.45&&P.w&&!P.hold&&!(p.got)&&[...P.w].every(there)){if(p.got)arcPlEnd();else arcPhase(p.ph+1);}}
/* teammates and computer players in a set */
function arcPlMove(q,spd){const A=ARC,p=A.pl;if(!p||p.t!==q.team||A.state!=="live")return false;const c=arcPlRole(q);if(!c||A.pr&&(A.pr.s===q||A.pr.h===q))return false;const s=arcPlSpot(p,c);if(!s)return false;let [x,y,v,act]=s;const d=Math.hypot(q.x-x,q.y-y);
 if(act==="s"){/* lean the screen toward the defender who has to come through */const tg=p.R[p.k==="flex"&&p.ph>=2?"e":p.k==="flex"?"c":"a"],D=tg&&A.P.find(z=>z.team!==q.team&&A.P[z.man]===tg);if(D){const e=Math.hypot(D.x-x,D.y-y);if(e<8){const k=.42;x+=(D.x-x)*k;y+=(D.y-y)*k;}}if(Math.hypot(q.x-x,q.y-y)<1.7||q.scr&&d<3.6){if(!q.scr)q.scr={ph:"set",t:9};arcSteer(q,0,0);return true;}}q.scr=null;
 arcMove(q,x,y,spd*(d>12?Math.max(v,1.05):v));return true;}
/* the coach picks something that fits */
function arcPlAuto(dt){const A=ARC,b=A.ball,h=b.h;if(A.nxS){A.nxS.t-=dt;if(h===A.nxS.h&&A.state==="live"){A.sc9=A.nxS.s;arcCallScreen(h,null,1);A.sc9=null;A.nxS=null;}else if(A.nxS.t<=0)A.nxS=null;}
 if(!h||A.state!=="live"||!A.crossed||A.brk>0||A.pr){return;}const t=h.team;if(t===0&&(UI.oauto==="off"))return;if(t===0&&(A.aDown||h.post))return;const d=Math.hypot(h.x-rimOf(t),h.y-25);if(A.plT===undefined)A.plT=t?(arcSys(1)==="slow"?2.4:.35)+R()*.7:.75;A.plT-=dt;if(A.plT>0||d<17||A.shot<9||h.i>2&&h.r.drb<62)return;
 const L=arcBest(t,h,4),w=L.map(([k,v],i)=>Math.exp((v-L[0][1])/4)*(A.lp&&A.lp.t===t&&A.lp.k===k?.22:1));let s=R()*w.reduce((a,c)=>a+c,0),i=0;while(i<w.length-1&&(s-=w[i])>0)i++;arcRun(L[i][0]);}
function arcPlLog(q,s){const L=ARC.lp,A=ARC;if(!L||L.t!==q.team||L.n||(A.clk9||0)-L.at>5&&!A.pl)return;L.n=1;L.z.n++;if(s.made){L.z.p+=s.pts;L.z.m++;}}
/* defenders close out while the pass is in the air, and the weak side drops to the rim on a drive */
function arcRotate(q,spd){const A=ARC,b=A.ball,ps=b.pass,h=b.h;if(!A.crossed||A.state!=="live"||arcPressing(q.team))return false;const rim=rimOf(1-q.team);
 if(ps&&!ps.lob){const m=ps.to;if(A.P[q.man]===m&&!arcIsZone(A.d[q.team].set)||arcIsZone(A.d[q.team].set)&&arcNearest(m,q.team)===q){const L=Math.hypot(rim-m.x,25-m.y)||1;arcMove(q,m.x+(rim-m.x)/L*2.6,m.y+(25-m.y)/L*2.6,spd*(1.02+q.r.pdf/700));return true;}return false;}
 if(!h||A.pr)return false;const L=Math.hypot(rim-h.x,25-h.y)||1,to=((rim-h.x)*h.vx+(25-h.y)*h.vy)/L;if(!(to>8&&L<23&&L>5))return false;const on=A.P.find(z=>z.team===q.team&&A.P[z.man]===h);if(q===on)return false;const od=on?arcD2(on,h):9;if(od<2.9&&on&&Math.hypot(on.x-rim,on.y-25)<L)return false;
 const c=A.P.filter(z=>z.team===q.team&&z!==on).map(z=>{const m=A.P[z.man];return [z,Math.hypot(z.x-rim,z.y-25)+(m&&Math.hypot(m.x-rim,m.y-25)>19&&m.r.thr>72?5:0)-z.r.idf*.05];}).sort((a,b)=>a[1]-b[1]);if(c[0][0]!==q)return false;arcMove(q,rim+(h.x-rim)/L*Math.min(L-2.4,5.5),25+(h.y-25)/L*Math.min(L-2.4,5.5),spd*1.14);if(q.z<=0&&arcD2(q,h)<4&&h.z>.2&&R()<(ARC.dt||.016)*8)q.vz=13;return true;}
/* ---- the brain: what is the best thing to do with the ball right now */
function arcLaneRisk(a,b,pas,tm){let r=0;const dx=b.x-a.x,dy=b.y-a.y,L=dx*dx+dy*dy||1,D=Math.sqrt(L),on=arcNearest(a,1-tm);for(const z of ARC.P)if(z.team!==tm){const u=clamp(((z.x-a.x)*dx+(z.y-a.y)*dy)/L,0,1);if(u<.12)continue;const e=Math.hypot(z.x-a.x-dx*u,z.y-a.y-dy*u);if(u>.93&&e>1.6)continue;r=Math.max(r,clamp((3.4-e)/2.6,0,1)*(z.r.stl/72)*(z===on&&u<.4?.35:1));}return clamp(r*(1.35-pas/125)*.72+Math.max(0,D-30)*.02,0,1);}
function arcRead(h,q){const A=ARC,D9=arcNearest(q,1-h.team),con=D9?arcD2(D9,q):9,/* where the defender will be when the shot goes up */late=!D9||D9.stuck>0||D9.lag>0,ce=con-(late?.4:clamp(arcD2(h,q)/48*8+1.3,1.6,4.4)*(.8+(D9.r.pdf+D9.r.spd)/700)),rim=rimOf(h.team),d=Math.hypot(q.x-rim,q.y-25),toRim=((rim-q.x)*q.vx+(25-q.y)*q.vy)/(d||1),cut=toRim>7&&d<17;let e=arcEP(q,q.x,q.y,Math.max(0,d>12?ce:con-.7),d<5||cut&&con>2.6);if(d>27)e=.7;else if(d>21.5&&q.r.thr<60)e-=.12;const post=q.i>=3&&d<11&&d>4&&(q.r.fin>=70)?.10+(q.r.fin-70)*.008:0,r=arcLaneRisk(h,q,h.r.pas,h.team);return {q,con,ce,d,cut,e:Math.max(e,.72)+post,r,v:(Math.max(e,.72)+post)*(1-r)-r*.75-.04};}
function arcLane(h){const A=ARC,rim=rimOf(h.team),dx=rim-h.x,dy=25-h.y,L=dx*dx+dy*dy||1,D=Math.sqrt(L);let n=0,on=arcNearest(h,1-h.team);for(const z of A.P)if(z.team!==h.team&&z!==on){const u=((z.x-h.x)*dx+(z.y-h.y)*dy)/L;if(u<.08||u>1.08)continue;const e=Math.abs((z.x-h.x)*dy-(z.y-h.y)*dx)/D;n+=clamp((6-e)/4,0,1);}const od=on?arcD2(on,h):9,bh=on?((rim-on.x)**2+(25-on.y)**2)>L*.96:true,adv=on?(h.r.spd+h.r.drb-on.r.spd-on.r.pdf)/150:.3,p=clamp(.50+adv+(od>4.5?.22:0)+(bh||on&&(on.lag>0||on.stuck>0)?.32:0)-n*.17,.05,.95);return {p,n,v:p*arcEP(h,rim-dirOf(h.team)*3,25,2.6+(n<.5?1.4:0),true)+(1-p)*.5};}
function arcJump(h){const A=ARC;A.cpuShoot=formOf(h).rt+.02;h.csJ=0;A.cpuT=.6;h.dv9=0;}
function arcCpuPost(h,dt,rim,d,con){const A=ARC;h.ps9=.2;h.post=true;h.pT=(h.pT||0)+dt;const D=arcNearest(h,0),two=A.P.filter(z=>z.team===0&&arcD2(z,h)<5.2).length>1;if(two&&h.pT>.45-h.r.pas/400){let b=null;A.P.forEach(q=>{if(q.team===1&&q!==h){const r=arcRead(h,q);if(!b||r.v>b.v)b=r;}});if(b&&b.v>.8){h.pT=0;h.post=false;h.ps9=0;arcPassTo(h,b.q);return true;}}
 if(d<3.9||d<5.6&&con>2.4){h.pT=0;h.ps9=0;arcShoot(h,.34+R()*.4,false,true);return true;}if(h.pT>1.1+R()*.9||A.shot<3){h.pT=0;if(d<8&&h.r.fin>=h.r.mid-4)arcShoot(h,.34+R()*.4,false,true);else arcJump(h);return true;}
 const L=d||1;arcMove(h,h.x+(rim-h.x)/L*4,h.y+(25-h.y)/L*4,arcSpd(h)*(D&&h.r.fin+((h.p.ht||80)-(D.p.ht||80))*3>D.r.idf?.42:.26));return true;}
function arcCpuOffense(dt){const A=ARC,b=A.ball,h=b.h;if(!h||h.team!==1||A.state!=="live"){A.cpuShoot=0;return;}
 if(A.cpuShoot>0){A.cpuShoot-=dt*(A.gl&&A.gl.hp?1.18:1);arcSteer(h,0,0);if(!h.csJ&&A.cpuShoot<formOf(h).lead&&h.z<=0){h.csJ=1;h.vz=Math.max(4.5,10.3+h.r.dnk/50+formOf(h).jump);}if(A.cpuShoot<=0){A.cpuShoot=0;arcShoot(h,.28+h.r.mid/500+R()*.5);}return;}
 if(h.mvT>0)return;const rim=rimOf(1),d=Math.hypot(h.x-rim,h.y-25),con=arcContest(h),sp=arcSpd(h),sy=arcSys(1),p=A.pl,P=p&&PLAYS[p.k].ph[p.ph];
 if(A.hb9!==h){A.hb9=h;A.hT=0;A.br9=.14+R()*.20;h.dv9=0;h.pT=0;}A.hT+=dt;
 if(arcPnrCpu(h,dt))return;
 /* bring it up */
 if(!A.crossed){let y=25+(h.y-25)*.8;if(con<5){const D=arcNearest(h,0);y=clamp(h.y+(h.y>=D.y?1:-1)*8,6,44);}const tr=A.P.filter(z=>z.team===0&&arcD2(z,h)<4.6).length>1;A.trT=tr?(A.trT||0)+dt:0;if(A.trT>.8-h.r.pas/170){A.trT=-.3;arcPassFrom(h,null);return;}arcMove(h,h.x+(rim-h.x)*.4,y,sp*(A.brk>0||arcPressing(0)?1.2:sy==="slow"?.72:.88));if(con<3.2&&R()<dt*(.4+h.r.drb/140))arcDrib(h,dirOf(1),(R()-.5)*2.4);return;}
 if(h.i>=3&&d<13.5&&d>2.8&&A.brk<=0&&(h.r.fin>=64||p&&p.k==="post"&&p.R.e===h)&&(h.ps9>0||A.hT<.5||p&&p.k==="post")){if(arcCpuPost(h,dt,rim,d,con))return;}h.ps9=0;
 /* finish or pull up out of a drive */
 A.br9-=dt;const lanes=arcLane(h),fast=A.brk>0;if(d<8.2&&(h.dv9>0||fast||d<4.6)){if(con>2.2||d<4.4||lanes.n<.6){if(!(R()<dt*2&&con<1.6)){arcShoot(h,.66+R()*.3,false,true);return;}}}
 if(A.br9<=0){A.br9=.20+R()*.16+Math.max(0,75-h.r.pas)*.002;const clk=A.shot,late=clk<6,urg=clamp((29-clk)/22,0,1);
  /* patience by system, looser as the clock runs */
  const T=(({mot:1.40,spc:1.36,run:1.21,post:1.40,slow:1.47})[sy]||1.5)-urg*.52-(late?.2:0)-(fast?.28:0),sNow=d<25.6&&d>5.5?arcEP(h,h.x,h.y,con,false)+(d>21.5?(h.r.thr-68)*.006:(h.r.mid-74)*.006-.08)+(b.pass?0:h.asT>0?.05:0):d<=5.5?arcEP(h,h.x,h.y,con,true):0,dv=lanes.v+((h.r.fin+h.r.dnk)/2-68)*.004-(late?0:.04)-(h.i>=3?(66-Math.min(66,h.r.drb))*.012:0);
  let bp=null;A.P.forEach(q=>{if(q.team===1&&q!==h&&!(q===A.lf9&&A.hT<1.1)){const r=arcRead(h,q);r.v+=(R()+R()-1)*clamp(.42-h.r.pas/290,.06,.3);if(q===arcStar(1)&&r.con>3.4)r.v+=.06;if(!bp||r.v>bp.v)bp=r;}});
  const rush=con<2.4&&A.hT>.8?.05:0,busy=p&&!p.got&&!late&&(p.R.h===h);
  if(clk<2.6&&d<30){d<7?arcShoot(h,.6+R()*.3,false,true):arcJump(h);return;}
  /* a play is on: look for its reads first */
  if(busy){const rd=P&&P.rd?[...P.rd]:[];for(const c of rd){const q=p.R[c];if(!q||q===h)continue;if(P.lob){const o=arcOop(h,q);if(o&&o.open&&R()<.35+h.r.pas/180){A.oopTo={to:q,o};arcPassTo(h,q);return;}}const r=arcRead(h,q),need=P.hb||P.post===c||P.hs?.62:T-.10;if((P.hb||P.post===c||P.hs?r.con>1.9&&r.r<.42:r.v>need)&&p.pt>.12){A.lf9=h;A.pk=P.post===c?"b":null;arcPassTo(h,q);A.pk=null;return;}}if(sNow>T+.06&&con>4&&A.hT>.4){arcJump(h);return;}}
  else{
   if(sNow>=T&&sNow>=(bp?bp.v:0)-.05&&!(h.dv9>0&&d<13&&dv>sNow)){arcJump(h);return;}
   if((A.oopCd||0)<=0&&bp){const c=arcOopBest(h,null);if(c&&c.o.open&&R()<.2+h.r.pas/300){A.oopCd=26;A.oopTo=c;arcPassTo(h,c.to);return;}}
   if(h.dv9>0){if(bp&&bp.v>Math.max(sNow,lanes.n>.8?.86:dv)+.06){A.lf9=h;h.dv9=0;arcPassTo(h,bp.q);return;}}
   else if(bp&&A.hT>.35&&bp.v>Math.max(sNow,dv,T-.16)+rush*-1){A.lf9=h;arcPassTo(h,bp.q);return;}
   else if(dv>T-.10&&d>7||late&&dv>.7&&d>7||fast&&lanes.n<1.1){h.dv9=1.5;if(!fast&&con<5.4&&R()<.18+h.r.drb/170){const L=d||1,s=R()<.5?1:-1,f=[(rim-h.x)/L,(25-h.y)/L];arcDrib(h,f[0]*.6-f[1]*s,f[1]*.6+f[0]*s,R()<(h.r.drb-60)/160?"spin":undefined);if(A.ball.h!==h)return;}}
   else if(bp&&A.hT>1.0+OPACE[sy]*.7&&bp.r<.45&&bp.d>9){A.lf9=h;arcPassTo(h,bp.q);return;}
   else if(con<4.2&&d>16&&d<28&&R()<h.r.drb/900){arcDrib(h,(R()-.5)*2,(R()-.5)*2);if(A.ball.h!==h)return;if(h.r.thr>=70&&h.mvK==="step")A.br9=.4;}
  }}
 if(h.dv9>0){h.dv9-=dt;arcMove(h,rim-dirOf(1)*1.5,25+(h.y>25?1:-1)*Math.min(3,d*.12),sp*(fast?1.28:1.2));return;}
 if(p&&p.R.h===h&&!p.got){const s=arcPlSpot(p,"h");if(s){arcMove(h,s[0],s[1],sp*s[2]);return;}}
 if(fast&&d>9){arcMove(h,rim-dirOf(1)*3,25+(h.y>25?2:-2),sp*1.25);return;}
 /* nothing yet: keep the dribble alive around the arc */
 if(h.pr9===undefined||(h.prT=(h.prT||0)-dt)<=0){h.prT=.9+R()*1.1;h.pr9=clamp(arcTh(1,h.x,h.y)+(R()-.5)*.9,-1.0,1.0);}const q=arcRing(1,h.pr9,d<20&&h.i>=3?Math.max(13,d):25.2);arcMove(h,q[0],q[1],sp*(con<3?.62:.45));}
/* ---- menu, hints and what you see */
const OROWS=()=>[["osys","Offense",OSYS],["oauto","Sets",OAUTO]];
function arcOGet(k){return UI[k]||(k==="osys"?"auto":"on");}
function arcPlSvg(k){const P=PLAYS[k].ph,cur={},X=x=>(94-x)*3.1+2,Y=v=>(25+v)*3.1,c="#ffbd1a";let o="",o2="";const p0=P[0].m;for(const r in p0){const m=p0[r];cur[r]=[m[0],m[1]];}const S0=JSON.parse(JSON.stringify(cur));for(let i=1;i<P.length;i++)for(const r in P[i].m){const M=P[i].m[r],W=Array.isArray(M[0])?M:[M],a=cur[r];let d=`M${Y(a[1])} ${X(a[0])}`,L=0;for(const w of W){d+=`L${Y(w[1])} ${X(w[0])}`;L+=Math.hypot(w[0]-a[0],w[1]-a[1]);}cur[r]=[W[W.length-1][0],W[W.length-1][1]];if(L>4)o+=`<path d="${d}" fill="none" stroke="${r==="h"?"#7fa2dc":c}" stroke-width="2.6" ${r==="h"?'stroke-dasharray="4 4"':""} marker-end="url(#pa)"/>`;}
 if(P.some(q=>q.pr)){const e=cur.e,h=cur.h;o+=`<path d="M${Y(e[1])} ${X(e[0])}L${Y(h[1]+3.5)} ${X(h[0]+2)}L${Y(5)} ${X(86)}" fill="none" stroke="${c}" stroke-width="2.6" marker-end="url(#pa)"/>`;}
 for(const r in S0){const m=S0[r],n={h:1,a:2,c:3,d:4,e:5}[r];o2+=`<circle cx="${Y(m[1])}" cy="${X(m[0])}" r="9" fill="${r==="h"?"#fff":"#1b2b4b"}" stroke="#fff" stroke-width="1.6"/><text x="${Y(m[1])}" y="${X(m[0])+4}" text-anchor="middle" font-size="12" font-weight="800" fill="${r==="h"?"#14181f":"#fff"}">${n}</text>`;}
 return `<svg viewBox="0 0 155 108" aria-hidden="true"><defs><marker id="pa" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="4.4" markerHeight="4.4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="${c}"/></marker></defs><rect x="1" y="1" width="153" height="118" fill="#132342" stroke="#36507f"/><rect x="59" y="2" width="37" height="59" fill="none" stroke="#4a6699"/><path d="M9 2V44A74 74 0 0 0 146 44V2" fill="none" stroke="#4a6699"/><circle cx="77.5" cy="18" r="3" fill="none" stroke="#ff7a3a" stroke-width="2"/>${o}${o2}</svg>`;}
function arcOMenu(m){const A=ARC,R0=OROWS(),h=A.ball.h&&A.ball.h.team===0?A.ball.h:A.P.find(q=>q.team===0&&q.i===0),can=A.state==="live"&&A.off===0&&A.ball.h&&A.crossed,B=arcBest(0,h),top=B.slice(0,3).map(z=>z[0]);if(A.dm.pk===undefined){A.dm.pk=0;A.dm.r=2;}A.dm.L=B.map(z=>z[0]);
 m.innerHTML=`<div class="arc-dm-in arc-om" role="dialog" aria-label="Run your offense"><div class="arc-dm-h"><b>Run your offense</b><button class="btn sm pri" data-x="1">Done</button></div><p class="arc-dm-s">They're in <b>${esc(arcOppD())}</b>. ${can?"Pick a play to run it now. Follow the yellow line, move to the blue ring, and pass when somebody shows OPEN.":"Pick a play and it runs once you're set across half court."}</p><div class="arc-dm-r${A.dm.r===2?" on":""}"><div class="arc-dm-n">Plays, best fit for your five first</div><div class="arc-om-g">${B.map(([k],i)=>{const st=A.ps&&A.ps[0][k],R=arcCast(0,h,k),key={horns:R.e,stagger:R.a,flex:R.c,post:R.e,iso:R.a,loop:R.a,back:R.a,elev:R.a,lob:R.a,over:R.a,pnr:R.e}[k];return `<button data-pl="${k}" class="${A.dm.r===2&&A.dm.pk===i?"on":""}">${arcPlSvg(k)}<span><b>${PLAYS[k].n}</b>${top.includes(k)?'<em>Good fit</em>':""}<small>${PLAYS[k].d}</small><small class="k">For ${esc(arcName(key))}${st&&st.n?` · ${st.m} for ${st.n}, ${st.p} pts`:""}</small></span></button>`;}).join("")}</div></div>
 ${R0.map(([k,n,L],i)=>{const v=arcOGet(k);return `<div class="arc-dm-r${A.dm.r===i?" on":""}"><div class="arc-dm-n">${n}</div><div class="arc-dm-c">${Object.keys(L).map(o=>`<button data-or="${k}" data-k="${o}" class="${o===v?"on":""}" aria-pressed="${o===v}">${L[o][0]}</button>`).join("")}</div><div class="arc-dm-t">${k==="osys"&&v==="auto"?`Right now that means ${OSYS[arcSys(0)][0]}. ${OSYS[arcSys(0)][1]}`:L[v][1]}</div></div>`;}).join("")}
 <div class="arc-dm-r"><div class="arc-dm-n">What your five do best</div><div class="arc-om-p">${A.P.filter(q=>q.team===0).map(q=>`<span>${["PG","SG","SF","PF","C"][q.i]} <b>${esc(arcName(q))}</b> ${arcRole(q)}</span>`).join("")}</div></div>${GP.use?`<p class="arc-dm-s">D-pad to choose, ${gpName("x")} to run it, ${gpName("o")} to close</p>`:""}</div>`;}
function arcCallPlay(k){const A=ARC;arcDMenu(false);if(A.off===0&&A.crossed&&A.ball.h&&A.state==="live"){arcRun(k);}else{A.q9=k;arcSay(`${PLAYS[k].n} is next.`);}}
function arcQuick(){const A=ARC;if(!A||A.paused||A.off!==0||!A.ball.h||A.state!=="live"||!A.crossed){if(A&&A.off===0)arcSay("Get across half court, then call a play.");return;}const L=arcBest(0,A.ball.h,3),i=A.pl?(L.findIndex(z=>z[0]===A.pl.k)+1)%3:0;arcRun(L[i][0]);}
function arcOClick(b){const A=ARC;if(b.dataset.pl){arcCallPlay(b.dataset.pl);return true;}if(b.dataset.or){UI[b.dataset.or]=b.dataset.k;A.dm.r=b.dataset.or==="osys"?0:1;try{localStorage.setItem("hdOff",JSON.stringify([UI.osys,UI.oauto]));}catch(e){}arcDMenu(true);return true;}return false;}
try{const v=JSON.parse(localStorage.getItem("hdOff")||"[]");if(OSYS[v[0]])UI.osys=v[0];if(OAUTO[v[1]])UI.oauto=v[1];}catch(e){}
function arcONav(d){const A=ARC,m=A.dm,L=m.L||PLORD,cols=innerWidth>760?2:1;if(m.r===2){if(d==="l"||d==="r"){m.pk=(m.pk+(d==="r"?1:L.length-1))%L.length;}else{const n=m.pk+(d==="d"?cols:-cols);if(n>=L.length)m.r=0;else if(n>=0)m.pk=n;}}else if(d==="u"||d==="d"){m.r=d==="d"?1:m.r===1?0:2;}else{const [k,,O]=OROWS()[m.r],K=Object.keys(O),i=K.indexOf(arcOGet(k));arcOClick({dataset:{or:k,k:K[(i+(d==="r"?1:K.length-1))%K.length]}});return;}arcDMenu(true);const e=document.querySelector(m.r===2?".arc-om-g .on":".arc-dm-r.on");if(e)e.scrollIntoView({block:"nearest"});}
/* the route on the floor, the play's name, and who is open */
function arcPlHud(c,g,me){const A=ARC,p=A.pl;if(A.off!==0||A.state!=="live"||A.dm)return;const small=g.cw<600;
 if(p&&p.t===0){const P=PLAYS[p.k].ph[p.ph];if(p.R.h===me&&me.rx!==undefined&&!p.got&&p.ph===0){const s=arcPlSpot(p,"h");if(Math.hypot(me.rx-s[0],me.ry-s[1])>4){const n=20,e=1.7+.15*Math.sin(g.t*6);c.strokeStyle="#6fb1ff";c.lineWidth=3.5;c.beginPath();let ok=1;for(let i=0;i<=n;i++){const a=i/n*6.2832,v=g3Pt([s[0]+Math.cos(a)*e,.05,s[1]+Math.sin(a)*e]);if(v[2]<=1)ok=0;i?c.lineTo(v[0],v[1]):c.moveTo(v[0],v[1]);}if(ok){c.stroke();const v=g3Pt([s[0],.05,s[1]]);c.font=g3Font(900,small?11:13);c.textAlign="center";c.textBaseline="middle";c.lineWidth=4;c.strokeStyle="rgba(6,10,18,.85)";c.strokeText("YOU",v[0],v[1]);c.fillStyle="#9ccaff";c.fillText("YOU",v[0],v[1]);}}}for(const ch in p.T){if(ch==="h")continue;const q=p.R[ch],T=p.T[ch];if(!q||q.rx===undefined||q===A.ball.h)continue;const W=Array.isArray(T[0])?T.slice(p.w[ch]||0):[T],pts=[[q.rx,q.ry],...W.map(m=>[mir(0,m[0]),25+p.sg*m[1]])];const key=P.rd&&P.rd.includes(ch);let L=0;for(let i=1;i<pts.length;i++)L+=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);if(L<3)continue;const S=pts.map(v=>g3Pt([v[0],.05,v[1]]));if(S.some(v=>v[2]<=1))continue;c.strokeStyle=key?"rgba(255,189,26,.95)":"rgba(255,255,255,.42)";c.lineWidth=key?4:2.5;c.setLineDash(key?[]:[7,7]);c.lineJoin="round";c.beginPath();S.forEach((v,i)=>i?c.lineTo(v[0],v[1]):c.moveTo(v[0],v[1]));c.stroke();c.setLineDash([]);const z=S[S.length-1],y=S[S.length-2],a=Math.atan2(z[1]-y[1],z[0]-y[0]);c.fillStyle=c.strokeStyle;c.beginPath();c.moveTo(z[0]+Math.cos(a)*9,z[1]+Math.sin(a)*9);c.lineTo(z[0]+Math.cos(a+2.4)*9,z[1]+Math.sin(a+2.4)*9);c.lineTo(z[0]+Math.cos(a-2.4)*9,z[1]+Math.sin(a-2.4)*9);c.fill();}
  c.font=g3Font(900,small?13:16);const t=PLAYS[p.k].n.toUpperCase(),w=c.measureText(t).width+20;c.fillStyle="rgba(8,12,20,.8)";const X0=g.cw/2-w/2;c.fillRect(X0,8,w,small?24:28);c.fillStyle="#ffbd1a";c.fillRect(X0,8,4,small?24:28);c.textAlign="left";c.textBaseline="middle";c.fillStyle="#fff";c.fillText(t,X0+12,8+(small?12.5:14.5));}
 if(A.ball.h!==me||!A.crossed)return;/* who is open */A.P.forEach(q=>{if(q.team||q===me||q.rx===undefined||A.pr&&A.pr.s===q)return;const o=arcOop(me,q);if(o&&o.open){q.op9=0;return;}const r=arcRead(me,q),ok=r.v>(q.op9>0?.93:1.0)&&(r.d<12?r.con>2.7:r.ce>(q.op9>0?1.9:2.5))&&r.r<.4&&r.d<26;q.op9=clamp((q.op9||0)+(ok?.12:-.10),0,1);if(q.op9<.5)return;let pt=g3Pt([q.rx,(q.tp||7)+.4,q.ry]);if(pt[2]<=0)return;const x=clamp(pt[0],34,g.cw-34),y=Math.max(20,pt[1]-36);c.font=g3Font(900,13);const w=c.measureText("OPEN").width+12;c.fillStyle="#3df08a";c.fillRect(x-w/2,y-9,w,18);c.fillStyle="#0b1a10";c.textAlign="center";c.textBaseline="middle";c.fillText("OPEN",x,y+.5);});}
