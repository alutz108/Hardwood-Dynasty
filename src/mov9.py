# python3 mov9.py FILE OUT.png : each motion, drawn from above. Dots every half second
import asyncio,sys,json
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
F,OUT=sys.argv[1:3]
JS="""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Purdue'),'A');UI.modal=null;render();UI.show='off';window.arcLoop=()=>{};SFX.on=false;UI.oauto='off';arcOpen(nextUserGame(),{mins:10});await new Promise(r=>setTimeout(r,500));const A=ARC;A.intro=0;window.g3Cam=()=>{};let vt=performance.now();performance.now=()=>vt;const out={};
const step=()=>{vt+=1000/60;arcStep(1/60);g3Dunk(1/60);g3Anim(1/60);A.gl.t+=1/60;A.gl.dt=1/60;};
for(const k of['mo1','mo2','mo3','mo4','mo5']){arcHalfSet(0);A.joy={x:0,y:0,on:false};for(let i=0;i<200;i++){A.shot=28;step();}const h=A.ball.h;if(!h||h.team){out[k]=null;continue;}
 for(let n=0;n<400;n++){moRun(0);if(A.pl&&A.pl.k===k)break;}const Q=A.P.map(()=>[]),lab=A.P.map(q=>{const p=A.pl;for(const c in p.R)if(p.R[c]===q)return c;return 'x';}),op=[];let pv=0;for(let i=0;i<60*7;i++){A.shot=25;A.P.forEach((q,j)=>{if(i%6===0)Q[j].push([+q.x.toFixed(1),+q.y.toFixed(1)]);});if(i%6===0){const b=A.P.filter(q=>q.team===0&&q!==A.ball.h).map(q=>[lab[A.P.indexOf(q)],arcRead(h,q)]).sort((a,b)=>b[1].v-a[1].v)[0];if(A.ball.h===h&&b)op.push([b[0],+b[1].v.toFixed(2),+b[1].con.toFixed(1)]);}step();if(A.state!=='live'||A.off!==0)break;}
 const best=op.slice().sort((a,b)=>b[1]-a[1])[0];out[k]={Q,lab,b:A.P.indexOf(h),best,t:Q[0].length/10};}
return JSON.stringify(out);}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=await b.new_page(viewport={"width":320,"height":200});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        await pg.add_init_script("{let s=77;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647;}}")
        await pg.goto("file:///home/claude/fo/"+F);await pg.wait_for_timeout(500);o=json.loads(await pg.evaluate(JS));await b.close()
    K=11;W,H=47*K,50*K;S=Image.new("RGB",(W*3+20,(H+24)*2),(20,22,28))
    for n,(k,v) in enumerate(o.items()):
        im=Image.new("RGB",(W,H+24),(214,180,130));d=ImageDraw.Draw(im)
        if v is None: print(k,"no ball");continue
        rt=v["Q"][v["b"]][0][0]>47
        px=lambda x,y:((x-47 if rt else 47-x)*K,24+y*K)
        a=px(94 if rt else 0,19);c=px(75 if rt else 19,31);d.rectangle([min(a[0],c[0]),a[1],max(a[0],c[0]),c[1]],outline=(255,255,255),width=2)
        cx,cy=px(88.75 if rt else 5.25,25);r=22.15*K;d.arc([cx-r,cy-r,cx+r,cy+r],100,260,fill=(255,255,255),width=2);d.ellipse([cx-6,cy-6,cx+6,cy+6],outline=(230,80,20),width=3)
        COL={"h":(20,20,20),"e":(200,30,30),"d":(30,90,200),"c":(20,140,60),"a":(150,40,160),"x":(120,120,120)}
        for j,q in enumerate(v["Q"]):
            P=[px(*z) for z in q];l=v["lab"][j]
            if l=="x":
                d.ellipse([P[-1][0]-4,P[-1][1]-4,P[-1][0]+4,P[-1][1]+4],outline=(120,100,80),width=2);continue
            d.line(P,fill=COL[l],width=3)
            for i in range(0,len(P),5):d.ellipse([P[i][0]-3,P[i][1]-3,P[i][0]+3,P[i][1]+3],fill=COL[l])
            d.ellipse([P[0][0]-7,P[0][1]-7,P[0][0]+7,P[0][1]+7],outline=COL[l],width=3);d.text((P[-1][0]+6,P[-1][1]-6),l.upper(),fill=COL[l])
        d.text((6,6),f"{k}  best look: {v['best']}  {v['t']}s",fill=(0,0,0));S.paste(im,((n%3)*(W+10),(n//3)*(H+24)));print(k,v["best"],v["t"])
    S.save(OUT)
asyncio.run(main())
