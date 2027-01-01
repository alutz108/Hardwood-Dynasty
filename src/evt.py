# python3 evt.py FILE OUT.jpg which(conf|ncaa|early) cols w : neutral floors drawn by the game itself
import asyncio,sys,base64
from playwright.async_api import async_playwright
F,OUT,WH=sys.argv[1:4];COLS=int(sys.argv[4]) if len(sys.argv)>4 else 4;W=int(sys.argv[5]) if len(sys.argv)>5 else 570
JS="""async([wh,cols,w])=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');UI.modal=null;render();await new Promise(r=>kitFonts(r));const G=[],B=(ev,x)=>G.push([ev+(x&&x.y?' '+x.y:'')+(x&&x.reg!==undefined?' r'+x.reg+' rd'+x.rd:''),{n:1,ev,h:3,a:9,id:'t'+G.length,...x}]);const h=n=>S.teams.findIndex(t=>t.conf===n);
if(wh==='conf')confNames().forEach(c=>B(c+' Tournament',{h:h(c),a:h(c)}));
if(wh==='ncaa'){B('NCAA First Four');B('NCAA Tournament',{reg:0,rd:0});B('NCAA Tournament',{reg:1,rd:1});[0,1,2,3].forEach(r=>B('NCAA Tournament',{reg:r,rd:2}));B('NCAA Tournament',{reg:2,rd:3});B('NCAA Final Four');B('National Championship');B('NIT Finals');B('Neutral site');for(let y=0;y<4;y++)B('NCAA Final Four',{y:2028+y});}
if(wh==='early')["Jimmy V Classic","Champions Classic"].forEach(e=>B(e));
const hh=Math.round(w*72/128),R=Math.ceil(G.length/cols),cv=document.createElement('canvas');cv.width=w*cols;cv.height=(hh+22)*R;const c=cv.getContext('2d');c.fillStyle='#111';c.fillRect(0,0,cv.width,cv.height);const bad=[];const y0=S.year;
G.forEach(([n,g],i)=>{try{if(g.y){S.year=g.y-1;}const v=gameVenue(g),f=g3Floor(v,null,2048),x=(i%cols)*w,y=Math.floor(i/cols)*(hh+22);c.imageSmoothingQuality='high';c.drawImage(f,x,y+22,w-4,hh-2);c.fillStyle='#fff';c.font='bold 14px sans-serif';c.fillText(n+' · '+v.nm,x+6,y+16);}catch(e){bad.push(n+' '+e.stack.slice(0,200));}S.year=y0;});return [cv.toDataURL('image/jpeg',.9),bad];}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":900,"height":600})
        pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(700)
        d,bad=await pg.evaluate(JS,[WH,COLS,W]);open(OUT,"wb").write(base64.b64decode(d.split(",")[1]));print("bad",bad);await b.close()
asyncio.run(main())
