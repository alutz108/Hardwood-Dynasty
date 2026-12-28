# python3 ehv.py FILE OUT.jpg TEAM KIND SECS FPS [SHOW] [W H] : the end of a half (half|tie|fin), contact sheet
import sys,os
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,TEAM,KIND,SECS,FPS=sys.argv[1:7];SHOW=sys.argv[7] if len(sys.argv)>7 else 'off';W,H=(sys.argv[8:10] if len(sys.argv)>9 else ('760','428'))
sys.argv=['art.py',FILE,'/tmp/claude-0/s/262365429612/scratchpad/ehv'+KIND,TEAM,'tv',W,H]
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            print(await ev("""([K0,SH])=>{const SH0=K0.slice(-1),K=K0.replace(/[+-]$/,"");const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';g.sc=1;g.cam=6;g.lap=true;A.loop9=1;UI.show=SH;shBadge(A.u);shBadge(A.o);
window.go=(n,dr)=>{for(let i=0;i<n;i++){vt+=1000/60;if(A.show){showStep(1/60);}else{arcStep(1/60);g3Dunk(1/60);}if(!ARC||A.result)return;g3Anim(1/60);g.t+=1/60;g.dt=1/60;try{g.rf&&!A.show&&g3Extras(g);}catch(e){window.XE=String(e.stack).slice(0,300);}g3Cam(1/60);}g3Draw(1e-4);};
arcHalfSet(0);go(3);for(let t=0;t<2;t++)A.ros[t].forEach((e,i)=>{if(i<6){e.pts=14-i*2+t;e.fgm=6-i>0?6-i:0;e.fga=11-i;e.reb=3+i%4;e.ast=4-(i%3);e.tpm=i%2;e.tpa=2;e.to=i%3;e.sec=300;}});A.score=[41,38];if(K==='tie'){A.per=2;A.score=[71,71];}if(K==='fin'){A.per=2;A.score=[78,74];}const want=SH0==='-'?0:1;for(let n=0;n<60;n++){A.ball.shot=null;arcHalfSet(0);A.clock=.8;const q=A.P[1];q.x=mir(0,72);q.y=30;q.rx=undefined;A.ball.h=q;A.ctrl=1;arcShoot(q,want?.9:.3);if(A.ball.shot&&!!A.ball.shot.made===!!want&&!A.ball.shot.foul)break;}return [A.state,A.mins];}""",[KIND,SHOW]))
            from PIL import Image,ImageDraw;I=[]
            for n in range(int(float(SECS)*float(FPS))):
                tg=await ev("(n)=>{ARC.joy={x:0,y:0,on:false};go(n);const A=ARC;return A.state+' '+(A.eh?'eh'+A.eh.t.toFixed(1):'')+(A.show?' show-'+A.show.b.k:'')+(A.ibs?' ibs':'')+' '+(A.timer||0).toFixed(1)+' c'+A.clock.toFixed(0)+' p'+A.per+(window.XE||'')+(A.result?' RES':'');}",round(60/float(FPS)));await pg.screenshot(path=OUT+"/f.png",timeout=120000);im=Image.open(OUT+"/f.png").convert("RGB");im.save(OUT+"/%03d.jpg"%n,quality=92);im=im.resize((570,321));ImageDraw.Draw(im).text((5,4),str(n)+" "+tg,fill="yellow");I.append(im)
            cols=4;S=Image.new("RGB",(570*cols,321*((len(I)+cols-1)//cols)));[S.paste(im,(570*(k%cols),321*(k//cols))) for k,im in enumerate(I)];S.save(OUTP,quality=88)
'''+src[j:]
exec(compile(src,'x','exec'))
