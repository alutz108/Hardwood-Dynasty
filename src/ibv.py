# python3 ibv.py FILE OUT.jpg TEAM SCEN SECS FPS [OFFTEAM] [WHO] : close-up of an inbound. SCEN make|side|base|back|press ; WHO i (inbounder) or r (receiver)
import sys
src=open('/home/claude/fo/art.py').read()
FILE,OUTP,TEAM,SCEN,SECS,FPS=sys.argv[1:7];OT=int(sys.argv[7]) if len(sys.argv)>7 else 1;WHO=sys.argv[8] if len(sys.argv)>8 else 'i';PRE=float(sys.argv[9]) if len(sys.argv)>9 else 0
import os
D='/tmp/claude-0/s/262365429612/scratchpad/ibv_'+SCEN+str(OT)+WHO;os.makedirs(D,exist_ok=True)
sys.argv=['art.py',FILE,D,TEAM,'tv','560','456']
i=src.index("            for v in VW:");j=src.index("            await pg.close()")
src=src[:i]+'''            print(await ev("""([SC,OT,WHO,PRE])=>{const A=ARC,g=A.gl;window.vt=performance.now();performance.now=()=>vt;window.gvTick=()=>{};A.show=null;A.intro=0;GP.use=true;UI.subs='auto';g.sc=1;g.cam=2;
window.who=()=>{const b=A.ball;if(WHO==='r'){if(b.pass){window.W0=b.pass.to;}return window.W0||A.P[OT*5];}if(A.ibs&&A.ibs.R)return window.W0=A.ibs.R.i;if(window.W0&&!(A.state==='dead'&&A.nx===OT))return W0;return window.W0=A.P[OT*5+3];};
window.CP=null;window.camf=()=>{const q=who(),rim=mir(OT,0);if(CP===null||Math.hypot(q.rx-CP[0],q.ry-CP[1])>12)CP=[q.rx,q.ry];CP[0]+=(q.rx-CP[0])*.12;CP[1]+=(q.ry-CP[1])*.12;const d=dirOf(OT);let e;if(SC==='make'||SC==='press'||SC==='base')e=[CP[0]+d*(SC==='base'?-11:12),5.6,CP[1]+(CP[1]>25?-7.5:7.5)];else e=SC==='side'?[CP[0]+d*11,5.6,CP[1]+(CP[1]>25?-1:1)*(window.CY||2.2)]:[CP[0]+d*8,5.6,CP[1]+(CP[1]>25?-12:12)];return [e,[CP[0],4.0,CP[1]],.72];};
window.tag=()=>{const b=A.ball;return (A.state+(A.ibs?(A.ibs.ready?' ibs':' walk'):'')+(b.pass?' pass-'+b.pass.k:'')+(b.pk9?' pk':'')+' '+(A.timer||0).toFixed(1));};
window.go=n=>{for(let i=0;i<n;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;try{g.rf&&g3Extras(g);}catch(e){window.XE=String(e.stack).slice(0,300);}g3Cam(1/60);if(i===n-2){CUT=camf();g.fade=0;g3Draw(1e-4);}else camf();}CUT=camf();g.fade=0;g3Draw(1e-4);};
A.gl.fp=undefined;let n=0;
if(SC==='make'||SC==='press'){if(SC==='press'){A.d[1-OT].press='man';if(OT===1)UI.pwhen='always';}for(;n<30;n++){arcHalfSet(1-OT);A.shot=30;for(let i=0;i<20;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;}const q=A.P[(1-OT)*5+1];q.x=mir(1-OT,78);q.y=18;A.ball.h=q;arcShoot(q,.9);if(A.ball.shot&&A.ball.shot.made)break;}let k=0;for(;k<400&&A.state!=='dead';k++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;}}
else{arcHalfSet(OT);A.clock=300;go(3);for(let i=0;i<70;i++){vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);g.t+=1/60;g.dt=1/60;g3Extras(g);}const P={side:[70,-1],base:[95,33],back:[30,51]}[SC];arcOut(OT,mir(OT,P[0]),P[1],{foul:1});}
if(PRE)go(Math.round(PRE*60));return [SC,n,tag(),A.state,A.nx];}""",[SCEN,OT,WHO,PRE]))
            await ev("()=>document.querySelectorAll('.arc-call,.arc-msg,#tvE,.arc-bar,#tvb,#arcCv2').forEach(e=>e.style.visibility='hidden')")
            from PIL import Image,ImageDraw;I=[]
            for n in range(int(float(SECS)*float(FPS))):
                tg=await ev("(n)=>{window.DBG=1;ARC.joy={x:0,y:0,on:false};go(n);const A=ARC,S=A.ibs,q=who();const H=A.rh;return tag()+(H?' R'+H.ph+(H.dr?'d':'')+(H.r?Math.hypot(H.r.x-H.x,H.r.y-H.y).toFixed(1):''):' Rnone')+(window.XE?' XE':'')+(window.DBG&&S?' d'+Math.hypot(q.rx-S.gx,q.ry-S.y).toFixed(1)+' w'+(q.tiW==null?'-':q.tiW.toFixed(1))+' a'+q.ang.toFixed(1)+' s'+Math.hypot(q.svx,q.svy).toFixed(0):'');}",round(60/float(FPS)));await pg.screenshot(path=OUT+"/f.png",timeout=120000);im=Image.open(OUT+"/f.png").convert("RGB").resize((380,310));ImageDraw.Draw(im).text((5,4),str(n)+" "+tg,fill="yellow");I.append(im)
            cols=6;S=Image.new("RGB",(380*cols,310*((len(I)+cols-1)//cols)));[S.paste(im,(380*(k%cols),310*(k//cols))) for k,im in enumerate(I)];S.save(OUTP,quality=88)
'''+src[j:]
exec(compile(src,'x','exec'))
