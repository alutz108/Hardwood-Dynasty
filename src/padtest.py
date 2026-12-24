import asyncio
from playwright.async_api import async_playwright
FAKE="""()=>{window.__p={id:'DualSense Wireless Controller (STANDARD GAMEPAD Vendor: 054c Product: 0ce6)',index:0,connected:true,mapping:'standard',axes:[0,0,0,0],buttons:Array.from({length:18},()=>({pressed:false,value:0})),vibrationActuator:{playEffect:(t,o)=>{(window.__v=window.__v||[]).push(o.duration);return Promise.resolve()}}};navigator.getGamepads=()=>[window.__p];
window.conn=()=>{const e=new Event('gamepadconnected');e.gamepad=__p;dispatchEvent(e);};window.fr=n=>new Promise(r=>{const f=()=>n--<=0?r():requestAnimationFrame(f);f();});window.bt=async(i,n=2)=>{__p.buttons[i]={pressed:true,value:1};await fr(n);__p.buttons[i]={pressed:false,value:0};await fr(2);};}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);errs=[]
        pg=await b.new_page(viewport={"width":1366,"height":768});pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.on("console",lambda m:errs.append(m.text) if "controller" in m.text else None)
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600);await pg.evaluate(FAKE)
        ev=pg.evaluate
        await ev("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Duke'),'Andrew');UI.modal=null;UI.tab='home';render();conn();UI.show='off';PAD.p='orig';}")
        F="()=>GP.el?(GP.el.dataset.act+':'+(GP.el.dataset.v||'')+' '+GP.el.textContent.trim().slice(0,24)):null"
        await ev("()=>bt(13)");print("start",await ev(F))
        seq=[]
        for i in (13,13,15,15,13,13,14,12): await ev(f"()=>bt({i})");seq.append(await ev(F))
        print(seq);await pg.screenshot(path="pad_menu.png")
        await ev("()=>bt(5)");print("R1 tab",await ev("()=>UI.tab"));await ev("()=>bt(4)");print("L1 tab",await ev("()=>UI.tab"))
        await ev("()=>bt(9)");print("options menu",await ev("()=>!!UI.modal"),await ev(F));await ev("()=>bt(1)");print("circle closed",await ev("()=>!UI.modal"))
        await ev("()=>{gpHelp()}");await ev("()=>fr(3)");await pg.screenshot(path="pad_help.png");await ev("()=>bt(1)")
        # every tab reachable w/o error, scrolls to bottom
        print("scroll",await ev("async()=>{UI.tab='roster';render();await fr(2);for(let i=0;i<30;i++)await bt(13,1);return document.scrollingElement.scrollTop+' / '+(document.scrollingElement.scrollHeight-innerHeight)}"))
        await ev("()=>{arcSetup()}");await ev("()=>fr(3)");print("setup focus",await ev(F));await ev("()=>bt(0)");print("arcade by pad",await ev("()=>!!ARC"))
        await ev("()=>{const A=ARC;A.gl.sc=.5;A.g3=1;A.P.filter(q=>q.team).forEach(q=>{});ARC.intro=0;ARC.gl.hq=false;ARC.gl.cam=2;arcHalfSet(0);window.x0=A.P[A.ctrl].x;__p.axes[0]=-1;}");await ev("()=>fr(8)");print("move",await ev("()=>[x0.toFixed(1),ARC.P[ARC.ctrl].x.toFixed(1)].join('>')"));await ev("()=>{__p.axes[0]=0}");await ev("()=>fr(2)")
        await ev("()=>{arcHalfSet(0)}");print("shoot",await ev("async()=>{__p.buttons[2]={pressed:true,value:1};await new Promise(r=>setTimeout(r,420));await fr(1);const d=ARC.aDown;__p.buttons[2]={pressed:false,value:0};await fr(2);return d+' '+(ARC.ball.shot?ARC.ball.shot.kind:ARC.state)}"))
        await ev("()=>{arcHalfSet(0)}");print("pass",await ev("async()=>{await bt(0,1);return !!ARC.ball.pass||ARC.ball.h!==ARC.P[0]}"))
        await ev("()=>{arcHalfSet(0)}");print("screen",await ev("async()=>{await bt(4);return ARC.P.some(q=>q.scr)}"),"timeout",await ev("async()=>{await bt(8);return ARC.tos[0]}"),"turbo",await ev("async()=>{__p.buttons[7]={pressed:true,value:1};await fr(2);const t=ARC.keys.Shift;__p.buttons[7]={pressed:false,value:0};await fr(2);return t+'>'+ARC.keys.Shift}"))
        await ev("()=>{arcHalfSet(1)}");await ev("()=>fr(3)");print("flick",await ev("async()=>{ARC.gl.cam=0;arcHalfSet(0);await fr(4);ARC.turbo[0]=1;const q=ARC.P[ARC.ctrl];q.mcd=0;q.mvK='';__p.axes[2]=-1;await fr(3);__p.axes[2]=0;await fr(3);return 'hand '+q.mvH+' '+q.mvK}"));print("roll",await ev("async()=>{arcHalfSet(0);await fr(4);ARC.turbo[0]=1;const q=ARC.P[ARC.ctrl];q.mcd=0;q.mvK='';for(const a of [0,.8,1.7,2.6]){__p.axes[2]=Math.cos(a);__p.axes[3]=Math.sin(a);await fr(1);}__p.axes[2]=__p.axes[3]=0;await fr(3);return q.mvK}"));print("pump",await ev("async()=>{arcHalfSet(0);await fr(2);const q=ARC.P[ARC.ctrl];arcA(true);arcA(false);return q.pmp>0&&ARC.ball.h===q}"));
        print("bounce/lob",await ev("async()=>{arcHalfSet(0);await fr(2);await bt(1,1);const a=ARC.ball.pass&&ARC.ball.pass.k;arcHalfSet(0);await fr(2);arcPassK('l');return a+' '+(ARC.ball.pass&&ARC.ball.pass.k)}"));
        print("icon",await ev("async()=>{arcHalfSet(0);await fr(2);await bt(5,1);const on=GP.icon>performance.now(),t=arcMates()[2];GP.icon=performance.now()+9e4;g3Draw(0.001);await bt(2,1);return on+' '+(ARC.ball.pass?ARC.ball.pass.to===t:ARC.ball.h===t)}"));
        print("post",await ev("async()=>{arcHalfSet(0);const q=ARC.P[ARC.ctrl];q.x=mir(0,78);q.y=30;await fr(2);__p.buttons[6]={pressed:true,value:1};await fr(4);const r=q.post;__p.buttons[6]={pressed:false,value:0};await fr(3);return r+'>'+q.post}"));
        print("defense",await ev("async()=>{arcHalfSet(1);await fr(2);await bt(4,1);const d=ARC.dbl>0;__p.axes[2]=1;await fr(2);const h=ARC.hu;__p.axes[2]=0;await fr(2);await bt(1,1);const c=ARC.P[ARC.ctrl].chg>0||ARC.state;__p.buttons[6]={pressed:true,value:1};await fr(2);const l=ARC.l2;__p.buttons[6]={pressed:false,value:0};await fr(2);return [d,h,c,l,ARC.l2].join(' ')}"));
        print("follow up",await ev("async()=>{arcHalfSet(0);await fr(6);const q=ARC.P[ARC.ctrl],d0=Math.hypot(rimOf(0)-q.x,25-q.y);__p.axes[1]=-1;await fr(10);__p.axes[1]=0;return (d0-Math.hypot(rimOf(0)-q.x,25-q.y)).toFixed(1)}"));await ev("()=>fr(3)");await ev("()=>{arcHalfSet(1)}");await ev("()=>fr(3)");print("def hints",await ev("()=>document.querySelector('.arc-keys').textContent"));print("block jump",await ev("async()=>{await bt(3);return ARC.P[ARC.ctrl].z>0||ARC.aDown}"))
        await pg.screenshot(path="pad_game.png")
        await ev("()=>bt(9)");print("paused",await ev("()=>ARC.paused"));await pg.screenshot(path="pad_pause.png");await ev("()=>bt(9)");print("resumed",await ev("()=>!ARC.paused"))
        await ev("()=>{arcDunkT=1;gpBuzz(100,.5)}");print("rumble",await ev("()=>window.__v"))
        await ev("()=>{__p.connected=false}");await ev("()=>fr(3)");print("disconnect pauses",await ev("()=>ARC.paused+' '+GP.use"));await ev("()=>{__p.connected=true;conn()}");await ev("()=>bt(1)");await ev("()=>fr(3)");print("circle just resumes",await ev("()=>!ARC.paused&&!ARC.result"));await ev("()=>{arcPM(true,'quit');ARC.pm.i=2;arcPMDraw()}");await ev("()=>bt(0)");await ev("()=>fr(3)");print("quit screen",await ev("()=>!!document.querySelector('.arc-end')"),await ev(F));await ev("()=>bt(0)");await pg.wait_for_timeout(1200);print("saved",await ev("()=>rec(T(S.user))+' '+!ARC"))
        print("errs",errs);await b.close()
asyncio.run(main())
