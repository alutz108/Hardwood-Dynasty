# python3 pov.py FILE OUT.jpg TEAM SECS FPS : a post-up from the side, low camera
import sys,os
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,TEAM,SECS,FPS=sys.argv[1:6]
sys.argv=['art.py',FILE,'/tmp/claude-0/s/262365429612/scratchpad/pov'+str(os.getpid()),TEAM,'tv','560','440']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            await ev("()=>{document.querySelectorAll('.arc-call,.arc-msg,#tvE,.arc-bar,#tvb,.arc-top').forEach(e=>e.style.visibility='hidden')}")
            print(await ev("""()=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';g.sc=1;g.cam=2;
window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;A.l2=true;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;}const q=PQ;CUT=[[q.rx+1,4.4,q.ry+(q.ry>25?11.5:-11.5)],[q.rx+dirOf(0)*1.0,3.1,q.ry],.66];g.fade=0;g3Cam(1/60);g3Draw(1e-4);};
arcHalfSet(0);const q=A.P[4],d=A.P[9];window.PQ=q;q.x=mir(0,80);q.y=17;d.x=mir(0,83);d.y=18.5;A.ball.h=q;A.ctrl=4;q.rx=d.rx=undefined;A.shot=28;A.l2=true;A.P.forEach((z,i)=>{if(i!==4&&i!==9&&i<5){z.x=mir(0,62);z.y=8+i*9;}});go(6);A.joy={x:dirOf(0),y:.25,on:true};return [!!q.ig,q.post];}"""))
            from PIL import Image,ImageDraw;I=[]
            for n in range(int(float(SECS)*float(FPS))):
                tg=await ev("(n)=>{const A=ARC;A.joy={x:dirOf(0)*.9,y:.3,on:true};go(n);return [PQ.ig?'ig':'',PQ.post?'post':'',Math.hypot(PQ.svx,PQ.svy).toFixed(1),(PQ.hp.fwk||0).toFixed(1),(A.P[9].hp.fwk||0).toFixed(1)].join(' ');}",round(60/float(FPS)));await pg.screenshot(path=OUT+"/f.png",timeout=120000);im=Image.open(OUT+"/f.png").convert("RGB").resize((380,298));ImageDraw.Draw(im).text((5,4),str(n)+" "+tg,fill="yellow");I.append(im)
            cols=6;S=Image.new("RGB",(380*cols,298*((len(I)+cols-1)//cols)));[S.paste(im,(380*(k%cols),298*(k//cols))) for k,im in enumerate(I)];S.save(OUTP,quality=88)
'''+src[j:]
exec(compile(src,'x','exec'))
