import asyncio,re
from playwright.async_api import async_playwright
from PIL import Image
src=open('/home/claude/fo/padtest.py').read();FAKE=re.search(r'FAKE="""(.*?)"""',src,re.S).group(1);O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1440,"height":810})
        pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);await pg.evaluate(FAKE);ev=pg.evaluate;I=[]
        await ev("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'Andrew');UI.modal=null;UI.show='off';lsSet('hdQkN','2');render();conn();gpMode(true);window.arcLoop=()=>{};}")
        K=await ev("()=>Object.keys(TVN)");print(K)
        for i,k in enumerate(K):
            await ev("""async([k,i])=>{if(ARC)arcClose();UI.tv9=k;const g=userGames().find(g=>g.h===S.user&&!g.n);arcOpen(g,{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,100);f();});const A=ARC;A.intro=0;A.showW=0;A.gl.cam=[6,5,3,7][i%4];A.gl.sc=.6;arcHalfSet(i%2);A.state='live';A.crossed=true;A.score=[41,38];for(let j=0;j<20;j++){arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);A.gl.dt=1/60;g3Cam(1/60);}A.gl.fade=0;qkHit('u');g3Draw(1e-4);g3Draw(1e-4);}""",[k,i])
            await pg.wait_for_timeout(250);await pg.screenshot(path=O+"/t.png");I.append(Image.open(O+"/t.png").convert("RGB").resize((960,540)))
        n=len(I);S=Image.new("RGB",(1920,540*((n+1)//2)));[S.paste(im,(960*(j%2),540*(j//2))) for j,im in enumerate(I)];S.save(O+"/dpv.jpg",quality=85);await b.close()
asyncio.run(main())
