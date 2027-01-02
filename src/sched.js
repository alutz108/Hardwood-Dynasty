/* ============ your schedule: the staff builds one every fall, you change any non-league game until opening night. Early tournaments are by invitation ============ */
const scOrd=n=>n+(n%100>10&&n%100<14?"th":["th","st","nd","rd"][n%10]||"th"),SCN=CONF0,schOth=(g,id)=>g.h===id?g.a:g.h,schKey=(a,b)=>Math.min(a,b)+"-"+Math.max(a,b),schAt=(d,id)=>S.games.find(g=>g.d===d&&(g.h===id||g.a===id));
const schOpen=()=>!!(S&&!S.qm&&S.phase==="season"&&S.day===0&&S.games.length&&!S.games.some(g=>g.done));
const schPend=()=>schOpen()&&(S.inv||[]).some(v=>!v.st);
const schIn=()=>(S.mte||[]).find(m=>m.t.includes(S.user));
const schEvN=n=>evTitle({n:1,ev:n,id:"m"+n,h:0})||n;
/* the same question gets the same answer all preseason */
const schH=(a,b,c)=>((Math.imul(hstr(S.year+"|"+a+"|"+b+"|"+c),2654435761)>>>0)%10007)/10007;
/* why you can't touch a game, or nothing if you can */
function schWhy(g){const u=T(S.user);if(g.c)return `The ${u.conf} sets its own schedule.`;if(g.k==="ret")return g.h===S.user?"They owe you this one from last season.":"You owe them this trip from last season.";
 if(schIn()&&g.d>=4&&g.d<=6&&g.ev)return "Tournament games come from the bracket.";if(/Challenge|Battle$/.test(g.ev))return `The ${u.conf} sets this one up every year.`;if(g.ev&&g.n)return "A TV event. The matchup is set.";if(g.ev)return "You two play every year.";
 if(g.d>=4&&g.d<=6&&schPend())return "Answer your tournament invitation first.";return "";}
const schDeal=g=>{const h=g.h===S.user;return {buy:`They come to you for ${money(g.fee||0)}, with no trip back.`,pay:`They pay you ${money(g.fee||0)} to make the trip.`,hh:h?"Home-and-home. Here this year, their place next year.":"Home-and-home. Their place this year, here next year.",ntl:"Neutral site, one year only.",ret:h?"The second half of a home-and-home. Last year was at their place.":"The second half of a home-and-home. Last year was at your place."}[g.k]||"";};
const schFreeO=g=>!g||!g.c&&!g.ev&&!g.k;
function schSet(g,h,a,o){["th","k","fee","qv","u"].forEach(k=>delete g[k]);g.h=h;g.a=a;g.n=0;g.ev="";Object.assign(g,o||{});return g;}
const schPairs=()=>{const s=new Set();S.games.forEach(g=>{if(!g.c)s.add(schKey(g.h,g.a));});return s;};
/* recruits who were coming to a game you moved get the visit back */
function schVis(g){const V=S.vs&&S.vs[g.id];if(!V)return;V.forEach(id=>{const r=rxR(id);if(r&&!r.cl)S.cv++;});delete S.vs[g.id];}
function schDrop(g){const i=g.id;schVis(g);S.games.splice(i,1);S.games.forEach((x,k)=>x.id=k);S.mte.forEach(m=>m.g1=m.g1.map(x=>x>i?x-1:x));if(S.vs){const V={};Object.keys(S.vs).forEach(k=>V[+k>i?+k-1:k]=S.vs[k]);S.vs=V;}if(S.gp&&S.gp.gid>=i)S.gp.gid=S.gp.gid===i?-1:S.gp.gid-1;}
/* teams left without a game that night find each other. Slots are the games we're free to rewrite */
function schFix(d,L,slots,P){const ok=(a,b)=>a!==b&&T(a).conf!==T(b).conf&&!P.has(schKey(a,b)),put=(g,a,b)=>{const hi=T(a).pr>=T(b).pr?a:b,lo=hi===a?b:a,w=R()<.75;P.add(schKey(a,b));return g?schSet(g,w?hi:lo,w?lo:hi):addGame(d,w?hi:lo,w?lo:hi,{});};
 L=L.filter(x=>x!==null&&x!==undefined);
 if(L.length===2){const [x,z]=L;if(ok(x,z)){put(slots.shift(),x,z);L=[];}
  else{let b=null,bd=1e9;S.games.forEach(g=>{if(g.d!==d||!schFreeO(g)||slots.includes(g)||g.h===S.user||g.a===S.user||[x,z].some(t=>t===g.h||t===g.a))return;for(const [p,q] of [[g.h,g.a],[g.a,g.h]])if(ok(x,p)&&ok(z,q)){const v=Math.abs(T(x).pr-T(p).pr)+Math.abs(T(z).pr-T(q).pr);if(v<bd){bd=v;b=[g,p,q];}}});if(b){P.delete(schKey(b[1],b[2]));put(b[0],x,b[1]);put(slots.shift(),z,b[2]);L=[];}}}
 L.forEach(x=>{const on=new Set([S.user]);S.games.forEach(g=>{if(g.d===d&&!slots.includes(g)){on.add(g.h);on.add(g.a);}});if(d>=4&&d<=6)S.mte.forEach(m=>m.t.forEach(t=>on.add(t)));if(on.has(x))return;const w=S.teams.filter(t=>!on.has(t.id)&&ok(x,t.id)).sort((a,b)=>Math.abs(a.pr-T(x).pr)-Math.abs(b.pr-T(x).pr))[0];if(w)put(slots.shift(),x,w.id);});
 slots.forEach(schDrop);thPlanAll.s=null;}
