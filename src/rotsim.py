import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[];pg=await b.new_page(viewport={"width":1120,"height":800});pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600);ev=pg.evaluate
        await ev("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Drake'),'A');UI.modal=null;const d=playable(T(S.user)),P=rotGet();for(let k=0;k<10;k++){const s=d[0].id,o=d.slice(5,8).find(p=>!P[k].includes(p.id));if(k%2&&P[k].includes(s)&&o)P[k]=P[k].map(x=>x===s?o.id:x);}rotSave(P);render();}")
        print(await ev("()=>{const u=T(S.user),d=playable(u),m=minutesFor(u,d),P=rotGet();window._w=d.slice(0,9).map((p,i)=>[p.id,rotCnt(P,p.id)*4,Math.round(m[i])]);return JSON.stringify(_w)}"))
        for i in range(3):
            await pg.evaluate("()=>{const e=document.createElement('button');e.dataset.act='simmo';document.body.append(e);e.click();e.remove();}");await pg.wait_for_timeout(2500);await ev("()=>{UI.modal=null;UI.tab='rot';render()}")
            print(i,await ev("()=>{const u=T(S.user);return rec(u)+' plan '+!!(S.rot&&S.rot.pl)+' ok '+rotGet().every(c=>c.length===5&&new Set(c).size===5)+' mpg '+_w.map(w=>{const p=u.roster.find(p=>p.id===w[0]);return w[1]+'>'+(p.s.min/(p.s.g||1)).toFixed(0)}).join(' ')}"))
        print("grad",await ev("()=>{const u=T(S.user);u.roster.splice(0,4);DCACHE=null;return rotGet().every(c=>c.length===5&&new Set(c).size===5)&&rotView().length>500}"))
        print("errs",errs);await b.close()
asyncio.run(main())
