# a full season: draw the floor of every neutral-site game that comes up, check it, and list who hosts
import asyncio,sys
from playwright.async_api import async_playwright
JS="""async(n)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name===n),'A');await new Promise(r=>kitFonts(r));UI.modal=null;let k=0;const seen={},bad=[],T9=[];const look=()=>{for(const g of S.games){if(!g.n||seen[g.id])continue;seen[g.id]=1;try{const v=gameVenue(g),q=(g.ev||'-')+' @ '+v.nm+(v.t?' (home floor)':'');if(!seen[q]){seen[q]=1;const t0=performance.now();const f=g3Floor(v,null,2048);T9.push([q,Math.round(performance.now()-t0)]);if(!f.width)bad.push(q);if(v.ev)evLogo(document.createElement('canvas').getContext('2d'),v.ev,50,50,40);}}catch(e){bad.push((g.ev||'?')+' '+e.stack.slice(0,250));}}};look();while(S.phase==='season'&&k++<140){stepDay();look();}
return [S.phase,k,bad.slice(0,6),T9.map(x=>x[0]+' '+x[1]+'ms')];}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":900,"height":600});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600)
        r=await pg.evaluate(JS,sys.argv[1]);print(r[0],r[1],"bad",r[2]);print("\n".join(r[3]));await b.close()
asyncio.run(main())
