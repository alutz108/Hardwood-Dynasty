# schold.py NEW : dynasties saved by the last version open in this one, on opening day, mid-season and in the offseason; then the next fall
import asyncio,sys,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();a=await b.new_page();await a.goto("file:///home/claude/fo/base124_fo.html");await a.wait_for_timeout(600)
        SV=await a.evaluate("""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const o=[];for(const n of[0,9,60]){newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'C');UI.modal=null;for(let i=0;i<n&&S.phase==='season';i++){stepDay();UI.modal=null;if(i%8===7)await new Promise(r=>setTimeout(r,0));}o.push(JSON.stringify(packSave(S)));}return o}""")
        pg=await b.new_page(viewport={"width":1440,"height":900});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:500]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600)
        for i,s in enumerate(SV):
            print(["opening day","mid season","offseason"][i],await pg.evaluate("""async(t)=>{PROFILE={id:'p',name:'A'};postLoad(JSON.parse(t));const o=[S.phase,S.day,schOpen(),schPend(),S.inv];UI.seg.games='sched';for(const k of['home','games|games|sched','games|games|events','fin','board'])cxGo(k),o.push(document.querySelector('.cx-m').textContent.length>50&&!/snag|undefined|NaN/.test(document.querySelector('.cx-m').textContent));
              if(schOpen()){const L=userGames().filter(g=>g.d<12);o.push(L.map(g=>schWhy(g)?1:0).join(''));const g=L.find(g=>!schWhy(g));const y=schYes(g.d,'buy')[0];schBook(g.d,y.o.id,y);o.push(T(schOth(schAt(g.d,S.user),S.user)).name===y.o.name);}
              let n=0;while(S.phase==='season'&&n++<60){stepDay();UI.modal=null;if(n%8===7)await new Promise(r=>setTimeout(r,0));}n=0;while(S.phase==='off'&&n++<12){advanceStep();UI.modal=null;await new Promise(r=>setTimeout(r,0));}o.push(S.year,S.phase,S.day,S.inv&&S.inv.length,schSum().L.length,(S.inbox||[]).slice(0,3).map(x=>x.cat+': '+x.t));return o}""",s))
        # the gate on every way into the first game
        print(await pg.evaluate("""()=>{const o=[];S.inv=[{ev:S.mte[0].name,st:0}];for(const a of['arcade','play','watch','clgo','simto']){UI.modal=null;render();const b=document.createElement('button');b.dataset.act=a;b.dataset.v=10;document.querySelector('.cx-m').appendChild(b);b.click();o.push([a,S.day,!!ARC,(document.querySelector('.modal h3')||{}).textContent]);}S.inv[0].st=2;UI.modal=null;render();return o}"""))
        await b.close()
asyncio.run(main())
