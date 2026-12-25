# python3 gfxc.py FILE OUTDIR [TEAM] : same frames, same cameras
import sys,re,asyncio
F,OUT=sys.argv[1],sys.argv[2];TEAM=sys.argv[3] if len(sys.argv)>3 else "Maryland"
src=open("shv.py").read()
import os;os.makedirs(OUT,exist_ok=True)
src=src.replace("index_fo.html",F).replace('{"width":760,"height":760}','{"width":1440,"height":810}').replace("Maryland",TEAM)
i=src.index("            row=[]");j=src.index("        W=Image.new")
src=src[:i]+'''            await pg.evaluate("()=>{ARC.P[1].p=Object.assign({},ARC.P[1].p);window.c00=g3Cam;window.CUT=null;const c0=g3Cam;window.g3Cam=function(dt){if(!CUT)return c0(dt);const g=ARC.gl,q=ARC.P[CUT[0]],a=q.ang+CUT[1],as=g.cv.width/g.cv.height,L=[q.rx,CUT[3]+(q.rz||0),q.ry];g.eye=[L[0]+Math.cos(a)*CUT[2],CUT[4],L[2]+Math.sin(a)*CUT[2]];g.look=L;g.fov=CUT[5];g.as=as;g.vp=g3Mul(g3Persp(CUT[5],as,1.0,320),g3Look(g.eye,L));};}")
            await pg.evaluate("()=>{const A=ARC;JV=null;A.aDown=0;A.intro=0;A.ball.shot=null;A.ball.free=false;A.state='live';A.ibs=null;A.ft=null;arcHalfSet(0);A.off=0;A.ball.h=A.P[0];A.ctrl=0;A.crossed=true;A.clock=127;A.shot=14;A.score=[41,38];A.tf=[5,8];A.tos=[3,2];window.pin=()=>{};A.P.forEach((q,i)=>{const d=dirOf(0);q.jm=null;q.fol=0;q.z=0;q.dk=null;q.x=rimOf(0)-d*(q.i===0?24:5+(q.i*7)%19)+(q.team?2.5*d:0);q.y=6+q.i*9;q.rx=q.x;q.ry=q.y;});window.g3Cam=camReal;window.g3Hud=hudReal;{const e=document.getElementById('arcC');e.style.cssText='';e.hidden=false;const m=document.getElementById('arcCall');m.style.cssText='';}fr(50);A.clock=127;A.shot=14;A.state='live';}")
            for k in ("hw","bl","cs","br","hm","rw"):
                await pg.evaluate("(k)=>{const A=ARC;UI.tv9=k;tvBuild();A.score=[44,38];const q=A.P[2];q.e.pts=14;Object.assign(bx(q.e),{fga:9,fgm:5,tpa:3,tpm:2});tvNote(q.p.ln.toUpperCase(),tvStat(q).join('  ·  '),0);A.fbk=null;arcSay(arcName(q)+' buries the three!');g3Draw(.001);tvTick();}",k);await pg.wait_for_timeout(1300);await pg.screenshot(path="@D@/%s.png"%k)
            await pg.evaluate("()=>{const A=ARC;UI.tv9='hw';tvBuild();A.gl.wp9=1;A.gl.fade=.62;g3Hud(document.getElementById('arcC'),Math.min(2,devicePixelRatio||1));}");await pg.screenshot(path="@D@/wipe.png")
            await pg.evaluate("()=>{const A=ARC,g=A.gl;g.fade=0;g.rp={f:0};g3Hud(document.getElementById('arcC'),1);g.rp=null;}");await pg.screenshot(path="@D@/replay.png")
            for k in ("cs","br"):
                await pg.evaluate("async(k)=>{const A=ARC;UI.tv9=k;tvBuild();UI.show='full';kitFonts();shBadge(A.u);shBadge(A.o);A.show=null;showStart();showBeat(k==='cs'?1:0);for(let i=0;i<40;i++){showStep(.05);}if(A.show)showBeat(A.show.B.findIndex(b=>b.k===(k==='cs'?'match':'keys')));for(let i=0;i<30;i++)showStep(.05);g3Draw(.02);await new Promise(r=>setTimeout(r,300));g3Draw(.02);}",k);await pg.screenshot(path="@D@/show_%s.png"%k)
            await pg.evaluate("""()=>{CUT=null;const me=ARC.P[1];JV=null;ARC.aDown=0;}""")
        print(errs);await b.close();return
'''+src[j:]
src=src.replace('pg.on("pageerror"','await pg.add_init_script("{let s=12345;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647;}}");pg.on("pageerror"')
src=src.replace('@D@',OUT);sys.argv=['x','x','three','2','5','200']
src=src.replace("await pg.evaluate(INIT)","await pg.evaluate(INIT.replace(\"Maryland\",TEAM9))",1).replace("async def main():","TEAM9=\"%s\"\nasync def main():"%TEAM,1)
src=src.replace("await pg.evaluate(INIT","await pg.evaluate('()=>{window.camReal=g3Cam;window.hudReal=g3Hud}');await pg.evaluate(INIT",1)
exec(compile(src,"g","exec"))
