import sys,asyncio
from playwright.async_api import async_playwright
JS="""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};arcOpen({h:id,a:20,d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,200);f();});const A=ARC,g=A.gl;A.intro=0;A.show=null;A.showW=0;SFX.on=false;window.vt=performance.now();performance.now=()=>vt;UI.subs='auto';A.loop9=1;const out=[];
const st=()=>{vt+=1000/60;arcStep(1/60);if(!ARC||A.result)return;g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;};
/* fades from everywhere */const ty={};for(let k=0;k<60;k++){arcHalfSet(0);A.clock=300;const q=A.P[k%5];q.x=mir(0,k%3?68:76);q.y=12+k%26;A.ball.h=q;A.ctrl=k%5;q.jm=null;for(let i=0;i<8;i++)st();A.md9=1;A.aDown=1;A.aT=vt;for(let i=0;i<34;i++){A.md9=1;st();if(q.jm)ty[q.jm.ty]=(ty[q.jm.ty]||0)+1;}A.aDown=0;if(A.ball.h===q)arcShoot(q,.7);for(let i=0;i<130&&A.state!=='dead';i++)st();}out.push('fades '+JSON.stringify(ty));
/* halves ending every way: shot in the air good/bad, ball in hand, pass in the air, loose ball, free throw, dead ball */
for(const w of ['hand','pass','loose','shot','shot','shot','dead','inb'])for(const k of ['half','tie','fin']){if(A.result)A.result=null;const e=document.querySelector('.arc-end');if(e)e.remove();A.eh=null;A.ft=null;A.per=k==='half'?1:2;A.score=k==='tie'?[50,50]:[55,50];arcHalfSet(w==='inb'?1:0);A.clock=.35;const h=A.ball.h;if(w==='pass')arcPassTo(h,A.P[2]);if(w==='loose')arcLoose(h,5,5,4);if(w==='shot')arcShoot(h,.7);if(w==='dead'||w==='inb'){arcOut(0,70,3,{foul:1});A.clock=0;}let n=0,eh=0,seen='';const s0=A.score.join();while(n++<60*30&&!A.result){st();if(A.eh){if(!eh)eh=n;seen=A.eh.k;}if(!A.eh&&eh&&n>eh+5)break;}let m=0;while(m++<200&&!A.result&&A.state!=='live')st();out.push(w+' '+k+': horn seq '+(eh/60).toFixed(1)+'s '+seen+' ended '+(n/60).toFixed(1)+'s now '+A.state+' per '+A.per+' clock '+A.clock.toFixed(0)+' score '+s0+'>'+A.score.join()+(A.result?' RESULT':'')+' eh '+!!A.eh);}
return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
