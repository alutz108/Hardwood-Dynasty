# 24 frames in a row: does the floor flicker? compares how much the picture changes frame to frame
import asyncio,sys,io
from playwright.async_api import async_playwright
from PIL import Image,ImageChops,ImageStat
src=open('/home/claude/fo/film.py').read();JS=src.split('JS="""')[1].split('"""')[0];D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for f in sys.argv[1:]:
            pg=await b.new_page(viewport={"width":960,"height":540});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]));await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};}");await pg.goto("file:///home/claude/fo/"+f);await pg.wait_for_timeout(400);await asyncio.wait_for(pg.evaluate(JS,["Maryland","Duke","0","41","1","",""]),90);await pg.evaluate("()=>{ARC.gl.lap=true;window.g3Hud=()=>{};ARC.gl.cam=7;go(120);shoot9();}")
            P=[]
            for i in range(25):
                await pg.evaluate("()=>{go(1);ARC.gl.fade=0;g3Draw(1e-4);}");P.append(Image.open(io.BytesIO(await pg.screenshot())).convert("RGB").crop((60,330,780,470)))
            d=[round(sum(ImageStat.Stat(ImageChops.difference(a,c)).mean)/3,2) for a,c in zip(P,P[1:])];print(f,"each step",d);print("  even/odd",round(sum(d[::2])/12,2),round(sum(d[1::2])/12,2),"max",max(d));await pg.close()
        await b.close()
asyncio.run(main())
