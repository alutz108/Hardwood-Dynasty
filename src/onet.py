# nobody transfers twice
import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Dayton'),'A');S.autoRec=true;UI.modal=null;save=()=>{};render=()=>{};const o=[];let say='';
for(let y=0;y<4;y++){let g=0;while(S.phase!=='off'&&g++<400){ALERTQ=[];simUntil(S.day);await 0;}while(S.phase==='off'&&g++<900){S.fired=false;S.offers=[];const s0=S.step;if(s0===1){const n=S.teams.flatMap(t=>t.roster).filter(p=>lvUsed(p)&&lvStay(p)).length;advanceStep();o.push(['portal',S.portal.length,'twice',S.portal.filter(e=>e.p.prev&&e.p.prev.length>1).length,'locked in',n]);}else advanceStep();}
 const all=S.teams.flatMap(t=>t.roster);o.push(['max prev',Math.max(...all.map(p=>(p.prev||[]).length)),'with build',all.filter(p=>p.lb!==undefined).length+'/'+all.length]);const t=T(S.user).roster.find(p=>lvUsed(p)&&lvStay(p));if(t)say=lvSay(t,T(S.user))+' '+riskTxt(t,T(S.user));}o.push(say);return o.map(x=>x.join?x.join(' '):x).join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
