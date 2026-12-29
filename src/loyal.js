/* ============ who stays and who goes: old-school rosters ============
   Most players stay four years. They leave for a reason: no path to minutes, a new coach, or they got too good for the level. */
const lvStay=p=>p.yr<4||!!p.rs;
const lvPw=t=>POWERC.has(t.conf)||t.pr>=78;
function lvHeart(p){return ((((p.id||1)*2654435761)>>>0)%1000)/1000;}
/* the draft board: everybody in college, best prospect first */
let LVB=null,LVK="";
function lvBoard(){const k=S.slot+"|"+S.year+"|"+S.phase+"|"+S.day+"|"+S.step+"|"+S.user;if(LVB&&LVK===k)return LVB;const a=[];S.teams.forEach(t=>t.roster.forEach(p=>{if(p.ovr>=70)a.push([p.id,p.ovr+(p.pot-p.ovr)*.4+(4-Math.min(4,p.yr))*1.2]);}));a.sort((x,y)=>y[1]-x[1]);LVB=new Map(a.slice(0,100).map((e,i)=>[e[0],i+1]));LVK=k;return LVB;}
/* go = declares and that's that, tst = puts his name in to hear what they say, lv = chance he stays in after testing */
function lvNba(p,t){const pk=lvBoard().get(p.id)||0;if(!pk||!lvStay(p))return {pk,go:0,tst:0,lv:0,all:0};
 let k=1.24-.5*lvHeart(p)+(p.yr>=3?.12:0);
 if(S&&t&&t.id===S.user){k*=1-clamp((moodOf(p)-65)/160,-.2,.2);if(((S.nilDeals||{})[p.id]||0)>=nilAskOf(p))k*=.85;if(p.ret)k*=.5;}
 const b=pk<=5?[.86,.08,.55]:pk<=14?[.6,.24,.46]:pk<=20?[.32,.4,.4]:pk<=30?[.14,.46,.34]:pk<=45?[0,.42,.15]:pk<=60?[0,.24,.07]:pk<=90?[0,.07,.02]:[0,0,0],go=clamp(b[0]*k,0,.95),tst=Math.min(1-go,b[1]*(pk>30?clamp(k,.7,1.3):1)),lv=clamp(b[2]*k,0,.9);
 return {pk,go,tst,lv,all:go+tst*lv};}
const lvPk=pk=>pk<=5?"a top-five pick":pk<=14?"a lottery pick":pk<=22?"a mid first-round pick":pk<=30?"a late first-round pick":pk<=45?"an early second-round pick":pk<=60?"a late second-round pick":"";
/* the position a team is shortest at, if it's really short */
function lvPos(t,c){const h={G:0,W:0,B:0};t.roster.forEach(p=>h[p.pos]++);if(c)S.recruits.forEach(r=>{if(r.to===t.id)h[r.pos]++;});return POS.filter(k=>h[k]<IDEAL[k]-1).sort((a,b)=>(h[a]-IDEAL[a])-(h[b]-IDEAL[b]))[0]||null;}
/* the reasons, one number each */
function lvRisk(p,t,i){const d=depth(t);if(i===undefined)i=d.indexOf(p);if(i<0)i=d.length;const P=lvPw(t),h=lvHeart(p),a={base:P?.007:.014,pt:0,co:0,up:0,mo:0};let ah=0;
 for(let k=0;k<i&&k<d.length;k++)if(lvStay(d[k]))ah++;
 const same=d.filter((q,k)=>k<i&&q.pos===p.pos&&lvStay(q)).length,blk=ah>=8||same>=({G:4,W:4,B:3})[p.pos];
 if(i>=8&&!p.rs){a.pt=blk?(p.yr===1?.05:P?.24:.2):(p.yr===1?.008:.04);if(p.st>=4)a.pt*=1.4;}
 else if(i>=6&&blk&&p.yr>=2)a.pt=.04;
 if(t.fired)a.co=(P?.1:.12)*clamp(1.15-sfit(p,styleOf(t))*.3,.6,1.8);
 const gap=(p.ovr-52)/.4-t.pr;
 if(gap>=-2&&p.ovr>=60&&i<8)a.up=P?(gap>=20?.03:0):clamp(.08+(gap+2)*.018,0,.46)*(p.yr>=2?1:.7);
 let r=0;
 if(S&&t.id===S.user){const mo=moodOf(p),dl=(S.nilDeals||{})[p.id]||0;if(mo<45)a.mo=(45-mo)/80;
  r=a.base+a.pt+a.co+a.up+a.mo;if(mo>70)r*=1-(mo-70)/75;if(dl)r*=1-Math.min(.35,dl/nilAskOf(p)*.35);if(p.ret)r*=.35;}
 else r=a.base+a.pt+a.co+a.up;
 r=clamp(r*(1.4-.8*h),.003,.9);const key=Object.keys(a).sort((x,y)=>a[y]-a[x])[0];return {r,key,ah,same,a};}
