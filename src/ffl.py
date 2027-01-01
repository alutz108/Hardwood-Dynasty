# ffl.py FILE OUT : every Final Four floor, and the older versions you get from an older logo
import asyncio,sys,base64
from playwright.async_api import async_playwright
JS="""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');UI.modal=null;render();await new Promise(r=>kitFonts(r));const G=[['fdet',0],['flv',0],['find',2026],['fsat',2025],['fphx',2024],['fhou',2023],['fnol',2022],['fmsp',2019],['farl',2014],['fatl',2013],['find',2021],['fphx',2017],['fdet',2009],['fsat',2008]],W=960,H=540,C=2,cv=document.createElement('canvas');cv.width=W*C;cv.height=(H+24)*Math.ceil(G.length/C);const c=cv.getContext('2d');c.fillStyle='#111';c.fillRect(0,0,cv.width,cv.height);const o0=ffYr;G.forEach(([k,y],i)=>{window.__y=y;ffYr=()=>y;const o=evMake({n:1,ev:'x',h:3,qv:{v:k,p:'',fl:'f:'+k}}),f=ctFloor(o.V,3072),x=(i%C)*W,Y=Math.floor(i/C)*(H+24);c.imageSmoothingQuality='high';c.drawImage(f,x,Y+24,W-4,H-2);c.fillStyle='#fff';c.font='bold 16px sans-serif';c.fillText(ffCity(k)+(y?' '+y:''),x+8,Y+18);});return cv.toDataURL('image/jpeg',.9);}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":900,"height":600});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:500]));src=open("/home/claude/fo/"+sys.argv[1]).read().replace("const ffYr=k=>","let ffYr=k=>");open("/home/claude/fo/_t.html","w").write(src)
        await pg.goto("file:///home/claude/fo/_t.html");await pg.wait_for_timeout(500);d=await pg.evaluate(JS);open("/tmp/claude-0/s/262365429612/scratchpad/"+sys.argv[2],"wb").write(base64.b64decode(d.split(",")[1]));await b.close()
asyncio.run(main())
