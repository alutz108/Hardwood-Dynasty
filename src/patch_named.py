# v134: a new dynasty starts with the real players on its own
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
r("async function qmSite(){if(QSITE!==undefined)return QSITE;QSITE=null;if(!ONSITE)return null;","""let QSP=null;
/* one trip for the rosters, however many screens ask */
function qmSite(){return QSP||(QSP=qmSite0().then(d=>{QSITE=d||null;if(d&&PRE&&!S)drReal(PRE);if(!S&&UI.screen!=="title")render();return QSITE;}));}
/* on claude.ai the rosters come as a script next to the page */
const drScript=()=>new Promise(k=>{if(window.HDROST){k(window.HDROST);return;}if(!/^https?:$/.test(location.protocol)){k(null);return;}const e=document.createElement("script");e.src="rosters.js";e.onload=()=>k(window.HDROST||null);e.onerror=()=>k(null);document.head.appendChild(e);});
/* real players unless he says no */
const drWant=()=>lsGet("hdDR")!=="0";
function drReal(W){if(!QSITE||!drWant()||W.realRosters)return W;const K=S;S=W;try{applyRosters(JSON.parse(JSON.stringify(QSITE)));W.realRosters=QSITE.label||"Real";}catch(e){console.warn(e);}finally{S=K;}return W;}
async function qmSite0(){if(!ONSITE)return drScript();let QSITE=null;""")
r("if(ONSITE&&QSITE===undefined){","if(QSITE===undefined&&location.protocol!==\"file:\"){")
r("function preWorld(){if(!PRE)PRE=buildWorld();return PRE;}","function preWorld(){if(!PRE)PRE=drReal(buildWorld());return PRE;}")
r("const W=PRE||buildWorld();PRE=null;S.teams=W.teams;","const W=PRE||drReal(buildWorld());PRE=null;S.teams=W.teams;")
r('if(a==="pickteam"){','if(a==="pickteam"&&QSITE===undefined&&drWant()&&location.protocol!=="file:"&&!(PRE&&PRE.realRosters)){toast("Loading the real players…");keepName();let on=0;const go=()=>{if(on)return;on=1;if(QSITE===undefined)QSITE=null;const n=UI.cname||"";UI.modal=null;newGame(+v,n.trim()||"Coach "+pick(LASTN));UI.tab="home";render();window.scrollTo(0,0);};qmSite().then(go);setTimeout(go,9000);return;}\n if(a==="pickteam"){')
# the setup screen: one switch
a=s.index('<div class="panel sm row" style="flex-wrap:wrap;gap:8px">${PRE&&PRE.realRosters?');b=s.index('data-act="prefile" hidden></label>`}</div>',a)+len('data-act="prefile" hidden></label>`}</div>')
s=s[:a]+'''<div class="panel sm row" style="flex-wrap:wrap;gap:8px">${QSITE||PRE&&PRE.realRosters?`<label class="grow" style="cursor:pointer;display:flex;gap:10px;align-items:center;min-height:40px"><input type="checkbox" data-act="drreal" ${drWant()?"checked":""}><span><b>Real ${esc(PRE&&PRE.realRosters||QSITE.label||"")} players</b><br><span class="muted">${drWant()?"Every team starts with its real roster. Recruits are made up.":"Every player is made up."}</span></span></label>`:`<span class="grow">${QSITE===undefined?"Looking for the real rosters…":"Every player is made up right now. Load a rosters file to start with the real players."}</span>`}<label class="btn sm" style="cursor:pointer">Load rosters file<input type="file" accept=".json,application/json" data-act="prefile" hidden></label></div>'''+s[b:]
r(' if(a==="prefile"&&el.files&&el.files[0]){',' if(a==="drreal"){keepName();lsSet("hdDR",el.checked?"1":"0");PRE=null;render();return;}\n if(a==="prefile"&&el.files&&el.files[0]){lsSet("hdDR","1");')
r('${W.realRosters?"":`<p class="sm muted">These are the made-up players you\'d inherit. Load real rosters on the team list to preview the real players instead.</p>`}','${W.realRosters?"":`<p class="sm muted">These are the made-up players you\'d inherit. Turn on real players on the team list to start with those instead.</p>`}')
# a dynasty that hasn't played yet can still switch, on claude.ai too
r('async function siteRosters(){if(!S)return;','async function siteRosters(){if(!S)return;if(!ONSITE&&S.phase==="season"&&S.day===0){const d=await qmSite();if(d&&useRosters(JSON.parse(JSON.stringify(d))))return;}')
r('${ONSITE?`<button class="btn ${S.phase==="season"&&S.day===0?"pri":""}" data-act="siterosters">Load rosters from my site</button>`:""}','${ONSITE||QSITE?`<button class="btn ${S.phase==="season"&&S.day===0?"pri":""}" data-act="siterosters">Load the real players</button>`:""}')
# the team preview before a dynasty starts used to crash
r("function styleOf(t){if(t.id===S.user)","function styleOf(t){if(S&&t.id===S.user)")
r("function agOf(t){if(!t)return 3;if(t.id===S.user)","function agOf(t){if(!t)return 3;if(S&&t.id===S.user)")
open(P,"w").write(s);print("named ok")