function portalRisk(p,t,i){return lvRisk(p,t,i).r;}
function portalWhy(p,t,i){const k=lvRisk(p,t,i).key;return k==="co"?"Coaching change":k==="pt"?"Looking for more playing time":k==="up"?"Outgrew the level, wants a bigger stage":k==="mo"?"Unhappy with his role":pick(["Closer to home","Closer to home","Fresh start","Wants a different system"]);}
function riskTxt(p,t){if(!lvStay(p))return `<span class="muted">Senior</span>`;const n=lvNba(p,t);if(n.all>=.5)return `<span class="L">NBA</span>`;if(n.all>=.12)return `<span style="color:var(--amber)">NBA?</span>`;const r=portalRisk(p,t);return r>=.27?`<span class="L">High</span>`:r>=.1?`<span style="color:var(--amber)">Med</span>`:`<span class="W">Low</span>`;}
/* the same thing in a sentence, for your own players */
function lvSay(p,t){if(!lvStay(p))return "This is his last year of eligibility.";const n=lvNba(p,t),L=lvRisk(p,t),h=lvHeart(p),pl=p.ret?" He told you he wants to be back.":"";
 if(n.pk&&n.pk<=30)return `Scouts have him as ${lvPk(n.pk)} right now.${n.all<.3?" He may put his name in and still come back.":""}${pl}`;
 if(n.pk&&n.pk<=60&&L.r<.2)return `Scouts have him as ${lvPk(n.pk)}. He could test the waters, but most players in that range come back to school.${pl}`;
 if(L.r>=.1)return (L.key==="pt"?(L.ah>=8?`${L.ah} players ahead of him are back next year, so he can't see a path to minutes.`:L.same>=3?"There are too many returning players at his position.":"He wants to play more than he does."):L.key==="co"?"He came to play for the last coach and is thinking it over.":L.key==="up"?"He plays above this level now, and bigger programs have noticed.":L.key==="mo"?"He isn't happy with his role.":"He's a little homesick.")+pl;
 return (h>=.66?"He loves it here and plans to stay all four years.":h>=.3?"He's settled in and expects to be back.":"No complaints. He expects to be back.")+pl;}
/* the last day to pull your name out of the draft: everyone who tested the waters decides */
function lvDecide(){const pool=[],back=[],gone=[];let any=0;S.teams.forEach(t=>{t.roster=t.roster.filter(p=>{if(!p.tst)return true;any=1;const n=p.tst;delete p.tst;let lv=n[1];if(p.ret)lv*=.55;
  if(R()<lv){leave(p,t);pool.push([p,t]);S.nbaAll.push([p.fn+" "+p.ln,t.id,p.ovr]);gone.push([p,t,n[0]]);if(t.id===S.user&&S.nilDeals)delete S.nilDeals[p.id];return false;}
  back.push([p,t,n[0]]);return true;});});
 const dp=(S.dpool||[]).map(e=>[e[0],T(e[1])]).concat(pool);S.dpool=null;if(!dp.length&&!any)return;
 const nm=([p,t])=>`${p.fn} ${p.ln} (${t.name})`,me=L=>L.filter(e=>e[1].id===S.user),mb=me(back),mg=me(gone);S.wdL=back.sort((a,b)=>a[2]-b[2]).slice(0,40).map(([p,t,k])=>[p.fn+" "+p.ln,t.id,p.ovr,p.pos,k]);
 S.dep=S.dep||{grad:[],nba:[],portal:[]};S.dep.back=mb.map(e=>e[0].id);S.dep.nba=(S.dep.nba||[]).concat(mg.map(e=>e[0]));
 mb.forEach(([p])=>{news(`↩️ ${p.fn} ${p.ln} pulled his name out of the draft and is coming back to ${T(S.user).name}.`);try{inboxAdd("Team",`${p.fn} ${p.ln} is coming back`,"He heard what NBA teams had to say, withdrew before the deadline, and will play another year for you.");}catch(e){}});
 mg.forEach(([p])=>{news(`🏀 ${p.fn} ${p.ln} is staying in the NBA Draft.`);try{inboxAdd("Team",`${p.fn} ${p.ln} is staying in the draft`,"He liked what he heard from NBA teams and won't be back.");}catch(e){}});
 if(mb.length+mg.length)toast(mb.length&&mg.length?`${mb.map(e=>e[0].ln).join(", ")} back, ${mg.map(e=>e[0].ln).join(", ")} gone`:mb.length?`${mb.map(e=>e[0].ln).join(" and ")} ${mb.length>1?"are":"is"} coming back`:`${mg.map(e=>e[0].ln).join(" and ")} ${mg.length>1?"are":"is"} staying in the draft`);
 if(back.length)try{story("NBA Draft",`${back.length} players test the waters and come back to school`,`They got their feedback and pulled their names out before the deadline.\n\nBiggest names returning: ${back.slice(0,8).map(nm).join(", ")}.${gone.length?`\n\nStaying in: ${gone.sort((a,b)=>a[2]-b[2]).slice(0,6).map(nm).join(", ")}.`:""}`,back.slice(0,3).map(e=>e[1].id),44);}catch(e){}
 runDraft(dp);try{newsOff("draft");}catch(e){}DCACHE=null;}
