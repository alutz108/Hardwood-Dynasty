# runs every motion action on the real floor and draws where everybody went
import asyncio,sys,json
from playwright.async_api import async_playwright
JS="""async([styles,N])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};window.vt=performance.now();performance.now=()=>vt;SFX.on=false;const out={};
arcOpen({h:id,a:20,d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,60);f();});const A=ARC,g=A.gl;A.intro=0;A.show=null;A.showW=0;UI.subs='auto';UI.oauto='off';A.d[1].set='man';A.d0.kP9=0;
const step=()=>{vt+=1000/60;A.joy={x:0,y:0,on:false};arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;};
for(const sy of styles)for(const k of MOS[sy]){const R={n:0,done:0,sec:0,open3:0,rim:0,bestV:0,P:null,scr:0};for(let n=0;n<N;n++){UI.osys=sy;A.clock=400;A.ft=null;arcHalfSet(0);for(let i=0;i<50;i++)step();const h=A.ball.h;if(!h||h.team){continue;}A.ctrl=A.P.indexOf(h);h.x=mir(0,66);h.y=25+(n%2?7:-7);A.shot=28;A.moU=[];A.moG=0;A.moW=0;if(!moRun(0,1,k))continue;R.n++;const p=A.pl,sg=p.sg,H=h.i,T={};for(const c in p.R)T[c]=[];let mx=0,o3=0,rm=0,sc=new Set();for(let i=0;i<60*13&&A.pl===p;i++){A.ctrl=A.P.indexOf(p.R.h);step();h.x=mir(0,66);if(i%4===0)for(const c in p.R){const q=p.R[c];T[c].push([+mir(0,q.x).toFixed(1),+((q.y-25)*sg).toFixed(1)]);if(q.scr&&q.scr.ph==='set')sc.add(c);if(q!==h){const r=arcRead(h,q);if(r.r<.4){mx=Math.max(mx,r.v);if(r.d>21.5&&r.ce>3.2&&q.r.thr>=62)o3=1;if(r.d<8&&r.con>3)rm=1;}}}R.t=i/60;}
R.sec+=R.t;R.open3+=o3;R.rim+=rm;R.bestV+=mx;R.scr+=sc.size>0?1:0;if(!A.pl)R.done++;if(!R.P||T.a&&T.a.length>R.P.a.length&&n<3)R.P=T;arcPlEnd();}
out[sy+':'+k]={n:R.n,nm:PLAYS[k].n,done:R.done,sec:+(R.sec/R.n).toFixed(1),open3:+(R.open3/R.n).toFixed(2),rim:+(R.rim/R.n).toFixed(2),best:+(R.bestV/R.n).toFixed(2),scr:+(R.scr/R.n).toFixed(2),P:R.P};}return JSON.stringify(out);}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500);o=json.loads(await pg.evaluate(JS,[sys.argv[1].split(","),int(sys.argv[2])]));json.dump(o,open(sys.argv[3],"w"))
        for k,v in o.items():print(k.ljust(10),v["nm"].ljust(18),{x:v[x] for x in("n","done","sec","open3","rim","best","scr")})
        await b.close()
asyncio.run(main())
