# v132: old-school rosters. Players stay four years unless there is a reason to go
import re
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def cut(name):
    """take a whole top-level function out"""
    global s
    k="\nfunction "+name+"(";assert s.count(k)==1,name
    i=s.index(k);j=re.compile(r"\n(?=function |const |let |/\*)").search(s,i+1).start();s=s[:i]+s[j:]
for f in ("portalRisk","riskTxt","portalWhy"):cut(f)
r("\nfunction nilRow(p){","\n"+open("/home/claude/fo/loyal.js").read()+"function nilRow(p){")
# --- the end of the year
r('S.nbaAll=[];S.portal=[];const dpool=[];','S.nbaAll=[];S.portal=[];const dpool=[],nb=new Map();lvBoard();S.teams.forEach(t=>{t.mny=t.roster.reduce((a,p)=>a+(p.s.min||0),0);t.roster.forEach(p=>{delete p.tst;delete p.nw;if(lvBoard().has(p.id))nb.set(p.id,lvNba(p,t));});});')
a=s.index("  const dec=p.ovr>=82&&R()<");b=s.index("  keep.push(p);});t.roster=keep;});",a)
s=s[:a]+"""  const nx=nb.get(p.id)||{go:0,tst:0},rr=R();
  if(rr<nx.go){if(t.id===S.user)mine.nba.push(p);leave(p,t);dpool.push([p,t]);S.nbaAll.push([p.fn+" "+p.ln,t.id,p.ovr]);if(nx.pk<=14||t.id===S.user)news(`${p.fn} ${p.ln} (${t.name}) declared for the NBA Draft.`);return;}
  if(rr<nx.go+nx.tst){p.tst=[nx.pk,nx.lv];if(t.id===S.user||nx.pk<=20)news(`${p.fn} ${p.ln} (${t.name}) is testing the NBA waters. He can still come back to school.`);if(t.id===S.user)try{inboxAdd("Team",`${p.fn} ${p.ln} is testing the waters`,"He put his name in to hear what NBA teams think. He can pull it out and come back. Talk to him on the Departures screen.");}catch(e){}keep.push(p);return;}
  const L=lvRisk(p,t,i);
  if(R()<L.r){let why=portalWhy(p,t,i),fol;const w=L.key==="co"&&t.went!==undefined&&t.went!==null?T(t.went):null;if(w&&R()<.5&&p.ovr<=w.pr*.4+58&&p.ovr>=w.pr*.4+34){fol=w.id;why=`Following his coach to ${w.name}`;}
   careerAdd(p,t);p.s=z();p.prev=(p.prev||[]).concat(t.name);const e={p,from:t.id,ask:nilAsk(p),why};if(fol!==undefined)e.fol=fol;S.portal.push(e);if(t.id===S.user)mine.portal.push(p);return;}
"""+s[b:]
r("if(S.nil===undefined)S.nil=nilBudget();runDraft(dpool);","if(S.nil===undefined)S.nil=nilBudget();S.dpool=dpool.map(e=>[e[0],e[1].id]);")
r('fillVacancies();departures();try{newsOff("carousel");newsOff("draft");}catch(e){}}\n else if(S.step===2){}','fillVacancies();departures();try{newsOff("carousel");}catch(e){}}\n else if(S.step===2){lvDecide();}')
# coaches: who left for where, and a flag that used to stay on your own team forever
r('S.teams.forEach(t=>{if(t.id===S.user)return;const co=t.coach,g=t.w+t.l','S.teams.forEach(t=>{t.went=null;if(t.id===S.user){t.fired=0;return;}const co=t.coach,g=t.w+t.l')
r('f.coach=null;f.fired=1;S.carousel.push(`${t.name} hired','f.coach=null;f.fired=1;f.went=t.id;S.carousel.push(`${t.name} hired')
r('T(old).coach=null;T(old).fired=1;','T(old).coach=null;T(old).fired=1;T(old).went=id;')
r("S.signed=[];S.dep=null;S.review=null;","S.teams.forEach(t=>{t.fired=0;t.went=null;delete t.mny;t.roster.forEach(p=>{delete p.nw;delete p.tst;});});S.signed=[];S.dep=null;S.review=null;")
# --- the portal: a coach's own players follow him, and nobody disappears
r('e.bids=e.su.length;e.ask=Math.max(10,Math.round(nilAsk(p)*(1+.08*e.bids)/5)*5);','e.bids=e.su.length;e.ask=Math.max(10,Math.round(nilAsk(p)*(1+.08*e.bids)*(e.fol===S.user?.6:1)/5)*5);')
r("(e.from===S.user?-.5:0))*(1+(m-1)*1.6)","(e.from===S.user?-.5:0)+(e.fol===S.user?.45:e.fol!==undefined?-.35:0))*(1+(m-1)*1.6)")
a=s.index("\nfunction portalFill(){");b=s.index("\nfunction signing(){",a)
s=s[:a]+"""
function portalFill(){
 const pend={};S.recruits.forEach(q=>{if(q.to!==null)pend[q.to]=(pend[q.to]||0)+1;});const full=(t,n)=>t.roster.length+(pend[t.id]||0)>=n,put=(e,t)=>{e.p.s=z();e.p.nw=1;t.roster.push(e.p);};
 S.portal=S.portal.filter(e=>{if(e.fol===undefined||e.fol===S.user)return true;const t=T(e.fol);if(full(t,15))return true;put(e,t);return false;});
 const order=keySort(S.teams.filter(t=>t.id!==S.user),t=>t.pr+R()*20);
 for(let pass=0;pass<3&&S.portal.length;pass++)order.forEach(t=>{if(full(t,pass?13:14)||!S.portal.length)return;let k=-1,v9=-9,n9=0;const so=styleOf(t),hv={};t.roster.forEach(p=>hv[p.pos]=(hv[p.pos]||0)+1);for(let i=0;i<S.portal.length&&n9<12;i++){const e=S.portal[i];if(e.from===t.id||e.p.ovr>t.pr*.4+54||e.p.ovr<t.pr*.4+34)continue;const v=sfit(e.p,so)-n9*.12+((e.su||[]).some(q=>q[0]===t.id)?.8:0)+((hv[e.p.pos]||0)<IDEAL[e.p.pos]-1?.7:0);n9++;if(v>v9){v9=v;k=i;}}if(k<0)return;put(S.portal.splice(k,1)[0],t);});
 /* nobody called, so he goes back to where he was */
 S.portal.forEach(e=>{if(e.from<0||e.from===S.user)return;const t=T(e.from);if(full(t,14))return;e.p.s=z();(e.p.prev||[]).pop();t.roster.push(e.p);});
 S.portal=[];
}"""+s[b:]
r("for(let i=0;i<30;i++){let nm,sch,pos","for(let i=0;i<14;i++){let nm,sch,pos")
r("if(R()<ch){S.nil-=cost;e.p.s=z();u.roster.push(e.p);","if(R()<ch){S.nil-=cost;e.p.s=z();e.p.nw=1;u.roster.push(e.p);")
r("if(R()<portalChance(e)){S.nil-=e.ask;e.p.s=z();u.roster.push(e.p);","if(R()<portalChance(e)){S.nil-=e.ask;e.p.s=z();e.p.nw=1;u.roster.push(e.p);")
# --- scholarships: nobody signs more players than he has room for
r("return 15-u.roster.filter(p=>p.yr<4).length-myCommits().length;}","return 15-u.roster.filter(lvStay).length-myCommits().length;}\nfunction lvRoom(t){const n=t.roster.filter(lvStay).length;return n>=15?0:Math.max(1,13-n);}")
r("function recruitDecisions(){const cls={};","function recruitDecisions(){const cls={},rm={};S.teams.forEach(t=>rm[t.id]=lvRoom(t));")
r("if((cls[s[0]]||0)<6)s[1]=","if((cls[s[0]]||0)<rm[s[0]])s[1]=")
r("const ok=([id])=>id!==S.user||(r.off&&schAvail()>0),elig","const ok=([id])=>id!==S.user?(cls[id]||0)<rm[id]:(r.off&&schAvail()>0),elig")
r("while(set.size<n&&g++<90)set.add(wpick(c,x=>Math.pow(x.pr,","while(set.size<n&&g++<90)set.add(wpick(c,x=>clamp(lvRoom(x)/3,.25,1.5)*Math.pow(x.pr,")
r("let b9=0,v9=-9;for(let i=0;i<Math.min(9,free.length);i++){const v=sfit(free[i],styleOf(t))-i*.16;","let b9=0,v9=-9;const np=lvPos(t,1);for(let i=0;i<Math.min(16,free.length);i++){const v=sfit(free[i],styleOf(t))-i*.16+(np&&free[i].pos===np?1.6:0);")
r("while(t.roster.length<13)t.roster.push(newPlayer(pick(POS),","while(t.roster.length<13)t.roster.push(newPlayer(lvPos(t)||pick(POS),")
# --- NIL: still there, a lot quieter
r("slice(0,4).forEach(p=>{if(p.ovr<74||p.asked","slice(0,3).forEach(p=>{if(p.ovr<78||p.asked")
r("if(R()<.05){p.asked=1;const ask","if(R()<.015){p.asked=1;const ask")
r("f[0].mor=clamp(moodOf(f[0])-12,0,100);news(","f[0].mor=clamp(moodOf(f[0])-6,0,100);news(")
r("Paying near it keeps him happy and less likely to transfer.","A deal helps, but most players stay for minutes, winning and the coach.")
r("the rest of the budget covers raises and the transfer portal.","the rest of the budget covers raises and the transfer portal. Players don't leave over money alone.")
# a starter was marked down for being listed fifth instead of first, and moods could only sink
r("const e=byO.indexOf(p),diff=e<0?0:i-e;let m=moodOf(p)+clamp(-diff*1.2,-6,4)","const e=byO.indexOf(p);let diff=e<0?0:i-e;if(diff>0)diff=i<5?0:i<8?diff*.5:diff;let m=moodOf(p)+clamp(-diff,-6,3)")
r("m+=(70-m)*.04;p.mor=","m+=(70-m)*.08;p.mor=")
# --- the screens
a=s.index(" else if(S.step===2){const d=S.dep;const lst=(a,l)=>");b=s.index("  h+=`<div class=\"btns\"><button class=\"btn pri\" data-act=\"step\">Open the transfer portal</button></div>`;}",a)
s=s[:a]+" else if(S.step===2){h+=lvDep();\n"+s[b:]
r("else if(S.step===3){h+=`<p class=\"muted\">Make offers","else if(S.step===3){h+=lvNews()+`<p class=\"muted\">Make offers")
r('function cxPst(){const u=T(S.user);return `<div class="cx-p" data-sc="a">','function cxPst(){const u=T(S.user);return `<div class="cx-p" data-sc="a">${lvNews()}')
r('p.yr<4&&portalRisk(p,pt)>=.12?retainBtn(p):""','lvStay(p)&&(portalRisk(p,pt)>=.1||lvNba(p,pt).all>=.12)?retainBtn(p):""')
r('· Transfer risk: ${riskTxt(p,pt)}','· Leaving: ${riskTxt(p,pt)}')
r('" · "+esc(p.injr):""}</div>${nilRow(p)}','" · "+esc(p.injr):""}<br>${lvSay(p,pt)}</div>${nilRow(p)}')
r("Chance he leaves: ${riskTxt(p,u)}. Work ethic:","${lvSay(p,u)} Work ethic:")
r("L=u.roster.filter(p=>p.yr<4&&!p.rs).map(p=>({p,r:portalRisk(p,u)}))","L=u.roster.filter(lvStay).map(p=>({p,r:Math.max(portalRisk(p,u),lvNba(p,u).all)}))")
r("You'll have ${money(S.nil||0)} in NIL money to work with, plus whatever comes off the books.","Most players stay four years, so it's a short list: guys who are buried on the bench, guys whose coach left, and small-school players who outgrew their level.")
r('if(a==="retain"){retain(+v);return;}','if(a==="retain"){retain(+v);return;}\n if(a==="lvtalk"){lvTalk(+v);return;}')
r("Your staff makes offers and spends your points each week, and works the transfer portal in the offseason.","Your staff makes offers and spends your points each week, and works the transfer portal in the offseason.",1)
open(P,"w").write(s);print("loyal ok")
