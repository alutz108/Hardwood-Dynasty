# k15.py FILE OUT [lap 1/0] [shots] [home] [away] : a free throw from the same spot as the 2K14 picture, then closer looks
import asyncio,sys
from playwright.async_api import async_playwright
F,OUT=sys.argv[1:3];LAP=(sys.argv[3] if len(sys.argv)>3 else "1")=="1";ONLY=sys.argv[4] if len(sys.argv)>4 else "0123";TM=sys.argv[5] if len(sys.argv)>5 else "Florida";OP=sys.argv[6] if len(sys.argv)>6 else "LSU"
src=open('film.py').read();JS=src.split('JS="""')[1].split('"""')[0]
import os,re,json
AS=float(os.environ.get("AS","1.3"));LA=re.search(r"LA='(.*?)'",open("lgsz.py").read()).group(1);MKF=re.search(r"window\.mk=.*?cv:\.62\};\};",open("lgsz.py").read(),re.S).group(0)
MK="([n,a])=>{LG.on=true;LG.ct=true;LG.c=true;"+MKF+"const LA="+LA+";confNames().forEach(c=>mk('ev:cf:'+c,LA[c]||1,'#333'));mk(n,a,'#8a1c2c');}"
D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:600]));pg.on("console",lambda m:print("LOG",m.text[:600]) if m.type in("warning","error") and "font" not in m.text.lower() and "ERR_" not in m.text else None)
        await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};}");await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500);await pg.evaluate(MK,[TM,AS]);await asyncio.wait_for(pg.evaluate(JS,[TM,OP,"0","41","1","",""]),90)
        await pg.evaluate("""lap=>{ARC.gl.lap=lap;window.h0=window.g3Hud;window.g9=window.g3Cam;window.CV=null;window.g3Cam=function(dt){if(!window.CV)return g9(dt);const g=ARC.gl,as=g.cv.width/g.cv.height,[E,L,f]=CV;g.eye=E;g.look=L;g.fov=f;g.as=as;g.nr=1.0;g.vp=g3Mul(g3Persp(f,as,1.0,520),g3Look(E,L));};
          window.cl9=(q,k)=>{const d=q.ang;const a=d+k[0],r=k[1];CV=[[q.rx+Math.cos(a)*r,(q.rz||0)+k[2],q.ry+Math.sin(a)*r],[q.rx,(q.rz||0)+k[3],q.ry],k[4]];};
          window.hud=v=>{window.g3Hud=v?h0:()=>{const c=document.getElementById('arcC');c.getContext('2d').clearRect(0,0,c.width,c.height);};document.querySelectorAll('.tvb,#tvb,#tvE,.arc-call').forEach(e=>e.style.visibility=v?'':'hidden');};hud(0);
          const A=ARC;A.per=1;arcHalfSet(0);A.tf[1]=20;}""",LAP)
        print(await pg.evaluate("()=>{const A=ARC;let n=0;for(;n<900&&!A.ft;n++)go(1);if(!A.ft){const q=A.P.find(z=>z.team===0&&z.i===1);arcFtStart(q,2,{});for(;n<1800&&!A.ft;n++)go(1);}for(let i=0;i<300&&!(A.ft&&A.ft.ph==='set'&&A.ft.w>.5);i++)go(1);const q=A.ft&&A.ft.q;return [n,A.ft&&A.ft.ph,q&&q.rx,q&&q.ry,q&&q.p&&q.p.ln]}"))
        L=("const q=ARC.ft.q,L=q.rx<47,X=x=>L?x:94-x;")
        S=["()=>{"+L+"CV=[[X(38),25,71],[X(19.5),1.2,23.5],.50];shoot9();shoot9();}",
           "()=>{"+L+"CV=[[q.rx+(L?1:-1)*9,5.6,q.ry+8.5],[q.rx,3.2,q.ry],.62];shoot9();shoot9();}",
           "()=>{"+L+"const z=ARC.ft.lane[0];CV=[[X(21),6.0,38],[X(10),3.3,17.6],.50];shoot9();shoot9();}",
           "()=>{CV=null;hud(1);ARC.gl.cam=1;go(5);shoot9();shoot9();hud(0);}",
           "()=>{"+L+"CV=[[X(30),9,44],[X(10),0,28],.60];shoot9();shoot9();}",
           "()=>{"+L+"const z=ARC.ft.lane[1];CV=[[X(24),5.2,24],[z.rx,3.1,z.ry],.34];shoot9();shoot9();}"]
        for i,s in enumerate(S):
            if str(i) not in ONLY:continue
            await pg.evaluate(s);await pg.screenshot(path=D+f"{OUT}_{i}.png",timeout=90000)
        await b.close()
asyncio.run(main())
