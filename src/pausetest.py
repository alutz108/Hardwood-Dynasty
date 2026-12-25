import asyncio,re
from playwright.async_api import async_playwright
FAKE=re.search(r'FAKE="""(.*?)"""',open("padtest.py").read(),re.S).group(1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);errs=[]
        pg=await b.new_page(viewport={"width":1120,"height":630});pg.on("pageerror",lambda e:errs.append(str(e.stack)[:300]))
        await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(600);await pg.evaluate(FAKE);ev=pg.evaluate
        await ev("()=>{UI.show='off';PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Duke'),'Andrew');UI.modal=null;render();conn();arcSetup();}");await pg.wait_for_timeout(300);await pg.set_viewport_size({"width":1120,"height":1500});await pg.screenshot(path="pmv/setup.png");await pg.set_viewport_size({"width":1120,"height":630})
        await ev("()=>{UI.modal=null;render();arcOpen(nextUserGame(),{mins:4});}");await pg.wait_for_timeout(5500)
        await ev("()=>{const A=ARC;A.gl.sc=.7;A.intro=0;A.showW=0;A.gl.cam=2;arcHalfSet(0)}");await ev("()=>fr(6)")
        P="()=>ARC?[ARC.paused,ARC.pm&&ARC.pm.pg+ARC.pm.i,!!ARC.dm,!!ARC.pmR,!!ARC.result].join(' '):'closed'"
        async def b_(*k):
            for i in k: await ev(f"()=>bt({i})")
        async def show(n): print(n,"|",await ev(P))
        await b_(9);await show("options");await pg.screenshot(path="pmv/1.png")
        await b_(1);await show("circle resumes");await b_(9,9);await show("options twice")
        for k in range(4):
            await b_(9,1)
        await show("circle x4, still playing")
        await b_(9,13,0);await show("subs");await b_(1);await show("circle back to pause");await b_(13,13,0);await show("coaching");await pg.screenshot(path="pmv/2.png")
        await b_(0);await show("defense");await pg.screenshot(path="pmv/3.png");await b_(0);await show("back");await b_(13,0);await show("playbook");await pg.screenshot(path="pmv/4.png");await b_(9);await show("options in playbook");await b_(9);await show("options again")
        await ev("()=>{if(ARC.paused)arcPM(false);arcHalfSet(0);}");await ev("()=>fr(3)");await b_(9,13,13,13,0,13,13,13,13);print("timeout row",await ev("()=>JSON.stringify([ARC.pm,arcPMRows('coach')[4].off])"));await b_(0);await show("after timeout");print("tos",await ev("()=>ARC.tos[0]"));await b_(1);await show("closed draw-up")
        await ev("()=>{ARC.dm&&arcDMenu(false);arcHalfSet(0)}");await b_(9);await ev("()=>{ARC.pm={pg:'main',i:4};arcPMDraw()}");c0=await ev("()=>ARC.gl.cam");await b_(15,15);print("cam",c0,await ev("()=>ARC.gl.cam"));await b_(14);print("cam back one",await ev("()=>ARC.gl.cam"));await b_(13,14);print("speed",await ev("()=>UI.gsp"));await b_(15);print("speed",await ev("()=>UI.gsp"))
        await b_(13,0);await pg.screenshot(path="pmv/5.png");await b_(1,13,0);await pg.screenshot(path="pmv/6.png");await b_(1,13,0);await show("quit page");await pg.screenshot(path="pmv/7.png");await b_(1);await show("circle on quit page");await b_(1);await show("circle again")
        print("keyboard");await pg.keyboard.press("Escape");await show("esc");await pg.keyboard.press("ArrowDown");await pg.keyboard.press("Enter");await show("enter subs");await pg.keyboard.press("Escape");await show("esc");await pg.keyboard.press("p");await show("p");await pg.mouse.move(300,300);await pg.mouse.move(400,200);await pg.wait_for_timeout(300);await ev("()=>document.getElementById('arcQuit').click()");await show("quit btn");await pg.click('.pm-r[data-i="0"]');await show("keep playing")
        await ev("()=>arcPM(true,'quit')");await pg.click('.pm-r[data-i="1"]');await show("leave");print("game still there",await ev("()=>!!nextUserGame()+' '+rec(T(S.user))"))
        # stretch
        print(await ev("""()=>{const out=[];for(const m of[2,4,6,8,10])for(const [a,b] of [[1,.7],[.6,1.3],[1.6,.9]]){arcOpen(nextUserGame(),{mins:m});const A=ARC;cancelAnimationFrame(A.raf);const n=Math.round(m*3.4);A.pzN=[n,n];let mx=0,av=[0,0],bad=0,dif=0,rb=0,ln='',fgp=0,as=0;for(let k=0;k<30;k++){A.fg9=null;A.ros.forEach((L,s)=>L.forEach((e,i)=>{e.sec=i<5?m*95:i<8?m*30:0;e.pts=0;e.pf=i<5?1:0;const x=e.bx={fga:0,fgm:0,tpa:0,tpm:0,reb:0,ast:0,stl:0,blk:0,to:0};e._=1;}));A.score=[0,0];A.tov=[n*.18,n*.18];A.tot=[{p:8,m:0,t:0},{p:8,m:0,t:0}];[a,b].forEach((q,s)=>{for(let j=0;j<n;j++){const L=A.ros[s],e=L[Math.floor(Math.pow(Math.random(),1.5)*8)],x=e.bx;x.fga++;const t=Math.random()<.3;if(t)x.tpa++;if(Math.random()<q*.48){x.fgm++;if(t)x.tpm++;const v=t?3:2;e.pts+=v;A.score[s]+=v;if(Math.random()<.5)L[(j%5)].bx.ast++;}else if(Math.random()<.7)A.ros[1-s][j%5].bx.reb++;}});if(A.score[0]===A.score[1]){A.score[0]+=2;A.ros[0][0].pts+=2;A.ros[0][0].bx.fgm++;A.ros[0][0].bx.fga++;}const w=A.score[0]>A.score[1],S0=A.score.join('-');arcSnapSet(arcStretch(arcSnap()));arcTos();const Z=arcBoxFin();[0,1].forEach(s=>{av[s]+=A.score[s]/30;const L=Z[[A.u,A.o][s].id],su=k=>L.reduce((a,l)=>a+l[k],0);if(su('pts')!==A.score[s]||L.some(l=>l.fgm>l.fga||l.tpm>l.tpa||l.ftm>l.fta||l.tpm>l.fgm||l.pts!==2*(l.fgm-l.tpm)+3*l.tpm+l.ftm||Object.values(l).some(v=>!Number.isFinite(v)||v<0)))bad++;mx+=Math.max(...L.map(l=>l.pts))/60;rb+=su('reb')/60;fgp+=su('fgm')/su('fga')/60;as+=su('ast')/60;});if((A.score[0]>A.score[1])!==w)bad+=100;ln=S0+' to '+A.score.join('-');}out.push(m+' min: avg '+av.map(Math.round).join('-')+' top scorer '+mx.toFixed(0)+' reb '+rb.toFixed(0)+' ast '+as.toFixed(0)+' fg '+(fgp*100).toFixed(0)+' bad '+bad+' e.g. '+ln);arcClose();}return out.join(String.fromCharCode(10));}"""))
        # end screen and season
        await ev("()=>{arcOpen(nextUserGame(),{mins:4})}");await pg.wait_for_timeout(2500);await ev("()=>{const A=ARC;A.intro=0;A.showW=0;A.pzN=[15,15];A.ros.forEach((L,s)=>L.slice(0,7).forEach((e,i)=>{e.sec=i<5?380:50;const n=s?1+i%2:2;if(i<5){e.pts=n*2;e.bx={fga:4,fgm:n,tpa:0,tpm:0,reb:i,ast:1,stl:0,blk:0,to:0};A.score[s]+=n*2;}}));A.per=2;A.clock=0;arcEndScreen(false)}");await pg.wait_for_timeout(300);await pg.screenshot(path="pmv/8.png")
        T="()=>document.querySelector('.arc-end').innerText.replace(/\\n+/g,' / ').slice(0,260)"
        print(await ev(T));await pg.click("#arcFG");print(await ev(T));await pg.click("#arcFG");s=await ev("()=>ARC.score.join('-')");await pg.click("#arcSave");await pg.wait_for_timeout(1200);print("saved",s,await ev("()=>rec(T(S.user))+' '+T(S.user).roster.filter(p=>p.s.g).map(p=>p.ln+' '+p.s.pts+'p/'+p.s.min+'m/'+(p.s.to||0)+'to').join(', ')"))
        print("errs",errs);await b.close()
asyncio.run(main())
