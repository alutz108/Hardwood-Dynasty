import asyncio,re,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);errs=[]
        pg=await b.new_page(viewport={"width":600,"height":300});pg.on("pageerror",lambda e:errs.append(str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);await pg.evaluate("()=>{UI.show='off'}")
        S=re.search(r'SETUP="""(.*?)"""',open("soak4.py").read(),re.S).group(1);await pg.evaluate(S,"Duke");await pg.evaluate("()=>adv(.1)")
        print(await pg.evaluate("""()=>{window.vt=performance.now();performance.now=()=>vt;const A=ARC,out=[];window.arcMustFoul=()=>{};window.arcPrTick=()=>{};
 const run=(nm,o)=>{const c={};let mk=0,n=0,blk=0;for(let i=0;i<60;i++){A.ft=null;A.ibs=null;arcHalfSet(0);A.crossed=true;A.state='live';A.next=null;A.timer=0;A.clock=200;A.shot=25;const q=A.P[0];q.r=Object.assign({},q.r,{dnk:50,fin:80,mid:78,drb:80});q.dk=null;q.kd9=null;q.z=0;q.vz=0;q.post=false;q.stuck=0;A.ctrl=0;A.ball.free=false;A.ball.pass=null;A.ball.h=q;A.ball.shot=null;A.gl.ls=null;A.aDown=0;const d=dirOf(0);A.P.forEach(z=>{if(z!==q){z.x=30+z.i*3;z.y=z.team?4:46;z.dk=null;z.z=0;z.vz=0;z.stuck=0;}z.kd9=null;});q.x=rimOf(0)-d*o.d;q.y=25+(i%2?1:-1)*2;if(o.wall){const w=A.P[9];w.x=rimOf(0)-d*3;w.y=25;w.vx=w.vy=0;}A.P.forEach(z=>{z.rx=z.x;z.ry=z.y;});q.vx=d*12;q.vy=0;A.keys={};A.joy={x:d*(o.lat?.5:1),y:o.lat||0,on:true};A.md9=!!o.mod;arcA(true);let s=A.ball.shot,t=0;if(!s){c.none=(c.none||0)+1;arcA(false);continue;}n++;while(t<3&&(q.dk||A.ball.shot===s)){vt+=1000/60;t+=1/60;if(!o.hold&&t>.08)arcA(false);arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);A.gl.t+=1/60;}arcA(false);c[s.fty||s.kind]=(c[s.fty||s.kind]||0)+1;if(s.made)mk++;}out.push(nm+' '+JSON.stringify(c)+' made '+mk+'/'+n);};
 run('drive, open      ',{d:8});run('drive, hold       ',{d:8,hold:1});run('drive, big waiting',{d:8,wall:1});run('  same, hold      ',{d:8,wall:1,hold:1});run('stick up          ',{d:8,lat:-.85});run('stick down        ',{d:8,lat:.85});run('modifier, 11 ft   ',{d:11,mod:1});run('modifier, 11, big ',{d:11,mod:1,wall:1});return out.join('\\n');}"""))
        print("errs",errs);await b.close()
asyncio.run(main())
