# hyt.py FILE OUT team,team : the history wall for a few schools on the full screen menus, a phone, and the overview page
import asyncio,sys,time
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad/"+sys.argv[2];TM=sys.argv[3].split(",")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1440,"height":900});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]));pg.on("console",lambda m:print(m.type,m.text[:300]) if m.type in("error","warning") and "ERR_" not in m.text and "GPU" not in m.text else None);await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'Coach Lutz');UI.modal=null;cxGo('legacy');}");await pg.wait_for_timeout(1500)
        print("first tab",await pg.evaluate("()=>document.querySelector('.cx-sg .on').textContent"))
        for t in TM:
            await pg.evaluate("n=>{UI.hyt=S.teams.find(t=>t.name===n).id;UI.hyTop=1;render();}",t);t0=time.time()
            await pg.wait_for_function("()=>{const L=[...document.querySelectorAll('canvas.hyj')];return L.every(c=>c.getContext('2d').getImageData(150,200,1,1).data[3]>0)}",timeout=30000)
            h=await pg.evaluate("()=>{const e=document.querySelector('.hy');return [e.scrollHeight,e.clientHeight,document.querySelectorAll('.hyj').length,e.scrollWidth-e.clientWidth]}");print(t,h,round(time.time()-t0,2),"s")
            await pg.screenshot(path=f"{O}_{t.replace(' ','')}.png")
            if t==TM[0]:
                await pg.set_viewport_size({"width":1440,"height":h[0]+190});await pg.evaluate("()=>render()");await pg.wait_for_timeout(1500);await pg.screenshot(path=f"{O}_full.png");await pg.set_viewport_size({"width":1440,"height":900})
        if len(sys.argv)>4:
            await pg.evaluate("()=>{UI.hyt=S.user;cxGo('prog');}");await pg.wait_for_timeout(900);await pg.screenshot(path=O+"_prog.png")
            await pg.set_viewport_size({"width":390,"height":844});await pg.evaluate("()=>{UI.tab='legacy';UI.seg.lg='wall';render();}");await pg.wait_for_timeout(1500);print("phone wide",await pg.evaluate("()=>document.documentElement.scrollWidth"));await pg.screenshot(path=O+"_ph.png",full_page=True)
        await b.close()
asyncio.run(main())
