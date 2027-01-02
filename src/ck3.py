# ck3.py FILE OUT : one look at a league tournament floor in the real 3D game, with a made-up logo
import asyncio,sys
from playwright.async_api import async_playwright
D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500)
        print(await pg.evaluate("""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Gonzaga'),'A');SFX.on=false;const c=lgCv(360,330),g=c.getContext('2d');g.fillStyle='#14408c';g.beginPath();g.moveTo(180,0);g.lineTo(360,90);g.lineTo(300,330);g.lineTo(60,330);g.lineTo(0,90);g.fill();g.fillStyle='#fff';g.textAlign='center';g.font='900 78px Arial';g.fillText('TEST',180,170);g.font='900 44px Arial';g.fillText('TOURNEY',180,230);await lgPut('ev:ct:West Coast',{blob:await lgPng(c),fn:'x_Conference.png'});UI.modal=null;UI.show='off';const a=TEAMDEF.findIndex(t=>t.name==='San Diego');arcOpen({h:S.user,a,d:0,n:1,ev:'West Coast Tournament'},{mins:8});await new Promise(r=>{const f=()=>ARC&&ARC.gl&&ARC.gl.hp?r():setTimeout(f,200);f();});await new Promise(r=>setTimeout(r,2500));return [ARC.vn.nm,!!ARC.vn.ev]}"""))
        await pg.evaluate("()=>{const A=ARC;A.show=null;window.arcLoop=()=>{};const g=A.gl;g.lap=true;const c0=g3Cam;window.g3Cam=function(){const as=g.cv.width/g.cv.height,E=[47,26,78],L=[47,0,22];g.eye=E;g.look=L;g.fov=.62;g.as=as;g.nr=1;g.vp=g3Mul(g3Persp(.62,as,1,520),g3Look(E,L));};g.fade=0;for(let i=0;i<3;i++)g3Draw(1/60);}");await pg.screenshot(path=D+sys.argv[2],timeout=90000);await b.close()
asyncio.run(main())
