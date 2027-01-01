# evfl.py FILE OUT : tournament floors with made-up stand-in logos on them
import asyncio,sys,base64,os
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
D="/tmp/claude-0/s/262365429612/scratchpad/";Q=D+"evfake";os.makedirs(Q,exist_ok=True)
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def mk(n,t,bg,fg,w=250,h=250,kind="oval"):
    im=Image.new("RGBA",(w,h),(0,0,0,0));d=ImageDraw.Draw(im)
    if kind=="oval":d.ellipse((4,h*.18,w-4,h*.82),fill=bg,outline=fg,width=6)
    elif kind=="round":d.ellipse((4,4,w-4,h-4),fill=bg,outline=fg,width=8)
    elif kind=="box":d.rounded_rectangle((3,h*.3,w-3,h*.7),14,fill=bg)
    z=60
    while d.textlength(t,font=ImageFont.truetype(F,z))>w*.78:z-=2
    d.text((w/2,h/2),t,font=ImageFont.truetype(F,z),fill=fg,anchor="mm");im.save(f"{Q}/{n}.png")
mk("maui_invitational_2015-pres","TEST MAUI","#0a8aa6","#ffffff");mk("battle_4_atlantis_2011-pres","TEST ATL","#0a3f7a","#8fe0ea",kind="round");mk("players_era_festival","TEST ERA","#d8b04a","#141519",kind="box")
mk("acc","TEST A","#0b2f6b","#ffffff",kind="box");mk("big_ten_conference","TEST TEN","#0a4fa3","#ffffff",kind="oval");mk("sec_tournament","TEST S","#06386e","#ffc72c",kind="round");mk("sec","TEST S","#06386e","#ffc72c",kind="round")
mk("march_madness","TEST MM","#1266cc","#ffffff",kind="box");mk("final_four_2027","TEST 27","#ef7a2f","#15171c",kind="round");mk("nit","TEST N","#1c2b4a","#ffffff",kind="box");mk("maryland_terrapins_2012-pres","TEST M","#c8102e","#ffd200",kind="round")
JS="""async()=>{const G=[],B=(ev,x)=>G.push([ev,{n:1,ev,h:21,a:9,id:'t'+G.length,...x}]),W=800,H=450;["Maui Invitational","Battle 4 Atlantis","Players Era Festival"].forEach(e=>B(e));B('ACC Tournament');B('Big Ten Tournament');B('SEC Tournament');B('NCAA East',{reg:0,rd:0});B('NCAA Final Four');B('NIT Finals');G.push(['Maryland home',null,venueOf(T(S.user))]);G.push(['Duke home',null,venueOf(S.teams.find(t=>t.name==='Duke'))]);G.push(['Alabama home',null,venueOf(S.teams.find(t=>t.name==='Alabama'))]);
const cv=document.createElement('canvas');cv.width=W*3;cv.height=(H+20)*4;const c=cv.getContext('2d');c.fillStyle='#111';c.fillRect(0,0,cv.width,cv.height);for(let i=0;i<G.length;i++){const v=G[i][2]||gameVenue(G[i][1]);await new Promise(r=>kitFonts(()=>lgPre([v.t,v.ev],r)));const f=ctFloor(v,2048),x=(i%3)*W,y=Math.floor(i/3)*(H+20);c.imageSmoothingQuality='high';c.drawImage(f,x,y+20,W-4,H-2);c.fillStyle='#fff';c.font='bold 14px sans-serif';c.fillText(G[i][0],x+6,y+15);}return cv.toDataURL('image/jpeg',.9);}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1280,"height":860});E=[];pg.on("pageerror",lambda e:E.append(str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');UI.modal=null;render();lgShow();}")
        async with pg.expect_file_chooser() as fc:await pg.click('[data-act="lg"][data-v="dir"]')
        await (await fc.value).set_files(Q);await pg.wait_for_function("()=>!LG.busy&&LG.rep",timeout=120000);print(await pg.evaluate("()=>[LG.rep.n,LG.rep.add.join(', '),LG.rep.un.length,LG.rep.err,lgN(),lgEvN()]"))
        await pg.click('[data-v="t-ev"]');await pg.wait_for_timeout(400);await pg.screenshot(path=D+"evtab.png")
        d=await pg.evaluate(JS);open(D+sys.argv[2],"wb").write(base64.b64decode(d.split(",")[1]));print("errors",E);await b.close()
asyncio.run(main())
