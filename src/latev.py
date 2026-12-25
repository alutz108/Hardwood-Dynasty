import asyncio,re
from playwright.async_api import async_playwright
FAKE=re.search(r'FAKE="""(.*?)"""',open("padtest.py").read(),re.S).group(1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);errs=[]
        pg=await b.new_page(viewport={"width":1120,"height":630});pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]));ev=pg.evaluate
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600);await ev(FAKE)
        await ev("()=>{UI.show='off';PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Duke'),'A');UI.modal=null;render();conn();arcOpen(nextUserGame(),{mins:8});}");await pg.wait_for_timeout(5500)
        await ev("()=>{const A=ARC;A.gl.sc=.8;A.gl.hq=true;A.intro=0;A.showW=0;A.gl.cam=2;arcHalfSet(0);A.crossed=true;A.per=2;A.clock=13.6;A.shot=22;A.score=[61,64]}");await ev("()=>fr(6)");await pg.screenshot(path="rcv/l1.png")
        await ev("()=>{arcHalfSet(1);ARC.crossed=true;ARC.clock=24;ARC.shot=28;ARC.score=[61,63]}");await ev("()=>fr(6)");await pg.screenshot(path="rcv/l2.png")
        await ev("()=>bt(9)");await ev("()=>{ARC.pm={pg:'coach',i:2};arcPMDraw()}");await ev("()=>bt(15)");print(await ev("()=>JSON.stringify(ARC.lt)"));await pg.screenshot(path="rcv/l3.png");await ev("()=>{arcPM(false)}")
        # menus by pad to the new rows
        await ev("()=>{arcHalfSet(0);ARC.crossed=true;ARC.dm={r:0,o:true};arcDMenu(true);}");print("off menu",await ev("async()=>{ARC.dm.r=5;await bt(13);const r=ARC.dm.r;await bt(15);return r+' '+arcLT('o')}"));await ev("()=>arcDMenu(false)")
        print("foul up 3",await ev("""()=>{let k=0,n3=0;const A=ARC;for(let n=0;n<40;n++){A.ft=null;A.ibs=null;A.per=2;A.clock=6.5;A.score=[60,63];A.tf=[0,9];A.f3=undefined;A.pl&&arcPlEnd();arcHalfSet(0);A.crossed=true;A.state='live';A.shot=20;let i=0;for(;i<60*5&&A.state==='live'&&!A.ft;i++)arcStep(1/60);if(A.tf[1]>9)k++;}return k+'/40'}"""))
        print("errs",errs);await b.close()
asyncio.run(main())
