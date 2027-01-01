# arshot.py FILE OUT "Team;Team;..." [cam] : look at buildings. cam: wide (from the near upper corner), tv (game camera), up (from the floor looking up), end
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
F,OUT,TS=sys.argv[1],sys.argv[2],sys.argv[3].split(";");CAMS=(sys.argv[4] if len(sys.argv)>4 else "wide").split(",");W,H=(int(x) for x in (sys.argv[5] if len(sys.argv)>5 else "800x450").split("x"));COL=int(sys.argv[6]) if len(sys.argv)>6 else 2
JS=open('film.py').read().split('JS="""')[1].split('"""')[0];D="/tmp/claude-0/s/262365429612/scratchpad/"
C={"wide":([47,34,92],[47,15,-4],1.05),"end":([-6,26,70],[62,17,8],1.05),"up":([47,7,58],[47,33,-10],1.15),"low":([47,13,86],[47,11,-10],.95),"west":([118,30,34],[20,16,24],1.05),"back":([47,40,-62],[47,8,40],1.05),"raf":([62,10,25],[-26,44,25],1.1),"num":([47,8,6],[47,50,70],1.1),"far":([-24,45.5,66],[75,14,10],1.15)}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);I=[]
        for t in TS:
            pg=await b.new_page(viewport={"width":W,"height":H});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
            await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(300)
            await pg.evaluate(JS,[t,"Dayton" if t!="Dayton" else "Duke","0","9",7,"",""])
            await pg.evaluate("()=>{const A=ARC;document.querySelectorAll('canvas').forEach(c=>{if(c!==A.gl.cv)c.style.setProperty('display','none','important');});const st=document.createElement('style');st.textContent='#arcade>*:not(canvas):not(:has(canvas#arcG)){visibility:hidden!important}#arcG{visibility:visible!important}.tvb{display:none!important}';document.head.appendChild(st);window.g9=window.g3Cam;window.CV=null;window.g3Cam=function(dt){if(!CV)return g9(dt);const g=ARC.gl,as=g.cv.width/g.cv.height;g.eye=CV[0].slice();g.look=CV[1].slice();g.fov=CV[2];g.as=as;g.vp=g3Mul(g3Persp(CV[2],as,1.5,420),g3Look(g.eye,g.look));};go(40);ARC.intro=.001;const d9=window.g3Draw;window.g3Draw=dt=>{const A=ARC,i=A.intro;A.intro=.01;d9(dt);A.intro=i;};}")
            for cm in CAMS:
                await pg.evaluate("c=>{CV=c;go(2);shoot9();}",None if cm=="tv" else C[cm]);f=D+"_a"+OUT+".jpg";await pg.screenshot(path=f,type="jpeg",quality=90,timeout=90000);im=Image.open(f).convert("RGB");d=ImageDraw.Draw(im);d.rectangle([0,0,260,13],fill=(0,0,0));d.text((3,1),t+" "+cm+" "+(await pg.evaluate("()=>ARC.vn.nm+' '+ARC.vn.cap")),fill=(255,255,255));I.append(im)
            await pg.close()
        R=(len(I)+COL-1)//COL;M=Image.new("RGB",(W*COL,H*R));[M.paste(im,(W*(k%COL),H*(k//COL))) for k,im in enumerate(I)];M.save(D+OUT+".jpg",quality=86);await b.close();print("ok",M.size)
asyncio.run(main())