/* put a school on your schedule that night. Whoever lost a game because of it gets a new one */
function schBook(d,oid,o){const u=S.user,cur=schAt(d,u),gy=schAt(d,oid),P=schPairs(),L=[];if(cur){schVis(cur);P.delete(schKey(cur.h,cur.a));L.push(schOth(cur,u));}if(gy&&gy!==cur){P.delete(schKey(gy.h,gy.a));L.push(schOth(gy,oid));}
 const g=cur||gy||addGame(d,u,oid,{});schSet(g,o.h===u?u:oid,o.h===u?oid:u,{k:o.k,n:o.k==="ntl"?1:0,u,...(o.fee?{fee:o.fee}:{}),...(o.qv?{qv:o.qv}:{})});P.add(schKey(u,oid));schFix(d,L,[cur,gy].filter(x=>x&&x!==g),P);return schAt(d,u);}
function schClear(d){const cur=schAt(d,S.user);if(!cur)return;const x=schOth(cur,S.user),P=schPairs();P.delete(schKey(cur.h,cur.a));schVis(cur);schFix(d,[x],[cur],P);}
const schOff=()=>{const E=schIn(),o=[];for(let d=0;d<SCN;d++)if(!(E&&d>=4&&d<=6)&&!schAt(d,S.user))o.push(d);return o;};
/* ---- who would say yes. Bigger schools buy games from smaller ones, equals trade trips */
const SCV=["msg","bk","phi","bos","dc","clt","atl","nsh","lou","ind","chi","det","cle","pit","kc","dal","hou","sat","den","slc","lv","phx","lax","sf","sea","pdx","orl","tpa","mem","stl","okc","oma","mke","msp","bhm","gvl","ral","nwk"];
function schSite(u,o){const a=tmXY(u),b=tmXY(o),x=(a[0]+b[0])/2,y=(a[1]+b[1])/2,own=new Set([u,o].map(t=>(ARENAS[t.name]||[])[0])),L=SCV.filter(k=>!own.has(NV[k][0])).sort((p,q)=>Math.hypot((NV[p][4]-x)*69,(NV[p][5]-y)*54)-Math.hypot((NV[q][4]-x)*69,(NV[q][5]-y)*54));return L[Math.floor(schH(u.id,o.id,"v")*3)]||"chi";}
const SCF={msg:["12305e","f08a24"],bk:["15171d","c9ccd3"],lv:["2a1840","e6b84a"],phx:["2f1a45","f08a24"]};
const schQv=k=>{const c=cty(NV[k][1]),C=SCF[k]||["14283f","d9a441"];return {v:k,l:[c.length>13?c.split(" ")[0]:c,"SHOWCASE"],c:C,m:"star",t:`${NV[k][1].split(",")[0]} Showcase`,p:"",b1:c,b2:"SHOWCASE"};};
const sch5=v=>Math.round(v/5)*5;
function schYes(d,k){const u=T(S.user),P=u.pr,mine=new Set(),cur=schAt(d,S.user),ev=new Set();S.games.forEach(g=>{if(!g.c&&(g.h===u.id||g.a===u.id))mine.add(schOth(g,u.id));});if(d>=4&&d<=6)S.mte.forEach(m=>m.t.forEach(t=>ev.add(t)));const busy=new Set();S.games.forEach(g=>{if(g.d===d&&!schFreeO(g)){busy.add(g.h);busy.add(g.a);}});
 const out=[];S.teams.forEach(t=>{if(t.id===u.id||t.conf===u.conf||mine.has(t.id)||ev.has(t.id)||busy.has(t.id))return;const g=t.pr-P,j=schH(u.id,t.id,k);let o=null;
  if(k==="buy"){if(!pw(t)&&t.pr<=(pw(u)?Math.max(48,Math.min(58,P-10)):Math.min(58,P-10))&&j<.9)o={h:u.id,fee:sch5(48+clamp(t.pr-22,0,36)*1.1+(P>=75?12:P>=60?5:-8))};}
  else if(k==="pay"){if(!pw(u)&&g>=10&&t.pr>=(pw(t)?50:60)&&j<.8)o={h:t.id,fee:sch5(48+clamp(P-22,0,36)*1.1+(t.pr>=75?12:5))};}
  else if(k==="ntl"){if(P>=58&&t.pr>=58&&Math.abs(g)<=20&&j<.5||P>=44&&t.pr>=44&&Math.abs(g)<=9&&j<.2)o={h:schH(u.id,t.id,"s")<.5?u.id:t.id,qv:1};}
  else if(pw(u)&&pw(t)&&j<.4||Math.abs(g)<=10&&j<.72||g>10&&g<=18&&j<.28||g<-10&&g>=-16&&j<.6)o={h:g>6?t.id:g<-6?u.id:schH(u.id,t.id,"f")<.5?u.id:t.id};
  if(o){o.k=k;o.o=t;if(o.qv)o.qv=schQv(schSite(u,t));o.r=teamOvr(t);o.q=schQuad(o.r.rk,k==="ntl"?"n":o.h===u.id?"h":"a");out.push(o);}});return out;}
