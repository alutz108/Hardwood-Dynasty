# an old dynasty (v121) opened in the new build
import asyncio,sys,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/base70_fo.html");await pg.wait_for_timeout(400)
        sv=await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');simUntil(30);return JSON.stringify(S);}")
        old=await pg.evaluate("()=>S.teams.map(t=>t.coach?[t.coach.off,t.coach.def]:0)")
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(400)
        print(await pg.evaluate("""([sv,old])=>{S=JSON.parse(sv);PROFILE={id:'p',name:'A'};UI.modal=null;STR={};calcStr();let same=0,chg=0,bad=0,ag=[0,0,0,0,0,0];S.teams.forEach((t,i)=>{if(!old[i])return;const s=styleOf(t);if(s.off===old[i][0]&&s.def===old[i][1])same++;else chg++;if(!CTY[s.off][s.def]||CTY[s.off][s.def][1]<.4)bad++;ag[agOf(t)]++;});render();const a=JSON.stringify(S.teams.map(t=>styleOf(t)));const u=[styleOf(T(S.user)),agOf(T(S.user)),ctOf(T(S.user))];simUntil(60);return JSON.stringify({same,chg,bad,ag,u,day:S.day,stable:a===JSON.stringify(S.teams.map(t=>styleOf(t)))});}""",[sv,old]))
        # quick play and the box scores
        print(await pg.evaluate("""()=>{const L={};S.teams.forEach(t=>{if(t.id===S.user)return;const k=agOf(t),P=t.roster;const g=t.w+t.l;if(!g)return;const s=q=>P.reduce((a,p)=>a+(p.s[q]||0),0)/g;const z=L[k]||(L[k]={n:0,stl:0,pf:0,to:0,tpa:0});z.n++;['stl','pf','to','tpa'].forEach(q=>z[q]+=s(q));});Object.values(L).forEach(z=>['stl','pf','to','tpa'].forEach(q=>z[q]=+(z[q]/z.n).toFixed(1)));return JSON.stringify(L)}"""))
        await b.close()
asyncio.run(main())
