# v146: recruiting, rebuilt. Real competition, visits on game nights, things to find out, promises, flips, three classes, assistants, a portal that takes three weeks
import re
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
def cut(head):
    global s
    k="\n"+head;assert s.count(k)==1,(s.count(k),head);i=s.index(k)+1;L=s.index("\n",i)
    while s[L+1] in " }":L=s.index("\n",L+1)
    s=s[:i]+s[L+1:]
for f in "hcInt genRecruits hcUsed ptsPerWeek recruitWeek recAct schAvail lvRoom portalOffer portalChance portalMarket decommits autoRecruit autoPortal pullOf aiGain commitTo stageUp recruitDecisions battles racePanel suitors wants canCommitUser hitChance pitchEV doPitch pitchMsg myGradesPanel pitchPanel fitPanel portalPanel portalView scl staffTies scoutAct rerank homeCrowd recruitView openRecruit cxBB cxClosed cxBoard cxHd cxRace cxWants cxActs cxList cxPros cxNeeds cxCom cxPort cxPst".split():cut("function %s("%f)
for c in ["const cxSt=","const cxPl=","const cxRole=","CXD.bb=","CXD.pr=","CXD.po="]:cut(c)
r("/* ============ team preview on the setup screen",open("/home/claude/fo/trail.js").read()+open("/home/claude/fo/trail3.js").read()+open("/home/claude/fo/trail2.js").read()+"/* ============ team preview on the setup screen")
# ---- eight things a recruit can care about
r('const CATS=["Tradition","Playing time","Facilities","NIL","Coach prestige","NBA development"];','const CATS=["Playing time","Winning","Close to home","Coach prestige","NBA development","Tradition","Facilities","NIL"];')
r('const CATI={','const CATI={"Winning":"🏆","Close to home":"🏠",')
r('function teamGrade(t,cat){const k=S.year+"|"+S.week;','function teamGrade(t,cat){const k=S.year+"|"+S.week+"|"+S.phase;')
r(''' else if(cat==="Facilities")v=26+''',''' else if(cat==="Winning"){const g=t.w+t.l,p=g?t.w/g:.5,rk=rankOf(t.id),lr=S.phase==="off"?t.tb.rd:t.lrd||0;v=35+t.pr*.42+(g?(p-.5)*46*Math.min(1,g/10):0)+(rk?3+(26-rk)*.35:0)+Math.max(0,lr)*1.6;}
 else if(cat==="Facilities")v=26+''')
