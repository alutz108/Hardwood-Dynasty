import asyncio
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1280,"height":720});errs=[];pg.on("pageerror",lambda e:errs.append(str(e.stack)[:400]));ev=pg.evaluate
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        await ev("""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');save=()=>{};UI.modal=null;UI.arcCam=6;render();const g=userGames().find(g=>g.h===S.user&&!g.n);arcOpen(g,{mins:8});}""")
        await pg.wait_for_timeout(9000)
        for i in range(12):
            await ev("()=>{if(ARC.show||ARC.intro>0||ARC.showW)arcSkip()}");await pg.wait_for_timeout(700)
        for i in range(40):
            if await ev("()=>{const A=ARC;if(A.state==='tip'){arcA(true);setTimeout(()=>arcA(false),80)}return A.state==='live'&&!!A.ball.h&&!A.show}"):break
            await pg.wait_for_timeout(500)
        await pg.wait_for_timeout(1500)
        print(await ev("()=>[ARC.state,ARC.per,ARC.clock,!!ARC.show]"))
        st="()=>ARC.P.filter(q=>q.team===0).map(q=>q.e.p.ln).sort().join()"
        await ev("()=>{GP.use=true;GP.ps=true;}")
        await ev("()=>{qkHit('u',true)}");await pg.wait_for_timeout(350);await pg.screenshot(path=O+"ig_quick.png")
        await ev("()=>{qkHit('l')}");await pg.wait_for_timeout(300);print('called',await ev("()=>[ARC.lnc,document.getElementById('arcQk').innerText]"))
        print('before',await ev(st));await ev("()=>arcSubs(null,1)");print('big in',await ev(st),await ev("()=>lnEnt('bg').map(e=>e.p.ln).sort().join()"))
        await pg.wait_for_timeout(600);await pg.screenshot(path=O+"ig_hud.png")
        await ev("()=>{arcSubMenu(true);arcSubTab('rot')}");await pg.wait_for_timeout(300)
        for k in ["ArrowDown","ArrowLeft","ArrowLeft","ArrowUp","ArrowRight"]:await pg.keyboard.press(k);await pg.wait_for_timeout(60)
        print('mins',await ev("()=>ARC.dm.ord.map(e=>Math.round(e.tg*40)).join(' ')"));await pg.screenshot(path=O+"ig_min.png")
        await pg.keyboard.press("Tab");await pg.wait_for_timeout(200);await pg.screenshot(path=O+"ig_ln.png")
        await ev("()=>{ARC.dm.r=0;arcSubPick()}");await ev("()=>arcSubMenu(false)");print('normal',await ev("()=>[ARC.lnc,ARC.lnX]"));await ev("()=>arcSubs(null,1)");print('after normal',await ev(st),await ev("()=>[ARC.lnL,ARC.lnS]"))
        for sc,clk,lab in (([60,56],20,'ft'),([50,56],20,'tp'),([56,56],60,'cl'),([80,50],60,'-'),([50,80],20,'-')):
            print(lab,await ev("([s,c])=>{const A=ARC;A.lnX=0;A.per=2;A.clock=c;A.score=s.slice();arcSubs(null,1);const f=A.P.filter(q=>q.team===0).map(q=>q.e);return [A.lnL,A.lnL?lnEnt(A.lnL).every(e=>f.includes(e)):'none',new Set(f).size]}",[sc,clk]))
        print('off switch',await ev("()=>{S.lnOff={ft:1};ARC.score=[60,56];ARC.clock=20;arcSubs(null,1);return ARC.lnL}"))
        print('subs off, called small, then normal',await ev("()=>{UI.subs='me';ARC.lnc=ARC.lnL=null;const n=()=>ARC.P.filter(q=>q.team===0).map(q=>q.e.p.ln).sort().join();const a=n();ARC.score=[56,56];arcSubs(null,1);const b=n();lnCall('sm');arcSubs(null,1);const c=n();lnCall('n');arcSubs(null,1);return [a===b,c!==b,n()===b]}"))
        print('manual sub sticks',await ev("()=>{const A=ARC;UI.subs='auto';S.lnOff={};A.lnc=A.lnL=null;A.lnX=0;A.per=2;A.clock=70;A.score=[56,56];arcSubs(null,1);const f=()=>A.P.filter(q=>q.team===0).map(q=>q.e),b=A.ros[0].filter(e=>!f().includes(e)).sort((x,y)=>x.p.ovr-y.p.ovr)[0],a=f().sort((x,y)=>y.p.ovr-x.p.ovr)[0],was=A.lnL;A.sq.push({a,b});arcSubs(null,1);const r=[was,f().includes(b),!f().includes(a)];A.clock=60;arcSubs(null,1);return r.concat([f().includes(b),!f().includes(a),A.lnL])}"))
        await pg.wait_for_timeout(1500);print(errs);await b.close()
asyncio.run(main())
