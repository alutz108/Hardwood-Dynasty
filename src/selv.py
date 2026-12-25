import asyncio,subprocess,os,sys
from playwright.async_api import async_playwright
exec(open('selt.py').read().split('async def main')[0].split('TEAM=')[0]);SIM=open('selt.py').read().split('SIM="""')[1].split('"""')[0]
OUT=sys.argv[1];FPS=20;os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        for k in range(6):
            t=await pg.evaluate(SIM,"Duke")
            if t.split('|')[-1].strip() not in('','None'): break
        print(t);await pg.evaluate("()=>{UI.modal=null;render();stuOpen('sel');}");await pg.wait_for_function("()=>STU",timeout=60000);await pg.wait_for_timeout(300)
        await pg.evaluate("""()=>{cancelAnimationFrame(STU.raf);window.requestAnimationFrame=()=>0;window.vt=STU.last;document.querySelector('.ssC').style.display='none';window.fr=ms=>{vt+=ms;STU.ft=16;STU.q=1;ssTick(vt);document.getAnimations().forEach(a=>{a.pause();a.currentTime=(a.currentTime||0)+0;if(!a.t0)a.t0=1;a.currentTime=(a.ct=(a.ct||0)+ms);});};}""")
        n=0
        idx=await pg.evaluate("()=>{const B=STU.beats,y=B.findIndex(b=>b.scr&&b.scr.type==='you'),r=B.findIndex((b,i)=>b.scr&&b.scr.type==='region'&&i<y&&i>y-2);return [0,1,2,3,4,r,y,y+1,y+2,B.findIndex(b=>b.scr&&b.scr.type==='picks')+1,B.length-1]}");print(idx)
        for q,i in enumerate(idx):
            if q and i!=idx[q-1]+1 or q==0: await pg.evaluate("(i)=>ssGo(i)",i)
            for f in range(FPS*(11 if q==5 else 9)):
                await pg.evaluate("(m)=>fr(m)",1000/FPS)
                if await pg.evaluate("(i)=>STU.i!==i",i): break
                await pg.screenshot(path=f"{OUT}/{n:05d}.jpg",type="jpeg",quality=90);n+=1
            print(q,i,n,flush=True)
        await b.close()
asyncio.run(main())
