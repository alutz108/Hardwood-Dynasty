# arplay.py FILE OUT "Team;Team" cams(0-7 list) WxH COLS : what the player sees in each game camera
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
F,OUT,TS=sys.argv[1],sys.argv[2],sys.argv[3].split(";");CAMS=[int(x) for x in sys.argv[4].split(",")];W,H=(int(x) for x in sys.argv[5].split("x"));COL=int(sys.argv[6])
JS=open('film.py').read().split('JS="""')[1].split('"""')[0];D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);I=[]
        for t in TS:
            pg=await b.new_page(viewport={"width":W,"height":H});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
            await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(300)
            await pg.evaluate(JS,[t,"Dayton" if t!="Dayton" else "Duke","0","9",7,"",""])
            await pg.evaluate("()=>go(150)")
            for cm in CAMS:
                r=await pg.evaluate("c=>{const g=ARC.gl;g.cam=c;g.fade=1;g3Cam(1/60);g.fade=0;go(30);shoot9();return [g.fansM,g.fans.length,g.spr&&g.spr.n,g.stat.n,g.sth.n,g.ceil.n,g.eye.map(x=>+x.toFixed(0)).join()]}",cm);print(t,cm,r);f=D+"_p"+OUT+".jpg";await pg.screenshot(path=f,type="jpeg",quality=90,timeout=90000);im=Image.open(f).convert("RGB");d=ImageDraw.Draw(im);d.rectangle([0,0,200,13],fill=(0,0,0));d.text((3,1),t+" cam "+str(cm),fill=(255,255,255));I.append(im)
            await pg.close()
        R=(len(I)+COL-1)//COL;M=Image.new("RGB",(W*COL,H*R));[M.paste(im,(W*(k%COL),H*(k//COL))) for k,im in enumerate(I)];M.save(D+OUT+".jpg",quality=86);await b.close();print("ok",M.size)
asyncio.run(main())
