# v136: rotations are minutes, not blocks. 200 to give out, plus lineups for the moment
import re
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,new=""):
    global s
    i=s.index(a);assert s.count(a)==1,(s.count(a),a[:80]);j=s.index(b,i);s=s[:i]+new+s[j:]
# ---- out with the grid
cut("const rotSg=()=>","const rotG=p=>")
cut("/* the plan for your team, with anybody hurt or gone filled in */\n","const rotCnt=")
cut("/* saving a plan also sets your starters and minutes","const rotMS=")
cut("/* grid shared by the Rotations page and the in-game screen */\n","/* ---- during a game ---- */\nfunction arcRotInit",open("/home/claude/fo/minutes.js").read())
cut("function arcRotTab(m){","function arcFL(){")
cut("function cxRot(){const u=T(S.user),pl=playable(u);","/* who's getting better, and at what */") if s.count("function cxRot(){const u=T(S.user),pl=playable(u);")==1 else None
# ---- minutes: exactly what he typed in. Whatever isn't given out goes where the staff would put it
r("if(S&&t.id===S.user&&S.autoLineup===false&&S.mins){m=d.map((p,i)=>S.mins[p.id]!==undefined?S.mins[p.id]:(M0[i]||0));const tot=m.reduce((a,b)=>a+b,0)||1;m=m.map(x=>Math.min(40,x*200/tot));}return m;}",
  "if(S&&t.id===S.user&&S.autoLineup===false&&S.mins){m=d.map(p=>S.mins[p.id]||0);const tot=m.reduce((a,b)=>a+b,0);m=tot>200?m.map(x=>x*200/tot):lnFill(m,d);}return m;}")
r("""if(a==="min"){const u=T(S.user),pl=playable(u),mn=minutesFor(u,pl);S.mins=S.mins||{};pl.forEach((p,i)=>{if(S.mins[p.id]===undefined)S.mins[p.id]=Math.round(mn[i]);});S.mins[+v]=clamp((S.mins[+v]||0)+(+el.dataset.d),0,40);save();render();return;}""",
  """if(a==="min"){lnTake();if(lnPut(+v,(S.mins[+v]||0)+(+el.dataset.d)))toast("All 200 minutes are given out. Take some from somebody else first.");save();render();return;}""")
