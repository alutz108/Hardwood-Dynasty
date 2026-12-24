import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1800,"height":1000});pg.on("pageerror",lambda e:print("ERR",str(e)[:300]));await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        await pg.evaluate("""(cf)=>{TEAMDEF.forEach(realignTeam);const L=TEAMDEF.filter(t=>cf.includes(t.conf));document.body.innerHTML='<div id="z" style="background:#1c2230;color:#fff;display:grid;grid-template-columns:repeat(6,1fr);gap:6px 10px;padding:8px;font:12px sans-serif;width:1780px">'+L.map(t=>'<div style="text-align:center">'+esc(t.name)+'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px">'+['h','a','c'].map(w=>kitPic(t,w,92)).join('')+'</div></div>').join('')+'</div>';}""",sys.argv[2:])
        await pg.wait_for_timeout(2500);await (await pg.query_selector("#z")).screenshot(path=sys.argv[1]);await b.close()
asyncio.run(main())
