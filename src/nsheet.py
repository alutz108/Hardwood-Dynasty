# picture sheets of the tournament floors. python3 nsheet.py OUTDIR
import asyncio,sys,base64
from playwright.async_api import async_playwright
O=sys.argv[1]
JS="""async(wh)=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');await new Promise(r=>kitFonts(r));const G=[],B=(ev,l,x)=>{const o=evMake({n:1,ev,h:3,a:9,id:G.length,...x});G.push([l,o.V]);};const h=n=>S.teams.findIndex(t=>t.conf===n);let cols=4;
if(wh==='conf')["Big Ten","ACC","SEC","Big 12","Big East","Pac-12","Missouri Valley","Conference USA","Mountain West","West Coast","Atlantic 10","American","Sun Belt","Big West","SWAC","SoCon"].forEach(c=>B(c+' Tournament',c+' Tournament',{h:h(c),a:h(c)}));
if(wh==='mm'){cols=3;B('NCAA First Four','First Four');B('NCAA East','Opening weekend, Pittsburgh',{reg:0,rd:0});B('NCAA West','Opening weekend, Fort Worth',{reg:1,rd:1});["East","West","South","Midwest"].forEach((r,i)=>B('NCAA '+r,r+' Regional',{reg:i,rd:2}));B('Maui Invitational','Maui Invitational');B('Battle 4 Atlantis','Battle 4 Atlantis');}
if(wh==='ff'){cols=2;[["fdet",2027],["flv",2028],["find",2029],["farl",2030],["fatl",2031],["fsat",0],["fhou",0],["fnol",0],["fphx",0],["fmsp",0]].forEach(([k,y])=>{const a=NV[k],y0=S.year;const v={nm:a[0],city:a[1],ty:a[3],t:null,ev:{k,ty:'ff',l:['FINAL','FOUR'],c:[XFF[k].b,XFF[k].c],b1:'FINAL FOUR'}};G.push(['Final Four, '+XFF[k].l[0]+XFF[k].l.slice(1).toLowerCase().replace(/ ./g,z=>z.toUpperCase())+(y?' '+y:''),v,y]);});}
const w=cols===4?620:cols===3?820:1100,hh=Math.round(w*72/128),R=Math.ceil(G.length/cols),cv=document.createElement('canvas');cv.width=(w+10)*cols+10;cv.height=(hh+44)*R+10;const c=cv.getContext('2d');c.fillStyle='#0f1218';c.fillRect(0,0,cv.width,cv.height);const y0=S.year;
G.forEach(([n,v,y],i)=>{if(y!==undefined)S.year=(y||2032)-1;const f=g3Floor(v,null,3072),x=10+(i%cols)*(w+10),Y=Math.floor(i/cols)*(hh+44);S.year=y0;c.imageSmoothingQuality='high';c.drawImage(f,x,Y+38,w,hh);c.fillStyle='#fff';c.font='22px '+JFN('o');c.fillText(n,x+2,Y+28);});return cv.toDataURL('image/jpeg',.92);}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":900,"height":600});pg.on("pageerror",lambda e:print("ERR",str(e)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600)
        for k in("conf","mm","ff"):
            d=await pg.evaluate(JS,k);open(f"{O}/{k}.jpg","wb").write(base64.b64decode(d.split(",")[1]))
        await b.close()
asyncio.run(main())
