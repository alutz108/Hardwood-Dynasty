# does a theme night help too much? home win rate and margin, with and without, over a full season
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        print(await pg.evaluate("""()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');UI.modal=null;save=()=>{};const p0=JSON.stringify(thPlanAll());let g=0;while(S.day<=CONFN&&g++<200)simUntil(S.day);const p1=JSON.stringify(thPlanAll());const Z={};S.games.filter(g=>g.done&&!g.n&&g.d<=CONFN).forEach(g=>{const k=thKey(g)?'theme':'regular',z=Z[k]||(Z[k]={n:0,w:0,m:0,q:0});z.n++;z.w+=g.hs>g.as;z.m+=g.hs-g.as;z.q+=T(g.a).pr-T(g.h).pr;});Object.values(Z).forEach(z=>{z.w=+(z.w/z.n).toFixed(3);z.m=+(z.m/z.n).toFixed(1);z.q=+(z.q/z.n).toFixed(1)});const u=userGames().filter(g=>g.h===S.user&&!g.n).slice(0,9);u.forEach(g=>g.th='w');const e=u.map(g=>thEdge(g));return JSON.stringify([Z,'plan same all season',p0===p1,'user edges when overdone',e]);}"""))
        await b.close()
asyncio.run(main())
