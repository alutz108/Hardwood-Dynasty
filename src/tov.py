import asyncio
from playwright.async_api import async_playwright
from PIL import Image
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);ev=pg.evaluate
        await ev("""async()=>{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};lsSet('hdQkN','2');lsSet('hdMo','9');SFX.on=false;UI.noRp=true;
arcOpen({h:id,a:TEAMDEF.findIndex(t=>t.name==='Duke'),d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,60);f();});kitFonts();await new Promise(r=>setTimeout(r,900));window.vt=performance.now();performance.now=()=>vt;const A=ARC,g=A.gl;A.intro=0;A.show=null;A.showW=0;g.cam=6;g.sc=1;g.lap=true;GP.use=true;document.querySelectorAll('.arc-bar,.arc-keys,.arc-call,.arc-msg').forEach(e=>e.style.visibility='hidden');A.score=[41,46];A.clock=300;
window.st9=n=>{for(let i=0;i<n;i++){vt+=1000/60;A.joy={x:0,y:0,on:false};arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}g.fade=0;g3Draw(1e-4);g3Draw(1e-4);clearTimeout(qkHide.t);};}""")
        I=[]
        await ev("()=>{arcHalfSet(1);ARC.state='live';ARC.shot=18;st9(20);arcTimeout();clearTimeout(qkHide.t);}");await pg.screenshot(path=O+"/t.png",timeout=60000);I.append(Image.open(O+"/t.png").convert("RGB"))
        await ev("()=>{ARC.toQ=0;arcHalfSet(0);ARC.state='live';ARC.shot=18;st9(20);const h=ARC.ball.h;h.x=mir(0,80);h.y=40;arcTimeout();st9(70);}");await pg.screenshot(path=O+"/t.png",timeout=60000);I.append(Image.open(O+"/t.png").convert("RGB"))
        S=Image.new("RGB",(1280,1448),(12,16,24));[S.paste(im,(0,728*i)) for i,im in enumerate(I)];S.save(O+"/Quick timeout.jpg",quality=92);await b.close()
asyncio.run(main())
