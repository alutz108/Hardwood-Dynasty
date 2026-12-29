# cxs.py W H TAG [days] [team] : a picture of every page
import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
W,H,TAG=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];D=int(sys.argv[4]) if len(sys.argv)>4 else 22;TM=sys.argv[5] if len(sys.argv)>5 else "Maryland";ONLY=sys.argv[6].split(",") if len(sys.argv)>6 else None
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":W,"height":H});errs=[]
        pg.on("pageerror",lambda e:errs.append("PE "+str(e.stack)[:300]));pg.on("console",lambda m:errs.append("CE "+m.text[:300]) if m.type=="error" and "fonts" not in m.text and "ERR_" not in m.text else None)
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        await pg.evaluate("([t,d])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(x=>x.name===t),'Andrew');UI.modal=null;save=()=>{};if(d)simUntil(d);ALERTQ=[];UI.modal=null;S.selSeen=true;const q=document.getElementById('studio');if(q)q.remove();document.body.style.overflow='';render()}",[TM,D]);await pg.wait_for_timeout(900)
        await pg.evaluate("()=>{ALERTQ=[];UI.modal=null;S.selSeen=true;const q=document.getElementById('studio');if(q)q.remove();document.body.style.overflow='';render()}")
        K=await pg.evaluate("()=>CXP.flatMap(p=>p[2].map(s=>s[0]))")
        for i,k in enumerate(K):
            if ONLY and k.split("|")[-1] not in ONLY:continue
            n=len(errs);await pg.evaluate("k=>{UI.modal=null;cxGo(k)}",k);await pg.wait_for_timeout(420)
            m=await pg.evaluate("()=>{const f=document.querySelector('.cx-f');if(!f)return 'NO FRAME';const o=[];document.querySelectorAll('.cx-m *').forEach(e=>{if(e.closest('svg')||!e.clientWidth)return;const s=getComputedStyle(e);if(e.scrollWidth>e.clientWidth+3&&s.overflowX==='visible'&&e.children.length===0&&e.textContent.trim())o.push(e.className+':'+e.textContent.slice(0,24));});return [document.querySelector('.cx-u .on').textContent,document.querySelector('.cx-u').scrollWidth>innerWidth?'TABS WIDE':'',document.querySelector('.cx-t').scrollWidth>innerWidth+2?'TOP WIDE':'',o.slice(0,4).join(' / ')].join(' | ')}")
            print(f"{i:02d}",k,m,errs[n:][:2]);await pg.screenshot(path=f"{O}/{TAG}_{i:02d}.png")
        await b.close()
asyncio.run(main())