const pw=t=>POWERC.has(t.conf);
const schQuad=(r,w)=>{const c={h:[30,75,160],n:[50,100,200],a:[75,135,240]}[w];return r<=c[0]?1:r<=c[1]?2:r<=c[2]?3:4;};
const schQ=g=>{const o=T(schOth(g,S.user));return schQuad(teamOvr(o).rk,g.n?"n":g.h===S.user?"h":"a");};
/* ---- the staff's version */
const SCM={A:{tough:[.25,.4,.35,0],balanced:[.58,.24,.18,0],soft:[.9,.1,0,0]},B:{tough:[.15,.45,.3,.1],balanced:[.45,.4,.15,0],soft:[.75,.25,0,0]},C:{tough:[0,.45,.1,.45],balanced:[.2,.55,0,.25],soft:[.45,.5,0,.05]},D:{tough:[0,.35,0,.65],balanced:[.05,.65,0,.3],soft:[.1,.8,0,.1]}},SCT=["buy","hh","ntl","pay"];
function schAuto(st){st=SCM.A[st]?st:"balanced";const P=T(S.user).pr,E=schIn(),D=[];for(let d=0;d<SCN;d++){if(E&&d>=4&&d<=6)continue;const g=schAt(d,S.user);if(!g||!g.c&&!g.ev&&g.k!=="ret")D.push(d);}if(!D.length)return;
 const M=SCM[P>=75?"A":P>=60?"B":P>=45?"C":"D"][st],n=D.length,ct=M.map(x=>Math.floor(x*n));const rm=M.map((x,i)=>[x*n-ct[i],i]).sort((a,b)=>b[0]-a[0]);for(let i=0;ct.reduce((a,b)=>a+b,0)<n;i++)ct[rm[i%4][1]]++;
 const K=ct.flatMap((c,i)=>Array(c).fill(SCT[i])),soft=K.filter(k=>k==="buy"),rest=shuffle(K.filter(k=>k!=="buy")),pl={};D.forEach(d=>{pl[d]=(d<2||(S.inv||[]).length&&!E&&d>=4&&d<=6)&&soft.length?soft.pop():null;});const L9=shuffle(rest.concat(soft));D.forEach(d=>{if(!pl[d])pl[d]=L9.pop();});
 const tg={buy:()=>({tough:50,balanced:42,soft:32})[st]+ri(-7,7),hh:()=>P+({tough:6,balanced:0,soft:-8})[st]+ri(-5,5),ntl:()=>P+({tough:8,balanced:2,soft:-6})[st]+ri(-5,5),pay:()=>P+({tough:36,balanced:26,soft:16})[st]+ri(-7,7)};
 let hm=0,aw=0;D.forEach(d=>{for(const k of [pl[d],"hh","buy","pay","ntl"]){let L=schYes(d,k);if(!L.length)continue;const w=tg[k]();if(k==="hh"){const f=L.filter(o=>(o.h===S.user)===(hm<=aw));if(f.length>3)L=f;}L.sort((a,b)=>Math.abs(a.o.pr-w)-Math.abs(b.o.pr-w));const o=L[Math.floor(R()*Math.min(5,L.length))];if(k==="hh")o.h===S.user?hm++:aw++;schBook(d,o.o.id,o);return;}});}
