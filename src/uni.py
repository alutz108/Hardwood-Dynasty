import asyncio
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1180,"height":820});pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'Coach Lutz');UI.modal=null;const g=userGames().find(g=>g.h===S.user&&!g.n);g.a=S.teams.find(t=>t.name==='Duke').id;S.day=g.d;UI.show='off';render();}")
        await pg.evaluate("()=>{arcSetup();}");await pg.wait_for_timeout(500);await pg.screenshot(path=O+"/un1.png")
        K='[data-act=arcset][data-k=kit2]'
        print(await pg.evaluate("()=>{const g=nextUserGame();return [T(g.h).name,T(g.a).name]}"))
        r=[]
        for v in ("c","h","a"):
            await pg.click(f'{K}[data-v={v}]');await pg.wait_for_timeout(150);r.append(await pg.evaluate("()=>{const g=nextUserGame(),K=kitPair(T(S.user),T(g.h===S.user?g.a:g.h),g.h===S.user);return [UI.kit2,K.map(k=>k.w+':'+k.base).join(),/harder to tell/.test(document.querySelector('.modal').textContent)]}"))
        print(r)
        await pg.click(f'{K}[data-v=h]');await pg.click('[data-act=arcset][data-k=kit][data-v=h]');await pg.wait_for_timeout(150);await pg.screenshot(path=O+"/un2.png")
        await pg.click(f'{K}[data-v=auto]');print(await pg.evaluate("()=>UI.kit2"))
        await pg.click('[data-act=arcset][data-k=kit][data-v=c]');await pg.click(f'{K}[data-v=c]')
        await pg.click('[data-act=arcgo]');await pg.wait_for_timeout(6000)
        print(await pg.evaluate("()=>[!!ARC,ARC&&kitPick().map(k=>k.t.name+k.w)]"))
        await pg.set_viewport_size({"width":390,"height":844});await pg.evaluate("()=>{arcClose();arcSetup();}");await pg.wait_for_timeout(500);await pg.screenshot(path=O+"/un3.png")
        await b.close()
asyncio.run(main())
