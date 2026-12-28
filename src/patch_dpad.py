# The D-pad calls plays and defenses while the game keeps going. One press opens a small list in the corner, the next one picks. No full screen, no pause
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function gpBn(i){","""/* ---- quick calls. Up is always the plain one, so two taps up gets you back to normal */
const QKD={u:["Half-court defense","set",["man","z23","z32"],["deny","z131","pack","box1"]],l:["Double team","dbl",["off","star","post"]],r:["Press","press",["off","man","d1211"],["d221","run","d131","face"]],d:["Against screens","pnr",["auto","switch","hedge"],["drop","blitz","under"]]},
QKO={u:["Best plays right now","pl"],l:["Inside plays","pl",["post","lob","back"],["hilo","flex","horns"]],r:["Plays for shooters","pl",["stagger","elev","loop"],["iso","pnr","over","zscr"]],d:["Style","osys",["auto","spc","run"],["mot","post","slow"]]};
const QKS={man:"Straight up",z23:"Protects the rim",z32:"Chases shooters",deny:"Jump the lanes",z131:"Traps the sidelines",pack:"Walls off the lane",auto:"Your team reads it",switch:"Trade men",hedge:"Jump out, recover",drop:"Big protects the rim",blitz:"Trap the ball",under:"Give up the three",d1211:"Trap the first pass",d221:"Slows them down",run:"Jump the dribbler",d131:"Trap past half court",face:"Deny the inbound"};
const QKL={off:{u:["Best plays","Four that fit right now"],l:["Inside plays",""],r:["Plays for shooters",""],d:["Style","Five out, run, grind"]},def:{u:["Half court","Man and zones"],l:["Double team",""],r:["Press",""],d:["Against screens",""]}};
const QKB={12:"u",14:"l",15:"r",13:"d"},QKA={u:"▲",l:"◀",r:"▶",d:"▼"};
function qkOn(){return PAD.dp!=="b";}
/* an action that lives on the D-pad is somewhere else while quick calls are on */
function qkAlt(a){const M=padMap(),md=gpBn(M.mod);return {cam:`${md} + ${gpBn(M.tmo)}`,menu:"D-pad",cut:`${md} + ${gpBn(M.lob)}`,quick:"D-pad up twice",dbl:`${md} + ${gpBn(M.sw)}`,pnr:"D-pad down",box:`${md} + ${gpBn(M.help)}`}[a]||"Pause menu";}
function qkSide(){const A=ARC;if(A.ibs&&A.ibs.team===0&&A.ibs.k!=="x"&&A.ibs.k!=="e"&&arcIbKeys(A.ibs).length>1)return "ib";return A.off===0&&A.nx!==1||A.state==="dead"&&A.nx===0?"off":"def";}
function qkHide(){const A=ARC,e=document.getElementById("arcQk");if(e)e.remove();if(A)A.qk=null;clearTimeout(qkHide.t);}
/* who a play is for */
function qkFor(k){const A=ARC,h=A.ball.h&&A.ball.h.team===0?A.ball.h:A.P.find(q=>q.team===0&&q.i===0);try{const C=arcCast(0,h,k),q={horns:C.e,stagger:C.a,flex:C.c,post:C.e,iso:C.a,loop:C.a,back:C.a,elev:C.a,lob:C.a,over:C.a,hilo:C.d,zscr:C.a,pnr:C.e}[k];return q?`For ${arcName(q)}`:"";}catch(e){return "";}}
function qkItems(){const A=ARC,Q=A.qk,h=A.ball.h&&A.ball.h.team===0?A.ball.h:A.P.find(q=>q.team===0&&q.i===0);let K,T,k;
 if(Q.side==="ib"){const S=A.ibs;if(!S)return null;T="Inbounds play";k="ib";K=arcIbKeys(S);return {T,L:K.slice(0,4).map(z=>({k,v:z,t:IBP[z].n,s:z==="safe"?"Protect the ball":IBP[z].lob?"Lob at the rim":"",on:S.p===z}))};}
 const pn=v=>v==="stagger"?"Double screen":PLAYS[v].n,C=(Q.side==="off"?QKO:QKD)[Q.d];T=C[0];k=C[1];if(!C[2]){K=arcBest(0,h,4).map(z=>z[0]);return {T,L:K.map(z=>({k,v:z,t:pn(z),s:qkFor(z),on:!!(A.pl&&A.pl.t===0&&A.pl.k===z)}))};}
 K=Q.pg?C[3]:C[2];const fit=k==="pl"?arcBest(0,h,4).map(z=>z[0]):[],zn=arcIsZone(A.d[1].set),now=k==="pl"?A.pl&&A.pl.t===0&&A.pl.k:k==="osys"?UI.osys||"auto":k==="pnr"?A.pnr0||"auto":A.d[0][k],nm=v=>k==="pl"?pn(v):k==="osys"?v==="auto"?"Your usual style":OSYS[v][0]:k==="set"?DSETS[v][0]:k==="press"?v==="off"?"No press":DPRESS[v][0]:k==="dbl"?v==="off"?"No doubles":DDBL[v][0]:PNR[v],
  sb=v=>k==="pl"?(/over|hilo|zscr/.test(v)&&!zn?"Beats a zone":fit.includes(v)?`${qkFor(v)}, good fit`:qkFor(v)):k==="osys"?({auto:OSYS[OMAP[S.coach.off]||"mot"][0],spc:"Hunt threes",run:"Push and shoot early",mot:"Cut and pass",post:"Feed the block",slow:"Work the clock"})[v]:k==="dbl"?({off:"Play straight up",star:arcName(arcStar(1)),post:"When it goes inside"})[v]:k==="press"&&v==="off"?"Get back":k==="press"&&v==="man"?"Pick up everybody":k==="set"&&v==="box1"?`Shadow ${arcName(arcStar(1))}`:QKS[v]||"";
 const L=K.map(v=>({k,v,t:nm(v),s:sb(v),on:now===v}));if(!Q.pg&&k==="dbl")L.push({k:"now",t:"Double the ball now",s:A.crossed?"":"Once they cross half court"});if(!Q.pg&&C[3])L.push({k:"more",t:"More",s:C[3].map(nm).slice(0,2).join(", ")+(C[3].length>2?"...":""),on:C[3].includes(now)});return {T,L};}
function qkDraw(H,ms){const el=document.getElementById("arcade");if(!el)return;let e=document.getElementById("arcQk");if(!e){e=document.createElement("div");e.id="arcQk";e.setAttribute("role","status");el.appendChild(e);}e.style.setProperty("--t","#"+ink9(ARC.u.c1));e.innerHTML=H;clearTimeout(qkHide.t);qkHide.t=setTimeout(qkHide,ms);}
/* the bar at the top of the list has to show up on a dark box */
function ink9(c){return lxn(c)<.16?(lxn(ARC.u.c2)<.16?"ffbd1a":ARC.u.c2):c;}
function qkRow(d,t,sb,c){return `<div class="qkr${c||""}"><i>${QKA[d]}</i><b>${esc(t)}</b>${sb?`<span>${esc(sb)}</span>`:""}</div>`;}
function qkShow(){const A=ARC,I=qkItems();if(!I){qkHide();return;}A.qk.L=I.L;qkDraw(`<h4>${esc(I.T)}</h4>${I.L.map((z,i)=>qkRow("ulrd"[i],z.t,z.s,z.on?" on":"")).join("")}`,4200);}
function qkDone(t,sb){const Q=ARC.qk;if(Q)Q.fin=1;qkDraw(`<div class="qkr ok"><i>✓</i><b>${esc(t)}</b>${sb?`<span>${esc(sb)}</span>`:""}</div>`,1500);gpBuzz(35,.25);}
function qkHit(d){const A=ARC;if(!A||A.result||A.show||A.showW||A.intro>0||A.state==="tip")return;const Q=A.qk;
 if(!Q||Q.fin||Q.leg){const side=qkSide();if(A.ft&&side==="off")return;A.qk={side,d,pg:0};qkShow();return;}
 const z=(Q.L||[])["ulrd".indexOf(d)];if(!z)return;if(z.k==="more"){Q.pg=1;qkShow();return;}qkPick(z);}
function qkPick(z){const A=ARC,D=A.d[0],v=z.v;let sb="";
 if(z.k==="pl"){if(A.off===0&&A.crossed&&A.ball.h&&A.ball.h.team===0&&A.state==="live"){arcRun(v);sb=qkFor(v);}else{A.q9=v;sb="Runs when you cross half court";}}
 else if(z.k==="osys"){UI.osys=v;try{localStorage.setItem("hdOff",JSON.stringify([UI.osys,UI.oauto,UI.obrk,UI.orun,UI.oreb]));}catch(e){}}
 else if(z.k==="ib"){if(A.ibs&&A.ibs.team===0){arcIbSet(v);if(A.ibs.cut&&!A.ibs.ready)arcIbPlace();arcSay(IBP[v].cue.replace(/\\{(\\w)\\}/g,(m,c)=>arcName(A.ibs.R[c])));}}
 else if(z.k==="pnr"){A.pnr0=UI.pnr0=v;const b=document.getElementById("arcPnr");if(b)b.textContent="Screens: "+PNR[v];}
 else if(z.k==="now"){if(!A.crossed||A.off!==1){A.dbN=1;sb="Once they cross half court";}else arcDouble();}
 else{const win=arcPrWin();D[z.k]=v;if(z.k==="press"){if(v!=="off"){UI.prL=v;if(UI.pwhen==="trail")UI.pwhen="make";}if(win&&A.state==="inbound"){if(v==="off"){A.prOn=false;A.prC=null;}else{arcPrStart(1);A.timer=Math.max(A.timer,1.75);}}else if(win)A.timer=Math.max(A.timer,1.2);else if(v!=="off")sb="Starts after you score";}UI.dcall={...D};if(z.k==="set"&&!A.ft)arcMen();}
 arcLabels();qkDone(z.k==="set"||z.k==="press"||z.k==="pl"||z.k==="ib"||z.k==="osys"?z.t:z.k==="pnr"?"Screens: "+z.t.toLowerCase():z.k==="dbl"?(v==="off"?z.t:"Doubling "+(v==="star"?arcName(arcStar(1)):"the post")):z.t,sb);}
/* the first couple of games it tells you what each direction is for */
function qkTick(){const A=ARC;if(A.dbN){if(A.off!==1)A.dbN=0;else if(A.crossed&&A.ball.h&&A.state==="live"){A.dbN=0;arcDouble();}}if(A.qk||A.ft||A.state!=="live"||!A.ball.h||A.qkSn===undefined&&(A.qkSn=+(lsGet("hdQkN")||0))>=2)return;if(A.qkSn>=2)return;const side=A.off===0?"off":"def",k="qkG"+side;if(A[k]||!A.crossed)return;A[k]=1;if(A.qkGoff&&A.qkGdef)lsSet("hdQkN",A.qkSn+1);const L=QKL[side];A.qk={side,leg:1};qkDraw(`<h4>D-pad: ${side==="off"?"call a play":"change defense"}</h4>${["u","l","r","d"].map(d=>qkRow(d,L[d][0],L[d][1])).join("")}`,6500);}
function gpBn(i){""")
r("function gpAct(a){return gpBn(padMap()[a]);}","function gpAct(a){const b=padMap()[a];return qkOn()&&b>=12&&b<=15?qkAlt(a):gpBn(b);}")
# reading it
r("const A=ARC,M=padMap(),on=a=>!!B[M[a]],hits=a=>hit(M[a]);if(!GP.use)return;","const A=ARC,M=padMap(),qo=qkOn(),dq=a=>qo&&M[a]>=12&&M[a]<=15,on=a=>!dq(a)&&!!B[M[a]],hits=a=>!dq(a)&&hit(M[a]);if(!GP.use)return;")
r(" const now=performance.now(),m=Math.hypot(lx,ly);if(m>.02){A.joy="," if(qo){for(const i of[12,14,15,13])if(hit(i)){qkHit(QKB[i]);break;}qkTick();}\n const now=performance.now(),m=Math.hypot(lx,ly);if(m>.02){A.joy=")
r('if(hits("tmo")||hit(17))arcTimeoutBtn();','if(qo&&hits("tmo")&&mod&&dq("cam"))arcCam();else if(hits("tmo")||hit(17))arcTimeoutBtn();')
r('if(hits("help"))arcHelpSw();','if(hits("help"))mod&&dq("box")?arcBoxBtn():arcHelpSw();')
r("else if(arcPrWin()&&hits(\"dbl\"))arcPrTog();","else if(!qo&&arcPrWin()&&hits(\"dbl\"))arcPrTog();")
r("function arcPM(on,pg){const A=ARC;if(!A||A.result)return;","function arcPM(on,pg){const A=ARC;if(!A||A.result)return;if(on)qkHide();")
r('b=GP.use?gpAct("dbl"):"I";pill(on?`${DPRESS[on][0]}  ·  ${b}: off`:`${b}: press`','b=GP.use?qkOn()?"D-pad right":gpAct("dbl"):"I";pill(on?`${DPRESS[on][0]}  ·  ${b}: ${GP.use&&qkOn()?"change":"off"}`:`${b}: press`')
# settings
r('rs:"d"};try{','rs:"d",dp:"q"};try{')
r('if(D.p==="my"&&!D.b)D.p="ncaa";','if(D.p==="my"&&!D.b)D.p="ncaa";if(j.dp==="q"||j.dp==="b")D.dp=j.dp;else if(D.p==="my"&&["pass","bounce","shoot","lob","screen","walk","sprint","hold","mod","icon","tmo","sw","steal","block","charge","help"].some(k=>D.b[k]>=12&&D.b[k]<=15))D.dp="b";')
r('else if(tb==="feel"){h=`<div class="padh">Right stick</div>','else if(tb==="feel"){h=`<div class="padh">D-pad</div><div class="seg">${sg("gpdp","q",qkOn(),"Quick calls")}${sg("gpdp","b",!qkOn(),"Regular buttons")}</div><p class="sm">${qkOn()?"Press a direction for a small list of plays or defenses, then press again to pick. The game never stops.":"The D-pad does whatever you gave it under Customize."}</p><div class="padh">Right stick</div>')
r('else if(a==="gprs"){PAD.rs=v;padSave();}','else if(a==="gprs"){PAD.rs=v;padSave();}else if(a==="gpdp"){PAD.dp=v;padSave();}')
r('<em>${w?"Press a button":esc(gpBn(M[k]))}</em>','<em>${w?"Press a button":esc(gpAct(k))}</em>')
r('and the touchpad always calls timeout too.</p>','and the touchpad always calls timeout too.${qkOn()?" The D-pad is for quick calls. To use it for something else, turn that off under Feel.":""}</p>')
r("if(!PAD_BN.includes(i)){UI.gpMsg=","if(qkOn()&&i>=12&&i<=15){UI.gpMsg=\"The D-pad is for quick calls. You can turn that off under Feel.\";GP.wait=null;gpHelp();return true;}if(!PAD_BN.includes(i)){UI.gpMsg=")
r("/^gp(pre|side|tab|bind|reset|rs|cv|dz|done)$/","/^gp(pre|side|tab|bind|reset|rs|cv|dz|dp|done)$/")
r('X.map(([a,b])=>`<span><b>${esc(a)}</b> ${b}</span>`).join("")','X.concat(qkOn()&&M.cam>=12&&M.cam<=15?[[gpBn(M.tmo),"Camera"]]:[]).map(([a,b])=>`<span><b>${esc(a)}</b> ${b}</span>`).join("")')
# what the controls screens say
r('by[9]="Pause";if(off)by[M.cut]="Alley-oop cut";','by[9]="Pause";if(off)by[M.cut]="Alley-oop cut";if(qkOn()){const L=QKL[off?"off":"def"];by[12]=L.u[0];by[14]=L.l[0];by[15]=off?"Shooter plays":L.r[0];by[13]=L.d[0];}')
r('[n("menu"),"Playbook"],[n("quick"),"Run the best play"],[n("cut"),"Alley-oop cut"],','...(qkOn()?[["D-pad","Call a play. Up best plays, left inside, right shooters, down style"]]:[[n("menu"),"Playbook"],[n("quick"),"Run the best play"],[n("cut"),"Alley-oop cut"]]),')
r('[n("menu"),"Defense menu"],[n("dbl"),"Double team"],[n("pnr"),"Screen defense"],','...(qkOn()?[["D-pad","Up half court, left double team, right press, down screens"]]:[[n("menu"),"Defense menu"],[n("dbl"),"Double team"],[n("pnr"),"Screen defense"]]),')
r('["icon","pick player"],["dbl","double"],["menu","defense menu"]])+" · right stick hands up"','["icon","pick player"]].concat(qkOn()?[]:[["dbl","double"],["menu","defense menu"]]))+(qkOn()?" · D-pad change defense":"")+" · right stick hands up"')
r('["walk","walk"],["menu","plays"],["quick","best play"]])+" · right stick dribble"','["walk","walk"]].concat(qkOn()?[]:[["menu","plays"],["quick","best play"]]))+(qkOn()?" · D-pad call a play":"")+" · right stick dribble"')
# look
r(".arc-dm{position:absolute;inset:0;","""#arcQk{position:absolute;left:max(16px,1.6vw);top:max(14px,2.4vh);z-index:9;width:clamp(212px,19vw,300px);background:rgba(9,13,22,.86);color:#fff;border-top:4px solid var(--t,#ffbd1a);border-radius:4px;padding:7px 6px 6px;pointer-events:none;font-size:clamp(14px,1.18vw,19px);line-height:1.15;animation:qkIn .12s ease-out}@keyframes qkIn{from{opacity:0;transform:translateX(-14px)}}@media(prefers-reduced-motion:reduce){#arcQk{animation:none}}#arcQk h4{margin:0 6px 5px;font:800 .82em/1.2 inherit;font-family:inherit;color:#c4cfe2}
.qkr{display:grid;grid-template-columns:1.7em 1fr;column-gap:7px;align-items:center;padding:4px 6px;border-radius:3px}.qkr i{grid-row:1/span 2;font-style:normal;font-size:.74em;width:2em;height:2em;display:grid;place-items:center;background:rgba(255,255,255,.14);border-radius:3px;align-self:center}.qkr b{font-weight:700}.qkr b:last-child{grid-row:1/span 2}.qkr span{font-size:.78em;color:#aebbd1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.qkr.on{background:rgba(255,255,255,.13)}.qkr.on i{background:#ffbd1a;color:#111}.qkr.ok i{background:#2fae62;color:#fff}#arcade.show #arcQk{display:none}.tv[data-tv="rw"] #arcQk{left:auto;right:max(16px,1.6vw)}
.arc-dm{position:absolute;inset:0;""")
open("index_fo.html","w").write(s)
print("ok dpad")
