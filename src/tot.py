import asyncio
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad"
JS="""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};lsSet('hdQkN','2');SFX.on=false;arcOpen({h:id,a:TEAMDEF.findIndex(t=>t.name==='Duke'),d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,60);f();});window.vt=performance.now();performance.now=()=>vt;const A=ARC,g=A.gl;A.intro=0;A.show=null;A.showW=0;GP.use=true;UI.noRp=true;
window.tx9=()=>{const e=document.getElementById('arcQk');return e?e.innerText.replace(/\\n+/g,' | '):null};
window.go=(n,f)=>{for(let i=0;i<n;i++){vt+=1000/60;A.joy={x:0,y:0,on:false};arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;const m=A.P[A.ctrl];if(A.ball.h===m&&A.state==='live'&&A.off===0&&!A.noS&&A.shot<22&&Math.random()<.02){arcA(true);for(let k=0;k<26;k++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);}arcA(false);}if(A.ft&&A.ft.q&&A.ft.q.team===0){if(Math.random()<.05)arcA(true);else if(Math.random()<.1)arcA(false);}if(f&&f(i))return i;}return -1;};
const out=[],st=()=>[A.state,'off'+A.off,A.ibs?'ib'+A.ibs.team+A.ibs.k:'',A.score.join('-'),'to'+A.tos[0],'leg'+A.leg[0].toFixed(2)].join(' ');
arcHalfSet(0);A.clock=400;go(30);A.leg=[.6,.6];let a=st();arcTimeout();out.push('LIVE '+a+' => '+st()+' :: '+tx9());let n=go(900,()=>A.state==='live');out.push('   back to live after '+(n/60).toFixed(1)+'s '+st());
for(let k=0;k<5;k++){arcHalfSet(1);A.clock=400;A.tos=[4,0];A.shot=20;go(20);arcTimeout();const q=A.toQ,t0=tx9(),s0=A.score.slice();let w=go(60*70,()=>A.tos[0]===3);const mid=st(),c=tx9();if(w<0){out.push('NEVER '+st()+' q'+A.toQ);continue;}const n2=go(1200,()=>A.state==='live');out.push('QUEUED '+(q?'q ':'no ')+(k?'':t0)+' fired '+(w/60).toFixed(1)+'s '+s0.join('-')+'>'+mid+' :: '+c+' // live after '+(n2/60).toFixed(1)+'s '+st());}
arcHalfSet(1);A.tos=[4,0];go(10);arcTimeout();arcTimeout();out.push('CANCEL q'+A.toQ+' '+tx9());
A.tos=[0,0];arcTimeout();out.push('NONE LEFT '+tx9());
A.tos=[4,0];arcHalfSet(1);A.clock=2;A.shot=20;go(5);arcTimeout();go(60*24);out.push('END OF HALF per '+A.per+' q'+A.toQ+' tos'+A.tos[0]+' '+st());return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
