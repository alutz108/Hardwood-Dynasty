import asyncio,sys,json,statistics as st
from playwright.async_api import async_playwright
JS="""()=>{const o=[];PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(0,'A');const go=(v,n)=>{const P=arPro(v),b=[P.lo,P.up,P.el,P.eu].join('/');const t0=performance.now();arFitCap(P,v,0);const dt=performance.now()-t0,y=Math.max(...['N','E','W'].map(k=>{const L=arSide(P,0,k);return L.length?L[L.length-1].y:0;}));const H=Math.max(P.h,y+13),B=arBd(v,P,H);o.push([n,v.nm,v.cap,P.real,b,[P.lo,P.up,P.el,P.eu].join('/'),Math.round(y),Math.round(H),P.st||'',dt.toFixed(0),B.t,B.y?[B.y,B.y0,B.y1,B.y+B.all].map(x=>Math.round(x)).join():'']);};S.teams.forEach(t=>go(venueOf(t),t.name));Object.entries(NV).forEach(([k,a])=>go({nm:a[0],city:a[1],cap:a[2],ty:a[3],yr:2000,t:null,neu:'NCAA Tournament',ev:null,raised:a[3]==='dome'},'*'+k));return o;}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(300);R=await pg.evaluate(JS);json.dump(R,open("seats2.json","w"));await b.close()
    T=[r for r in R if r[0][0]!="*"]
    for N,L in(("schools",T),("neutral",[r for r in R if r[0][0]=="*"])):
        e=[abs(r[3]/r[2]-1) for r in L];print(N,len(L),"within 1%",sum(x<=.01 for x in e),"within 3%",sum(x<=.03 for x in e),"within 10%",sum(x<=.1 for x in e),"median err %.3f"%st.median(e),"max ms",max(float(r[9]) for r in L))
    for r in sorted(R,key=lambda r:-abs(r[3]/r[2]-1))[:16]:print(r)
    print("tallest");[print(r) for r in sorted(R,key=lambda r:-r[6])[:12]]
    for r in R:
        if r[0] in("Duke","Kansas","Maryland","Kentucky","North Carolina","Syracuse","Indiana","UCLA","Gonzaga","Houston","Villanova","Louisville","BYU","Tennessee","Michigan State","Butler","UConn","New Mexico","Penn","Yale","Niagara","*fdet","*msg"):print(r)
asyncio.run(main())
