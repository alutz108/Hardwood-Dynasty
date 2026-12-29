import asyncio,sys,os
from playwright.async_api import async_playwright
F,OUT=sys.argv[1:3];os.makedirs(OUT,exist_ok=True)
JS="""async()=>{let sd=4243;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const f=n=>TEAMDEF.findIndex(t=>t.name===n);newGame(f('Maryland'),'A');UI.modal=null;UI.show='off';UI.kit='h';render();window.arcLoop=()=>{};lsSet('hdQkN','2');lsSet('hdMo','9');SFX.on=false;UI.tv9='hw';
arcOpen({h:f('Maryland'),a:f('Georgia Tech'),d:3},{mins:8});await new Promise(r=>{const g=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(g,60);g();});kitFonts();await new Promise(r=>setTimeout(r,900));window.vt=performance.now();performance.now=()=>vt;const A=ARC,g=A.gl;A.intro=0;A.show=null;A.showW=0;g.cam=6;g.sc=1;g.lap=true;GP.use=true;document.querySelectorAll('.arc-bar,.arc-keys,.arc-call,.arc-msg').forEach(e=>e.style.visibility='hidden');A.score=[41,38];
arcHalfSet(0);A.clock=300;A.shot=26;A.leg=[1,1];const h=A.P[0],D=A.P[5];h.r={...h.r,spd:80,drb:80,fin:75,dnk:53};h.p={...h.p,ht:77};D.r={...D.r,spd:80,pdf:72};A.P.forEach((z,i)=>{if(i&&i!==5){z.x=mir(0,z.team?22+i:26+i*2);z.y=4+i*4.6;}});A.ball.h=h;A.ctrl=0;h.x=mir(0,56);h.y=31;h.vx=dirOf(0)*15;h.vy=0;D.x=mir(0,52);D.y=26;D.vx=dirOf(0)*8;A.crossed=false;A.brk=0;A.turbo[0]=1;D.man=0;A.state='live';A.P.forEach(q=>{q.rx=undefined;});
window.arcCamV=(x,y)=>({x,y});window.sh9=0;window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;const L=Math.hypot(rimOf(0)-h.x,25-h.y)||1;A.keys.Shift=true;A.joy={x:(rimOf(0)-h.x)/L,y:(25-h.y)/L,on:true};if(L<12&&!sh9&&A.ball.h===h){sh9=1;arcA(true);}else if(sh9){sh9++;if(sh9===14)arcA(false);}arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}g.fade=0;g3Draw(1e-4);};go(2);g.fp=undefined;}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":960,"height":540});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500);await pg.evaluate(JS)
        for i in range(64):
            await pg.evaluate("()=>go(2)");await pg.screenshot(path=f"{OUT}/{i:04d}.jpg",type="jpeg",quality=90,timeout=60000)
        await b.close();print("ok")
asyncio.run(main())
