# callv.py FILE OUT what : pictures of the signals (sig), the TV timeout (tvt), the scorebugs (bug), a technical (tec)
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
F,OUT,WH=sys.argv[1:4];JS=open('film.py').read().split('JS="""')[1].split('"""')[0]
D="/tmp/claude-0/s/262365429612/scratchpad/"
CAM="""()=>{window.h0=window.g3Hud;window.g9=window.g3Cam;window.CV=null;window.g3Cam=function(dt){if(!window.CV)return g9(dt);const g=ARC.gl,as=g.cv.width/g.cv.height,[E,L,f]=CV;g.eye=E;g.look=L;g.fov=f;g.as=as;g.nr=1.0;g.vp=g3Mul(g3Persp(f,as,1.0,520),g3Look(E,L));};}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);W,H=(960,540) if WH in("bug",) else (1280,720) if WH!="sig" else (420,420)
        pg=await b.new_page(viewport={"width":W,"height":H});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:500]))
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(400);await pg.evaluate(JS,["Maryland","Michigan State","0","41","7","",""]);await pg.evaluate(CAM)
        async def snap(n):
            await pg.evaluate("()=>{shoot9();shoot9();}");await pg.screenshot(path=D+OUT+"_"+n+".png",timeout=90000)
        if WH=="sig":
            I=[]
            for k in ["trav","block","charge","held","tech","goal","foul"]:
                for f in ([14,40] if k in("charge","trav","goal") else [30]):
                    await pg.evaluate("([k,f])=>{const A=ARC,g=A.gl;arcHalfSet(0);go(4);shoot9();A.rh=null;whSig(k);g.sg9.t=g.t;const r=g.rf[0];g.sg9.r=r;r.x=47;r.y=-1.8;r.v=0;CV=[[47+2.4,5.2,6.6],[47,3.9,-1.8],.75];for(let i=0;i<f;i++){r.x=47;r.y=-1.8;r.v=0;r.a=1.57;g.t+=1/60;g3Draw(1/60);}CV=[[47+2.4,5.2,6.6],[47,3.9,-1.8],.75];window.g3Hud=()=>{const c=document.getElementById('arcC');c.getContext('2d').clearRect(0,0,c.width,c.height);};document.querySelectorAll('#tvb,#tvE').forEach(e=>e.style.visibility='hidden');}",[k,f]);await snap("s");im=Image.open(D+OUT+"_s.png").convert("RGB");I.append(im)
            S=Image.new("RGB",(W*5,H*((len(I)+4)//5)));[S.paste(im,(W*(i%5),H*(i//5))) for i,im in enumerate(I)];S.save(D+OUT+"_sig.png")
        if WH=="tvt":
            for n in (1,2):
                await pg.evaluate("n=>{const A=ARC;UI.show='auto';arcHalfSet(0);A.tvD=null;A.loop9=1;A.tvtN=n-1;A.clock=233;A.per=n;A.score=n>1?[61,57]:[24,21];A.ros.forEach((L,s)=>L.forEach((e,i)=>{if(i<7){e.pts=[11,8,6,4,3,2,0][i]+s;Object.assign(bx(e),{fga:4+i%3,fgm:3,tpa:2,tpm:1,reb:i,ast:5-i>0?5-i:0,stl:1});e.sec=200;}}));arcOut(0,70,2,{});window.go9=k=>{for(let i=0;i<k;i++){vt+=1000/60;if(A.show)showStep(1/60);else arcStep(1/60);g3Anim(1/60);A.gl.t+=1/60;A.gl.dt=1/60;g3Cam(1/60);}};let k=0;while(!A.show&&k++<400)go9(1);window.K9=k;}",n);print("show after",await pg.evaluate("()=>[K9,!!ARC.show,ARC.show&&ARC.show.b.ck,ARC.show&&ARC.show.b.tip]"))
                for j,t in enumerate([70,150,170]):
                    await pg.evaluate("k=>go9(k)",t);await snap(f"tv{n}{j}")
                print("back",await pg.evaluate("()=>{GP.use=1;showEnd();return [ARC.state,ARC.timer,!!ARC.ibs,ARC.qk&&ARC.qk.side,(document.getElementById('arcQk')||{}).textContent]}"));await pg.evaluate("()=>{go9(30);}");await snap(f"tv{n}b");print("live after",await pg.evaluate("()=>{const A=ARC;let k=0;while(A.state!=='live'&&k++<900){go9(1);if(A.state==='inbound'&&A.ball.h&&k%30===0)arcIbPass(null);}return [k,A.state,A.clock]}"))
                await pg.evaluate("()=>{GP.use=0;}")
        if WH=="bug":
            I=[]
            for k in ["cl","hw","bl","cs","br","hm","rw"]:
                await pg.evaluate("k=>{const A=ARC;UI.look9=k==='cl'?'clean':'tv';if(k!=='cl')UI.tv9=k;A.arrow=1;A.tvC=null;tvBuild();go(2);tvTick();}",k);await snap("b");I.append(Image.open(D+OUT+"_b.png").convert("RGB"))
            S=Image.new("RGB",(W*3,H*3));[S.paste(im,(W*(i%3),H*(i//3))) for i,im in enumerate(I)];S.save(D+OUT+"_bug.png")
        if WH=="tec":
            print(await pg.evaluate("()=>{const A=ARC;arcHalfSet(1);go(5);const h=A.ball.h;whTech(A.P[2],0,arcName(A.P[2])+' has plenty to say about that one. Technical foul.',()=>arcOut(1,h.x,h.y,{foul:1,wait:1.2}));let k=0;while(!A.ft&&k++<600)go(1);go(20);return [k,!!A.ft,A.ft&&A.ft.q.p.ln]}"));await snap("t1")
            print(await pg.evaluate("()=>{const A=ARC;let k=0,L=[];while(A.ft&&k++<2000)go(1);L.push(k,A.state,A.score.join('-'));k=0;while(A.state!=='live'&&k++<900)go(1);L.push(k,A.state,A.ball.h&&A.ball.h.team,A.off,LOGT.slice(-6));return L}"));await snap("t2")
        if WH=="pm":
            await pg.evaluate("()=>{arcHalfSet(0);go(5);arcPM(true,'set');ARC.pm.i=arcPMRows('set').findIndex(r=>r.t==='TV timeouts');arcPMDraw();}");await snap("pm");await pg.evaluate("()=>arcPM(false)")
            await pg.evaluate("()=>{const A=ARC;arcHalfSet(1);go(5);const h=A.ball.h;whTech(A.P[2],0,'T',()=>arcOut(1,h.x,h.y,{foul:1,wait:1.2}));let k=0;while(!A.ft&&k++<600)go(1);go(40);}");await snap("t1")
            await pg.set_viewport_size({"width":390,"height":780});await pg.wait_for_timeout(400);await pg.evaluate("()=>{const A=ARC;dispatchEvent(new Event('resize'));A.ft=null;UI.show='auto';A.loop9=1;arcHalfSet(0);A.tvD=null;A.tvtN=1;A.clock=233;A.per=2;arcOut(0,70,2,{});window.go9=k=>{for(let i=0;i<k;i++){vt+=1000/60;if(A.show)showStep(1/60);else arcStep(1/60);g3Anim(1/60);A.gl.t+=1/60;A.gl.dt=1/60;g3Cam(1/60);}};let k=0;while(!A.show&&k++<400)go9(1);go9(200);}");await snap("ph")
        await b.close()
asyncio.run(main())
