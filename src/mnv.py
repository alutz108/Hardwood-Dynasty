import asyncio,sys,json
from playwright.async_api import async_playwright
F,TEAM,CAM,SEED=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
SET="""async([tm,cam])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name===tm),'A');UI.modal=null;UI.arcCam=+cam;render();
 for(const k of ["drawElements","drawArrays","drawElementsInstanced","drawArraysInstanced","blitFramebuffer","clear"])WebGL2RenderingContext.prototype[k]=()=>{};
 window.RL=arcLoop1;window.arcLoop=()=>{};if(window.MNS){lnTake();const d=playable(T(S.user));d.forEach((p,i)=>S.mins[p.id]=MNS[i]||0);DCACHE=null;}const g=(userGames().find(g=>g.n)||userGames()[0]);UI.show='off';arcOpen(g,{mins:8});if(window.HLPX){ARC.d[0].help=HLPX[0];ARC.d[1].help=HLPX[1];}window.TPX=0;await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,200);f();});await new Promise(r=>setTimeout(r,1500));
 window.RN=performance.now.bind(performance);window.vt=RN();performance.now=()=>vt;window.requestAnimationFrame=()=>0;ARC.last=vt;window.OUT={err:{},stuck:[],slow:[],n:0,seen:{}};window.st9={k:'',t:0};}"""
RUN="""async(budget)=>{const A=ARC,t0=RN();if(!A)return 'closed';while(RN()-t0<budget){for(let i=0;i<30;i++){vt+=1000/60;OUT.n++;const me=A.P[A.ctrl],b=A.ball;
 if(b.h===me&&A.state==='live'){const rim=rimOf(0),d=Math.hypot(rim-me.x,25-me.y);A.keys.ArrowRight=rim>me.x+2;A.keys.ArrowLeft=rim<me.x-2;A.keys.ArrowDown=me.y<23;A.keys.ArrowUp=me.y>27;A.keys.Shift=Math.random()<.6;const go=vt-(A.gT9||0)>3500;if(!A.aDown&&go&&(d<6||d<24&&Math.random()<.02)){A.gT9=vt;arcA(true);A.rt9=Math.random()<.2?90:formOf(me).rt*1000+(Math.random()-.5)*160;}else if(A.aDown&&vt-A.aT>A.rt9)arcA(false);else if(Math.random()<.008)arcB();if(Math.random()<.004)arcDrib(me,Math.random()-.5,Math.random()-.5);}
 else{['ArrowRight','ArrowLeft','ArrowUp','ArrowDown'].forEach(k=>A.keys[k]=Math.random()<.3);if(A.aDown)arcA(false);if(A.ft&&A.ft.q&&A.ft.q.team===0){if(Math.random()<.03){arcA(true);}else if(Math.random()<.05)arcA(false);}if(A.state==='inbound'&&b.h===me&&Math.random()<.03)arcB();if(A.off===1&&Math.random()<.005)arcB();if(A.off===1&&Math.random()<.003){arcA(true);}}
 const a=RN();try{RL(vt);}catch(e){const k=String(e.stack).slice(0,420);OUT.err[k]=OUT.err[k]||{n:0,clk:A.per+' '+(A.clock|0),n0:OUT.n};OUT.err[k].n++;}const ms=RN()-a;if(ms>120&&OUT.slow.length<40)OUT.slow.push([ms|0,(OUT.n/60)|0,A.state,A.show&&A.show.b&&A.show.b.k,!!A.gl.rp,A.cc&&A.cc.k]);
 const m=A.gl.rp?'rp':A.show?'show'+(A.show.b&&A.show.b.k):A.dm?'dm':A.paused?'paused':'';OUT.seen[m]=(OUT.seen[m]||0)+1;if(A.dm&&Math.random()<.01)arcDMenu(false);
 const k=[A.clock.toFixed(1),A.state,m,b.h&&b.h.i,A.shot|0].join();if(k===st9.k)st9.t++;else{if(st9.t>60*14)OUT.stuck.push([st9.k,(st9.t/60)|0]);st9={k,t:0};}if(st9.t===60*7||st9.t===60*13)OUT.stuck.push(['at '+(st9.t/60)+'s '+k,JSON.stringify({ft:A.ft&&{q:A.ft.q&&A.ft.q.team,t:A.ft.t,ph:A.ft.ph,n:A.ft.n},ibs:!!A.ibs,timer:A.timer,say:(document.getElementById('arcCall')||{}).textContent,aD:A.aDown})]);if(st9.t===60*40)OUT.stuck.push(['STILL '+k,JSON.stringify({ft:A.ft&&{t:A.ft.t,ph:A.ft.ph},ibs:A.ibs,rp:!!A.gl.rp,timer:A.timer,free:b.free,pass:!!b.pass,shot:!!b.shot})]);
 {const rp=()=>{const tot=s=>A.ros[s].reduce((a,e)=>a+e.sec,0)/200,L=[0,1].map(s=>A.ros[s].filter(e=>e.sec>0||e.tg>0).sort((a,b)=>b.tg-a.tg).map(e=>Math.round(e.tg*40)+'/'+(e.sec/tot(s)).toFixed(1)+(e.sl?'('+(e.sl/tot(s)).toFixed(1)+'sp)':'')+(e.out?'OUT':e.pf>=3?'f'+e.pf:'')).join('  '));return L;};window.MNR=rp();window.LNR=window.LNR||{};if(A.lnL)LNR[A.lnL]=(LNR[A.lnL]||0)+1/60;}
 {const f=t=>{const z=bxTeam(t);return `${A.score[t]} pts ${z.fgm}-${z.fga} fg ${z.tpm}-${z.tpa} 3s ${z.ast} ast paint ${A.tot[t].p}`;};window.SCX=A.u.name+' '+f(0)+' | '+A.o.name+' '+f(1)+' | help levels '+JSON.stringify((A.hl||[]).map(m=>m&&[m.lv,+m.k.toFixed(2)]));}if(A.result||ARC!==A)return 'done '+JSON.stringify(OUT);}await new Promise(r=>setTimeout(r,0));}
 return [A.per,A.clock|0,A.score.join('-'),(OUT.n/60|0)+'s',Object.keys(OUT.err).length,JSON.stringify(OUT.stuck).slice(0,3000),performance.memory&&performance.memory.usedJSHeapSize>>20].join(' ');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files","--enable-precise-memory-info"])
        pg=await b.new_page(viewport={"width":400,"height":230});pg.on("pageerror",lambda e:print("PAGEERR",str(e.stack)[:400],flush=True))
        await pg.add_init_script("{let s=%s;Math.random=()=>{s=(s*16807)%%2147483647;return s/2147483647;}}"%SEED)
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500);await pg.evaluate("m=>{window.MNS=m}",None);await pg.evaluate("h=>{window.HLPX=h}",sys.argv[5].split(",") if len(sys.argv)>5 else None);await pg.evaluate(SET,[TEAM,CAM])
        for i in range(80):
            r=await pg.evaluate(RUN,8000);print(r,flush=True)
            if r.startswith("done") or r=="closed":break
        print("FIN",await pg.evaluate("()=>JSON.stringify(OUT.err)"));print(await pg.evaluate("()=>MNR.join('\\n')+'\\nlineups '+JSON.stringify(LNR)+' score '+(window.SCX||'')"));await b.close()
asyncio.run(main())
