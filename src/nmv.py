import sys
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,TEAM=sys.argv[1:4];CAM=sys.argv[4] if len(sys.argv)>4 else '6'
sys.argv=['art.py',FILE,'/tmp/claude-0/s/262365429612/scratchpad/nmv',TEAM,'tv','1280','720']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            from PIL import Image;I=[]
            await ev("""(CAM)=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';g.sc=1;g.lap=true;g.cam=+CAM;window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;A.joy={x:0,y:0,on:false};arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}g.fade=0;g3Draw(1e-4);g3Draw(1e-4);};}""",CAM)
            await ev("()=>document.querySelectorAll('.arc-call,.arc-msg,#tvE').forEach(e=>e.style.visibility='hidden')")
            for off,ctl in ((0,'star'),(0,'other'),(1,'star'),(1,'other')):
                print(await ev("""([off,c])=>{const A=ARC;arcHalfSet(off);A.shot=28;A.clock=300;const L=A.P.slice(off*5,off*5+5);let h=L.find(nmStar);if(c==='other')h=L.find(q=>!nmStar(q));if(!h)h=L[0];h.x=mir(off,68);h.y=20;h.rx=undefined;A.ball.h=h;if(off===0)A.ctrl=A.P.indexOf(h);A.gl.fp=undefined;go(24);return [h.p.ln,h.p.ovr,nmStar(h),A.str9.join(),skPlay(h).length,A.gl.dq.length];}""",[off,ctl]))
                await pg.screenshot(path=OUT+"/f.png",timeout=120000);I.append(Image.open(OUT+"/f.png").convert("RGB"))
            S=Image.new("RGB",(2560,1440));[S.paste(im,(1280*(k%2),720*(k//2))) for k,im in enumerate(I)];S.save(OUTP,quality=90)
'''+src[j:]
exec(compile(src,'x','exec'))
