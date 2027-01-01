# evar.py FILE OUT "Event;Event" cams WxH cols : neutral floors inside their buildings
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
F,OUT,TS=sys.argv[1],sys.argv[2],sys.argv[3].split(";");CAMS=sys.argv[4].split(",");W,H=(int(x) for x in sys.argv[5].split("x"));COL=int(sys.argv[6]);LOG=sys.argv[7] if len(sys.argv)>7 else ""
src=open('arshot.py').read();D="/tmp/claude-0/s/262365429612/scratchpad/";C=eval(src.split("\nC=")[1].split("\n")[0])
SET=src.split('await pg.evaluate("()=>{const A=ARC;document')[1].split('")\n')[0];SET="()=>{const A=ARC;document"+SET
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);I=[]
        for t in TS:
            pg=await b.new_page(viewport={"width":W,"height":H});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
            await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(300)
            if LOG:await pg.evaluate(open(LOG).read())
            await pg.evaluate("""async([ev])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=n=>TEAMDEF.findIndex(x=>x.name===n);newGame(id('Maryland'),'A');UI.modal=null;SFX.on=false;render();window.arcLoop=()=>{};const Q=ev.split('|');const g=addGame(4,id('Maryland'),id('Dayton'),{n:1,ev:Q[0],reg:Q[1]?+Q[1]:undefined,rd:Q[2]?+Q[2]:undefined});arcOpen(g,{mins:8});const A=ARC;await new Promise(r=>{const f=()=>A.gl&&A.gl.hp?r():setTimeout(f,60);f();});await new Promise(r=>setTimeout(r,2500));A.showW=0;A.show=null;A.intro=0;A.state='live';window.go=n=>{for(let i=0;i<n;i++){arcStep(1/60);g3Dunk(1/60);if(A.show)A.show=null;}};window.shoot9=()=>{A.gl.lap=false;for(let i=0;i<14;i++){A.gl.fade=0;g3Draw(1/60);}};arcHalfSet(0);}""",[t])
            await pg.evaluate(SET)
            for cm in CAMS:
                await pg.evaluate("c=>{CV=c;go(2);shoot9();}",None if cm=="tv" else C[cm]);f=D+"_a"+OUT+".jpg";await pg.screenshot(path=f,type="jpeg",quality=90,timeout=90000);im=Image.open(f).convert("RGB");d=ImageDraw.Draw(im);d.rectangle([0,0,300,13],fill=(0,0,0));d.text((3,1),t+" "+cm+" "+(await pg.evaluate("()=>ARC.vn.nm+' '+ARC.vn.cap")),fill=(255,255,255));I.append(im)
            await pg.close()
        R=(len(I)+COL-1)//COL;M=Image.new("RGB",(W*COL,H*R));[M.paste(im,(W*(k%COL),H*(k//COL))) for k,im in enumerate(I)];M.save(D+OUT+".jpg",quality=86);await b.close();print("ok",M.size)
asyncio.run(main())
