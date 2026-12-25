import asyncio,re,json
from playwright.async_api import async_playwright
SETUP=re.search(r'SETUP="""(.*?)"""',open("soak4.py").read(),re.S).group(1).replace("mins:4","mins:8")
JS="""([m,c,poss,N,o,d])=>{const A=ARC,out={first:[],n3:0,n2:0,end:[],to:0,fouls:0,win:0,tie:0,heave:0,noshot:0,air:0,cut:0};let ended=0;window.arcPeriodEnd=()=>{ended=1;A.state='x';};window.arcFtBegin0=window.arcFtBegin0||arcFtBegin;window.rcMark=()=>{};
 for(let n=0;n<N;n++){ended=0;A.ft=null;A.ibs=null;A.per=2;A.bz=0;A.clock=c;A.score=[50,50+m];A.tos=[2,2];A.tf=[4,4];A.lto=0;A.f3=undefined;A.lt={o:o||'auto',d:d||'auto'};A.pl&&arcPlEnd();A.pr&&arcPrEnd();A.n3=null;A.d[0].set='man';A.d[1].set='man';A.d[0].press=A.d[1].press='off';A.ros.flat().forEach(e=>{e.pf=0;e.out=false;e.en=.8;e.ht=0;e.hl=0;});A.toW=0;A.lhW=0;A.goT=0;A.pcT=undefined;A.rn=[0,0];arcHalfSet(poss);A.crossed=true;A.state='live';A.shot=30;A.poN=(A.poN||0)+1;A.brk=0;let sh=null,f0=A.tf.slice(),t0=A.tos[1],i=0,got=0;
  for(;i<60*200&&!ended;i++){const st=A.state;arcStep(1/60);if(!A.gl.hp||1){g3Dunk(1/60);}A.gl.t+=1/60;A.gl.dt=1/60;const s=A.ball.shot;if(s&&!s.ft&&s!==got){got=s;if(s.by.team===1){if(!sh){sh=s;out.first.push(A.clock);out.mk=(out.mk||0)+(s.made?1:0);out.cn=(out.cn||0)+arcD2(s.by,arcNearest(s.by,0));out.tk=out.tk||{};out.tk[s.kind]=(out.tk[s.kind]||0)+1;if(s.pts===3)out.n3++;else out.n2++;if(Math.hypot(s.sx-s.rim,s.sy-25)>32)out.heave++;}}if(A.clock<=0.05)out.air++;}if(ended&&got&&A.ball.shot)out.cut++;}
  if(!sh)out.noshot++;out.to+=t0-A.tos[1];out.fouls+=A.tf[0]+A.tf[1]-f0[0]-f0[1];const D=A.score[1]-A.score[0];if(D>0)out.win++;else if(!D)out.tie++;if(!ended)out.stuck=(out.stuck||0)+1;}
 const F=out.first.sort((a,b)=>a-b),q=p=>F.length?+F[Math.floor(F.length*p)].toFixed(1):null;return `first cpu shot at ${q(.25)}/${q(.5)}/${q(.75)}s left | 3s ${out.n3} 2s ${out.n2} heave ${out.heave} none ${out.noshot} | made ${Math.round(100*out.mk/(out.n3+out.n2))}% def ${(out.cn/(out.n3+out.n2)).toFixed(1)}ft ${JSON.stringify(out.tk)} | TO ${(out.to/N).toFixed(2)} fouls ${(out.fouls/N).toFixed(1)} | cpu win ${Math.round(out.win/N*100)}% tie ${Math.round(out.tie/N*100)}% | at horn ${out.air} cut ${out.cut}${out.stuck?' STUCK '+out.stuck:''}`;}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);errs=[]
        pg=await b.new_page(viewport={"width":600,"height":300});pg.on("pageerror",lambda e:errs.append(str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600);await pg.evaluate("()=>{UI.show='off'}");await pg.evaluate(SETUP,"Maryland");await pg.evaluate("()=>adv(.1)")
        for n,a in [("cpu ball tied 28s",[0,28,1,40]),("cpu ball down 1 25s",[-1,25,1,40]),("cpu ball down 3 12s",[-3,12,1,40]),("cpu ball down 5 35s",[-5,35,1,30]),("cpu ball up 2 40s",[2,40,1,30]),("user ball, cpu down 2 30s",[-2,30,0,24]),("user ball, cpu up 3 7s",[3,7,0,30]),("cpu up 1, you call foul now 25s",[1,25,1,24,'auto','foul']),("cpu ball down 3 12s, you no threes",[-3,12,1,30,'auto','no3']),("cpu ball down 2 4s",[-2,4,1,30])]:
            print(n,"|",await pg.evaluate(JS,a+[None]*(6-len(a))))
        print("errs",errs);await b.close()
asyncio.run(main())