/* one sit-down with a player who is thinking about leaving */
function lvTalk(id){const f=findPlayer(id);if(!f)return;const p=f[0];if(p.retTry)return;p.retTry=1;const dl=(S.nilDeals||{})[p.id]||0,ch=clamp(.42+(moodOf(p)-55)/130+(S.coach.rep-50)/220+(dl>=nilAskOf(p)?.15:0)+(lvHeart(p)-.5)*.3,.1,.9);
 if(R()<ch){p.ret=1;p.mor=clamp(moodOf(p)+6,0,100);toast(`${p.fn} ${p.ln} is leaning toward coming back`);}else toast(`${p.fn} ${p.ln} wants to hear what NBA teams say`);save();render();}
/* how much of last year's team is back, and where that ranks */
function lvBack(){const sh=t=>{const m=(t.mny||0),b=t.roster.filter(p=>!p.nw&&!p.tst).reduce((a,p)=>a+(p.s.min||0),0);return m?b/m:0;};const u=T(S.user),v=sh(u);return u.mny?{v,rk:1+S.teams.filter(t=>sh(t)>v).length}:null;}
/* seniors get their due */
function lvCar(p){const u=T(S.user),c=p.car||[0,0,0,0],n=(p.sl||[]).filter(s=>s[1]===u.ab).length;const w=n>=4?`${n}-year player`:n>1?`${n} seasons with you`:p.prev&&p.prev.length?"One season with you":"";return [w,c[0]?`${c[0]} games`:w?"":"Didn't get in a game this year",c[0]?`${c[1].toLocaleString()} points`:"",c[2]>=300?`${c[2].toLocaleString()} rebounds`:"",c[3]>=250?`${c[3].toLocaleString()} assists`:""].filter(Boolean).join(" · ");}
function lvDep(){const u=T(S.user),d=S.dep||{grad:[],nba:[],portal:[]},tst=u.roster.filter(p=>p.tst),b=lvBack(),row=(p,s,x)=>`<div class="li" style="flex-wrap:wrap"><span class="tag">${p.pos}</span><div class="grow"><div style="font-weight:600">${esc(p.fn+" "+p.ln)} <span class="sm muted">${cls(p)}</span></div><div class="sm muted">${s}</div></div>${x||`<span class="num">${sc(p.ovr)}</span>`}</div>`,
 lst=(a,l,f,none)=>`<h3 style="margin-top:14px">${l} (${a.length})</h3>${a.length?`<div class="list">${a.map(f).join("")}</div>`:`<p class="sm muted">${none}</p>`}`,w=id=>{const e=S.portal.find(x=>x.p.id===id);return e?e.why:"";};
 return `<p class="muted">${u.roster.length} players back${tst.length?`, counting ${tst.length} still deciding on the draft`:""}, and ${myCommits().length} recruit${myCommits().length===1?"":"s"} on the way.${b?` ${Math.round(b.v*100)}% of last season's minutes are back${tst.length?" for sure":`, No. ${b.rk} in the country`}.`:""}</p>`
 +(tst.length?`<h3 style="margin-top:14px">Testing the waters (${tst.length})</h3><div class="list">${tst.map(p=>row(p,`Teams told him he'd be ${lvPk(p.tst[0])||"undrafted"}.${p.retTry?p.ret?" He's leaning toward coming back.":" You talked, and he's still weighing it.":""}`,p.retTry?`<span class="num">${sc(p.ovr)}</span>`:`<span class="num">${sc(p.ovr)}</span><button class="btn sm pri" data-act="lvtalk" data-v="${p.id}">Talk to him</button>`)).join("")}</div><p class="sm muted">They decide before the portal opens.</p>`:"")
 +lst(d.grad,"Graduating seniors",p=>row(p,lvCar(p)),"No seniors this year.")+lst(d.nba,"Off to the NBA Draft",p=>row(p,"Declared and isn't looking back."),"Nobody left early.")+lst(d.portal,"Entered the transfer portal",p=>row(p,esc(w(p.id)||"Left the program")),"Nobody transferred out.");}
/* the portal step opens with what your draft guys decided */
function lvNews(){const d=S.dep,u=T(S.user);if(!d)return "";const b=(d.back||[]).map(id=>u.roster.find(p=>p.id===id)).filter(Boolean),r=lvBack();return `${b.length?`<p><b class="W">${b.map(p=>esc(p.fn+" "+p.ln)).join(" and ")} pulled out of the draft and ${b.length>1?"are":"is"} coming back.</b></p>`:""}${r?`<p class="muted">You return ${Math.round(r.v*100)}% of last season's minutes, No. ${r.rk} in the country.</p>`:""}`;}
