# how long one frame takes to draw, old against new, same scene: kperf.py A B
import asyncio,sys
from playwright.async_api import async_playwright
src=open('/home/claude/fo/film.py').read();JS=src.split('JS="""')[1].split('"""')[0]
async def one(b,F):
    pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]));await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};window.rn9=performance.now.bind(performance);}");await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(400);await asyncio.wait_for(pg.evaluate(JS,["Maryland","Duke","0","41","1","",""]),90);await pg.evaluate("()=>{ARC.gl.lap=true;go(150);}")
    await pg.evaluate("""()=>{window.pf=(c,n)=>{const g=ARC.gl,gl=g.gl,px=new Uint8Array(4);g.cam=c;go(30);g.fade=0;for(let i=0;i<3;i++)g3Draw(1e-4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const o=[];for(let i=0;i<n;i++){const t=rn9();g3Draw(1e-4);const t1=rn9();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);o.push([rn9()-t,t1-t]);}o.sort((a,b)=>a[0]-b[0]);return o[n>>1].map(x=>Math.round(x));};}""")
    return pg
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);P=[await one(b,f) for f in sys.argv[1:]]
        for rep in range(2):
            for c,n in ((1,"behind high"),(6,"classic wide"),(7,"tv corner")):
                print(n,[await q.evaluate("c=>pf(c,7)",c) for q in P])
        await b.close()
asyncio.run(main())
