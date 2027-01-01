# loading an older year's logo brings back that year's floor
import asyncio,os
from playwright.async_api import async_playwright
from PIL import Image
D="/tmp/claude-0/s/262365429612/scratchpad/oldl";os.makedirs(D,exist_ok=True)
for n,c in (("final_four_2017",(200,90,40)),("ncaa_mens_final_four_2021",(40,120,200)),("final_four_2009",(20,40,120)),("final_four_2018",(20,160,160))):Image.new("RGBA",(250,250),c+(255,)).save(f"{D}/{n}.png")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();E=[];pg.on("pageerror",lambda e:E.append(str(e)[:200]));await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');UI.modal=null;render();lgShow();}");L="()=>Object.keys(FFR).map(k=>{const r=ffLook(k);return k+' '+r.s+' '+r.y+' '+r.n;})"
        print(await pg.evaluate(L))
        async with pg.expect_file_chooser() as fc:await pg.click('[data-act="lg"][data-v="dir"]')
        await (await fc.value).set_files(D);await pg.wait_for_function("()=>!LG.busy&&LG.rep",timeout=60000);print(await pg.evaluate(L),E);await b.close()
asyncio.run(main())
