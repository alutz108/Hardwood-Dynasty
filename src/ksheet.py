# ksheet.py FILE OUT cols "Conf,Conf" or "@Team;Team" [kits] : uniforms side by side, a row per school
import asyncio,sys
from playwright.async_api import async_playwright
F,OUT,COL,Q=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4];KS=sys.argv[5] if len(sys.argv)>5 else "hacrxy";D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1980,"height":1000});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500)
        await pg.evaluate("""async([q,COL,KS])=>{TEAMDEF.forEach(realignTeam);await new Promise(r=>kitFonts(r));const L=q[0]==='@'?q.slice(1).split(';').map(n=>TEAMDEF.find(t=>t.name===n)||{name:'NO '+n,c1:'000000',c2:'ffffff'}):TEAMDEF.filter(t=>q.split(',').includes(t.conf));document.body.innerHTML='<div id=z style="display:grid;grid-template-columns:repeat('+COL+',1fr);gap:6px 14px;background:#6f7a86;padding:8px;font:bold 13px sans-serif;color:#fff;width:1960px"></div>';document.getElementById('z').innerHTML=L.map(t=>'<div>'+esc(t.name)+'<div style="display:grid;grid-template-columns:repeat('+KS.length+',1fr);gap:3px;font:10px sans-serif">'+[...KS].map(w=>KNM[w]&&kHas(t,w)?'<div style="text-align:center">'+kitPic(t,w,Math.floor(1960/COL/KS.length)-8)+'<br>'+esc(kNm(t,w))+'</div>':'<div></div>').join('')+'</div></div>').join('');}""",[Q,COL,KS]);await pg.wait_for_timeout(2500);await (await pg.query_selector("#z")).screenshot(path=D+OUT+".jpg",type="jpeg",quality=88);await b.close()
asyncio.run(main())
