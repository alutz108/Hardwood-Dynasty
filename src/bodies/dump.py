import asyncio,json,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page();await pg.goto("file:///home/claude/fo/base88_fo.html");await pg.wait_for_timeout(500)
        r=await pg.evaluate("""async()=>{await new Promise(r=>hpNeed(r));const D=hpData();let s='';const m=HP.mesh;for(let i=0;i<m.length;i+=8192)s+=String.fromCharCode(...m.subarray(i,i+8192));return {mesh:btoa(s),lo:HP.M.lo,hi:HP.M.hi,ds:HP.M.ds,a:HPL.a,b:HPL.b,fk:Object.keys(FCD)};}""")
        json.dump(r,open("dump.json","w"));print(len(r['mesh']),r['fk'],r['lo'],r['hi']);await b.close()
asyncio.run(main())
