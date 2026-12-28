# python3 trip.py FILE OUT.jpg TEAM CAM SECS FPS : up and down the floor from one camera
import sys
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,TEAM,CAM,SECS,FPS=sys.argv[1:7]
sys.argv=['art.py',FILE,'/tmp/claude-0/s/262365429612/scratchpad/trip_'+OUTP.split('/')[-1][:-4],TEAM,'tv','960','600']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            await ev("""(CAM)=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';UI.moN=99;g.sc=1;g.lap=true;g.cam=CAM;let th=0;window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;const b=A.ball,me=A.P[A.ctrl];A.joy={x:0,y:0,on:false};if(A.state==='inbound'&&b.h===me)arcB();if(A.state==='live'&&b.h===me){const rim=rimOf(0),dx=rim-me.x,dy=25-me.y,d=Math.hypot(dx,dy);const tx=A.crossed?(th%2?mir(0,80):mir(0,66)):rim,ty=A.crossed?(th%2?44:8):25;const ex=tx-me.x,ey=ty-me.y,e=Math.hypot(ex,ey);if(A.aDown){if(performance.now()-A.aT>formOf(me).rt*1000)arcA(false);}else if(A.crossed&&A.shot<20)arcA(true);else if(e>2)A.joy={x:ex/e*.9,y:ey/e*.9,on:true};else th++;}else if(A.aDown)arcA(false);arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}g.fade=0;g3Draw(1e-4);g3Draw(1e-4);};arcHalfSet(1);A.shot=30;go(20);}""",int(CAM))
            await ev("()=>document.querySelectorAll('.arc-call,.arc-msg,#tvE').forEach(e=>e.style.visibility='hidden')")
            from PIL import Image;I=[]
            for n in range(int(float(SECS)*float(FPS))):
                await ev("(n)=>go(n)",round(60/float(FPS)));await pg.screenshot(path=OUT+"/f.png",timeout=120000);I.append(Image.open(OUT+"/f.png").convert("RGB"))
            cols=5;w=480;h=300;S=Image.new("RGB",(w*cols,h*((len(I)+cols-1)//cols)));[S.paste(im.resize((w,h)),(w*(k%cols),h*(k//cols))) for k,im in enumerate(I)];S.save(OUTP,quality=85)
'''+src[j:]
exec(compile(src,'x','exec'))
