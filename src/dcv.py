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
        await pg.goto("file:///home/claude/fo/index_fo.html"+("#rim" if any(x in sys.argv[2] for x in("chase","stuff","help")) else ""));await pg.wait_for_timeout(500);await pg.evaluate(INIT);await pg.evaluate('''()=>{if(location.hash==='#rim'){window.g3Cam=function(dt){const g=ARC.gl,rx=rimOf(0),d=dirOf(0),L=[rx-d*2.6,6.6,25],as=g.cv.width/g.cv.height;g.eye=[rx-d*11,7.2,25+(window.RS||17)];g.look=L;g.fov=.74;g.as=as;g.vp=g3Mul(g3Persp(.74,as,1.5,320),g3Look(g.eye,L));};return;}window.g3Cam=function(dt){const g=ARC.gl,q=foc,as=g.cv.width/g.cv.height,rx=rimOf(0),a=Math.atan2(25-q.ry,rx-q.rx)+(window.CA||1.25),c=window.cen||(window.cen=[q.rx,q.ry]),k=1-Math.exp(-dt*6);c[0]+=(q.rx-c[0])*k;c[1]+=(q.ry-c[1])*k;if(Math.hypot(q.rx-c[0],q.ry-c[1])>6){c[0]=q.rx;c[1]=q.ry;}const L=[c[0],5.6,c[1]];g.eye=[L[0]+Math.cos(a)*(window.CD||17),5.8,L[2]+Math.sin(a)*(window.CD||17)];g.look=L;g.fov=.72;g.as=as;g.vp=g3Mul(g3Persp(.72,as,1.5,320),g3Look(g.eye,L));};}''')
        rows=[]
        for m in MODES:
            m,_,opt=m.partition(":")
            print(m,await pg.evaluate("""([m,opt])=>{const A=ARC;window.JV=null;A.ball.shot=null;A.ball.pass=null;A.ball.free=false;A.gl.ls=null;A.state='live';A.timer=0;A.next=null;A.shot=25;A.clock=200;A.loose=0;arcHalfSet(0);const me=A.P[1],V=A.P[m==='stuff'||m==='help'?9:7];A.P.forEach(q=>{q.rx=undefined;q.fol=0;q.dk=null;q.cel=0;q.kd9=null;q.sd=1;q.z=0;q.vz=0;q.post=false;q.mvT=0;q.dc=null;q.stuck=0;q.lag=0;});A.ctrl=1;A.ball.h=me;window.foc=me;me.p.ht=76;V.p.ht=m==='stuff'||m==='help'?83:79;V.r=Object.assign({},V.r,{blk:88,pdf:85,dnk:85,spd:80});me.r=Object.assign({},me.r,{dnk:75,fin:80,thr:85,mid:85});me.sf=null;me.p.form='pure';const d=dirOf(0),jump=['con','late','swat','tip'].includes(m),D0=jump?16:m==='stuff'?11:10,an=.5;me.x=rimOf(0)-d*D0*Math.cos(an);me.y=25+D0*Math.sin(an);const ux=(rimOf(0)-me.x)/D0,uy=(25-me.y)/D0;window._pin=pin;window.pin=()=>A.P.forEach(q=>{if(q!==me&&q!==V){q.x=20+q.i*5;q.y=q.team?3:47;q.vx=q.vy=0;}});const g={con:4,late:8.5,swat:2.8,tip:2.8,chase:-5.5,stuff:8,help:7.5}[m];V.x=me.x+ux*g;V.y=me.y+uy*g;if(m==='chase'){V.x+=uy*1.5;V.y-=ux*1.5;}window.arcPF=()=>{};window.arcFoulP=()=>0;A.keys={};A.joy={x:0,y:0,on:false};A.md9=false;V.man=1;window.dr0=window.dr0||dcRoll;window.dcRoll=(q,s,k)=>{if(m==='con'||m==='late')return;dcPlan(q,s,V,{chase:'pin',stuff:'stuff',help:'swat'}[m]||m,m==='chase');};if(!jump){const v=14;me.vx=ux*v;me.vy=uy*v;if(m==='chase'){V.vx=me.vx;V.vy=me.vy;}window.lyPick=()=>'lay';A.keys.Shift=m==='stuff';if(m==='stuff'){window.arcDunkType=()=>'one';me.r.dnk=90;}}fr(1);if(jump){A.shT=0;window.JV={me,t:0};arcA(true);}else {arcShoot(me,1,false,true);}return m+' '+(A.ball.shot?A.ball.shot.kind+' '+JSON.stringify(A.ball.shot.blk&&{t:A.ball.shot.blk.t.toFixed(2),ty:A.ball.shot.blk.ty}):'windup');}""",[m,opt]))
            await pg.evaluate("""()=>{window.fr0=window.fr0||fr;window.fr=(n)=>{for(let i=0;i<n;i++){fr0(1);if(window.JV&&!JV.rel){JV.t+=1/60;if(JV.t>=formOf(JV.me).rt-.008){JV.rel=1;arcA(false);}}}};}""")
            row=[]
            for k in range(N):
                await pg.evaluate("(n)=>{for(let i=0;i<n;i++){fr(1);const V=ARC.P[9];if(window._V&&ARC.state==='dead'&&!V.kd9&&!window._k){window._k=1;V.kd9={t:0};V.stuck=1.7;V.ank=0;V.vz=-5;}}g3Draw(.0001);}",STEP);await pg.screenshot(path=OUT+".t.png");row.append(Image.open(OUT+".t.png").convert("RGB").crop((60,20,700,660)).resize((W0,W0)))
            rows.append(row);await pg.evaluate("()=>{window.pin=window._pin}")
        W=Image.new("RGB",(W0*N,W0*len(rows)))
        for j,r in enumerate(rows):
            for i,im in enumerate(r): W.paste(im,(i*W0,j*W0))
        print(await pg.evaluate('()=>window.JL'));W.save(OUT);print(errs[:3]);await b.close()
asyncio.run(main())
