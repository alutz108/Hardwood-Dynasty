# k15.py FILE OUT [lap 1/0] [shots] [home] [away] : a free throw from the same spot as the 2K14 picture, then closer looks
import asyncio,sys
from playwright.async_api import async_playwright
F,OUT=sys.argv[1:3];LAP=(sys.argv[3] if len(sys.argv)>3 else "1")=="1";ONLY=sys.argv[4] if len(sys.argv)>4 else "0123";TM=sys.argv[5] if len(sys.argv)>5 else "Florida";OP=sys.argv[6] if len(sys.argv)>6 else "LSU"
src=open('film.py').read();JS=src.split('JS="""')[1].split('"""')[0]
D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:600]));pg.on("console",lambda m:print("LOG",m.text[:600]) if m.type in("warning","error") and "font" not in m.text.lower() and "ERR_" not in m.text else None)
        await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};}");await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500);await asyncio.wait_for(pg.evaluate(JS,[TM,OP,"0","41","1","",""]),90)
        await pg.evaluate("""lap=>{ARC.gl.lap=lap;window.h0=window.g3Hud;window.g9=window.g3Cam;window.CV=null;window.g3Cam=function(dt){if(!window.CV)return g9(dt);const g=ARC.gl,as=g.cv.width/g.cv.height,[E,L,f]=CV;g.eye=E;g.look=L;g.fov=f;g.as=as;g.nr=1.0;g.vp=g3Mul(g3Persp(f,as,1.0,520),g3Look(E,L));};
          window.cl9=(q,k)=>{const d=q.ang;const a=d+k[0],r=k[1];CV=[[q.rx+Math.cos(a)*r,(q.rz||0)+k[2],q.ry+Math.sin(a)*r],[q.rx,(q.rz||0)+k[3],q.ry],k[4]];};
          window.hud=v=>{window.g3Hud=v?h0:()=>{const c=document.getElementById('arcC');c.getContext('2d').clearRect(0,0,c.width,c.height);};document.querySelectorAll('.tvb,#tvb,#tvE,.arc-call').forEach(e=>e.style.visibility=v?'':'hidden');};hud(0);
          const A=ARC;A.per=1;arcHalfSet(0);A.tf[1]=20;}""",LAP)
        print(await pg.evaluate("()=>{const A=ARC;let n=0;for(;n<900&&!A.ft;n++)go(1);if(!A.ft){const q=A.P.find(z=>z.team===0&&z.i===1);arcFtStart(q,2,{});for(;n<1800&&!A.ft;n++)go(1);}for(let i=0;i<300&&!(A.ft&&A.ft.ph==='set'&&A.ft.w>.5);i++)go(1);const q=A.ft&&A.ft.q;return [n,A.ft&&A.ft.ph,q&&q.rx,q&&q.ry,q&&q.p&&q.p.ln]}"))
        L=("const q=ARC.ft.q,L=q.rx<47,X=x=>L?x:94-x;")
        from PIL import Image
        I=[];await pg.evaluate("()=>{"+L+"CV=[[X(34),11,52],[X(12),3.0,25],.60];}")
        sc=sys.argv[7] if len(sys.argv)>7 else "0"
        if sc=="1":
            await pg.evaluate("()=>{const A=ARC;const q=A.P.find(z=>z.team===1&&z.i===1);A.ft=null;arcFtStart(q,2,{});for(let i=0;i<900&&!(A.ft&&A.ft.ph==='set'&&A.ft.w>.3);i++)go(1);const L=A.ft.q.rx<47,X=x=>L?x:94-x;CV=[[X(34),11,52],[X(12),3.0,25],.60];}")
        for k in range(20):
            r=await pg.evaluate("""([k,sc])=>{const A=ARC,f=A.ft;if(k===2&&sc==='0'&&f)arcA(true);if(k===5&&sc==='0')arcA(false);const P0=A.P.map(q=>q.hp&&q.hp.jt?1:0);go(k<2?14:9);shoot9();shoot9();return [k,f&&f.ph,f&&f.n,f&&f.w&&f.w.toFixed(1),A.state,A.score.join('-'),A.ball.z.toFixed(1)].join(' ');}""",[k,sc]);print(r)
            f=D+"_fts.jpg";await pg.screenshot(path=f,type="jpeg",quality=88);I.append(Image.open(f).convert("RGB").resize((640,360)))
        M=Image.new("RGB",(2560,1800));[M.paste(im,(640*(i%4),360*(i//4))) for i,im in enumerate(I)];M.save(D+OUT+".jpg",quality=86)
        await b.close()
asyncio.run(main())
