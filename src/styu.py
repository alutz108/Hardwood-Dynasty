import sys,asyncio
from playwright.async_api import async_playwright
JS="""async([NN,SS])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};const out=[];window.vt=performance.now();performance.now=()=>vt;SFX.on=false;
for(const off of SS){const R={n:0,s3:0,rim:0,mid:0,sec:0,sh:0,post:0,pts:0};for(const oa of [20,33,47,60]){arcClose();const o=T(oa);if(!o.coach)o.coach={};o.coach.off=off;o.coach.def='Man-to-man';arcOpen({h:id,a:oa,d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,60);f();});const A=ARC,g=A.gl;A.intro=0;A.show=null;A.showW=0;UI.subs='auto';
for(let n=0;n<NN;n++){A.clock=300;A.ft=null;A.score=[20,20];A.tf=[0,0];
/* start from a rebound at the other end so the break is in play */arcHalfSet(0);for(let i=0;i<20;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;}
A.off=1;const h=A.P[8];A.ball.shot=null;A.ball.pass=null;A.ball.free=false;A.ball.h=h;h.x=mir(1,6);h.y=22;A.crossed=false;A.bc=10;A.shot=30;A.ctrl=0;arcMen();A.brk=arcBrk(1);A.state='live';let sh=null;for(let i=0;i<60*32;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;if(A.ball.shot&&!sh){sh=A.ball.shot;R.sh++;R.sec+=i/60;const d=Math.hypot(sh.sx-sh.rim,sh.sy-25);if(sh.pts===3)R.s3++;else if(d<9||sh.kind==='dunk'||sh.kind==='lay')R.rim++;else R.mid++;if(sh.by.i>=3&&sh.pts<3)R.post++;break;}if(A.off!==1||A.state==='dead')break;}R.n++;}}
const p=v=>Math.round(v/R.sh*100)+'%';out.push(off.padEnd(16)+' shots '+R.sh+'  threes '+p(R.s3)+'  at the rim '+p(R.rim)+'  mid '+p(R.mid)+'  two-point shots by bigs '+p(R.post)+'  time to a shot '+(R.sec/R.sh).toFixed(1)+'s');}
return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);print(await pg.evaluate(JS,[int(sys.argv[1]),sys.argv[2].split(',')]));await b.close()
asyncio.run(main())
