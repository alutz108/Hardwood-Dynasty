import asyncio,sys
from playwright.async_api import async_playwright
JS="""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');S.autoRec=true;UI.modal=null;save=()=>{};render=()=>{};const out=[];
for(let y=0;y<4;y++){let g=0;while(S.phase!=='off'&&g++<400){ALERTQ=[];simUntil(S.day);await 0;}
 while(S.phase==='off'&&g++<900){if(S.fired&&S.offers.length)takeJob(S.offers[0]);S.fired=false;const s0=S.step;
  if(s0===1){const h={};S.teams.forEach(t=>{if(lvPw(t))return;depth(t).forEach((p,i)=>{if(i>=8||!lvStay(p))return;const q=Math.floor(((p.ovr-52)/.4-t.pr)/4)*4;h[q]=(h[q]||0)+1;});});out.push('gap '+Object.entries(h).filter(e=>+e[0]>=-12).sort((a,b)=>a[0]-b[0]).map(e=>e.join(':')).join(' '));}
  advanceStep();if(s0===1){var L=S.portal.map(e=>[e.p.id,e.from,e.why,e.p.ovr,e.p.fn+' '+e.p.ln]);}
  if(s0===3){const k={};L.forEach(([id,f,w,o])=>{if(f<0)return;const c=/Outg/.test(w)?'up':/play/.test(w)?'pt':/Foll/.test(w)?'fol':/Coach/.test(w)?'co':'oth',z=k[c]||(k[c]={n:0,up:0,dn:0,same:0,back:0,none:0});z.n++;const t=S.teams.find(t=>t.roster.some(p=>p.id===id));if(!t)z.none++;else if(t.id===f)z.back++;else{const d=t.pr-T(f).pr;d>6?z.up++:d<-6?z.dn++:z.same++;}});out.push(JSON.stringify(k));out.push(L.filter(x=>/Outg/.test(x[2])).slice(0,6).map(x=>{const t=S.teams.find(t=>t.roster.some(p=>p.id===x[0]));return x[4]+' '+x[3]+' '+T(x[1]).name+'>'+(t?t.name:'-')}).join('; '));}
 }}return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
