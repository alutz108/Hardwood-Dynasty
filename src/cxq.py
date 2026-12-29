# cxq.py TAG TEAM  : later in the year. day marks and offseason steps, a few pages each
import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad";TAG,TM=sys.argv[1],sys.argv[2]
P=[("feb",25,["home","recruit|rec|board","recruit|rec|com","recruit|rec|cls","games|games|events","inbox","games|games|sched"]),("mar",36,["home","games|games|bracket","cal"]),("ncaa",40,["home","games|games|bracket","rank|rank|aw"])]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1440,"height":810});errs=[]
        pg.on("pageerror",lambda e:errs.append("PE "+str(e.stack)[:300]));pg.on("console",lambda m:errs.append("CE "+m.text[:300]) if m.type=="error" and "ERR_" not in m.text else None);ev=pg.evaluate
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        await ev("""t=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(x=>x.name===t),'Andrew');UI.modal=null;save=()=>{};window.clr=()=>{ALERTQ=[];UI.modal=null;S.selSeen=true;const q=document.getElementById('studio');if(q)q.remove();document.body.style.overflow='';};
         S.recruits.filter(r=>r.st>=3&&pullOf(r)>.8).slice(0,6).forEach(r=>{r.off=1;r.int=70});}""",TM)
        async def shot(n,k):
            await ev("k=>{clr();cxGo(k)}",k);await pg.wait_for_timeout(350);e=errs[:];errs.clear();print(n,k,await ev("()=>document.querySelector('.cx-u .on')?.textContent"),e[:2]);await pg.screenshot(path=f"{O}/{TAG}_{n}_{k.split('|')[-1]}.png")
        async def to(d):
            for _ in range(60):
                r=await ev("d=>{clr();let g=0;const t=performance.now();while(S.phase==='season'&&S.day<=d&&g++<40&&performance.now()-t<4000){ALERTQ=[];S.selSeen=true;simUntil(S.day);}return [S.day,S.phase]}",d);await pg.wait_for_timeout(120)
                if r[1]!='season' or r[0]>d:break
            await ev("()=>{const q=document.querySelectorAll('#studio,.nt,.ntr');q.forEach(x=>x.remove());clr();render()}");return r
        for n,d,ks in P:
            print(n,await to(d))
            for k in ks:await shot(n,k)
        print("off",await to(60))
        for st in range(7):
            s=await ev("()=>[S.phase,S.step]")
            if s[0]!="off":break
            await shot(f"o{s[1]}","home")
            if s[1]==3:
                for k in ("recruit|rec|portal","recruit|rec|board"):await shot("o3",k)
            if s[1]==5:await shot("o5","staff")
            if s[1]==1 and await ev("()=>S.fired"):await ev("()=>{takeJob(S.offers[0]);S.fired=false}")
            await ev("()=>{advanceStep()}");await pg.wait_for_timeout(300);await ev("()=>{clr();render()}")
        print(await ev("()=>[S.phase,S.step,S.day,S.year]"));await shot("new","home");await b.close()
asyncio.run(main())
