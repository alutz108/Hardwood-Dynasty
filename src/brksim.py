import asyncio,sys
from playwright.async_api import async_playwright
src=open("defsim.py").read();SETR=src[src.index("const base={"):src.index("const run=")]
JS="""async(NN)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;render();window.arcLoop=()=>{};arcOpen({h:id,a:20,d:3},{mins:4});await new Promise(r=>setTimeout(r,300));const A=ARC;A.intro=0;SFX.on=false;window.g3Cam=()=>{};window.vt=performance.now();performance.now=()=>vt;window.arcCoach=()=>{};window.arcCamV=(x,y)=>({x,y});
"""+SETR+"""
const out=[];setR('');for(const bot of ['smart','reckless'])for(const k of ['man','run','face','d1211','d221','d131']){const R0={x:0,to:0,v:0,five:0,op:0,tr:0,t:0,ib:0,num:0};for(let n=0;n<NN;n++){Object.assign(A.d[1],{set:'man',press:k,dbl:'off'});A.d0.press=k;A.clock=200;A.tf=[0,0];A.nx=null;A.leg=[1,1];A.P.forEach(q=>{q.lag=q.stuck=0;q.rx=undefined;});arcInbound(0);let ti=0;for(let i=0;i<60*16;i++){vt+=1000/60;const h=A.ball.h,me=A.P[A.ctrl],K=A.keys;K.ArrowRight=K.ArrowLeft=K.ArrowUp=K.ArrowDown=K.Shift=false;
 if(A.state==='inbound'&&h===me){const e=.9-A.timer,b=arcInbRead(h);if(bot==='reckless'?e>1:b&&(b.v>.4||e>3))arcB();}
 else if(A.state==='live'&&h===me&&arcPressing(1)){if(!ti)ti=i;const near=A.P.filter(z=>z.team&&arcD2(z,h)<6).length,O=A.P.filter(q=>!q.team&&q!==h&&(q.op9=arcContest(q)>5.5&&arcLaneRisk(h,q,h.r.pas,0)<.24&&arcD2(q,h)<50?1:0)).sort((a,b)=>b.x-a.x);if(near>1){R0.tr++;if(O.length)R0.op++;}
  if(bot==='smart'){if((near>1||O[0]&&O[0].x>h.x+12&&arcContest(h)<6)&&O[0]&&i%10===0)arcPassTo(h,O[0]);else{let bs=-9,B=[1,0];for(const a of[0,.6,-.6,1.2,-1.2,3]){const x=h.x+Math.cos(a)*7,y=h.y+Math.sin(a)*7;if(y<3||y>47||x<2)continue;const c=Math.min(8,...A.P.filter(z=>z.team).map(z=>Math.hypot(z.x-x,z.y-y))),v=Math.cos(a)+c*.28;if(v>bs){bs=v;B=[Math.cos(a),Math.sin(a)];}}K.ArrowRight=B[0]>.3;K.ArrowLeft=B[0]<-.3;K.ArrowDown=B[1]>.3;K.ArrowUp=B[1]<-.3;K.Shift=true;}}
  else{K.ArrowRight=true;K.Shift=true;}}
 arcStep(1/60);g3Dunk(1/60);if(![...A.P.flatMap(q=>[q.x,q.y])].every(Number.isFinite))throw new Error('nan');if(A.crossed&&A.off===0&&(k!=='d131'||A.ball.h&&A.ball.h.x>64||!arcPressing(1))){R0.x++;R0.t+=i/60;const H=A.ball.h||A.ball.pass&&A.ball.pass.to||A.ball;if(A.P.filter(z=>z.team&&z.x>H.x).length<=2)R0.num++;break;}if(A.off===1){R0.to++;break;}if(A.state==='dead'){/FIVE/.test(document.getElementById('arcMsg').textContent)&&A.next?R0.five++:R0.v++;document.getElementById('arcMsg').textContent='';break;}}}
 const p=v=>Math.round(v/NN*100)+'%';out.push(bot.padEnd(9)+k.padEnd(6)+' beats it '+p(R0.x)+' (in '+(R0.t/(R0.x||1)).toFixed(1)+'s, with numbers '+p(R0.num)+') stolen '+p(R0.to)+' five-sec '+p(R0.five)+' other '+p(R0.v)+' | outlet open when trapped '+Math.round(R0.op/(R0.tr||1)*100)+'%');}return out.join(String.fromCharCode(10));}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":600,"height":340});pg.on("pageerror",lambda e:print("ERR",str(e)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(JS,int(sys.argv[1])));await b.close()
asyncio.run(main())
