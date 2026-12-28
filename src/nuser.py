# python3 ncv.py FILE OUT.png CAMJS TEAM SECS FPS : a CPU half court possession, contact sheet from one camera
import sys
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,CAM,TEAM,SECS,FPS=sys.argv[1:7]
sys.argv=['art.py',FILE,'/tmp/claude-0/s/262365429612/scratchpad/ncv',TEAM,'tv','1180','640']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            await ev("""(CAM)=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';g.sc=1;window.CAMF=CAM==='-'?null:eval('('+CAM+')');if(/^[0-9]$/.test(CAM)){g.cam=+CAM;window.CAMF=null;}window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}if(CAMF)CUT=CAMF(A,g);g.fade=0;g.fp=g.fp;g3Draw(1e-4);};arcHalfSet(1);A.shot=30;A.gl.fp=undefined;go(20);}""",CAM)
            await ev("()=>document.querySelectorAll('.arc-call,.arc-msg,#tvE').forEach(e=>e.style.visibility='hidden')")
            from PIL import Image;I=[]
            ok=await ev("""()=>{const A=ARC,g=A.gl;window.CAMF=(A,g)=>{const q=A.P[4],d=dirOf(q.team);return [[q.rx-d*8,8,q.ry+14],[q.rx+d*.6,3.8,q.ry-.5],.62];};A.d[1]={set:'man',press:'off',dbl:'off'};arcHalfSet(0);UI.oauto='off';A.shot=30;const st9=n=>{for(let i=0;i<n;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}};window.st99=st9;let k=0;while(A.state!=='live'&&k++<400){st9(1);if(A.state==='inbound')arcB();}st9(60);const q=A.P[4],D=A.P[9];q.x=mir(0,85);q.y=33.5;D.x=mir(0,87.2);D.y=31;q.vx=q.vy=0;st9(3);const h=A.ball.h;if(!h||h.team)return 'noball';arcPassTo(h,q);k=0;while(A.ball.h!==q&&k++<120)st9(1);st9(2);return [k,A.ctrl,q.post,q.igA,igBig(q),rd9(q)];}""")
            print("user",ok)
            for n in range(18):
                await ev("""(n)=>{const A=ARC,me=A.P[A.ctrl];const L=Math.hypot(rimOf(0)-me.x,25-me.y)||1;if(n>4&&n<11)A.joy={x:(rimOf(0)-me.x)/L*.9,y:(25-me.y)/L*.9,on:true};else A.joy={x:0,y:0,on:false};if(n===12)arcA(true);go(9);if(n===16&&A.aDown)arcA(false);}""",n);await pg.screenshot(path=OUT+"/f.png",timeout=120000);I.append(Image.open(OUT+"/f.png").convert("RGB").crop((250,0,930,640)))
                if n%3==2:print(n,await ev("()=>{const A=ARC,h=A.ball.h;return [A.state,h&&h.i,h&&h.post,A.ctrl,A.ball.shot&&A.ball.shot.kind+' '+A.ball.shot.fty+' '+A.ball.shot.made]}"))
            cols=6;w=400;h=376;S=Image.new("RGB",(w*cols,h*((len(I)+cols-1)//cols)));[S.paste(im.resize((w,h)),(w*(k%cols),h*(k//cols))) for k,im in enumerate(I)];S.save(OUTP);I[-1].save(OUTP.replace('.png','_last.png'))
'''+src[j:]
exec(compile(src,'x','exec'))
