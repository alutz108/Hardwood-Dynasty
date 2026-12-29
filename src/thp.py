import asyncio,re
src=open('/home/claude/fo/padtest.py').read();FAKE=re.search(r'FAKE="""(.*?)"""',src,re.S).group(1)
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":1440,"height":820});pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]));ev=pg.evaluate
        await pg.add_init_script('('+FAKE+')()');await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(700)
        await ev("()=>{conn();PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'L');UI.modal=null;const g=userGames().find(g=>g.h===S.user&&!g.n);g.a=TEAMDEF.findIndex(t=>t.name==='Duke');S.day=g.d;UI.show='off';render();arcSetup();}")
        st="()=>{const e=GP.el,g=nextUserGame(),K=kitPair(T(S.user),T(g.a),true,g);return 'cursor '+(e?(e.dataset.k||e.dataset.act)+'/'+e.dataset.v:'-')+' | theme '+thKey(g)+' | wearing '+K.map(k=>k.w).join('+')}"
        async def pr(n,i):
            await ev("i=>bt(i,3)",i);await pg.wait_for_timeout(180);print(n.ljust(6),await ev(st))
        await pg.wait_for_timeout(200);print("open  ",await ev(st))
        for n,i in (("up",12),("up",12),("up",12),("up",12),("X",0),("right",15),("down",13),("X",0),("X",0),("down",13),("left",14),("X",0),("down",13),("down",13),("right",15),("right",15),("down",13),("X",0),("R1",5),("down",13),("X",0)):await pr(n,i)
        await pg.wait_for_timeout(300);await pg.screenshot(path=O+"/tp1.png")
        # list screen by controller
        await ev("()=>{UI.modal=null;render()}");await pg.wait_for_timeout(300);await ev("()=>{gpFocus({e:[...document.querySelectorAll('[data-act=thv]')].pop()})}");await pr("X",0)
        for n,i in (("down",13),("down",13),("X",0),("right",15),("X",0)):await pr(n,i)
        print(await ev("()=>[(UI.modal||'').slice(0,60),userGames().filter(g=>g.h===S.user&&g.th!==undefined).map(g=>g.id+':'+g.th)]"))
        # exhibition
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(900);await pg.keyboard.press("a");await pg.wait_for_timeout(400)
        await pg.click('[data-act=qm-go][data-v=exh]');await pg.wait_for_timeout(1200);await pg.click('[data-act=qx-play]');await pg.wait_for_timeout(500)
        print("exh",await ev("()=>{const g=nextUserGame();return [g.n,T(g.h).name,T(g.a).name,T(S.user).name,!!document.querySelector('.thb'),thKey(g)]}"))
        await pg.click('.thb');await pg.wait_for_timeout(150);await pg.click('[data-k=th][data-v=w]');await pg.wait_for_timeout(200)
        print("exh w",await ev("()=>{const g=nextUserGame();return [thKey(g),document.querySelector('.thb').textContent,[...document.querySelectorAll('.ktb small')].map(x=>x.textContent)]}"));await pg.screenshot(path=O+"/tp2.png")
        await b.close()
asyncio.run(main())
