# python3 gfxc.py FILE OUTDIR [TEAM] : same frames, same cameras
import sys,re,asyncio
F,OUT=sys.argv[1],sys.argv[2];TEAM=sys.argv[3] if len(sys.argv)>3 else "Maryland"
src=open("shv.py").read()
import os;os.makedirs(OUT,exist_ok=True)
src=src.replace("index_fo.html",F).replace('{"width":760,"height":760}','{"width":1440,"height":810}').replace("Maryland",TEAM)
i=src.index("            row=[]");j=src.index("        W=Image.new")
src=src[:i]+'''            await pg.evaluate("()=>{ARC.P[1].p=Object.assign({},ARC.P[1].p);window.H0=document.querySelectorAll('.x');window.CUT=null;const c0=g3Cam;window.g3Cam=function(dt){if(!CUT)return c0(dt);const g=ARC.gl,q=ARC.P[CUT[0]],a=q.ang+CUT[1],as=g.cv.width/g.cv.height,L=[q.rx,CUT[3]+(q.rz||0),q.ry];g.eye=[L[0]+Math.cos(a)*CUT[2],CUT[4],L[2]+Math.sin(a)*CUT[2]];g.look=L;g.fov=CUT[5];g.as=as;g.vp=g3Mul(g3Persp(CUT[5],as,1.0,320),g3Look(g.eye,L));};}")
            shots=[("face",6,[1,.45,5.2,5.6,5.9,.62]),("full",0,[1,.7,11,3.5,4.2,.62]),("side",10,[1,1.7,11,3.6,4.2,.62]),("back",0,[1,2.7,10,3.8,4.6,.62]),("opp",0,[6,.5,10,3.5,4.4,.62])]
            for n,f,c in shots:
                await pg.evaluate("([f,c])=>{if(f)fr(f);CUT=c;g3Draw(.0001);}",[f,c]);await pg.screenshot(path='@D@/'+n+'.png')
            await pg.evaluate("""()=>{CUT=null;const me=ARC.P[1];JV=null;ARC.aDown=0;}""")
        print(errs);await b.close();return
'''+src[j:]
src=src.replace('pg.on("pageerror"','await pg.add_init_script("{let s=12345;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647;}}");pg.on("pageerror"')
src=src.replace('@D@',OUT);sys.argv=['x','x','three','2','5','200']
src=src.replace("await pg.evaluate(INIT)","await pg.evaluate(INIT.replace(\"Maryland\",TEAM9))",1).replace("async def main():","TEAM9=\"%s\"\nasync def main():"%TEAM,1)
exec(compile(src,"g","exec"))
