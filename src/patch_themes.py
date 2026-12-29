# Theme nights: the building picks a color, the fans wear it and the home team dresses for it
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("/* who wears what: yours is your call, theirs is whatever does not clash */","""/* ============ theme nights ============ */
/* what each school really does, where I could find it, biggest one first. key:name@when. Everybody else gets a sensible few */
const THT={"Maryland":"o,1:Red Out@open,w@feb,b:Terrapin-Mania Blackout@last,p@feb","Kentucky":"w,o,s,b:Wear Black","Tennessee":"c:Checker Game,o,b:Dark Mode","Creighton":"s,1,o,w,p@feb","UConn":"1,w,b","Iowa":"o,w:Blizzard White Out,s,b,r","Indiana":"w,s,o","Texas Tech":"s,b,o","Louisville":"w,b,o","Colorado State":"w,1,s,o","Purdue":"b,o,w","Michigan":"w,o,b","Penn State":"w,b","Oklahoma State":"b,o,w","West Virginia":"o,1,w"};
const THK=["w","b","o","1","s","c","r","p"];
function thDef(t,k,nm){const M=thDef.m||(thDef.m={}),ky=t.name+k+t.c1+t.c2;let d=M[ky];if(!d){const D=kParse(t,(KD[t.name]||"").split(";")[0]),c1=D.r1||t.c1,c2=D.r2||t.c2,O=kitOf(t,"o").base,h2=kHsv(c2),two=yl(c1)>.6&&h2[2]<.2?c2:h2[1]>.26&&h2[2]>.4&&cdst(c1,c2)>.3?c2:lxn(c1)>.7?"14161B":"F6F6F2",f2=lxn(c1)>.86&&two==="14161B"?c2:c1;
  const own=((THT[t.name]||"").split(",").find(x=>x[0]===k&&/^.:/.test(x))||"").split("@")[0].slice(2);
  d={w:{n:"White Out",kit:"w",c:["F6F6F2"],say:"white"},b:{n:"Blackout",kit:"b",c:["111318"],say:"black"},o:{n:kNm(t,"o"),kit:"o",c:[O],say:kHue(O).toLowerCase()},1:{n:kHue(c1)+" Out",kit:kitOf(t,"a").base===c1?"a":"h",c:[c1],say:kHue(c1).toLowerCase()},s:{n:"Stripe Out",kit:"h",c:[f2,two],pat:"s"},c:{n:"Checkerboard",kit:"h",c:[f2,two],pat:"c"},r:{n:"Retro Night",kit:"r",c:[c1,"F1E6CB"],pat:"m"},p:{n:"Pink Out",kit:"p",c:["F28FB5"],say:"pink"}}[k];
  if(!d)return null;d.k=k;if(own)d.n=own;d.rgb=d.c.map(g3Hex);M[ky]=d;}return d;}
/* the second color only counts as its own night when it's a real color and not the same as the color out */
const thKeys=t=>THK.filter(k=>k!=="1"||(()=>{const d=thDef(t,"1"),h=kHsv(d.c[0]);return h[2]>.17&&h[1]>.14&&cdst(d.c[0],kitOf(t,"o").base)>.25;})());
/* every home schedule gets a few: the biggest game gets the biggest night */
function thPlanAll(){const P=thPlanAll;if(P.s===S&&P.y===S.year&&P.m&&(P.n===S.games.length||S.day>CONFN))return P.m;P.s=S;P.y=S.year;P.n=S.games.length;const H={},m=P.m={};S.games.forEach(g=>{if(!g.n&&g.d<=CONFN)(H[g.h]=H[g.h]||[]).push(g);});
 for(const id in H){const t=T(+id),L=H[id].sort((a,b)=>a.d-b.d),h=hstr(t.name+"th"+S.year),sc=new Map(L.map(g=>[g,T(g.a).pr+(rivInfo(t,T(g.a))?45:0)+(g.c?9:0)+(hstr(t.name+g.a)%7)])),own=THT[t.name],ks=thKeys(t),big=["o","w","o","b","o","s"][h%6];
  const lst=own?own.split(","):[big,...["w","b","1","o"].filter(k=>k!==big&&ks.includes(k)).slice(h>>>4&1,(h>>>4&1)+2),...(t.pr>=62?[["p@feb","r","s"][(h>>>6)%3]]:[])].slice(0,t.pr>=62?4:t.pr>=48?3:2);
  const free=new Set(L),take=(g,k)=>{if(g){free.delete(g);m[g.id]=k;}},best=f=>[...free].filter(f||(()=>1)).sort((a,b)=>sc.get(b)-sc.get(a))[0];
  lst.map(x=>[x[0],x.split("@")[1]||""]).sort((a,b)=>["","open","last","feb"].indexOf(a[1])-["","open","last","feb"].indexOf(b[1])).forEach(([k,w])=>{const g=w==="open"?best(g=>L.indexOf(g)<4):w==="last"?(free.has(L[L.length-1])?L[L.length-1]:L.filter(g=>free.has(g)).pop()):w==="feb"?best(g=>dayDate(g.d).getMonth()===1)||best():best();take(g,k);});}
 return m;}
const thKey=g=>!g||g.n?"":g.th!==undefined?g.th:S.qm||g.d>CONFN?"":thPlanAll()[g.id]||"";
const thOf=g=>{const k=thKey(g);return k?thDef(T(g.h),k):null;};
/* it helps the home team a little. Do it every night and people stop caring: only your first five count */
function thEdge(g){if(g.n||!thKey(g))return 0;if(g.h===S.user&&!S.qm&&userGames().filter(x=>x.h===S.user&&x.d<g.d&&thKey(x)).length>=5)return 0;return .8;}
const thSw=(d,z)=>`<i class="thsw" style="${z?`width:${z}px;height:${z}px;`:""}background:${d.pat==="c"?`repeating-conic-gradient(#${d.c[0]} 0 25%,#${d.c[1]} 0 50%) 0 0/50% 50%`:d.pat==="m"?`linear-gradient(135deg,#${d.c[0]} 50%,#${d.c[1]} 50%)`:d.pat?`repeating-linear-gradient(90deg,#${d.c[0]} 0 25%,#${d.c[1]} 25% 50%)`:"#"+d.c[0]}"></i>`;
const thTag=g=>{const d=thOf(g);return d?`<span class="thtg">${thSw(d)}${esc(d.n)}</span>`:"";};
const thWear=(t,d)=>d.pat==="s"?"Every other section wears the other color.":d.pat==="c"?"The seats turn into a checkerboard.":d.pat==="m"?"Old school colors all over the building.":`Everybody in the building wears ${d.say}.`;
/* pick one for a home game */
function thGrid(g,act){const t=T(g.h),w=thKey(g),cd=(k,d)=>`<button class="thc${w===k?" on":""}" data-act="${act}" ${act==="arcset"?'data-k="th"':`data-g="${g.id}"`} data-v="${k||0}" aria-pressed="${w===k}">${d?thSw(d,30):'<i class="thsw no" style="width:30px;height:30px"></i>'}<span><b>${d?esc(d.n):"Regular night"}</b><small>${d?esc(d.kit==="h"?"Home uniforms":d.kit==="a"?"Away uniforms":kNm(t,d.kit)+" uniforms"):"No theme"}</small></span></button>`;return `<div class="thg">${cd("",null)}${thKeys(t).map(k=>cd(k,thDef(t,k))).join("")}</div>`;}
function thPanel(g){if(g.n)return "";if(UI.thG!==g.id){UI.thG=g.id;UI.thO=0;}const t=T(g.h),d=thOf(g),mine=S.qm||g.h===S.user;if(!mine)return d?`<div class="sm muted" style="margin-top:8px">Tonight in the building</div><p class="sm">${thTag(g)} ${esc(thWear(t,d))} ${esc(t.name)} dresses for it too.</p>`:"";
 return `<div class="thd"><button class="thb" data-act="arcset" data-k="tho" data-v="${UI.thO?0:1}" aria-expanded="${!!UI.thO}"><span class="muted">Theme night</span>${d?thTag(g):"<b>Regular night</b>"}<em>${UI.thO?"Close":"Change"}</em></button>${UI.thO?thGrid(g,"arcset"):d?`<div class="sm muted" style="padding:0 12px 9px">${esc(thWear(t,d))}</div>`:""}</div>`;}
/* keep the controller's cursor where the action is */
function thFoc(o){const e=o?document.querySelector('.modal .thc.on'):document.querySelector('.modal .thb');if(e&&GP.use)gpFocus({e});else if(e)e.focus({preventScroll:true});}
/* the list of your home games */
function thView(){const L=userGames().filter(g=>g.h===S.user&&!g.n&&!g.done),u=T(S.user);UI.modal=`<h3>Theme nights</h3><p class="sm">Pick a home game and pick a theme. The fans wear it, your team wears the uniform that goes with it, and the building gets louder. The extra noise only helps for your first five of the season. After that people get used to it.</p>${L.length?`<div class="list">${L.map(g=>{const o=T(g.a);return `<button class="li" data-act="thm" data-v="${g.id}"><span class="sm muted" style="width:52px;flex:none">${dateOf(g.d)}</span>${badge(o,28)}<div class="grow"><div>${rankOf(o.id)?`<span class="muted sm num">${rankOf(o.id)}</span> `:""}${esc(o.name)}</div>${rivInfo(u,o)?`<div class="sm muted">${esc(rivInfo(u,o))}</div>`:""}</div>${thTag(g)||'<span class="sm muted">Regular night</span>'}</button>`;}).join("")}</div>`:`<p class="muted">No home games left this season.</p>`}<div class="btns"><button class="btn" data-act="close">Close</button></div>`;render();}
function thPick(g){const o=T(g.a);UI.modal=`<h3>${dateOf(g.d)}, ${esc(o.name)}</h3><p class="sm">What does the building wear?</p>${thGrid(g,"ths")}<div class="btns"><button class="btn" data-act="thv">Back to the list</button></div>`;render();}
document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-act]");if(!b||!S)return;const a=b.dataset.act,v=b.dataset.v;if(a==="thv")thView();else if(a==="thm")thPick(S.games[+v]);else if(a==="ths"){const g=S.games[+b.dataset.g];g.th=v==="0"?"":v;save();thView();setTimeout(()=>{const e=document.querySelector(`.modal [data-act="thm"][data-v="${g.id}"]`);if(e&&GP.use)gpFocus({e},1);else if(e)e.focus();},0);}});
/* a team page lists what's coming */
function thList(t){if(S.qm||S.phase!=="season")return "";const L=S.games.filter(g=>g.h===t.id&&!g.n&&thKey(g)).sort((a,b)=>a.d-b.d);return L.length?`<div class="sm" style="margin:-4px 0 14px"><span class="muted">Theme nights:</span> ${L.map(g=>`${thTag(g)} <span class="muted">${dateOf(g.d)}, ${esc(T(g.a).ab)}</span>`).join(" · ")}</div>`:"";}
/* who wears what: yours is your call, theirs is whatever does not clash */""")
# ---- the screens
r(" ${kitPanel(g,o)}<div class=\"sm muted\" style=\"margin-top:8px\">Minutes per half</div>"," ${thPanel(g)}${kitPanel(g,o)}<div class=\"sm muted\" style=\"margin-top:8px\">Minutes per half</div>")
r('else if(el.dataset.k==="kitt")UI.kitT=v;','else if(el.dataset.k==="kitt")UI.kitT=v;else if(el.dataset.k==="tho"){UI.thO=+v;setTimeout(()=>thFoc(+v),0);}else if(el.dataset.k==="th"){const g=nextUserGame();if(g){g.th=v==="0"?"":v;UI.kit=null;UI.kit2=null;UI.thO=0;save();setTimeout(()=>thFoc(0),0);}}')
r('UI.kit==="c")','UI.kit==="c"||UI.kit==="r")')
r('A.gk[0].w==="c"','"cr".includes(A.gk[0].w)')
r("${kitRow(t)}${ofLine(t)}","${kitRow(t)}${thList(t)}${ofLine(t)}")
r('''<span>${g.n?"Neutral site":home?"Home":"Away"}</span></div>
''','''<span>${g.n?"Neutral site":home?"Home":"Away"}</span></div>${thKey(g)?`<div class="when"><span>Theme night</span><span>${thTag(g)}</span></div>`:""}
''')
r('data-act="team" data-v="${opp.id}">Scout ${esc(opp.ab)}</button></div></section>`;}','data-act="team" data-v="${opp.id}">Scout ${esc(opp.ab)}</button><button class="btn dark" style="border-color:#33465f" data-act="thv">Theme nights</button></div></section>`;}')
r('g.ev||(g.c?opp.conf:"Non-conference"))}</div></div>${g.done','g.ev||(g.c?opp.conf:"Non-conference"))}${thKey(g)?" · "+thTag(g):""}</div></div>${g.done')
r('<span class="muted">${esc((g.ev||"").slice(0,14))}</span>','<span class="muted">${thKey(g)?thTag(g):esc((g.ev||"").slice(0,14))}</span>')
r('["Schedule","nav","games|games|sched"],','["Schedule","nav","games|games|sched"],["Theme nights","act","thv"],')
# ---- simulated games
r("(g.n?0:hcaOf(h)+crowdEdge(g))","(g.n?0:hcaOf(h)+crowdEdge(g)+thEdge(g))")
r("(rankOf(o.id)?.12:0)+(g.c?.04:0)","(rankOf(o.id)?.12:0)+(thKey(g)?.05:0)+(g.c?.04:0)")
# ---- the building
r("A.gk=kitPick();","A.th=A.vn.t?thOf(A.g):null;A.gk=kitPick();")
r("(big?.09:0),.12,.50)","(big?.09:0)+(!A.vn.neu&&thEdge(A.g)?.06:0),.12,.54)")
r('g.theme=big?["w","c1","c1","c2","k","c1"][hstr((ht.name||"")+(A.g&&A.g.id||0))%6]:null;','g.theme=big?"c1":null;const TH=g.th=neu?null:thOf(A.g);')
r("ring.forEach(s=>{const nr=s.side[0]===\"S\",L=SD[s.side];if(nr&&!hq&&s.side!==\"S\")return;const n=","ring.forEach((s,si)=>{const nr=s.side[0]===\"S\",L=SD[s.side];if(nr&&!hq&&s.side!==\"S\")return;const n=")
r(",of,r.r/r.p]);}});});",",of,r.r/r.p,TH&&TH.pat===\"c\"?si+Math.floor(r.i/6)+r.l:si]);}});});")
r("ph=R0(),h=.94+R0()*.16,st=","ph=R0(),h=.94+R0()*.16,tq=TH&&zn!==2&&zn!==5&&R0()<.93?TH.rgb[TH.pat===\"m\"?R0()<.5?0:1:TH.pat?(p[10]||0)&1:0]:null,st=")
r("col=(SU||zn===3||zn===4?HM[0]:zn===5?","co0=(SU||zn===3||zn===4?HM[0]:zn===5?")
r(".map(k=>k*(.82+R0()*.25)+.03),sk=SK[Math.floor(R0()*SK.length)]",",sk=SK[Math.floor(R0()*SK.length)]")
r("ad=(p,ra,q,rb,c,k)=>cr.push(","col=(zn===4?co0:tq||co0).map(k=>k*(.82+R0()*.25)+.03),ad=(p,ra,q,rb,c,k)=>cr.push(")
r(' L.push(o);}return L;}',''' /* theme night: nearly everybody, the students and the band */if(TH){const tc=TH.rgb[TH.rgb.length>1?i%2:0];if(k===0&&i<26||k===6||k===1||k===3&&!TH.pat){o.col=tc;if(k===3)o.pants=[.08,.08,.10];}if(k===1){if(i%9!==4)o.skin=LKT[(i*4+(i>>2))%10];else o.skin=TH.rgb[0].map(x=>x*.9+.05);if(o.hs===4&&TH.k!=="b"&&TH.k!=="w")o.hair=TH.rgb[0];}}
  L.push(o);}return L;}''')
