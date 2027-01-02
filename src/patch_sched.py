import os
F=os.environ.get("HF","index_fo.html");s=open(F,encoding="utf8").read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:130]);s=s.replace(a,b)
J=open("sched.js",encoding="utf8").read()
r("function roundRobin(ids){",J+"function roundRobin(ids){")
# every fall: return trips carry over, the tournaments fill up without you, then the staff builds your nights
r(' S.day=0;S.phase="season";S.step=0;S.games=[];',' S.hh=schCarry();S.day=0;S.phase="season";S.step=0;S.games=[];')
r(" // Feast Week multi-team events\n"," (S.hh||[]).forEach(z=>{if(!T(z.h)||!T(z.a)||T(z.h).conf===T(z.a).conf||pairs.has(Math.min(z.h,z.a)+\"-\"+Math.max(z.h,z.a)))return;const d=[9,3,10,2,11,1,0].find(d=>!busy[d].has(z.h)&&!busy[d].has(z.a));if(d===undefined)return;book(d,z.h,z.a,{});Object.assign(S.games[S.games.length-1],{k:\"ret\",u:z.u});});\n // Feast Week multi-team events, one school per league in each\n")
r(" const ranked=keySort(S.teams,t=>t.pr+R()*30).filter(t=>!busy[4].has(t.id));\n const high=shuffle(ranked.slice(0,48)),mid=shuffle(ranked.slice(48,150)).slice(0,16);",
  " const ranked=keySort(S.teams,t=>t.pr+R()*30).filter(t=>!busy[4].has(t.id)&&t.id!==S.user),cnt={},high=[],mid=[],lab=shuffle(MTES.map((_,i)=>i)),fld=MTES.map(()=>[]);ranked.forEach(t=>{if(high.length<48&&(cnt[t.conf]||0)<8){cnt[t.conf]=(cnt[t.conf]||0)+1;high.push(t);}});\n const grp={};shuffle(high.slice()).forEach(t=>(grp[t.conf]=grp[t.conf]||[]).push(t));Object.values(grp).sort((a,b)=>b.length-a.length).flat().forEach((t,i)=>fld[lab[i%8]].push(t));\n shuffle(ranked.filter(t=>!high.includes(t)).slice(0,100)).forEach(t=>{if(mid.length>=16)return;const f=fld.filter(f=>f.length<8&&!f.some(x=>x.conf===t.conf)).sort((a,b)=>a.length-b.length)[0];if(f){f.push(t);mid.push(t);}});")
