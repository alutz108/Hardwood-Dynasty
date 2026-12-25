import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);errs=[]
        pg=await b.new_page(viewport={"width":600,"height":300});pg.on("pageerror",lambda e:errs.append(str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);await pg.evaluate("()=>{UI.show='off'}")
        import re;S=re.search(r'SETUP="""(.*?)"""',open("soak4.py").read(),re.S).group(1);await pg.evaluate(S,"Duke");await pg.evaluate("()=>adv(.1)")
        print(await pg.evaluate("""()=>{window.vt=performance.now();performance.now=()=>vt;const A=ARC,out={};for(const hold of [0,1])for(const k of [62,74,82,92]){const o={n:0,made:0,ty:{},T:0,end:0,nan:0,x:0};for(let i=0;i<40;i++){A.ft=null;A.ibs=null;A.cr&&(A.cr.e=.3);arcHalfSet(0);A.crossed=true;A.state='live';A.next=null;const q=A.P[2];q.p.ht=79;q.r=Object.assign({},q.r,{dnk:k});q.kd9=null;q.dk=null;A.ctrl=2;A.ball.h=q;A.P.forEach(z=>{if(z!==q){z.x=30+z.i*3;z.y=z.team?4:46;z.rx=z.x;z.ry=z.y;}});const d=dirOf(0);q.x=rimOf(0)-d*(8+Math.random()*3);q.y=25+(Math.random()-.5)*16;q.vx=d*15;q.vy=(25-q.y)*.5;q.rx=q.x;q.ry=q.y;q.z=0;A.keys={Shift:true};arcA(true);if(!A.ball.shot||A.ball.shot.kind!=='dunk'){arcA(false);continue;}o.n++;let t=0,rel=false;while(q.dk||t<.05){vt+=1000/60;t+=1/60;if(!hold&&!rel&&t>.10){arcA(false);rel=true;}arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);A.gl.t+=1/60;if(A.state==='dead'&&!o._){o.made++;o.T+=t;o._=1;}if(![q.x,q.y,q.z,...q.hL,...q.hR,...q.hp.G.flat()].every(Number.isFinite))o.nan++;if(t>6)break;}o.ty[A.gl.ls.dty]=(o.ty[A.gl.ls.dty]||0)+1;o.end=Math.max(o.end,t);o.x=Math.max(o.x,Math.abs(q.x-rimOf(0)));o._=0;if(hold)arcA(false);A.keys={};}out[(hold?'hold ':'tap ')+k]=JSON.stringify({n:o.n,made:o.made,t:+(o.T/Math.max(1,o.made)).toFixed(2),longest:+o.end.toFixed(1),nan:o.nan,ty:o.ty});}return JSON.stringify(out,null,1).replace(/\\\\"/g,'');}"""))
        print("errs",errs);await b.close()
asyncio.run(main())
