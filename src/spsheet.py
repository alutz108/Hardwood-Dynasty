# spsheet.py FILE OUT cols "School:spot;School" : floors from above, with the made-up logos (add - as the 5th argument for no logos)
import asyncio,sys
from playwright.async_api import async_playwright
D="/tmp/claude-0/s/262365429612/scratchpad/";F,OUT,COL=sys.argv[1],sys.argv[2],int(sys.argv[3]);TS=sys.argv[4].split(";");NO=len(sys.argv)>5
async def main():
    async with async_playwright() as p:
        cx=await p.chromium.launch_persistent_context(D+"prcts",viewport={"width":1440,"height":900});pg=await cx.new_page();pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(1500)
        r=await pg.evaluate("""async([TS,COL,NO])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');UI.modal=null;SFX.on=false;render();LG.on=!NO;await new Promise(r=>kitFonts(r));const W=1024,H=576,cv=document.createElement('canvas'),R=Math.ceil(TS.length/COL);cv.width=W*COL;cv.height=H*R;cv.id='zz';const c=cv.getContext('2d'),O=[];S.courts={};
          for(let i=0;i<TS.length;i++){const [n,sp]=TS[i].split(':'),t=S.teams.find(x=>x.name===n);if(!t){O.push('NO '+n);continue;}if(sp)S.courts[t.id]={cb:sp};await new Promise(r=>lgPre([t],r));const f=ctFloor(venueOf(t),W),x=W*(i%COL),y=H*(i/COL|0);c.drawImage(f,x,y,W,H);c.fillStyle='#000a';c.fillRect(x+6,y+H-34,330,28);c.fillStyle='#fff';c.font='bold 18px Arial';c.fillText(n+' | '+t.conf+' | '+lgSpot(t,ctSpec(t).cb),x+14,y+H-14);O.push(n+' '+!!lgHas(lgCf(t.conf)));}
          document.body.innerHTML='';document.body.appendChild(cv);cv.style.cssText='position:absolute;left:0;top:0';return [O.join(', '),cv.toDataURL('image/jpeg',.9)];}""",[TS,COL,NO]);print(r[0])
        import base64;open(D+OUT+".jpg","wb").write(base64.b64decode(r[1].split(",")[1]));await cx.close()
asyncio.run(main())
