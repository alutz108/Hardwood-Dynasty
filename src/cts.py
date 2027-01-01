# the courts page with a full set of made-up logos: every tab, a big court, changing a logo, and from the main menu
import asyncio,sys,glob,os,time
from playwright.async_api import async_playwright
D="/tmp/claude-0/s/262365429612/scratchpad/";Q=sorted(glob.glob(D+"real1*"))[-1];P=D+"prcts"
NEW="()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');UI.modal=null;SFX.on=false;render();}"
async def main():
    async with async_playwright() as p:
        fresh=not os.path.exists(P);cx=await p.chromium.launch_persistent_context(P,viewport={"width":1440,"height":900});E=[];pg=await cx.new_page();pg.on("pageerror",lambda e:E.append(str(e.stack)[:400]));pg.on("console",lambda m:E.append(m.text[:200]) if m.type=="warning" and "court" in m.text else None)
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(1500);await pg.evaluate(NEW)
        if fresh:
            await pg.evaluate("()=>lgShow()")
            async with pg.expect_file_chooser() as fc:await pg.click('[data-act="lg"][data-v="dir"]')
            await (await fc.value).set_files(Q);await pg.wait_for_timeout(300);await pg.wait_for_function("()=>!LG.busy&&LG.rep",timeout=400000)
        done="()=>{const H=innerHeight;return [...document.querySelectorAll('canvas.fg-c:not(.on)')].filter(c=>{const r=c.getBoundingClientRect();return r.bottom>-260&&r.top<H+260;}).length===0}"
        await pg.evaluate("()=>lgShow()");await pg.click('[data-act="fg"][data-v="open"]')
        for g in "cfemh":
            await pg.click(f'[data-v="g-{g}"]');t=time.time();await pg.wait_for_function(done,timeout=90000);await pg.wait_for_timeout(700);print(g,"first screen",round(time.time()-t,1),await pg.evaluate("()=>[document.querySelectorAll('.fg-b').length,document.querySelectorAll('.fg-b em').length,document.querySelector('.fg-p').innerText]"));await pg.screenshot(path=D+f"ct_{g}.png")
        await pg.click('[data-v="g-c"]');await pg.wait_for_timeout(300);await pg.evaluate("()=>document.querySelector('.sheet').scrollTop=900");await pg.wait_for_timeout(300);await pg.wait_for_function(done,timeout=90000);await pg.wait_for_timeout(700);await pg.screenshot(path=D+"ct_c2.png")
        await pg.click('[data-k="c:SWAC"]');await pg.wait_for_function(done,timeout=60000);await pg.wait_for_timeout(1500);await pg.screenshot(path=D+"ct_big.png")
        async with pg.expect_file_chooser() as fc:await pg.click('[data-act="lg"][data-v="one"]')
        await (await fc.value).set_files(glob.glob(Q+"/acc-conference.png"));await pg.wait_for_timeout(2500);print("changed",await pg.evaluate("()=>[!!document.querySelector('.fg-x.on'),LG.m['ev:cf:SWAC'].f,document.querySelector('.fg h3').innerText]"))
        await pg.click('[aria-label="Next court"]');await pg.wait_for_timeout(1500);print("next",await pg.evaluate("()=>document.querySelector('.fg h3').innerText"));await pg.click('[data-v="all"]');await pg.wait_for_timeout(600);print("back at",await pg.evaluate("()=>[document.querySelector('.sheet').scrollTop,document.querySelectorAll('canvas.on').length]"))
        await pg.click('[data-v="logos"]');await pg.wait_for_timeout(700);print("logo screen",await pg.evaluate("()=>[!!document.querySelector('#lgDrop'),FG.on,FG.C.size]"))
        # from the main menu, with nothing open
        await pg.evaluate("()=>{S=null;UI=FRESHUI('title');qmOpts();}");await pg.wait_for_timeout(300);await pg.click('[data-act="fg"][data-v="open"]')
        for g in "cfemh":
            await pg.click(f'[data-v="g-{g}"]');await pg.wait_for_function(done,timeout=90000);await pg.wait_for_timeout(500)
            if g in "ch":await pg.screenshot(path=D+f"ct_menu_{g}.png")
        print("menu",await pg.evaluate("()=>[S===null,document.querySelectorAll('.fg-b').length]"));await pg.keyboard.press("Escape");await pg.wait_for_timeout(500);print("closed",await pg.evaluate("()=>[!!document.querySelector('.fg'),FG.on,S===null]"))
        await pg.set_viewport_size({"width":390,"height":844});await pg.evaluate("()=>fgShow()");await pg.wait_for_timeout(2500);await pg.screenshot(path=D+"ct_phone.png");print("phone wide",await pg.evaluate("()=>document.documentElement.scrollWidth"))
        print("errors",E);await cx.close()
asyncio.run(main())
