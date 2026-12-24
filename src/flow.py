# movement quality meter: python3 flow.py [html] [team] [seconds]
import asyncio,re,sys,json
from playwright.async_api import async_playwright
vid=open("vid.py").read();INIT=re.search(r'pg\.evaluate\("""(async\(\[tm,op\]\).*?)"""',vid,re.S).group(1)
F=sys.argv[1] if len(sys.argv)>1 else "index_fo.html";TM=sys.argv[2] if len(sys.argv)>2 else "Maryland";SEC=int(sys.argv[3]) if len(sys.argv)>3 else 180
JS="""(SEC)=>{const A=ARC,g=A.gl,N=SEC*60,dt=1/60,o={live:0,dead:0,inb:0,shot:0,tele:0,flip:0,angflip:0,slide:[],slideMode:{},pop:0,popK:{},still:0,offN:0,dstill:0,defN:0,spd:[],acc:[],jerk:0,camj:0,dist:0,n:0,poss:0,runs:[],bunch:0,bn:0};let off=A.off,camP=null,camV=null;
for(let f=0;f<N;f++){vt+=1000/60;bot();arcStep(dt);if(!ARC||A.result)break;g3Dunk(dt);g.t+=dt;g.dt=dt;const pre=A.P.map(q=>[q.rx,q.ry]);g3Anim(dt);g3Cam(dt);const st=A.state;o[st==='inbound'?'inb':st==='live'?'live':st==='shot'?'shot':'dead']++;if(A.off!==off){off=A.off;o.poss++;}
 const L=st==='live'||st==='shot';
 A.P.forEach((q,i)=>{const D=q._f||(q._f={}),S=q.hp;if(!S)return;const mv=Math.hypot(q.rx-pre[i][0],q.ry-pre[i][1]);if(mv>1.2){o.tele++;D.v=null;D.ft=null;return;}
  const vx=(q.rx-pre[i][0])/dt,vy=(q.ry-pre[i][1])/dt,sp=Math.hypot(vx,vy);
  if(D.v){const a=Math.hypot(vx-D.v[0],vy-D.v[1])/dt;o.acc.push(a);if(a>95&&L)o.jerk++;const h0=Math.atan2(D.v[1],D.v[0]),h1=Math.atan2(vy,vx);let dh=Math.atan2(Math.sin(h1-h0),Math.cos(h1-h0));if(sp>3){D.h=(D.h||0)*.9+dh*.1;const s=Math.abs(D.h)>.02?Math.sign(D.h):0;if(s&&D.s&&s!==D.s){if(f-(D.sf||0)<18&&L)o.flip++;D.sf=f;}if(s)D.s=s;}}
  D.v=[vx,vy];
  const da=D.a===undefined?0:Math.atan2(Math.sin(q.ang-D.a),Math.cos(q.ang-D.a));D.a=q.ang;if(Math.abs(da)>.03){const s=Math.sign(da);if(D.as&&s!==D.as&&f-D.af<15&&L)o.angflip++;D.as=s;D.af=f;}
  if(L){if(q.team===A.off&&A.ball.h&&A.ball.h!==q&&A.crossed){o.offN++;if(sp<1.2)o.still++;o.spd.push(sp);}if(q.team!==A.off&&A.crossed){o.defN++;if(sp<1.2)o.dstill++;}}
  /* foot slide: planted foot should not move */
  if(q.hpMode==='loco'||q.hpMode==='mv'){const w=['LeftToeBase','RightToeBase'].map(b=>hpW(S,S.X[HP.BI[b]]));if(D.ft){const c=w[0][1]<w[1][1]?0:1;if(D.c===c&&w[c][1]<.42){const v=Math.hypot(w[c][0]-D.ft[c][0],w[c][2]-D.ft[c][2])/dt;const k=q.hpMode+(q===A.ball.h?'B':q.team===A.off?'O':'D')+(sp<1?0:sp<6?1:sp<12?2:3);(o.slideMode[k]=o.slideMode[k]||[]).push(v);}D.c=c;}D.ft=w;}else D.ft=null;
  const X=S.X[HP.BI.Head];if(D.X&&Math.hypot(X[0]-D.X[0],X[1]-D.X[1],X[2]-D.X[2])*S.k>.35){o.pop++;const k=(D.m||'')+'>'+q.hpMode;o.popK[k]=(o.popK[k]||0)+1;}D.X=X.slice();D.m=q.hpMode;});
 if(L&&A.crossed&&f%6===0){const O=A.P.filter(q=>q.team===A.off);for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){o.bn++;if(arcD2(O[i],O[j])<7)o.bunch++;}}
 const e=g.eye;if(camP&&e){const v=e.map((z,i)=>(z-camP[i])/dt);if(camV){const a=Math.hypot(...v.map((z,i)=>z-camV[i]))/dt;if(a>250)o.camj++;}camV=v;}camP=e&&e.slice();}
 const q=(a,p)=>{a=a.slice().sort((x,y)=>x-y);return +(a[Math.floor(a.length*p)]||0).toFixed(1);};const T=o.live+o.shot;const sm={};Object.keys(o.slideMode).sort().forEach(k=>sm[k]=[q(o.slideMode[k],.5),q(o.slideMode[k],.9),o.slideMode[k].length]);
 return JSON.stringify({secLive:T/60|0,secDead:o.dead/60|0,secInb:o.inb/60|0,poss:o.poss,teleports:o.tele,wobbleMin:+(o.flip/(T/3600)).toFixed(0),faceJitterMin:+(o.angflip/(T/3600)).toFixed(0),jerkMin:+(o.jerk/(T/3600)).toFixed(0),poseBumpMin:+(o.pop/(T/3600)).toFixed(0),popK:o.popK,offStill:+(o.still/o.offN).toFixed(2),defStill:+(o.dstill/o.defN).toFixed(2),offSpdMed:q(o.spd,.5),acc99:q(o.acc,.99),bunch:+(o.bunch/o.bn).toFixed(3),camJerk:o.camj,slide:sm,score:A.score},null,0);}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":700,"height":440});pg.on("pageerror",lambda e:print("ERR",str(e)[:300]))
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(700);await pg.evaluate(INIT,[TM,"Michigan"]);print(F,await pg.evaluate(JS,SEC));await b.close()
asyncio.run(main())
