# ends.py FILE OUT N START : the wide and end stops of the tour for many schools, small
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
F,OUT=sys.argv[1:3];TS=sys.argv[3].split(";");VS=sys.argv[4].split(",");W,H=320,180;COL=6;D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);I=[]
        for t in TS:
            pg=await b.new_page(viewport={"width":W,"height":H});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(200)
            await pg.evaluate("""async t=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(0,'A');UI.modal=null;render();SFX.on=false;window.arcLoop=()=>{};const id=TEAMDEF.findIndex(x=>x.name===t);arTour(id);const A=ARC;await new Promise(r=>{const f=()=>A.gl&&A.gl.hp?r():setTimeout(f,60);f();});A.showW=0;showStart();window.showHud=()=>{};}""",t)
            for v in VS:
                ok=await pg.evaluate("""v=>{const A=ARC,g=A.gl,i=A.show.B.findIndex(b=>b.v===v);if(i<0)return false;showBeat(i);const d=A.show.b.d;for(let k=0;k<2;k++){A.show.t=d*.6;g.fade=0;g3Draw(1/60);}return true;}""",v)
                if not ok:I.append(Image.new("RGB",(W,H)));continue
                f=D+"_e"+OUT+".jpg";await pg.screenshot(path=f,type="jpeg",quality=88,timeout=90000);im=Image.open(f).convert("RGB");d=ImageDraw.Draw(im);d.rectangle([0,0,130,11],fill=(0,0,0));d.text((2,0),t+" "+v,fill=(255,255,255));I.append(im)
            await pg.close()
        R=(len(I)+COL-1)//COL;M=Image.new("RGB",(W*COL,H*R));[M.paste(im,(W*(k%COL),H*(k//COL))) for k,im in enumerate(I)];M.save(D+OUT+".jpg",quality=86);await b.close();print("ok",M.size)
asyncio.run(main())
