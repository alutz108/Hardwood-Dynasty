# th.py HOME AWAY theme[,theme...] tag [user=home|away]
import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
H,AW,TH,TAG=sys.argv[1:5];US=sys.argv[5] if len(sys.argv)>5 else "home"
async def main():
    async with async_playwright() as p:
        for th in TH.split(","):
            b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]));ev=pg.evaluate
            await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600)
            r=await ev("""([H,A,th,us])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const ix=n=>TEAMDEF.findIndex(t=>t.name===n);newGame(ix(us==='home'?H:A),'L');UI.modal=null;const g=userGames().find(g=>!g.n&&(us==='home'?g.h===S.user:g.a===S.user));g.h=ix(H);g.a=ix(A);g.th=th==='0'?'':th;S.day=g.d;UI.show='off';UI.kit=null;UI.kit2=null;render();arcSetup();const k=kitPair(T(S.user),T(us==='home'?g.a:g.h),us==='home',g);return [thOf(g)&&thOf(g).n,k.map(x=>x.t.name+' '+x.w)]}""",[H,AW,th,US]);print(th,r)
            await pg.click('[data-act=arcgo]');await pg.wait_for_timeout(9000)
            print(await ev("()=>{const A=ARC;return [A.gl&&A.gl.lost,A.th&&A.th.n,(A.gl.fans||[]).length,A.gl.crowdN,kitPick().map(k=>k.w).join()]}"))
            await pg.screenshot(path=f"{O}/{TAG}_{th}.png");await b.close()
asyncio.run(main())
