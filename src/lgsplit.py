import asyncio,sys
from playwright.async_api import async_playwright
IMP="""async(L)=>{const mk=(n,c,w)=>new Promise(r=>{const v=document.createElement('canvas');v.width=w;v.height=160;const x=v.getContext('2d');x.fillStyle=c;x.beginPath();x.arc(w/2,80,70,0,7);x.fill();x.fillStyle='#fff';x.fillRect(w/2-20,60,40,30);v.toBlob(b=>r(new File([b],n,{type:'image/png'})));});await lgImport(await Promise.all(L.map(a=>mk(...a))));const o={};for(const k in LG.m)o[k]=LG.m[k].f;return [o,LG.rep.add,LG.rep.same,LG.rep.dup,LG.rep.un.length,LG.rep.err];}"""
ST="()=>{const o={};for(const k in LG.m)o[k]=LG.m[k].f;return [o,lgMem(),lgCf('ACC'),lgEvK({ty:'cf',cf:'ACC'}),lgCf('SEC'),lgEvK({ty:'cf',cf:'SEC'}),lsGet('hdLgMv')]}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();cx=await b.new_context();pg=await cx.new_page();E=[];pg.on("pageerror",lambda e:E.append(str(e)[:300]));U="file:///home/claude/fo/"+sys.argv[1];await pg.goto(U);await pg.wait_for_timeout(500)
        g="()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');UI.modal=null;}"
        await pg.evaluate(g)
        print("1 only _conference",await pg.evaluate(IMP,[["ACC_Conference.png","#024",160],["SEC_Conference.png","#402",300]]));print(await pg.evaluate(ST))
        # what an older save looks like: the same pictures under the league's name, one of them put there by hand
        await pg.evaluate("async()=>{const A=await lgDb('readonly',s=>s.getAll());await lgDb('readwrite',s=>{for(const r of A){const o={...r,n:r.n.replace('ev:ct','ev:cf')};s.delete(r.n);s.put(o);}});localStorage.removeItem('hdLgMv');localStorage.setItem('hdLgA',JSON.stringify({'sec_conference.png':'ev:cf:SEC'}));}")
        await pg.goto(U);await pg.wait_for_timeout(900);await pg.evaluate(g);print("2 older save after the update",await pg.evaluate(ST));await pg.wait_for_timeout(300)
        await pg.goto(U);await pg.wait_for_timeout(900);await pg.evaluate(g);print("3 and the next time",await pg.evaluate(ST),await pg.evaluate("async()=>(await lgDb('readonly',s=>s.getAll())).map(r=>r.n)"))
        print("4 add acc_logo alone",await pg.evaluate(IMP,[["acc_logo.png","#08c",200]]));print(await pg.evaluate(ST))
        print("5 the whole folder",await pg.evaluate(IMP,[["ACC_Conference.png","#024",160],["SEC_Conference.png","#402",300],["acc_logo.png","#08c",200],["SEC_logo.png","#c80",200],["patriot_league_logo.png","#333",200]]));print(await pg.evaluate(ST))
        print("6 drawn",await pg.evaluate("""async()=>{const o=[];const f=lgPut2;let L=[];window.lgPut2=function(c,t,...a){L.push(t.name);return f(c,t,...a);};const v=flHome('c:ACC');const V=evMake({n:1,ev:'ACC Tournament',h:S.teams.find(t=>t.conf==='ACC').id,qv:{v:'chr',p:'',fl:'c:ACC'}});const t=S.teams.find(t=>t.name==='Virginia');for(const [k,w] of [['tournament',V.V||V],['home',venueOf(t)]]){L=[];await new Promise(r=>lgPre([w.t,w.ev],r));await new Promise(r=>kitFonts(r));ctFloor(w,1024);o.push([k,L.join()]);}window.lgPut2=f;return o;}"""))
        print(E);await b.close()
asyncio.run(main())
