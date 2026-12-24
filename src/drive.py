# on-ball defense: FILE N
import asyncio,sys
from playwright.async_api import async_playwright
s=open("board.py").read()
JS=s.split('JS="""')[1].split('"""')[0]
head=JS[:JS.index("const out=[clips")]
body="""const out=[];
const run=(t,v,mode,gd)=>{const S={n:0,p:0,to:0,ft:0,ofl:0,fr:0,con:0,t:0,rim:0,pull:0,none:0,bod:0,sh:0,mk:0,dq:0};for(let k=0;k<NN;k++){setR();const ii=k%3;A.P.forEach(q=>{if(q.team===t&&q.i===ii){q.r.spd+=v;q.r.drb+=v;}});rs(t);for(let i=0;i<30;i++)st();if(A.state!=='live')continue;A.pr=null;A.pl=null;A.plT=99;A.P.forEach(q=>{q.scr=null;q.cut=null;q.slT=-3;});A.ball.pass=null;A.ball.free=false;A.ball.shot=null;const c=A.P[t*5+ii],D=A.P[(1-t)*5+ii];c.x=mir(t,66);c.y=25+(k%2?8:-8);c.vx=c.vy=0;const L0=Math.hypot(rimOf(t)-c.x,25-c.y);D.x=c.x+(rimOf(t)-c.x)/L0*3.6;D.y=c.y+(25-c.y)/L0*3.6;D.vx=D.vy=0;D.man=t*5+ii;c.man=(1-t)*5+ii;
 const sp=[[0,0],[68,46],[68,4],[86,45],[86,5]];A.P.forEach(q=>{if(q.team===t&&q!==c){q.x=mir(t,sp[q.i===0?ii:q.i][0]);q.y=sp[q.i===0?ii:q.i][1];const m=A.P[(1-t)*5+q.i];m.x=q.x+(rimOf(t)-q.x)*.35;m.y=q.y+(25-q.y)*.35;m.man=t*5+q.i;}});A.P.forEach(q=>{q.rx=q.x;q.ry=q.y;});
 A.ball.h=c;A.crossed=true;A.shot=22;A.mmK=0;A.oopCd=30;if(t===0)A.ctrl=ii;else{A.ctrl=gd?(1-t)*5+ii:(ii+1)%5;A.l2=!!gd;}
 let i=0,sh=null,f8=0,b0=A.bd8||0;for(;i<60*6;i++){const L=Math.hypot(rimOf(t)-c.x,25-c.y);if(A.ball.h===c&&A.state==='live'){if(t===0){const x=(rimOf(0)-c.x)/L,y=(25-c.y)/L;if(mode==='cross'&&i===20){const s=c.sd<0?1:-1;arcDrib(c,x*.3-y*s,y*.3+x*s);}A.keys.Shift=i>24;if(i>(mode==='cross'?30:10))A.joy={x,y,on:true};if(!A.aDown&&(L<7||i>260))arcA(true);else if(A.aDown&&(performance.now()-A.aT)/1000>formOf(c).rt-.02)arcA(false);}else if(i===12)c.dv9=1.9;}
  st();if(c.mvL&&c.mvL!==c._m){c._m=c.mvL;S.mv=(S.mv||0)+1;if(c.mvA&&c.mvA.r)S.bt=(S.bt||0)+1;}if(!f8&&L<9&&A.ball.h===c){f8=1;S.rim++;const fx=(rimOf(t)-c.x)/L,fy=(25-c.y)/L,dx=D.x-c.x,dy=D.y-c.y,d=Math.hypot(dx,dy);if(d<4&&(dx*fx+dy*fy)>0)S.fr++;S.dq+=i/60;}
  if(A.ball.shot&&!sh){sh=A.ball.shot;if(sh.by===c){S.sh++;S.con+=Math.min(9,arcContest(c));if(Math.hypot(sh.sx-sh.rim,sh.sy-25)>9)S.pull++;}}if(A.state==='dead'||A.off!==t||sh&&!A.ball.shot)break;}
 S.n++;S.t+=i/60;S.p+=A.score[t];S.ft+=A.tf[1-t];S.ofl+=A.tf[t];S.bod+=(A.bd8||0)-b0;if(!sh&&A.off!==t)S.to++;else if(!sh)S.none++;if(sh&&sh.by===c&&sh.made)S.mk++;}
 const P=x=>Math.round(x/S.n*100)+'%';return 'n '+S.n+' PPP '+(S.p/S.n).toFixed(2)+' got<9ft '+P(S.rim)+' in '+(S.dq/Math.max(1,S.rim)).toFixed(2)+'s D still in front '+Math.round(S.fr/Math.max(1,S.rim)*100)+'% ownshot '+P(S.sh)+'@'+Math.round(S.mk/Math.max(1,S.sh)*100)+' con '+(S.con/Math.max(1,S.sh)).toFixed(1)+' pull '+P(S.pull)+' TO '+P(S.to)+' foul '+P(S.ft)+' ofl '+P(S.ofl)+' none '+P(S.none)+' bite '+(S.bt||0)+'/'+(S.mv||0)+' bodies '+(S.bod/S.n).toFixed(1);};
for(const v of[0,14,-14]){out.push('user straight '+v+' '+run(0,v,'st'));out.push('user cross    '+v+' '+run(0,v,'cross'));out.push('cpu drive     '+v+' '+run(1,v));out.push('cpu v user L2 '+v+' '+run(1,v,'',1));}
return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":600,"height":340});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600);print(await pg.evaluate(head_+body,[int(sys.argv[2]),""]));print(errs[:3]);await b.close()
head_=head
asyncio.run(main())
