# ckt.py FILE : a made-up picture with a painted checkerboard behind it comes out clear, one saved the old way fixes itself, and a solid badge is left alone. Then the 32 league tournament floors with made-up logos
import asyncio,sys
from playwright.async_api import async_playwright
D="/tmp/claude-0/s/262365429612/scratchpad/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1600,"height":1000});pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(800)
        print(await pg.evaluate("""async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(1,'A');const mk=async(W,H,bg,sh)=>{const c=lgCv(W,H),g=c.getContext('2d');if(bg==='chk'){for(let y=0;y<H;y+=12)for(let x=0;x<W;x+=12){g.fillStyle=(x/12+y/12)%2?'#efefef':'#fff';g.fillRect(x,y,12,12);}}else if(bg){g.fillStyle=bg;g.fillRect(0,0,W,H);}g.fillStyle='#14408c';if(sh==='oval'){g.beginPath();g.ellipse(W/2,H/2,W*.4,H*.36,0,0,7);g.fill();g.fillStyle='#fff';g.font='900 '+H*.3+'px Arial';g.textAlign='center';g.fillText('CUP',W/2,H*.6);}return lgPng(c);};
          const al=async u=>{const im=await lgImg(u),c=lgCv(im.naturalWidth,im.naturalHeight),x=c.getContext('2d');x.drawImage(im,0,0);const w=c.width,h=c.height;return [w,h,[[1,1],[w-2,1],[1,h-2],[w-2,h-2],[w>>1,h>>1]].map(([a,b])=>x.getImageData(a,b,1,1).data[3]).join()];},out={};
          await lgPut('ev:CBS Sports Classic',{blob:await mk(348,348,'chk','oval'),fn:'cbs.png'});out.checker=await al(LG.m['ev:CBS Sports Classic'].r);
          /* saved the old way */const raw=await mk(348,348,'chk','oval'),o={n:'ev:Maui Invitational',v:2,g:1,z:raw.size,f:'maui.png',b:raw,s:raw,r:raw};lgSet(o);await lgDb('readwrite',s=>s.put(o));await new Promise(r=>lgPre([{name:'Maui Invitational',ty:'ev',x:'Maui Invitational',l:['A','B']}],r));out.fixed=await al(LG.m['ev:Maui Invitational'].r);out.flag=LGM['ev:Maui Invitational'].a.lt;
          await lgPut('ev:NIT',{blob:await mk(400,160,'#111','oval'),fn:'nit.png'});out.solidDark=await al(LG.m['ev:NIT'].r);
          const S9=[[300,300],[420,260],[260,360],[500,200],[360,360]];let i=0;for(const c of confNames()){const [w,h]=S9[i++%5];await lgPut('ev:ct:'+c,{blob:await mk(w,h,'','oval'),fn:c+'_Conference.png'});}
          FG.g='c';const bad=[];let P0=lgPut2;for(const x of fgList()){const v=x.v();if(v.t)continue;let hit=null;lgPut2=function(c,t,X,Y,w,h,on){if(/^ev:ct:/.test(t.name)&&X>c.canvas.width*.4){const k=c.canvas.width/128;hit=[+(X/k-17).toFixed(2),+(Y/k-11).toFixed(2),+(w/k).toFixed(1),+(h/k).toFixed(1)];}return P0(c,t,X,Y,w,h,on);};await new Promise(r=>kitFonts(()=>lgPre([v.t,v.ev],r)));ctFloor(v,1024);if(!hit||hit[0]!==47||hit[1]!==25||hit[2]<12||hit[2]>32||hit[3]>21)bad.push([x.n,hit]);else(out.sz=out.sz||{})[hit.slice(2).join('x')]=1;}lgPut2=P0;out.bad=bad;return JSON.stringify(out);}"""));await b.close()
asyncio.run(main())
