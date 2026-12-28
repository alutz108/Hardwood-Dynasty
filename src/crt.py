# python3 crt.py FILE OUT.png "Team|Team" [cols] [w] : flat court sheet, drawn by the game itself
import asyncio,sys,base64
from playwright.async_api import async_playwright
F,OUT,TEAMS=sys.argv[1:4];COLS=int(sys.argv[4]) if len(sys.argv)>4 else 3;W=int(sys.argv[5]) if len(sys.argv)>5 else 760
JS="""async([names,cols,w])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(0,'A');UI.modal=null;render();await new Promise(r=>kitFonts(r));const L=names.split('|'),h=Math.round(w*72/128),R=Math.ceil(L.length/cols),cv=document.createElement('canvas');cv.width=w*cols;cv.height=(h+22)*R;const c=cv.getContext('2d');c.fillStyle='#111';c.fillRect(0,0,cv.width,cv.height);const bad=[];
for(let i=0;i<L.length;i++){let v;if(L[i][0]==='@'){v={nm:'Neutral Arena',city:'Las Vegas, NV',neu:'',ev:null};}const t=S.teams.find(t=>t.name===L[i]);if(!t&&!v){bad.push(L[i]);continue;}v=v||venueOf(t);const im=await new Promise(r=>{const im=new Image();im.onload=()=>r(im);im.onerror=()=>r(null);im.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(badge(t,512));});if(window.ctPre)await ctPre(v);const f=g3Floor(v,im,2048),x=(i%cols)*w,y=Math.floor(i/cols)*(h+22);c.imageSmoothingQuality='high';c.drawImage(f,x,y+22,w-4,h-2);c.fillStyle='#fff';c.font='bold 15px sans-serif';c.fillText(L[i]+' · '+t.conf,x+6,y+16);}
return [cv.toDataURL('image/jpeg',.9),bad];}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":900,"height":600})
        pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(700)
        d,bad=await pg.evaluate(JS,[TEAMS,COLS,W]);open(OUT,"wb").write(base64.b64decode(d.split(",")[1]));print("bad",bad);await b.close()
asyncio.run(main())
