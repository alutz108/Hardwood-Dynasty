# flows: play a game and come back, mouse clicks, classic switch, resize to a phone and back, recruiting actions, old save
import asyncio
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":1280,"height":720});errs=[];pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]));ev=pg.evaluate
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(700)
        await ev("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'L');UI.modal=null;save=()=>{};UI.show='off';render();}");await pg.wait_for_timeout(300)
        # recruiting by mouse
        await pg.click('.cx-n button:nth-of-type(3)');await pg.wait_for_timeout(150)
        await pg.click('.cx-r[data-k=bb]:nth-of-type(3)');n=await ev("()=>document.querySelector('#cxd .cx-cn b').textContent");pts=await ev("()=>S.pts")
        await pg.click('.cx-wt button:nth-of-type(2)');await pg.click('[data-act=cxr][data-k=call]');await pg.wait_for_timeout(100);print("call",n,pts,"->",await ev("()=>S.pts"),await ev("()=>[document.querySelector('.toast').textContent,!!UI.modal,UI.cxp]"))
        await pg.click('[data-act=cxr][data-k=scout]');await pg.click('[data-act=cxr][data-k=offer]');await pg.click('[data-act=cxr][data-k=nu]');await pg.wait_for_timeout(100);print("scout/offer/nil",await ev("()=>{const r=S.recruits.find(r=>r.id===+UI.cs.bb);return [r.off,scl(r),r.nilOff,!!UI.modal,S.pts]}"))
        for k in ("dn","up","cut"):
            await pg.click(f'[data-act=cxb][data-k={k}]');await pg.wait_for_timeout(60);print(k,await ev("()=>[S.bb.length,S.bb.indexOf(+UI.cs.bb),document.querySelector('.toast').textContent]"))
        await pg.click('.cx-u button:nth-of-type(2)');await pg.fill('#cxq9','an');await pg.wait_for_timeout(500);print("search",await ev("()=>[document.querySelectorAll('.cx-r').length,document.activeElement.id]"));await pg.fill('#cxq9','');await pg.wait_for_timeout(400)
        await pg.select_option('[data-act=rfilter]','4');await pg.wait_for_timeout(150);print("4 star",await ev("()=>cxList().every(r=>r.st===4)"));await pg.click('[data-act=cxb][data-k=add]');print("added",await ev("()=>S.bb.length"))
        await pg.dblclick('.cx-r[data-k=pr]:nth-of-type(4)');await pg.wait_for_timeout(200);print("dbl",await ev("()=>(UI.modal||'').replace(/<[^>]*>/g,' ').trim().slice(0,60)"));await pg.click('.xbtn')
        # a week later the board shows movement
        await ev("()=>{let g=0;while(S.week<2&&g++<20){ALERTQ=[];UI.modal=null;simUntil(S.day)}ALERTQ=[];UI.modal=null;cxGo('recruit|rec|board')}");await pg.wait_for_timeout(200);print("moves",await ev("()=>[...document.querySelectorAll('.cx-rc .d')].map(x=>x.textContent).join(' ')"));await pg.screenshot(path=O+"/f1.png")
        # development plan
        await ev("()=>cxGo('dev')");await pg.wait_for_timeout(100);await ev("()=>{const r=[...document.querySelectorAll('.cx-r')].find(e=>T(S.user).roster.find(p=>p.id===+e.dataset.v).yr<4);r.click()}");await pg.wait_for_timeout(80);await pg.click('[data-act=cxdv][data-k=sug]');await pg.wait_for_timeout(80);print("plan",await ev("()=>JSON.stringify(S.dv)"));await pg.screenshot(path=O+"/f2.png")
        # play a game and quit out
        await ev("()=>cxGo('home')");await pg.wait_for_timeout(100);await pg.click('[data-act=arcade]');await pg.wait_for_timeout(300);await pg.screenshot(path=O+"/f3.png");await pg.click('[data-act=arcgo]');await pg.wait_for_timeout(5000);print("in game",await ev("()=>[!!ARC,ARC&&ARC.state,document.documentElement.className,getComputedStyle(document.documentElement).fontSize]"));await pg.screenshot(path=O+"/f4.png")
        await ev("()=>{const A=ARC;A.score=[70,61];A.per=2;A.clock=0.01;}");await pg.wait_for_timeout(9000);await pg.screenshot(path=O+"/f5.png")
        # classic menus, then a phone, then back
        await ev("()=>{if(ARC){const e=document.getElementById('arcade');if(e)e.remove();ARC=null;}UI.modal=null;foSettings()}");await pg.wait_for_timeout(100);await pg.click('[data-act=cxpref][data-v="0"]');await pg.wait_for_timeout(150);print("classic",await ev("()=>[document.documentElement.className,document.documentElement.style.fontSize,!!document.querySelector('.fomenu')]"));await pg.click('[data-act=cxpref][data-v="1"]');await ev("()=>{UI.modal=null;cxGo('staff')}")
        await pg.set_viewport_size({"width":390,"height":844});await pg.wait_for_timeout(300);print("phone",await ev("()=>[document.documentElement.className,UI.tab,!!document.querySelector('nav.tabs'),document.documentElement.scrollWidth]"));await pg.screenshot(path=O+"/f6.png")
        await pg.set_viewport_size({"width":1280,"height":720});await pg.wait_for_timeout(300);print("back",await ev("()=>[document.documentElement.className,UI.tab]"))
        # exhibition is untouched
        await ev("()=>{UI.modal=null;const b=document.createElement('button');b.dataset.act='qm-home';document.body.appendChild(b);b.click();b.remove()}");await pg.wait_for_timeout(600);print("main menu",await ev("()=>[document.documentElement.className,document.documentElement.style.fontSize,!!document.querySelector('.ttm')]"))
        print("errs",errs[:4]);await b.close()
asyncio.run(main())
