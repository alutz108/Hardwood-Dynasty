import asyncio
from playwright.async_api import async_playwright
JS="""()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const o=[];let bad=0,n=0;newGame(TEAMDEF.findIndex(t=>t.name==='Duke'),'A');S.teams.forEach(t=>{const d=autoSlots(depth(t));n++;const f=d.slice(0,5);if(f[4].ht<79||f[0].ht>79||f[4].pos==='G'){bad++;if(o.length<6)o.push(t.name+' '+f.map(p=>p.pos+' '+fmtHt(p.ht)+' '+p.ovr).join(', ')+' || '+d.slice(5,10).map(p=>p.pos+' '+p.ovr).join(','));}});return bad+'/'+n+'\\n'+o.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        for f in ("base81_fo.html","index_fo.html"):
            await pg.goto("file:///home/claude/fo/"+f);await pg.wait_for_timeout(500);print(f,await pg.evaluate(JS))
        await b.close()
asyncio.run(main())