/* trips you still owe, and trips owed to you */
const schCarry=()=>(S.games||[]).filter(g=>g.k==="hh"&&g.u!==undefined).map(g=>({u:g.u,h:g.a,a:g.h}));
/* ---- invitations. They come to you, you can't ask for one */
function schInvites(){S.inv=[];const u=T(S.user),H=S.mteY||(S.mteY={}),sc=t=>t.pr+((t.lrd||0)>0?3+t.lrd*2:t.lrd===0?2:0),rk=1+S.teams.filter(t=>sc(t)>sc(u)).length,x=R(),n=rk<=30?(x<.75?3:2):rk<=60?(x<.35?3:2):rk<=100?(x<.55?2:1):rk<=150?(x<.15?2:x<.75?1:0):rk<=230?(x<.3?1:0):(x<.07?1:0);if(!n)return;
 const big=["Players Era Festival","Maui Invitational","Battle 4 Atlantis"],lo=["Charleston Classic","Arizona Tip-Off"],w=e=>(big.includes(e)?rk<=30?3:rk<=60?1.4:rk<=100?.35:.06:lo.includes(e)?rk<=30?.4:rk<=60?1:2:rk<=30?1.2:rk<=100?1.6:1);
 const L=S.mte.filter(m=>!(H[m.name]>S.year-4)).map(m=>[Math.pow(R(),1/w(m.name)),m.name]).sort((a,b)=>b[0]-a[0]).slice(0,n);S.inv=L.map(e=>({ev:e[1],st:0}));}
/* who steps aside if you say yes: one school per league, so yours if it's there, or the closest match */
const schOut=m=>{const u=T(S.user);return m.t.map(T).find(t=>t.conf===u.conf)||m.t.map(T).sort((a,b)=>Math.abs(a.pr-u.pr)-Math.abs(b.pr-u.pr))[0];};
function schAccept(ev){const m=S.mte.find(x=>x.name===ev),v=(S.inv||[]).find(x=>x.ev===ev);if(!m||!v||v.st||!schOpen()||schIn())return;const u=S.user,x=schOut(m).id;S.inv.forEach(z=>{if(!z.st)z.st=z===v?1:2;});(S.mteY||(S.mteY={}))[ev]=S.year;
 const cur=[4,5,6].map(d=>schAt(d,u));m.t=keySort(m.t.filter(t=>t!==x).concat([u]).map(T),t=>t.pr).map(t=>t.id);[[0,7],[3,4],[1,6],[2,5]].forEach(([a,b],i)=>schSet(G(m.g1[i]),m.t[a],m.t[b],{n:1,ev:m.name}));
 cur.forEach((g,i)=>{const P=schPairs();if(g){schVis(g);P.delete(schKey(g.h,g.a));schFix(4+i,[x,schOth(g,u)],[g],P);}else schFix(4+i,[x],[],P);});
 thPlanAll.s=null;news(`✈️ ${T(u).name} is headed to the ${schEvN(ev)} in ${evCity({n:1,ev,id:"m"+ev,h:0})} for Feast Week.`);}
