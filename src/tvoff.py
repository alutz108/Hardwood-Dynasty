import asyncio,sys
from playwright.async_api import async_playwright
D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);x=await b.new_context(viewport={"width":1440,"height":900});pg=await x.new_page();pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        U="file:///home/claude/fo/index_fo.html";await pg.goto(U);await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'C');S.inv=[];UI.modal=null;render();arcSetup();}");await pg.wait_for_timeout(400)
        st="()=>[tvtPref(),localStorage.getItem('hdTvt'),[...document.querySelectorAll('.modal [data-k=tvt]')].map(b=>b.textContent+(b.classList.contains('on')?'*':'')).join(' ')]"
        print("start",await pg.evaluate(st));await pg.click('.modal [data-k=tvt][data-v=off]');await pg.wait_for_timeout(200);print("off",await pg.evaluate(st))
        await pg.evaluate("()=>document.querySelector('.modal [data-k=tvt]').scrollIntoView({block:'center'})");await pg.screenshot(path=D+"tvoff.png")
        # the same switch everywhere, and off means off in a game
        print("in a game",await pg.evaluate("""async()=>{UI.show='off';UI.modal=null;arcOpen(userGames()[0],{mins:8});await new Promise(r=>{let n=0;const f=()=>ARC.ros||n++>50?r():setTimeout(f,100);f();});const A=ARC,o=[];A.per=1;A.tvD=null;A.clock=200;o.push('due '+tvtDue(),'run '+tvtRun());A.state='dead';o.push('after a basket '+tvtMade(0));const R0=arcPMRows('set').find(r=>r.t==='TV timeouts');o.push('pause says '+R0.v);R0.lr(1);o.push('flipped '+tvtPref()+' due '+tvtDue()+' '+arcPMRows('set').find(r=>r.t==='TV timeouts').v);arcPMRows('set').find(r=>r.t==='TV timeouts').lr(1);o.push('back '+tvtPref());arcClose();return o}"""))
        await pg.goto(U);await pg.wait_for_timeout(600);print("after closing and reopening",await pg.evaluate("()=>{qmOpts();return [tvtPref(),[...document.querySelectorAll('.modal [data-k=tvt]')].map(b=>b.textContent+(b.classList.contains('on')?'*':'')).join(' ')]}"))
        await b.close()
asyncio.run(main())
