# what the leaders and rosters look like after a season
import asyncio,sys
from playwright.async_api import async_playwright
JS="""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');S.autoRec=true;UI.modal=null;save=()=>{};render=()=>{};const o=[];let g=0;while(S.phase!=='off'&&g++<400){ALERTQ=[];simUntil(S.day);await 0;}
const L=S.teams.flatMap(t=>t.roster.map(p=>[p,t])).filter(([p])=>p.s.g>=20),top=(k,f)=>L.slice().sort((a,b)=>f(b[0])-f(a[0])).slice(0,8).map(([p,t])=>f(p).toFixed(1)+' '+p.pos+' '+p.ovr+' '+p.arch).join(' | ');const pg=k=>p=>(p.s[k]||0)/p.s.g;
['pts','reb','ast','stl','blk','tpm'].forEach(k=>o.push(k+': '+top(k,pg(k))));const Q=L.filter(([p])=>p.s.tpa>=90),av=(a,f)=>a.reduce((x,e)=>x+f(e[0]),0)/a.length;o.push('3P% '+(L.reduce((a,[p])=>a+(p.s.tpm||0),0)/L.reduce((a,[p])=>a+(p.s.tpa||0),0)*100).toFixed(1)+' best '+Q.sort((a,b)=>b[0].s.tpm/b[0].s.tpa-a[0].s.tpm/a[0].s.tpa).slice(0,5).map(([p])=>(p.s.tpm/p.s.tpa*100).toFixed(1)).join(' ')+' FG% '+(L.reduce((a,[p])=>a+(p.s.fgm||0),0)/L.reduce((a,[p])=>a+(p.s.fga||0),0)*100).toFixed(1));
const u=T(S.user);o.push(depth(u).map(p=>`${p.fn} ${p.ln} ${p.pos} ${p.ovr} ${bodyTxt(p)} ${p.arch} ${lbOf&&p.lb} form ${formKey(p)} x ${XK.map(k=>k+p.x[k]).join(' ')} r ${p.r}`).join('\\n'));o.push('ovr drift '+S.teams.flatMap(t=>t.roster).filter(p=>calcOvr(p)!==p.ovr).length);return o.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);await pg.evaluate("()=>{if(typeof lbOf==='undefined')window.lbOf=()=>null}");print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
