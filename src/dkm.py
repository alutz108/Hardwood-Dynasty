# breakaways to the end: makes, types, and the real-roster share of players who can
import asyncio,sys
from playwright.async_api import async_playwright
JS=open('/home/claude/fo/dkd2.py').read().split('JS="""')[1].split('"""')[0]
i=JS.index("const sh=c=>");JS=JS[:i]+"""const mk=(i,ht,dnk,fin,tb)=>{let m=0,n=0,ty={};for(let k=0;k<30;k++){A.ft=null;A.rp=null;arcHalfSet(0);A.clock=300;A.shot=20;const h=A.P[i];h.r={...h.r,dnk,fin};const p0=h.p;h.p={...h.p,ht};h.lag=h.stuck=0;A.P.forEach((z,j)=>{if(z!==h){z.x=mir(0,30+j);z.y=4+j*4.4;z.vx=z.vy=0;}});A.ball.h=h;A.ctrl=i;h.post=null;const rm=rimOf(0),dx=dirOf(0);h.x=rm-dx*13;h.y=25+(k%3-1)*4;h.vx=dx*18;h.vy=0;A.state='live';A.keys.Shift=!!tb;A.turbo[0]=1;const go=()=>{const L=Math.hypot(rm-h.x,25-h.y)||1;A.joy={x:(rm-h.x)/L,y:(25-h.y)/L,on:true};return L;};const s0=A.score[0];let pr=0,done=0;for(let z=0;z<200;z++){const L=go();if(!pr&&L<(tb?13:9)){pr=1;arcA(true);}if(pr&&pr++===8)arcA(false);st();const s=A.ball.shot;if(s&&!done){done=1;const t=(s.kind==='dunk'?'dunk:':'lay:')+(s.dty||s.fnp&&s.fnp.ty||'');ty[t]=(ty[t]||0)+1;}if(A.score[0]>s0){m++;break;}if(done&&!A.ball.shot&&!h.dk&&A.state==='live'&&z>60)break;}n++;h.p=p0;}A.keys.Shift=false;return m+'/'+n+' '+JSON.stringify(ty);};
for(const [n,i,ht,dk,fin] of [['PG 6-5 53',0,77,53,75],['PG 6-2 53',0,74,53,72],['PG 6-1 49',0,73,49,72],['SF 6-7 70',2,79,70,70],['SF 6-7 88',2,79,88,75],['C 6-10 60',4,82,60,62]])out.push(n+': tap '+mk(i,ht,dk,fin,0)+' | turbo '+mk(i,ht,dk,fin,1));return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
