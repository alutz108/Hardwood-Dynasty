# python3 tbt.py FILE : turbo by speed rating, and how often the ball gets away
import sys,asyncio
from playwright.async_api import async_playwright
JS="""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};arcOpen({h:id,a:20,d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,200);f();});const A=ARC,g=A.gl;A.intro=0;A.show=null;SFX.on=false;window.vt=performance.now();performance.now=()=>vt;UI.subs='auto';const out=[];
const st=()=>{vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;};
for(const [spd,drb] of [[50,50],[65,65],[80,75],[93,88]])for(const tb of [0,1]){arcHalfSet(0);A.clock=300;A.shot=30;const q=A.P[0];q.r={...q.r,spd,drb};A.P.forEach((z,i)=>{if(i){z.x=mir(0,i<5?6:3);z.y=2+i*4;z.stuck=9;}});q.x=mir(0,8);q.y=25;A.ball.h=q;A.ctrl=0;A.crossed=false;A.bc=10;A.turbo[0]=1;q.rx=undefined;let mx=0,t20=0,t=0;for(let i=0;i<60*7;i++){A.P.forEach((z,i)=>{if(i){z.stuck=9;z.vx=z.vy=0;}});A.keys.Shift=!!tb;A.joy={x:dirOf(0),y:0,on:true};GP.use=true;st();t+=1/60;const v=Math.hypot(q.vx,q.vy);mx=Math.max(mx,v);if(!t20&&mir(0,q.x)>38)t20=t;if(mir(0,q.x)>74||A.ball.h!==q)break;}out.push('spd '+spd+' '+(tb?'turbo':'jog  ')+' top '+mx.toFixed(1)+' ft/s, 30 ft in '+t20.toFixed(2)+'s, 66 ft in '+t.toFixed(2)+'s, meter '+A.turbo[0].toFixed(2));}
A.keys.Shift=false;
/* loose handle: runs at a set defender and hard cuts */
for(const drb of [48,62,78,94]){let n=0,lost=0,bob=0,cut=0,open=0,on=0;for(let k=0;k<120;k++){arcHalfSet(0);A.clock=300;const q=A.P[0];q.r={...q.r,spd:80,drb};q.bob=0;q.tbv=0;A.ball.h=q;A.ctrl=0;q.x=mir(0,k%3===2?10:56);q.y=25;q.vx=q.vy=0;A.turbo[0]=1;const mode=k%3;A.P.forEach((z,i)=>{if(i){z.x=mir(0,90);z.y=i*5;}});if(mode===0){A.P[5].x=mir(0,72);A.P[5].y=25;}let ev=0;for(let i=0;i<90;i++){A.P.forEach((z,i)=>{if(i&&!(mode===0&&i===5)){z.x=mir(0,92);z.y=i*5;z.vx=z.vy=0;}});if(mode===0){A.P[5].vx=A.P[5].vy=0;A.P[5].x=mir(0,72);A.P[5].y=q.y;}A.keys.Shift=true;A.joy={x:dirOf(0)*(mode===1&&i>45?0:1),y:mode===1&&i>45?1:0,on:true};st();if(q.bob>0&&!ev){ev=1;}if(A.ball.h!==q){ev=2;break;}if(A.off!==0)break;}n++;const r=ev?1:0;if(mode===0)on+=r;else if(mode===1)cut+=r;else open+=r;}out.push('handle '+drb+': into a set man '+Math.round(on/40*100)+'%, hard cut '+Math.round(cut/40*100)+'%, open floor '+Math.round(open/40*100)+'%');}
A.keys.Shift=false;return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
