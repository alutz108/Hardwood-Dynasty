# python3 ncv.py FILE OUT.png CAMJS TEAM SECS FPS : a CPU half court possession, contact sheet from one camera
import sys
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,CAM,TEAM,SECS,FPS=sys.argv[1:7]
sys.argv=['art.py',FILE,'/tmp/claude-0/s/262365429612/scratchpad/ncv',TEAM,'tv','1180','640']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            await ev("""(CAM)=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';g.sc=1;window.CAMF=CAM==='-'?null:eval('('+CAM+')');if(/^[0-9]$/.test(CAM)){g.cam=+CAM;window.CAMF=null;}window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}if(CAMF)CUT=CAMF(A,g);g.fade=0;g.fp=g.fp;g3Draw(1e-4);};arcHalfSet(1);A.shot=30;A.gl.fp=undefined;go(20);}""",CAM)
            await ev("()=>document.querySelectorAll('.arc-call,.arc-msg,#tvE').forEach(e=>e.style.visibility='hidden')")
            from PIL import Image;I=[]
            ok=await ev("""()=>{const A=ARC,g=A.gl;window.CAMF=(A,g)=>{const q=A.wq||A.ball.h||A.P[0],d=dirOf(q.team);return [[q.rx+Math.cos(q.ang-.9)*13,5.5,q.ry+Math.sin(q.ang-.9)*13],[q.rx,3.5,q.ry],.62];};window.stp9=n=>{for(let i=0;i<n;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);hpPose&&0;g.t+=1/60;g.dt=1/60;g3Cam(1/60);}};let k=0;while(k++<4000){const p0=A.ball.pass;stp9(1);if(A.ball.h===A.P[A.ctrl]&&A.state==='inbound')arcB();if(k%6===0){g3Draw(1e-4);}if(p0&&!A.ball.pass&&A.ball.h&&A.ball.h.team===1&&A.crossed&&A.state==='live'&&!(A.brk>0)&&Math.hypot(A.ball.h.x-rimOf(1),A.ball.h.y-25)>18){A.wq=A.ball.h;return k;}}return -1;}""")
            print("catch",ok,await ev("()=>{const q=ARC.wq,X=q.hp.X,B=HP.BI;return [q.hp.k,X[B.LeftFoot],X[B.RightFoot],X[B.Hips]].map(v=>JSON.stringify(v))}"))
            for n in range(12):
                await ev("()=>{go(8);}");await pg.screenshot(path=OUT+"/f.png",timeout=120000);I.append(Image.open(OUT+"/f.png").convert("RGB").crop((300,0,880,640)))
            cols=6;w=400;h=441;S=Image.new("RGB",(w*cols,h*((len(I)+cols-1)//cols)));[S.paste(im.resize((w,h)),(w*(k%cols),h*(k//cols))) for k,im in enumerate(I)];S.save(OUTP);I[-1].save(OUTP.replace('.png','_last.png'))
'''+src[j:]
exec(compile(src,'x','exec'))
