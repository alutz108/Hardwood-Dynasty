# python3 gfxc.py FILE OUTDIR [TEAM] : same frames, same cameras
import sys,re,asyncio
F,OUT=sys.argv[1],sys.argv[2];TEAM=sys.argv[3] if len(sys.argv)>3 else "Maryland"
src=open("shv.py").read()
import os;os.makedirs(OUT,exist_ok=True)
src=src.replace("index_fo.html",F).replace('{"width":760,"height":760}','{"width":1440,"height":810}').replace("Maryland",TEAM)
i=src.index("            row=[]");j=src.index("        W=Image.new")
src=src[:i]+'''            await pg.evaluate("()=>{ARC.P[1].p=Object.assign({},ARC.P[1].p);window.H0=document.querySelectorAll('.x');window.CUT=null;const c0=g3Cam;window.g3Cam=function(dt){if(!CUT)return c0(dt);const g=ARC.gl,q=ARC.P[CUT[0]],a=q.ang+CUT[1],as=g.cv.width/g.cv.height,L=[q.rx,CUT[3]+(q.rz||0),q.ry];g.eye=[L[0]+Math.cos(a)*CUT[2],CUT[4],L[2]+Math.sin(a)*CUT[2]];g.look=L;g.fov=CUT[5];g.as=as;g.vp=g3Mul(g3Persp(CUT[5],as,1.0,320),g3Look(g.eye,L));};}")
            await pg.evaluate("()=>{const A=ARC,q=A.P[1];JV=null;A.aDown=0;A.ball.shot=null;A.ball.h=q;A.ball.free=false;A.state='live';q.jm=null;q.fol=0;q.z=0;arcSetup;q.x=20;q.y=30;q.rx=20;q.ry=30;}")
            for k in range(8):
                await pg.evaluate("(k)=>{const A=ARC,q=A.P[1];A.state='live';A.shot=25;A.joy={x:1,y:0,on:true};A.keys={Shift:true};fr(k?3:40);if(q.x>70){q.x-=40;q.rx-=40;}CUT=[1,1.5,10.5,3.3,4.0,.62];g3Draw(.0001);}",k);await pg.screenshot(path="@D@/run%d.png"%k)
            await pg.evaluate("()=>{CUT=null;fr(20);g3Draw(.0001);}");await pg.screenshot(path="@D@/game.png")
            print(await pg.evaluate("()=>{const a=[];for(let i=0;i<12;i++){const t=Date.now();ARC.gl.gl.finish();g3Draw(.0001);const px=new Uint8Array(4);ARC.gl.gl.readPixels(0,0,1,1,ARC.gl.gl.RGBA,ARC.gl.gl.UNSIGNED_BYTE,px);a.push(Date.now()-t);}a.sort((x,y)=>x-y);return 'frame ms '+a[6].toFixed(0)+' size '+ARC.gl.cv.width+'x'+ARC.gl.cv.height;}"))
            await pg.evaluate("""()=>{CUT=null;const me=ARC.P[1];JV=null;ARC.aDown=0;}""")
        print(errs);await b.close();return
'''+src[j:]
src=src.replace('pg.on("pageerror"','await pg.add_init_script("{let s=12345;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647;}}");pg.on("pageerror"')
src=src.replace('@D@',OUT);sys.argv=['x','x','three','2','5','200']
src=src.replace("await pg.evaluate(INIT)","await pg.evaluate(INIT.replace(\"Maryland\",TEAM9))",1).replace("async def main():","TEAM9=\"%s\"\nasync def main():"%TEAM,1)
exec(compile(src,"g","exec"))
