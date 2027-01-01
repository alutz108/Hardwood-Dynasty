import asyncio,json
from playwright.async_api import async_playwright
JS="""()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');const M=lgEvs().filter(e=>/^ev:c[ft]:/.test(e.k)),cf=M.filter(e=>e.k.startsWith('ev:cf:'));
const bad=[];let n=0;const t=(f,k)=>{n++;const r=lgEvWho(f);if((r&&r.n)!==k)bad.push([f,r&&r.n,k]);};
const cap=s=>s.split('_').map(w=>w[0].toUpperCase()+w.slice(1)).join('_');
for(const e of cf){const c=e.k.slice(6),F='ev:cf:'+c,T='ev:ct:'+c,tf=M.find(x=>x.k===T).f,cur=e.f,sh=tf.replace(/_conference$/,'');
 for(const b of new Set([sh,cur.replace(/_logo$/,''),cur.replace(/_(league_)?logo$/,'')])){const has=/_conference$|^conference_/.test(b);
  for(const s of ['_conference copy','_conference-2','_conference','_Conference',' Conference','_conf','_conference (1)','_conference_2014-pres','_confrence','_Conferance'])if(!has||/^conference_/.test(b))for(const x of [b,cap(b),b.toUpperCase()])t(x+s+'.png',T);
  for(const s of ['_logo','_Logo',' logo','_logo copy','_logo (1)','_logo-2','_LOGO','_logo_2014-pres','_conference_logo','-logo','_primary_logo'])for(const x of [b,cap(b),b.toUpperCase()])t(x+s+'.png',F);
  for(const s of ['_tournament_conference','_conference_tournament','_Tournament_Conference','_tournament','_conference_tournemnt','_conference_tourny','_tournement_conference','_conference_championship','_mens_basketball_tournament_conference','_tournament_conference_2026'])for(const x of [b,cap(b)])t(x+s+'.png',T);}
}return [n,bad.length,bad];}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(300)
        r=await pg.evaluate(JS);print(r[0],r[1]);[print(x) for x in r[2][:70]];await b.close()
asyncio.run(main())
