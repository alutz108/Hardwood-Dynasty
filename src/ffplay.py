# the new floors in the game: TV corner camera, baseline camera, and the wide shot
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
D="/tmp/claude-0/s/262365429612/scratchpad/";KS=sys.argv[3].split(",")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);I=[]
        for k in KS:
            pg=await b.new_page(viewport={"width":960,"height":540});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(300)
            await pg.evaluate("""async(k)=>{let sd=11;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');UI.modal=null;SFX.on=false;render();window.arcLoop=()=>{};const g=addGame(41,21,9,{n:1,ev:'Exhibition'});g.qv={v:k,p:'',fl:'f:'+k};arcOpen(g,{mins:8});const A=ARC;await new Promise(r=>{const f=()=>A.gl&&A.gl.hp?r():setTimeout(f,60);f();});await new Promise(r=>setTimeout(r,2200));A.show=null;A.showW=0;A.intro=0;A.state='live';A.gl.lap=false;arcHalfSet(0);window.sh=c=>{A.gl.cam=c;A.gl.fade=1;for(let i=0;i<50;i++){arcStep(1/60);g3Dunk(1/60);if(A.show)A.show=null;if(i>38){A.gl.fade=0;g3Draw(1/60);}}};}""",k)
            for c in (7,0,1):
                await pg.evaluate("c=>sh(c)",c);await pg.screenshot(path=D+"_q.png");I.append(Image.open(D+"_q.png").convert("RGB"))
            await pg.close()
        M=Image.new("RGB",(960*3,540*len(KS)));[M.paste(im,(960*(i%3),540*(i//3))) for i,im in enumerate(I)];M.resize((2160,405*len(KS))).save(D+sys.argv[2],quality=86);await b.close()
asyncio.run(main())
