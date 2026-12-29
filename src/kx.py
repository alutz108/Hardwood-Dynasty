import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
SETS={"a":["Maryland","Duke","North Carolina","Kentucky","Kansas","Michigan","Michigan State","Indiana","Tennessee","UCLA"],
"b":["UConn","Creighton","Iowa","Louisville","Purdue","Texas Tech","Florida","Georgetown","Gonzaga","Texas"],
"c":["Alabama","Arizona","Arkansas","Auburn","Baylor","BYU","Cincinnati","Clemson","Colorado","Georgia Tech","Houston","Illinois"],
"d":["LSU","Marquette","Memphis","Miami","Minnesota","Missouri","Nebraska","NC State","Northwestern","Notre Dame","Ohio State","Oklahoma State"],
"e":["Ole Miss","Oregon","Penn State","Pittsburgh","Providence","Rutgers","St. John's","Stanford","Syracuse","UNLV","USC","Villanova"],
"f":["Virginia","Wake Forest","Washington","West Virginia","Wisconsin","Xavier","Vanderbilt","TCU","Towson","VCU","Wichita State","Yale"]}
async def main():
    ks=sys.argv[1].split(",")
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1500,"height":900});pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);await pg.evaluate("()=>TEAMDEF.forEach(realignTeam)")
        for k in ks:
            if k.startswith("rnd"):T=await pg.evaluate("n=>{const o=[];TEAMDEF.filter(t=>!KD[t.name]).forEach((t,i)=>{if(i%20===n)o.push(t.name)});return o.slice(0,12)}",int(k[3:]))
            else:T=SETS[k]
            n=await pg.evaluate("""T=>{document.body.innerHTML='<div id=x style="background:#3b4350;color:#fff;font:600 13px Arial;display:grid;grid-template-columns:repeat(2,1fr);gap:14px;padding:12px;width:1476px">'+T.map(n=>{const t=TEAMDEF.find(t=>t.name===n);return `<div><div>${n}</div><div style="display:grid;grid-template-columns:repeat(9,1fr);gap:3px">${["h","a","c","x","r","o","w","b","p"].map(w=>`<div style="text-align:center">${kHas(t,w)?kitPic(t,w,76):""}<div style="font-size:9px">${kNm(t,w)}</div></div>`).join("")}</div></div>`}).join('')+'</div>';return T.length}""",T)
            await pg.wait_for_timeout(1500);e=await pg.query_selector("#x");await e.screenshot(path=f"{O}/kx_{k}.png");print(k,n)
        await b.close()
asyncio.run(main())
