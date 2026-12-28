# python3 fcost.py FILE CAM : whole-frame cost on a software renderer. Only good for comparing one version to another
import sys
src=open('/home/claude/fo/art.py').read()
F0,CAM=sys.argv[1:3];sys.argv=['art.py',F0,'/tmp/claude-0/s/262365429612/scratchpad/fcost','Maryland','tv','1440','810']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            print("cost",await ev("""(CAM)=>{const A=ARC,g=A.gl,gl=g.gl,RN=performance.now.bind(performance);window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;g.sc=1;g.lap=true;g.cam=CAM;arcHalfSet(0);const px=new Uint8Array(4),T=[];for(let i=0;i<34;i++){vt+=1000/60;A.joy={x:0,y:0,on:false};A.shot=25;arcStep(1/60);g3Dunk(1/60);const t=RN();g3Draw(1/60);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);if(i>5)T.push(RN()-t);}T.sort((a,b)=>a-b);return JSON.stringify({med:+T[T.length>>1].toFixed(1),avg:+(T.reduce((a,b)=>a+b,0)/T.length).toFixed(1),p90:+T[Math.floor(T.length*.9)].toFixed(1)});}""",int(CAM)))
'''+src[j:]
exec(compile(src,'x','exec'))