function schDecline(ev){const v=(S.inv||[]).find(x=>x.ev===ev);if(v&&!v.st)v.st=2;}
function schLetter(){if(S.qm)return;const n=(S.inv||[]).length,u=T(S.user);inboxAdd("Schedule","Your schedule is ready to look over",`The staff built a ${S.sched&&S.sched!=="balanced"?S.sched:"balanced"} non-league schedule. Trade any game you don't like before opening night. ${u.conf} games, TV events, yearly rivals and return trips stay put.`);if(n)inboxAdd("Schedule",n>1?`${n} tournaments invited you for Feast Week`:`You're invited to the ${schEvN(S.inv[0].ev)}`,`${S.inv.map(v=>schEvN(v.ev)).join(", ")}. Say yes to ${n>1?"one":"it"} or stay home. They need an answer before your first game.`);}
/* you can't tip off with a tournament waiting on you */
function schGate(){if(!schPend())return false;UI.modal=schInvView(1);render();return true;}
/* ---- how hard it is, next to everybody else's */
function schSos(){const s={},n={};S.games.forEach(g=>{if(g.c||g.d>=SCN)return;s[g.h]=(s[g.h]||0)+STR[g.a];n[g.h]=(n[g.h]||0)+1;s[g.a]=(s[g.a]||0)+STR[g.h];n[g.a]=(n[g.a]||0)+1;});const v=id=>n[id]?s[id]/n[id]:0,me=v(S.user);return 1+S.teams.filter(t=>t.id!==S.user&&v(t.id)>me).length;}
function schSum(){const L=userGames().filter(g=>g.d<SCN),h=L.filter(g=>!g.n&&g.h===S.user).length,n=L.filter(g=>g.n).length,f=L.reduce((a,g)=>a+(g.k==="pay"?g.fee:g.k==="buy"?-g.fee:0),0);return {h,n,a:L.length-h-n,f,q:L.filter(g=>schQ(g)===1).length,s:schSos(),L};}
/* ---- what you see */
function schBar(){if(!schOpen())return "";const z=schSum(),st=S.sched||"balanced",iv=S.inv||[],pn=iv.filter(v=>!v.st).length,cell=(b,t)=>`<div><b>${b}</b><span>${t}</span></div>`,E=schIn();
 return `<div class="scb"><div class="scb-k">${cell(scOrd(z.s),"toughest in D1")}${cell(z.q,"Quad 1 chances")}${cell(`${z.h}-${z.a}-${z.n+(E?2:0)}`,"home, road, neutral")}${cell((z.f<0?"−":z.f>0?"+":"")+money(Math.abs(z.f)),"game fees")}</div><div class="scb-r"><span>Build me a new one</span>${[["tough","Tough"],["balanced","Balanced"],["soft","Soft"]].map(([k,l])=>`<button class="${st===k?"on":""}" data-act="schr" data-v="${k}">${l}</button>`).join("")}${iv.length?`<button class="iv${pn?" hot":""}" data-act="schi">${pn?`${pn} tournament invitation${pn>1?"s":""}`:"Tournament invitations"}</button>`:""}</div><p>Pick any non-league game to change it. They lock on opening night.</p></div>`;}
const schLockI='<svg class="sclk" viewBox="0 0 24 24" aria-label="Set"><path d="M7 11V8a5 5 0 0 1 10 0v3" fill="none" stroke="currentColor" stroke-width="2.4"/><rect x="5" y="11" width="14" height="9.5" rx="1.6" fill="currentColor"/></svg>';
/* dates with nothing on them, and the later rounds of your tournament */
function schExtra(){const o=[],E=schIn();if(schOpen())schOff().forEach(d=>o.push({d,id:"o"+d,x9:1}));if(E&&S.phase==="season")[5,6].forEach(d=>{if(!schAt(d,S.user)&&S.day<=d)o.push({d,id:"t"+d,x9:2});});return o;}
const schXRow=(g,on)=>{const E=schIn(),o=g.x9===2&&E?evInfo({n:1,ev:E.name,id:"m"+E.name,h:0}):null;return cxRow("gm",g.id,on,`<span class="w4">${dateOf(g.d)}</span><i class="at"></i>${o?evTag(o,30):'<i class="scx"></i>'}<div class="grow"><b class="mu">${o?"To be decided":"Open date"}</b><span>${o?`${esc(schEvN(E.name))}, ${g.d===5?"second":"last"} game`:"Nobody on the schedule"}</span></div>`,"");};
function schXPane(id){const d=+id.slice(1),E=schIn();if(id[0]==="t"&&E)return `<div class="cx-evh">${evHead(E.name)}</div><div class="cx-p" data-sc="gmd"><p class="cx-nt">Everybody plays three games. Win and you see another winner.</p><div class="cx-by"><button class="cx-bt pri" data-act="cxn" data-v="games|games|events" data-pb="s" data-pl="See the bracket">See the bracket</button></div></div>`;
 return `${cxH(dateOf(d),"Open date")}<div class="cx-p" data-sc="gmd"><p class="cx-nt">A night off. Your guys get rest, but you lose a chance to help your resume.</p><div class="cx-by"><button class="cx-bt pri" data-act="schd" data-v="${d}" data-pb="s" data-pl="Find a game">Find a game</button></div></div>`;}
