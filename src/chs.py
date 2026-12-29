# python3 chs.py FILE : he's by his man at half court. how far ahead is he at the rim?
import sys,asyncio
from playwright.async_api import async_playwright
JS="""async()=>{let sd=99;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const f=n=>TEAMDEF.findIndex(t=>t.name===n);newGame(f('Maryland'),'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};arcOpen({h:f('Maryland'),a:f('Georgia Tech'),d:3},{mins:8});await new Promise(r=>{const g=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(g,100);g();});const A=ARC,g=A.gl;A.intro=0;A.show=null;SFX.on=false;window.vt=performance.now();performance.now=()=>vt;GP.use=true;const out=[];
const st=()=>{vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;};
const run=(hs,ds,brk,who,drb)=>{let gap=0,n=0,t=0,vh=0,vd=0,g1=0;for(let k=0;k<6;k++){arcHalfSet(who);A.clock=300;A.shot=26;A.leg=[1,1];const B=who*5,h=A.P[B],D=A.P[(1-who)*5];h.r={...h.r,spd:hs,drb:drb||78};D.r={...D.r,spd:ds,pdf:72};[h,D].forEach(q=>{q.lag=q.stuck=0;q.e&&(q.e.en=1);});
A.P.forEach((z,i)=>{if(z!==h&&z!==D){z.x=mir(who,z.team===who?20+i:14+i);z.y=3+i*4.6;z.vx=z.vy=0;}});A.ball.h=h;A.ctrl=who===0?0:0;if(who===1){A.ctrl=1;}const dx=dirOf(who),L=k%2?1:-1;h.x=mir(who,46);h.y=25+L*4;h.vx=dx*17;h.vy=0;D.x=mir(who,45.2);D.y=h.y-L*2.4;D.vx=dx*11;D.vy=0;A.crossed=true;A.brk=brk?3:0;if(brk){try{A.brk=arcBrk(who)||3;}catch(e){}}A.turbo[0]=1;D.man=B;A.state='live';let i=0,d0=0;for(;i<60*4;i++){if(who===0){A.keys.Shift=true;const Lr=Math.hypot(rimOf(0)-h.x,25-h.y)||1;A.joy={x:(rimOf(0)-h.x)/Lr,y:(25-h.y)/Lr,on:true};A.gl.cam=0;const c=arcCamV;window.arcCamV=(x,y)=>({x,y});st();window.arcCamV=c;}else{A.joy={x:0,y:0,on:false};A.keys.Shift=false;st();}
const rd=Math.hypot(h.x-rimOf(who),h.y-25);if(i===30)g1+=Math.hypot(D.x-rimOf(who),D.y-25)-rd;vh=Math.max(vh,Math.hypot(h.vx,h.vy));vd=Math.max(vd,Math.hypot(D.vx,D.vy));if(rd<5.5||A.ball.h!==h)break;}
if(A.ball.h!==h&&Math.hypot(h.x-rimOf(who),h.y-25)>9)continue;gap+=Math.hypot(D.x-rimOf(who),D.y-25)-Math.hypot(h.x-rimOf(who),h.y-25);t+=i/60;n++;}A.keys.Shift=false;return `${who?'CPU ball':'you    '} speed ${hs} v ${ds} ${brk?'break':'half court'}: lead after .5s ${(g1/6).toFixed(1)} ft, at the rim ${(gap/n).toFixed(1)} ft (${(t/n).toFixed(2)}s, top ${vh.toFixed(1)} v ${vd.toFixed(1)}) n${n}`;};
const P0=A.P[0].r.spd+'/'+A.P[0].r.drb,P1=A.P[5].r.spd+'/'+A.P[5].r.pdf;out.push('Maryland PG speed/handle '+P0+', Georgia Tech PG speed/D '+P1);
for(const b of [0,1])for(const [a,c] of [[80,80],[88,78],[78,88],[70,92]])out.push(run(a,c,b,0));for(const [a,c] of [[80,80],[88,78],[78,88]])out.push(run(a,c,1,1));return out.join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);print(await pg.evaluate(JS));await b.close()
asyncio.run(main())
