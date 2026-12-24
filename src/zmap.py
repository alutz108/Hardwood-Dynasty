import asyncio,json,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]);pg=await b.new_page(viewport={"width":600,"height":340});pg.on("pageerror",lambda e:print("ERR",str(e)[:300]));await pg.goto("file:///home/claude/fo/index_fo.html");await pg.wait_for_timeout(500)
        d=await pg.evaluate("""async()=>{UI.show='off';PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(5,'A');UI.modal=null;render();window.arcLoop=()=>{};arcOpen(nextUserGame(),{mins:4});await new Promise(r=>setTimeout(r,1200));const A=ARC;A.intro=0;A.showW=0;SFX.on=false;window.arcCoach=()=>{};window.arcCpuOffense=()=>{};window.arcFoul=()=>{};window.arcTurnover=()=>{};window.arcLoose=()=>{};const O={};
        const B={top:[65,25],wing:[70,42],corner:[87,46.5],high:[75,25]};for(const k of['z23','z32','z131','box1']){O[k]={};for(const s in B){A.d[0].set=k;arcHalfSet(1);A.d[0].set=k;A.crossed=true;A.brk=0;A.fb=null;A.plT=99;A.ctrl=0;A.zn=null;A.zo=null;const h=s==='high'?(A.poN=(A.poN||0)+1,arcZOff(1).hp):A.P[s==='corner'?7:5+(s==='wing'?1:0)];A.P.forEach(q=>{q.r.thr=q.team&&q.i<3?74:q.r.thr;});A.ball.pass=null;for(let i=0;i<220;i++){A.ball.h=h;A.off=1;A.state='live';A.ball.shot=null;A.ball.free=false;A.shot=20;A.tf=[0,0];h.x=mir(1,B[s][0]);h.y=B[s][1];h.vx=h.vy=0;h.post=false;h.ps9=0;A.cpuShoot=0;arcStep(1/60);}
        O[k][s]=A.P.map(q=>[q.team,q.i,mir(1,q.x),q.y,q===h,!!(A.zn&&A.zn[0]&&(A.zn[0].chase===q||A.zn[0].star===q))]);}}return O;}""");await b.close()
    S=9;W=50*S;H=36*S;F=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",n);im=Image.new("RGB",(4*(W+24)+150,4*(H+24)+60),"#0d1424");g=ImageDraw.Draw(im)
    for c,s in enumerate(["Ball up top","Ball on the wing","Ball in the corner","Ball at the foul line"]): g.text((150+c*(W+24)+W/2,28),s,font=F(24),fill="#fff",anchor="mm")
    for r,(k,n) in enumerate([("z23","2-3"),("z32","3-2"),("z131","1-3-1"),("box1","Box\nand\none")]):
        g.multiline_text((74,60+r*(H+24)+H/2),n,font=F(30),fill="#ffbd1a",anchor="mm",align="center")
        for c,s in enumerate(["top","wing","corner","high"]):
            X=150+c*(W+24);Y=60+r*(H+24);P=lambda x,y:(X+y*S,Y+(94-x)*S);g.rectangle([X,Y,X+W,Y+H],fill="#c99a62");g.rectangle([*P(94,19),*P(75,31)],fill="#b9813f",outline="#fff",width=2);q=P(75,25);g.arc([q[0]-6*S,q[1]-6*S,q[0]+6*S,q[1]+6*S],0,360,fill="#fff",width=2);q=P(88.75,25);R=22.1*S;g.arc([q[0]-R,q[1]-R,q[0]+R,q[1]+R],12,168,fill="#fff",width=3)
            for y in(3.35,46.65): g.line([*P(94,y),*P(84,y)],fill="#fff",width=3)
            g.ellipse([q[0]-7,q[1]-7,q[0]+7,q[1]+7],outline="#d9480f",width=3)
            for t,i,x,y,ball,sp in d[k][s]:
                q=P(x,y);z=15;col="#1f5fd0" if t==0 else "#fff";g.ellipse([q[0]-z,q[1]-z,q[0]+z,q[1]+z],fill=col,outline="#ffbd1a" if sp else "#111",width=4 if sp else 2);g.text(q,str(i+1),font=F(17),fill="#fff" if t==0 else "#111",anchor="mm")
                if ball:g.ellipse([q[0]+9,q[1]+6,q[0]+25,q[1]+22],fill="#e8590c",outline="#111",width=2)
    im.save("zmap.png")
asyncio.run(main())
