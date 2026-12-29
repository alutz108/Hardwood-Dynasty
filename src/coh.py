# coh.py FILE TEAM : follow every freshman of year 1 to the end, and the user's own team every summer
import asyncio,sys
from playwright.async_api import async_playwright
JS="""async(tn0)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name===tn0),'A');S.autoRec=true;UI.modal=null;save=()=>{};render=()=>{};const out=[];
const C=new Map();S.teams.forEach(t=>t.roster.forEach(p=>{if(p.yr===1)C.set(p.id,{t:t.id,P:POWERC.has(t.conf),o:''});}));
for(let y=0;y<5;y++){let g=0;while(S.phase!=='off'&&g++<400){ALERTQ=[];simUntil(S.day);await 0;}
 const u0=T(S.user),me=u0.roster.map(p=>[p.id,p.fn+' '+p.ln,p.yr,p.ovr,moodOf(p),p.rs]),rec0=u0.w+'-'+u0.l;let dep=null;const at=new Map();S.teams.forEach(t=>t.roster.forEach(p=>at.set(p.id,p.yr>=4&&!p.rs)));let L=[];const nba=new Set();const lv=leave;leave=(p,t)=>{if(p.yr<4||p.rs)nba.add(p.id);return lv(p,t);};
 while(S.phase==='off'&&g++<900){if(S.fired&&S.offers.length){S.offers=[];}S.fired=false;const s0=S.step;advanceStep();if(s0===1){L=S.portal.map(e=>[e.p.id,e.why,e.p.ovr,e.from]);dep=JSON.parse(JSON.stringify({n:S.dep.nba.map(p=>p.ln+' '+p.ovr),p:S.dep.portal.map(p=>p.ln+' '+p.ovr+' '+(L.find(l=>l[0]===p.id)||[])[1]),t:u0.roster.filter(p=>p.tst).map(p=>p.ln+' '+p.ovr+' pk'+p.tst[0])}));}}
 leave=lv;out.push(`y${y+1} ${u0.name} ${rec0} out: portal [${dep.p.join('; ')}] nba [${dep.n.join('; ')}] testing [${dep.t.join('; ')}] roster ${u0.roster.length} new ${u0.roster.filter(p=>!me.some(m=>m[0]===p.id)).length} yrs ${[1,2,3,4].map(i=>u0.roster.filter(p=>p.yr===i).length)}`);
 const now=new Map();S.teams.forEach(t=>t.roster.forEach(p=>now.set(p.id,t.id)));
 C.forEach((c,id)=>{if(c.o)return;if(!at.has(id)){c.o='cut';return;}if(at.get(id)&&!now.has(id)){c.o='four';return;}if(nba.has(id)){c.o='nba';return;}if(!now.has(id)){c.o='gone';return;}if(now.get(id)!==c.t)c.o='tr';});}
const f=P=>{const L=[...C.values()].filter(c=>P===null||c.P===P),k={};L.forEach(c=>k[c.o||'still']=(k[c.o||'still']||0)+1);return Object.entries(k).map(([a,b])=>a+' '+(b/L.length*100).toFixed(0)+'%').join(', ');};
out.push('freshmen of year 1, power: '+f(true));out.push('the rest: '+f(false));return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);print(await pg.evaluate(JS,sys.argv[2]));await b.close()
asyncio.run(main())
