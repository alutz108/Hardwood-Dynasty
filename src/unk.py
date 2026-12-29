import asyncio
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader"]);pg=await b.new_page(viewport={"width":1440,"height":820});pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]));ev=pg.evaluate
        S="()=>{const g=nextUserGame();return JSON.stringify([g.id,UI.kitG,UI.kit||null,UI.kit2||null,[...document.querySelectorAll('[data-act=arcset][aria-pressed=true][data-k^=kit]')].map(e=>e.dataset.k+':'+e.dataset.v)])}"
        async def seq(t):
            print("==",t,await ev(S));L=await ev("()=>[...document.querySelectorAll('[data-act=arcset][data-k^=kit]')].map(e=>[e.dataset.k,e.dataset.v])")
            L=[]
            for tb,kk in (('kit','kit'),('kit2','kit2')):
                await pg.click(f'[data-act=arcset][data-k=kitt][data-v={tb}]');L+=[('kitt',tb)]+[tuple(x) for x in await ev("k=>[...document.querySelectorAll('[data-act=arcset][data-k='+k+']')].map(e=>[e.dataset.k,e.dataset.v])",kk)]
            for k,v in L:
                await pg.click(f'[data-act=arcset][data-k={k}][data-v={v}]');await pg.wait_for_timeout(60);r=await ev(S);ok=('"%s:%s"'%(k,v)) in r;print("  ",k,v,"ok" if ok else "NOT PICKED",r)
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(1200);await pg.keyboard.press("a");await pg.wait_for_timeout(400)
        await pg.click('[data-act=qm-go][data-v=exh]');await pg.wait_for_timeout(1500);await pg.click('[data-act=qx-play]');await pg.wait_for_timeout(600);await pg.screenshot(path=O+"/uk1.png");await seq("exhibition")
        await pg.keyboard.press("Escape");await pg.wait_for_timeout(200);await pg.keyboard.press("Escape");await pg.wait_for_timeout(400)
        await pg.click('[data-act=qm-go][data-v=tour]');await pg.wait_for_timeout(900);await pg.click('[data-act=qt-size][data-v="8"]');await pg.click('[data-act=qt-start]');await pg.wait_for_timeout(500)
        print(await ev("()=>[...document.querySelectorAll('[data-act^=qt-]')].map(e=>e.dataset.act).filter((x,i,a)=>a.indexOf(x)===i).join()"))
        try:
            await pg.click('[data-act=qt-play]');await pg.wait_for_timeout(500);await seq("tournament")
        except Exception as e:print("tour",str(e)[:200])
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600)
        await ev("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'L');UI.modal=null;render();arcSetup();}");await pg.wait_for_timeout(300);await seq("dynasty")
        await ev("()=>{UI.modal=null;let g=0;while(S.phase!=='conf'&&S.phase!=='ncaa'&&S.phase!=='off'&&g++<60)simUntil(S.day+3);render();arcSetup();}");await pg.wait_for_timeout(300)
        try:await seq("dynasty "+await ev("()=>S.phase"))
        except Exception as e:print(str(e)[:200])
        await b.close()
asyncio.run(main())
