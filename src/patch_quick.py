import re,base64
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
J=open("quick.js").read()
for k in("dunk","nets","arena"):J=J.replace(f"@@{k}@@","data:image/webp;base64,"+base64.b64encode(open(f"ttl/{k}.webp","rb").read()).decode())
i=s.index("function render(){\n");s=s[:i]+J+s[i:]
i=s.rindex("</style>",0,s.index("const STU3="));s=s[:i]+open("quick.css").read()+s[i:]
# drawing the screens
r("function render(){\n const app=document.getElementById(\"app\");\n if(!S){document.documentElement.classList.add(\"fo\");app.innerHTML=(!PROFILE",
  "function render(){\n if(!kitFonts.d)kitFonts();const app=document.getElementById(\"app\"),q9=qmScr()||!!(S&&S.qm);document.documentElement.classList.toggle(\"qmode\",q9);qmMus();if(q9){kitFonts();document.documentElement.classList.add(\"fo\");app.innerHTML=(S?qmView():UI.screen===\"title\"?titleView():menuView())+(UI.modal?`<div class=\"modal\" data-act=\"close\"><div class=\"sheet\" role=\"dialog\" aria-modal=\"true\" data-stop=\"1\"><button class=\"xbtn\" data-act=\"close\" aria-label=\"Close\">✕</button>${UI.modal}</div></div>`:\"\");if(!S&&UI.screen===\"menu\"&&!UI.modal){const m=document.querySelector('.ttm.on');if(m){if(GP.use||UI.qkb)gpFocus({e:m,x:m.getBoundingClientRect().left+80,y:m.getBoundingClientRect().top+20});else m.focus({preventScroll:true});}}return;}\n if(!S){document.documentElement.classList.add(\"fo\");app.innerHTML=(!PROFILE")
r('<main class="wrap"><section class="hero"><h1>Hardwood<br>Dynasty</h1>','<main class="wrap"><section class="hero">${qmBk()}${qmMark("sm","h1")}',3)
# the game opens on the title
r('if(PROFILES.length===1&&!PROFILES[0].pin&&!fbAllowed()){PROFILE=PROFILES[0];UI.screen=mySlots().length?"manager":"setup";}else UI.screen="profiles";render();}','UI.screen="title";render();qmSite();}')
r('["My dynasties","act","mydyn"],','["My dynasties","act","mydyn"],["Main menu","act","qm-home"],')
r('<button class="btn" data-act="mydyn">My dynasties</button>','<button class="btn" data-act="mydyn">My dynasties</button><button class="btn" data-act="qm-home">Main menu</button>')
# a quick game never writes to a dynasty
r("function save(){if(!S)return;","function save(){if(!S||S.qm)return;")
r("saveT=null;if(!S)return Promise.resolve();","saveT=null;if(!S||S.qm)return Promise.resolve();")
r("function inboxAdd(cat,t,body,stopCat){if(!S)return;","function inboxAdd(cat,t,body,stopCat){if(!S||S.qm)return;")
r("function news(txt){","function news(txt){if(S.qm)return;")
r("if(g.h===S.user||g.a===S.user){g.box={h:bh,a:ba};","if(S.qm)g.box={h:bh,a:ba};else if(g.h===S.user||g.a===S.user){g.box={h:bh,a:ba};")
r("function injuries(t,played){","function injuries(t,played){if(S.qm)return;")
r("function coachName(t){return t.id===S.user?","function coachName(t){return t.id===S.user&&!S.qm?")
r('function nextUserGame(){','function nextUserGame(){if(S.qm)return S.qg&&!S.qg.done&&!ARC?S.qg:null;')
r("function playNext(){","function playNext(){if(S.qm){qmDone();return;}")
r('document.getElementById("arcade").appendChild(ov);\n document.getElementById("arcSave").onclick','document.getElementById("arcade").appendChild(ov);if(S.qm)qmEndBtns(ov);\n document.getElementById("arcSave").onclick')
r('s:"Nothing counts. You can play this game again from your home page."','s:S.qm?"Nothing counts.":"Nothing counts. You can play this game again from your home page."')
r('out.push(["RECORD IF YOU COUNT IT",','out.push([S.qm?"RECORD":"RECORD IF YOU COUNT IT",')
r("are stretched to a full college game for your season.","are stretched to a full college game.")
r('A short game goes in your season with short game scores.','A short game keeps its short game score.')
r("What you see is what goes in your season","What you see is what counts")
# their arenas and floors
r(' if(/^NCAA|^National Championship/.test(ev)){const s=ncSites(y)',' if(g.qv){const q=g.qv;o={k:q.v,ty:"ev",l:q.l,c:q.c,w:"natural",a:"none",m:q.m,t:q.t,pre:q.p,b1:q.b1,b2:q.b2};}\n else if(/^NCAA|^National Championship/.test(ev)){const s=ncSites(y)')
r('kind==="nat"?"NATIONAL CHAMPIONS":"CONFERENCE CHAMPIONS"','kind==="nat"?"NATIONAL CHAMPIONS":S.qm?esc(S.qt.nm.toUpperCase())+" CHAMPIONS":"CONFERENCE CHAMPIONS"')
r('N.t1=nat?"NATIONAL CHAMPIONS":','N.t1=nat?"NATIONAL CHAMPIONS":S.qm?S.qt.nm.toUpperCase()+" CHAMPIONS":')
r('(g.h===u||g.a===u)):(S.ct[T(u).conf].hist||[])','(g.h===u||g.a===u)):S.qm?S.games.filter(g=>g.done&&(g.h===u||g.a===u)):(S.ct[T(u).conf].hist||[])')
r('is the champion of the ${u.conf}! ${s[0]} to ${s[1]}.`','${S.qm?"wins the "+S.qt.nm.replace(/^The /i,""):"is the champion of the "+u.conf}! ${s[0]} to ${s[1]}.`')
# no roster or contract screens in a quick game
r(' if(BUSY)return;\n if(a==="close"){',' if(BUSY||S&&S.qm&&/^(player|team|nil|scout|tab|nav)$/.test(a))return;\n if(a==="close"){')
# controller
r("function gpFocus(c,scroll){","function gpFocus(c,scroll){if(c)qmFocus(c.e);")
r('if(!GP.use)return;gpRing();if(ry){','if(!GP.use)return;if(!S&&UI.screen==="title"){if(B.some((b,i)=>b&&!GP.prev[i])){const t=document.querySelector(\'[data-act="qm-menu"]\');if(t)t.click();GP.qw=1;}return;}if(GP.qw){if(B.some(b=>b)||Math.abs(lx)>.4||Math.abs(ly)>.4)return;GP.qw=0;}gpRing();if(ry){')
r('const x=document.querySelector(".modal .xbtn");if(x)x.click();else if(S&&!ARC','const x=document.querySelector(".modal .xbtn");if(x)x.click();else if(qmScr()||!S){const y=document.querySelector("[data-bk]");if(y)y.click();}else if(S&&!ARC')
r(' if(S&&!ARC&&!UI.modal){if(hit(4)||hit(5))',' if(S&&!ARC&&!UI.modal&&!S.qm){if(hit(4)||hit(5))')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok quick")
