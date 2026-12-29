# the minutes page: totals, limits, saving, simmed games
import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{const o=[];PROFILE={id:'p',name:'A'};save=()=>{};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');UI.modal=null;S.autoRec=true;const u=()=>T(S.user),d=()=>playable(u()),sum=()=>minutesFor(u(),d()).reduce((a,b)=>a+b,0);
o.push(['auto sum',sum(),lnCustom()]);lnTake();o.push(['taken',sum(),lnSum(d()),d().map(p=>S.mins[p.id]).join(' ')]);
const a=d()[0],b=d()[8];const h=lnPut(b.id,20);o.push(['over the pool blocked',h,S.mins[b.id],lnSum(d())]);lnPut(a.id,10);o.push(['after taking',200-lnSum(d()),'sim gets',sum()]);lnPut(b.id,14);o.push([S.mins[b.id],200-lnSum(d())]);
lnPut(d()[1].id,40);lnPut(d()[1].id,55);o.push(['cap',S.mins[d()[1].id],lnSum(d())]);
d().forEach(p=>S.mins[p.id]=0);o.push(['cleared, sim still',sum(),minutesFor(u(),d()).map(Math.round).join(' ')]);
const M=[34,30,28,25,24,22,18,13,6,0,0,0,0];d().forEach((p,i)=>S.mins[p.id]=M[i]||0);DCACHE=null;o.push(['mine',lnSum(d()),minutesFor(u(),d()).join(' ')]);
let g=0;while(S.day<60&&g++<200){ALERTQ=[];simUntil(S.day);await 0;}o.push(['simmed avg',d().map(p=>(p.s.min/(p.s.g||1)).toFixed(1)).join(' '),'games',d()[0].s.g]);
const w=d()[2];w.inj=5;DCACHE=null;o.push(['one hurt',sum(),minutesFor(u(),d()).map(v=>Math.round(v)).join(' ')]);w.inj=0;DCACHE=null;
for(const k of LNK){const L=lbSlots(lnGet(k,d()));o.push([k,L.map(p=>p.ln+' '+p.pos+fmtHt(p.ht)+' '+sc(p.ovr)+' 3:'+sc(X(p).thr)+' ft'+ftSay(X(p))).join(', ')]);}
let bad=0;S.teams.forEach(t=>{const dd=playable(t);for(const k of LNK){const L=lnAuto(k,dd);if(L.length!==5||new Set(L).size!==5)bad++;}const P=rotGen(dd,minutesFor(t,dd));if(P.some(c=>c.length!==5||new Set(c).size!==5))bad++;});o.push(['bad lineups',bad]);
return o.map(x=>x.join(' | ')).join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
