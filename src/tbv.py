# python3 tbv.py FILE OUTDIR TEAM SECS FPS : a quick guard on the break with turbo, his camera
import sys,os
src=open('/home/claude/fo/art.py').read()
FILE,OUTD,TEAM,SECS,FPS=sys.argv[1:6];os.makedirs(OUTD,exist_ok=True)
sys.argv=['art.py',FILE,OUTD,TEAM,'tv','960','540']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            print(await ev("""()=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';g.sc=1;g.cam=6;g.lap=true;UI.pwhen='never';
window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;const q=A.P[0],h=A.ball.h===q;A.keys.Shift=true;if(h){const d=Math.hypot(rimOf(0)-q.x,25-q.y);{const wx=(rimOf(0)-dirOf(0)*2-q.x)/d,wy=(25+(q.y-25)*.35-q.y)/d;let b=null;for(let a=0;a<64;a++){const X=Math.cos(a/64*6.2832),Y=Math.sin(a/64*6.2832),v=arcCamV(X,Y),k=v.x*wx+v.y*wy;if(!b||k>b.k)b={k,X,Y};}A.joy={x:b.X,y:b.Y,on:true};}if(d<11&&!A.dn9){A.dn9=1;arcShoot(q,.9,false,true);}}else A.joy={x:0,y:0,on:false};arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Extras(g);g3Cam(1/60);}g3Draw(1e-4);};
arcHalfSet(0);const q=A.P[0];q.r={...q.r,spd:94,drb:90,dnk:88,fin:88};A.clock=300;A.shot=30;const S=[[24,25],[18,40],[20,9],[10,30],[8,20]],D=[[21,21],[26,33],[34,14],[14,28],[12,18]];A.P.forEach((z,i)=>{const s=z.team?D[z.i]:S[z.i];z.x=mir(0,s[0]);z.y=s[1];z.rx=undefined;z.vx=z.vy=0;if(z.team){z.r={...z.r,spd:[80,74,70,62,55][z.i]};}});A.ball.h=q;A.ctrl=0;A.crossed=false;A.bc=10;A.brk=3;A.bt9=2;A.turbo[0]=1;arcFbStart(0,q,'steal');g3Draw(1e-4);A.gl.fp=undefined;return 1;}"""))
            for n in range(int(float(SECS)*float(FPS))):
                await ev("(n)=>go(n)",round(60/float(FPS)));await pg.screenshot(path=OUT+"/%04d.jpg"%n,type="jpeg",quality=93,timeout=120000)
'''+src[j:]
exec(compile(src,'x','exec'))
