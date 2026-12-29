import asyncio,sys,json
from playwright.async_api import async_playwright
JS="""async([ros,N])=>{PROFILE={id:'p',name:'A'};save=()=>{};render=()=>{};TEAMDEF.forEach(realignTeam);if(ros)QSITE=ros;newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');S.autoRec=true;UI.modal=null;const out=[];
const rep=lab=>{const P4=['ACC','Big Ten','Big 12','SEC'],q=(a,f)=>a[Math.min(a.length-1,Math.floor(a.length*f))],all=S.teams.flatMap(t=>t.roster.map(p=>p.ovr)).sort((a,b)=>b-a);
 const st=g=>S.teams.filter(g).flatMap(t=>playable(t).slice(0,8).map(p=>p.ovr)).sort((a,b)=>b-a),s5=g=>S.teams.filter(g).flatMap(t=>depth(t).slice(0,5).map(p=>p.ovr)).sort((a,b)=>b-a);
 const b=s5(t=>P4.includes(t.conf)),ro=st(t=>P4.includes(t.conf)),a5=s5(t=>1),lo=st(t=>t.pr<35);
 out.push(lab+' natl rank 1/5/15/30/60/100/200: '+[0,4,14,29,59,99,199].map(i=>all[i]).join(' ')+' | P4 starters q10/50/90 '+[.1,.5,.9].map(f=>q(b,f)).join('/')+' rot '+[.1,.5,.9].map(f=>q(ro,f)).join('/')+' | all D1 starters '+[.1,.5,.9].map(f=>q(a5,f)).join('/')+' low rot '+[.1,.5,.9].map(f=>q(lo,f)).join('/')+' | everyone '+[.1,.25,.5,.75,.9,.99].map(f=>q(all,f)).join('/'));
 for(const c of ['Big Ten','SEC']){const L=S.teams.filter(t=>t.conf===c).flatMap(t=>t.roster.map(p=>p.ovr)).sort((a,b)=>b-a);out.push('  '+c+' top 5/10/15 cut '+[4,9,14].map(i=>L[i]).join('/')+' teams '+S.teams.filter(t=>t.conf===c).map(t=>[t.name,Math.round(tmRaw(t)[0]*10)/10]).sort((a,b)=>b[1]-a[1]).map(x=>x.join(' ')).join(', '));}
 const M=S.teams.map(t=>tmRaw(t)[0]).sort((a,b)=>b-a);out.push('  team raw 1/5/25/68/150/250/365 '+[0,4,24,67,149,249,364].map(i=>M[i].toFixed(1)).join(' '));
 const ms=S.teams.find(t=>t.name==='Michigan State');out.push('  MSU '+depth(ms).map(p=>p.ovr).join(' '));
 const R=S.recruits.length?S.recruits:[];if(R.length)out.push('  recruits by star '+[5,4,3,2,1].map(k=>{const L=R.filter(r=>r.st===k);return k+': '+(L.reduce((a,r)=>a+r.ovr,0)/L.length).toFixed(0)+'/'+(L.reduce((a,r)=>a+r.pot,0)/L.length).toFixed(0)}).join(' '));};
rep('start');
for(let y=0;y<N;y++){let g=0;while(S.phase!=='off'&&g++<400){ALERTQ=[];simUntil(S.day);await 0;}while(S.phase==='off'&&g++<900){S.fired=false;S.offers=[];advanceStep();}rep('yr'+(y+2));}
return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/base83_fo.html");await pg.wait_for_timeout(500)
        d=json.load(open('/home/claude/hardwood-dynasty/hardwood-rosters-2026-27.json'))
        print(await pg.evaluate(JS,[d if sys.argv[1]=="r" else None,int(sys.argv[2])]));await b.close()
asyncio.run(main())
