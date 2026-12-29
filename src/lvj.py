# taking a new job, reloading in the middle of the offseason, and an old save sitting in the offseason
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        G="async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Dayton'),'A');S.autoRec=true;UI.modal=null;save=()=>{};render=()=>{};let g=0;while(S.phase!=='off'&&g++<400){ALERTQ=[];simUntil(S.day);await 0;}"
        await pg.goto("file:///home/claude/fo/base80_fo.html");await pg.wait_for_timeout(400)
        old=await pg.evaluate(G+"const o=[];S.fired=false;S.offers=[];advanceStep();o.push(JSON.stringify(S));advanceStep();o.push(JSON.stringify(S));advanceStep();o.push(JSON.stringify(S));return o;}")
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(400)
        print(await pg.evaluate(G+"""advanceStep();const sv=JSON.stringify(S),R0=[];for(let k=0;k<6;k++){S=JSON.parse(sv);S.fired=false;const old=S.user,to=S.vac.filter(i=>i!==old&&T(i).pr>70)[0]??S.vac.find(i=>i!==old);takeJob(to);const f=S.portal.filter(e=>e.fol===S.user);R0.push([T(old).name+'>'+T(to).name,'left old '+S.portal.filter(e=>e.from===old).length,'follow '+f.map(e=>e.p.ovr+' '+e.ask+' '+Math.round(portalChance(e)*100)+'% '+e.why).join('|'),'left new '+S.dep.portal.length]);
           S=JSON.parse(JSON.stringify(S));while(S.phase==='off')advanceStep();R0.push([S.year,T(S.user).roster.length,S.teams.filter(t=>t.fired||t.went!=null||t.mny).length,S.teams.flatMap(t=>t.roster).filter(p=>p.tst||p.nw).length,(S.drafts||[]).length]);}return JSON.stringify(R0,null,0).replace(/\\],/g,'],\\n');}"""))
        print(await pg.evaluate("""async(o)=>{const z=[];for(const s of o){S=JSON.parse(s);LVB=null;const st=S.step,d0=(S.drafts||[]).length;document.body.dataset.x='';lvDep();lvNews();while(S.phase==='off'){S.fired=false;S.offers=[];offseasonView();advanceStep();}z.push([st,S.year,(S.drafts||[]).length-d0,T(S.user).roster.length,Math.min(...S.teams.map(t=>t.roster.length)),Math.max(...S.teams.map(t=>t.roster.length))]);ALERTQ=[];simUntil(20);z.push(S.day)}return JSON.stringify(z)}""",old))
        await b.close()
asyncio.run(main())
