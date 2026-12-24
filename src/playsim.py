import asyncio,sys,json
from playwright.async_api import async_playwright
src=open("defsim.py").read();SETR=src[src.index("const base={"):src.index("const run=")]
JS="""async([NN,D])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;render();window.arcLoop=()=>{};arcOpen({h:id,a:20,d:3},{mins:4});await new Promise(r=>setTimeout(r,300));const A=ARC;A.intro=0;SFX.on=false;window.g3Cam=()=>{};window.vt=performance.now();performance.now=()=>vt;window.arcCoach=()=>{};UI.oauto='off';
"""+SETR+"""
const out=[];for(const k of ['none',...PLORD]){setR('');const R0={open:0,t:0,ep:0,who:{},end:0,kinds:{}};for(let n=0;n<NN;n++){Object.assign(A.d[1],{set:D,press:'off',dbl:'off'});A.clock=200;A.tf=[0,0];A.nx=null;A.P.forEach(q=>{q.lag=q.stuck=0;q.rx=undefined;q.th=undefined;q.cut=null;});A.pl=null;A.pr=null;arcHalfSet(0);A.shot=30;for(let i=0;i<40;i++){vt+=1000/60;arcStep(1/60);}if(k!=='none')arcRun(k);let got=0,best=0;for(let i=0;i<60*9;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);const h=A.ball.h;if(A.state!=='live'||A.off)break;if(!h)continue;if(h!==A.P[A.ctrl])A.ctrl=A.P.indexOf(h);
 if(k!=='none'&&!A.pl&&!A.pr&&i>30){R0.end++;break;}
 for(const q of A.P){if(q.team||q===h)continue;if(k!=='none'&&k!=='over'&&!(A.pl&&A.pl.ph>=1||A.pr))continue;const r=arcRead(h,q),o=A.pl&&A.pl.k==='lob'&&arcOop(h,q),c=arcPlRole(q);if((o&&o.open)||r.v>.98&&(r.d<12?r.con>2.7:r.ce>2.5)&&r.r<.4){got=1;R0.open++;R0.t+=i/60;R0.ep+=o&&o.open?1.5:r.v;R0.who[c]=(R0.who[c]||0)+1;break;}}if(got)break;if(k==='post'&&A.pl&&A.pl.ph===1&&i%30===0){const e=A.pl.R.e,r=arcRead(h,e);if(r.con>1.9&&r.r<.42){R0.post=(R0.post||0)+1;}}
 if(k==='back'&&A.pl&&A.pl.ph<2&&A.pl.pt>.8&&h===A.pl.R.h){const r=arcRead(h,A.pl.R.e);if(r.con>1.6&&r.r<.45)arcPassTo(h,A.pl.R.e);}
 if(0&&k==='iso'&&A.pl&&!A.pl.got&&A.pl.ph>=0&&A.pl.pt>.8){const r=arcRead(h,A.pl.R.a);if(r.r<.4){R0.iso=(R0.iso||0)+1;break;}}
 if(A.pr&&A.pr.ph==='set'){A.keys.Shift=true;const s=A.pr.s,N=A.pr.N,x=s.x+N[0]*3-h.x,y=s.y+N[1]*3-h.y,L=Math.hypot(x,y)||1;h.vx=x/L*15;h.vy=y/L*15;}}}
 out.push(k.padEnd(9)+' open '+Math.round(R0.open/NN*100)+'% after '+(R0.t/(R0.open||1)).toFixed(1)+'s worth '+(R0.ep/(R0.open||1)).toFixed(2)+' who '+JSON.stringify(R0.who)+(R0.post?' postlooks '+R0.post:'')+(R0.iso?' iso '+R0.iso:'')+' ran out '+R0.end);}return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":600,"height":340});pg.on("pageerror",lambda e:print("ERR",str(e)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        for D in sys.argv[2:]:print("==",D);print(await pg.evaluate(JS,[int(sys.argv[1]),D]))
        await b.close()
asyncio.run(main())
