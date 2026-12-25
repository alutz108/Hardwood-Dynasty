import asyncio,sys
from playwright.async_api import async_playwright
TEAM=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]) if len(sys.argv)>3 else 1280;H=int(sys.argv[4]) if len(sys.argv)>4 else 720;MAX=int(sys.argv[5]) if len(sys.argv)>5 else 99
SIM="""(n)=>{PROFILE={id:'p',name:'Andrew'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name===n),'Andrew');UI.modal=null;let k=0;while(!S.ncaa&&k++<60)stepDay();return [S.day,S.phase,!!S.ncaa,rec(T(S.user)),S.ncaa&&S.ncaa.seed[S.user]].join(' | ');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":W,"height":H});errs=[]
        pg.on("pageerror",lambda e:(errs.append(1),print("ERR",str(e)[:500])));pg.on("console",lambda m:print("LOG",m.text[:300]) if m.type in("error","warning") and "fonts" not in m.text and "ERR_" not in m.text and "GL Driver" not in m.text else None)
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(SIM,TEAM))
        for i in range(60):
            if await pg.evaluate("()=>!!S.ncaa"): break
            await pg.wait_for_timeout(1000)
        print(await pg.evaluate("()=>[S.day,!!S.ncaa,rec(T(S.user)),S.ncaa&&S.ncaa.seed[S.user]].join(' | ')"))
        await pg.evaluate("()=>{UI.modal=null;render();stuOpen(window.KD||'sel');}");await pg.wait_for_function("()=>window.STU3&&(STU&&STU.v3)||document.querySelector('.stuDesk')" if 0 else "()=>STU",timeout=60000)
        n=await pg.evaluate("()=>{cancelAnimationFrame(STU.raf);window.raf0=requestAnimationFrame;window.requestAnimationFrame=()=>0;window.vt=STU.last;window.adv=(s,st)=>{for(let i=0;i<s/(st||.1);i++){vt+=(st||.1)*1000;STU.ft=16;const d=STU3.draw;ssTick(vt);}};return STU.v3?STU.beats.length:'old show';}");print('beats',n);print(await pg.evaluate("()=>['.ss3','.ssV','#studio'].map(q=>JSON.stringify(document.querySelector(q).getBoundingClientRect())+STU.G.cv.height).join(' ')"))
        seen={};k=0
        if n!='old show':
          for i in range(n):
            t=await pg.evaluate("(i)=>{ssGo(i);return [STU.sn,STU.b.scr&&STU.b.scr.type,STU.b.sp,STU.b.t].join('|')}",i)
            key=t.split('|')[0]+t.split('|')[1]
            if seen.get(key,0)>=(1): continue
            seen[key]=seen.get(key,0)+1;k+=1
            if k>MAX: break
            await pg.evaluate("()=>{STU.q=1;const q=STU3.draw;const o=STU.sp;adv(.05,.05);STU.ch=0;STU.b.wait9=1;{const D0=STU3.draw;STU3.draw=()=>{};adv(4.6,.05);STU3.draw=D0;STU.speed=1;adv(.1,.05);};}");await pg.wait_for_timeout(420);await pg.screenshot(path=f"{OUT}/{k:02d}.png");print(k,i,t[:140],flush=True)
        print("errs",len(errs));print(await pg.evaluate("()=>{const o=[];ssTap(1);o.push(STU.i);window.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowLeft'}));o.push(STU.i);ssGo(999);o.push(STU.done);const z=document.querySelector('[data-s=bracket]');z&&z.click();o.push(!!STU,!!document.getElementById('studio'),UI.tab,UI.seg.games);stuOpenOld('sel');o.push(!!document.querySelector('.stuDesk'));stuClose(true);return o.join()}"));await b.close()
asyncio.run(main())
