import asyncio
from playwright.async_api import async_playwright
JS="""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};window.vt=performance.now();performance.now=()=>vt;SFX.on=false;const out=[];
arcOpen({h:id,a:20,d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,60);f();});const A=ARC,g=A.gl;A.intro=0;A.show=null;A.showW=0;UI.oauto='off';A.d[1].set='man';A.d0.kP9=0;
const step=()=>{vt+=1000/60;A.joy={x:0,y:0,on:false};arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;};
const run=(sy,f,sec)=>{UI.osys=sy;A.clock=400;arcHalfSet(0);for(let i=0;i<50;i++)step();const h=A.ball.h;A.ctrl=A.P.indexOf(h);h.x=mir(0,66);h.y=30;A.shot=30;A.moU=[];const ok=moTap(),L=[];let last=null;for(let i=0;i<60*(sec||24);i++){const c=A.P[A.ctrl];if(f)f(i/60,c);step();if(!A.ball.shot&&A.ball.h===h&&!f)h.x=mir(0,66);if(A.pl!==last){if(A.pl)L.push((i/60).toFixed(1)+' '+PLAYS[A.pl.k].n);else L.push((i/60).toFixed(1)+' -');last=A.pl;}if(A.ball.shot||A.state!=='live')break;}return sy+' '+ok+': '+L.join(', ')+' | shot '+A.shot.toFixed(0)+' G '+A.moG;};
for(const s of ['mot','spc','run','post','slow'])out.push(run(s));
out.push('PASS '+run('mot',(t,c)=>{if(Math.abs(t-3)<.01||Math.abs(t-7)<.01){const q=A.P.filter(z=>z.team===0&&z!==c).sort((a,b)=>arcD2(a,c)-arcD2(b,c))[0];arcPassTo(c,q);}},16));
out.push('DRIVE '+run('spc',(t,c)=>{if(t>6&&A.ball.h===c){c.x+=dirOf(0)*.3;c.vx=dirOf(0)*18;}},14));
out.push('DPAD '+run('spc',(t,c)=>{if(Math.abs(t-2)<.01)arcRun('stagger');},14));
S.coach.off='Run and gun';UI.osys='auto';out.push('auto follows your coaching style: '+run('auto',null,6));return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
