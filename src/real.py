# his exact file names and file types with made-up pictures, start to finish
import asyncio,sys,time,os,json
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
D="/tmp/claude-0/s/262365429612/scratchpad/";Q=D+"real%d"%int(time.time());os.makedirs(Q);N=json.load(open(D+"mynames2.json"))
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",70)
for i,n in enumerate(N):
    e=n.rsplit(".",1)[1].lower();im=Image.new("RGBA",(400,300),(255,255,255,255 if e in("jpeg","jpg") else 0));d=ImageDraw.Draw(im);c=(40+i*37%200,30+i*91%160,60+i*53%190,255);d.ellipse((40,20,360,280),fill=c);d.text((200,150),n.replace("-","_").split("_")[0][:6].upper(),font=F,fill="white",anchor="mm")
    try:im.convert("RGB").save(f"{Q}/{n}",quality=80) if e in("jpeg","jpg") else im.save(f"{Q}/{n}")
    except Exception as x:print("skip",n,x)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1280,"height":900});E=[];pg.on("pageerror",lambda e:E.append(str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(21,'A');UI.modal=null;SFX.on=false;render();lgShow();}");t=time.time()
        async with pg.expect_file_chooser() as fc:await pg.click('[data-act="lg"][data-v="dir"]')
        await (await fc.value).set_files(Q);await pg.wait_for_timeout(300);await pg.wait_for_function("()=>!LG.busy&&LG.rep",timeout=400000);print("seconds",round(time.time()-t))
        print(await pg.evaluate("()=>[(document.querySelector('.lg-r')||{}).innerText,lgN(),lgEvN(),LG.rep.un.length,LG.rep.err]"));await pg.screenshot(path=D+"r0.png")
        # every league: on the home floor and at its tournament
        print(await pg.evaluate("""async()=>{const o=[];for(const c of confNames()){const v=flEv('c:'+c);if(lgEvK(v)!=='ev:cf:'+c)o.push(c);}return ['leagues whose tournament misses it',o];}"""))
        await pg.evaluate("""async()=>{document.body.innerHTML='<div id="o" style="display:grid;grid-template-columns:1fr 1fr;gap:6px;background:#222"></div>';const g=n=>TEAMDEF.find(t=>t.name===n),T=n=>S.teams.find(t=>t.name===n);for(const v of [{t:T('Tennessee')},{t:null,ev:flEv('c:SEC')},{t:T('San Diego State')},{t:null,ev:flEv('c:Big West')}]){v.nm=v.nm||'';await new Promise(r=>kitFonts(()=>lgPre([v.t,v.ev],r)));const f=ctFloor(v,1024);f.style.width='100%';document.getElementById('o').append(f);}}""");await pg.wait_for_timeout(300);await pg.screenshot(path=D+"r1.png");print("errors",E);await b.close()
asyncio.run(main())
