# a whole dynasty season with tournament logos loaded: every event screen builds and no errors
import asyncio
from playwright.async_api import async_playwright
Q="/tmp/claude-0/s/262365429612/scratchpad/evfake"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1280,"height":800});E=[];pg.on("pageerror",lambda e:E.append(str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');UI.modal=null;render();lgShow();}")
        async with pg.expect_file_chooser() as fc:await pg.click('[data-act="lg"][data-v="dir"]')
        await (await fc.value).set_files(Q);await pg.wait_for_function("()=>!LG.busy&&LG.rep",timeout=60000)
        print(await pg.evaluate("""async()=>{UI.modal=null;const ev={};for(let i=0;i<60&&S.phase==='season';i++){stepDay();if(i%6===5)await new Promise(r=>setTimeout(r,0));}S.games.filter(g=>g.n).forEach(g=>{const k=(g.ev||'-')+(g.rd!==undefined?' rd'+g.rd:'');if(!ev[k]){const o=evInfo(g);ev[k]=o?(lgEvK(o)||'own badge')+' @ '+o.nm:'none';}});render();return [S.day,S.games.length,Object.keys(ev).length,JSON.stringify(ev)];}"""))
        print("errors",E);await b.close()
asyncio.run(main())
