# The dynasty gets full screen, controller-first menus on a computer: five pages, tabs, a list on the left and the detail on the right. Phones keep the old layout
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
js="".join(open(f"console{i}.js").read() for i in (1,2,3,4));css=open("console.css").read()
r("\nfunction render(){\n","\n"+js+"function render(){\n")
i=s.index("</style>\n</head>");s=s[:i]+"\n"+css+s[i:]
r(" const u=T(S.user),r=rankOf(u.id);\n const season=`${S.year}"," if(cxOn()){cxRender(app);return;}cxOut();\n const u=T(S.user),r=rankOf(u.id);\n const season=`${S.year}")
r("if(q9){kitFonts();","if(q9){cxOut();kitFonts();")
r(' if(!S){document.documentElement.classList.add("fo");',' if(!S){cxOut();document.documentElement.classList.add("fo");')
r("const cxPref=","/* back to the scrolling pages: undo what the full screen ones set, and send the new tabs to the page that holds them there */\nfunction cxOut(){const h=document.documentElement;if(h.classList.contains(\"cx\")){h.classList.remove(\"cx\");h.style.fontSize=\"\";}if(S&&S.teams&&!cxOn()){const m={prog:\"office\",coach:\"office\",staff:\"office\",tools:\"office\",unif:\"roster\"}[UI.tab];if(m)UI.tab=m;if([\"board\",\"needs\",\"com\",\"cls\"].includes(UI.seg.rec))UI.seg.rec=\"hs\";if(UI.seg.lg===\"alm\")UI.seg.lg=\"hof\";}}\nconst cxPref=")
# ---- controller
r('function gpMove(d,again){gpRing();','function gpMove(d,again){if(document.documentElement.classList.contains("cx")&&!ARC){cxMove(d);return;}gpRing();')
r(' if(hit(1)){const x=document.querySelector(".modal .xbtn");',' if(S&&!ARC&&document.documentElement.classList.contains("cx")){if(hit(1)){cxBack();return;}if(UI.modal){if((hit(4)||hit(5))&&kitSwap(hit(5)?1:-1))return;return;}if(document.getElementById("studio"))return;if(hit(4))cxStep("tab",-1);else if(hit(5))cxStep("tab",1);else if(hit(6))cxStep("page",-1);else if(hit(7))cxStep("page",1);else if(hit(8)||hit(17))cxQuick();else if(hit(9))foSettings();else if(hit(2))cxPb("s");else if(hit(3))cxPb("t");return;}\n if(hit(1)){const x=document.querySelector(".modal .xbtn");')
r('if(!c){const P=GP.pos||[innerWidth/2,0];c=C.slice()','if(!c&&!inM&&!ARC&&document.documentElement.classList.contains("cx")){const f=document.querySelector("#app [data-f0]");if(f){const q=f.getBoundingClientRect();c={e:f,x:q.left+q.width/2,y:q.top+q.height/2};}}if(!c){const P=GP.pos||[innerWidth/2,0];c=C.slice()')
r('function gpMode(on){if(GP.use===on)return;GP.use=on;document.documentElement.classList.toggle("padon",on);','function gpMode(on){if(!on)UI.ckb=0;if(GP.use===on){if(!on&&GP.el&&document.documentElement.classList.contains("cx")){GP.el.classList.remove("gpf");GP.el=null;}return;}GP.use=on;document.documentElement.classList.toggle("padon",on);')
r('document.querySelector(".stu,.tick")','document.getElementById("studio")')
# ---- the pre-game screen goes wide: uniforms and theme on the left, options on the right
i=s.index("function arcSetup(){");j=s.index("render();}",i);assert j-i<9000,j-i
s=s[:j]+"cxWide();"+s[j:]
# ---- settings
r('<div class="sm muted" style="margin-top:8px">Look</div>','<div class="sm muted" style="margin-top:8px">Menus on a computer</div><div class="seg">${[["1","Full screen"],["0","Classic"]].map(([k,l])=>`<button class="${cxPref()===(k==="1")?"on":""}" data-act="cxpref" data-v="${k}">${l}</button>`).join("")}</div><div class="sm muted" style="margin-top:8px">Look on a phone, or with classic menus</div>')
r(' else if(a==="cxq")cxQuick();',' else if(a==="cxq")cxQuick();else if(a==="cxpref"){UI.cx9=v==="1";lsSet("hdCx",v);UI.cxNew=1;foSettings();}')
# ---- a look back at last week, and summer plans
r(" S.week++;S.pts=ptsPerWeek();"," cxSnap();S.week++;S.pts=ptsPerWeek();")
r("function trainBoost(p){const m=TRAINX[S.train];if(!m)return;const x=X(p);","function trainBoost(p){const dv=(S.dv||{})[p.id],m=dv&&dv[0]?{[dv[0]]:4+((p.we||3)>=4?1:0),...(dv[1]?{[dv[1]]:2}:{})}:TRAINX[S.train];if(!m)return;const x=X(p);")
# ---- wording that fits both layouts
r('"Spend it in the Office."','"Spend it with your coach skills."');r('"Hire a replacement in the Office."','"Hire a replacement for him."');r("Spend it in the Office.`);}}","Spend it with your coach skills.`);}}")
open("index_fo.html","w").write(s)
