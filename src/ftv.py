import asyncio,sys
from playwright.async_api import async_playwright
VID=sys.argv[1] if len(sys.argv)>1 else None
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1120,"height":630});pg.on("pageerror",lambda e:print("ERR",str(e)[:400]));await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600)
        await pg.evaluate("""async()=>{let sd=11;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const f=n=>TEAMDEF.findIndex(t=>t.name===n);newGame(f('Kansas'),'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};arcOpen({h:f('Kansas'),a:f('Duke'),d:3,id:5},{mins:10});await new Promise(r=>setTimeout(r,4500));const A=ARC;cancelAnimationFrame(A.raf);SFX.on=false;kitFonts();await new Promise(r=>setTimeout(r,800));A.intro=0;A.showW=0;A.gl.cam=2;A.gl.hq=true;window.arcCoach=()=>{};window.vt=performance.now();performance.now=()=>vt;gpMode(true);arcHalfSet(0);A.shot=25;A.crossed=true;A.P.forEach(q=>{q.rx=q.x;q.ry=q.y;q.svx=q.svy=0;q.ang=0;q.ang_v=0;q.hp=null;});A.gl.bp=[47,5,25];
        window.go=(n)=>{for(let i=0;i<n;i++){vt+=1000/60;const A=ARC,F=A.ft;if(F&&F.t===0&&F.ph==='set'){if(!A.aDown&&F.w>1)arcA(true);else if(A.aDown&&(vt-A.aT)/1000>=formOf(F.q).rt-.01)arcA(false);}arcStep(1/60);g3Dunk(1/60);A.gl.raw=16;g3Anim(1/60);A.gl.t+=1/60;A.gl.dt=1/60;g3Cam(1/60);}gpHints();ARC.gl.lo=0;g3Draw(1e-4);const G=ARC.ft;return [ARC.state,G&&G.ph,G&&G.i,ARC.score.join('-'),document.getElementById('arcCall').textContent.slice(0,60)].join(' ')};}""")
        await pg.evaluate("()=>{go(30);ARC.ros[0][1].en=.2;ARC.ros[0][4].pf=3;ARC.ros[0][4].en=.35;const q=ARC.ball.h||ARC.P[2];ARC.flB=ARC.P[9];ARC.ros[1][4].pf=3;ARC.P[9].e.pf=3;ARC.tf[1]=10;arcFoul(1,q,'reach');}")
        if VID:
            for i in range(int(sys.argv[2])): await pg.evaluate("()=>go(2)");await pg.screenshot(path=f"{VID}/{i:04d}.jpg",type="jpeg",quality=88,timeout=120000)
        else:
            for i,n in enumerate((40,95,60,36,24,30,60,60)): print(await pg.evaluate("(n)=>go(n)",n));await pg.screenshot(path=f"ftv/s{i}.png",timeout=120000)
            await pg.evaluate("()=>{ARC.sbM={L:[{s:0,i:['Reed','Hall'],o:['Smith','Carter']},{s:1,i:['Young'],o:['Boone']}],t:4};go(1)}");await pg.screenshot(path="ftv/s8.png");await pg.evaluate("()=>{ARC.ft=null;ARC.ros[0][6].out=true;ARC.ros[0][6].pf=5;arcSubMenu(true);arcSubNav('d');arcSubPick();arcSubPick();arcSubNav('d');}");await pg.wait_for_timeout(300);await pg.screenshot(path="ftv/s9.png")
        await b.close()
asyncio.run(main())