/* under the matchup on the schedule page */
function schPane(g){if(g.d>=SCN)return "";const t=schDeal(g),w=schOpen()?schWhy(g):"";return (t||w?`<p class="cx-nt scd">${w&&w!==t?schLockI+esc(w)+(t&&g.k!=="ret"?" "+esc(t):""):esc(t)}</p>`:"")+(schOpen()?`<p class="cx-nt">A win here is likely a <b>Quad ${schQ(g)}</b> win.</p>`:"");}
const schBtn=(g,nx)=>schOpen()&&g.d<SCN&&!schWhy(g)?`<button class="cx-bt${nx?"":" pri"}" data-act="schd" data-v="${g.d}" ${nx?"":'data-pb="s" data-pl="Change it"'}>Change this game</button>`:"";
/* the market: who would play you that night */
const SCL={buy:["Home game","You pay a smaller school to come to you. No trip back."],hh:["Home-and-home","Two years, one game at each place. The bigger school usually hosts first."],ntl:["Neutral site","One game in a big building. Good for the resume."],pay:["Road game for pay","A bigger school pays you to come play there."]};
function schPick(d){const q=UI.scq&&UI.scq.d===d?UI.scq:(UI.scq={d,k:null,s:"best"}),cur=schAt(d,S.user),c=cur?T(schOth(cur,S.user)):null,A=SCT.map(k=>[k,schYes(d,k)]).filter(x=>x[1].length);if(!A.some(x=>x[0]===q.k))q.k=(A[0]||["buy"])[0];
 let L=((A.find(x=>x[0]===q.k)||[0,[]])[1]).slice();const u=T(S.user),xy=tmXY(u),far=o=>{const b=tmXY(o.o);return Math.hypot((b[0]-xy[0])*69,(b[1]-xy[1])*54);};L.sort(q.s==="easy"?(a,b)=>b.r.rk-a.r.rk:q.s==="near"?(a,b)=>far(a)-far(b)||a.r.rk-b.r.rk:(a,b)=>a.r.rk-b.r.rk);
 const sg=(act,L9,v)=>`<div class="seg">${L9.map(([k,l])=>`<button class="${k===v?"on":""}" data-act="${act}" data-v="${k}" data-d="${d}">${l}</button>`).join("")}</div>`,nOff=schOff().length;
 UI.modal=`<h3>${dayDate(d).toLocaleDateString("en-US",{weekday:"long",month:"long",day:"numeric"})}</h3><p class="sm muted" style="margin:2px 0 10px">${c?`Right now: ${cur.n?"":cur.h===S.user?"":"at "}${esc(c.name)}${cur.n?" on a neutral floor":cur.h===S.user?" at home":""}.`:"Nothing on this date."} These schools would say yes.</p>${sg("schk",A.map(x=>[x[0],SCL[x[0]][0]]),q.k)}<p class="sm muted" style="margin:8px 0">${SCL[q.k][1]}</p>${sg("schs",[["best","Best teams"],["easy","Easiest"],["near","Closest"]],q.s)}
 <div class="list scl">${L.slice(0,60).map(o=>{const rk=rankOf(o.o.id),h=o.h===S.user;return `<button class="li" data-act="schb" data-v="${o.o.id}" data-d="${d}">${badge(o.o,32)}<div class="grow"><div>${rk?`<span class="muted sm num">${rk}</span> `:""}<b>${esc(o.o.name)}</b></div><div class="sm muted">${esc(o.o.conf)} · ${esc(venueOf(o.o).city||"")}</div></div><div class="scw"><b>${o.k==="buy"?`You pay ${money(o.fee)}`:o.k==="pay"?`You get ${money(o.fee)}`:o.k==="ntl"?esc(NV[o.qv.v][1].split(",")[0]):h?"Here first":"There first"}</b><span>Quad ${o.q}</span></div>${tmBox(o.r.o)}</button>`;}).join("")||'<div class="li sm muted">Nobody at your level has this date open.</div>'}</div>
 ${cur?`<div class="btns"><button class="btn" data-act="scho" data-v="${d}" ${nOff>=3?"disabled":""}>${nOff>=3?"Three open dates is the most you can have":"Leave this date open"}</button></div>`:""}`;render();}