r("function ptGrade(t,r){let ahead;if(t.id===S.user)ahead=aheadOf(r);","function ptGrade(t,r){let ahead;if(r.prev){const n=t.roster.filter(p=>p.pos===r.pos&&p.id!==r.id&&lvStay(p)&&p.ovr>=r.ovr-1).length+(t.id===S.user?myCommits().filter(c=>c.pos===r.pos&&c.ovr>=r.ovr-1).length:0),e=t.id===S.user?rxPE(r.id):null;return Math.round(clamp(97-n*20+(e?rxPmPt(e):0),8,99));}if(t.id===S.user)ahead=aheadOf(r);")
r("(t.id===S.user&&needInfo().need[r.pos]>0?6:0),8,99));}","(t.id===S.user?(needInfo().need[r.pos]>0?6:0)+rxPmPt(r):0),8,99));}")
r('if(cat==="Playing time")return ptGrade(t,r);','if(cat==="Playing time")return r?ptGrade(t,r):60;if(cat==="Close to home")return rxHome(t,r);')
r('k=S.user+"|"+S.week+"|"+u.roster.length+"|"+com.length+"|"+S.year;','k=S.user+"|"+S.week+"|"+u.roster.length+"|"+com.length+"|"+S.year+"|"+S.phase+S.step+(S.signed||[]).length;')
r("ret=u.roster.filter(p=>p.yr<4||p.rs);","ret=rxRet(u);")
r("function recNil(id,dd){const r=S.recruits.find(x=>x.id===id);","function recNil(id,dd){const r=rxR(id);")
r("const cxR=id=>S.recruits.find(r=>r.id===+id);","const cxR=id=>rxR(id);")
# ---- the calendar
r('S.earlySigned=1;let n=0;S.recruits.forEach(r=>{if(r.to!==null){r.sgn=1;if(r.to===S.user)n++;}});news(`✍️ Early signing period: ${T(S.user).name} signed ${n} recruit${n===1?"":"s"} to binding letters. Signed players can no longer decommit.`);','S.earlySigned=1;const {n,wait}=rxSignEarly();news(`✍️ Early signing period: ${T(S.user).name} signed ${n} recruit${n===1?"":"s"}. They can\'t change their minds now.`);if(wait.length)inboxAdd("Recruiting",`${wait.map(rxNm).join(" and ")} didn\'t sign.`,"He says he\'s still with you, but he wants to wait until the spring. Until he signs, other schools can keep calling.","recruit");')
i=s.index("const add=[makeRecruit(5),makeRecruit(4),makeRecruit(4)];");j=s.index("add.forEach(r=>news(`🔄",i)
s=s[:i]+'const add=shuffle((S.jr||[]).filter(r=>r.rk<=70&&r.to===null)).slice(0,ri(2,3));S.jr=(S.jr||[]).filter(r=>!add.includes(r));add.forEach(r=>{const lc=r.lc;rxAge(r);r.lc=lc;r.dw=S.week+ri(3,9);r.rc=1;(r.sl=r.sl||[]).push(["late","Moved up a year to start college early.",1]);S.recruits.push(r);});try{recProfiles1(add);}catch(e){}keySort(S.recruits,rkV).forEach((r,i)=>r.rk=i+1);'+s[j:]
r("S.recruits.forEach(r=>{if(r.to===null&&r.off&&r.int>=85&&schAvail()>0&&R()<.6){r.to=S.user;news(`🖊️ Late signee: ${r.st}★ ${r.fn} ${r.ln} picks ${u.name}.`);}});","S.vs={};")
r("recordSeason();try{seasonHonors();","recordSeason();try{rxPmEnd();}catch(e){console.warn('promises',e);}try{seasonHonors();")
r("S.teams.forEach(t=>{t.w=t.l=t.cw=t.cl=0;t.tb={rd:-2,seed:0};","S.teams.forEach(t=>{t.lrd=first?0:t.tb.rd;t.w=t.l=t.cw=t.cl=0;t.tb={rd:-2,seed:0};")
# ---- who leaves
r("r=a.base+a.pt+a.co+a.up+a.mo;","if(p.pmb===S.year)a.pm=.42;r=a.base+a.pt+a.co+a.up+a.mo+(a.pm||0);if(p.pmk===S.year)r*=.55;")
r('return k==="co"?"Coaching change":','return k==="pm"?"You broke your word to him":k==="co"?"Coaching change":')
r("function lvSay(p,t){","function lvSay(p,t){return rxPmSay(p)+lvSay0(p,t);}\nfunction lvSay0(p,t){")
# ---- the offseason has a summer now
r('const STEPS=["Season review","Coaching carousel","Departures","Transfer portal","Signing day","Staff & preseason"];','const STEPS=["Season review","Coaching carousel","Departures","Transfer portal","Signing day","Summer recruiting","Staff & preseason"];')
i=s.index(" else if(S.step===1){S.offers=[];fillVacancies();departures();");j=s.index("\n}",i)
s=s[:i]+''' else if(S.step===1){S.offers=[];fillVacancies();try{rxCarousel();}catch(e){console.warn("released",e);}departures();try{newsOff("carousel");}catch(e){}}
 else if(S.step===2){lvDecide();S.step=3;rxPortOpen();save();render();return;}
 else if(S.step===3){if(S.pw<3){rxPortStep();save();render();return;}if(S.autoRec)autoPortal();rxPNext(1);portalFill();signing();try{newsOff("signing");}catch(e){}}
 else if(S.step===4){genPool();S.step=5;rxRoll();save();render();return;}
 else if(S.step===5){if((S.sm||1)<3){S.sm++;rxRound();save();render();return;}S.sm=0;}
 else if(S.step===6){newSeason();return;}
 S.step++;save();render();'''+s[j:]
