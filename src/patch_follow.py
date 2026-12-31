P="/home/claude/fo/index_fo.html"
s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("/* ============ the portal: three weeks, and everybody is calling the same guys ============ */",open("/home/claude/fo/follow.js").read()+"/* ============ the portal: three weeks, and everybody is calling the same guys ============ */")
# remember how long the coach was there, and never move the same man twice in one spring
r("const f=cands[0];t.coach=f.coach;","const f=cands[0];f.wyr=f.coach.yrs;t.coach=f.coach;")
r("S.teams.filter(x=>x.coach&&x.id!==S.user&&x.pr<t.pr-8&&","S.teams.filter(x=>x.coach&&x.coach.yrs>0&&x.id!==S.user&&x.pr<t.pr-8&&")
r("T(old).went=id;S.vac.push(old);","T(old).went=id;T(old).wyr=c.yrsHere;S.vac.push(old);")
r("rxMove(old,id);\n","rxMove(old,id);S.nilDeals={};if(S.fin)S.fin.drive=0;S.nil=nilBudget();\n")
r("S.teams.forEach(t=>{t.fired=0;t.went=null;delete t.mny;","S.teams.forEach(t=>{t.fired=0;t.went=null;delete t.wyr;delete t.aw;delete t.mny;")
r("S.teams.forEach(t=>{t.went=null;if(t.id===S.user)","S.teams.forEach(t=>{t.went=null;delete t.wyr;delete t.aw;if(t.id===S.user)")
# who leaves
r("if(t.fired)a.co=(P?.1:.12)*clamp(1.15-sfit(p,styleOf(t))*.3,.6,1.8);","if(t.fired){a.co=(P?.1:.12)*clamp(1.15-sfit(p,styleOf(t))*.3,.6,1.8);if(cfW(t))a.co+=cfTie(p,t,i)*(t.went===S.user?.62:P?.2:.27);}")
r("""let why=portalWhy(p,t,i),fol;const w=L.key==="co"&&t.went!==undefined&&t.went!==null?T(t.went):null;if(w&&R()<.5&&p.ovr<=w.pr*.4+58&&p.ovr>=w.pr*.4+34){fol=w.id;why=`Following his coach to ${w.name}`;}""",
"""let why=portalWhy(p,t,i),fol;const tie=cfTie(p,t,i),w=tie>0?cfW(t):null,ab=w?null:abTie(p,t,i);if(w&&(L.key==="co"||tie>=.5)&&R()<tie*1.05){fol=w.id;why=w.id===S.user?`Wants to follow you to ${w.name}`:`Following his coach to ${w.name}`;}""")
r("if(fol!==undefined)e.fol=fol;S.portal.push(e);","if(w){e.cs=w.id;e.tie=Math.round(tie*100)/100;}if(ab){e.cs=ab.a.id;e.as=ab.a.ln;e.tie=Math.round(ab.tie*100)/100;if(L.key===\"as\"&&R()<.35+ab.tie*.7){fol=ab.a.id;e.why=`Following ${ab.a.fn} ${ab.a.ln} to ${T(fol).name}`;}}if(fol!==undefined)e.fol=fol;S.portal.push(e);")
r("departures();try{newsOff(\"carousel\");}catch(e){}","departures();try{cfNews();}catch(e){console.warn('moves',e);}try{newsOff(\"carousel\");}catch(e){}")
# assistants
r("t.fired=0;try{rxGone(s,role,t);}catch(e){}","t.fired=0;{const U=T(S.user);(U.aw=U.aw||[]).push({id,fn:s.fn,ln:s.ln,role});}try{rxGone(s,role,t);}catch(e){}")
r("delete p.nw;delete p.tst;});});S.signed=[]","delete p.nw;delete p.tst;delete p.abk;});});S.signed=[]")
r("if(p.pmb===S.year)a.pm=.42;r=a.base+a.pt+a.co+a.up+a.mo+(a.pm||0);","if(p.pmb===S.year)a.pm=.42;const ab=abTie(p,t,i);if(ab)a.as=ab.tie*.8;r=a.base+a.pt+a.co+a.up+a.mo+(a.pm||0)+(a.as||0);")
r('return k==="pm"?"You broke your word to him":','return k==="pm"?"You broke your word to him":k==="as"?"The assistant who recruited him left":')
r('L.key==="mo"?"He isn\'t happy with his role.":"He\'s a little homesick."','L.key==="mo"?"He isn\'t happy with his role.":L.key==="as"?"The assistant who recruited him just left, and he\'s thinking about it.":"He\'s a little homesick."')
r("function lvSay(p,t){return rxPmSay(p)+lvSay0(p,t);}","function lvSay(p,t){return abSay(p)+rxPmSay(p)+lvSay0(p,t);}")
r("signing();try{newsOff(\"signing\");}catch(e){}","signing();try{S.signed.forEach(r=>{if(r.to===S.user)abSign(r);});}catch(e){console.warn('recruited by',e);}try{newsOff(\"signing\");}catch(e){}")
r("if(r.pmb)p.mor=48;}","if(r.pmb)p.mor=48;if(r.rb)p.rb=r.rb;}")
r("{cfNews();}","{cfNews();abNews();}")
r("""  h+=`<h3 style="margin-top:14px">Job offers</h3>`;""","""  h+=abPanel();h+=`<h3 style="margin-top:14px">Job offers</h3>`;""")
r("""<span class="muted">${esc(traitDesc(s.tr))}</span></div>`:""}</div>${s?(exp?""","""<span class="muted">${esc(traitDesc(s.tr))}</span></div>${abStf(s)}`:""}</div>${s?(exp?""")
r("if(p.pmk===S.year)r*=.55;","if(p.pmk===S.year)r*=.55;if(p.abk===1)r*=.45;")
# last season's money on the phone page used field names that no longer exist
r("Last season: TV ${money(L.tv)} · Gate ${money(L.gate)} · Postseason ${money(L.tour)} · Boosters ${money(L.boost)}</div>","Last season: ${L.rev?[['TV',0],['Tickets',1],['Boosters',4],['Postseason',5]].map(([n,i])=>`${n} ${money((L.rev[i]||[0,0])[1]||0)}`).join(' · '):money(L.tot||0)}</div>")
# where he goes
r('/coach/i.test(y)?"Coach prestige"','/coach|follow/i.test(y)?"Coach prestige"')
r("+(e.fol===t.id?26:0)+R()*9","+(e.cs===t.id?(e.fol===t.id?17+e.tie*18:t.id===S.user?6+e.tie*18:e.tie*15):e.fol===t.id?26:0)+R()*9")
r("if(e.fol!==undefined&&e.fol!==S.user)set.add(e.fol);while(set.size<n&&","if(e.fol!==undefined&&e.fol!==S.user)set.add(e.fol);else if(e.cs!==undefined&&e.cs!==S.user&&lvRoom(T(e.cs))>0)set.add(e.cs);while(set.size<n+(e.cs!==undefined?1:0)&&")
r("*(e.fol===S.user?.6:1)/5)*5);","*(e.fol===S.user?.6:e.cs===S.user?.8:1)/5)*5);")
r("e.rd=u9<.2?1:u9<.5?2:3;","e.rd=e.cs===S.user?(u9<.5?2:3):e.fol!==undefined&&u9<.6?1:u9<.2?1:u9<.5?2:3;")
# commits who reopen look there too
r("if(e)e[1]=Math.max(0,e[1]-30);r.to=null;r.sgn=0;r.dw=19+ri(0,1);","const v9=e?e[1]:45;if(e)e[1]=Math.max(0,e[1]-30);if(w&&rxPull(w,r)>=.4){const q=r.su.find(s=>s[0]===w.id),n9=Math.round(clamp(v9-ri(2,14),18,84));if(q)q[1]=Math.max(q[1],n9);else r.su.push([w.id,n9]);}r.to=null;r.sgn=0;r.dw=19+ri(0,1);")
# what you see
r('"Nobody transferred out.");}','"Nobody transferred out.")+cfList();}')
r('["d1","Division I"],["d2","Division II"],["grad"','["coach","Coach moved"],["d1","Division I"],["d2","Division II"],["grad"')
r('else if(fl==="d1")L=L.filter(e=>e.from>=0);','else if(fl==="coach")L=L.filter(e=>e.cs!==undefined);else if(fl==="d1")L=L.filter(e=>e.from>=0);')
r('${(p.hi||0)>=30?" · you recruited him":""}</span></div><span class="tg">','${(p.hi||0)>=30&&e.cs!==S.user?" · you recruited him":""}${esc(cfTag(e))}</span></div><span class="tg">')
r('${(p.hi||0)>=30?" · you recruited him":""}</div></div><span class="num">','${(p.hi||0)>=30&&e.cs!==S.user?" · you recruited him":""}${esc(cfTag(e))}</div></div><span class="num">')
r('<p class="cx-nt">${esc(e.why||"")}. He can play right away','<p class="cx-nt">${esc(e.why||"")}. ${e.cs!==undefined?`<b>${esc(cfTx(e))}</b> `:""}He can play right away')
r('"No offer yet":esc(t.conf)}</span></div>${cxPips(Math.round(v/10)','"No offer yet":id===e.cs?`<em class="W" style="font-style:normal">His old coach is here</em>`:esc(t.conf)}</span></div>${cxPips(Math.round(v/10)')
r('${(p.hi||0)>=30?" · You recruited him in high school":""}</div>','${(p.hi||0)>=30?" · You recruited him in high school":""}${e.cs!==undefined?`<br><b>${esc(cfTx(e))}</b>`:""}</div>')
r('(offered ${money(e.nl)})`:" (no offer)":""}</div>','(offered ${money(e.nl)})`:" (no offer)":id===e.cs?` <span class="tag">his old coach</span>`:""}</div>')
open(P,"w").write(s);print("follow ok")