r("const ts=keySort(high.slice(i*6,i*6+6).concat(mid.slice(i*2,i*2+2)),t=>t.pr).map(t=>t.id);","const ts=keySort(fld[i],t=>t.pr).map(t=>t.id);")
r("  seq.slice(0,target).forEach((r,k)=>r.forEach(([h,a])=>addGame(CONF0+k,h,a,{c:1})));});\n}","  seq.slice(0,target).forEach((r,k)=>r.forEach(([h,a])=>addGame(CONF0+k,h,a,{c:1})));});\n S.inv=[];if(!S.qm&&T(S.user)){schInvites();schAuto(S.sched||\"balanced\");schLetter();}\n}")
# an invitation has to be answered before the first game
r('function runSim(o){if(BUSY||!S||S.phase!=="season")return;','function runSim(o){if(BUSY||!S||S.phase!=="season"||schGate())return;')
r("function arcSetup(){const g=nextUserGame();","function arcSetup(){if(schGate())return;const g=nextUserGame();")
r("function clOpen(){const g=nextUserGame();","function clOpen(){if(schGate())return;const g=nextUserGame();")
# the schedule page
r('function cxSched(){const L=userGames();','function cxSched(){const L=userGames(),X9=schExtra();')
r('s=cxPick("gm",L.map(g=>g.id),nx?nx.id:L[L.length-1].id);','s=cxPick("gm",L.concat(X9).map(g=>g.id),nx?nx.id:L[L.length-1].id);')
r(' return cxSplit(L.map(g=>{const h=g.h===S.user,o=T(h?g.a:g.h),my=h?g.hs:g.as,op=h?g.as:g.hs,rk=g.done?h?g.ar:g.hr:rankOf(o.id),G9=',' return cxSplit(L.concat(X9).sort((a,b)=>a.d-b.d).map(g=>{if(g.x9)return schXRow(g,g.id===s);const h=g.h===S.user,o=T(h?g.a:g.h),my=h?g.hs:g.as,op=h?g.as:g.hs,rk=g.done?h?g.ar:g.hr:rankOf(o.id),G9=')
r('${T(S.user).cw}-${T(S.user).cl} in the ${esc(T(S.user).conf)}`)});function u9()','${T(S.user).cw}-${T(S.user).cl} in the ${esc(T(S.user).conf)}`)+schBar()});function u9()')
r(':tmBox(teamOvr(o).o)}`,g.done?"dn":g===nx?"nx":"");})',':(schOpen()&&g.d<CONF0&&schWhy(g)?schLockI:"")+tmBox(teamOvr(o).o)}`,g.done?"dn":g===nx?"nx":"");})')
r('CXD.gm=()=>{const g=S.games[+(UI.cs||{}).gm];','CXD.gm=()=>{const z9=String((UI.cs||{}).gm);if(/^[ot]/.test(z9))return schXPane(z9);const g=S.games[+z9];')
r('<b>${Math.round(p*100)}% to win</b></p>${cmp("Overall"','<b>${Math.round(p*100)}% to win</b></p>${schPane(g)}${cmp("Overall"')
r('<button class="cx-bt" data-act="gplan">Scout and plan</button>`:g.d>S.day?`<button class="cx-bt pri" data-act="simto"','<button class="cx-bt" data-act="gplan">Scout and plan</button>`+schBtn(g,1):g.d>S.day?`${schBtn(g)}<button class="cx-bt${schBtn(g)?"":" pri"}" data-act="simto"')
# the phone's schedule
r('if(!gs.length)return h+`<p class="muted">The schedule will appear when the season starts.</p>`;','if(!gs.length)return h+`<p class="muted">The schedule will appear when the season starts.</p>`;h+=schBar()+(schOpen()?schOff().map(d=>`<button class="li panel" style="width:100%" data-act="schd" data-v="${d}"><span class="sm muted" style="width:60px">${dateOf(d)}</span><div class="grow">Open date</div><b class="sm" style="color:var(--amber)">Find a game</b></button>`).join(""):"");')
r(' return `<button class="li" data-act="${g.done?"box":"noop"}" data-v="${g.id}">',' const ed=!g.done&&g.d<CONF0&&schOpen(),e9=ed&&!schWhy(g);return `<button class="li" data-act="${g.done?"box":ed?"schd":"noop"}" data-v="${ed?g.d:g.id}">')
r('${g.done?"":tmBox(teamOvr(opp).o)}<div style="text-align:right">${res}</div></button>`;}','${g.done?"":tmBox(teamOvr(opp).o)}<div style="text-align:right">${res}${e9?\'<div class="sm" style="color:var(--amber)">Change</div>\':ed?`<div class="muted">${schLockI}</div>`:""}</div></button>`;}')
r(' const u=T(S.user),g=nextUserGame();let h=tmStrip(u);\n',' const u=T(S.user),g=nextUserGame();let h=tmStrip(u);if(schOpen())h+=`<div class="panel row"><div class="grow"><b>${schPend()?"A tournament invited you":"Your schedule is set"}</b><div class="sm muted">${schPend()?"They need an answer before your first game.":"Change any non-league game until opening night."}</div></div><button class="btn sm pri" data-act="${schPend()?"schi":"nav"}" data-v="games|games|sched">${schPend()?"Answer":"Look it over"}</button></div>`;\n')
# the to-do list
r('if(S.sdAvail)L.push(["Signing Day","Watch the special","sdshow","",1]);\n','if(S.sdAvail)L.push(["Signing Day","Watch the special","sdshow","",1]);if(schOpen()){const n=(S.inv||[]).filter(v=>!v.st).length;if(n)L.push([n>1?`${n} tournament invitations`:"Tournament invitation","Answer before your first game","schi","",1]);L.push(["Your schedule is ready","Change games until opening night","cxn","games|games|sched"]);}\n')
# the money
r('["Postseason",tour]];\n const exp=[','["Postseason",tour]];const gf=k=>S.games.filter(g=>g.k===k&&g.done&&(g.h===S.user||g.a===S.user)).reduce((a,g)=>a+(g.fee||0),0),gp9=gf("pay"),gb9=gf("buy");if(gp9)rev.push(["Paid road games",gp9]);\n const exp=[')
r('["Support staff and analytics",Math.round(150+u.pr*8)]];','["Support staff and analytics",Math.round(150+u.pr*8)]];if(gb9)exp.push(["Fees to visiting schools",gb9]);')
r('<h3>Non-conference schedule (next season)</h3>','<h3>Non-league schedule</h3>')
r('Tough schedules build your NET and resume; soft ones pad your record with home "buy games."','How your staff builds it each fall. Tough ones build your resume, soft ones pad your record with home games you pay for. You can change any non-league game before opening night.')
# looks
css=''':root{--sl:0}.scb{padding:.1rem 0 .7rem}.scb-k{display:flex;gap:.4rem;margin-bottom:.55rem}.scb-k>div{flex:1;background:rgba(255,255,255,.05);padding:.5rem .7rem;min-width:0}.scb-k b{display:block;font-size:1.25em;font-weight:700;font-variant-numeric:tabular-nums}.scb-k span{font-size:.82em;opacity:.7}
.scb-r{display:flex;flex-wrap:wrap;gap:.35rem;align-items:center;font-size:.92em}.scb-r>span{opacity:.7;margin-right:.3rem}.scb-r button{font:inherit;color:inherit;border:0;cursor:pointer;background:rgba(255,255,255,.08);padding:.45rem .8rem;border-radius:.2rem}.scb-r button:hover{background:rgba(255,255,255,.15)}.scb-r button.on{box-shadow:inset 0 -3px 0 #f5b52e}.scb-r .iv{margin-left:auto}.scb-r .iv.hot{background:#f5b52e;color:#12161d;font-weight:700}.scb p{margin:.55rem 0 0;font-size:.86em;opacity:.7}
html:not(.cx) .scb{background:#141c26;color:#eef2f6;padding:12px;border-radius:6px;margin:8px 0}.sclk{width:1.05em;height:1.05em;opacity:.55;flex:none;vertical-align:-.15em;margin-right:.35em}.scx{display:block;width:30px;height:30px;border:2px dashed rgba(255,255,255,.28);border-radius:50%;flex:none;box-sizing:border-box}.scd{color:#eef2f6!important}
.scw{text-align:right;flex:none}.scw b{display:block;font-size:.95em}.scw span{font-size:.82em;opacity:.65}.modal .scl .li{text-align:left}.sci{margin-bottom:10px}.sci.no{opacity:.5}.sci-h{display:flex;flex-direction:column;gap:2px;margin-bottom:8px}.sci-h h4{margin:0;font-size:1.1em;order:-1}.sci-f{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:4px 14px;font-size:.93em}.sci-f span{display:flex;align-items:center;gap:7px;min-width:0}.sci-f em{font-style:normal;opacity:.65}.sci-f i{font-style:normal;margin-left:auto;opacity:.75;font-variant-numeric:tabular-nums}
'''
i=s.index("</style>",s.index("html.cx .modal{align-items:center"));s=s[:i]+css.replace(":root{--sl:0}","")+s[i:]
open(F,"w",encoding="utf8").write(s);print("sched ok",len(s))