r('wr=g.wear||"c1";','wr=g.th?"c1":g.wear||"c1",TH=g.th;')
r('else k=g.theme&&R()<.62?54+Math.floor(R()*4):Math.floor(R()*30);','else k=TH?R()<.93?q9<0?Math.floor(R()*26):2*Math.floor(R()*13)+q9:26+Math.floor(R()*4):g.theme&&R()<.62?54+Math.floor(R()*4):Math.floor(R()*30);')
r('if(z===1)k=30+Math.floor(R()*18);','const q9=TH&&TH.pat&&TH.pat!=="m"?(p[10]||0)&1:-1;if(z===1)k=q9<0?30+Math.floor(R()*18):30+2*Math.floor(R()*9)+q9;')
r('PC=j=>CPN+8+PRP.indexOf(j),bag=[];','PC=j=>CPN+8+PRP.indexOf(j),bag=[],TH=g.th;if(TH)bag.push("towel","towel","towel","poms");')
r('L=["GO "+nk,"DEFENSE!","AIR BALL?","LOUD",','TH=ARC&&ARC.th,L=["GO "+nk,"DEFENSE!","AIR BALL?",TH?TH.n.toUpperCase():"LOUD",')
r('c.fillStyle="#f4f4f1";c.beginPath();c.moveTo(-6,14);','c.fillStyle=TH?"#"+TH.c[0]:"#f4f4f1";c.beginPath();c.moveTo(-6,14);')
r('[t.c2,A.vn.t?"GO "+(NICKS[t.name]||t.name).toUpperCase():"HARDWOOD DYNASTY"]','A.th?[A.th.c[0],A.th.n.toUpperCase()]:[t.c2,A.vn.t?"GO "+(NICKS[t.name]||t.name).toUpperCase():"HARDWOOD DYNASTY"]')
# ---- the pregame show
r('if(b.k==="open")s=`Welcome to ${A.vn.nm}. Tonight, ${r(1)}${a.name} and ${r(0)}${h.name}.`;','if(b.k==="open")s=`Welcome to ${A.vn.nm}. Tonight, ${r(1)}${a.name} and ${r(0)}${h.name}.${A.th?` It\'s the ${A.th.n}. ${thWear(h,A.th)}`:""}`;')
r('box(x,y+(P?140:148),VW*.34*shE(t,1.1,.8),5,tc(A.vn.t?S0.ho:0));wipe(S0.ho);}','box(x,y+(P?140:148),VW*.34*shE(t,1.1,.8),5,tc(A.vn.t?S0.ho:0));if(A.th){const u=shE(t,1.4,.5),n=A.th.n.toUpperCase(),q=A.th.c[0],z=P?17:21;al(u);c.font=F("o",z);const w=c.measureText(n).width+26;box(x,y+(P?156:166),w,z+13,"#"+q,5);tx(n,x+15,y+(P?156:166)+(z+13)/2+1,"o",z,lum(q)>.4?"#12161d":"#fff");al(1);}wipe(S0.ho);}')
r(".ktt{display:flex;",""".ktc,.thc,.thb{scroll-margin:74px 0 78px}.thsw{display:inline-block;width:.85em;height:.85em;border-radius:50%;vertical-align:-.08em;box-shadow:inset 0 0 0 1px rgba(128,140,160,.55);flex:none}.thsw.no{background:linear-gradient(135deg,transparent 46%,rgba(128,140,160,.8) 46% 54%,transparent 54%)}.thtg{display:inline-flex;align-items:center;gap:5px;font-weight:600;white-space:nowrap}
.thg{display:grid;grid-template-columns:repeat(auto-fill,minmax(158px,1fr));gap:6px;margin:8px 0}.thd .thg{margin:0;padding:0 9px 9px}.thc{display:flex;align-items:center;gap:11px;text-align:left;padding:9px 11px;border:0;border-radius:4px;background:rgba(128,140,160,.16);color:inherit;cursor:pointer;min-width:0;font:inherit}.thc b{display:block;line-height:1.2}.thc small{opacity:.75}.thc.on{box-shadow:inset 0 0 0 2px #2fae62;background:rgba(47,174,98,.16)}
.thd{margin-top:8px;background:rgba(128,140,160,.10);border-radius:4px}.thb{display:flex;align-items:center;gap:10px;width:100%;padding:11px 12px;border:0;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer}.thb em{margin-left:auto;font-style:normal;font-size:.85rem;opacity:.8;text-decoration:underline}
.ktt{display:flex;""")
open("index_fo.html","w").write(s)
