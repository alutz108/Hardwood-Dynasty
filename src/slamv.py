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
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);await pg.evaluate(INIT)
        rows=[]
        for m in MODES:
            m,_,opt=m.partition(":")
            print(m,await pg.evaluate("""([m,opt])=>{const A=ARC;A.ball.shot=null;A.gl.ls=null;A.state='live';A.timer=0;A.next=null;arcHalfSet(0);const big=['two','drop','put','oop2'].includes(m)||opt==='big';A.P.forEach(q=>{q.rx=undefined;q.fol=0;q.dk=null;q.cel=0;q.kd9=null;q.sd=1;});const me=A.P[big?4:2];A.ctrl=A.P.indexOf(me);A.ball.h=me;window.foc=me;me.p.ht=big?83:79;me.r=Object.assign({},me.r,{dnk:92});me.lk=null;const d=dirOf(0),near=['drop','put','two'].includes(m);me.x=rimOf(0)-d*(near?4.5:12);me.y=m==='rev'?18:opt==='base'?14:24.5;window.arcDunkType=()=>m;fr(12);me.x=rimOf(0)-d*(near?5.5:opt==='base'?4:12.5);if(!near)me.vx=d*16;if(m==='put'||m.startsWith('oop')){me.x=rimOf(0)-d*4;me.z=1.6;me.vx=0;}if(opt==='left')me.sd=-1;window._pin=pin;const V=A.P[9];window._V=opt==='vic';window._k=0;if(opt==='vic'){window.pin=()=>A.P.forEach(q=>{if(q!==foc&&q!==V){q.x=20+q.i*5;q.y=q.team?3:47;q.vx=q.vy=0;}});V.x=rimOf(0)-d*4;V.stuck=0;V.y=25.5;V.rx=V.x;V.ry=V.y;}window.arcPF=()=>{};A.keys.Shift=true;const o=window.Math.random;arcShoot(me,1,m==='put'?'put':m.startsWith('oop')?'oop':false,true);if(!A.ball.shot)return 'noshot';A.ball.shot.made=true;A.ball.shot.foul=false;if(opt==='vic')A.ball.shot.vic=V;A.keys.Shift=false;const P=A.ball.shot.dkp;return [A.ball.shot.dty,'tg',P.tg.toFixed(2),'ta',P.ta.toFixed(2),'top',P.top.toFixed(1),'zp',(P.zp||0).toFixed(1)].join(' ');}""",[m,opt]))
            row=[]
            for k in range(N):
                await pg.evaluate("(n)=>{for(let i=0;i<n;i++){fr(1);const V=ARC.P[9];if(window._V&&ARC.state==='dead'&&!V.kd9&&!window._k){window._k=1;V.kd9={t:0};V.stuck=1.7;V.ank=0;V.vz=-5;}}g3Draw(.0001);}",STEP);await pg.screenshot(path=OUT+".t.png");row.append(Image.open(OUT+".t.png").convert("RGB").crop((60,20,700,660)).resize((W0,W0)))
            rows.append(row);await pg.evaluate("()=>{window.pin=window._pin}")
        W=Image.new("RGB",(W0*N,W0*len(rows)))
        for j,r in enumerate(rows):
            for i,im in enumerate(r): W.paste(im,(i*W0,j*W0))
        W.save(OUT);print(errs[:3]);await b.close()
asyncio.run(main())
