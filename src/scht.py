# scht.py FILE OUT : the Overview's school picker and the page with all 365, by mouse and by controller
import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad/"+sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1440,"height":900});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:500]));pg.on("console",lambda m:print("CON",m.text[:300]) if m.type=="error" and "ERR_" not in m.text else None);await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600)
        await pg.evaluate("async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'Coach Lutz');for(let i=0;i<60;i++){stepDay();UI.modal=null;if(i%8===7)await new Promise(r=>setTimeout(r,0));}UI.modal=null;cxGo('prog');}");await pg.wait_for_timeout(900);await pg.screenshot(path=O+"_own.png")
        W="()=>[document.querySelector('.cx-m').dataset.key,(document.querySelector('.cx-ph .grow b')||{}).textContent||document.querySelectorAll('.pv-t').length+' tiles',(document.querySelector('.pv')||{scrollTop:0}).scrollTop,document.querySelector('.gpf')?document.querySelector('.gpf').textContent.slice(0,30):null]"
        await pg.click("[data-act=pva]");await pg.wait_for_timeout(700);print("all",await pg.evaluate(W));await pg.screenshot(path=O+"_all.png")
        await pg.evaluate("()=>{document.querySelector('.pv').scrollTop=2400;}");await pg.click(".pv-t[data-v=\"%d\"]"%(await pg.evaluate("()=>T(S.teams.findIndex(t=>t.name==='Gonzaga')).id")));await pg.wait_for_timeout(900);print("school",await pg.evaluate(W));await pg.screenshot(path=O+"_gon.png")
        await pg.evaluate("()=>cxGo('legacy')");await pg.wait_for_timeout(300);print("history follows",await pg.evaluate("()=>document.querySelector('.hy-s b').textContent"));await pg.evaluate("()=>cxGo('prog')");await pg.wait_for_timeout(200)
        for i in range(4):await pg.keyboard.press("Escape");await pg.wait_for_timeout(250);print("back",i+1,await pg.evaluate("()=>document.querySelector('.cx-m').dataset.key+' '+((document.querySelector('.cx-ph .grow b')||{}).textContent||document.querySelectorAll('.pv-t').length+' tiles at '+(document.querySelector('.pv')||{}).scrollTop)"))
        await pg.evaluate("()=>{cxGo('prog');document.querySelector('[data-act=pva]').click();}");
        for v in ["name","ovr","pr","rec","tt","ff"]:
            await pg.select_option("select[data-k=S]",v);await pg.wait_for_timeout(200);print(v,await pg.evaluate("()=>[...document.querySelectorAll('.pv-t')].slice(0,5).map(e=>e.querySelector('b').textContent+' '+e.querySelector('small').textContent)"))
        await pg.screenshot(path=O+"_ff.png");await pg.select_option("select[data-k=C]","Big Ten");await pg.wait_for_timeout(150);print("Big Ten",await pg.evaluate("()=>document.querySelectorAll('.pv-t').length"));await pg.select_option("select[data-k=C]","")
        await pg.fill("#pvq","caro");await pg.wait_for_timeout(100);print("find",await pg.evaluate("()=>[...document.querySelectorAll('.pv-t:not([hidden])')].map(e=>e.querySelector('b').textContent)"));await pg.fill("#pvq","zzz");print("none",await pg.evaluate("()=>!document.querySelector('.pv-0').hidden"));await pg.fill("#pvq","")
        # controller
        await pg.evaluate("()=>{UI.pvS='conf';UI.pvY=0;cxGo('home');cxGo('prog');GP.use=1;gpRing();}");await pg.wait_for_timeout(200)
        for d in "uurdddlrdu":await pg.evaluate("d=>gpMove(d)",d);print(d,(await pg.evaluate(W))[3],end=" | ")
        await pg.evaluate("()=>document.querySelector('[data-act=pva]').click()");await pg.wait_for_timeout(200);await pg.evaluate("()=>gpRing()");print()
        for d in "ddrrdddduul":await pg.evaluate("d=>gpMove(d)",d);print(d,(await pg.evaluate(W))[3],(await pg.evaluate(W))[2],end=" | ")
        print();await pg.evaluate("()=>GP.el.click()");await pg.wait_for_timeout(300);print("picked with the controller",await pg.evaluate(W))
        r=await pg.evaluate("()=>{const bad=[];for(const t of S.teams){UI.hyt=t.id;UI.pvA=0;UI.tab='prog';try{const h=cxProg();if(/undefined|NaN/.test(h.replace(/data:[^\"]*/g,'')))bad.push(t.name);}catch(e){bad.push(t.name+' '+e.message);}}return bad}");print("every school draws:",r)
        await pg.set_viewport_size({"width":1100,"height":620});await pg.evaluate("()=>{UI.hyt=0;render()}");await pg.wait_for_timeout(500);await pg.screenshot(path=O+"_small.png")
        await pg.set_viewport_size({"width":390,"height":844});await pg.evaluate("()=>{UI.tab='schools';render()}");await pg.wait_for_timeout(500);await pg.screenshot(path=O+"_ph.png");print("phone",await pg.evaluate("()=>[document.documentElement.scrollWidth,document.querySelectorAll('.list button.li').length]"));await b.close()
asyncio.run(main())
