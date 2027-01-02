# rlt.py FILE : the game on a stand-in GitHub page with a folder of made-up pictures. Nothing real is used or fetched
import asyncio,sys,glob,os,hashlib,json,time,io,zipfile
from playwright.async_api import async_playwright
D="/tmp/claude-0/s/262365429612/scratchpad/";Q=sorted(glob.glob(D+"real1*"))[-1];HTML=open("/home/claude/fo/"+sys.argv[1],"rb").read();P4=open("/home/claude/hardwood-dynasty/players4.js","rb").read() if os.path.exists("/home/claude/hardwood-dynasty/players4.js") else b""
H="https://someone.github.io/Hardwood-Dynasty/"
FS={f:open(Q+"/"+f,"rb").read() for f in sorted(os.listdir(Q)) if os.path.isfile(Q+"/"+f)};EXTRA={}
st={"get":[],"raw":[],"api":0,"late":set(),"down":False,"dir":"Logos"}
sha=lambda b:hashlib.sha1(b).hexdigest()
def tree(root):
    o=[{"path":"index.html","type":"blob","sha":"a1","size":9},{"path":"icon-192.png","type":"blob","sha":"a2","size":9},{"path":"src","type":"tree","sha":"s"}]
    if FS and st["dir"]:o.append({"path":st["dir"],"type":"tree","sha":"T"+sha("".join(sorted(f+sha(b) for f,b in FS.items())).encode())})
    o+=[{"path":f,"type":"blob","sha":sha(b),"size":len(b)} for f,b in EXTRA.items()];return o
async def route(rt):
    u=rt.request.url;from urllib.parse import unquote;v=unquote(u.split("?")[0])
    if v.startswith("https://api.github.com/"):
        st["api"]+=1
        if st["down"]:return await rt.fulfill(status=403,body="{}",headers={"access-control-allow-origin":"*"})
        T=tree(0) if v.endswith("/HEAD") else [{"path":f,"type":"blob","sha":sha(b),"size":len(b)} for f,b in FS.items()]
        return await rt.fulfill(status=200,body=json.dumps({"tree":T}),headers={"access-control-allow-origin":"*","content-type":"application/json"})
    if v.startswith("https://raw.githubusercontent.com/"):
        f=v.split("/HEAD/")[1];st["raw"].append(f);b=FS.get(f.split("/")[-1]) or EXTRA.get(f);return await rt.fulfill(status=200 if b else 404,body=b or b"",headers={"access-control-allow-origin":"*"})
    if v.startswith(H):
        p=v[len(H):]
        if p in("","index.html"):return await rt.fulfill(status=200,body=HTML,content_type="text/html; charset=utf-8")
        if p=="players4.js":return await rt.fulfill(status=200,body=P4,content_type="text/javascript")
        b=None
        if "/" in p and p.split("/")[0]==st["dir"]:b=FS.get(p.split("/",1)[1])
        elif p in EXTRA:b=EXTRA[p]
        if b and p.split("/")[-1] not in st["late"]:st["get"].append(p);return await rt.fulfill(status=200,body=b,content_type="image/png")
        return await rt.fulfill(status=404,body="no")
    await rt.abort()
