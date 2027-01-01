# compile every shader in the game and print what's wrong: glc.py FILE
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page();await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(300)
        print(await pg.evaluate("""()=>{const c=document.createElement('canvas'),gl=c.getContext('webgl2'),o=[];const L={HP_VS:[HP_VS,0],HP_FS:[HP_FS,1],G3_FS:[G3_FS,1],G3_VS:[G3_VS,0],G3_QF:[G3_QF,1],G3_QV:[G3_QV,0],G3_PL:[G3_PL,1],G3_PC:[G3_PC,1],LK_CF:[LK_CF,1],VC_FS:[VC_FS,1],CS_FS:[CS_FS,1],FNV:[FNV,0]};for(const k in L){const s=gl.createShader(L[k][1]?gl.FRAGMENT_SHADER:gl.VERTEX_SHADER);gl.shaderSource(s,L[k][0]);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)){const e=gl.getShaderInfoLog(s);o.push(k+': '+e.slice(0,500));const m=/0:(\\d+)/.exec(e);if(m)o.push(L[k][0].split('\\n')[m[1]-1].slice(0,300));}}return o.join('\\n')||'all good';}"""));await b.close()
asyncio.run(main())
