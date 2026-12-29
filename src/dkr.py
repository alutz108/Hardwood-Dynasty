import asyncio,sys
from playwright.async_api import async_playwright
d=open('/home/claude/hardwood-dynasty/hardwood-rosters-2026-27.json').read()
JS="""async(d)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);preRosters(JSON.parse(d));const f=n=>TEAMDEF.findIndex(t=>t.name===n);newGame(f('Maryland'),'A');const RK=[73,62,60,56,54],rl=(i,p)=>dkJ(X(p).dnk,htOf(p))>=45;const N=['PG','SG','SF','PF','C'],o=[];const top=new Set(S.teams.slice().sort((a,b)=>b.pr-a.pr).slice(0,80).map(t=>t.id));for(const [lab,F] of [['all',t=>1],['best 80',t=>top.has(t.id)],['Maryland',t=>t.name==='Maryland'],['Georgia Tech',t=>t.name==='Georgia Tech']]){for(let i=0;i<5;i++){const L=S.teams.filter(F).map(t=>arcFive(t)[i]).filter(Boolean),a=L.map(p=>X(p).dnk).sort((x,y)=>x-y),h=L.map(p=>p.ht||0);const ok=L.filter(p=>rl(i,p)).length;o.push(lab+' '+N[i]+' n'+L.length+' dunk '+[.1,.25,.5,.75,.9].map(q=>a[Math.floor(q*(a.length-1))]).join('/')+' avg ht '+(h.reduce((x,y)=>x+y,0)/h.length).toFixed(1)+' can now '+Math.round(ok/L.length*100)+'%');}}return o.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(JS,d));await b.close()
asyncio.run(main())
