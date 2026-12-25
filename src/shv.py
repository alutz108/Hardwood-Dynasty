import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
OUT=sys.argv[1];MODES=sys.argv[2].split(",");STEP=int(sys.argv[3]) if len(sys.argv)>3 else 6;N=int(sys.argv[4]) if len(sys.argv)>4 else 14;W0=int(sys.argv[5]) if len(sys.argv)>5 else 200
src=open("dunkv.py").read();a=src.index('await pg.evaluate("""async()=>');b=src.index('rows=[]');INIT=src[a:b].strip()[len('await pg.evaluate("""'):-4]
INIT=INIT.replace("L=[q.rx*.45+(rx-dirOf(0)*1)*.55,6.6,q.ry*.4+25*.6]","L=[q.rx*.62+(rx-dirOf(0)*1)*.38,5.7,q.ry*.4+25*.6]").replace("g.eye=[L[0]-dirOf(0)*5,7.5,L[2]+19]","g.eye=[L[0]-dirOf(0)*(window.EX||4),6.5,L[2]+15.5]")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);errs=[]
        pg=await b.new_page(viewport={"width":760,"height":760});pg.on("pageerror",lambda e:errs.append(str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);await pg.evaluate(INIT);await pg.evaluate('''()=>{window.g3Cam=function(dt){const g=ARC.gl,q=foc,as=g.cv.width/g.cv.height,rx=rimOf(0),a=Math.atan2(25-q.ry,rx-q.rx)+(window.CA||1.25),c=window.cen||(window.cen=[q.rx,q.ry]),k=1-Math.exp(-dt*6);c[0]+=(q.rx-c[0])*k;c[1]+=(q.ry-c[1])*k;if(Math.hypot(q.rx-c[0],q.ry-c[1])>6){c[0]=q.rx;c[1]=q.ry;}const L=[c[0],4.9,c[1]];g.eye=[L[0]+Math.cos(a)*15,5.6,L[2]+Math.sin(a)*15];g.look=L;g.fov=.72;g.as=as;g.vp=g3Mul(g3Persp(.72,as,1.5,320),g3Look(g.eye,L));};}''')
        rows=[]
        for m in MODES:
            m,_,opt=m.partition(":")
            print(m,await pg.evaluate("""([m,opt])=>{const A=ARC;window.JV=null;A.ball.shot=null;A.ball.pass=null;A.ball.free=false;A.gl.ls=null;A.state='live';A.timer=0;A.next=null;A.shot=25;A.clock=200;arcHalfSet(0);const hook=['hook','turn','leg'].includes(m),me=A.P[hook?4:1];A.P.forEach(q=>{q.rx=undefined;q.fol=0;q.dk=null;q.cel=0;q.kd9=null;q.sd=1;q.z=0;q.vz=0;q.post=false;q.mvT=0;});A.ctrl=A.P.indexOf(me);A.ball.h=me;window.foc=me;me.p.ht=hook?82:77;me.r=Object.assign({},me.r,{dnk:70,fin:80,thr:85,mid:85});me.sf=null;me.p.form=opt==='back'?'pure':opt||'pure';A.l2=m!=='leg'&&hook;me.lk=null;const d=dirOf(0),D0={three:23.5,pull:21,fade:14,hook:8,step:19,catch:23.5,drift:20,deep:27,turn:13,leg:14}[m]||16,U={x:rimOf(0),y:25},an=m==='three'||m==='catch'?.9:.5;const P=(r)=>[rimOf(0)-d*r*Math.cos(an),25+r*Math.sin(an)];[me.x,me.y]=P(D0);window._pin=pin;A.md9=false;A.keys={};A.joy={x:0,y:0,on:false};window.arcPF=()=>{};window.arcFoulP=()=>0;const run=m==='pull'||m==='drift';if(run){const s=m==='drift'?1.35:0,ux=d*Math.cos(an),uy=-Math.sin(an);const c=Math.cos(s),n=Math.sin(s),vx=ux*c-uy*n,vy=ux*n+uy*c;me.x-=vx*10;me.y-=vy*10;if(m==='drift'){me.x+=vx*4;me.y+=vy*4;}A.joy={x:vx,y:vy,on:true};fr(26);}else fr(14);if(m==='catch'){const p=A.P[0];p.x=me.x-d*2;p.y=8;p.rx=p.x;p.ry=p.y;A.ball.h=p;A.ctrl=0;window.pin=()=>A.P.forEach(q=>{if(q!==foc&&q!==p){q.x=20+q.i*5;q.y=q.team?3:47;q.vx=q.vy=0;}});fr(4);A.oopTo=null;arcPassTo(p,me);let k=0;while(A.ball.h!==me&&k++<60){fr(1);}window.JK=k;A.ctrl=A.P.indexOf(me);}A.joy={x:0,y:0,on:false};if(m==='step'){arcDrib(me,-d,.2,'step');fr(16);}if(['fade','leg','turn'].includes(m))A.md9=true;if(m==='fade'||m==='turn'){const L=Math.hypot(rimOf(0)-me.x,25-me.y);A.joy=opt?{x:0,y:0,on:false}:{x:-(25-me.y)/L*.9,y:(rimOf(0)-me.x)/L*.9,on:true};}if(m==='catch'){me.vx=me.vy=0;me.asT=1.5;}A.shT=0;arcA(true);window.JV={me,t:0};return m+' rt '+formOf(me).rt.toFixed(2)+' d '+Math.hypot(rimOf(0)-me.x,25-me.y).toFixed(1)+' v '+Math.hypot(me.vx,me.vy).toFixed(1);}""",[m,opt]))
            await pg.evaluate("""()=>{window.fr0=window.fr0||fr;window.fr=(n)=>{for(let i=0;i<n;i++){fr0(1);if(JV&&JV.me.jm&&!JV.l){JV.l=1;(window.JL=window.JL||[]).push(JV.me.jm.ty);}if(window.JV&&!JV.rel){JV.t+=1/60;if(JV.t>=formOf(JV.me).rt-.008){JV.rel=1;arcA(false);if(ARC.ball.shot)ARC.ball.shot.made=true;}}}};}""")
            row=[]
            for k in range(N):
                await pg.evaluate("(n)=>{for(let i=0;i<n;i++){fr(1);const V=ARC.P[9];if(window._V&&ARC.state==='dead'&&!V.kd9&&!window._k){window._k=1;V.kd9={t:0};V.stuck=1.7;V.ank=0;V.vz=-5;}}g3Draw(.0001);}",STEP);await pg.screenshot(path=OUT+".t.png");row.append(Image.open(OUT+".t.png").convert("RGB").crop((60,20,700,660)).resize((W0,W0)))
            rows.append(row);await pg.evaluate("()=>{window.pin=window._pin}")
        W=Image.new("RGB",(W0*N,W0*len(rows)))
        for j,r in enumerate(rows):
            for i,im in enumerate(r): W.paste(im,(i*W0,j*W0))
        print(await pg.evaluate('()=>window.JL'));W.save(OUT);print(errs[:3]);await b.close()
asyncio.run(main())
