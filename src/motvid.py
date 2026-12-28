# side by side: the same L1 tap for five coaches
import asyncio,sys,os
from playwright.async_api import async_playwright
SY,OUT,SECS=sys.argv[1],sys.argv[2],float(sys.argv[3]);os.makedirs(OUT,exist_ok=True)
JS="""async(sy)=>{let sd=4242;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';UI.kit='h';render();window.arcLoop=()=>{};lsSet('hdQkN','2');lsSet('hdMo','9');SFX.on=false;
arcOpen({h:id,a:TEAMDEF.findIndex(t=>t.name==='Duke'),d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,60);f();});kitFonts();await new Promise(r=>setTimeout(r,900));window.vt=performance.now();performance.now=()=>vt;const A=ARC,g=A.gl;A.intro=0;A.show=null;A.showW=0;UI.oauto='off';A.d[1].set='man';A.d0.kP9=0;g.cam=6;g.sc=1;g.lap=true;GP.use=true;UI.osys=sy;UI.tv9='hw';
document.querySelectorAll('.arc-bar,.arc-keys,.arc-call,.arc-msg').forEach(e=>e.style.visibility='hidden');
window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;A.joy={x:0,y:0,on:false};arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);const h=A.ball.h;if(h&&h===A.P[A.ctrl]){h.x+=(mir(0,65.5)-h.x)*.08;h.y+=(29-h.y)*.05;}}g.fade=0;g3Draw(1e-4);};
A.score=[41,38];A.clock=400;arcHalfSet(0);A.ctrl=A.P.indexOf(A.ball.h);go(60);A.shot=28;A.moU=[];moTap();}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":960,"height":540});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);await pg.evaluate(JS,SY)
        for i in range(int(SECS*20)):
            await pg.evaluate("()=>go(3)");await pg.screenshot(path=f"{OUT}/{i:04d}.jpg",type="jpeg",quality=88,timeout=60000)
        await b.close();print("ok",SY)
asyncio.run(main())
