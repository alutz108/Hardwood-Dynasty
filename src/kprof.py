# how long one frame takes to draw, old against new, same scene: kperf.py A B
import asyncio,sys
from playwright.async_api import async_playwright
src=open('/home/claude/fo/film.py').read();JS=src.split('JS="""')[1].split('"""')[0]
async def one(b,F):
    pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]));await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};window.rn9=performance.now.bind(performance);}");await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(400);await asyncio.wait_for(pg.evaluate(JS,["Maryland","Duke","0","41","1","",""]),90);await pg.evaluate("()=>{ARC.gl.lap=true;go(150);}")
    await pg.evaluate("""()=>{window.pf=(c,n)=>{const g=ARC.gl,gl=g.gl,px=new Uint8Array(4);g.cam=c;go(30);g.fade=0;for(let i=0;i<3;i++)g3Draw(1e-4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const o=[];for(let i=0;i<n;i++){const t=rn9();g3Draw(1e-4);const t1=rn9();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);o.push([rn9()-t,t1-t]);}o.sort((a,b)=>a[0]-b[0]);return o[n>>1].map(x=>Math.round(x));};}""")
    return pg
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for f in sys.argv[1:]:
            q=await one(b,f);await q.evaluate("()=>{pf(6,1)}");print(f,await q.evaluate("()=>({tri:[HP.M.i0,HP.M.i1,HPL.a.length,HPL.b.length].map(x=>x/3),inst:ARC.gl.n,dyl:ARC.gl.dyl.n/3,lists:(ARC.gl.hp.list||[]).map(l=>l.length),crowd:[ARC.gl.spr.n,ARC.gl.spr.m],stat:[ARC.gl.stat.n/3,ARC.gl.sth.n/3]})"))
            await q.evaluate("""()=>{const g=ARC.gl,gl=g.gl;window.OFF='';const w=(n,k)=>{const f=window[n];window[n]=function(...a){if(OFF===k||OFF==='mir'&&k==='mir')return;return f.apply(this,a);};};
              const h0=window.hpDraw;window.hpDraw=function(g,m,...a){if(OFF==='pl'&&m===0||OFF==='plm'&&m===1||OFF==='pls'&&m===5)return;return h0(g,m,...a);};w('lkCrowdDraw','cr');w('lkShadow','sh');if(window.kMirror)w('kMirror','mir');w('g3Post','post');w('g3Jumbo','jb');w('vcDraw','vc');w('csDraw','cs');
              const da=gl.drawArrays.bind(gl);gl.drawArrays=(m,o,n)=>{if(OFF==='stat'&&n===g.stat.n||OFF==='fl'&&n===g.fq.n)return;da(m,o,n);};}""")
            for c in (6,7):
                r={}
                for o in ("","cr","sh","mir","plm","pl","pls","post","stat","fl","cs","vc",""):r[o or "all"+str(len(r))]=(await q.evaluate("([c,o])=>{OFF=o;return pf(c,5)}",[c,o]))[0]
                print(c,r)
            await q.close()
        await b.close()
asyncio.run(main())
