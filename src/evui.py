import asyncio,sys
from playwright.async_api import async_playwright
D="/tmp/claude-0/s/262365429612/scratchpad/";Q=D+"evfake"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":1440,"height":900});E=[];pg.on("pageerror",lambda e:E.append(str(e.stack)[:400]));pg.on("console",lambda m:E.append(m.text[:200]) if m.type=="warning" and "GPU" not in m.text and "GL" not in m.text else None);await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);SFX.on=false;qmGo('exh');}");await pg.wait_for_timeout(1500);await pg.screenshot(path=D+"x0.png")
        await pg.click('[data-act="qx-loc"][data-v="n"]');await pg.wait_for_timeout(900);await pg.select_option('[data-act="qx-fl"]',"e:Maui Invitational");await pg.wait_for_timeout(1500);print(await pg.evaluate("()=>[S.qx.v,S.qx.fl,document.getElementById('flP').className]"));await pg.screenshot(path=D+"x1.png")
        await pg.select_option('[data-act="qx-fl"]',"f:fsat");await pg.wait_for_timeout(1500);print(await pg.evaluate("()=>[S.qx.v,S.qx.fl]"));await pg.screenshot(path=D+"x2.png")
        # play it
        await pg.select_option('[data-act="qx-fl"]',"e:Maui Invitational");await pg.wait_for_timeout(600);await pg.click('[data-act="qx-play"]');await pg.wait_for_timeout(1500);await pg.screenshot(path=D+"x3.png")
        await pg.evaluate("()=>{const g=S.qg;UI.modal=null;arcOpen(g,{mins:8});}")
        r=await pg.evaluate("""async()=>{const A=ARC,o=[];for(let i=0;i<60;i++){await new Promise(r=>setTimeout(r,250));if(A.gl&&A.gl.eye){const g=A.gl;o.push([+(A.intro||0).toFixed(1),!!A.show,A.state,g.cam,+g.eye[2].toFixed(0),+(g.wS9||0).toFixed(0)].join(','));if(A.show&&i%6===5){A.show=null;}}}return [A.vn.nm,A.vn.ev.b1,A.vn.ev.b2,[...new Set(o)].slice(0,40)];}""");print(r);await pg.wait_for_timeout(500);await pg.screenshot(path=D+"x4.png");await pg.evaluate("()=>arcClose()")
        await pg.evaluate("()=>{qmHome();qmGo('tour');}");await pg.wait_for_timeout(900);await pg.screenshot(path=D+"x5.png")
        for v in ("e:Maui Invitational","c:ACC","f:fdet","c:Ivy League","n:0","t:"):
            await pg.select_option('[data-act="qt-fl"]',v);await pg.wait_for_timeout(900);print(v,await pg.evaluate("()=>[S.qt.nm,S.qt.size,S.qt.v,S.qt.fill,S.qt.cf,S.qt.e.length]"))
            if v[:2]=="e:":await pg.screenshot(path=D+"x6.png",full_page=True)
        await pg.select_option('[data-act="qt-fl"]',"e:Maui Invitational");await pg.click('[data-act="qt-start"]');await pg.wait_for_timeout(700);print(await pg.evaluate("()=>{const g=qtMine(),o=evInfo(g);return [o.nm,o.b1,o.b2,o.t,o.pre,o.x,evTitle(g)]}"));await pg.screenshot(path=D+"x7.png")
        await pg.evaluate("()=>{qtAll()}");print(await pg.evaluate("()=>S.qt.champ!==null"))
        await pg.reload();await pg.wait_for_timeout(600);await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);SFX.on=false;qmGo('exh');}");await pg.wait_for_timeout(500);print("kept",await pg.evaluate("()=>[S.qx.v,S.qx.fl,S.qx.loc]"))
        await pg.set_viewport_size({"width":390,"height":844});await pg.wait_for_timeout(900);await pg.screenshot(path=D+"x8.png",full_page=True);print("over",await pg.evaluate("()=>document.documentElement.scrollWidth"))
        print("errors",E);await b.close()
asyncio.run(main())
