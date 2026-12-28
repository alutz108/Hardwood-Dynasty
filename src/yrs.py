import asyncio,sys
from playwright.async_api import async_playwright
F,N=sys.argv[1],int(sys.argv[2])
JS="""async(N)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const T0=performance.now();newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');const out=['newGame '+(performance.now()-T0|0)+'ms'];UI.modal=null;save=()=>{};render=()=>{};
const rep=w=>{const g={};let ag=[0,0,0,0,0,0],f=0,n=0;const ty={};S.teams.forEach(t=>{if(t.id===S.user)return;const s=styleOf(t),P=playable(t).slice(0,8);ag[agOf(t)]++;ty[ctOf(t)]=(ty[ctOf(t)]||0)+1;const a=k=>P.reduce((q,p)=>q+X(p)[k],0)/P.length,z=g[s.off]||(g[s.off]={n:0,thr:0,spd:0,fin:0,pdf:0,reb:0,fit:0}),ft=P.reduce((q,p)=>q+sfit(p,s),0)/P.length;z.n++;['thr','spd','fin','pdf','reb'].forEach(k=>z[k]+=a(k));z.fit+=ft;f+=ft;n++;});out.push(w+'  fit '+(f/n).toFixed(2)+'  ag '+ag.slice(1).join('/')+'  avg ovr top8 '+(S.teams.reduce((a,t)=>a+playable(t).slice(0,8).reduce((q,p)=>q+p.ovr,0)/8,0)/S.teams.length).toFixed(1)+'  sizes '+Math.min(...S.teams.map(t=>t.roster.length))+'-'+Math.max(...S.teams.map(t=>t.roster.length)));Object.keys(g).sort().forEach(k=>{const z=g[k];out.push('   '+k.padEnd(15)+z.n+'  '+['thr','spd','fin','pdf','reb','fit'].map(q=>q+' '+(z[q]/z.n).toFixed(q==='fit'?2:1)).join('  '));});return ty;};
const ty=rep('start');out.push(JSON.stringify(ty));
for(let y=0;y<N;y++){const t1=performance.now();try{let g=0;while(S.phase!=='off'&&g++<400)simUntil(S.day);g=0;while(S.phase==='off'&&g++<12){if(S.fired&&S.offers.length)takeJob(S.offers[0]);S.fired=false;advanceStep();}}catch(e){out.push('ERR '+e.stack.slice(0,500));break;}
const b=S.teams.map(t=>t.roster).flat().filter(p=>p.s&&p.s.g);if(y===N-1||y===0||y===3)rep('after '+(y+1)+' ('+(performance.now()-t1|0)+'ms)');else out.push('yr '+(y+1)+' '+(performance.now()-t1|0)+'ms');}
out.push('car '+(S.news||[]).slice(0,2).map(x=>typeof x==='string'?x:JSON.stringify(x)).join(' | ').slice(0,300));return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500);print(await pg.evaluate(JS,N));await b.close()
asyncio.run(main())
