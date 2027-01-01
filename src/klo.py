# the simple graphics mode (phones), and the switch in the pause menu
import asyncio,sys
from playwright.async_api import async_playwright
src=open('/home/claude/fo/film.py').read();JS=src.split('JS="""')[1].split('"""')[0];D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for m in ("lo","hi"):
            pg=await b.new_page(viewport={"width":960,"height":540});E=[];pg.on("pageerror",lambda e:E.append(str(e.stack)[:400]));pg.on("console",lambda x:E.append(x.text[:200]) if x.type in("warning","error") and "ReadPix" not in x.text and "ERR_" not in x.text else None)
            await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};}");await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);await pg.evaluate("m=>{UI.arcQ=m;try{localStorage.setItem('hdGfx',m)}catch(e){}}",m);await asyncio.wait_for(pg.evaluate(JS,["Kansas","Baylor","0","41","7","",""]),90)
            if m=="hi":await pg.evaluate("()=>{UI.km9=false;}")
            await pg.evaluate("()=>{ARC.gl.cam=7;go(200);shoot9();shoot9();}");await pg.screenshot(path=D+f"klo_{m}.png");print(m,await pg.evaluate("()=>[ARC.gl.hq,ARC.gl.kmOn,!!ARC.gl.km]"),E);await pg.close()
        await b.close()
asyncio.run(main())
