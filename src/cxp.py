import asyncio,re
src=open('/home/claude/fo/padtest.py').read();FAKE=re.search(r'FAKE="""(.*?)"""',src,re.S).group(1)
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":1280,"height":720});errs=[];pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]));ev=pg.evaluate
        await pg.add_init_script('('+FAKE+')()');await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(700)
        await ev("()=>{conn();PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'L');UI.modal=null;save=()=>{};UI.show='off';render();}");await pg.wait_for_timeout(300)
        st="()=>{const e=GP.el;return (document.querySelector('.cx-n .on')||{textContent:'?'}).textContent+'/'+(document.querySelector('.cx-u .on')||{textContent:'?'}).textContent+' | '+(e?(e.dataset.act||e.tagName)+':'+(e.dataset.k||'')+':'+(e.dataset.v||'')+' \"'+e.textContent.trim().slice(0,26)+'\"':'-')+(UI.modal?' | MODAL '+UI.modal.replace(/<[^>]*>/g,' ').trim().slice(0,30):'')}"
        B=dict(X=0,O=1,S=2,T=3,L1=4,R1=5,L2=6,R2=7,CR=8,OPT=9,up=12,down=13,left=14,right=15)
        async def pr(*ns):
            for n in ns:
                await ev("i=>bt(i,3)",B[n]);await pg.wait_for_timeout(170);print(n.ljust(5),await ev(st))
        if __import__("sys").argv[1]=="0":
         print("start",await ev(st));await pr("right","right","down","down","up","up","up","R1","down","R2","down","down","X","down","O","R1","R1","down","S");print("plan",await ev("()=>JSON.stringify(S.dv)"))
         await pg.screenshot(path=O+"/p1.png")
         await pr("R2","R2","down","down","down","right","down","O","S");print("offer",await ev("()=>S.recruits.filter(r=>r.off).length"))
         await pg.screenshot(path=O+"/p2.png")
         await pr("R1","down","down","S","T","O","R2","down","down","X","O","O","L2","CR","down","X","O","OPT","O","O","X")
         await pg.wait_for_timeout(200);await pr("O")

        # every page: down moves off the tabs, and nothing gets stuck
        import sys
        A,Z=int(sys.argv[1]),int(sys.argv[2])
        for i in range(A,Z):
            await ev("i=>{const K=CXP.flatMap(p=>p[2].map(s=>s[0]));cxGo(K[i])}",i);await pg.wait_for_timeout(120);a=await ev(st);seen=[a]
            for _ in range(14):
                await ev("()=>bt(13,2)");await pg.wait_for_timeout(34);seen.append(await ev(st))
            for _ in range(22):
                await ev("()=>bt(12,2)");await pg.wait_for_timeout(34)
            z=await ev(st);print(str(i).rjust(2),a.split(' | ')[0].ljust(26),"places",len(set(seen)),"| first",a.split(' | ')[1][:38],"| back up to",z.split(' | ')[-1][:28])
        print("errs",errs[:3]);await b.close()
asyncio.run(main())
