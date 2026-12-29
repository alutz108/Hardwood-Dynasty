import asyncio,sys
from playwright.async_api import async_playwright
JS="""()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');const o={};for(const P of POS){const L=S.teams.flatMap(t=>t.roster).filter(p=>p.pos===P);S.recruits.filter(p=>p.pos===P).forEach(p=>L.push(p));const m={},n=L.length;L.forEach(p=>X(p));XK.forEach(k=>{const d=L.map(p=>p.x[k]-(k==='ft'?0:p.ovr)),a=d.reduce((x,y)=>x+y,0)/n;m[k]=[+a.toFixed(1),+Math.sqrt(d.reduce((x,y)=>x+(y-a)**2,0)/n).toFixed(1)];});const r=[0,1,2,3,4].map(i=>+(L.reduce((a,p)=>a+p.r[i]-p.ovr,0)/n).toFixed(1));o[P]={n,ovr:+(L.reduce((a,p)=>a+p.ovr,0)/n).toFixed(1),r,m,ht:+(L.reduce((a,p)=>a+p.ht,0)/n).toFixed(1),wt:+(L.reduce((a,p)=>a+bodyOf(p).wt,0)/n).toFixed(0),hts:Object.entries(L.reduce((a,p)=>(a[p.ht]=(a[p.ht]||0)+1,a),{})).map(e=>e.join(':')).join(' ')};}
 const cnt={};S.teams.flatMap(t=>t.roster).forEach(p=>skillsOf(p).forEach(s=>cnt[s.k+s.t]=(cnt[s.k+s.t]||0)+1));o.sk=cnt;const f={};S.teams.flatMap(t=>t.roster).forEach(p=>{const k=formKey(p);f[k]=(f[k]||0)+1});o.f=f;return JSON.stringify(o,null,0).replace(/"([GWB])":/g,'\\n$1: ');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
