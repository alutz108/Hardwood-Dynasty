import asyncio
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        print(await pg.evaluate("""async()=>{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};lsSet('hdQkN','2');lsSet('hdMo','9');SFX.on=false;
const c=[0,0,0,0,0];S.teams.forEach(t=>arcFive(t).forEach(p=>{c[0]++;if(skillsOf(p,0).length)c[1]++;if(skillsOf(p,1).length)c[2]++;}));
arcOpen({h:id,a:TEAMDEF.findIndex(t=>t.name==='Duke'),d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,60);f();});kitFonts();await new Promise(r=>setTimeout(r,900));window.vt=performance.now();performance.now=()=>vt;const A=ARC,g=A.gl;A.intro=0;A.show=null;A.showW=0;g.cam=6;g.sc=1;g.lap=true;GP.use=true;document.querySelectorAll('.arc-bar,.arc-keys,.arc-call,.arc-msg').forEach(e=>e.style.visibility='hidden');A.score=[41,38];A.clock=400;
window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;A.joy={x:0,y:0,on:false};arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}g.fade=0;g3Draw(1e-4);g3Draw(1e-4);};return JSON.stringify({starters:c[0],offense:c[1],defense:c[2]});}"""))
        for off in (0,1):
            print(await pg.evaluate("""off=>{const A=ARC;arcHalfSet(off);A.state='live';A.shot=24;if(off===0){A.ctrl=0;A.ball.h=A.P[0];}else A.ctrl=0;go(20);const f=q=>arcName(q)+' '+skPlay(q).map(z=>SKB[z.k][0]+' ('+z.k+')').join(', ');return JSON.stringify({off,you:f(A.P[A.ctrl]),ball:f(A.ball.h||A.P[0]),bad:A.P.filter(q=>skPlay(q).some(z=>!SKSD[A.off===q.team?0:1].includes(z.k))).length});}""",off));await pg.screenshot(path=f"{O}/sd{off}.png",timeout=60000)
        await b.close()
asyncio.run(main())
