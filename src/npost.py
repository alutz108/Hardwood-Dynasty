# python3 ncv.py FILE OUT.png CAMJS TEAM SECS FPS : a CPU half court possession, contact sheet from one camera
import sys
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,CAM,TEAM,SECS,FPS=sys.argv[1:7]
sys.argv=['art.py',FILE,'/tmp/claude-0/s/262365429612/scratchpad/ncv',TEAM,'tv','1180','640']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            await ev("""(CAM)=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';g.sc=1;window.CAMF=null;if(0){g.cam=+CAM;window.CAMF=null;}window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}if(CAMF)CUT=CAMF(A,g);g.fade=0;g.fp=g.fp;g3Draw(1e-4);};A.gl.fp=undefined;}""",CAM)
            await ev("()=>document.querySelectorAll('.arc-call,.arc-msg,#tvE').forEach(e=>e.style.visibility='hidden')")
            from PIL import Image;I=[]
            N=int(SECS);STEP=int(FPS)
            ok=await ev("""(near)=>{const A=ARC,g=A.gl;window.CAMF=(A,g)=>{const q=A.wq||A.ball.h||A.P[0],d=dirOf(q.team),r=rimOf(q.team);return near?[[q.rx-d*7,7.5,q.ry+12],[q.rx+d*.6,4,q.ry-.5],.62]:[[r-d*22,15,48],[r-d*5,4.2,26],.42];};window.stp9=n=>{for(let i=0;i<n;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}};A.d[0]={set:'man',press:'off',dbl:'off'};for(let t=0;t<30;t++){arcHalfSet(1);A.shot=30;A.xT9=9;let k=0,run=0;while(k++<900){stp9(1);if(!run&&k>40&&A.ball.h&&A.ball.h.team===1&&A.crossed){A.plT=99;if(arcRun('post',1))run=1;}if(run&&!A.pl&&A.state!=='live')break;const h=A.ball.h;if(run&&h&&h.team===1&&h.i>=3&&h.post&&Math.hypot(rimOf(1)-h.x,25-h.y)<14){A.wq=h;return [t,k,h.p.ln,h.r.fin];}if(A.ball.shot)break;}}return -1;}""",CAM=='near')
            print("post",ok)
            for n in range(N):
                await ev("(n)=>{go(n);}",STEP);await pg.screenshot(path=OUT+"/f.png",timeout=120000);I.append(Image.open(OUT+"/f.png").convert("RGB").crop((250,0,930,640)))
                if n%4==3:I_=await ev("()=>{const A=ARC,h=A.ball.h;return [A.state,h&&h.p.ln,h&&h.post,h&&h.ig&&h.ig.p,h&&h.pmp,A.cpuShoot,A.ball.shot&&A.ball.shot.kind]}");print(n,I_)
            cols=6;w=400;h=376;S=Image.new("RGB",(w*cols,h*((len(I)+cols-1)//cols)));[S.paste(im.resize((w,h)),(w*(k%cols),h*(k//cols))) for k,im in enumerate(I)];S.save(OUTP);I[-1].save(OUTP.replace('.png','_last.png'))
'''+src[j:]
exec(compile(src,'x','exec'))
