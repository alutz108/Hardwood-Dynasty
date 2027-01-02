# hys.py FILE OUT N : play N whole seasons on fast forward and see what went up on the wall
import asyncio,sys,json
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad/"+sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1440,"height":900});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]));pg.on("console",lambda m:print(m.type,m.text[:300]) if m.type in("error","warning") and "ERR_" not in m.text and "GPU" not in m.text else None);await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Michigan State'),'Coach Lutz');S.autoRec=1;UI.modal=null;cxGo('legacy');}")
        for n in range(int(sys.argv[3])):
            await pg.evaluate("async()=>{for(let i=0;i<260&&S.phase==='season';i++){stepDay();UI.modal=null;if(i%6===5)await new Promise(r=>setTimeout(r,0));}}")
            print(await pg.evaluate("()=>[S.year,S.phase,S.step,S.day]"))
            r=await pg.evaluate("""()=>{const y=S.year+1,out={y};const ch=S.hist[0];out.hist=[T(ch.champ).name,T(ch.ru).name,ch.poy&&ch.poy.n+' '+T(ch.poy.t).name,ch.nit!==null&&T(ch.nit).name];const A=S.teams.map(t=>[t,S.prog[t.id]&&S.prog[t.id].hy]).filter(x=>x[1]);const f=k=>A.filter(x=>x[1].r.some(r=>r[0]===y&&r[1]===k)).map(x=>x[0].name);out.C=f(6);out.R=f(5);out.F=f(4);out.E=f(3);out.S=f(2).length;out.T=A.reduce((s,x)=>s+Object.values(x[1].T).filter(a=>a.includes(y)).length,0);out.confs=new Set(S.teams.map(t=>t.conf)).size;out.G=A.reduce((s,x)=>s+Object.values(x[1].G).filter(a=>a.includes(y)).length,0);out.K=A.reduce((s,x)=>s+Object.values(x[1].K).filter(a=>a.includes(y)).length,0);out.A=A.reduce((s,x)=>s+x[1].A.filter(e=>hyAy(e[4]).some(z=>z.y===y)).length,0);out.P=A.flatMap(x=>x[1].A.filter(e=>hyAy(e[4]).some(z=>z.y===y&&z.p)).map(e=>e[1]+' '+x[0].name));out.L=A.reduce((s,x)=>s+x[1].L.filter(e=>e[0]===y).length,0);out.size=JSON.stringify(S.teams.map(t=>S.prog[t.id]&&S.prog[t.id].hy||0)).length;out.f4=S.teams.filter(t=>S.prog[t.id]&&S.prog[t.id].f4.includes(y)).length;return out;}""");print(json.dumps(r))
            await pg.evaluate("async()=>{for(let i=0;i<40&&S.phase!=='season';i++){advanceStep();UI.modal=null;await new Promise(r=>setTimeout(r,0));}}");print("next",await pg.evaluate("()=>[S.year,S.phase]"))
        # a dynasty from before the wall: take the new books away and see what comes back
        w=await pg.evaluate("()=>{const k=S.teams.find(t=>S.prog[t.id].t.length).id;if(ARC)arcClose();UI.hyt=k;UI.cxNew=1;UI.modal=null;cxGo('legacy');return T(k).name}");await pg.wait_for_timeout(1500);print(w);await pg.screenshot(path=O+"_champ.png")
        h=await pg.evaluate("()=>document.querySelector('.hy').scrollHeight");await pg.set_viewport_size({"width":1440,"height":h+190});await pg.evaluate("()=>render()");await pg.wait_for_timeout(1500);await pg.screenshot(path=O+"_champfull.png")
        await pg.evaluate("()=>{UI.hyt=S.user;UI.cxNew=1;render();}");await pg.wait_for_timeout(1500);await pg.screenshot(path=O+"_user.png")
        print("rebuilt from old books",await pg.evaluate("""()=>{const cnt=()=>S.teams.map(t=>S.prog[t.id]&&S.prog[t.id].hy).filter(Boolean).reduce((o,h)=>{o.r+=h.r.length;o.A+=h.A.length;o.L+=h.L.length;for(const c in h.T)o.T+=h.T[c].length;o.N+=h.N.length;return o;},{r:0,A:0,L:0,T:0,N:0});const a=cnt();Object.values(S.prog).forEach(P=>{delete P.hy;P.f4=P.f4.map(y=>y-1);P.t=P.t.map(y=>y-1);});delete S.hyV;hyFix();const b=cnt();return [a,b,S.hist.length]}"""));await b.close()
asyncio.run(main())
