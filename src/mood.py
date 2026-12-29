import asyncio,sys
from playwright.async_api import async_playwright
JS="""async(ts)=>{PROFILE={id:'p',name:'A'};save=()=>{};render=()=>{};const out=[];TEAMDEF.forEach(realignTeam);for(const tn0 of ts){newGame(TEAMDEF.findIndex(t=>t.name===tn0),'A');S.autoRec=true;UI.modal=null;
for(let y=0;y<2;y++){let g=0;while(S.phase!=='off'&&g++<400){ALERTQ=[];simUntil(S.day);await 0;}const u=T(S.user),d=depth(u);out.push(u.name+' '+u.w+'-'+u.l+' '+d.map(p=>p.ovr+(lvStay(p)?'':'s')+':'+moodOf(p)+'/'+Math.round(portalRisk(p,u)*100)+(lvNba(p,u).all>.05?'N'+Math.round(lvNba(p,u).all*100):'')).join(' ')+' req '+(S.req||[]).length+' nil '+S.nil);S.fired=false;
 while(S.phase==='off'&&g++<900){S.fired=false;S.offers=[];advanceStep();}}}return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(JS,sys.argv[1:]));await b.close()
asyncio.run(main())
