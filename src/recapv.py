import asyncio,re,sys,json
from playwright.async_api import async_playwright
MODE=sys.argv[1] if len(sys.argv)>1 else "stills"
BOT=re.search(r'BOT="""(.*?)"""',open("bench_t.py").read()+open("soak4.py").read(),re.S).group(1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);errs=[]
        pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:errs.append(str(e.stack)[:500]));ev=pg.evaluate
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600)
        await ev("""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const f=n=>TEAMDEF.findIndex(t=>t.name===n);newGame(f('Kansas'),'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};const g=nextUserGame();arcOpen(g,{mins:8});await new Promise(r=>setTimeout(r,4500));const A=ARC;cancelAnimationFrame(A.raf);A.loop9=1;SFX.on=false;kitFonts();await new Promise(r=>setTimeout(r,800));A.intro=0;A.showW=0;A.gl.cam=2;A.gl.hq=true;window.vt=performance.now();performance.now=()=>vt;UI.full9=true;UI.show='full';
        window.zst=(n,dr)=>{for(let i=0;i<n;i++){vt+=1000/60;const A=ARC;if(!A||A.result)return;A.gl.raw=16;A.gl.lv=0;A.gl.ft=[];A.gl.hq=true;if(A.show){showStep(1/60);if(!ARC||A.result)return;}else{const F=A.ft;if(F&&F.t===0&&F.ph==='set'&&F.w>.4&&!A.aDown){arcFtShot(Math.random()<.7,0);}arcStep(1/60);if(!ARC||A.result)return;g3Dunk(1/60);}if(dr)g3Draw(1/60);else{if(!A.show)g3Anim(1/60);else if(A.gl.rp)0;else g3Anim(1/60);A.gl.t+=1/60;A.gl.dt=1/60;}}};
        window.bot=()=>{const A=ARC,h=A.ball.h;if(A.ft||A.show)return;if(A.state==='inbound'&&A.off===0&&!A.ibs)arcB();if(h&&h.team===0&&A.state==='live'&&A.crossed&&A.shot<20&&!A.aDown){if(Math.random()<.06){const d=Math.hypot(h.x-rimOf(0),h.y-25);if(d<26)arcShoot(h,.8,false,d<7);else arcB();}}A.keys.ArrowLeft=A.keys.ArrowRight=false;if(h===A.P[A.ctrl])A.keys[dirOf(0)>0?'ArrowRight':'ArrowLeft']=true;};}""")
        # record a few real plays, drawn frame by frame, then fast forward
        async def run(until,draw):
            return await ev("([u,dr])=>{let n=0;const f=new Function('return '+u);while(!f()&&n++<(dr?500:40000)){bot();zst(1,dr);}return n}",[until,draw])
        for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 3):
            await run("ARC.ball.shot&&ARC.ball.shot.made&&!ARC.ball.shot.ft&&ARC.ball.shot.t<.05",False)
            print("clip",k,await ev("()=>{const s=ARC.ball.shot;const n0=(ARC.clips||[]).length;for(let i=0;i<150;i++)zst(1,true);const c=(ARC.clips||[]).slice(-1)[0];return [s&&s.kind,n0,(ARC.clips||[]).length,c&&c.F.length,c&&c.n,c&&(c.F.reduce((a,f)=>a+f.d.length*4+(f.hb?f.hb.length*4:0),0)/1e6).toFixed(1)+'MB'].join(' ')}"))
        if MODE=='vid':
            await ev("()=>{ARC.clips=[]}")
            for k in range(6):
                await run("ARC.ball.shot&&ARC.ball.shot.made&&!ARC.ball.shot.ft&&ARC.ball.shot.t<.05&&ARC.ball.shot.kind!=='mid'",False);await ev("()=>{ARC.clips=ARC.clips||[];ARC.clW=null;ARC.gl.rec=[]}")
                # rewind isn't possible, so draw the next possession until it scores
                r=await ev("()=>{const n0=ARC.clips.length;for(let i=0;i<1500&&ARC.clips.length===n0&&!ARC.show;i++){bot();zst(1,true);}const c=ARC.clips.slice(-1)[0];return c?c.n+' '+c.F.length:'none'}");print(r)
                if await ev("()=>ARC.clips.some(c=>/unk|hree/.test(c.n)&&c.F.length>70)"):break
            await ev("()=>{ARC.clips=ARC.clips.filter(c=>c.F.length>70)}");await pg.set_viewport_size({"width":1120,"height":630});await ev("()=>{const A=ARC;A.per=2;A.score[0]=Math.max(A.score[0],A.score[1]+3);UI.show='short';rcFinal();}")
            i=0;print(await ev("()=>ARC.show.B.map(b=>b.k+b.d.toFixed(1)).join()"))
            while i<430 and await ev("()=>!!ARC.show&&ARC.show.b.k!=='box'"):
                await ev("()=>{zst(1,false);zst(1,true)}");await pg.screenshot(path=f"rcv/vid/{i:04d}.jpg",type="jpeg",quality=86,timeout=120000);i+=1
            print("frames",i,"errs",errs);await b.close();return
        await run("ARC.show",False);print("half show",await ev("()=>JSON.stringify([ARC.score,ARC.show.B.map(b=>b.k+' '+b.d.toFixed(1)),ARC.show.B.filter(b=>b.L).map(b=>b.L)])"))
        await pg.set_viewport_size({"width":1120,"height":630})
        async def shots(tag):
            n=await ev("()=>ARC.show.B.length")
            for i in range(n):
                await ev("(i)=>{if(ARC.show.i!==i)showBeat(i);zst(Math.round(ARC.show.b.d*60*(ARC.show.b.k==='hl'?.58:.72)),false);zst(2,true)}",i);await pg.screenshot(path=f"rcv/{tag}{i}.png",timeout=120000)
            print(tag,n,"shots")
        await shots("h");await ev("()=>showEnd()");print("after half",await ev("()=>[ARC.per,ARC.state,!!ARC.rcE,ARC.P.every(q=>q.p===q.e.p)].join(' ')"))
        await pg.set_viewport_size({"width":320,"height":180});await ev("()=>zst(60,true)")
        await ev("()=>{const A=ARC;A.clock=60;const m=A.score[1]-A.score[0];}")
        await run("ARC.ball.shot&&ARC.ball.shot.made&&!ARC.ball.shot.ft&&ARC.ball.shot.t<.05",False);await ev("()=>zst(130,true)")
        await run("ARC.show",False);print("post",await ev("()=>JSON.stringify([ARC.score,ARC.fg9.a.sc,ARC.show.B.map(b=>b.k),ARC.show.B[0].h,rcStory().lc])"))
        await pg.set_viewport_size({"width":1120,"height":630});await shots("p");await ev("()=>{showEnd()}");print("end screen",await ev("()=>!!document.querySelector('.arc-end')&&ARC.result"));await pg.screenshot(path="rcv/end.png")
        print("errs",errs);await b.close()
asyncio.run(main())
