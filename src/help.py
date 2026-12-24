# on-ball defense: FILE N
import asyncio,sys
from playwright.async_api import async_playwright
s=open("board.py").read()
JS=s.split('JS="""')[1].split('"""')[0]
head=JS[:JS.index("const out=[clips")]
body="""const out=[];
const run=(t,mode)=>{const S={n:0,p:0,to:0,ft:0,rim:0,rcon:0,rmk:0,kick:0,k3:0,kcon:0,kmk:0,kd:0,ccon:0,dump:0,dmk:0,none:0,hd:0,hn:0,ofl:0};for(let k=0;k<NN;k++){setR();const ii=k%3;rs(t);for(let i=0;i<30;i++)st();if(A.state!=='live')continue;A.pr=null;A.pl=null;A.plT=99;A.lp=null;A.P.forEach(q=>{q.scr=null;q.cut=null;q.slT=-3;q.mo=2;q.ob9=null;});A.hp9=null;A.cutT=9;A.ball.pass=null;A.ball.free=false;A.ball.shot=null;const c=A.P[t*5+ii],D=A.P[(1-t)*5+ii],sd=k%2?1:-1;c.x=mir(t,67);c.y=25+sd*6;c.vx=dirOf(t)*8;c.vy=0;const L0=Math.hypot(rimOf(t)-c.x,25-c.y);D.x=c.x-dirOf(t)*.5;D.y=c.y+sd*2.6;D.vx=D.vy=0;D.lag=.7;
 const sp=[[0,0],[68,25-sd*16],[72,25+sd*21],[87,25-sd*21],[87,25-sd*8]];A.P.forEach(q=>{if(q.team===t){q.man=(1-t)*5+q.i;if(q!==c){const K=sp[q.i===0?ii:q.i];q.x=mir(t,K[0]);q.y=K[1];q.th=arcTh(t,q.x,q.y);q.ring=q.i<4;}}});A.P.forEach(q=>{if(q.team!==t){q.man=t*5+q.i;if(q!==D){const m=A.P[q.man];q.x=m.x+(rimOf(t)-m.x)*.35;q.y=m.y+(25-m.y)*.35;}}});A.P.forEach(q=>{q.rx=q.x;q.ry=q.y;});
 A.ball.h=c;A.crossed=true;A.shot=18;A.mmK=0;A.oopCd=30;A.hT=.5;A.hb9=c;A.br9=.2;if(t===0)A.ctrl=ii;else A.ctrl=(1-t)*5+ii;if(t===1)c.dv9=2;
 let i=0,sh=null,kk=null,cc=0;for(;i<60*8;i++){const L=Math.hypot(rimOf(t)-c.x,25-c.y);if(t===0&&A.state==='live'&&A.ball.h){const me=A.ball.h;A.ctrl=A.P.indexOf(me);if(me===c){const x=(rimOf(0)-c.x)/L,y=(25-c.y)/L;A.keys.Shift=true;A.joy={x,y,on:true};const help=A.P.some(z=>z.team&&z!==D&&arcD2(z,c)<5.5&&(z.x-c.x)*x+(z.y-c.y)*y>1);if(mode==='kick'&&help&&L<16&&!A.aDown){let b=null;A.P.forEach(q=>{if(q.team===0&&q!==c){const r=arcRead(c,q);if(!b||r.v>b.v)b=r;}});if(b){A.joy={x:0,y:0,on:false};A.keys.Shift=false;arcPassTo(c,b.q);}}else if(!A.aDown&&L<6.5)arcA(true);}else{A.joy={x:0,y:0,on:false};A.keys.Shift=false;const l2=Math.hypot(rimOf(0)-me.x,25-me.y);if(!A.aDown&&(me.g9||0)<i-3)arcA(true);}
   if(A.aDown&&(performance.now()-A.aT)/1000>formOf(me).rt-.02)arcA(false);}
  st();if(A.ball.h&&A.ball.h.team===t&&A.ball.h!==c&&!kk){kk=A.ball.h;S.kick++;kk.g9=i;S.ccon+=Math.min(12,arcContest(kk));S.kd+=Math.hypot(kk.x-rimOf(t),kk.y-25);}
  if(A.ball.shot&&!sh){sh=A.ball.shot;const q=sh.by,cn=Math.min(9,arcContest(q));if(q===c&&!kk){S.rim++;S.rcon+=cn;if(sh.made)S.rmk++;}else if(sh.pts===3){S.k3++;S.kcon+=cn;if(sh.made)S.kmk++;}else{S.dump++;if(sh.made)S.dmk++;}}if(A.state==='dead'||A.off!==t||sh&&!A.ball.shot)break;}
 S.n++;S.p+=A.score[t];S.ft+=A.tf[1-t];S.ofl+=A.tf[t];if(!sh&&A.off!==t)S.to++;else if(!sh)S.none++;}
 const P=x=>Math.round(x/S.n*100)+'%',Q=(a,b)=>b?Math.round(a/b*100):'-';return 'n '+S.n+' PPP '+(S.p/S.n).toFixed(2)+' | driver shoots '+P(S.rim)+'@'+Q(S.rmk,S.rim)+' con '+(S.rcon/Math.max(1,S.rim)).toFixed(1)+' | passes '+P(S.kick)+' catch-room '+(S.ccon/Math.max(1,S.kick)).toFixed(1)+' dist '+(S.kd/Math.max(1,S.kick)).toFixed(0)+' | 3s '+P(S.k3)+'@'+Q(S.kmk,S.k3)+' con '+(S.kcon/Math.max(1,S.k3)).toFixed(1)+' | 2s '+P(S.dump)+'@'+Q(S.dmk,S.dump)+' | TO '+P(S.to)+' foul '+P(S.ft)+' charge '+P(S.ofl)+' none '+P(S.none);};
out.push('cpu beat man   '+run(1,''));out.push('user goes up   '+run(0,'go'));out.push('user kicks it  '+run(0,'kick'));
return out.join(String.fromCharCode(10));}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":600,"height":340});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600);print(await pg.evaluate(head_+body,[int(sys.argv[2]),""]));print(errs[:3]);await b.close()
head_=head
asyncio.run(main())
