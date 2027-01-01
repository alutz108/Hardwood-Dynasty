# a real Final Four in a dynasty: the broadcast open, the game, and the look around button
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":960,"height":540});E=[];pg.on("pageerror",lambda e:E.append(str(e.stack)[:400]));pg.on("console",lambda m:E.append(m.text[:200]) if m.type=="warning" and "GPU" not in m.text and "GL" not in m.text else None);await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');UI.modal=null;SFX.on=false;S.ffr={y:2027,s:99};S.year=2028;render();lgShow();UI.lgT='ev';lgShow();}")
        async with pg.expect_file_chooser() as fc:await pg.click('[data-act="lg"][data-v="dir"]')
        await (await fc.value).set_files(D+"evfake");await pg.wait_for_function("()=>!LG.busy&&LG.rep",timeout=60000)
        await pg.evaluate("()=>{UI.lgT='ev';lgShow();document.querySelectorAll('.lg-g')[2].scrollIntoView();}");await pg.wait_for_timeout(300);await pg.screenshot(path=D+"g0.png")
        print(await pg.evaluate("()=>[S.year+1,ncSites(S.year+1).f,ffNext(4).map(x=>x.join(' ')).join(', ')]"))
        # stand on the Detroit floor with the 2027 logo in a 2035 season
        await pg.evaluate("()=>{UI.modal=null;S.year=2026;render();const g=addGame(41,21,9,{n:1,ev:'NCAA Final Four',reg:0,rd:4});arcOpen(g,{mins:8});}");await pg.wait_for_timeout(5500);I=[]
        for i in range(5):
            r=await pg.evaluate("()=>[ARC.show&&ARC.show.b.k+' '+(ARC.show.b.v||''),ARC.state]");print(r);await pg.screenshot(path=D+"_g.png");I.append(Image.open(D+"_g.png").convert("RGB"));await pg.wait_for_timeout(2600)
        await pg.evaluate("()=>{ARC.show=null;ARC.intro=0;ARC.state='live';for(let i=0;i<90;i++)arcStep(1/60);}")
        for cm in (7,0,6):
            await pg.evaluate("c=>{const g=ARC.gl;g.cam=c;g.fade=1;g3Cam(1/60);g.fade=0;}",cm);await pg.wait_for_timeout(1500);await pg.screenshot(path=D+"_g.png");I.append(Image.open(D+"_g.png").convert("RGB"))
        await pg.evaluate("()=>{arcClose();qmGo('exh');S.qx.loc='n';S.qx.fl='f:flv';S.qx.v='flv';render();}");await pg.wait_for_timeout(1200);await pg.click('[data-act="artour"]');await pg.wait_for_timeout(5000)
        print("look",await pg.evaluate("()=>[ARC.tour,ARC.vn.nm,ARC.show&&ARC.show.B.map(b=>b.v).join()]"));await pg.screenshot(path=D+"_g.png");I.append(Image.open(D+"_g.png").convert("RGB"))
        await pg.evaluate("()=>showEnd()")
        await pg.wait_for_timeout(600);print("after",await pg.evaluate("()=>[!!ARC,S.qm]"))
        M=Image.new("RGB",(960*3,540*3));[M.paste(im,(960*(k%3),540*(k//3))) for k,im in enumerate(I)];M.resize((2160,1215)).save(D+"g1.jpg",quality=86);print("errors",E);await b.close()
asyncio.run(main())
