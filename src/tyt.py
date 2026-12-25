import asyncio
from playwright.async_api import async_playwright
SIM=open('selt.py').read().split('SIM="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1536,"height":1152});pg.on("pageerror",lambda e:print("ERR",str(e)[:400]));pg.on("console",lambda m:print("LOG",m.text[:200]) if m.type=="warning" else None)
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(400);print(await pg.evaluate(SIM,"Maryland"))
        print(await pg.evaluate("""()=>{const o=[];for(let y=2027;y<2042;y++){const s=ncSites(y);o.push(y+' | '+s.r.map(k=>NV[k][1].split(',')[0]).join(', ')+' | FF '+NV[s.f][1].split(',')[0]+' | '+s.o.map(k=>NV[k][1].split(',')[0]).join(', '));}
         const N=S.ncaa,P=ncPods();for(let r=0;r<4;r++)o.push(RNAME[r]+': '+[0,1,2,3].map(p=>{const i=[0,2,2,2][p];const e=N.reg[r][p*4+i];return (e<0?'FF':T(e).name)+' > '+NV[P[r][p]][1].split(',')[0];}).join(' ; '));
         while(S.phase==='season'&&S.day<=LAST){try{stepDay();}catch(e){o.push('step '+e);break;}}
         const m={};S.games.filter(g=>g.n).forEach(g=>{const v=gameVenue(g),k=g.ev.replace(/NCAA (East|West|South|Midwest)/,'NCAA rd'+g.rd);(m[k]=m[k]||new Set()).add(v.nm+' '+v.city+' ['+(evTitle(g)||'none')+']');});for(const k in m)o.push(k+': '+[...m[k]].slice(0,9).join(' / '));
         /* nobody at home */let hm=0;S.games.filter(g=>g.n&&/NCAA/.test(g.ev)).forEach(g=>[g.h,g.a].forEach(t=>{if(gameVenue(g).nm===venueOf(T(t)).nm)hm++;}));o.push('ncaa home games '+hm);return o.join('\\n');}"""))
        await pg.evaluate("""async()=>{await new Promise(r=>kitFonts(r));const L=[],f=(q)=>S.games.find(q);const want=[g=>/^NCAA/.test(g.ev)&&g.rd===0,g=>/^NCAA/.test(g.ev)&&g.rd===2&&g.reg===0,g=>/^NCAA/.test(g.ev)&&g.rd===3&&g.reg===2,g=>g.ev==='NCAA Final Four',g=>g.ev==='Big Ten Tournament',g=>g.ev==='SEC Tournament',g=>g.ev==='Ivy League Tournament',g=>g.ev==='Big East Tournament',g=>/Maui/.test(g.ev),g=>/Atlantis/.test(g.ev),g=>/Players/.test(g.ev),g=>/Las Vegas/.test(g.ev),g=>/Events Inv/.test(g.ev),g=>/Charleston/.test(g.ev),g=>/Arizona/.test(g.ev),g=>/Baha/.test(g.ev)].map(f);
          document.body.innerHTML='<div id=x style="display:grid;grid-template-columns:repeat(4,384px);background:#111;color:#fff;font:13px sans-serif"></div>';for(const g of want){const d=document.createElement('div');if(!g){d.textContent='missing';x.appendChild(d);continue;}const v=gameVenue(g),c=g3Floor(v,null,1024);c.style.width='380px';d.appendChild(c);const t=document.createElement('div');t.textContent=v.nm+' - '+v.city;d.appendChild(t);x.appendChild(d);}}""")
        await pg.wait_for_timeout(500);await pg.screenshot(path="tvo/fl.png",full_page=True);await b.close()
asyncio.run(main())
