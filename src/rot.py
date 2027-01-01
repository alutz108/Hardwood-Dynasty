# the rotation: new dynasties, one already going, and the same answer after a save
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();E=[];pg.on("pageerror",lambda e:E.append(str(e)[:200]));await pg.goto("file:///home/claude/fo/dev_fo.html");await pg.wait_for_timeout(400)
        print(await pg.evaluate("""()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);const o=[],bad=[];for(let i=0;i<400;i++){newGame(21,'A');S.ffr={y:2027,s:1+Math.floor(Math.random()*2e9)};const L=ffNext(40).map(x=>x[1]);if(L[0]!=='fdet')bad.push('first '+L[0]);for(let a=0;a<30;a+=10)if(new Set(L.slice(a,a+10)).size!==10)bad.push('ten');L.forEach((k,j)=>{for(let z=1;z<4;z++)if(L[j+z]===k)bad.push('soon '+z);});for(let Y=2027;Y<2045;Y++){const s=ncSites(Y),c=[s.f,...s.r].map(k=>NV[k][1]);if(new Set(c).size!==5)bad.push('same city '+Y+c.join('/'));}}
         newGame(21,'A');S.ffr=undefined;S.year=2029;o.push('going: '+ffNext(4).map(x=>x.join(' '))+' starts '+S.ffr.y);const a=JSON.stringify(ffNext(8)),z=unpackSave(JSON.parse(JSON.stringify(packSave(S))));S=z;ncSites.m={};ncSites.sg='';o.push(['same after save',JSON.stringify(ffNext(8))===a]);return JSON.stringify([bad.length,[...new Set(bad)].slice(0,8),o]);}"""),E);await b.close()
asyncio.run(main())
