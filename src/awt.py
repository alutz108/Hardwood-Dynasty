# awt.py FILE OUT : a finished season's awards page on the full screen menus and on a phone, then the trip from Home to the full calendar and back every way there is
import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad/"+sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1440,"height":900});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'Coach Lutz');UI.modal=null;UI.tab='home';render();}");await pg.wait_for_timeout(500)
        K="()=>document.querySelector('.cx-m').dataset.key"
        async def cal():
            await pg.click('.cx-wb [data-act=cxn]');await pg.wait_for_timeout(150);return await pg.evaluate(K)
        for nm,go in [("click Home",lambda:pg.click('.cx-n [data-v="0"]')),("key 1",lambda:pg.keyboard.press("1")),("R2 twice",lambda:pg.evaluate("()=>{cxStep('page',1);cxStep('page',1);}")),("Back",lambda:pg.keyboard.press("Escape"))]:
            c=await cal();await go();await pg.wait_for_timeout(150);k=await pg.evaluate(K);print(nm,c,"->",k)
            await pg.evaluate("()=>{UI.cxL={};cxGo('home');}");await pg.wait_for_timeout(100)
        await pg.evaluate("()=>cxGo('recruit|rec|hs')");await pg.evaluate("()=>{const b=document.querySelector('.cx-u [data-v=\"recruit|rec|portal\"]');b.click();}");await pg.click('.cx-n [data-v="1"]');a=await pg.evaluate(K);await pg.click('.cx-n [data-v="2"]');print("remembers the tab you were on:",a,await pg.evaluate(K))
        await pg.evaluate("async()=>{UI.modal=null;for(let i=0;i<220&&S.phase==='season'&&!(S.awards&&S.awards.post&&S.awards.post.mop);i++){stepDay();UI.modal=null;if(i%6===5)await new Promise(r=>setTimeout(r,0));}UI.modal=null;cxGo('rank|rank|aw');}");await pg.wait_for_timeout(600);print(await pg.evaluate("()=>[S.day,!!(S.awards&&S.awards.post)]"));await pg.screenshot(path=O+"_w.png")
        await pg.evaluate("()=>{UI.seg.aw='pre';render();}");await pg.wait_for_timeout(200);await pg.screenshot(path=O+"_pre.png");await pg.evaluate("()=>{UI.seg.aw='post';}")
        await pg.set_viewport_size({"width":1100,"height":620});await pg.evaluate("()=>render()");await pg.wait_for_timeout(300);await pg.screenshot(path=O+"_s.png")
        await pg.set_viewport_size({"width":390,"height":844});await pg.evaluate("()=>{UI.tab='rank';UI.seg.rank='aw';render();}");await pg.wait_for_timeout(500);await pg.screenshot(path=O+"_p.png",full_page=True);print("phone wide",await pg.evaluate("()=>document.documentElement.scrollWidth"));await b.close()
asyncio.run(main())
