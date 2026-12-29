/* ============ the full screen menus: five pages, tabs under each, a button bar at the bottom. Computers only, phones keep the scrolling one ============ */
const CXP=[["home","Home",[["home","Dashboard"],["inbox","Inbox"],["news","News"]]],
 ["team","Team",[["roster","Roster"],["rot","Rotation"],["dev","Development"],["tstats","Stats"],["unif","Uniforms"],["kicks","Shoes"]]],
 ["rec","Recruiting",[["recruit|rec|board","Big Board"],["recruit|rec|hs","Prospects"],["recruit|rec|needs","Team Needs"],["recruit|rec|com","Commitments"],["recruit|rec|cls","Top Classes"],["recruit|rec|portal","Portal"],["scout","Scouts"]]],
 ["season","Season",[["games|games|sched","Schedule"],["cal","Calendar"],["rank|rank|conf","Standings"],["rank|rank|top","Rankings"],["games|games|bracket","Brackets"],["games|games|events","Events"],["rank|rank|lead","Leaders"],["rank|rank|aw","Awards"],["players","Players"]]],
 ["prog","Program",[["prog","Overview"],["coach","Coach"],["staff","Staff"],["fin","Finances"],["board","Board"],["court","Arena"],["legacy","History"],["tools","Rosters"]]]];
const cxPref=()=>{if(UI.cx9===undefined)UI.cx9=lsGet("hdCx")!=="0";return UI.cx9;};
const cxOn=()=>!!(S&&S.teams&&!S.qm&&S.user!==undefined&&S.user>=0&&cxPref()&&innerWidth>=1000&&innerHeight>=480);
function cxSize(){const r=document.documentElement,on=r.classList.contains("cx");r.style.fontSize=on?clamp(Math.min(innerWidth/90,innerHeight/50),11.6,30).toFixed(2)+"px":"";}
/* which page is this? Older buttons still say things like "office", so send those somewhere sensible */
function cxLoc(){let t=UI.tab;if(t==="office")t=S.phase==="off"?"staff":"prog";const sg={recruit:UI.seg.rec||(S.phase==="off"&&S.step===3?"portal":"board"),games:UI.seg.games||"sched",rank:UI.seg.rank||"top"};let k=t;
 if(t==="recruit"){if(S.phase==="off"&&S.step===3&&!UI.cxRp){UI.cxRp=1;sg.recruit="portal";UI.seg.rec="portal";}k="recruit|rec|"+sg.recruit;}else if(t==="games")k="games|games|"+(["ct","nit"].includes(sg.games)?"bracket":sg.games);else if(t==="rank"){if(sg.rank==="hist"){k="legacy";UI.seg.lg="alm";UI.tab="legacy";}else k="rank|rank|"+(["tm","net"].includes(sg.rank)?"top":sg.rank);}
 if(!(S.phase==="off"&&S.step===3))UI.cxRp=0;
 for(let i=0;i<CXP.length;i++){const j=CXP[i][2].findIndex(s=>s[0]===k);if(j>=0)return [i,j,k];}return [0,0,"home"];}
