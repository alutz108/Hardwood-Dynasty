# schu.py FILE OUT : the schedule pages, by mouse and controller, plus two seasons
import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad/"+sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1440,"height":900});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:700]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);let n=0;do{newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'Coach Lutz');}while(S.inv.length<2&&n++<20);UI.modal=null;cxGo('home');}");await pg.wait_for_timeout(700);await pg.screenshot(path=O+"_home.png")
        print("todo",await pg.evaluate("()=>cxTodo().map(x=>x[0])"))
        await pg.evaluate("()=>playNext()");await pg.wait_for_timeout(400);print("gate",await pg.evaluate("()=>[S.day,(document.querySelector('.modal h3')||{}).textContent]"));await pg.screenshot(path=O+"_inv.png")
        await pg.evaluate("()=>{UI.modal=null;cxGo('games|games|sched');}");await pg.wait_for_timeout(700);await pg.screenshot(path=O+"_sched.png")
        print("rows",await pg.evaluate("()=>document.querySelectorAll('.cx-r').length"))
        # locked and open ones
        d=await pg.evaluate("()=>{const g=userGames().find(g=>g.d<12&&!schWhy(g)&&g.d>0&&(g.d<4||g.d>6));cxShow('gm',g.id);return [g.d,T(schOth(g,S.user)).name]}");print("change",d);await pg.wait_for_timeout(200)
        await pg.click('[data-act=schd]');await pg.wait_for_timeout(300);await pg.screenshot(path=O+"_pick.png")
        await pg.click('.modal [data-act=schk][data-v=hh]');await pg.wait_for_timeout(200);await pg.click('.modal [data-act=schs][data-v=near]');await pg.wait_for_timeout(200);await pg.screenshot(path=O+"_hh.png")
        nm=await pg.evaluate("()=>document.querySelector('.modal .scl b').textContent");await pg.click('.modal .scl .li');await pg.wait_for_timeout(300);print("booked",nm,await pg.evaluate("d=>{const g=schAt(d,S.user);return [T(schOth(g,S.user)).name,g.k,schDeal(g),UI.modal,UI.cs.gm===g.id]}",d[0]));await pg.screenshot(path=O+"_after.png")
        await pg.click('[data-act=schd]');await pg.wait_for_timeout(200);await pg.click('[data-act=scho]');await pg.wait_for_timeout(300);await pg.screenshot(path=O+"_open.png");print("open",await pg.evaluate("()=>[schOff(),UI.cs.gm,document.querySelector('.cx-r.on')&&document.querySelector('.cx-r.on').textContent]"))
        # invitation: accept the first
        await pg.click('[data-act=schi]');await pg.wait_for_timeout(200);await pg.click('[data-act=scha]');await pg.wait_for_timeout(300);await pg.screenshot(path=O+"_in.png");print("in",await pg.evaluate("()=>[schIn().name,S.inv.map(v=>v.st),schPend()]"));await pg.click('.modal [data-act=close].btn');await pg.wait_for_timeout(300);await pg.screenshot(path=O+"_sched2.png")
        await pg.click('[data-act=schr][data-v=tough]');await pg.wait_for_timeout(400);print("tough",await pg.evaluate("()=>{const z=schSum();return [z.s,z.q,z.h,z.a,z.n,z.f]}"))
        # controller
        await pg.evaluate("()=>{GP.use=1;gpRing();}");W="()=>GP.el?(GP.el.dataset.act+' '+GP.el.textContent.slice(0,34)):null"
        for k in "ddddrudl":await pg.evaluate("d=>gpMove(d)",k);print(k,await pg.evaluate(W),end=" | ")
        print();print("pad buttons",await pg.evaluate("()=>[...document.querySelectorAll('#app [data-pb]')].map(e=>e.dataset.pb+':'+(e.dataset.pl||e.textContent))"))
        await pg.evaluate("()=>{const b=document.querySelector('#app [data-act=schd]');b&&b.click();}");await pg.wait_for_timeout(300)
        for k in "drddul":await pg.evaluate("d=>gpMove(d)",k);print(k,await pg.evaluate(W),end=" | ")
        print();await pg.evaluate("()=>{UI.modal=null;GP.use=0;render();}")
        # play it all, twice
        r=await pg.evaluate("""async()=>{const o=[];for(let y=0;y<3;y++){const hh=S.games.filter(g=>g.k==='hh').map(g=>(g.h===S.user?'home ':'away ')+T(schOth(g,S.user)).name);const ret=S.games.filter(g=>g.k==='ret').map(g=>(g.h===S.user?'home ':'away ')+T(schOth(g,S.user)).name);if(S.inv.length&&!schIn()&&schPend())schAccept(S.inv[0].ev);
          let n=0;while(S.phase==='season'&&n++<60){stepDay();UI.modal=null;if(n%6===0)await new Promise(r=>setTimeout(r,0));}const u=T(S.user),B=budgetLines();o.push([S.year,u.w+'-'+u.l,'hh',hh,'ret',ret,S.mteY,S.games.filter(g=>g.k&&g.k!=='ret'&&g.h!==S.user&&g.a!==S.user).length,B.rev.filter(x=>/road/.test(x[0])),B.exp.filter(x=>/visit/.test(x[0])),S.inv]);
          n=0;while(S.phase==='off'&&n++<12){const b=window.nextStep||window.advance;if(typeof advanceStep==='function')advanceStep();else break;UI.modal=null;}if(S.phase!=='season')break;}return o;}""")
        for x in r:print(x)
        await pg.set_viewport_size({"width":390,"height":844});await pg.evaluate("()=>{newGame(TEAMDEF.findIndex(t=>t.name==='Towson'),'C');UI.modal=null;UI.tab='home';render();}");await pg.wait_for_timeout(400);await pg.screenshot(path=O+"_ph0.png");await pg.evaluate("()=>{UI.tab='games';render();}");await pg.wait_for_timeout(400);await pg.screenshot(path=O+"_ph1.png");await pg.evaluate("()=>{const b=[...document.querySelectorAll('[data-act=schd]')].find(b=>/Change/.test(b.textContent));b.click();}");await pg.wait_for_timeout(300);await pg.screenshot(path=O+"_ph2.png");print("phone width",await pg.evaluate("()=>document.documentElement.scrollWidth"));await b.close()
asyncio.run(main())
