# perfh.py "FILES" "Team;Team" CAMS : mean cost of a frame, software renderer, whole loop of step plus draw
import asyncio,sys
from playwright.async_api import async_playwright
FS=sys.argv[1].split(",");TS=sys.argv[2].split(";");CAMS=[int(x) for x in sys.argv[3].split(",")];JS=open('film.py').read().split('JS="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for t in TS:
            for F in FS:
                pg=await b.new_page(viewport={"width":640,"height":400});await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(300)
                await pg.evaluate(JS,[t,"Dayton" if t!="Dayton" else "Duke","0","9",7,"",""]);await pg.evaluate("()=>go(60)");o=[]
                for cm in CAMS:
                    r=await pg.evaluate("""c=>{const g=ARC.gl,gl=g.gl,px=new Uint8Array(4);g.cam=c;g.fade=1;g3Cam(1/60);g.fade=0;go(20);const T=[];const d9=window.__p||(window.__p=Object.getPrototypeOf(performance).now);for(let i=0;i<26;i++){const a=d9.call(performance);g3Draw(1e-4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);T.push(d9.call(performance)-a);}T.sort((a,b)=>a-b);return +T[8].toFixed(1);}""",cm);o.append(r)
                n=await pg.evaluate("()=>[ARC.gl.fans.length,ARC.gl.spr.n,ARC.gl.stat.n/3|0]");print(t,F,o,n);await pg.close()
        await b.close()
asyncio.run(main())
