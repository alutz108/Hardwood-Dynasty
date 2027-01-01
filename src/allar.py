# builds every home arena and tournament site once and reports anything that throws, overflows the picture sheet or leaves a bad number
import asyncio,sys
from playwright.async_api import async_playwright
JS=open('film.py').read().split('JS="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":320,"height":200});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(300);await pg.evaluate(JS,["Duke","Dayton","0","9",7,"",""])
        n=await pg.evaluate("""()=>{const A=ARC,g=A.gl;window.VL=S.teams.map(t=>venueOf(t)).concat(Object.entries(NV).map(([k,a])=>({nm:a[0],city:a[1],cap:a[2],ty:a[3],yr:2000,t:null,neu:a[3]==='dome'?'Final Four':'NCAA Tournament',ev:null,raised:a[3]==='dome'})));window.OUT9=[];const a0=arArt;window.NUL=0;window.arArt=()=>{const K=a0(),p0=K.put;K.put=(w,h,f)=>{const r=p0.call(K,w,h,f);if(!r)NUL++;return r;};return K;};return VL.length}""")
        i=0;bad=[];mx=0;tot=0;vmax=0
        while i<n:
            R=await pg.evaluate("""i=>{const A=ARC,g=A.gl,o=[];for(let k=i;k<Math.min(i+6,VL.length);k++){const v=VL[k];A.vn=v;NUL=0;const t0=Date.now();let e='';try{const B=[];const q=d=>{let bad=0;for(let j=0;j<d.length;j++)if(!(d[j]>-1e5&&d[j]<1e5))bad++;B.push(d.length/9);if(bad)e+=' bad numbers '+bad;return {vao:null,b:null,n:d.length/9};};const T=g.tex;g.tex=()=>null;const keep={};['stat','sth','ceil','jq','jv1','jv2','lq','arQ','arB','fq','crowd','arT'].forEach(x=>keep[x]=g[x]);g.arT=null;g3Arena(g,A,q,()=>({}));g.tex=T;Object.assign(g,keep);o.push([v.t?v.t.name:v.nm,e,NUL,Date.now()-t0,B.reduce((a,b)=>a+b,0),g.fans.length,g.dims.H|0,g.dims.B.t]);}catch(x){o.push([v.t?v.t.name:v.nm,'THROW '+String(x.stack).slice(0,300),0,0,0,0]);}}return o;}""",i)
            for r in R:
                mx=max(mx,r[3]);tot+=r[3];vmax=max(vmax,r[4])
                if r[1] or r[2]:bad.append(r)
            i+=6
        print("built",n,"problems",len(bad),bad[:12],"slowest ms",mx,"mean",tot//n,"most corners",vmax);await b.close()
asyncio.run(main())
