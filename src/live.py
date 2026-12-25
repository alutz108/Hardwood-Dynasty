import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files","--autoplay-policy=no-user-gesture-required"]);pg=await b.new_page(viewport={"width":820,"height":640});pg.on("pageerror",lambda e:print("ERR",str(e)[:400]));await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600)
        S="()=>ARC?[ARC.showW,ARC.show&&ARC.show.m,ARC.show&&ARC.show.b.k,ARC.show&&ARC.show.i,ARC.intro.toFixed(2),ARC.state,ARC.per,!!SFX.mus,document.getElementById('arcade').className].join(' | '):'closed'"
        await pg.evaluate("()=>{window.D0=g3Draw;window.vt=performance.now();window.__cb=null;window.requestAnimationFrame=f=>{window.__cb=f;return 1;};window.cancelAnimationFrame=()=>{window.__cb=null;};window.g3Draw=dt=>{const g=ARC.gl;g.dt=dt;g.t+=dt;g.cw=420;g.chh=240;g3Anim(dt);g3Cam(dt);g3Hud(document.getElementById('arcC'),1);};window.run=async s=>{for(let i=0;i<s*30;i++){vt+=1000/30;const f=__cb;if(!f)break;__cb=null;f(vt);if(i%60===59)await new Promise(r=>setTimeout(r,5));}};PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');UI.show='short';SFX.on=true;UI.voice=false;UI.modal=null;render();arcSetup();}")
        await pg.click('[data-act=arcset][data-v="short"]');print("pref",await pg.evaluate("()=>showPref()+' '+voicePref()"));await pg.click('[data-act=arcgo]')
        await pg.wait_for_timeout(2500)
        for i in range(6): await pg.evaluate("()=>run(3)");print(await pg.evaluate(S))
        await pg.evaluate("()=>run(5)");print("play",await pg.evaluate(S))
        await pg.evaluate("()=>{ARC.clock=.05;ARC.state='live';}");await pg.evaluate("()=>run(3)");print("half",await pg.evaluate(S));await pg.keyboard.press("k");await pg.evaluate("()=>run(4)");print("2nd",await pg.evaluate(S))
        await pg.evaluate("()=>{ARC.score=[30,22];ARC.clock=.05;ARC.state='live';}");await pg.evaluate("()=>run(2)");print('post',await pg.evaluate("()=>ARC.show&&ARC.show.B.map(b=>b.k).join()"));await pg.evaluate("async()=>{for(let i=0;i<9&&ARC.show;i++){arcSkip();await run(.2);}}");print(await pg.evaluate("()=>document.querySelector('.ec')?document.querySelector('.ec').innerText.slice(0,120).replace(/\\n/g,' / '):'none'"));await pg.click('#arcSave');await pg.wait_for_timeout(1500);print("saved",await pg.evaluate("()=>rec(T(S.user))+' '+!!ARC+' '+!!SFX.mus"))
        print(await pg.evaluate("()=>RIVS.flatMap(r=>r.slice(0,2)).filter(n=>!TEAMDEF.some(t=>t.name===n)).join(',')||'all rivals real'"));print(await pg.evaluate("()=>{const c={};userGames().forEach(g=>{const k=gameKind(g);c[k.t]=(c[k.t]||0)+1;});return JSON.stringify(c)}"));await b.close()
asyncio.run(main())