NEW="()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'A');UI.modal=null;SFX.on=false;UI.tab='home';render();}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        async def fresh():
            cx=await b.new_context(viewport={"width":1440,"height":900});await cx.route("**/*",route);pg=await cx.new_page();pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]));return cx,pg
        async def go(pg,new=True,wait=True):
            st["get"]=[];st["raw"]=[];st["api"]=0;t=time.time();await pg.goto(H)
            if new:await pg.evaluate(NEW)
            if wait:await pg.wait_for_function("()=>RL9.st&&RL9.st!=='look'&&!RL9.run&&!LG.busy",timeout=300000)
            return round(time.time()-t,1)
        S="()=>({st:RL9.st,schools:lgN(),events:lgEvN(),err:(LG.rep&&LG.rep.err||[]).length,un:(LG.rep&&LG.rep.un||[]).length,modal:!!UI.modal,pill:!!document.getElementById('rlp')})"
        cx,pg=await fresh();await go(pg,wait=False);await pg.wait_for_function("()=>lgN()>=6",timeout=60000);print("first in:",await pg.evaluate("()=>Object.keys(LG.m).slice(0,22)"));await pg.wait_for_timeout(1500);await pg.screenshot(path=D+"rl_load.png")
        # start a game halfway through: nothing may load until it's over
        await pg.evaluate("()=>{UI.show='off';arcOpen({h:S.user,a:(S.user+5)%365,d:0},{mins:8});}");await pg.wait_for_timeout(2500);a=await pg.evaluate("()=>Object.keys(LG.m).length");await pg.wait_for_timeout(5000);print("during a game:",a,"->",await pg.evaluate("()=>[Object.keys(LG.m).length,!!ARC,RL9.run]"));await pg.evaluate("()=>arcClose()")
        await pg.wait_for_function("()=>!RL9.run&&!LG.busy",timeout=300000);print("new computer:",len(FS),"files,",await pg.evaluate(S),"downloads",len(st["get"]),"raw",len(st["raw"]),"api",st["api"])
        await pg.evaluate("()=>{UI.modal=null;cxGo('home')}");await pg.wait_for_timeout(800);await pg.screenshot(path=D+"rl_home.png");await pg.evaluate("()=>lgShow()");await pg.wait_for_timeout(400);await pg.screenshot(path=D+"rl_scr.png")
        print("same computer again:",await go(pg),"s",await pg.evaluate(S),"downloads",len(st["get"]),"api",st["api"])
        k=next(f for f in FS if "duke" in f.lower());m=next(f for f in FS if "gonzaga" in f.lower());FS[k]=FS[m];gone=next(f for f in FS if "vermont" in f.lower());del FS[gone];st["late"]={k}
        print("one changed, one taken out:",await go(pg),"s",await pg.evaluate(S),"downloads",st["get"],"raw",st["raw"],"Vermont",await pg.evaluate("()=>!!LG.m.Vermont"),"Duke size right",await pg.evaluate("()=>LG.m.Duke.z")==len(FS[k]))
        await pg.evaluate("()=>lsSet('hdLgK','')");print("logos already loaded by hand:",await go(pg),"s downloads",len(st["get"]),"api",st["api"])
        st["down"]=True;await pg.evaluate("()=>lsSet('hdLgK','')");print("GitHub says no:",await go(pg),"s",await pg.evaluate(S));st["down"]=False
        await pg.evaluate("()=>{lgShow();}");await pg.click('[data-v=ask]');await pg.click('[data-v=wipe]');await pg.wait_for_timeout(500);await go(pg,wait=False);await pg.wait_for_timeout(3000);print("removed all, opened again:",await pg.evaluate(S));await cx.close()
        # a zip by itself
        z=io.BytesIO();Z=zipfile.ZipFile(z,"w",zipfile.ZIP_DEFLATED);[Z.writestr("Logos/"+f,b2) for f,b2 in FS.items()];Z.close();keep=dict(FS);FS.clear();EXTRA["Logos.zip"]=z.getvalue()
        cx,pg=await fresh();print("zip at the top:",await go(pg),"s",await pg.evaluate(S),"downloads",st["get"]);print("zip again:",await go(pg),"s",await pg.evaluate(S),"downloads",st["get"]);await cx.close();EXTRA.clear()
        # nothing there
        cx,pg=await fresh();print("no folder:",await go(pg),"s",await pg.evaluate(S));await cx.close()
        # opened from a file: quiet
        pg=await b.new_page();await pg.goto("file:///home/claude/fo/"+sys.argv[1]);await pg.wait_for_timeout(3000);print("not on GitHub:",await pg.evaluate("()=>[RL9.st,rlRepo()]"));await b.close()
asyncio.run(main())
