import asyncio,sys,json
from playwright.async_api import async_playwright
from PIL import Image
SHOTS=json.load(open(sys.argv[1]));OUT=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1600,"height":800});pg.on("pageerror",lambda e:print("ERR",str(e)[:300]));pg.on("console",lambda m:print("LOG",m.text[:900]) if m.type in("error","warning") and "ERR_" not in m.text and "GPU stall" not in m.text else None);await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600);I=[]
        await pg.evaluate("""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const f=n=>TEAMDEF.findIndex(t=>t.name===n);newGame(f('Maryland'),'A');UI.modal=null;render();window.arcLoop=()=>{};arcOpen({h:f('Maryland'),a:f('Duke'),d:3},{mins:4});await new Promise(r=>setTimeout(r,3500));const A=ARC;cancelAnimationFrame(A.raf);A.intro=0;SFX.on=false;arcHalfSet(0);document.getElementById('arcade').style.visibility='';document.querySelector('.arc-top').style.display='none';document.querySelector('.arc-bar').style.display='none';document.getElementById('arcCall').style.display='none';window.G0=g3Cam;window.hP=hpPose;window.g3Hud2=1;
        window.sn=(o)=>{const A=ARC,g=A.gl,n=o.n||10;A.P.forEach((q,i)=>{if(o.look){const base={...lookOf(q.p)},d=o.look[i%o.look.length];lookOf.m.set(q.p.id,Object.assign(base,d));}q.lk=null;});hpKits(g,A);const pose=()=>{A.P.forEach((q,i)=>{q.x=q.rx=47+(i-(n-1)/2)*o.gap+(i>=n?200:0);q.y=q.ry=25;q.z=q.rz=0;q.vx=q.vy=q.svx=q.svy=0;q.ang=Math.PI/2+(o.turn||0)*(o.alt&&i%2?-1:1);q.dk=null;q.scr=null;q.hpx=q.rx;q.hpy=q.ry;});A.ball.h=null;A.ball.x=47;A.ball.y=45;A.state='dead';};
         g.dt=1/60;for(let i=0;i<30;i++){pose();A.P.forEach((q,i)=>{hpAnimate(q,1/60,{row:i,H:o.H?o.H/12:q.p.ht/12,x:q.rx,y:q.ry,z:0,ang:q.ang,vx:0,vy:0,hand:1,mode:o.mode||'loco',up:0,set:'free'});});}g.hp.n=10;
         const eye=o.eye,at=o.at,V=g3Look(eye,at),f=1/Math.tan(o.fov),P=new Float32Array(16),nn=.4,fa=300;P[0]=f/2;P[5]=f;P[10]=-(fa+nn)/(fa-nn);P[11]=-1;P[14]=-2*fa*nn/(fa-nn);const VP=g3Mul(P,V);window.g3Cam=()=>{g.fade=0;G0(1/60);g.fade=0;g.eye=eye;g.vp=VP;g.look=at;};window.hpPose=()=>{};g3Draw(.0001);window.hpPose=hP;const c=document.getElementById('arcC');}; }""")
        for o in SHOTS:
            r=await pg.evaluate("(o)=>{try{sn(o)}catch(e){return e.stack}return ''}",o)
            if r:print(r[:500])
            await pg.wait_for_timeout(250);await pg.screenshot(path="t.png",timeout=120000);im=Image.open("t.png").convert("RGB");c=o.get("crop",[0,0,1600,800]);I.append(im.crop(c))
        W=Image.new("RGB",(1600,sum(i.height for i in I)));y=0
        for i in I: W.paste(i,(0,y));y+=i.height
        W.save(OUT);await b.close()
asyncio.run(main())
