# ffar.py FILE OUT cams WxH COLS : the ten Final Four stadiums
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
F,OUT=sys.argv[1:3];CAMS=sys.argv[3].split(",");W,H=(int(x) for x in sys.argv[4].split("x"));COL=int(sys.argv[5]);KS=sys.argv[6].split(",") if len(sys.argv)>6 else "fdet,flv,find,farl,fatl,fsat,fhou,fphx,fnol,fmsp".split(",")
src=open('/home/claude/fo/arshot.py').read();D="/tmp/claude-0/s/262365429612/scratchpad/";C=eval(src.split("\nC=")[1].split("\n")[0]);C["hi"]=([47,62,150],[47,22,-20],1.0);C["cor"]=([-46,52,112],[66,20,-6],1.0)
SET="()=>{const A=ARC;document"+src.split('await pg.evaluate("()=>{const A=ARC;document')[1].split('")\n')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);I=[]
        for t in KS:
            pg=await b.new_page(viewport={"width":W,"height":H});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
            await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(300)
            await pg.evaluate("""async(k)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=n=>TEAMDEF.findIndex(x=>x.name===n);newGame(id('Maryland'),'A');UI.modal=null;SFX.on=false;render();window.arcLoop=()=>{};const g=addGame(41,id('Maryland'),id('Duke'),{n:1,ev:'Exhibition'});g.qv={v:k,p:'',fl:'f:'+k};arcOpen(g,{mins:8});const A=ARC;await new Promise(r=>{const f=()=>A.gl&&A.gl.hp?r():setTimeout(f,60);f();});await new Promise(r=>setTimeout(r,2500));A.showW=0;A.show=null;A.intro=0;A.state='live';window.go=n=>{for(let i=0;i<n;i++){arcStep(1/60);g3Dunk(1/60);if(A.show)A.show=null;}};window.shoot9=()=>{A.gl.lap=false;for(let i=0;i<14;i++){A.gl.fade=0;g3Draw(1/60);}};arcHalfSet(0);}""",t)
            await pg.evaluate("()=>{window.g9x=window.g3Draw}");await pg.evaluate(SET);await pg.evaluate("()=>{window.TO9=window.g3Cam}")
            for cm in CAMS:
                await pg.evaluate("c=>{const A=ARC;if(typeof c==='string'){CV=null;go(2);A.show={m:'tour',tour:1,B:[],i:0,t:2.6,T:3,wu:{},ho:0,vi:1,b:{k:'bld',v:c.slice(2),d:5.2}};A.gl.lap=false;for(let i=0;i<14;i++){A.gl.fade=0;g9x(1/60);}A.show=null;}else{CV=c;go(2);shoot9();}}",None if cm=="tv" else cm if cm[:2]=="t:" else C[cm]);f=D+"_a"+OUT+".jpg";await pg.screenshot(path=f,type="jpeg",quality=90,timeout=90000);im=Image.open(f).convert("RGB");d=ImageDraw.Draw(im);d.rectangle([0,0,300,13],fill=(0,0,0));d.text((3,1),t+" "+cm+" "+(await pg.evaluate("()=>ARC.vn.nm+' '+ARC.vn.cap+' '+ARC.vn.city")),fill=(255,255,255));I.append(im)
            await pg.close()
        R=(len(I)+COL-1)//COL;M=Image.new("RGB",(W*COL,H*R));[M.paste(im,(W*(k%COL),H*(k//COL))) for k,im in enumerate(I)];M.save(D+OUT+".jpg",quality=86);await b.close();print("ok",M.size)
asyncio.run(main())
