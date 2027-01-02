# kaud.py FILE : uniform audit. Every school, every uniform: what's missing, what looks the same as another one, numbers you can't read, color that isn't the school's
import asyncio,sys,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:300]));await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(600)
        r=await pg.evaluate("""()=>{TEAMDEF.forEach(realignTeam);const R={n:0,sets:{},noalt:[],same:[],read:[],homeNotLight:[],word:[],own:0,cnt:{}};TEAMDEF.forEach(t=>{const A=kAll(t),K=Object.fromEntries(A.map(w=>[w,kitOf(t,w)]));R.n++;if(KD[t.name])R.own++;R.cnt[A.length]=(R.cnt[A.length]||0)+1;if(!A.includes('x'))R.noalt.push(t.name);
          if(lxn(K.h.base)<.8)R.homeNotLight.push(t.name+' '+K.h.base);
          const m=A.filter(w=>!'wbpo'.includes(w));for(let i=0;i<m.length;i++)for(let j=i+1;j<m.length;j++){const a=K[m[i]],b=K[m[j]];if(cdst(a.base,b.base)<.12&&a.word===b.word&&a.f===b.f&&a.pt===b.pt&&cdst(a.num,b.num)<.15)R.same.push(t.name+' '+m[i]+'='+m[j]+' '+a.base+' '+a.word);}
          if(K.x&&cdst(K.x.base,K.a.base)<.14)R.same.push(t.name+' x color = away '+K.x.base);if(K.y&&K.x&&cdst(K.x.base,K.y.base)<.14&&K.x.pt===K.y.pt&&K.x.f===K.y.f)R.same.push(t.name+' y color = x');
          A.forEach(w=>{const k=K[w],L=h=>{const c=g3Hex(h).map(v=>v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4));return .2126*c[0]+.7152*c[1]+.0722*c[2];},cr=(a,b)=>{const x=L(a),y=L(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);},v=cr(k.num,k.base);if(/_/.test(k.word))R.word.push(t.name+w+k.word);if('haxyc'.includes(w)&&v<2.3&&!(k.ol&&cr(k.ol,k.base)>3))R.read.push(t.name+' '+w+' '+k.num+' on '+k.base+' '+v.toFixed(1));if(!k.word||/undefined/.test(k.word))R.word.push(t.name+w);});});return R;}""")
        for k,v in r.items():
            if isinstance(v,list):print(k,len(v),v if len(v)<70 else v[:70])
            else:print(k,v)
        await b.close()
asyncio.run(main())
