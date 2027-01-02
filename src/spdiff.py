import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();R=[]
        for f in ("base116_fo.html","base117_fo.html"):
            pg=await b.new_page();await pg.goto("file:///home/claude/fo/"+f);await pg.wait_for_timeout(600);R.append(await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(0,'C');return Object.fromEntries(S.teams.map(t=>[t.name,[t.conf,lgSpot(t,ctSpec(t).cb)]]))}"))
        D={}
        for t,(c,s) in R[1].items():
            if R[0][t][1]!=s:D.setdefault(c,[]).append(t+" "+R[0][t][1]+">"+s)
        print(sum(map(len,D.values())));[print(c,len(v),v) for c,v in D.items()];await b.close()
asyncio.run(main())
