import asyncio
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1440,"height":810});errs=[];pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]));ev=pg.evaluate
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        await ev("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'Andrew');UI.modal=null;save=()=>{};const h=userGames().find(g=>g.h===S.user&&!g.n);h.th='o';S.day=h.d;ALERTQ=[];UI.modal=null;render()}")
        T=await ev("()=>{const o=[];CXP.flatMap(p=>p[2].map(s=>s[0])).forEach(k=>{const t=performance.now();cxGo(k);document.body.offsetHeight;o.push([k.split('|').pop(),performance.now()-t|0])});return o.sort((a,b)=>b[1]-a[1]).slice(0,8).join('  ')}");print("slowest pages ms",T)
        await ev("()=>cxGo('home')")
        for i,(n,f) in enumerate([("setup","arcSetup()"),("quick","cxQuick()"),("player","openPlayer(T(S.user).roster[0].id)"),("recruit","openRecruit(S.recruits[3].id)"),("live","(()=>{const b=document.createElement('button');b.dataset.act='clgo';document.body.appendChild(b);b.click();b.remove()})()"),("plan","(()=>{const b=document.createElement('button');b.dataset.act='gplan';document.body.appendChild(b);b.click();b.remove()})()"),("settings","foSettings()"),("team","openTeam(5)")]):
            await ev("()=>{UI.modal=null;render()}");await ev("()=>{"+f+"}");await pg.wait_for_timeout(700);await pg.screenshot(path=f"{O}/m_{i}.png")
        print(errs[:3]);await b.close()
asyncio.run(main())
