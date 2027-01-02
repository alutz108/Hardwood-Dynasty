# altt.py FILE : the uniform picker with every choice, the computer's alternates, and two games in them
import asyncio,sys
from playwright.async_api import async_playwright
O="/tmp/claude-0/s/262365429612/scratchpad/";src=open('film.py').read();JS=src.split('JS="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":1280,"height":800});pg.on("pageerror",lambda e:print("PE",str(e.stack)[:400]))
        await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Creighton'),'Coach Lutz');UI.modal=null;SFX.on=false;const g=userGames().find(g=>g.h===S.user&&!g.n);g.a=S.teams.find(t=>t.name==='Dayton').id;S.day=g.d;UI.show='off';g.th='';render();arcSetup();}");await pg.wait_for_timeout(1200)
        print(await pg.evaluate("()=>[...document.querySelectorAll('.modal .ktc')].map(e=>e.textContent.trim())"))
        for v in ("y","x"):
            await pg.click(f'[data-act=arcset][data-k=kit][data-v={v}]');await pg.wait_for_timeout(300);print(v,await pg.evaluate("()=>{const g=nextUserGame(),K=kitPair(T(S.user),T(g.a),true,g);return [UI.kit,K.map(k=>k.t.name+' '+(k.nm||k.w)+' '+k.base)]}"))
        await pg.screenshot(path=O+"alt_menu.png")
        print("computer, 365 road games:",await pg.evaluate("()=>{UI.kit=null;UI.kit2=null;const u=T(S.user),c={},bad=[];S.teams.forEach(o=>{if(o.id===u.id)return;for(let i=0;i<4;i++){const [a,b]=kitPair(u,o,false,{id:9000+o.id*7+i,h:o.id,a:u.id,d:20,th:''});c[b.w]=(c[b.w]||0)+1;if(kitNear(a,b))bad.push(o.name+a.w+b.w);}});return [c,'clash',bad.length,bad.slice(0,8)];}"))
        await pg.set_viewport_size({"width":390,"height":844});await pg.evaluate("()=>arcSetup()");await pg.wait_for_timeout(900);await pg.screenshot(path=O+"alt_phone.png");await pg.close()
        for i,(h,a,kh,ka) in enumerate([("Dayton","Houston","x","x"),("Michigan State","Colorado State","y","y"),("San Diego State","Kansas","x","r")]):
            pg=await b.new_page(viewport={"width":1280,"height":720});pg.on("pageerror",lambda e:print("PE",str(e.stack)[:400]));await pg.add_init_script("{let sd=77;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};}");await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(400)
            await pg.evaluate("([a,b])=>{const k0=kitPick;window.kitPick=()=>[kitOf(ARC.u,a),kitOf(ARC.o,b)];}",[kh,ka]);await asyncio.wait_for(pg.evaluate(JS,[h,a,"0","41","1","",""]),90)
            await pg.evaluate("""()=>{ARC.gl.lap=false;window.h0=g3Hud;window.g9=window.g3Cam;window.CV=null;window.g3Cam=function(dt){if(!window.CV)return g9(dt);const g=ARC.gl,as=g.cv.width/g.cv.height,[E,L,f]=CV;g.eye=E;g.look=L;g.fov=f;g.as=as;g.nr=1.0;g.vp=g3Mul(g3Persp(f,as,1.0,520),g3Look(E,L));};go(170);window.g3Hud=()=>{const c=document.getElementById('arcC');c.getContext('2d').clearRect(0,0,c.width,c.height);};document.querySelectorAll('.tvb,#tvb,#tvE,.arc-call').forEach(e=>e.style.visibility='hidden');const q=ARC.P[ARC.ctrl],o=ARC.P.find(z=>z.team===1&&ARC.P[z.man]===q)||ARC.P[5];const mx=(q.rx+o.rx)/2,my=(q.ry+o.ry)/2;CV=[[mx-6,5.4,my+10.5],[mx+.6,3.6,my],.60];shoot9();shoot9();}""");await pg.screenshot(path=O+f"alt_g{i}.png",timeout=90000);print(h,a,"ok");await pg.close()
        await b.close()
asyncio.run(main())
