import asyncio,sys
from playwright.async_api import async_playwright
C={"r64":("Duke","NCAA East",0,0),"s16":("Kansas","NCAA Midwest",3,2),"ff":("Michigan State","NCAA Final Four",None,4),"big":("Purdue","Big Ten Tournament",None,None),"maui":("Arizona","Maui Invitational",None,None),"atl":("Villanova","Battle 4 Atlantis",None,None)}
TV={"r64":"auto","s16":"auto","ff":"auto","big":"auto","maui":"auto","atl":"hw"}
async def one(b,k,W=1280,H=720):
    team,ev,reg,rd=C[k];pg=await b.new_page(viewport={"width":W,"height":H});pg.on("pageerror",lambda e:print(k,"ERR",str(e)[:300]))
    await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
    print(k,await pg.evaluate("""([n,ev,reg,rd])=>{PROFILE={id:'p',name:'Andrew'};TEAMDEF.forEach(realignTeam);const f=n=>TEAMDEF.findIndex(t=>t.name===n);newGame(f(n),'Andrew');UI.modal=null;const g=userGames().find(g=>!g.done);g.n=1;g.ev=ev;if(/Big Ten/.test(ev)){g.h=S.user;g.a=S.teams.find(t=>t.name==='Maryland').id;S.ct['Big Ten']={e:Array(16),start:32,rounds:4,cur:null,hist:[]};g.d0=g.d;}if(reg!==null)g.reg=reg;if(rd!==null)g.rd=rd;UI.show=window.SH||'off';UI.tv9='auto';arcSetup();return [gameVenue(g).nm,evTitle(g),tvAuto(g)].join(' | ');}""",list(C[k])))
    await pg.evaluate("(v)=>{UI.tv9=v}",TV[k]);
    if k=='r64': await pg.screenshot(path="tvo/tysetup.png")
    await pg.evaluate("()=>document.querySelector('[data-act=arcgo]').click()");await pg.wait_for_timeout(14000)
    await pg.evaluate("()=>{const A=ARC;if(A.gl){A.gl.in3=0;A.gl.intro=0;}}")
    await pg.evaluate("()=>{const A=ARC;if(A.gl){A.gl.it=9;}}");await pg.keyboard.press('j');await pg.wait_for_timeout(9000);await pg.screenshot(path=f"tvo/ty_{k}.png");await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        for k in (sys.argv[1:] or C): await one(b,k)
        await b.close()
asyncio.run(main())
