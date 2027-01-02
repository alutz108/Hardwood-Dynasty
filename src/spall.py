# spall.py FILE : every school's floor draws, where its league mark goes, and whether anything else is painted there; then the court editor's picker
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1280,"height":900});E=[];pg.on("pageerror",lambda e:E.append(str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(900)
        r=await pg.evaluate("""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');await new Promise(r=>kitFonts(r));const C={},bad=[],L={};let n=0;S.teams.forEach(t=>{const Z=ctSpec(t),sp=lgSpot(t,Z.cb);(C[sp]=C[sp]||0);C[sp]++;(L[t.conf]=L[t.conf]||{})[sp]=1;const P=lgPlaces(t,Z);if(!P.length)bad.push(t.name+' none');
          P.forEach(p=>{const v=p.sp==='key'||p.sp==='ftc',w=(v?p.h:p.w)/2,h=(v?p.w:p.h)/2,x0=p.x-w,x1=p.x+w,y0=p.y-h,y1=p.y+h;if(x0<0||x1>94||y0<0||y1>50)bad.push(t.name+' off');if(p.ln&&(y0<19||y1>31||(p.s?x0<75:x1>19)))bad.push(t.name+' out of lane');const hit=(a,b,c,d,w)=>{if(x0<c&&x1>a&&y0<d&&y1>b)bad.push(t.name+' '+w);};if(Z.cn){hit(53.7,43.5,69.3,48,'name');if(Z.wm)hit(24.7,43.5,40.3,48,'name');else hit(24.7,2.5,40.3,7,'name');}if(Z.wm)[34.6,59.4].forEach(x=>hit(x-8.5,2,x+8.5,10,'words'));hit(33,17,61,33,'center');});
          try{ctFloor(venueOf(t),512);n++;}catch(e){bad.push(t.name+' '+e.message);}});return {n,C,bad,L:Object.entries(L).map(([k,v])=>k+': '+Object.keys(v)).sort().join(' | ')};}""");print(r["n"],r["C"],"bad",r["bad"]);print(r["L"])
        print(await pg.evaluate("""()=>{UI.cd=undefined;const o=[];const h=courtView();o.push((h.match(/data-cd="cb"/g)||[]).length);S.courts={};const t=T(S.user);o.push(courtOf(t).cb,lgSpot(t,ctSpec(t).cb));for(const k of['side','ftc','none','auto']){S.courts[t.id]={cb:k};o.push(courtOf(t).cb+':'+lgSpot(t,ctSpec(t).cb)+':'+lgPlaces(t,ctSpec(t)).length);}S.courts={};t.conf='American';o.push('moved leagues '+lgSpot(t,ctSpec(t).cb));return o;}"""));print("errors",E);await b.close()
asyncio.run(main())
