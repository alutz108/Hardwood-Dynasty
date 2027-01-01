# tour.py FILE OUT "Team" WxH COLS [home?] : one picture from each stop of the building tour, with its captions
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
F,OUT,TS=sys.argv[1],sys.argv[2],sys.argv[3].split(";");W,H=(int(x) for x in sys.argv[4].split("x"));COL=int(sys.argv[5]);D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);I=[]
        for t in TS:
            pg=await b.new_page(viewport={"width":W,"height":H});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]));pg.on("console",lambda m:print("CON",m.text[:200]) if m.type in("error","warning") and "ERR_" not in m.text and "GL Driver" not in m.text else None)
            await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(300)
            n=await pg.evaluate("""async t=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(0,'A');UI.modal=null;render();SFX.on=false;const L0=window.arcLoop;window.arcLoop=()=>{};let id=TEAMDEF.findIndex(x=>x.name===t);if(t[0]==='*'){const a=NV[t.slice(1)],dm=a[3]==='dome';id=1;window.gameVenue=()=>({nm:a[0],city:a[1],cap:a[2],ty:a[3],yr:2000,t:null,neu:dm?'Final Four':'NCAA Tournament',raised:dm,ev:null});}arTour(id);if(t[0]==='*')ARC.vn=gameVenue();const A=ARC;await new Promise(r=>{const f=()=>A.gl&&A.gl.hp?r():setTimeout(f,60);f();});kitFonts();await new Promise(r=>setTimeout(r,900));A.showW=0;showStart();A.gl.lap=true;return A.show.B.length;}""",t)
            for i in range(n):
                r=await pg.evaluate("""i=>{const A=ARC,g=A.gl;if(A.show.i!==i)showBeat(i);const d=A.show.b.d;for(let k=0;k<2;k++){A.show.t=d*(k?.55:.5);A.show.T+=.05;g.fade=0;g3Draw(1/60);}A.show.t=d*.55;g.fade=0;g3Draw(1/60);return [A.show.b.v,g.eye.map(x=>+x.toFixed(0)).join(),g.ceil.n,g.stat.n,g.jq.n,g.fansM].join(' ')}""",i);print(t,r)
                f=D+"_t"+OUT+".jpg";await pg.screenshot(path=f,type="jpeg",quality=90,timeout=90000);I.append(Image.open(f).convert("RGB"))
            await pg.close()
        R=(len(I)+COL-1)//COL;M=Image.new("RGB",(W*COL,H*R));[M.paste(im,(W*(k%COL),H*(k//COL))) for k,im in enumerate(I)];M.save(D+OUT+".jpg",quality=86);await b.close();print("ok",M.size)
asyncio.run(main())
