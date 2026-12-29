# how many players and teams sit in each band, season after season
import asyncio,sys,json
from playwright.async_api import async_playwright
JS="""async([d,N])=>{PROFILE={id:'p',name:'A'};QSITE=d;save=()=>{};render=()=>{};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');S.autoRec=true;UI.modal=null;const o=[],P4=['ACC','Big Ten','Big 12','SEC'];
const rep=l=>{const all=S.teams.flatMap(t=>t.roster).map(p=>sc(p.ovr)),B=(a,x,y)=>a.filter(v=>v>=x&&v<y).length,tm=S.teams.map(t=>teamOvr(t).o).sort((a,b)=>b-a),b1=S.teams.filter(t=>t.conf==='Big Ten').map(t=>teamOvr(t).o).sort((a,b)=>b-a),c15=P4.map(c=>sc(S.teams.filter(t=>t.conf===c).flatMap(t=>t.roster).sort((x,y)=>y.ovr-x.ovr)[14].ovr));
o.push(l+' 95+ '+B(all,95,100)+' 90-94 '+B(all,90,95)+' 80s '+B(all,80,90)+' 70s '+B(all,70,80)+' 60s '+B(all,60,70)+' 50s '+B(all,0,60)+' | best team '+tm[0]+' 25th '+tm[24]+' median '+tm[182]+' | Big Ten '+b1.join(' ')+' | 15th best in P4 '+c15.join(' '));};
rep('yr1');for(let y=0;y<N;y++){let g=0;while(S.phase!=='off'&&g++<400){ALERTQ=[];simUntil(S.day);await 0;}while(S.phase==='off'&&g++<900){S.fired=false;S.offers=[];advanceStep();}rep('yr'+(y+2));}return o.join('\\n')}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        d=json.load(open('/home/claude/hardwood-dynasty/hardwood-rosters-2026-27.json'));print(await pg.evaluate(JS,[d,int(sys.argv[1])]));await b.close()
asyncio.run(main())
