import asyncio,sys,json,time
from playwright.async_api import async_playwright
F=sys.argv[1];D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        cx=await p.chromium.launch_persistent_context(D+"prof%d"%int(time.time()),viewport={"width":1280,"height":800},args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await cx.new_page();E=[];pg.on("pageerror",lambda e:E.append(str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(400)
        NEW="()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');UI.modal=null;SFX.on=false;UI.tab='tools';render();}"
        await pg.evaluate(NEW);await pg.screenshot(path=D+"l0.png")
        await pg.click('[data-act="lg"][data-v="open"]');await pg.wait_for_timeout(300);await pg.screenshot(path=D+"l1.png")
        t=time.time()
        async with pg.expect_file_chooser() as fc:await pg.click('[data-act="lg"][data-v="dir"]')
        await (await fc.value).set_files(D+"fakelogos");await pg.wait_for_timeout(1500);await pg.screenshot(path=D+"l2.png")
        await pg.wait_for_function("()=>!LG.busy&&LG.rep",timeout=240000);print("import seconds",round(time.time()-t,1))
        print(await pg.evaluate("()=>{const R=LG.rep;return JSON.stringify({have:lgN(),add:R.add.length,n:R.n,dup:R.dup,un:R.un.map(u=>[u.x.fn,u.g]),err:R.err,missing:TEAMDEF.filter(t=>!LG.m[t.name]).map(t=>t.name)})}"))
        await pg.screenshot(path=D+"l3.png");await pg.click('[data-v="t-un"]');await pg.wait_for_timeout(200);await pg.screenshot(path=D+"l4.png")
        i=await pg.evaluate("()=>LG.rep.un.findIndex(u=>u.g==='Gonzaga')");await pg.click(f'[data-v="use"][data-i="{i}"]');await pg.wait_for_timeout(600)
        async with pg.expect_file_chooser() as fc:await pg.click('[data-act="lg"][data-v="files"]')
        await (await fc.value).set_files([D+"mini.zip",D+"map.csv",D+"a17.svg",D+"a18.svg"]);await pg.wait_for_timeout(300);await pg.wait_for_function("()=>!LG.busy",timeout=60000);print("after zip and list",await pg.evaluate("()=>[lgN(),LG.m['NC State'].f,LG.m.Yale&&LG.m.Yale.f,LG.m.Navy&&LG.m.Navy.f,JSON.stringify(LG.rep.err)]"))
        await pg.click('[data-v="t-have"]');await pg.wait_for_timeout(500);await pg.screenshot(path=D+"l5.png")
        async with pg.expect_download() as dl:await pg.click('[data-act="lg"][data-v="csv"]')
        await (await dl.value).save_as(D+"rep.csv")
        # close, look around, reload
        await pg.evaluate("()=>{UI.modal=null;UI.tab='rank';render();}");await pg.wait_for_timeout(500);await pg.screenshot(path=D+"l6.png")
        print("kinds",await pg.evaluate("async()=>{const im=await lgImg(LG.m.Maryland.b),c=lgCv(512,512),x=c.getContext('2d');x.drawImage(im,0,0);const a=x.getImageData(0,0,1,1).data[3];return [im.naturalWidth,im.naturalHeight,'corner alpha '+a]}"))
        await pg.reload();await pg.wait_for_timeout(1500);await pg.evaluate(NEW);print("after reload",await pg.evaluate("()=>[lgN(),document.querySelectorAll('img.lgi').length]"))
        await pg.evaluate("()=>{lgShow()}");await pg.click('[data-act="lg"][data-v="off"]');print("off",await pg.evaluate("()=>document.querySelectorAll('#app img.lgi').length"));await pg.click('[data-act="lg"][data-v="on"]');print("on",await pg.evaluate("()=>document.querySelectorAll('#app img.lgi').length"))
        # in a game
        await pg.evaluate("""async()=>{UI.modal=null;window.arcLoop=()=>{};const o=TEAMDEF.findIndex(x=>x.name==='Duke');shBadge(T(S.user));shBadge(T(o));await new Promise(r=>setTimeout(r,500));arcOpen({h:S.user,a:o,d:3},{mins:8});UI.show='full';const A=ARC;await new Promise(r=>{const f=()=>A.gl&&A.gl.hp?r():setTimeout(f,60);f();});await new Promise(r=>setTimeout(r,700));A.showW=0;showStart();window.sh9=(k,v)=>{const i=A.show.B.findIndex(b=>b.k===k&&(!v||b.v===v));showBeat(i);for(let q=0;q<2;q++){A.show.t=A.show.b.d*.6;A.gl.fade=0;g3Draw(1/60);}};}""")
        for n,(k,v) in enumerate((("match",""),("bld","brd"),("bld","raf"))):await pg.evaluate("([k,v])=>sh9(k,v)",[k,v]);await pg.screenshot(path=D+f"g{n}.png")
        await pg.evaluate("()=>{const A=ARC;showEnd();A.intro=0;A.state='live';arcHalfSet(0);for(let i=0;i<30;i++){arcStep(1/60);g3Dunk(1/60);}A.gl.fade=0;g3Draw(1/60);}");await pg.wait_for_timeout(700);await pg.screenshot(path=D+"g3.png")
        await pg.evaluate("()=>{arcClose();UI.tab='home';render();lgShow();}");await pg.click('[data-act="lg"][data-v="ask"]');await pg.click('[data-act="lg"][data-v="wipe"]');await pg.wait_for_timeout(400);print("removed",await pg.evaluate("()=>[lgN(),document.querySelectorAll('img.lgi').length]"));await pg.reload();await pg.wait_for_timeout(900);print("still removed",await pg.evaluate("()=>lgN()"),"errors",E);await cx.close()
asyncio.run(main())
