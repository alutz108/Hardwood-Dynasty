# the courts page's floors on one sheet, no logos loaded: python3 ctsheet.py FILE OUT group cols
import asyncio,sys,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("ERR",str(e)[:300]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(900)
        d=await pg.evaluate("""async([g,cols])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');await new Promise(r=>kitFonts(r));FG.g=g;const L=fgList(),w=540,h=304,t=46,R=Math.ceil(L.length/cols),cv=document.createElement('canvas');cv.width=(w+12)*cols+12;cv.height=(h+t+8)*R+12;const c=cv.getContext('2d');c.fillStyle='#10161e';c.fillRect(0,0,cv.width,cv.height);L.forEach((x,i)=>{const f=ctFloor(x.v(),1024),X=12+(i%cols)*(w+12),Y=12+Math.floor(i/cols)*(h+t+8);c.imageSmoothingQuality='high';c.drawImage(f,X,Y,w,h);c.fillStyle='#fff';c.font='bold 17px sans-serif';c.fillText(x.n,X+2,Y+h+19);c.fillStyle='#9aa7b6';c.font='14px sans-serif';c.fillText(x.p,X+2,Y+h+37);});return cv.toDataURL('image/jpeg',.88);}""",[sys.argv[3],int(sys.argv[4])])
        open(sys.argv[2],"wb").write(base64.b64decode(d.split(",")[1]));await b.close()
asyncio.run(main())
