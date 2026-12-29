import asyncio
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":1440,"height":810});errs=[];pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]));ev=pg.evaluate
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        await ev("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Duke'),'Andrew');S.autoRec=true;UI.modal=null;save=()=>{};render()}")
        for d in (18,36):
            for _ in range(40):
                r=await ev("d=>{const t=performance.now();while(S.phase==='season'&&S.day<=d&&performance.now()-t<3000){ALERTQ=[];UI.modal=null;const o=document.getElementById('studio');if(o)o.remove();simUntil(S.day);}return S.day}",d);await pg.wait_for_timeout(120)
                if r>d:break
            await ev("()=>{const o=document.getElementById('studio');if(o)o.remove();document.body.style.overflow='';ALERTQ=[];UI.modal=null;S.selSeen=true}")
            for k in (["recruit|rec|com","recruit|rec|board","home"] if d==18 else ["home","recruit|rec|com"]):
                await ev("k=>cxGo(k)",k);await pg.wait_for_timeout(300);await pg.screenshot(path=f"{O}/t_{d}_{k.split('|')[-1]}.png")
        await ev("()=>{const b=document.createElement('button');b.dataset.act='selstudio';document.body.appendChild(b);b.click();b.remove()}");await pg.wait_for_timeout(3500);print("studio",await ev("()=>!!document.getElementById('studio')"));await pg.screenshot(path=O+"/t_st.png")
        await pg.keyboard.press("Escape");await pg.wait_for_timeout(500);print("after esc",await ev("()=>[!!document.getElementById('studio'),UI.tab]"))
        await ev("()=>cxGo('home')");await ev("()=>{const b=document.createElement('button');b.dataset.act='watch';document.body.appendChild(b);b.click();b.remove()}");await pg.wait_for_timeout(1800);await pg.screenshot(path=O+"/t_w.png");print(errs[:3]);await b.close()
asyncio.run(main())
