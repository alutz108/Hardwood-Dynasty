import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        for n,T in enumerate(("Duke","Purdue","Houston","Arizona")):
            pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e)[:300]))
            await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
            await pg.evaluate("(n)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name===n),'A');UI.modal=null;UI.show='off';arcSetup();document.querySelector('[data-act=arcgo]').click();}",T);await pg.wait_for_timeout(9000)
            print(await pg.evaluate("""(n)=>{const A=ARC;cancelAnimationFrame(A.raf);window.requestAnimationFrame=()=>0;let vt=A.last;const D=g3Draw;window.go=(s,dr)=>{for(let i=0;i<s*30;i++){vt+=33.3;if(!dr){window.g3Draw=dt=>{const g=A.gl;g.dt=dt;g.t+=dt;g3Anim(dt);g3Cam(dt);};}arcLoop(vt);if(!dr)window.g3Draw=D;}};A.keys.j=1;go(6);const q=A.P[n===1?7:3];q.e.sec=900;q.e.pts=11;arcFtStart(q,2);if(q.fc)q.fc.sw=.8;go(1.5);if(q.fc)q.fc.sw=.85;go(.1,1);return [A.state,A.timer,!!A.cu,A.cu&&A.cu.on].join();}""",n));await pg.wait_for_timeout(700);await pg.screenshot(path=f"tvo/cu{n}.png");print(await pg.evaluate("()=>{go(3);return [ARC.state,!!ARC.ft,!!ARC.cu].join()}"));await pg.close()
        await b.close()
asyncio.run(main())
