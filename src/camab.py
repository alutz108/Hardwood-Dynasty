# python3 camab.py FILE OUT.png TEAM "6,7" OFF(0|1) SECS : the same moment from different cameras, the way a laptop draws it
import sys
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,TEAM,CAMS,OFFT,SECS=sys.argv[1:7]
sys.argv=['art.py',FILE,'/tmp/claude-0/s/262365429612/scratchpad/camab',TEAM,'tv','1440','810']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            await ev("""(OF)=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';UI.moN=99;g.sc=1;g.lap=true;g.cam=6;window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}};arcHalfSet(+OF);A.shot=30;}""",OFFT)
            await ev("()=>document.querySelectorAll('.arc-call,.arc-msg,#tvE').forEach(e=>e.style.visibility='hidden')")
            from PIL import Image;I=[]
            await ev("(n)=>{ARC.joy={x:0,y:0,on:false};go(n);}",round(60*float(SECS)))
            for c in CAMS.split(","):
                await ev("(c)=>{const g=ARC.gl;g.cam=c;g.fade=1;g3Cam(1/60);g.fade=0;for(let i=0;i<90;i++)g3Cam(1/60);g3Draw(1e-4);if(ARC)tvTick();}",int(c));await pg.wait_for_timeout(80);await pg.screenshot(path=OUT+"/f.png",timeout=120000);I.append(Image.open(OUT+"/f.png").convert("RGB"))
                print(c,await ev("()=>{const g=ARC.gl;return JSON.stringify({eye:g.eye.map(x=>+x.toFixed(1)),look:g.look.map(x=>+x.toFixed(1)),fov:+g.fov.toFixed(3),near:g.hp.list[0].length,far:g.hp.list[1].length,fans:g.spr&&[g.spr.n,g.spr.m],cv:[g.cv.width,g.cv.height]})}"))
            S=Image.new("RGB",(1440,810*len(I)));[S.paste(im,(0,810*k)) for k,im in enumerate(I)];S.save(OUTP)
'''+src[j:]
exec(compile(src,'x','exec'))
