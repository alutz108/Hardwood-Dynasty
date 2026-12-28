import asyncio
from playwright.async_api import async_playwright
from PIL import Image
O="/tmp/claude-0/s/262365429612/scratchpad"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1000,"height":860});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(400);I=[]
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(5,'A');UI.modal=null;render();}")
        for js in ("UI.gpT='lay';UI.gpD='off'","UI.gpT='lay';UI.gpD='def'","UI.gpT='map'","UI.gpT='feel'"):
            await pg.evaluate("()=>{%s;gpHelp()}"%js);await pg.wait_for_timeout(200);await pg.screenshot(path=O+"/t.png");I.append(Image.open(O+"/t.png").convert("RGB"))
        await pg.click('[data-act=gpdp][data-v=b]');print(await pg.evaluate("()=>[PAD.dp,localStorage.hdPad,gpAct('cam'),gpAct('menu')]"));await pg.click('[data-act=gpdp][data-v=q]');print(await pg.evaluate("()=>[PAD.dp,gpAct('cam'),gpAct('menu'),gpAct('dbl')]"))
        await pg.evaluate("()=>{localStorage.hdPad=JSON.stringify({p:'my',b:Object.assign({},PAD_PRE.ncaa[2],{pass:12,cam:0,sw:12})})}");await pg.reload();await pg.wait_for_timeout(400);print("my layout with pass on the D-pad",await pg.evaluate("()=>[PAD.p,PAD.dp]"))
        S=Image.new("RGB",(2000,1720));[S.paste(im,(1000*(j%2),860*(j//2))) for j,im in enumerate(I)];S.save(O+"/dph.jpg",quality=85);await b.close()
asyncio.run(main())
