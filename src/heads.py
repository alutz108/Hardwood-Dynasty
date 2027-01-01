# heads.py FILE OUT [view]: ten faces on one sheet
import asyncio,sys,os
from playwright.async_api import async_playwright
from PIL import Image
F,OUT=sys.argv[1:3];V=sys.argv[3] if len(sys.argv)>3 else "[.35,2.9,.02,-.30,.44]";TM=sys.argv[4] if len(sys.argv)>4 else "Maryland";OP=sys.argv[5] if len(sys.argv)>5 else "Duke"
src=open('/home/claude/fo/film.py').read();JS=src.split('JS="""')[1].split('"""')[0];D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":480,"height":480});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:600]))
        await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};}");await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500);await asyncio.wait_for(pg.evaluate(JS,[TM,OP,"0","41","1","",""]),90)
        await pg.evaluate("""()=>{ARC.gl.lap=true;window.g3Hud=()=>{const c=document.getElementById('arcC');c.getContext('2d').clearRect(0,0,c.width,c.height);};{const st=document.createElement('style');st.textContent='#arcade>*:not(canvas):not(:has(canvas#arcG)){visibility:hidden!important}#arcG{visibility:visible!important}';document.head.appendChild(st);}
          window.g9=window.g3Cam;window.CV=null;window.g3Cam=function(dt){if(!window.CV)return g9(dt);const g=ARC.gl,as=g.cv.width/g.cv.height,[E,L,f]=CV;g.eye=E;g.look=L;g.fov=f;g.as=as;g.nr=.5;g.vp=g3Mul(g3Persp(f,as,.5,520),g3Look(E,L));};go(200);ARC.gl.cam=2;document.querySelectorAll('#tvb,#tvE,.tvb,.tv').forEach(e=>{if(e.id!=='arcade')e.style.display='none'});
          window.hd=(i,k)=>{const q=ARC.P[i],S=q.hp,w=hpW(S,S.X[HP.BI.Head]),G=S.G[HP.BI.Head],f=HQ.rot(G,[0,0,1]),c=Math.cos(S.ya),s=Math.sin(S.ya),a=Math.atan2(-f[0]*s+f[2]*c,f[0]*c+f[2]*s)+k[0];const r=k[1],L=[w[0],w[1]+.35+k[3],w[2]];const fx=f[0]*c+f[2]*s,fz=-f[0]*s+f[2]*c,A=Math.atan2(fz,fx)+k[0];CV=[[L[0]+Math.cos(A)*r,L[1]+k[2]*r,L[2]+Math.sin(A)*r],L,k[4]];ARC.P.forEach((z,j)=>{});};}""")
        if os.environ.get('STY'):await pg.evaluate("a=>{ARC.P.forEach((q,i)=>{const L=lookOf(q.p),s=a[i];L.st=s;L.hb=0;L.hair=i%3===0?[.17,.105,.06]:i%3===1?[.05,.04,.036]:[.30,.19,.10];});hpKits(ARC.gl,ARC);}",[int(x) for x in os.environ['STY'].split(',')])
        I=[]
        for i in range(10):
            await pg.evaluate("([i,k])=>{hd(i,k);shoot9();shoot9();}",[i,eval(V)]);await pg.evaluate("()=>{const b=document.getElementById('tvb');if(b)b.style.display='none';}");await pg.screenshot(path=D+"_h"+OUT+".png");I.append(Image.open(D+"_h"+OUT+".png").convert("RGB").resize((400,400)))
        S=Image.new("RGB",(2000,800));[S.paste(im,(400*(i%5),400*(i//5))) for i,im in enumerate(I)];S.save(D+OUT+".jpg",quality=90);await b.close()
asyncio.run(main())
