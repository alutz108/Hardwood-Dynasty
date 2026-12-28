import asyncio,re
src=open('/home/claude/fo/padtest.py').read();FAKE=re.search(r'FAKE="""(.*?)"""',src,re.S).group(1)
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1366,"height":768});pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.add_init_script('('+FAKE+')()')
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{conn();PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'L');UI.modal=null;render();arcSetup();}")
        async def pr(i):
            await pg.evaluate("i=>bt(i,3)",i);await pg.wait_for_timeout(200)
            return await pg.evaluate("()=>{const e=GP.el||document.activeElement;return (e&&e.dataset&&(e.dataset.k||e.dataset.act)+'/'+e.dataset.v)+' | '+UI.kit+' '+UI.kit2}")
        for n,i in tuple([("up",12)]*7+[("left",14)]*4+[("right",15)]*6+[("X",0),("left",14),("X",0),("up",12),("X",0),("down",13),("left",14),("left",14),("left",14),("X",0)]):print(n,await pr(i))
        await b.close()
asyncio.run(main())
