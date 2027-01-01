# nsite.py FILE OUT keys WxH COLS : neutral buildings from two corners, lights up
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
F,OUT=sys.argv[1:3];KS=sys.argv[3].split(",");W,H=(int(x) for x in sys.argv[4].split("x"));COL=int(sys.argv[5]);EMP=int(sys.argv[6]) if len(sys.argv)>6 else 0;D="/tmp/claude-0/s/262365429612/scratchpad/"
CC={"wa":([112,26,40],[10,20,18],1.1),"wb":([-18,26,40],[84,20,18],1.1),"wd":([24,48,80],[94,22,-6],1.1),"we":([70,48,80],[0,22,-6],1.1)}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);I=[]
        for t in KS:
            pg=await b.new_page(viewport={"width":W,"height":H});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
            await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(300)
            await pg.evaluate("""async([k,e])=>{window.EMP=e;PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(0,'A');UI.modal=null;render();SFX.on=false;window.arcLoop=()=>{};const a=NV[k],dm=a[3]==='dome';window.gameVenue=()=>({nm:a[0],city:a[1],cap:a[2],ty:a[3],yr:2000,t:null,neu:dm?'Final Four':'NCAA Tournament',raised:dm,ev:null});arTour(1);ARC.vn=gameVenue();await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,60);f();});await new Promise(r=>setTimeout(r,700));const A=ARC;A.showW=0;A.show=null;A.intro=0;A.gl.lap=false;document.querySelectorAll('canvas').forEach(c=>{if(c!==A.gl.cv)c.style.setProperty('display','none','important');});const st=document.createElement('style');st.textContent='#arcade>*:not(canvas):not(:has(canvas#arcG)){visibility:hidden!important}#arcG{visibility:visible!important}.tvb{display:none!important}';document.head.appendChild(st);window.g3Cam=function(){const g=ARC.gl,as=g.cv.width/g.cv.height;g.eye=CV[0].slice();g.look=CV[1].slice();g.fov=CV[2];g.as=as;g.vp=g3Mul(g3Persp(CV[2],as,1.5,420),g3Look(g.eye,g.look));};}""",[t,EMP])
            for cm in("wa","wd","wb","we")[:COL if COL<4 else 4]:
                await pg.evaluate("c=>{window.CV=c;const A=ARC;A.show=null;A.intro=.01;for(let i=0;i<12;i++){A.gl.fade=0;g3Draw(1/60);}}",CC[cm]);f=D+"_a"+OUT+".jpg";await pg.screenshot(path=f,type="jpeg",quality=90,timeout=90000);im=Image.open(f).convert("RGB");ImageDraw.Draw(im).text((3,1),t+" "+cm+" "+(await pg.evaluate("()=>ARC.vn.nm+' '+ARC.vn.cap")),fill=(255,255,255));I.append(im)
            await pg.close()
        R=(len(I)+COL-1)//COL;M=Image.new("RGB",(W*COL,H*R));[M.paste(im,(W*(k%COL),H*(k//COL))) for k,im in enumerate(I)];M.save(D+OUT+".jpg",quality=86);await b.close();print("ok",M.size)
asyncio.run(main())
