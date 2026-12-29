import asyncio,re
src=open('/home/claude/fo/padtest.py').read();FAKE=re.search(r'FAKE="""(.*?)"""',src,re.S).group(1)
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1440,"height":820});pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]));ev=pg.evaluate
        await pg.add_init_script('('+FAKE+')()');await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(700)
        await ev("()=>{conn();PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'L');UI.modal=null;const g=userGames().find(g=>g.h===S.user&&!g.n);g.a=TEAMDEF.findIndex(t=>t.name==='Duke');S.day=g.d;UI.show='off';render();arcSetup();}")
        st="()=>{const e=GP.el,g=nextUserGame(),K=kitPair(T(S.user),T(g.h===S.user?g.a:g.h),g.h===S.user);return 'cursor '+(e?(e.dataset.k||e.dataset.act)+'/'+e.dataset.v:'-')+' | tab '+UI.kitT+' | picked '+UI.kit+' + '+UI.kit2+' | wearing '+K.map(k=>k.w).join('+')}"
        async def pr(n,i):
            await ev("i=>bt(i,3)",i);await pg.wait_for_timeout(160);print(n.ljust(6),await ev(st))
        print("open  ",await ev(st))
        for n,i in (("R1",5),):await pr(n,i)
        await pg.wait_for_timeout(300);await pg.screenshot(path=O+"/k2.png")
        for n,i in (("right",15),("right",15),("X",0),("L1",4),("right",15),("right",15),("X",0),("R1",5)):await pr(n,i)
        await pg.wait_for_timeout(300);await pg.screenshot(path=O+"/k3.png")
        for n,i in (("up",12),("left",14),("X",0),("down",13),("X",0),("R1",5),("down",13),("up",12)):await pr(n,i)
        await pg.mouse.move(5,5);await ev("()=>{gpMode(false);UI.kit='x';UI.kit2='c';UI.kitT='kit';arcSetup();}");await pg.wait_for_timeout(300);await pg.screenshot(path=O+"/k1.png")
        for k,v in (("kitt","kit2"),("kit2","h"),("kit2","auto"),("kit2","x"),("kitt","kit"),("kit","a")):
            await pg.click(f'[data-act=arcset][data-k={k}][data-v={v}]');await pg.wait_for_timeout(80);print("click",k,v,"=>",await ev(st))
        await pg.set_viewport_size({"width":390,"height":844});await ev("()=>{UI.kitT='kit2';arcSetup();}");await pg.wait_for_timeout(300);await pg.screenshot(path=O+"/k4.png")
        await pg.set_viewport_size({"width":960,"height":540});await pg.click('[data-act=arcgo]');await pg.wait_for_timeout(5000);print("in game",await ev("()=>kitPick().map(k=>k.t.name+' '+k.w).join(', ')"))
        await b.close()
asyncio.run(main())