r("S.recruits.forEach(r=>{if(r.to===null){r.off=0;r.int=hcInt(r,T(id));}});","rxMove(old,id);")
r("return id===S.user?(r.off&&schAvail()>0&&r.int>=60):" if s.count("return id===S.user?(r.off&&schAvail()>0&&r.int>=60):") else "id===S.user?(r.off&&schAvail()>0&&r.int>=60):T(id).roster.length+(pend[id]||0)<13)","(id===S.user?(r.off&&schAvail()>0&&r.int>=42):T(id).roster.length+(pend[id]||0)<13)&&!rxFail(T(id),r))")
r("S.recruits.forEach(r=>{if(r.to!==null)S.signed.push(r);});","S.recruits.forEach(r=>{if(r.to!==null){r.sgn=1;S.signed.push(r);}});")
r("home:r.city?r.city+\", \"+r.hs:undefined,school:r.school,sv:2};t.roster.push(p);});","home:r.city?r.city+\", \"+r.hs:undefined,school:r.school,sv:2};if(r.to===S.user){if(rxPm(r).length)p.pm={k:r.pm.slice(),y:S.year};if(r.pmb)p.mor=48;}else if(r.int>=30)p.hi=r.int;t.roster.push(p);});")
r(" genRecruits();startSeason(false);try{classStory();}"," if(S.rolled!==S.year)genRecruits();S.sm=0;S.pw=0;startSeason(false);try{autoRecruit();rxPlans();}catch(e){console.warn('plans',e);}try{classStory();}")
# ---- scouts see skills now, and the younger class too
r("const pool=keySort(S.recruits.filter(r=>r.to===null&&!r.cut&&inReg(r,sx.asg)&&scl(r)<3),r=>(r.pot*.6+r.ovr*.4)+(scl(r)===0?6:0));","const pool=keySort(S.recruits.concat(S.jr||[]).filter(r=>r.to===null&&!r.cut&&inReg(r,sx.asg)&&(scl(r)<3||!r.gm)),r=>rkV(r)+(scl(r)===0?6:0)-(r.cl?4:0)+R()*5);")
i=s.index("seen.forEach(r=>{r.scl=Math.min(3,");j=s.index("best=keySort(seen,r=>r.pot)[0];",i)
s=s[:i]+"seen.forEach(r=>{rxSee(r,sx.r>=70?6:4);r.gm=1;});const gems=seen.filter(r=>rxGem(r)>=1),"+s[j:]
r("rp.ids.map(id=>{const r=S.recruits.find(x=>x.id===id);","rp.ids.map(id=>{const r=rxR(id);")
r("potential ${sx.r>=65?sc(r.pot):grade(r)}`;","potential ${sx.r>=65?sc(r.pot):grade(r)}${r.cl?', a junior':''}`;")
# ---- assistants take their recruits with them
r("S.vac=S.vac.filter(x=>x!==id);S.staff[role]=null;t.fired=0;","S.vac=S.vac.filter(x=>x!==id);S.staff[role]=null;t.fired=0;try{rxGone(s,role,t);}catch(e){}")
r("when his contract ran out.`);S.pool.push(s);S.staff[role]=null;","when his contract ran out.`);S.pool.push(s);S.staff[role]=null;rxGone(s,role);")
r("S.staff[v]=null;S.renew=(S.renew||[]).filter(x=>x!==v);S.pool.push(s);","S.staff[v]=null;S.renew=(S.renew||[]).filter(x=>x!==v);S.pool.push(s);rxGone(s,v);")
r("S.pool.splice(+v,1);if(cur)S.pool.push(cur);s.yrs=ri(2,4);staffTrait(s);S.staff[s.role]=s;","S.pool.splice(+v,1);if(cur){S.pool.push(cur);rxGone(cur,s.role);}s.yrs=ri(2,4);staffTrait(s);S.staff[s.role]=s;rxHired(s,s.role);")
r("staffTrait(S.staff[v]);S.ga=null;","staffTrait(S.staff[v]);rxAll().forEach(r=>{if(r.as==='GA')r.as=v;});S.ga=null;")
# ---- game nights
r("gateHook(g,W);if(g.h===S.user&&!g.n&&!g.ev","gateHook(g,W);try{rxVisit(g,W);}catch(e){console.warn('visit',e);}if(g.h===S.user&&!g.n&&!g.ev")
r("if(!quit)g.force.box=arcBoxFin();g.arc=1;","if(!quit)g.force.box=arcBoxFin();g.arc=1;if(A.cr&&A.cr.top)g.cp=+A.cr.top.toFixed(2);")
r("function arcTipSetup(){const A=ARC;","function arcTipSetup(){const A=ARC;try{rxTip();}catch(e){}")
# ---- the staff keeps your promises when it sets the lineup
r("if(S&&t.id===S.user&&S.autoLineup!==false)d=autoSlots(d);","if(S&&t.id===S.user&&S.autoLineup!==false)d=rxPmSt(autoSlots(d));")
r("m=tot>200?m.map(x=>x*200/tot):lnFill(m,d);}return m;}","m=tot>200?m.map(x=>x*200/tot):lnFill(m,d);}else if(S&&t.id===S.user)m=rxPmM(m,d);return m;}")
# ---- saves
r("c.recruits=(s.recruits||[]).map(pk);","c.recruits=(s.recruits||[]).map(pk);if(s.jr)c.jr=s.jr.map(pk);if(s.so)c.so=s.so.map(pk);")
r("(o.recruits||[]).forEach(up);","(o.recruits||[]).forEach(up);(o.jr||[]).forEach(up);(o.so||[]).forEach(up);")
r("try{fixSchools();}catch(e){}calcStr();","try{fixSchools();}catch(e){}calcStr();try{rxFix();}catch(e){console.warn('trail',e);}")
# ---- the desktop menus
r('["recruit|rec|hs","Prospects"],','["recruit|rec|hs","Prospects"],["recruit|rec|vis","Visits"],')
r('"recruit|rec|needs":cxNeeds,','"recruit|rec|vis":cxVis,"recruit|rec|needs":cxNeeds,')
r('if(pi===2&&S.phase==="season")return c("Points",','if(pi===2&&rxLive()&&key!=="recruit|rec|portal")return c("Points",')
r('S.pts?"am":"")+c("Scholarships",schAvail())+c("Visits",S.cv)+','S.pts?"am":"")+c("Scholarships",schAvail())+(S.phase==="season"?c("Visits",S.cv):"")+')
r('if(key==="recruit|rec|portal"&&S.phase==="off")return c("NIL left",money(S.nil),"am")+','if(key==="recruit|rec|portal"&&rxLate())return c("Points",S.pts,"am")+c("Visits",S.pv||0)+c("NIL left",money(S.nil))+')
r('"Meet your new class","Staff up and start again"]','"Meet your new class","Camps, AAU and next year\'s class","Staff up and start again"]')
r("st===4?cxSgn():st===5?cxSts():","st===4?cxSgn():st===5?cxSum():st===6?cxSts():")
r('data-act="step","","Continue to staff",1]' if s.count('data-act="step","","Continue to staff",1]') else '["step","","Continue to staff",1]','["step","","On to the summer",1]')
r("J=S.phase===\"off\"&&S.step>=2?[]:u.roster.filter(p=>p.yr>=4&&!p.rs);","J=rxRolled()?u.roster.filter(p=>!rxRet(u).includes(p)):S.phase===\"off\"&&S.step>=2?[]:u.roster.filter(p=>p.yr>=4&&!p.rs);")
r("if(r&&r.off&&r.to===null){toast(\"Pull the offer first\");return;}B.splice(i,1);if(UI.cs)","if(r&&r.off&&r.to===null){toast(\"Pull the offer first\");return;}if(r){r.plan=0;r.as=null;}B.splice(i,1);if(UI.cs)")
r('if(S.phase==="season"&&S.pts>=5&&!S.autoRec)L.push(','{const bd=T(S.user).roster.filter(p=>(rxPmStat(p)||[]).some(x=>!x[1])).length;if(S.phase==="season"&&bd)L.push([`${bd} promise${bd>1?"s":""} you\'re behind on`,"Fix it on the rotation page","cxn","rot",1]);const wv=S.recruits.filter(r=>r.to===S.user&&!r.sgn&&rxFirm(r)[2]<=1).length;if(wv)L.push([`${wv} commit${wv>1?"s are":" is"} wavering`,"Get him on the phone","cxn","recruit|rec|com",1]);}if(S.phase==="season"&&S.pts>=5&&!S.autoRec)L.push(')
r('CATS.filter(z=>z!=="Playing time").map(z=>{const n=gradeFor(u,z)','CATS.filter(z=>z!=="Playing time"&&z!=="Close to home").map(z=>{const n=gradeFor(u,z)')
r("r.su=r.su.filter(s=>keep.has(s[0]));if(inRace(r)&&!keep.has(S.user)){","r.su=r.su.filter(s=>keep.has(s[0]));/* he gives you the first month to get in the race */if(n>=10&&S.week<5&&S.week>=0&&r.dw>S.week+2&&pullOf(r)>=.5)return;if(inRace(r)&&!keep.has(S.user)){")
r("function bestPitch(r,kind){return keySort(CATS.slice(),c=>pitchEV(r,c,kind))[0];}","function bestPitch(r,kind){return keySort(CATS.slice(),c=>pitchEV(r,c,kind)-(c===\"NIL\"&&!(rxKnown(r,c)&&wants(r)[c]>=2)?.3:0))[0];}")
r("r.cut=1;r.off=0;if(r.int>=30&&r.st>=3)news(","const kn=r.off||r.plan||r.as||(S.bb||[]).includes(r.id);r.cut=1;r.off=0;r.plan=0;r.as=null;if(kn&&r.st>=2)news(")
# ---- the rest of the offseason, in words
i=s.index(' else if(S.step===3){h+=lvNews()+`<p class="muted">Everyone in here');j=s.index("\n",i)
s=s[:i]+' else if(S.step===3){const P9=S.prL||{won:[],lost:[]};h+=lvNews()+`<p><b>Week ${S.pw} of 3: ${RXPR[S.pw-1].toLowerCase()}.</b> Everybody can play right away, and this is the only transfer they get. Call them, get them on campus, and see who picks you. Late high school recruits decide during these weeks too.</p>${P9.won.length?`<p class="W">You landed ${P9.won.map(esc).join(", ")}.</p>`:""}${P9.lost.length?`<p class="muted">Missed on ${P9.lost.slice(0,6).map(esc).join(", ")}.</p>`:""}<div class="btns"><button class="btn pri" data-act="portaltab">Go to the portal</button><button class="btn" data-act="step">${S.pw<3?"Next week":"Finish and sign everybody"}</button></div>`;}'+s[j:]
r('data-act="step">Continue to staff</button>','data-act="step">On to the summer</button>')
r(" else if(S.step===5){h+=`<p class=\"muted\">Hire or fire"," else if(S.step===5){h+=rxOffSum();}\n else if(S.step===6){h+=`<p class=\"muted\">Hire or fire")
r('toast(n?`Added ${n} transfer${n>1?"s":""}`:"No good fits found");','toast(n?`Your staff made ${n} offer${n>1?"s":""}`:rxLate()?"The staff is working the ones you already offered":"The portal is closed");')
r(" ${lnMeter(left)}<div class=\"mn-l\">"," ${rxPmBar()}${lnMeter(left)}<div class=\"mn-l\">")
r('Recruiting:["cxn","recruit|rec|board","Go to the big board"]','Recruiting:["cxn",S.phase==="off"&&S.step===3?"recruit|rec|portal":"recruit|rec|board",S.phase==="off"&&S.step===3?"Go to the portal":"Go to the big board"]')
open(P,"w").write(s);print("trail ok")