function cxGo(k){const [t,n,v]=k.split("|");UI.tab=t;if(n)UI.seg[n]=v;UI.modal=null;UI.mopen=null;UI.cxNew=1;render();}
const cxCol=t=>{const c=lum(t.c1)>.80&&lum(t.c2)<.80?t.c2:t.c1;return [c,lum(c)>.30?"#0b0f16":"#fff",kMul(c,lum(c)>.30?.42:.62)];};
const cxVar=t=>{const [c,i,d]=cxCol(t);return `--t:#${c};--i:${i};--d:#${d}`;};
const cxNick=t=>NICKS[t.name]||"";
const cxG=(p,k)=>`<kbd class="pk p-${p}">${gpName(p)}</kbd>${k?`<kbd class="kk">${k}</kbd>`:""}`;
const cxH=(t,r)=>`<div class="cx-h"><h2>${t}</h2>${r?`<span>${r}</span>`:""}</div>`;
const cxBar=(v,c)=>`<div class="cx-b${c?" "+c:""}"><i style="width:${clamp(v,0,100)}%"></i></div>`;
const cxKv=(L)=>`<div class="cx-kv">${L.map(([k,v])=>`<div><b>${v}</b><span>${k}</span></div>`).join("")}</div>`;
const cxE=t=>`<p class="cx-e">${t}</p>`;
/* take one of the older long pages and lay its sections out side by side */
function cxCols(h,w){const t=document.createElement("template");t.innerHTML=h;const out=[];let cur=null;[...t.content.childNodes].forEach(n=>{if(n.nodeType===3&&!n.textContent.trim())return;if(n.nodeName==="H2"||!cur){cur=document.createElement("section");cur.className="cx-s";out.push(cur);}cur.appendChild(n);});return `<div class="cx-p cx-o" data-sc="a"><div class="cx-cols" style="--w:${w||26}rem">${out.map(s=>s.outerHTML).join("")}</div></div>`;}
/* a list on the left, whatever you're on shown big on the right */
const CXD={};
function cxPick(k,L,d){const s=UI.cs||(UI.cs={});if(!L.length)return null;let v=s[k];if(v===undefined||!L.some(x=>String(x)===String(v)))v=s[k]=d!==undefined&&L.includes(d)?d:L[0];return L.find(x=>String(x)===String(v));}
const cxRow=(k,v,on,h,c)=>`<button class="cx-r${on?" on":""}${c?" "+c:""}" data-act="cxs" data-k="${k}" data-v="${esc(String(v))}"${on?" data-f0=\"1\"":""}>${h}</button>`;
function cxSplit(l,k,o){o=o||{};return `<div class="cx-2" style="grid-template-columns:${o.g||"minmax(0,1.5fr) minmax(0,1fr)"}"><div class="cx-l">${o.top||""}<div class="cx-p" data-sc="l${k}">${o.th||""}${l}</div>${o.bot||""}</div><div class="cx-d" id="cxd" data-k="${k}">${CXD[k]()}</div></div>`;}
function cxShow(k,v){const s=UI.cs||(UI.cs={});if(String(s[k])===String(v))return;s[k]=v;const d=document.getElementById("cxd");if(!d||d.dataset.k!==k)return;document.querySelectorAll(`.cx-r[data-k="${k}"]`).forEach(e=>{const o=e.dataset.v===String(v);e.classList.toggle("on",o);});d.innerHTML=CXD[k]();cxHints();}
/* ---- the frame */
function cxRender(app){const h=document.documentElement;h.classList.add("cx","fo");cxSize();const [pi,si,key]=cxLoc(),u=T(S.user),r=rankOf(u.id),same=UI.cxKey===key&&!UI.cxNew,keep={};if(same)document.querySelectorAll("#app [data-sc]").forEach(e=>keep[e.dataset.sc]=[e.scrollTop,e.scrollLeft]);const sh=document.querySelector(".modal .sheet"),sy=sh&&UI.modal&&UI.cxM===UI.modal.slice(0,60)?sh.scrollTop:0;UI.cxM=UI.modal?UI.modal.slice(0,60):"";
 UI.cxKey=key;UI.cxNew=0;UI.wide=1;const V={home:cxHome,inbox:cxInbox,news:()=>`<div class="cx-p cx-o cx-news" data-sc="a">${newsView()}</div>`,roster:cxRoster,rot:cxRot,dev:cxDev,tstats:()=>`<div class="cx-p cx-o" data-sc="a">${tstatsView()}</div>`,unif:cxUnif,kicks:()=>`<div class="cx-p cx-o" data-sc="a">${kicksView()}</div>`,"recruit|rec|board":cxBoard,"recruit|rec|hs":cxPros,"recruit|rec|needs":cxNeeds,"recruit|rec|com":cxCom,"recruit|rec|cls":cxCls,"recruit|rec|portal":cxPort,scout:()=>cxCols(scoutView().replace('<h3 style="margin-top:14px">Recent reports</h3>',"<h2>Recent reports</h2>"),34),
  "games|games|sched":cxSched,cal:cxCal,"rank|rank|conf":cxStand,"rank|rank|top":cxRank,"games|games|bracket":cxBrk,"games|games|events":cxEvt,"rank|rank|lead":cxLead,"rank|rank|aw":()=>cxCols(cxH3(awardsView())),players:()=>`<div class="cx-p cx-o" data-sc="a">${playersView()}</div>`,prog:cxProg,coach:cxCoach,staff:()=>cxCols(cxH3(staffPanel()),34),fin:()=>cxCols(finView().replace('<div class="pcols2">','<h2>The books</h2><div class="pcols2">'),34),board:()=>cxCols(cxH3(boardView()),34),court:cxCourt,legacy:cxLeg,tools:cxTools};
 let body="";try{body=V[key]();}catch(e){console.error("page",key,e);body=cxE("This page hit a snag. Try another tab, then come back.");}
 const d=S.phase==="season"?dayDate(Math.min(S.day,LAST)):null,st=(l,v,c)=>`<div class="cx-st${c?" "+c:""}"><span>${l}</span><b>${v}</b></div>`,un=unread();
 app.innerHTML=`<div class="cx-f" style="${cxVar(u)}"><header class="cx-t"><div class="cx-pl">${badge(u,64)}<div><b>${esc(u.name)}</b><span>${esc(u.conf)} · ${S.year}-${String((S.year+1)%100).padStart(2,"0")}</span></div></div>
 <nav class="cx-n" aria-label="Pages">${cxG("l2")}${CXP.map(([k,n,L],i)=>`<button class="${i===pi?"on":""}" data-act="cxg" data-v="${i}" aria-current="${i===pi?"page":"false"}"><b>${n}</b></button>`).join("")}${cxG("r2")}</nav>
 <div class="cx-sts">${st("Date",d?d.toLocaleDateString("en-US",{weekday:"short",month:"short",day:"numeric"}):"Offseason")}${st("Record",rec(u))}${st("Conf",`${u.cw}-${u.cl}`)}${st("Rank",r?"No. "+r:"NR",r?"am":"")}</div>
 <button class="cx-ic" data-act="nav" data-v="inbox" aria-label="Inbox, ${un} unread">Inbox${un?`<em>${un}</em>`:""}</button><button class="cx-ic" data-act="cxq" aria-label="Quick menu">Menu</button></header>
 <nav class="cx-u" aria-label="Tabs">${cxG("l1")}${CXP[pi][2].map(([k,n],i)=>`<button class="${i===si?"on":""}" data-act="cxn" data-v="${k}" aria-current="${i===si?"page":"false"}">${n}</button>`).join("")}${cxG("r1")}<div class="cx-uc">${cxCtx(pi,key)}</div></nav>
 <main class="cx-m" data-key="${key}">${body}</main><footer class="cx-ft" id="cxft" aria-hidden="true"></footer></div>${UI.modal?`<div class="modal" data-act="close"><div class="sheet" role="dialog" aria-modal="true" data-stop="1"><button class="xbtn" data-act="close" aria-label="Close">✕</button>${UI.modal}</div></div>`:""}`;
 if(!UI.modal&&!document.querySelector("#app .cx-m [data-f0]")){const e=[...document.querySelectorAll("#app .cx-m button,#app .cx-m select,#app .cx-m input")].find(x=>!x.disabled&&x.offsetParent&&!/^(fire|hire|facup|nildrive|skill|takejob|step|rs|newgame|renew|tix)$/.test(x.dataset.act||""))||document.querySelector("#app .cx-u .on");if(e)e.dataset.f0="1";}
 for(const k in keep){const e=document.querySelector(`#app [data-sc="${k}"]`);if(e){e.scrollTop=keep[k][0];e.scrollLeft=keep[k][1];}}if(sy){const e=document.querySelector(".modal .sheet");if(e)e.scrollTop=sy;}
 if(!same||UI.cxF){UI.cxF=0;GP.el=null;GP.key="";if(!UI.modal){const f=document.querySelector("#app [data-f0]");if(f){const p=f.closest(".cx-p");if(p&&f.matches(".cx-r")){const a=f.getBoundingClientRect(),b=p.getBoundingClientRect();if(a.bottom>b.bottom||a.top<b.top)p.scrollTop+=a.top-b.top-b.height*.3;}if(GP.use||UI.ckb)gpFocus({e:f});}}}
 else if(UI.ckb&&!GP.use&&GP.key)gpRing();
 cxHints();}
