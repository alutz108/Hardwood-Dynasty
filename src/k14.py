# k14.py FILE OUT [lap 1/0] : the same five pictures every time, for before and after
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
F,OUT=sys.argv[1:3];LAP=(sys.argv[3] if len(sys.argv)>3 else "1")=="1";ONLY=sys.argv[4] if len(sys.argv)>4 else "01234";TM=sys.argv[5] if len(sys.argv)>5 else "Maryland";OP=sys.argv[6] if len(sys.argv)>6 else "Duke"
src=open('film.py').read();JS=src.split('JS="""')[1].split('"""')[0]
D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:600]));pg.on("console",lambda m:print("LOG",m.text[:600]) if m.type in("warning","error") and "font" not in m.text.lower() and "ERR_" not in m.text else None)
        await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};}");await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500);await asyncio.wait_for(pg.evaluate(JS,[TM,OP,"0","41","1","",""]),90)
        await pg.evaluate("""lap=>{ARC.gl.lap=lap;window.h0=window.g3Hud;window.g9=window.g3Cam;window.CV=null;window.g3Cam=function(dt){if(!window.CV)return g9(dt);const g=ARC.gl,as=g.cv.width/g.cv.height,[E,L,f]=CV;g.eye=E;g.look=L;g.fov=f;g.as=as;g.nr=1.0;g.vp=g3Mul(g3Persp(f,as,1.0,520),g3Look(E,L));};
          window.cl9=(q,k)=>{const d=q.ang,H=q.tp||6.5;const a=d+k[0],r=k[1];CV=[[q.rx+Math.cos(a)*r,(q.rz||0)+k[2],q.ry+Math.sin(a)*r],[q.rx,(q.rz||0)+k[3],q.ry],k[4]];};
          window.hud=v=>{window.g3Hud=v?h0:()=>{const c=document.getElementById('arcC');c.getContext('2d').clearRect(0,0,c.width,c.height);};document.querySelectorAll('.tvb,#tvb,#tvE,.arc-call').forEach(e=>e.style.visibility=v?'':'hidden');};}""",LAP)
        await pg.evaluate("()=>go(150)")
        S=[("()=>{CV=null;hud(1);ARC.gl.cam=1;go(20);shoot9();shoot9();}"),("()=>{CV=null;ARC.gl.cam=7;go(40);shoot9();shoot9();}"),
           ("()=>{hud(0);cl9(ARC.P[ARC.ctrl],[.45,5.2,5.7,5.1,.52]);shoot9();shoot9();}"),("()=>{const q=ARC.P.find(q=>q.team===1)||ARC.P[7];cl9(q,[.5,11,4.2,3.5,.62]);shoot9();shoot9();}"),
           ("()=>{const q=ARC.P[ARC.ctrl];const d=dirOf(0);CV=[[q.rx-d*17,3.0,q.ry+11],[q.rx+d*8,3.6,q.ry-2],.62];shoot9();shoot9();}"),
           ("()=>{const q=ARC.P.slice().sort((a,b)=>(lookOf(a.p).sk||0)<(lookOf(b.p).sk||0)?1:-1)[0];window.DQ9=q;cl9(q,[.5,4.6,6.0,5.7,.46]);shoot9();shoot9();}"),("()=>{const q=ARC.P[ARC.ctrl];cl9(q,[-.75,7.5,3.4,3.3,.60]);shoot9();shoot9();}"),("()=>{const q=ARC.P[ARC.ctrl];cl9(q,[.9,6.0,1.6,1.3,.50]);shoot9();shoot9();}")]
        for i,s in enumerate(S):
            if str(i) not in ONLY:continue
            await pg.evaluate(s);await pg.screenshot(path=D+f"{OUT}_{i}.png",timeout=90000)
        await b.close()
asyncio.run(main())
