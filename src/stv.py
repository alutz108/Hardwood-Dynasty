# stv.py FILE OUT : every camera while the ball comes up from under the near basket; does the stand get in the way?
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
F,OUT=sys.argv[1:3];src=open('film.py').read();JS=src.split('JS="""')[1].split('"""')[0];D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);I=[]
        pg=await b.new_page(viewport={"width":960,"height":540});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:600]))
        await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};}");await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500);await asyncio.wait_for(pg.evaluate(JS,["Maryland","Duke","0","41","1","",""]),90)
        for c in range(8):
            r=await pg.evaluate("""c=>{const A=ARC,g=A.gl;g.lap=true;g.cam=c;for(let i=0;i<900;i++){go(4);const h=A.ball.h;if(!h||A.show)continue;const own=RIMX[dirOf(h.team)>0?0:1];if(Math.abs(h.x-own)<13&&(A.state==='live'||A.state==='inbound')&&i>25)break;}shoot9();shoot9();const h=A.ball.h;return [c,G3_CAMS[c][0],A.state,h&&h.team,h&&h.x.toFixed(0),g.eye.map(x=>+x.toFixed(0)).join(),JSON.stringify(g.hd9)].join(' ');}""",c);print(r)
            f=D+"_stv.jpg";await pg.screenshot(path=f,type="jpeg",quality=90,timeout=90000);I.append(Image.open(f).convert("RGB"))
        M=Image.new("RGB",(1920,2160));[M.paste(im,(960*(i%2),540*(i//2))) for i,im in enumerate(I)];M.save(D+OUT+".jpg",quality=86);await b.close()
asyncio.run(main())
