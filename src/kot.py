# python3 kot.py FILE N : how often the computer lets it go on a kick-out from a drive
import sys,asyncio
from playwright.async_api import async_playwright
JS="""async(NN)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};const O=[20,33,47,60];let R={n:0,pts:0,sh3:0,kick:0,open:0,shot:0,opShot:0,opMade:0,drv:0};
for(const oa of O){arcClose();arcOpen({h:id,a:oa,d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,200);f();});const A=ARC,g=A.gl;A.intro=0;A.show=null;A.showW=0;SFX.on=false;if(!window.vt){window.vt=performance.now();performance.now=()=>vt;}UI.subs='auto';
for(let n=0;n<NN;n++){A.clock=300;A.ft=null;A.score=[20,20];A.tf=[0,0];arcHalfSet(1);A.shot=28;let k0=null,ps=null,d0=0,sh=0;for(let i=0;i<60*30;i++){vt+=1000/60;const p0=A.ball.pass;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;if(A.ball.pass&&A.ball.pass!==ps){ps=A.ball.pass;if(ps.to.koP){k0=ps.to;}}const h=A.ball.h;if(h&&h===k0){const con=arcContest(h),d=Math.hypot(h.x-rimOf(1),h.y-25);R.kick++;k0=h.tk=null;h.kc=con;h.kd=d;const op=con>4.2&&d>21.5&&d<26&&h.r.thr>=58;if(op)R.open++;h.kop=op;h.kt=0;window.KH=h;}if(window.KH&&A.ball.shot){if(A.ball.shot.by===KH&&KH.kt<70){R.shot++;if(KH.kop){R.opShot++;if(A.ball.shot.made)R.opMade++;}}window.KH=null;}else if(window.KH){KH.kt++;if(KH.kt>=70||A.ball.h!==KH&&!A.ball.shot)window.KH=null;}if(A.off!==1||A.state==='dead')break;}R.n++;R.pts+=A.score[1]-20;}}
return JSON.stringify(R)+' ppt '+(R.pts/R.n).toFixed(2);}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);print(await pg.evaluate(JS,int(sys.argv[2])));await b.close()
asyncio.run(main())
