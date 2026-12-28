import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
HM,AW,K1,K2,TAG=sys.argv[1:6]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e)[:400]))
        await pg.add_init_script("{let s=777;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647;}}")
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600)
        print(await pg.evaluate("""async([hm,aw,k1,k2])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const f=n=>TEAMDEF.findIndex(t=>t.name===n);newGame(f(hm),'Coach Lutz');UI.modal=null;UI.show='full';UI.kit=k1;UI.kit2=k2;render();window.arcLoop=()=>{};arcOpen({h:f(hm),a:f(aw),d:3,id:5},{mins:8});await new Promise(r=>setTimeout(r,4500));const A=ARC;cancelAnimationFrame(A.raf);SFX.on=false;kitFonts();await new Promise(r=>setTimeout(r,800));A.showW=0;A.gl.lap=false;showStart();window.go=(dt)=>{for(let i=0;i<Math.round(dt*30);i++){showStep(1/30);if(!A.show)return 0;g3Anim(1/30);g3Cam(1/30);}A.gl.fade=0;g3Draw(.0001);return A.show?A.show.b.k+' '+A.show.t.toFixed(1):'end';};return A.show.B.map(b=>b.k+b.d).join();}""",[HM,AW,K1,K2]))
        r=await pg.evaluate("()=>{let r='';for(let i=0;i<80;i++){r=go(.3);if(/^match/.test(r)&&ARC.show.t>2)break;}return r}");print(r);await pg.wait_for_timeout(250);await pg.screenshot(path=f"{O}/d_{TAG}_match.png",timeout=120000)
        print(await pg.evaluate("""()=>{const A=ARC,g=A.gl;A.show=null;A.showW=0;A.intro=0;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};GP.use=true;UI.subs='auto';g.sc=1;g.cam=6;g.fp=undefined;document.querySelectorAll('.arc-call,.arc-msg').forEach(e=>e.style.visibility='hidden');window.go9=n=>{for(let i=0;i<n;i++){vt+=1000/60;A.joy={x:0,y:0,on:false};arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}g.fade=0;g3Draw(1e-4);g3Draw(1e-4);};A.per=1;A.clock=300;A.score=[14,12];return 1}"""))
        for off,t in ((0,'you'),(1,'cpu')):
            print(await pg.evaluate("""(off)=>{const A=ARC;arcHalfSet(off);A.state='live';A.shot=24;A.clock=300;const L=A.P.slice(off*5,off*5+5),h=L.find(nmStar)||L[0];A.ball.h=h;if(off===0)A.ctrl=A.P.indexOf(h);h.x=mir(off,66);h.y=21;h.rx=undefined;go9(34);return [h.p.ln,nmStar(h),kitPick().map(k=>k.w)].join()}""",off))
            await pg.screenshot(path=f"{O}/d_{TAG}_{t}.png",timeout=120000)
        await b.close()
asyncio.run(main())
