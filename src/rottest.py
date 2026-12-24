import asyncio,re
from playwright.async_api import async_playwright
FAKE=re.search(r'FAKE="""(.*?)"""',open("padtest.py").read(),re.S).group(1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);errs=[]
        pg=await b.new_page(viewport={"width":1120,"height":800});pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600);await pg.evaluate(FAKE);ev=pg.evaluate
        await ev("()=>{UI.show='off';PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Duke'),'Andrew');UI.modal=null;render();}")
        print("gen all teams",await ev("""()=>{const o={};for(const z of ['t','n','d']){let bad=0,e=0,n=0,sh=0;S.teams?0:0;TEAMDEF.forEach((_,i)=>{const t=T(i);if(!t||!t.roster)return;const d=playable(t),m=(ROTM[z][2]||MIN).slice(0,d.length),P=rotGen(d,m);n++;if(P.length!==10||P.some(c=>c.length!==5||new Set(c).size!==5))bad++;const tot=m.reduce((a,b)=>a+b,0);d.forEach((p,k)=>e+=Math.abs(rotCnt(P,p.id)*4-(m[k]||0)*200/tot));P.forEach(c=>{const g=c.map(i=>rotG(d.find(p=>p.id===i)));if(!g.includes('G')||!g.includes('B'))sh++;if(c.filter(i=>d.findIndex(p=>p.id===i)<5).length<2)window._few=(window._few||0)+1;});});o[z]=n+' teams bad '+bad+' avg min off '+(e/n/10).toFixed(1)+' no guard or big '+sh+'/'+n*10;}o.few=window._few;return o;}"""))
        await ev("()=>{UI.tab='rot';render()}");await pg.wait_for_timeout(200);await pg.screenshot(path="pmv/r1.png")
        mins="()=>{const u=T(S.user),d=playable(u);return minutesFor(u,d).map((m,i)=>d[i].ln+Math.round(m)).join(' ')}"
        print(await ev(mins));
        # trade in column 3
        await ev("()=>{const P=rotGet(),d=playable(T(S.user)),a=P[3][0],b=d.find(p=>!P[3].includes(p.id)).id;window._a=a;window._b=b;}")
        await ev("()=>document.querySelector(`[data-act=rotc][data-c='3'][data-v='${_a}']`).click()");await pg.screenshot(path="pmv/r2.png");await ev("()=>document.querySelector(`[data-act=rotc][data-c='3'][data-v='${_b}']`).click()")
        print("traded",await ev("()=>{const P=rotGet();return P[3].includes(_b)&&!P[3].includes(_a)&&!!S.rot.pl&&P.every(c=>c.length===5)}"));print(await ev(mins))
        # new starter
        await ev("()=>{const P=rotGet(),d=playable(T(S.user));window._a=P[0][1];window._b=d.find(p=>!P[0].includes(p.id)).id;for(const i of[_a,_b])document.querySelector(`[data-act=rotc][data-c='0'][data-v='${i}']`).click();}");print("new starter",await ev("()=>playable(T(S.user)).slice(0,5).some(p=>p.id===_b)"))
        print("roster edit drops plan",await ev("()=>{const k=JSON.stringify(S.rot);S.mins[_b]+=4;const P=rotGet();const r=!S.rot.pl&&P.every(c=>c.length===5);S.mins[_b]-=4;S.rot=JSON.parse(k);return r}"))
        print("injury",await ev("()=>{const u=T(S.user),id=rotGet()[0][0],p=u.roster.find(p=>p.id===id);p.inj=3;DCACHE=null;const P=rotGet(),ok=P.every(c=>c.length===5&&!c.includes(id));p.inj=0;DCACHE=null;return ok&&rotGet()[0].includes(id)}"))
        for z in "td":await pg.click(f"[data-act=rotsz][data-v={z}]");print(z,await ev(mins))
        await pg.click("[data-act=rotau][data-v=me]");print("auto off",await ev("()=>UI.subs"));await pg.click("[data-act=rotau][data-v=auto]");await pg.click("[data-act=rotsz][data-v=n]")
        await ev("()=>{UI.tab='roster';render()}");await pg.screenshot(path="pmv/r3.png");await pg.set_viewport_size({"width":390,"height":800});await ev("()=>{UI.tab='rot';render()}");await pg.screenshot(path="pmv/r4.png");await pg.set_viewport_size({"width":1120,"height":630})
        print("sim a week",await ev("()=>{UI.tab='home';render();const n=nextUserGame();return !!n}"))
        # game
        await ev("()=>{conn();arcOpen(nextUserGame(),{mins:8})}");await pg.wait_for_timeout(5500);await ev("()=>{const A=ARC;A.gl.sc=.8;A.gl.hq=true;A.intro=0;A.showW=0;A.gl.cam=2;arcHalfSet(0);A.P[0].e.hl=2;A.P[0].e.ht=1.1;A.P[1].e.hl=1;A.P[1].e.ht=.7;A.P[2].e.hl=-1;A.P[2].e.ht=-.7;A.P[6].e.hl=-2;A.P[6].e.ht=-1.1;A.P[5].e.hl=2;A.P[5].e.ht=1.1;const e=A.P[0].e;e.pts=11;e.bx={...bx(e),fga:6,fgm:4};A.htN={e,n:2,t:9}}");await ev("()=>fr(8)");await pg.screenshot(path="pmv/r5.png")
        await ev("()=>{arcHalfSet(1);ARC.htN={e:ARC.P[6].e,n:-2,t:9}}");await ev("()=>fr(8)");await pg.screenshot(path="pmv/r6.png")
        await ev("()=>bt(9)");await pg.screenshot(path="pmv/r7.png");await ev("()=>bt(13)");await ev("()=>bt(0)");await pg.screenshot(path="pmv/r8.png");await ev("()=>bt(5)");await pg.screenshot(path="pmv/r9.png")
        print("pad trade",await ev("async()=>{const D=ARC.dm;const c=D.c,b0=ARC.rot[c].slice();await bt(0);const s=D.sel;const w=ARC.rot[c].includes(s.k);for(let i=0;i<9&&(ARC.rot[c].includes(D.ord[D.r])===w);i++)await bt(13);await bt(0);return [c,D.tab,ARC.rot[c].some(e=>!b0.includes(e)),ARC.rot[c].length].join(' ')}"));await ev("()=>bt(3)");print("tri",await ev("()=>UI.subs"));await ev("()=>bt(3)");await ev("()=>bt(1)");await ev("()=>bt(13)");await ev("()=>bt(15)");print("pause toggle",await ev("()=>ARC.pm.pg+' '+UI.subs"));await ev("()=>bt(14)");print(await ev("()=>UI.subs"))
        print("errs",errs);await b.close()
asyncio.run(main())
