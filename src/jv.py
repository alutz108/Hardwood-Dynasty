import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();E=[];pg.on("pageerror",lambda e:E.append(str(e)[:200]));await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(400)
        print(await pg.evaluate("""()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const o=[],dup=[];for(let i=0;i<12;i++){newGame(21,'A');if(i){S.year=2026+i;S.games=[];S.mte=[];buildSchedule();}const J=S.games.filter(g=>g.ev==='Jimmy V Classic');o.push(S.year+': '+J.map(g=>T(g.h).name+'-'+T(g.a).name+' '+dateOf(g.d)+' @ '+gameVenue(g).nm).join(' | '));const c={};S.games.forEach(g=>{[g.h,g.a].forEach(x=>{const k=x+'/'+g.d;c[k]=(c[k]||0)+1;});});if(Object.values(c).some(n=>n>1))dup.push(S.year);}newGame(21,'A');return [o,dup,rivalOf(S.teams.find(t=>t.name==='Houston'))&&rivalOf(S.teams.find(t=>t.name==='Houston')).name,S.teams.map(t=>S.games.filter(g=>g.h===t.id||g.a===t.id).length).reduce((a,b)=>[Math.min(a[0],b),Math.max(a[1],b)],[99,0])];}"""),E);await b.close()
asyncio.run(main())