const cxH3=h=>h.replace(/<h3( style="[^"]*")?>/g,"<h2>").replace(/<\/h3>/g,"</h2>");
/* the numbers that matter for the page you're on, up by the tabs */
function cxCtx(pi,key){const c=(l,v,k)=>`<span class="${k||""}">${l}<b>${v}</b></span>`;if(pi===2&&S.phase==="season")return c("Points",`${S.pts}<i>/${ptsPerWeek()}</i>`,S.pts?"am":"")+c("Scholarships",schAvail())+c("Visits",S.cv)+c("Offers",S.recruits.filter(r=>r.off&&r.to===null).length)+c("Commits",myCommits().length);
 if(key==="recruit|rec|portal"&&S.phase==="off")return c("NIL left",money(S.nil),"am")+c("Roster spots",Math.max(0,15-T(S.user).roster.length-myCommits().length));
 if(pi===1){const v=teamOvr(T(S.user));return c("Overall",v.o,"am")+c("Offense",v.a)+c("Defense",v.d)+c("National","No. "+v.rk);}
 if(pi===4)return c("Job security",Math.round(S.coach.sec))+c("Budget",money(finInit().bal))+c("Fan interest",Math.round((fanInit(),S.fan)));return "";}
/* the button bar: what the buttons do right where you are */
function cxHints(){const f=document.getElementById("cxft");if(!f)return;const M=!!UI.modal,L=[["x","Enter","Select"],["o","Esc",M?"Close":"Back"]];if(!M){document.querySelectorAll("#app [data-pb]").forEach(e=>{if(e.disabled||!e.offsetParent)return;const k=e.dataset.pb;if(!L.some(x=>x[0]===k))L.push([k,{s:"F",t:"V"}[k],e.dataset.pl||e.textContent.trim()]);});L.push(["l1r1","Q E","Tabs"],["l2r2","1-5","Pages"],["cr","M","Quick menu"]);}
 f.innerHTML=`<div class="cx-fl">${esc(cxStat())}</div>`+L.map(([p,k,t])=>`<span>${p.length>3?`<kbd class="pk">${gpName(p.slice(0,2))}</kbd><kbd class="pk">${gpName(p.slice(2))}</kbd>${k.split(" ").map(z=>`<kbd class="kk">${z}</kbd>`).join("")}`:cxG(p,k)}${t}</span>`).join("");}
function cxStat(){const g=nextUserGame();if(S.phase!=="season")return "Offseason: "+STEPS[S.step];if(!g)return "No game on the schedule";const o=T(g.h===S.user?g.a:g.h);return `Next: ${g.n||g.h===S.user?"vs":"at"} ${o.name}, ${dateOf(g.d)}`;}
/* the pre-game screen, side by side */
function cxWide(){if(!cxOn()&&!(S&&S.qm&&innerWidth>=1000))return;const m=UI.modal,a=m.indexOf('<div class="sm muted" style="margin-top:8px">Minutes per half</div>'),b=m.indexOf('<button class="btn pri tipoff"'),c=m.indexOf("</button>",b)+9,d=m.lastIndexOf('<button class="btn" data-act="gphelp"');if(a<0||b<a)return;UI.modal=`<div class="cx-su"><div>${m.slice(0,a)}</div><div>${m.slice(a,b)}${d>c?m.slice(d):""}</div></div>${m.slice(b,c)}`;}
/* the quick menu */
function cxQuick(){const b=(a,l,d,v,c)=>`<button class="cx-qk${c?" "+c:""}" data-act="${a}"${v?` data-v="${v}"`:""}><b>${l}</b><span>${d}</span></button>`,g=nextUserGame(),s=S.phase==="season";
 UI.modal=`<div class="cx-qm"><h3>Quick menu</h3><div class="cx-qg">${s&&g?b("arcade","Play the next game","Uniforms, theme night, then tip off","","pri"):""}${s&&g?b("clgo","Coach it live","Call the plays from the bench")+b("watch","Watch it","Follow it play by play")+b("play","Sim it","Straight to the box score")+b("gplan","Game plan","Scout them and set your plan"):""}${s?b("simday","Sim one day","")+b("simweek","Sim a week","")+b("mact","Sim a month","","simmo")+(S.day<=CONFN?b("simto","Sim to the conference tournament","",String(CONFN)):S.day<=CTN?b("simto","Sim to Selection Sunday","",String(CTN)):b("simto","Sim to the end","",String(LAST))):""}${b("nav","Inbox",unread()+" unread","inbox")}${b("fosettings","Settings","Menus, ratings, what pauses the sim")}${b("gphelp","Controls","Buttons for menus and games")}${b("gpfull","Full screen","On or off")}${b("mydyn","My dynasties","Switch or start another")}${b("qm-home","Main menu","Exhibition, tournament, options")}</div></div>`;render();}
/* ---- buttons */
document.addEventListener("click",e=>{const el=e.target.closest&&e.target.closest("[data-act]");if(!el||!S)return;const a=el.dataset.act,v=el.dataset.v,k=el.dataset.k;if(!/^cx/.test(a))return;
 if(a==="cxg"){const P=CXP[+v];cxGo((UI.cxL||(UI.cxL={}))[P[0]]||P[2][0][0]);}
 else if(a==="cxn"){const i=cxLoc()[0];(UI.cxL||(UI.cxL={}))[CXP[i][0]]=v;cxGo(v);}
 else if(a==="cxq")cxQuick();
 else if(a==="cxs"){const on=el.classList.contains("on");if(!on)cxShow(k,v);if(k==="ib")cxRead(+v);if(on&&(GP.use||UI.ckb)){const f=document.querySelector("#cxd button:not(:disabled),#cxd select");if(f)gpFocus({e:f,x:f.getBoundingClientRect().left,y:f.getBoundingClientRect().top},true);}}
 else if(a==="cxw"){UI.cxw=v==="0"?0:(UI.cxw||0)+ +v;render();}
 else if(a==="cxreq"){UI.modal=reqPanel()||"<h3>Nothing waiting</h3>";render();}
 else if(a==="cxb")cxBbAct(k,v==="SEL"?+(UI.cs||{}).bb:+v);
 else if(a==="cxr"){cxRecDo(k,+v);}
 else if(a==="cxp"){UI.cxp=UI.cxp===v?null:v;render();}
 else if(a==="cxf"){UI[k]=v;render();}
 else if(a==="cxdv")cxDvAct(k,+v);
 else if(a==="cxcf"){UI.confView=v;render();}});
document.addEventListener("dblclick",e=>{const r=e.target.closest&&e.target.closest(".cx-r");if(!r||!S)return;const f=document.querySelector("#cxd [data-full]");if(f)f.click();});
document.addEventListener("change",e=>{const el=e.target,a=el.dataset&&el.dataset.act;if(!S||!a||!/^cxq?[a-z]*$/.test(a))return;if(a==="cxdvs"){const D=S.dv||(S.dv={}),p=D[el.dataset.v]||(D[el.dataset.v]=["",""]);p[+el.dataset.k]=el.value;if(p[0]&&p[0]===p[1])p[1]="";if(!p[0]&&p[1]){p[0]=p[1];p[1]="";}if(!p[0]&&!p[1])delete D[el.dataset.v];save();render();}});
let CXT=0;document.addEventListener("input",e=>{if(e.target.id!=="cxq9")return;UI.cxqs=e.target.value;clearTimeout(CXT);CXT=setTimeout(()=>{const c=e.target.selectionStart;render();const n=document.getElementById("cxq9");if(n){n.focus();try{n.setSelectionRange(c,c);}catch(x){}}},220);});
addEventListener("resize",()=>{if(!S||ARC)return;const on=cxOn(),was=document.documentElement.classList.contains("cx");if(on!==was&&!qmScr())render();else cxSize();});
/* moving around with the D-pad or arrow keys: stay in the list you're in and scroll it, and only then jump to the next panel */
function cxAll(root){return [...root.querySelectorAll("button,select,input,a[href],[data-act]")].filter(e=>!e.disabled&&!e.classList.contains("modal")&&!e.dataset.stop&&e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return {e,r,x:r.left+r.width/2,y:r.top+r.height/2};}).filter(c=>c.r.width>5&&c.r.height>5);}
function cxMove(d){if(!GP.el||!GP.el.isConnected||GP.el===document.body){gpRing();return;}const r=GP.el.getBoundingClientRect(),V=d==="u"||d==="d",s=d==="d"||d==="r"?1:-1,pick=L=>{let b=null,bs=1e9;L.forEach(c=>{if(c.e===GP.el||c.e.contains(GP.el)||GP.el.contains(c.e))return;const q=c.r;let pr,of;if(V){pr=s>0?q.top-r.bottom:r.top-q.bottom;of=Math.max(0,q.left-r.right,r.left-q.right)*2+Math.abs(q.left-r.left)*.12;}else{pr=s>0?q.left-r.right:r.left-q.right;of=Math.max(0,q.top-r.bottom,r.top-q.bottom)*3+Math.abs(c.y-(r.top+r.height/2))*.35;}if(pr<-6)return;const z=Math.max(0,pr)+of;if(z<bs){bs=z;b=c;}});return b;};
 if(!V&&GP.el.type==="range"){const e=GP.el,st=Math.max(+e.step||1,Math.round((e.max-e.min)/40));e.value=+e.value+s*st;e.dispatchEvent(new Event("input",{bubbles:true}));e.dispatchEvent(new Event("change",{bubbles:true}));return;}
 const go=(e,sc)=>{const q=e.getBoundingClientRect();gpFocus({e,x:q.left+q.width/2,y:q.top+q.height/2},sc!==0);if(e.matches(".cx-r")){cxShow(e.dataset.k,e.dataset.v);if(e.dataset.k==="ib")cxRead(+e.dataset.v);}},$1=q=>document.querySelector(q);
 const md=GP.el.closest(".modal .sheet"),pn=md||GP.el.closest("[data-sc]"),nv=GP.el.closest(".cx-u")?1:GP.el.closest(".cx-t")?2:0;let b;
 if(!md&&nv){/* up in the menus */if(V){const t=d==="u"?(nv===1?$1(".cx-n .on"):null):nv===2?$1(".cx-u .on"):$1(".cx-m [data-f0]")||$1(".cx-m button:not(:disabled)");if(t)go(t);return;}b=pick(cxAll(GP.el.closest(".cx-u,.cx-t")));if(b)go(b.e,0);return;}
 b=pn?pick(cxAll(pn)):null;if(b&&!V&&Math.max(0,b.r.top-r.bottom,r.top-b.r.bottom)>r.height*.6)b=null;if(b||md){if(b)go(b.e);else if(V)pn.scrollTop+=s*pn.clientHeight*.5;return;}
 const col=GP.el.closest("#cxd,.cx-l,.cx-d,.cx-hl,.cx-hs,.cx-g3 .cx-l")||$1(".cx-m"),vis=gpCands().filter(c=>(!pn||!pn.contains(c.e))&&c.e.closest(".cx-m"));
 if(V){b=pick(vis.filter(c=>col.contains(c.e)&&(!pn||!c.e.closest("[data-sc]")||GP.el.closest("#cxd")||true)));if(b){go(b.e);return;}const y=pn?pn.scrollTop:0;if(pn){pn.scrollTop+=s*pn.clientHeight*.5;if(Math.abs(pn.scrollTop-y)>3)return;}if(d==="u")go($1(".cx-u .on"));return;}
 b=pick(vis);if(!b)return;/* going sideways into a list lands on the row that's showing */if(b.e.matches(".cx-r")){const o=$1(`.cx-r.on[data-k="${b.e.dataset.k}"]`);if(o){go(o);return;}}go(b.e);}
