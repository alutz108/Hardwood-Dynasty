# updt.py : a real web server with the same ten-minute cache GitHub Pages uses. Install one version, save a dynasty, put up the next version, and update from the button
import asyncio,http.server,threading,os,shutil,json,re,time,functools
from playwright.async_api import async_playwright
SRC="/home/claude/hardwood-dynasty/";D="/tmp/claude-0/s/262365429612/scratchpad/updsite%d/"%int(time.time());os.makedirs(D)
for f in ["players4.js","manifest.webmanifest","icon-192.png","icon-512.png","apple-touch-icon.png","sw.js","studio.js","firebase-config.js"]:shutil.copy(SRC+f,D+f)
HT=open("/home/claude/fo/index_fo.html",encoding="utf8").read();SW=open(SRC+"sw.js").read()
REG='<script>if("serviceWorker" in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));</script></body>'
def put(v,note):
    k=HT.rindex("</body>");h=HT[:k]+REG+HT[k+7:];open(D+"index.html","w",encoding="utf8").write(h.replace("const HD_VER=0,",f"const HD_VER={v},"));open(D+"sw.js","w").write(re.sub(r"hd-v\d+",f"hd-v{v}",SW));json.dump({"v":v,"n":note},open(D+"version.json","w"))
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):self.send_header("Cache-Control","max-age=600");super().end_headers()
    def log_message(self,*a):pass
async def main():
    put(901,"first");s=http.server.ThreadingHTTPServer(("127.0.0.1",8377),functools.partial(H,directory=D));threading.Thread(target=s.serve_forever,daemon=True).start()
    async with async_playwright() as p:
        b=await p.chromium.launch();cx=await b.new_context(viewport={"width":1440,"height":900});pg=await cx.new_page();pg.on("pageerror",lambda e:print("ERR",str(e.stack)[:400]))
        U="http://127.0.0.1:8377/";await pg.goto(U);await pg.evaluate("()=>navigator.serviceWorker.ready");await pg.wait_for_timeout(2500);await pg.reload();await pg.wait_for_timeout(6000);V="()=>[HD_VER,!!navigator.serviceWorker.controller,!!document.getElementById('upb'),UPD.ok]"
        print("installed",await pg.evaluate(V))
        await pg.evaluate("async()=>{PROFILE={id:'p',name:'A'};TEAMDEF.forEach(realignTeam);newGame(TEAMDEF.findIndex(t=>t.name==='Maryland'),'Coach Lutz');for(let i=0;i<9;i++)stepDay();UI.modal=null;cxGo('home');window.SL=S.slot;}")
        print("nothing new:",await pg.evaluate("async()=>{const t=[];const o=toast;toast=m=>t.push(m);await updLook(1);toast=o;return t}"))
        put(902,"All 365 schools on one page");
        # in the middle of a game nothing shows
        await pg.evaluate("()=>{UI.show='off';arcOpen({h:S.user,a:5,d:0},{mins:8});}");await pg.wait_for_timeout(500);await pg.evaluate("()=>{UPD.t=0;return updLook(0)}");print("during a game",await pg.evaluate(V));await pg.evaluate("()=>arcClose()")
        t=time.time();await pg.evaluate("()=>updLook(0)");await pg.wait_for_timeout(300);print("ready after",round(time.time()-t,1),"s",await pg.evaluate(V));await pg.screenshot(path="/tmp/claude-0/s/262365429612/scratchpad/upd1.png")
        st=await pg.evaluate("()=>[S.day,T(S.user).w,T(S.user).l]");await pg.click("#upb [data-act=upd]");await pg.wait_for_timeout(5000);print("after the button",await pg.evaluate("()=>[HD_VER,(document.getElementById('upb')||{}).textContent]"));await pg.screenshot(path="/tmp/claude-0/s/262365429612/scratchpad/upd2.png")
        r=await pg.evaluate("async()=>{const db=await new Promise((a,c)=>{const q=indexedDB.open('hardwood-dynasty',1);q.onsuccess=()=>a(q.result);q.onerror=c;});const L=await new Promise(a=>{const q=db.transaction('saves').objectStore('saves').getAll();q.onsuccess=()=>a(q.result);});return L.map(s=>[s.day,s.teams[s.user].w,s.teams[s.user].l])}");print("saved",r,"was",st)
        print("caches",await pg.evaluate("()=>caches.keys()"));await pg.reload();await pg.wait_for_timeout(1500);print("opened again",await pg.evaluate("()=>[HD_VER,!!document.getElementById('upb')]"))
        # offline still opens
        await cx.set_offline(True);await pg.reload();await pg.wait_for_timeout(1500);print("offline",await pg.evaluate("()=>HD_VER"),await pg.evaluate("async()=>{const t=[];const o=toast;toast=m=>t.push(m);await updLook(1);toast=o;return t}"));await b.close()
asyncio.run(main())
