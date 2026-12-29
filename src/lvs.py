# lvs.py W H TAG TEAM : the new departures and portal screens
import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad";W,H,TAG,TM=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":W,"height":H});errs=[]
        pg.on("pageerror",lambda e:errs.append("PE "+str(e.stack)[:300]));pg.on("console",lambda m:errs.append("CE "+m.text[:300]) if m.type=="error" and "ERR_" not in m.text else None);ev=pg.evaluate
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        await ev("""async t=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(x=>x.name===t),'Andrew');UI.modal=null;save=()=>{};window.rr=render;render=()=>{};S.autoRec=true;let g=0;while(S.phase!=='off'&&g++<400){ALERTQ=[];simUntil(S.day);await 0;}
          const u=T(S.user),L=depth(u).filter(lvStay);[24,41].forEach((k,i)=>{const p=L[i];const f=()=>lvBoard().get(p.id)||200;for(let j=0;j<40;j++){LVB=null;if(f()>k)p.ovr++;else if(f()<k-8)p.ovr--;else break;p.pot=Math.max(p.pot,p.ovr);}});
          if(L[8]){L[8].mor=20;}advanceStep();S.fired=false;const sv=JSON.stringify(S);for(let j=0;j<60;j++){S=JSON.parse(sv);LVB=null;advanceStep();const u=T(S.user);if(u.roster.filter(p=>p.tst).length>=2&&S.dep.portal.length)break;}
          render=rr;ALERTQ=[];UI.modal=null;S.selSeen=true;const q=document.getElementById('studio');if(q)q.remove();document.body.style.overflow='';UI.tab='home';render();}""",TM)
        shot=lambda n:pg.screenshot(path=f"{O}/{TAG}_{n}.png")
        await pg.wait_for_timeout(900)
        await ev("()=>{S.selSeen=true;ALERTQ=[];try{stClose&&stClose()}catch(e){}document.querySelectorAll('#studio,.nt,.ntr').forEach(x=>x.remove());document.body.style.overflow='';UI.modal=null;render()}");await pg.wait_for_timeout(400);await shot("dep");print(errs[:3],await ev("()=>[S.step,T(S.user).roster.filter(p=>p.tst).map(p=>p.ln+p.tst)]"));errs.clear()
        await pg.click('[data-act="lvtalk"]');await pg.wait_for_timeout(500);await shot("dep2");print(errs[:3])
        await ev("()=>{const p=T(S.user).roster.find(p=>p.tst);openPlayer(p.id)}");await pg.wait_for_timeout(600);await shot("prof");await ev("()=>{UI.modal=null;render()}")
        await pg.click('.btn.pri[data-act="step"],[data-act="step"]');await pg.wait_for_timeout(700);await shot("por");print(errs[:3],await ev("()=>[S.step,S.dep.back,S.stories.slice(0,4).map(s=>s.h),(S.inbox||[]).slice(0,4).map(s=>s.t)]"))
        await ev("()=>{if(cxOn())cxGo('recruit|rec|portal');else{UI.tab='recruit';UI.seg.rec='portal';render()}}");await pg.wait_for_timeout(500);await shot("por2");print(errs[:3])
        await ev("async()=>{S.fired=false;while(S.phase==='off'){advanceStep()}ALERTQ=[];UI.modal=null;if(cxOn())cxGo('recruit|rec|portal')}");await pg.wait_for_timeout(500);await shot("who");print(errs[:3])
        await ev("()=>{if(cxOn())cxGo('roster')}");await pg.wait_for_timeout(500);await shot("ros");print(errs[:3]);await b.close()
asyncio.run(main())
