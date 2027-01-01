# hand-placed and skipped files stay that way after closing the game and after loading the folder again
import asyncio,sys,time,os
from playwright.async_api import async_playwright
from PIL import Image
D="/tmp/claude-0/s/262365429612/scratchpad/";Q=D+"keep%d"%int(time.time());os.makedirs(Q)
for i,n in enumerate(["duke_blue_devils_2001-pres","mystery_one","mystery_two","old_pick","kansas_jayhawks_2006-pres","extra_thing"]):Image.new("RGBA",(250,250),(40*i,90,200-30*i,255)).save(f"{Q}/{n}.png")
NEW="()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');UI.modal=null;SFX.on=false;render();lgShow();}"
ST="()=>({n:lgN(),duke:LG.m.Duke&&LG.m.Duke.f,mary:LG.m.Maryland&&LG.m.Maryland.f,yale:LG.m.Yale&&LG.m.Yale.f,rep:LG.rep&&[LG.rep.add.join(),LG.rep.same,LG.rep.skip,LG.rep.un.map(u=>u.x.fn).join()],txt:(document.querySelector('.lg-r')||{}).innerText})"
async def main():
    async with async_playwright() as p:
        cx=await p.chromium.launch_persistent_context(D+"prk%d"%int(time.time()),viewport={"width":1280,"height":900});E=[]
        async def op(F=sys.argv[1]):
            pg=await cx.new_page();pg.on("pageerror",lambda e:E.append(str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(900);await pg.evaluate(NEW);return pg
        async def load(pg):
            async with pg.expect_file_chooser() as fc:await pg.click('[data-act="lg"][data-v="dir"]')
            await (await fc.value).set_files(Q);await pg.wait_for_timeout(200);await pg.wait_for_function("()=>!LG.busy&&LG.rep",timeout=60000)
        async def use(pg,f,n):
            i=await pg.evaluate("f=>LG.rep.un.findIndex(u=>u.x.fn===f)",f);await pg.select_option(f'[data-lgu="{i}"]',n);await pg.click(f'[data-v="use"][data-i="{i}"]');await pg.wait_for_timeout(500)
        # placed with the version before this one
        pg=await op("base105_fo.html");await load(pg);await pg.click('[data-v="t-un"]');await use(pg,"old_pick.png","Yale");print("old version",await pg.evaluate(ST));await pg.close()
        pg=await op();print("opened again",await pg.evaluate(ST));await load(pg);print("folder again",await pg.evaluate(ST))
        await pg.click('[data-v="t-un"]');await use(pg,"mystery_one.png","Maryland");i=await pg.evaluate("()=>LG.rep.un.findIndex(u=>u.x.fn==='mystery_two.png')");await pg.select_option(f'[data-lgu="{i}"]','Duke');await pg.click(f'[data-v="use"][data-i="{i}"]');await pg.wait_for_timeout(500);await pg.click('[data-v="skip"]');await pg.wait_for_timeout(300);print("placed two, skipped one",await pg.evaluate(ST));await pg.screenshot(path=D+"k1.png");await pg.close()
        pg=await op();print("closed and opened",await pg.evaluate(ST));await load(pg);print("folder again",await pg.evaluate(ST));await pg.screenshot(path=D+"k2.png")
        await pg.click('[data-v="unskip"]');await load(pg);print("brought back",await pg.evaluate(ST));print("errors",E);await cx.close()
asyncio.run(main())
