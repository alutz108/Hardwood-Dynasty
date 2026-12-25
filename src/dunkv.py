import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
OUT=sys.argv[1];MODES=sys.argv[2].split(",")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);errs=[]
        pg=await b.new_page(viewport={"width":760,"height":700});pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        await pg.evaluate("""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;render();window.arcLoop=()=>{};UI.show='off';arcOpen({h:id,a:20,d:3},{mins:4});await new Promise(r=>setTimeout(r,4500));const A=ARC;cancelAnimationFrame(A.raf);A.showW=0;A.intro=0;window.arcMustFoul=window.arcLateTick=()=>{};A.gl.hq=true;window.vt=performance.now();performance.now=()=>vt;
        window.g3Cam=function(dt){const g=ARC.gl,q=foc,as=g.cv.width/g.cv.height,rx=rimOf(0),L=[q.rx*.45+(rx-dirOf(0)*1)*.55,6.6,q.ry*.4+25*.6];g.eye=[L[0]-dirOf(0)*5,7.5,L[2]+19];g.look=L;g.fov=.72;g.as=as;g.vp=g3Mul(g3Persp(.72,as,1.5,320),g3Look(g.eye,L));};
        window.g3Hud=()=>{};document.getElementById('arcMsg').style.visibility='hidden';document.getElementById('arcCall').style.visibility='hidden';window.pin=()=>A.P.forEach(q=>{if(q!==foc){q.x=20+q.i*5;q.y=q.team?3:47;q.vx=q.vy=0;}});
        window.fr=(n)=>{for(let i=0;i<n;i++){vt+=1000/60;pin();arcStep(1/60);g3Dunk(1/60);const g=ARC.gl;g.t+=1/60;g.dt=1/60;g3Anim(1/60);}};}""")
        rows=[]
        for m in MODES:
            await pg.evaluate("""(m)=>{const A=ARC;A.ball.shot=null;A.gl.ls=null;arcHalfSet(0);const big=['two','drop','put'].includes(m);A.P.forEach(q=>{q.rx=undefined;q.fol=0;q.dk=null;q.cel=0;});const me=A.P[big?4:2];A.ctrl=A.P.indexOf(me);A.ball.h=me;window.foc=me;me.p.ht=big?83:79;me.r=Object.assign({},me.r,{dnk:92});me.lk=null;const d=dirOf(0);me.x=rimOf(0)-d*(m==='drop'||m==='put'?4.5:11);me.y=m==='rev'?20:24.5;window.arcDunkType=()=>m;fr(12);me.x=rimOf(0)-d*(m==='drop'||m==='put'?4.5:10.5);if(!['drop','put'].includes(m)){me.vx=d*20;}A.keys.Shift=true;arcShoot(me,1,m==='put'?'put':false,true);if(!A.ball.shot)arcShoot(me,1,m==='put'?'put':false,true);A.ball.shot.made=true;A.keys.Shift=false;}""",m)
            row=[]
            for k in range(9):
                await pg.evaluate("(n)=>{fr(n);g3Draw(.0001);}",[8,8,6,5,5,4,4,6,14][k] if m not in("put",) else [2,3,3,4,4,5,6,8,12][k]);await pg.screenshot(path="t.png");row.append(Image.open("t.png").convert("RGB").crop((120,72,700,605)).resize((240,220)))
            rows.append(row)
        W=Image.new("RGB",(2160,220*len(rows)))
        for j,r in enumerate(rows):
            for i,im in enumerate(r): W.paste(im,(i*240,j*220))
        W.save(OUT);print(errs[:3]);await b.close()
asyncio.run(main())