r("Use − and + to set each player's minutes; they always add up to 200.","Use − and + to set each player's minutes, out of 200. Take from one man before you give to another.")
# a man with only a couple of minutes still gets a turn
r("q=raw.map(v=>Math.min(N,Math.floor(v)));let left=50-q.reduce((a,b)=>a+b,0);","q=raw.map(v=>v>=.2?clamp(Math.floor(v),1,N):0);let left=50-q.reduce((a,b)=>a+b,0);for(let g=0;left<0&&g<60;g++){let b=-1,w=-9;q.forEach((c,i)=>{if(c>1&&c-raw[i]>w){w=c-raw[i];b=i;}});if(b<0)break;q[b]--;left++;}")
r('if(a==="lineup"){if(S.autoLineup===false)S.autoLineup=true;else','if(a==="lineup"){delete S.mins;DCACHE=null;if(S.autoLineup===false)S.autoLineup=true;else')
cut("/* the man who should fill in: closest in size","function rotGen(d,m){")
# ---- in the game
r("function arcRotInit(A){A.rot=null;try{const P=rotGet(),L=A.ros[0];A.rot=P.map(c=>{const o=c.map(i=>L.find(e=>e.p.id===i)).filter(Boolean);while(o.length<5){const f=L.find(e=>!o.includes(e));if(!f)break;o.push(f);}return o;});}catch(e){console.warn(\"rot\",e);}","function arcRotInit(A){A.st9L=playable(A.u).slice(0,5);A.lnc=A.lnL=A.lnB=null;A.lnS=0;arcRotPlan();")
cut("function arcOwe(e){","const arcRotC=()=>","""function arcOwe(e){const A=ARC,P=e.team?A.rotC:A.rot;if(!P)return 0;const x=arcElap(),y=Math.min(1,x+.045)*10,L=A.ros[e.team],k=L.reduce((a,z)=>a+z.sec,0)/5,c=rotCnt(P,e);let t=0;if(c)for(let i=0;i<10&&i<y;i++){if(P[i].includes(e))t+=Math.min(1,y-i)/10;}t=c?t*e.tg*10/c:e.tg*Math.min(1,y/10);
 /* time in a special lineup doesn't count for or against anybody */
 const sp=e.team?0:A.lnS||0;if(sp>0&&k>1)t*=Math.max(0,k-sp)/k;return t-(k>1?(e.sec-(e.team?0:e.sl||0))/k*x:0);}
""")
r("if(A.rot&&e.team===0)return e.p.ovr*.8+(end9?own*110+(arcPlanned(e)?32:0):own*430+(arcPlanned(e)?7:0))","if(A.rot&&e.team===0)return e.p.ovr*.45+own*520+(arcPlanned(e)?6:0)")
r("for(const q of A.P){const v=Math.hypot(q.vx,q.vy),e=q.e;e.sec+=dt;","if(A.lnL)A.lnS=(A.lnS||0)+dt;for(const q of A.P){const v=Math.hypot(q.vx,q.vy),e=q.e;e.sec+=dt;if(A.lnL&&!q.team)e.sl=(e.sl||0)+dt;")
r("  const gap=A.mins*60*(free?.02:.075),x=arcElap();if(auto&&","  if(s===0)L=lnSubs(L,K);\n  const gap=A.mins*60*(free?.02:.075),x=arcElap();if(auto&&!(s===0&&A.lnL)&&")
r("A.sbM={L:did.map(([s,i,o])=>({s,i:","A.sbM={L:did.map(([s,i,o])=>({s,ln:s===0&&A.lnL?LND[A.lnL][0]:\"\",i:")
r("card(M.t,0,`IN  ${z.i","card(M.t,0,`${z.ln?z.ln.toUpperCase()+\":\":\"IN \"} ${z.i")
# a sub you make yourself sticks for a while, whatever the minutes or the situation say
r("ch(z.a,z.b);arcRotKeep(z.a,z.b);}","ch(z.a,z.b);arcRotKeep(z.a,z.b);const u9=arcElap()+.14;z.a.mh=[-1,u9];z.b.mh=[1,u9];if(A.lnL||A.lnc){A.lnc=A.lnL=null;}A.lnX=u9;}")
r("if(A.rot&&e.team===0)return e.p.ovr*.45+own*520+","if(A.rot&&e.team===0)return e.p.ovr*.45+own*520+(e.mh&&x<e.mh[1]?e.mh[0]*90:0)+")
# ---- the bench screen: subs, minutes, lineups
r('const RT=D.tab==="rot"&&A.rot;','const RT=D.tab==="rot"||D.tab==="ln";')
r('${[["now","Subs"],["rot","Rotation"]].map(([k,t])=>`<button data-tb="${k}" class="${(RT?"rot":"now")===k?"on":""}">${t}</button>`).join("")}','${[["now","Subs"],["rot","Minutes"],["ln","Lineups"]].map(([k,t])=>`<button data-tb="${k}" class="${(D.tab||"now")===k?"on":""}">${t}</button>`).join("")}')
r("Your staff follows your rotation. They'll break it for foul trouble, tired legs or a hot hand.","Players come in and out to hit their minutes. Fouls, tired legs or a hot hand can change it a little.")
r("${RT?arcRotTab(m):`","${D.tab===\"rot\"?lnTabMin():D.tab===\"ln\"?lnTabLn():`")
r('D-pad moves. ${gpName("x")} picks. ${gpName("l1")} and ${gpName("r1")} switch between Subs and Rotation.','${D.tab==="rot"?"D-pad up and down picks a player, left and right change his minutes.":`D-pad moves. ${gpName("x")} picks.`} ${gpName("l1")} and ${gpName("r1")} switch tabs.')
r("else if(b.dataset.rc){A.dm.c=+b.dataset.rc;A.dm.r=+b.dataset.rr;arcRotPick();}","else if(b.dataset.mn){A.dm.r=+b.dataset.r9;lnTm(A.dm.ord[A.dm.r],+b.dataset.mn);arcSubMenu(true);}else if(b.dataset.lk){A.dm.r=+b.dataset.r9;arcSubPick();}")
r('".sb-r.on,.rt-c.rt-cur"','".sb-r.on,.gm-r.on,.gl .on"')
r('D.r=0;D.c=t==="rot"?arcRotC():0;arcSubMenu(true);}','D.r=0;D.c=0;arcSubMenu(true);}')
r('if(D.tab==="rot"&&ARC.rot){if(d==="l"||d==="r")D.c=clamp(D.c+(d==="r"?1:-1),arcRotC(),9);else D.r=clamp(D.r+(d==="d"?1:-1),0,(D.n||1)-1);arcSubMenu(true);return;}','ARC.kb=1;if(D.tab==="rot"||D.tab==="ln"){if(d==="u"||d==="d")D.r=clamp(D.r+(d==="d"?1:-1),0,(D.n||1)-1);else if(D.tab==="rot")lnTm(D.ord[D.r],d==="r"?1:-1);arcSubMenu(true);return;}')
r('function arcSubPick(){if(ARC.dm.tab==="rot"&&ARC.rot)return arcRotPick();','function arcSubPick(){if(ARC.dm.tab==="rot")return;if(ARC.dm.tab==="ln"){const k=ARC.dm.K[ARC.dm.r];lnCall(k);return arcSubMenu(true);}')
r("if((hit(4)||hit(5))&&ARC.dm)arcSubTab(ARC.dm.tab==='rot'?'now':'rot');","if((hit(4)||hit(5))&&ARC.dm)arcSubTab(lnNext(hit(4)?-1:1));")
r("else if(e.key==='Tab'){arcSubTab(A.dm.tab==='rot'?'now':'rot');e.preventDefault();}","else if(e.key==='Tab'){arcSubTab(lnNext(e.shiftKey?-1:1));e.preventDefault();}else if((e.key==='v'||e.key==='V')&&!e.repeat){if(A.dm.tab==='ln')arcSubMenu(false);else arcSubTab('ln');}")
r("if((e.key==='r'||e.key==='R')&&!e.repeat&&!A.dm){arcSubMenu(true);return;}","if((e.key==='r'||e.key==='R')&&!e.repeat&&!A.dm){arcSubMenu(true);return;}if((e.key==='v'||e.key==='V')&&!e.repeat&&!A.dm){arcSubMenu(true);if(A.dm&&A.dm.sub)arcSubTab('ln');return;}")
r('{t:"Subs and rotation",s:"Energy, fouls, who plays and when"','{t:"Subs and rotation",s:"Energy, fouls, minutes and lineups"')
r('["R","Substitutions"]','["R","Substitutions"],["V","Send in a lineup"]')
# ---- R2 and the D-pad sends a lineup in
r("if(hit(i)){qkHit(QKB[i]);break;}","if(hit(i)){qkHit(QKB[i],!!B[M.mod]);break;}")
r("function qkHit(d){","function qkHit(d,ln){")
r("if(!Q||Q.fin||Q.leg){const side=qkSide();if(A.ft&&side===\"off\")return;A.qk={side,d,pg:0};qkShow();return;}","if(!Q||Q.fin||Q.leg||ln&&Q.side!==\"ln\"){let side=qkSide();if(ln||A.ft&&side===\"off\")side=\"ln\";A.qk={side,d,pg:0};qkShow();return;}")
r("let K,T,k;\n","let K,T,k;\n if(Q.side===\"ln\"){const now=A.lnc||A.lnL||\"n\";return {T:\"Send in a lineup\",L:(Q.pg?[\"cl\",\"tp\",\"ft\",\"st\"]:[\"n\",\"bg\",\"sm\"]).map(v=>({k:\"ln\",v,t:v===\"n\"?\"Normal rotation\":LND[v][0],s:v===\"n\"?\"Back to your minutes\":lnEnt(v).slice().sort((a,b)=>a.sz-b.sz).map(e=>e.p.ln).join(\", \"),on:now===v})).concat(Q.pg?[]:[{k:\"more\",t:\"More\",s:\"Closing, 3-point, foul line, starters\",on:/cl|tp|ft|st/.test(now)}])};}\n")
r(' if(z.k==="pl"){if(A.off===0&&A.crossed',' if(z.k==="ln")sb=lnCall(v);\n else if(z.k==="pl"){if(A.off===0&&A.crossed')
r('...(qkOn()?[["D-pad","Call a play. Up best plays, left inside, right shooters, down style"]]','...(qkOn()?[["D-pad","Call a play. Up best plays, left inside, right shooters, down style"],[md+" + D-pad","Send in a lineup: big, small, closing, 3-point, foul line"]]')
# ---- menus
r('.filter(e=>!e.disabled&&!e.classList.contains("modal")&&!e.dataset.stop&&e.offsetParent)','.filter(e=>!e.disabled&&!e.classList.contains("modal")&&!e.dataset.stop&&!e.dataset.nogp&&e.offsetParent)')
r('if(e.disabled||e.classList.contains("modal")||e.dataset.stop||e.closest("[inert]"))return;const r=','if(e.disabled||e.classList.contains("modal")||e.dataset.stop||e.dataset.nogp||e.closest("[inert]"))return;const r=')
r('if((S.renew||[]).length)L.push(','if(S.phase==="season"&&lnCustom()){const z=200-lnSum(playable(T(S.user)));if(z>0)L.push([`${z} minute${z>1?"s":""} to give out`,"Finish your rotation","cxn","rot",1]);}if((S.renew||[]).length)L.push(')
i=s.index("</style>");s=s[:i]+open("/home/claude/fo/minutes.css").read()+s[i:]
open(P,"w").write(s);print("minutes ok")