function schInvView(gate){const L=S.inv||[],E=schIn();return `<h3>${L.length>1?"Feast Week invitations":"A Feast Week invitation"}</h3><p class="sm muted" style="margin:2px 0 12px">${gate?"Give them an answer before you tip off. ":""}${E?`You're playing in the ${esc(schEvN(E.name))}.`:L.some(v=>!v.st)?`Three games in a few days, ${dateOf(4)} to ${dateOf(6)}, and answers are final. Say no and you keep your regular games that week.`:"You're keeping your regular games this year."}</p>
 ${L.map(v=>{const m=S.mte.find(x=>x.name===v.ev);if(!m)return "";const x=v.st===1?null:schOut(m),F=m.t.filter(t=>!x||t!==x.id).map(T).filter(t=>t.id!==S.user).sort((a,b)=>teamOvr(b).o-teamOvr(a).o);return `<div class="panel sci${v.st===2?" no":""}"><div class="sci-h">${evHead(v.ev)}<h4>${esc(schEvN(v.ev))}</h4></div><div class="sci-f">${F.map(t=>{const r=rankOf(t.id);return `<span>${badge(t,24)}${r?`<em>${r}</em>`:""}${esc(t.name)}<i>${teamOvr(t).o}</i></span>`;}).join("")}</div>${v.st?`<p class="sm" style="margin:8px 0 0"><b>${v.st===1?"You're in.":"You said no."}</b></p>`:`<div class="btns"><button class="btn pri" data-act="scha" data-v="${esc(v.ev)}">Accept</button><button class="btn" data-act="schx" data-v="${esc(v.ev)}">Decline</button></div>`}</div>`;}).join("")}${L.some(v=>!v.st)?"":`<div class="btns"><button class="btn pri" data-act="close">Done</button></div>`}`;}
/* after a change, land back on the same date */
function schBack(d,msg){const g=schAt(d,S.user);(UI.cs||(UI.cs={})).gm=g?g.id:"o"+d;UI.modal=null;UI.cxF=1;save();render();if(msg)toast(msg);}
document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-act^=sch]");if(!b||!S||b.disabled)return;const a=b.dataset.act,v=b.dataset.v;if(!/^sch[dksbroiax]$/.test(a)||!schOpen())return;const foc=()=>setTimeout(()=>{const e=document.querySelector(".modal .seg .on");if(e&&GP.use)gpFocus({e},1);},0);
 if(a==="schd"){const g=schAt(+v,S.user),w=g?schWhy(g):"";if(w){if(/invitation/.test(w)){UI.modal=schInvView();render();}else toast(w);return;}schPick(+v);}
 else if(a==="schk"||a==="schs"){UI.scq[a==="schk"?"k":"s"]=v;schPick(+b.dataset.d);foc();}
 else if(a==="schb"){const d=+b.dataset.d,o=schYes(d,UI.scq.k).find(x=>x.o.id===+v);if(!o)return;const g0=schAt(d,S.user);if(g0&&schWhy(g0))return;schBook(d,o.o.id,o);schBack(d,`${o.o.name} is on for ${dateOf(d)}`);}
 else if(a==="scho"){schClear(+v);schBack(+v,`${dateOf(+v)} is open`);}
 else if(a==="schr"){S.sched=v;schAuto(v);(UI.cs||(UI.cs={})).gm=(userGames()[0]||{}).id;save();render();toast({tough:"A tougher schedule is in",soft:"A softer schedule is in"}[v]||"A new balanced schedule is in");}
 else if(a==="schi"){UI.modal=schInvView();render();}
 else if(a==="scha"||a==="schx"){a==="scha"?schAccept(v):schDecline(v);save();if(schPend())UI.modal=schInvView();else if(a==="scha"){UI.modal=schInvView();}else UI.modal=null;render();}});
