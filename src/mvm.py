# mvm.py FILE SEASONS : who leaves, why, and how much of a team comes back
import asyncio,sys
from playwright.async_api import async_playwright
F,N=sys.argv[1],int(sys.argv[2])
JS="""async(N)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');S.autoRec=true;UI.modal=null;save=()=>{};render=()=>{};const out=[];
const PW=t=>POWERC.has(t.conf)?'P':t.pr>=55?'M':'L',Z=()=>({P:0,M:0,L:0});let car={one:0,all:0,oneP:0,allP:0};
for(let y=0;y<N;y++){let g=0;while(S.phase!=='off'&&g++<400){ALERTQ=[];simUntil(S.day);await 0;}
 const before=new Map(S.teams.map(t=>[t.id,t.roster.map(p=>({p,id:p.id,m:p.s.min||0,yr:p.yr,rs:p.rs,ovr:p.ovr}))]));const old=departures;let rec=null;
 S.teams.forEach(t=>t.roster.forEach(p=>{if(p.yr>=4&&!p.rs){car.all++;const one=!(p.prev&&p.prev.length);if(one)car.one++;if(PW(t)==='P'){car.allP++;if(one)car.oneP++;}}}));
 let wd=0,bk=0,lf=0;const st=[];let why={};
 while(S.phase==='off'&&g++<900){S.fired=false;S.offers=[];const s0=S.step;if(s0===5)break;advanceStep();if(s0===1){rec=S.portal.map(e=>({id:e.p.id,from:e.from,why:e.why,ovr:e.p.ovr}));wd=S.teams.reduce((a,t)=>a+t.roster.filter(p=>p.tst).length,0)||(S.wd||[]).length;}if(s0===2)bk=S.teams.reduce((a,t)=>a+t.roster.filter(p=>p.tst).length,0)||(S.wdL||[]).length;if(s0===3)lf=S.portal.length;}
 const pid=new Map(rec.map(e=>[e.id,e])),E=Z(),T2=Z(),top=Z(),topL=Z(),nba=Z(),ms=Z(),mb=Z(),tm={P:0,M:0,L:0},big=Z();let sen=0;
 S.teams.forEach(t=>{const B=before.get(t.id),k=PW(t),now=new Set(t.roster.map(p=>p.id));tm[k]++;const so=B.slice().sort((a,b)=>b.m-a.m);let lost=0;B.forEach(q=>{ms[k]+=q.m;if(now.has(q.id))mb[k]+=q.m;if(q.yr>=4&&!q.rs){sen++;return;}E[k]++;const e=pid.get(q.id);if(e){T2[k]++;lost++;why[e.why]=(why[e.why]||0)+1;}else if(!now.has(q.id)){nba[k]++;lost++;}const i=so.indexOf(q);if(i<8){top[k]++;if(!now.has(q.id))topL[k]++;}});if(lost>=4)big[k]++;});
 const pc=(a,b)=>['P','M','L'].map(k=>(a[k]/b[k]*100).toFixed(0)+'%').join('/');
 const sg=S.signed.length;let over=0,short=0;S.teams.forEach(t=>{const n=t.roster.length+S.signed.filter(r=>r.to===t.id).length;if(n>15)over+=n-15;if(n<13)short+=13-n;});
 advanceStep();const A=S.teams.flatMap(t=>t.roster),av=k=>{const L=S.teams.filter(t=>PW(t)===k).flatMap(t=>depth(t).slice(0,8));return (L.reduce((a,p)=>a+p.ovr,0)/L.length).toFixed(1);};
 out.push(`yr${y+1} portal ${rec.filter(e=>e.from>=0).length}+${rec.filter(e=>e.from<0).length}d2 | of non-seniors in portal P/M/L ${pc(T2,E)} | gone other ${nba.P}/${nba.M}/${nba.L} testing ${wd} back ${bk} | top-8 lost ${pc(topL,top)} | minutes back ${pc(mb,ms)} | teams losing 4+ ${big.P}/${big.M}/${big.L} | signed ${sg} over ${over} short ${short} | avg ${av('P')}/${av('M')}/${av('L')} 80+ ${A.filter(p=>p.ovr>=80).length} 85+ ${A.filter(p=>p.ovr>=85).length} ge ${(()=>{const L=S.teams.map(t=>t.roster.filter(p=>p.pos==='B').length),G=S.teams.map(t=>t.roster.filter(p=>p.pos==='G').length);return 'B<2:'+L.filter(x=>x<2).length+' G<3:'+G.filter(x=>x<3).length+' B>7:'+L.filter(x=>x>7).length})()} yrs ${[1,2,3,4].map(i=>A.filter(p=>p.yr===i).length).join('/')}`);
 if(y===N-1)out.push('why '+JSON.stringify(why));}
out.push(`seniors who only played for one school: ${(car.one/car.all*100).toFixed(0)}% all, ${(car.oneP/car.allP*100).toFixed(0)}% power`);return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500);print(await pg.evaluate(JS,N));await b.close()
asyncio.run(main())
