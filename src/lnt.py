import asyncio
from playwright.async_api import async_playwright
JS="""()=>{const o=[];PROFILE={id:'p',name:'A'};save=()=>{};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');UI.modal=null;const C=(a,v)=>{const b=document.createElement('button');b.dataset.act=a;b.dataset.v=v;document.body.appendChild(b);b.click();b.remove();},f=()=>playable(T(S.user)).slice(0,5).map(p=>p.ln).join(),st=()=>[S.autoLineup,lnCustom(),f(),lnCustom()?lnSum(playable(T(S.user))):'-'].join(' ');
render();o.push('start '+st());lnTake();const id=playable(T(S.user))[0].id;lnPut(id,20);o.push('mine '+st()+' first '+S.mins[id]);slotSet(playable(T(S.user))[8].id,0);UI.modal=null;o.push('bench man starts '+st());C('lnreset','st');o.push('staff starters, minutes kept '+st()+' first '+S.mins[id]);slotSet(playable(T(S.user))[8].id,0);UI.modal=null;C('lnwho','cpu');o.push('cpu minutes, my starters '+st());C('rotsz','d');o.push('deep '+st()+' '+minutesFor(T(S.user),playable(T(S.user))).join(' '));C('lnreset','st');o.push('all staff '+st());C('lnwho','me');C('lnwho','cpu');o.push('me then cpu '+st());return o.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("PE",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
