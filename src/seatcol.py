import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(400)
        r=await pg.evaluate("""()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(0,'A');return S.teams.map(t=>{const v=venueOf(t),h1=t.c1,h2=t.c2,hc=lum(h1)>.85?h2:h1,P=arPro(v);const k=x=>x==='w'?'wood':x==='a'?'alum':x==='c1'?hc:x==='c2'?h2:x;const Q=arFitCap(P,v,0)||P;return t.name+' | '+v.nm+' | '+v.cap+' | '+P.b+' lo'+P.lo+' up'+P.up+' el'+P.el+' eu'+P.eu+' cor'+(P.cor||0)+' box'+(P.box||0)+' | '+k(P.se)+' / '+k(P.su)+' | '+(ARX[t.name]?'spec':ARX[v.nm]?'bld':'')+' '+(P.real||'');})}""")
        open("/tmp/claude-0/s/262365429612/scratchpad/seatcol.txt","w").write("\n".join(r));await b.close()
asyncio.run(main())
