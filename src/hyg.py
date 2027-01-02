# hyg.py FILE OUT : a controller's trip around the wall, the smaller laptop window, and the overview page
import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad/"+sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1100,"height":620});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='North Carolina'),'Coach Lutz');UI.modal=null;cxGo('legacy');}");await pg.wait_for_timeout(1500);await pg.screenshot(path=O+"_s.png")
        q="()=>{const e=document.querySelector('.hy'),g=document.querySelector('.gpf');return [Math.round(e.scrollTop),g?(g.textContent||g.tagName).slice(0,30):null,document.querySelector('.hy-s b').textContent]}"
        await pg.evaluate("()=>{GP.use=1;gpRing();}")
        for d in "dduuuudduddddddd":
            await pg.evaluate("d=>gpMove(d)",d);await pg.wait_for_timeout(60);print(d,await pg.evaluate(q))
        await pg.evaluate("()=>{const x=[...document.querySelectorAll('[data-act=hys]')].find(e=>e.dataset.v==='1');x.click();}");await pg.wait_for_timeout(300);print("next school",await pg.evaluate(q))
        await pg.select_option("select[data-act=hyt]",label="Chicago State");await pg.wait_for_timeout(300);print("picked",await pg.evaluate(q));await pg.screenshot(path=O+"_cs.png")
        await pg.set_viewport_size({"width":1440,"height":900});await pg.evaluate("()=>cxGo('prog')");await pg.wait_for_timeout(700);await pg.screenshot(path=O+"_prog.png");await pg.click("[data-act=hyo]");await pg.wait_for_timeout(400);print("from overview",await pg.evaluate(q))
        # every school draws, nothing wider than its page, no text spilling out of a banner
        r=await pg.evaluate("""async()=>{const bad=[],wide=[];for(const t of S.teams){UI.hyt=t.id;UI.hyTop=1;try{render();}catch(e){bad.push(t.name+e);continue;}const h=document.querySelector('.hy');if(!h||h.scrollWidth>h.clientWidth+1)bad.push(t.name);document.querySelectorAll('.hyb-f>b,.hyb-f>small,.hyb-y em,.hyn b').forEach(e=>{if(e.scrollWidth>e.clientWidth+1)wide.push(t.name+': '+e.textContent)});await new Promise(r=>setTimeout(r,0));}return [S.teams.length,bad,wide.length,[...new Set(wide.map(x=>x.split(': ')[1]))].slice(0,40)];}""");print(r);await b.close()
asyncio.run(main())