function cxStep(w,n){const [pi,si]=cxLoc();if(w==="page"){const i=(pi+n+CXP.length)%CXP.length,P=CXP[i];cxGo((UI.cxL||(UI.cxL={}))[P[0]]||P[2][0][0]);}else{const L=CXP[pi][2],k=L[(si+n+L.length)%L.length][0];(UI.cxL||(UI.cxL={}))[CXP[pi][0]]=k;cxGo(k);}}
function cxBack(){const sd=document.getElementById("studio");if(sd){const c=sd.querySelector('[data-s="exit"]');if(c)c.click();return;}const x=document.querySelector(".modal .xbtn");if(x){x.click();return;}const d=document.getElementById("cxd");if(d&&GP.el&&d.contains(GP.el)){const o=document.querySelector(".cx-r.on");if(o){const q=o.getBoundingClientRect();gpFocus({e:o,x:q.left,y:q.top},true);return;}}if(UI.tab!=="home")cxGo("home");}
const cxPb=k=>{const e=[...document.querySelectorAll(`#app [data-pb="${k}"]`)].find(x=>!x.disabled&&x.offsetParent);if(e)e.click();};
document.addEventListener("keydown",e=>{if(!document.documentElement.classList.contains("cx")||!S||ARC||e.ctrlKey||e.metaKey||e.altKey)return;const tg=e.target,tx=tg&&/^(INPUT|SELECT|TEXTAREA)$/.test(tg.tagName)&&!/checkbox|radio/.test(tg.type||"");if(e.key==="Escape"){e.preventDefault();if(tx)tg.blur();cxBack();return;}if(tx||document.querySelector(".stu,.tick"))return;
 const d={ArrowUp:"u",ArrowDown:"d",ArrowLeft:"l",ArrowRight:"r"}[e.key],k=e.key.toLowerCase();if(d){e.preventDefault();UI.ckb=1;if(!GP.el||!GP.el.isConnected){const f=document.querySelector(UI.modal?".modal .pri,.modal button:not(.xbtn)":"#app [data-f0]");if(f){gpFocus({e:f,x:0,y:0},true);return;}}cxMove(d);}
 else if(e.key==="Enter"&&GP.el&&GP.el.isConnected&&UI.ckb){if(document.activeElement&&document.activeElement!==document.body&&document.activeElement!==GP.el)return;e.preventDefault();if(GP.el.tagName==="SELECT"||GP.el.tagName==="INPUT"&&GP.el.type!=="checkbox")GP.el.focus();else GP.el.click();}
 else if(UI.modal)return;else if(k==="q"||k==="e"){cxStep("tab",k==="e"?1:-1);}else if(/^[1-5]$/.test(k)){const P=CXP[+k-1];cxGo((UI.cxL||(UI.cxL={}))[P[0]]||P[2][0][0]);}else if(k==="m")cxQuick();else if(k==="f")cxPb("s");else if(k==="v")cxPb("t");});
