# python3 slip.py FILE N : how much the planted foot slides (ft/s), by situation
import sys,asyncio
from playwright.async_api import async_playwright
JS="""async(NN)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const id=TEAMDEF.findIndex(t=>t.name==='Maryland');newGame(id,'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};arcOpen({h:id,a:20,d:3},{mins:8});await new Promise(r=>{const f=()=>ARC.gl&&ARC.gl.hp?r():setTimeout(f,200);f();});const A=ARC,g=A.gl;A.intro=0;A.show=null;SFX.on=false;window.vt=performance.now();performance.now=()=>vt;UI.subs='auto';
const B={},add=(k,s,v)=>{const z=B[k]||(B[k]=[0,0,0]);z[0]++;z[1]+=s;z[2]+=v;};
for(let n=0;n<NN;n++){A.clock=300;A.ft=null;arcHalfSet(1);const h=A.P[9];if(n%2===0){A.ball.h=h;h.x=mir(1,84);h.y=n%4?17:33;const d=A.P[4];d.x=mir(1,87);d.y=n%4?18:32;A.P[5].x=mir(1,62);}
 for(let i=0;i<60*6;i++){vt+=1000/60;arcStep(1/60);if(!ARC)return 'closed';g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;
  if(A.off!==1||A.state==='dead')break;
  A.P.forEach(q=>{const S=q.hp;if(!S||!S.X.length||q.rz>.05||q.dk||q.jm)return;const F=['LeftFoot','RightFoot'].map(n=>hpW(S,S.X[HP.BI[n]])),p=q.sfp;q.sfp=F;if(!p||q.sfi!==i-1){q.sfi=i;return;}q.sfi=i;let best=9;F.forEach((f,k)=>{if(f[1]<(HP.ga||.9)*S.k+.10)best=Math.min(best,Math.hypot(f[0]-p[k][0],f[2]-p[k][2])*60);});if(best===9)return;const v=Math.hypot(q.svx,q.svy);const k=S.fwk>=1?'STEP '+(q.pdf9||q.post||q.ig?'post':v<1?'still':v<4?'slow':'mid'):q.ig||q.post?'post ball':q.pdf9?'post def':q.biT>0?'bumped':(q.hpB||0)>g.t-.35?'contact':v<1?'still':v<4?'slow':v<9?'mid':'fast';add(k,best,v);add(k+(best>2.2?' SLIDE':' ok'),best,v);});}}
return Object.entries(B).sort().map(([k,z])=>k.padEnd(18)+' n '+z[0]+' slip '+(z[1]/z[0]).toFixed(2)+' speed '+(z[2]/z[0]).toFixed(2)).join('\\n');}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":180});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500);print(await pg.evaluate(JS,int(sys.argv[2])));await b.close()
asyncio.run(main())
