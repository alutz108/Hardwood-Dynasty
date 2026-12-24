import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
MODE,OUT=sys.argv[1:3];VID=sys.argv[3] if len(sys.argv)>3 else None
CW,CH=[(1120,630),(760,427)][int(sys.argv[5])] if len(sys.argv)>5 else (1120,630)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1120,"height":630},device_scale_factor=2 if CW<1000 else 1);pg.on("pageerror",lambda e:print("ERR",str(e)[:400]));await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600)
        await pg.evaluate("""async(m)=>{let sd=SEED;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const f=n=>TEAMDEF.findIndex(t=>t.name===n);newGame(f('Kansas'),'A');UI.modal=null;UI.show='off';render();window.arcLoop=()=>{};arcOpen({h:f('Kansas'),a:f('Duke'),d:3,id:5},{mins:4});await new Promise(r=>setTimeout(r,4500));const A=ARC;cancelAnimationFrame(A.raf);SFX.on=false;kitFonts();await new Promise(r=>setTimeout(r,800));A.intro=0;A.showW=0;A.gl.cam=2;A.gl.hq=true;window.arcCoach=()=>{};window.vt=performance.now();performance.now=()=>vt;
         gpMode(true);const t=m==='def'||m==='help'?1:0;arcHalfSet(t);A.shot=25;A.crossed=true;const ix=m==='cut'||m==='ride'||m==='def'||m==='kick'||m==='help'?1:4;const c=A.P[t*5+ix],D=A.P[(1-t)*5+ix];window.c=c;window.D=D;
         A.P.forEach(q=>{q.rx=q.x;q.ry=q.y;q.svx=q.svy=0;q.ang=dirOf(q.team)>0?0:Math.PI;q.ang_v=0;q.hp=null;});
         if(m!=='reb'){A.ball.h=c;c.x=mir(t,ix===1?68:80);c.y=ix===1?33:36;{const L=Math.hypot(rimOf(t)-c.x,25-c.y);D.x=c.x+(rimOf(t)-c.x)/L*3.4;D.y=c.y+(25-c.y)/L*3.4;}A.ctrl=ix;D.man=t*5+ix;if(ix===1){const sp=[[66,14],0,[70,46],[88,44],[86,6]];[0,2,3,4].forEach(i=>{const q=A.P[t*5+i],z=A.P[(1-t)*5+i];q.x=mir(t,sp[i][0]);q.y=sp[i][1];z.x=q.x+(rimOf(t)-q.x)*.35;z.y=q.y+(25-q.y)*.35;z.man=t*5+i;});if(m==='kick'||m==='help'){const sp=[[67,12],0,[71,47],[87,4],[87,18]];[0,2,3,4].forEach(i=>{const q=A.P[t*5+i],z=A.P[(1-t)*5+i];q.x=mir(t,sp[i][0]);q.y=sp[i][1];q.th=arcTh(t,q.x,q.y);q.ring=i<4;z.x=q.x+(rimOf(t)-q.x)*.3;z.y=q.y+(25-q.y)*.3;});D.x=c.x;D.y=c.y+3;D.lag=.9;A.plT=99;A.cutT=9;}A.pr=null;}A.plT=30;A.P.forEach(q=>{q.rx=q.x;q.ry=q.y;q.svx=q.svy=0;q.ang=dirOf(q.team)>0?0:Math.PI;q.ang_v=0;q.hp=null;});}
         A.gl.bp=[47,5,25];window.F=0;window.go=(n)=>{for(let i=0;i<n;i++){F++;vt+=1000/60;const A=ARC;
          if(m==='post'||m==='spin'){if(A.ball.h===c){A.ctrl=4;A.l2=true;const rx=rimOf(0)-c.x,ry=25-c.y,L=Math.hypot(rx,ry)||1;A.joy={x:rx/L*.95,y:ry/L*.95,on:true};A.keys.Shift=m==='post'&&F>30&&F<80;if(m==='spin'&&F===62)arcDrib(c,-ry/L*window.SG,rx/L*window.SG);if(m==='post'&&F===125||m==='spin'&&F>92&&!A.aDown&&A.state==='live')arcA(true);if(A.aDown&&(vt-A.aT)/1000>formOf(c).rt-.02)arcA(false);}}
          if((m==='cut'||m==='ride')&&A.ball.h===c&&A.state==='live'){const rx=rimOf(0)-c.x,ry=25-c.y,L=Math.hypot(rx,ry)||1;if(m==='ride'&&F===34){const s=c.sd<0?1:-1;arcDrib(c,rx/L*.3-ry/L*s,ry/L*.3+rx/L*s);}A.keys.Shift=F>30;A.joy={x:rx/L,y:ry/L,on:F>(m==='ride'?46:28)};if(!A.aDown&&L<7)arcA(true);else if(A.aDown&&(vt-A.aT)/1000>formOf(c).rt-.02)arcA(false);}
          if(m==='help'){A.ctrl=0;if(F===4)c.dv9=2;}
          if(m==='kick'&&A.state==='live'&&A.ball.h){const me=A.ball.h;A.ctrl=A.P.indexOf(me);if(me===c&&!A.aDown){const rx=rimOf(0)-c.x,ry=25-c.y,L=Math.hypot(rx,ry)||1;A.keys.Shift=true;A.joy={x:rx/L,y:ry/L,on:true};const H=A.hp9;if(H&&H.by&&arcD2(H.by,c)<5.2&&L<15){let b=null;A.P.forEach(q=>{if(q.team===0&&q!==c){const r=arcRead(c,q);if(q.r.thr>50&&(!b||r.v>b.v))b=r;}});A.joy={x:0,y:0,on:false};A.keys.Shift=false;arcPassTo(c,b.q);}}else if(me!==c){A.keys.Shift=false;A.joy={x:0,y:0,on:false};me.g9=(me.g9||0)+1;if(me.g9>5&&!A.aDown)arcA(true);if(A.aDown&&(vt-A.aT)/1000>formOf(me).rt-.02)arcA(false);}}
          if(m==='def'){A.l2=true;if(F===26)c.dv9=2;}
          if(m==='reb'&&F===50){const by=A.P[1];A.ball.pass=null;A.ball.h=by;by.z=2.2;by.vz=0;arcShoot(by,.5);if(A.ball.shot){A.ball.shot.made=false;A.ball.shot.foul=false;}}
          arcStep(1/60);g3Dunk(1/60);A.gl.raw=16;g3Anim(1/60);A.gl.t+=1/60;A.gl.dt=1/60;g3Cam(1/60);}gpHints();ARC.gl.lo=0;g3Draw(1e-4);return [F,ARC.state,document.getElementById('arcCall').textContent,window.c.post,D.lag&&D.lag.toFixed(2)].join(' ')};window.SG=1;}""".replace("SEED",sys.argv[6] if len(sys.argv)>6 else "11"),MODE)
        I=[];st=2 if VID else 8;n=int(sys.argv[4]) if len(sys.argv)>4 else 24
        for i in range(n*(8//st)):
            r=await pg.evaluate("(n)=>go(n)",st)
            if VID:await pg.screenshot(path=f"{VID}/{i:04d}.jpg",type="jpeg",quality=88,timeout=120000)
            else:
                print(r);await pg.screenshot(path="t.png",timeout=120000);xy=await pg.evaluate("()=>{const q=window.FC||c,p=g3Pt([q.rx,3.2,q.ry]);return [p[0],p[1]]}");im=Image.open("t.png").convert("RGB");k=im.width/1120;X=min(max(xy[0]*k-CW/2,0),im.width-CW);Y=min(max(xy[1]*k-CH/2,0),im.height-CH);I.append(im.crop((int(X),int(Y),int(X+CW),int(Y+CH))).resize((747,420)))
        if I:
            W=Image.new("RGB",(747*4,420*((len(I)+3)//4)));[W.paste(i,(747*(k%4),420*(k//4))) for k,i in enumerate(I)];W.save(OUT)
        await b.close()
asyncio.run(main())
