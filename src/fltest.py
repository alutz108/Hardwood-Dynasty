# every home floor draws without an error; how long one takes; neutral floors; the designer page
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":1280,"height":900})
        pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(700)
        print(await pg.evaluate("""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');UI.modal=null;render();await new Promise(r=>kitFonts(r));const bad=[],m={};let t0=performance.now();for(const t of S.teams){try{g3Floor(venueOf(t),null,512);const Z=ctSpec(t);m[Z.w+'/'+Z.a+'/'+Z.l+'/'+Z.b]=(m[Z.w+'/'+Z.a+'/'+Z.l+'/'+Z.b]||0)+1;if(!Z.L||!Z.R||!Z.c)bad.push(t.name+' '+JSON.stringify(Z));}catch(e){bad.push(t.name+' '+e.message);}}const all=performance.now()-t0;t0=performance.now();g3Floor(venueOf(S.teams[3]),null,3072);const one=performance.now()-t0;t0=performance.now();g3Floor(venueOf(S.teams[3]),null,2048);const two=performance.now()-t0;const conf=[...new Set(S.teams.map(t=>t.conf))];const c0=S.teams.filter(t=>!FLD[t.name]).map(t=>ctSpec(t).c);return JSON.stringify({n:S.teams.length,bad:bad.slice(0,8),all,one,two,kinds:Object.keys(m).length,conf,auto:c0.slice(0,60)});}"""))
        for nm in ("Kentucky","Maryland"):
            await pg.evaluate("(n)=>{UI.cd=S.teams.find(t=>t.name===n).id;UI.tab='court';UI.view='court';render();}",nm);await pg.wait_for_timeout(1200)
        await pg.screenshot(path="/tmp/claude-0/s/262365429612/scratchpad/cd.png");await b.close()
asyncio.run(main())
