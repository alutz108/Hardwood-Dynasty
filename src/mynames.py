import asyncio,sys
from playwright.async_api import async_playwright
import json
N=json.load(open("/tmp/claude-0/s/262365429612/scratchpad/mynames2.json"))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(400)
        r=await pg.evaluate("""N=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');const M={},un=[],o={};N.forEach(f=>{const w=lgEvWho(f)||lgWho(f);if(!w.n)un.push([f,w.g||lgNear(w.base)]);else{(M[w.n]=M[w.n]||[]).push(f);const nk=(NICKS[w.n]||'').toLowerCase().replace(/[^a-z]/g,''),ff=f.toLowerCase().replace(/[^a-z]/g,'');if(nk&&!ff.includes(nk))o[f]=w.n+' ('+NICKS[w.n]+')';}});return {n:N.length,got:Object.keys(M).length,ev:lgEvs().map(e=>[e.k,M[e.k]]).filter(x=>x[1]).map(x=>x[0].slice(3)+' = '+x[1].join()),evmiss:lgEvs().filter(e=>!M[e.k]&&e.g!=='League tournaments').map(e=>e.n),un,two:Object.entries(M).filter(x=>x[1].length>1),nickdiff:o,miss:TEAMDEF.filter(t=>!M[t.name]).map(t=>t.name)};}""",N)
        for k,v in r.items():print(k,v)
        await b.close()
asyncio.run(main())
