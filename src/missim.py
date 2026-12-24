import asyncio,sys
from playwright.async_api import async_playwright
JS="""async(NN)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;render();window.arcLoop=()=>{};arcOpen({h:id,a:20,d:3},{mins:4});await new Promise(r=>setTimeout(r,300));const A=ARC;A.intro=0;SFX.on=false;window.g3Cam=()=>{};window.vt=performance.now();performance.now=()=>vt;window.arcCoach=()=>{};
const base={mid:71,thr:69,drb:74,pas:72,fin:70,dnk:68,pdf:70,idf:70,stl:62,blk:60,reb:68,spd:72};
const setR=o=>A.P.forEach(q=>{q.r={...base};if(q.i>=3)Object.assign(q.r,{thr:q.i===3?64:48,mid:64,drb:56,spd:62,fin:76,dnk:80,idf:78,blk:76,pas:62,pdf:60});if(q.team===1){if(o==='shoot'){q.r.thr=Math.min(92,q.r.thr+16);}if(o==='brick')q.r.thr-=18;if(o==='loose'){q.r.drb-=16;q.r.pas-=14;}if(o==='handle'){q.r.drb+=16;q.r.pas+=14;q.r.spd+=8;}if(o==='star'){if(q.i===1)Object.assign(q.r,{thr:92,mid:93,fin:90,drb:86,spd:84});else{q.r.thr-=8;q.r.mid-=8;}}if(o==='post'&&q.i===4)Object.assign(q.r,{fin:94,dnk:92,mid:78});}q.p={...q.p,ht:[74,76,79,81,83][q.i]};q.lk=q.sf=q.skb=null;q.pts=0;});
const run=(d,o,fc)=>{setR(o);A.zs9=undefined;A.ps=null;A.P.forEach(q=>{q.role9=null;q.sk9=null;});const R0={n:0,p:0,to:0,v:0,s:{},t:0,star:0,sh:0};for(let k=0;k<NN;k++){Object.assign(A.d[0],{set:'man',press:'off',dbl:'off'},d);A.pnr0='auto';A.score=[0,0];A.P.forEach(q=>{q.pts=0;q.hot=0;q.lag=q.stuck=0;q.rx=undefined;});A.leg=[1,1];A.oopN=[0,0];A.oopCd=20;A.clock=200;A.tf=[0,0];A.nx=null;if(fc){arcInbound(1);}else{arcHalfSet(1);A.shot=24;A.cpuScrT=2;if(d.sw){const u=A.P[0],v=A.P[4],c=A.P[9];u.man=9;v.man=5;c.x=mir(1,68);c.y=34;c.th=arcTh(1,c.x,c.y);u.x=mir(1,71);u.y=33;v.x=mir(1,66);v.y=25;if(window.arcMQ){A.swT=(A.clk9||0)+1;A.mmK=4;}}const oD=window.arcDrib;}
 let shot=null,i=0,st=null;for(;i<60*32;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);A.gl.dt=1/60;g3Anim(1/60);if(![...A.P.flatMap(q=>[q.x,q.y])].every(Number.isFinite))throw new Error('nan '+JSON.stringify(d));if(A.ball.shot&&A.ball.shot!==st){st=A.ball.shot;if(!shot){shot=st;const dd=Math.hypot(st.sx-st.rim,st.sy-25),K=st.pts===3?'three':st.kind==='dunk'?'dunk':st.kind==='lay'||dd<9?'paint':'mid';R0.s[K]=(R0.s[K]||0)+1;{const w=['PG','SG','SF','PF','C'][st.by.i];R0.w=R0.w||{};R0.w[w]=(R0.w[w]||0)+1;}const G=(R0.g=R0.g||{});const g=G[K]=G[K]||[0,0,0,0];g[0]++;g[1]+=+st.made;g[2]+=Math.min(9,arcContest(st.by));const rr=st.by.r;g[3]+=K==='three'?rr.thr:K==='mid'?rr.mid:rr.fin;R0.src=R0.src||{};const sk=(A.pl?A.pl.k:A.lp&&A.clk9-A.lp.at<4?A.lp.k+'+':A.pr?'pr':'free');R0.src[sk]=(R0.src[sk]||0)+1;}}if(A.state==='dead'||A.off===0)break;}
 R0.n++;R0.t+=i/60;R0.p+=A.score[1];if(!shot){if(A.off===0)R0.to++;else R0.v++;}}
 return (JSON.stringify(d)+(fc?' [full]':'')+' vs '+(o||'avg')).padEnd(28)+' '+(R0.p/R0.n).toFixed(2)+' TO '+Math.round(R0.to/R0.n*100)+'% foul/viol '+Math.round(R0.v/R0.n*100)+'% '+(R0.t/R0.n).toFixed(0)+'s '+JSON.stringify(R0.w)+' | '+['dunk','paint','mid','three'].map(k=>k+' '+Math.round((R0.s[k]||0)/R0.n*100)).join(' ')+(DIAG?' // '+Object.entries(R0.g||{}).map(([k,g])=>k+' fg '+Math.round(g[1]/g[0]*100)+' con '+(g[2]/g[0]).toFixed(1)+' rt '+Math.round(g[3]/g[0])).join(' | ')+' // '+JSON.stringify(R0.src):'');};
const out=[];try{for(const [d,o,f] of LIST)out.push(run(d,o,f));}catch(e){out.push(e.stack);}return out.join('\\n');}"""
S=["man","deny","pack","z23","z32","z131","box1"]
sets=[[{"set":x},o,0] for o in ("","shoot","brick") for x in S]
star=[[{"set":x},"star",0] for x in ("man","box1")]+[[{"dbl":"star"},"star",0],[{"dbl":"off"},"post",0],[{"dbl":"post"},"post",0]]
pr=[[{"press":x},o,1] for o in ("","loose","handle") for x in ("off","man","run","face","d1211","d221","d131")]
import json
Z=[[{"set":"z32"},o,0] for o in ("","shoot","brick")]
avg2=[[{'set':'man'},'',0],[{'set':'man','sw':1},'',0],[{'set':'man','sw':1},'post',0],[{'set':'man','sw':1},'handle',0]]
avg3=[[{'set':x},o,0] for o in ('','shoot','brick','post') for x in ('man','z23','pack')] #sims2
L={'a2':avg2,"z":Z,"sets":sets,"star":star,"press":pr,"avg":sets[:7]}[sys.argv[2]]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":600,"height":340});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        print(await pg.evaluate(JS.replace('DIAG','1' if len(sys.argv)>3 else '0').replace("LIST",json.dumps(L)),int(sys.argv[1])));print(errs[:3]);await b.close()
asyncio.run(main())
