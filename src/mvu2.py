# python3 mvu.py FILE OUT.png TEAM SECS FPS : your half court, one tap of the motion button, seen from the TV corner
import sys
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,TEAM,SECS,FPS=sys.argv[1:6];PRE=sys.argv[6] if len(sys.argv)>6 else ''
sys.argv=['art.py',FILE,'/tmp/claude-0/s/262365429612/scratchpad/mvu_'+OUTP.split('/')[-1][:-4],TEAM,'tv','1280','720']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            await ev("""(PRE)=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';UI.moN=0;UI.oauto='off';g.sc=1;g.cam=7;window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Cam(1/60);}g.fade=0;g3Draw(1e-4);if(ARC)tvTick();};arcHalfSet(0);A.shot=30;const f=bxTeam;window.bxTeam=t=>({...f(t),fga:t?7:5,fgm:t?1:4,reb:t?2:5,ast:t?1:2});eval(PRE);go(150);}""",PRE)
            await ev("()=>document.querySelectorAll('.arc-call,.arc-msg,#tvE').forEach(e=>e.style.visibility='hidden')")
            from PIL import Image;I=[]
            for n in range(int(float(SECS)*float(FPS))):
                await ev("(n)=>{const A=ARC;A.joy={x:0,y:0,on:false};if(n===MO9){moTap();GP.icon=performance.now()+2600;}const me=A.P[A.ctrl];if(window.PLAY9&&A.off===0&&A.state==='live'&&A.ball.h===me){if(A.aDown){if(performance.now()-A.aT>=formOf(me).rt*1000)arcA(false);}else{const con=arcContest(me),v=arcEP(me,me.x,me.y,con,false);if(window.PS9&&con>3.6&&v>.85&&(performance.now()-window.PS9)>500){arcA(true);}else if(n>MO9+18&&!window.PS9||window.PS9&&performance.now()-window.PS9>1500){const bp=A.P.filter(q=>q.team===0&&q!==me).map(q=>arcRead(me,q)).sort((a,b)=>b.v-a.v)[0];if(bp.v>1.0&&bp.r<.25&&bp.con>3.4){window.PS9=performance.now();arcPassTo(me,bp.q);GP.icon=0;}else if(n%50===49)moTap();}}}go(ST9);}".replace('MO9',str(int(2.2*float(FPS)))).replace('ST9',str(round(60/float(FPS)))),n);await pg.wait_for_timeout(60);await pg.screenshot(path=OUT+"/f.png",timeout=120000);I.append(Image.open(OUT+"/f.png").convert("RGB"));I[-1].save(OUT+f"/{n:03d}.jpg",quality=92)
            cols=4;w=640;h=360;S=Image.new("RGB",(w*cols,h*((len(I)+cols-1)//cols)));[S.paste(im.resize((w,h)),(w*(k%cols),h*(k//cols))) for k,im in enumerate(I)];S.save(OUTP)
'''+src[j:]
exec(compile(src,'x','exec'))
