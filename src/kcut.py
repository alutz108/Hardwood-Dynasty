# the moments between plays: free throw, the crowd shot, a replay, the intro. kcut.py FILE OUT
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
src=open('/home/claude/fo/film.py').read();JS=src.split('JS="""')[1].split('"""')[0];D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":960,"height":540});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:500]));pg.on("console",lambda m:print("LOG",m.text[:300]) if m.type in("warning","error") and "ReadPix" not in m.text and "ERR_" not in m.text else None)
        await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};}");await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);await asyncio.wait_for(pg.evaluate(JS,["Maryland","Duke","0","41","1","",""]),90)
        I=[]
        async def sh(k):
            await pg.screenshot(path=D+"_kc.png",timeout=90000);I.append(Image.open(D+"_kc.png").convert("RGB"));print(k)
        await pg.evaluate("()=>{go(60);const A=ARC,q=A.P[A.ctrl];window.er='';try{arcFoul?0:0;}catch(e){}try{A.ft=null;const d=dirOf(0);}catch(e){}}")
        # a possession with the play going on, far side
        await pg.evaluate("()=>{ARC.gl.cam=6;go(40);shoot9();shoot9();}");await sh("classic wide")
        await pg.evaluate("()=>{const A=ARC,g=A.gl;g.cam=1;const C=g.stuP;if(C){A.cc={t:2,T:4.2,k:'stu',p:C,d:1};A.state='dead';}shoot9();shoot9();}");await sh("students");
        await pg.evaluate("()=>{ARC.cc=null;ARC.state='live';ARC.gl.cam=0;go(20);shoot9();shoot9();}");await sh("behind low")
        await pg.evaluate("()=>{const g=ARC.gl;for(let i=0;i<70;i++){go(1);g.n=0;g.hq=true;g3Draw(1/60);g.rpL=-99;}g.rpW=null;try{g.rp={f:40,rim:rimOf(0),d:dirOf(0)};g3Draw(1e-4);g.fade=0;g3Draw(1e-4);}catch(e){console.warn('rp '+e.stack);}}");await sh("replay")
        await pg.evaluate("()=>{ARC.gl.rp=null;ARC.gl.lap=false;ARC.gl.cam=7;go(20);shoot9();shoot9();}");await sh("full quality tv")
        await pg.evaluate("()=>{const A=ARC;UI.show='full';A.showW=0;A.gl.lap=true;showStart();const g=A.gl;const n=A.show.B.length;window.nb=n;}")
        for i in range(0,await pg.evaluate("()=>nb")):
            k=await pg.evaluate("i=>{const A=ARC,g=A.gl;if(A.show.i!==i)showBeat(i);const d=A.show.b.d;for(let k=0;k<2;k++){A.show.t=d*(k?.55:.5);A.show.T+=.05;g.fade=0;g3Draw(1/60);}A.show.t=d*.55;g.fade=0;g3Draw(1/60);return A.show.b.k+' '+(A.show.b.v||'');}",i);await sh(k)
            if len(I)>=12:break
        W,H=640,360;C=4;R=(len(I)+C-1)//C;S=Image.new("RGB",(W*C,H*R));[S.paste(im.resize((W,H)),(W*(k%C),H*(k//C))) for k,im in enumerate(I)];S.save(D+sys.argv[2]+".jpg",quality=88);await b.close()
asyncio.run(main())
