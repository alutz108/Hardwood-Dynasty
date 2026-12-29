import asyncio
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        for tag,W,H,sel in (("cx",1440,810,"cx"),("ph",390,844,"ph")):
            cx=await b.new_context(viewport={"width":W,"height":H});pg=await cx.new_page();pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]))
            await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');save=()=>{};UI.modal=null;ALERTQ=[];if(cxOn())cxGo('rot');else{UI.tab='rot';render()}}");await pg.wait_for_timeout(700)
            await pg.screenshot(path=O+f"mn_{tag}1.png",full_page=tag=="ph")
            # drag with the keyboard, buttons, pool
            r=pg.locator('.mn-r').nth(0);await r.focus();
            for i in range(6):await pg.keyboard.press("ArrowLeft")
            await pg.wait_for_timeout(300);print(tag,'after 6 left',await pg.evaluate("()=>[S.mins[playable(T(S.user))[0].id],200-lnSum(playable(T(S.user))),document.activeElement.className,document.getElementById('mnM').innerText]"))
            await pg.locator('.mn-b[data-d="1"]').nth(6).click();await pg.wait_for_timeout(200)
            print(tag,'plus',await pg.evaluate("()=>[S.mins[playable(T(S.user))[6].id],200-lnSum(playable(T(S.user)))]"))
            await pg.screenshot(path=O+f"mn_{tag}2.png",full_page=tag=="ph")
            await pg.click('[data-act="lnt"][data-v="tp"]');await pg.wait_for_timeout(200);await pg.click('[data-act="lnpick"][data-v="2"]');await pg.wait_for_timeout(300);await pg.screenshot(path=O+f"mn_{tag}3.png")
            await pg.click('[data-act="lnset"]');await pg.wait_for_timeout(300);await pg.screenshot(path=O+f"mn_{tag}4.png",full_page=tag=="ph");print(tag,await pg.evaluate("()=>JSON.stringify([S.lns,S.lnOff])"))
            await pg.click('[data-act="lnrest"]');await pg.wait_for_timeout(200);print(tag,'rest',await pg.evaluate("()=>200-lnSum(playable(T(S.user)))"));await cx.close()
        print(errs);await b.close()
asyncio.run(main())
