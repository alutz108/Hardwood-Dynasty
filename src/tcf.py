# tcf.py FILE : a saved dynasty with the old team colors comes back with the right ones, and the four schools' kits
import asyncio,sys
from playwright.async_api import async_playwright
D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1280,"height":800});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(900)
        print(await pg.evaluate("""()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');const o={};const old={Iona:['6F2C91','FFB81C'],'Coppin State':['2E1A47','FFC72C'],Southern:['0033A0','FDD023'],'Purdue Fort Wayne':['003DA5','CFB991']};for(const n in old){const t=S.teams.find(x=>x.name===n);o[n+' new']=t.c1+' '+t.c2;t.c1=old[n][0];t.c2=old[n][1];}const s=JSON.parse(JSON.stringify(packSave?packSave(S):S));postLoad(s);for(const n in old){const t=S.teams.find(x=>x.name===n);o[n]=t.c1+' '+t.c2+' '+['h','a'].map(k=>{const q=kitOf(t,k);return JSON.stringify(q).slice(0,110)}).join(' // ');}o.v=['Pepperdine','Stetson','Youngstown State'].map(n=>venueOf(S.teams.find(t=>t.name===n)).nm);return JSON.stringify(o,null,1);}"""));await b.close()
asyncio.run(main())
