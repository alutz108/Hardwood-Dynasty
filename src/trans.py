# fast breaks: FILE N
import asyncio,sys
from playwright.async_api import async_playwright
s=open("board.py").read()
JS=s.split('JS="""')[1].split('"""')[0]
head=JS[:JS.index("const out=[clips")]
body="""const out=[];window.SY=['mot','mot'];window.GL=[.5,.5];arcSys=function(t){return SY[t]};window.arcRunTO=()=>false;if(typeof arcGlassR==='function')arcGlassR=function(t){return GL[t]};
const run=(t,sy,gl,from)=>{SY[t]=sy;SY[1-t]='mot';GL[1-t]=gl;UI.oreb9=null;const S={n:0,p:0,to:0,q:0,qm:0,k:{},hc:0,hn:0,wide:0,cor:0,rim:0,adv:0,t:0,run:0,none:0,ahead:0,con:0};for(let k=0;k<NN;k++){setR();rs(1-t);A.oopCd=30;A.scT9=undefined;if(window.arcGlassR)window.__gl=GL;
 /* the other team misses a shot from the wing or somebody gets a steal */
 for(let i=0;i<70;i++)st();if(A.state!=='live'||A.off!==1-t)continue;A.pl=null;A.pr=null;const by=A.P[(1-t)*5+(k%3)];A.ball.pass=null;A.ball.h=by;if(from==='steal'){by.x=mir(1-t,68);by.y=20+k%10;const z=A.P[t*5+(k%3)];z.x=by.x+dirOf(1-t)*2;z.y=by.y;arcTurnover(z,'','steal');}else{by.x=mir(1-t,70);by.y=k%2?10:40;by.z=2.3;by.vz=0;by.vx=by.vy=0;by.dk=null;arcShoot(by,.5);if(!A.ball.shot)continue;const s=A.ball.shot;s.made=from==='make';s.foul=false;s.fl=null;}
 let i=0,g=null,x0=0;for(;i<60*9;i++){st();if(from==='make'){if(A.off===t&&A.state==='live'&&A.ball.pass){g=1;break;}}else if(A.off===t&&A.ball.h&&A.ball.h.team===t&&A.state==='live'){g=1;break;}}if(!g)continue;S.n++;const s0=A.score[t],sc0=A.score.slice();
 let j=0,sh=null,cr=0,ph=0;for(;j<60*12;j++){st();const h=A.ball.h;if(A.off!==t)break;if(!cr&&h&&h.team===t&&(h.x-47)*dirOf(t)>0){cr=1;S.hc+=j/60;S.hn++;const O=A.P.filter(q=>q.team===t&&q!==h),D=A.P.filter(q=>q.team!==t);S.wide+=O.filter(q=>Math.abs(q.y-25)>15&&mir(t,q.x)>44).length;S.adv+=O.filter(q=>(q.x-h.x)*dirOf(t)>-4).length+1-D.filter(q=>(q.x-h.x)*dirOf(t)>-1).length;}
  if(cr===1&&j>cr&&h&&Math.hypot(h.x-rimOf(t),h.y-25)<24){cr=2;S.ahead++;const O=A.P.filter(q=>q.team===t&&q!==h);S.cor+=O.filter(q=>Math.abs(q.y-25)>17&&mir(t,q.x)>78).length;S.rim+=O.some(q=>Math.hypot(q.x-rimOf(t),q.y-25)<9)?1:0;}
  if(A.ball.shot&&A.ball.shot.by.team===t&&!sh){sh=A.ball.shot;S.t+=j/60;if(j<60*7){S.q++;if(sh.made)S.qm++;const K=sh.pts===3?'three':sh.kind==='dunk'?'dunk':sh.kind==='lay'?'lay':'mid';S.k[K]=(S.k[K]||0)+1;S.con+=Math.min(9,arcContest(sh.by));}else S.late=(S.late||0)+1;}if(A.state==='dead'||sh&&!A.ball.shot)break;}
 S.p+=A.score[t]-s0;if(!sh&&A.off!==t)S.to++;}
 const n=S.n,P=x=>Math.round(x/n*100)+'%';return 'n '+n+' PPP '+(S.p/n).toFixed(2)+' cross '+(S.hc/Math.max(1,S.hn)).toFixed(1)+'s | shot<7s '+P(S.q)+' '+JSON.stringify(S.k)+'@'+Math.round(S.qm/Math.max(1,S.q)*100)+' con '+(S.con/Math.max(1,S.q)).toFixed(1)+' | numbers '+(S.adv/Math.max(1,S.hn)).toFixed(1)+' wide '+(S.wide/Math.max(1,S.hn)).toFixed(1)+' corners '+(S.cor/Math.max(1,S.ahead)).toFixed(1)+' rimrun '+Math.round(S.rim/Math.max(1,S.ahead)*100)+'% | TO '+P(S.to);};
for(const f of['miss','steal','make'])for(const [sy,gl] of[['run',.9],['run',.1],['mot',.5],['slow',.5]]){try{out.push((f+' '+sy+' vs glass '+gl).padEnd(26)+run(1,sy,gl,f));}catch(e){out.push('ERR '+e.stack.slice(0,300));}}
return out.join(String.fromCharCode(10));}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":600,"height":340});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600);print(await pg.evaluate(head+body,[int(sys.argv[2]),""]));print(errs[:3]);await b.close()
asyncio.run(main())
