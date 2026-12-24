import asyncio,re
from playwright.async_api import async_playwright
FAKE=re.search(r'FAKE="""(.*?)"""',open("padtest.py").read(),re.S).group(1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);errs=[]
        pg=await b.new_page(viewport={"width":1120,"height":700});pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600);await pg.evaluate(FAKE);ev=pg.evaluate
        await ev("()=>{UI.show='off';PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Duke'),'Andrew');UI.modal=null;render();conn();arcOpen(nextUserGame(),{mins:6});}");await pg.wait_for_timeout(1500)
        await ev("()=>{const A=ARC;A.gl.sc=.4;A.intro=0;A.showW=0;A.gl.hq=false;A.gl.cam=2;arcHalfSet(0)}");await ev("()=>fr(6)")
        await ev("()=>bt(9)");print("paused",await ev("()=>ARC.paused"));await ev("()=>bt(13)");await ev("()=>bt(0)");print("subs open",await ev("()=>!!document.getElementById('arcSM')"))
        await pg.screenshot(path="ftv/p1.png")
        print("pick",await ev("async()=>{await bt(13);await bt(0);const a=ARC.dm.a.p.ln;await bt(13);await bt(0);return a+' '+ARC.sq.map(z=>z.a.p.ln+'>'+z.b.p.ln)}"))
        print("toggle",await ev("async()=>{await bt(3);const s=UI.subs;await bt(3);return s+'>'+UI.subs}"))
        print("closed",await ev("async()=>{await bt(1);return !ARC.dm&&!document.getElementById('arcSM')&&ARC.paused&&!ARC.result}"));await ev("()=>bt(9)");print("resumed",await ev("()=>!ARC.paused"))
        print("whistle",await ev("async()=>{const z=ARC.sq[0],n=z.b;arcFoul(1,ARC.P[0],'reach');await fr(3);return ARC.P.some(q=>q.e===n)+' q'+ARC.sq.length+' fade '+ARC.gl.fade.toFixed(2)}"))
        print("ft",await ev("""async()=>{arcHalfSet(0);await fr(3);ARC.tf[1]=20;ARC.flB=null;arcFoul(1,ARC.P[1],'reach');const w=async f=>{const t=performance.now();while(!f()&&performance.now()-t<25000)await fr(1);return f()};const o=[];for(let i=0;i<2;i++){o.push(await w(()=>ARC.ft&&ARC.ft.ph==='set'&&ARC.ft.w>.4&&ARC.ft.i===i));__p.buttons[2]={pressed:true,value:1};const t0=performance.now();await w(()=>performance.now()-t0>formOf(ARC.ft.q).rt*1000-20);__p.buttons[2]={pressed:false,value:0};await fr(3);o.push(ARC.fb&&ARC.fb.s);}o.push(await w(()=>!ARC.ft));return o.join(' ')+' '+ARC.score}"""))
        print("cpu ft skip",await ev("async()=>{arcHalfSet(1);await fr(3);ARC.tf[0]=20;const s0=ARC.score[1];arcFoul(0,ARC.P[6],'reach');let n=0;while(!(ARC.ft&&ARC.ft.ph==='set'&&ARC.ft.w>.2)&&n++<900)await fr(1);await bt(0);n=0;while(ARC.ft&&n++<900)await fr(1);return !ARC.ft+' +'+(ARC.score[1]-s0)+' '+ARC.state}"))
        await ev("()=>{GP.use=false;arcHalfSet(0)}");await pg.keyboard.press("r");print("key r",await ev("()=>!!(ARC.dm&&ARC.dm.sub)"));await pg.keyboard.press("ArrowDown");await pg.keyboard.press("Enter");await pg.keyboard.press("Escape");print("esc",await ev("()=>!ARC.dm"));await pg.mouse.move(300,300);await pg.mouse.move(400,200);await pg.wait_for_timeout(400);await pg.click("#arcSubB");await pg.click('#arcSM [data-c="0"][data-r="2"]');await pg.click('#arcSM [data-c="1"][data-r="1"]');print("click",await ev("()=>ARC.sq.length+' '+document.querySelectorAll('#arcSM em').length"));await pg.click('#arcSM [data-x]')
        print("late foul",await ev("()=>{let k=0,T=0;for(let n=0;n<40;n++){ARC.ft=null;ARC.per=2;ARC.clock=24;ARC.score=[50,46];ARC.tf=[0,8];ARC.ros[1].forEach(e=>{e.pf=0;e.out=false});arcHalfSet(0);ARC.crossed=true;ARC.state='live';ARC.shot=30;let i=0;for(;i<60*20&&ARC.state==='live'&&!ARC.ft;i++)arcStep(1/60);if(/on purpose|Foul on/.test(document.getElementById('arcCall').textContent)){k++;T+=i/60;}}return k+'/40 after '+(T/k).toFixed(1)+'s'}"))
        await ev("()=>{GP.use=false}");await pg.set_viewport_size({"width":390,"height":780});await ev("()=>{ARC.ft=null;arcHalfSet(0);arcSubMenu(true)}");await pg.wait_for_timeout(300);await pg.screenshot(path="ftv/p2.png");await ev("()=>{arcSubMenu(false);ARC.tf[1]=20;arcFoul(1,ARC.P[1],'reach');for(let i=0;i<150;i++)arcStep(1/60)}");await pg.wait_for_timeout(1500);await pg.screenshot(path="ftv/p3.png")
        print("errs",errs);await b.close()
asyncio.run(main())
