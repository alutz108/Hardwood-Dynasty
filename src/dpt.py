import asyncio,re
from playwright.async_api import async_playwright
src=open('/home/claude/fo/padtest.py').read();FAKE=re.search(r'FAKE="""(.*?)"""',src,re.S).group(1);O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":960,"height":540});errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]));pg.on("console",lambda m:errs.append(m.text) if "controller" in m.text else None)
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);await pg.evaluate(FAKE);ev=pg.evaluate
        await ev("async()=>{localStorage.clear();PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'Andrew');UI.modal=null;UI.show='off';render();conn();gpMode(true);const g=userGames().find(g=>g.h===S.user&&!g.n);arcOpen(g,{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,100);f();});const A=ARC;A.intro=0;A.showW=0;A.gl.cam=6;A.gl.sc=.3;A.gl.hq=false;}")
        SET="(o)=>{const A=ARC;arcHalfSet(o);A.state='live';A.clock=300;A.shot=26;A.crossed=true;A.nx=undefined;}"
        T="()=>{const e=document.getElementById('arcQk');return e?e.innerText.replace(/\\n+/g,' | '):null}"
        U,D,L,R=12,13,14,15
        async def go(*k):
            for i in k: await ev("i=>bt(i,2)",i)
            return await ev(T)
        st="()=>JSON.stringify([ARC.d[0],ARC.pnr0,UI.osys,ARC.pl&&ARC.pl.k,ARC.q9||null,ARC.paused,!!ARC.dm])"
        await ev(SET,1);await pg.wait_for_timeout(900);print("legend",await ev(T));await pg.screenshot(path=O+"/dp0.png")
        print("def up",await go(U));await pg.screenshot(path=O+"/dp1.png");print(" pick 2-3",await go(L),await ev(st))
        await pg.screenshot(path=O+"/dp2.png")
        await ev(SET,1);print("more",await go(U,D));print(" 1-3-1",await go(L),await ev(st))
        await ev(SET,1);print("back to man",await go(U,U),await ev(st))
        await ev(SET,1);print("press",await go(R));print(" man press",await go(L),await ev(st));await ev(SET,1);print(" press off",await go(R,U),await ev(st))
        await ev(SET,1);print("dbl",await go(L));print(" star",await go(L),await ev(st));await ev(SET,1);print(" now",await go(L,D),await ev("()=>ARC.dbl>0"));await ev(SET,1);await go(L,U)
        await ev(SET,1);print("screens",await go(D));print(" switch",await go(L),await ev(st))
        await ev(SET,0);await pg.wait_for_timeout(900);print("legend off",await ev(T))
        await ev(SET,0);print("best",await go(U));await pg.screenshot(path=O+"/dp3.png");print(" run",await go(U),await ev(st))
        await ev(SET,0);print("inside",await go(L));await pg.screenshot(path=O+"/dp4.png");print(" post",await go(U),await ev(st))
        await ev(SET,0);print("shoot more",await go(R,D));print(" iso",await go(U),await ev(st))
        await ev(SET,0);print("style",await go(D));print(" five out",await go(L),await ev(st));await ev(SET,0);await go(D,U)
        await ev(SET,0);await ev("()=>{ARC.crossed=false;ARC.P[0].x=mir(0,30);}");print("queued",await go(R,U),await ev(st))
        await ev(SET,0);await ev("()=>{arcOut(0,mir(0,90),44,{});}");await pg.wait_for_timeout(300);print("ib",await ev("()=>ARC.ibs&&ARC.ibs.k+ARC.ibs.team"),await go(U));await pg.screenshot(path=O+"/dp5.png");print(" lob",await go(R),await ev("()=>ARC.ibs&&ARC.ibs.p"))
        await ev(SET,1);await go(U);await pg.wait_for_timeout(4600);print("closes by itself",await ev(T))
        await ev(SET,1);await go(U);await ev("()=>bt(9)");print("pause hides it",await ev(T),await ev("()=>ARC.paused"));await ev("()=>bt(9)")
        print("camera on R2+Create",await ev("async()=>{const c=ARC.gl.cam,t=ARC.tos[0];__p.buttons[7]={pressed:true,value:1};await fr(2);await bt(8);__p.buttons[7]={pressed:false,value:0};await fr(2);return [c,ARC.gl.cam,t,ARC.tos[0]]}"))
        t0=await ev("()=>ARC.clock");await go(U);await pg.wait_for_timeout(1500);print("clock runs",t0,await ev("()=>ARC.clock"))
        await ev("()=>{gpHelp()}")
        await b.close();print("errs",errs)
asyncio.run(main())
