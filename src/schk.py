# schk.py FILE : the schedule maker's rules, many seasons and schools
import asyncio,sys,json
from playwright.async_api import async_playwright
JS=r"""async()=>{const bad=[],out=[];const chk=(w)=>{const seen={};S.games.forEach((g,i)=>{if(g.id!==i)bad.push(w+' id '+i);if(g.h===g.a)bad.push(w+' self');for(const t of[g.h,g.a]){const k=g.d+'|'+t;if(seen[k])bad.push(w+' twice '+T(t).name+' d'+g.d);seen[k]=1;}if(!g.c&&!g.ev&&T(g.h).conf===T(g.a).conf)bad.push(w+' same league '+T(g.h).name+' '+T(g.a).name);});const p={};S.games.forEach(g=>{if(g.c||g.ev)return;const k=schKey(g.h,g.a);if(p[k])bad.push(w+' pair twice '+T(g.h).name+' '+T(g.a).name);p[k]=1;});
 S.mte.forEach(m=>{if(new Set(m.t).size!==8)bad.push(w+' field '+m.name);if(new Set(m.t.map(t=>T(t).conf)).size<8)bad.push(w+' conf dup '+m.name);m.g1.forEach(i=>{if(!G(i)||G(i).ev!==m.name||G(i).d!==4)bad.push(w+' g1 '+m.name);});m.t.forEach(t=>{[5,6].forEach(d=>{if(schAt(d,t))bad.push(w+' mte team also plays '+T(t).name);});});});
 const cnt=S.teams.map(t=>S.games.filter(g=>!g.c&&g.d<12&&(g.h===t.id||g.a===t.id)).length+(S.mte.some(m=>m.t.includes(t.id))?2:0));return [Math.min(...cnt),(cnt.reduce((a,b)=>a+b,0)/cnt.length).toFixed(2)];};
 const names=['Maryland','Duke','Dayton','Drake','Towson','Coppin State','Delaware','Gonzaga','Vermont','Le Moyne'];
 for(const n of names){PROFILE={id:'p',name:'A'};newGame(TEAMDEF.findIndex(t=>t.name===n),'C');UI.modal=null;const c0=chk(n+' start');const z=schSum();const e={n,c0,inv:S.inv.map(v=>v.ev).length,sos:z.s,q:z.q,hra:[z.h,z.a,z.n],fee:z.f,kinds:z.L.map(g=>g.k||(g.ev?'ev':'?')).join(' '),opp:z.L.map(g=>(g.n?'n ':g.h===S.user?'':'@')+T(schOth(g,S.user)).name+' '+teamOvr(T(schOth(g,S.user))).rk).join(', ')};
  // every kind, random dates
  for(let i=0;i<40;i++){const d=ri(0,11),g=schAt(d,S.user);if(g&&schWhy(g))continue;const k=SCT[ri(0,3)],L=schYes(d,k);if(L.length&&R()<.9){const o=pick(L);schBook(d,o.o.id,o);const g2=schAt(d,S.user);if(!g2||schOth(g2,S.user)!==o.o.id)bad.push(n+' not booked');}else if(schOff().length<3)schClear(d);}
  e.c1=chk(n+' edits');e.off=schOff().length;if(S.inv.length){schAccept(S.inv[0].ev);if(!schIn())bad.push(n+' not in');e.c2=chk(n+' accept');}
  for(const st of['tough','soft','balanced']){schAuto(st);const c=chk(n+' '+st),z=schSum();e[st]=[z.s,z.q,z.h,z.a,z.n,z.f,Math.round(z.L.reduce((a,g)=>a+T(schOth(g,S.user)).pr,0)/z.L.length)];}
  const yes=SCT.map(k=>schYes(8,k).length);e.yes=yes;out.push(e);await new Promise(r=>setTimeout(r,0));}
 return {bad:bad.slice(0,20),nb:bad.length,out};}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1440,"height":900});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:500]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600);await pg.evaluate("()=>TEAMDEF.forEach(realignTeam)")
        r=await pg.evaluate(JS);print("BAD",r["nb"],r["bad"])
        for e in r["out"]:print(json.dumps(e))
        await b.close()
asyncio.run(main())
