# python3 tf.py FILE OUT.jpg "set,catch,deep,pull" : one shooter from the side, each row a kind of jumper
import sys
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,TY=sys.argv[1:4]
sys.argv=['art.py',FILE,'/tmp/claude-0/s/262365429612/scratchpad/tf'+str(__import__('os').getpid()),'Maryland','tv','300','460']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            from PIL import Image,ImageDraw;R=[]
            await ev("""()=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';g.sc=1;g.cam=2;const j0=jmPick;window.jmPick=q=>{const J=j0(q);if(J&&FT){J.ty=FT;J.hop=FT==='catch'?1:0;const d=dirOf(q.team);J.va=FT==='pull'?[d*1.2,0]:FT==='catch'?[d*.9,0]:FT==='deep'?[d*2.2,0]:FT==='f3'?[-d*2.6,0]:[0,0];}return J;};
window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;A.P.forEach((q,i)=>{if(q!==A.P[1]){q.x=20+i;q.y=i<5?4:46;q.vx=q.vy=0;}});arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;}const q=A.P[1];CUT=VB?[[q.rx-dirOf(0)*13.5,5.6,q.ry+4.5],[q.rx,4.1,q.ry],.62]:[[q.rx+2.5,4.6,q.ry+13.5],[q.rx+.4,4.0,q.ry],.62];g.fade=0;g3Cam(1/60);g3Draw(1e-4);};}""")
            await ev("()=>{document.querySelectorAll('.arc-call,.arc-msg,#tvE,.arc-bar,#tvb,.arc-top').forEach(e=>e.style.visibility='hidden')}")
            for ty in TY.split(','):
                await ev("""(t)=>{const A=ARC,g=A.gl;const [t0,vb]=t.split(':');t=t0;window.VB=vb==='b';window.FT=t==="none"?null:t;arcHalfSet(0);A.shot=30;A.clock=300;const q=A.P[1];q.sf=null;q.p.form='std';q.x=t==='pull'?62:70;q.y=25;A.ball.h=q;A.ctrl=1;q.rx=undefined;q.jm=null;q.fol=0;A.joy={x:0,y:0,on:false};go(20);if(t==='pull'){for(let i=0;i<34;i++){A.joy={x:dirOf(0),y:0,on:true};go(1);}}A.joy={x:0,y:0,on:false};arcA(true);}""",ty);row=[]
                for n in range(14):
                    await ev("()=>{const A=ARC,q=A.P[1];for(let i=0;i<4;i++){go(1);if(A.aDown&&vt-A.aT>=formOf(q).rt*1000)arcA(false);}}");await pg.screenshot(path=OUT+"/f.png",timeout=120000);im=Image.open(OUT+"/f.png").convert("RGB").resize((160,245));ImageDraw.Draw(im).text((4,3),ty+" "+str(n),fill="yellow");row.append(im)
                R.append(row)
            S=Image.new("RGB",(160*14,245*len(R)));[S.paste(im,(160*k,245*r)) for r,row in enumerate(R) for k,im in enumerate(row)];S.save(OUTP,quality=88)
'''+src[j:]
exec(compile(src,'x','exec'))
