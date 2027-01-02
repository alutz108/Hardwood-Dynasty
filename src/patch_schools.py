# Program > Overview: look at any school's program, and a page with all 365. Runs after patch_ctr
import os
F=os.environ.get("HF","index_fo.html");s=open(F,encoding="utf8").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function cxCoach(){",open("schools.js",encoding="utf8").read()+"function cxCoach(){")
r("function cxProg(){const u=T(S.user),","function cxProg(){if(UI.pvA)return pvAll();hyFix();if(pvId()!==S.user)return pvTeam(T(pvId()));const u=T(S.user),")
r('return `<div class="cx-p" data-sc="a"><section class="cx-ph" style="${cxVar(u)}">${badge(u,120)}<div class="grow"><span>${esc(u.conf)}</span>','return `<div class="cx-p cx-o" data-sc="a">${pvBar(u)}<section class="cx-ph" style="${cxVar(u)}">${badge(u,120)}<div class="grow"><span>${esc(u.conf)}</span>')
# leaving the Program pages puts you back on your own school
r("function cxRender(app){const h=document.documentElement;h.classList.add(\"cx\",\"fo\");cxSize();const [pi,si,key]=cxLoc(),","function cxRender(app){const h=document.documentElement;h.classList.add(\"cx\",\"fo\");cxSize();const [pi,si,key]=cxLoc();if(pi!==4){UI.hyt=undefined;UI.pvA=0;UI.pvG=0;}else if(key!==\"prog\")UI.pvA=0;const ")
r('function cxLoc(){let t=UI.tab;','function cxLoc(){let t=UI.tab;if(t==="schools"){t=UI.tab="prog";UI.pvA=1;}')
r('const m={prog:"office",','const m={prog:UI.pvA?"schools":"office",')
# Back: a school, then the list it came from, then your own, then Home
r('if(UI.tab!=="home")cxGo("home");}\nconst cxPb','if(UI.tab==="prog"&&(UI.pvA||pvId()!==S.user)){if(UI.pvA){UI.pvA=0;UI.pvG=0;UI.hyt=undefined;UI.cxNew=1;render();}else if(UI.pvG){UI.pvA=1;UI.pvG=0;UI.cxNew=1;render();const q=document.querySelector(".pv");if(q){q.scrollTop=UI.pvY||0;pvFind();}}else{UI.hyt=undefined;UI.cxNew=1;render();}return;}if(UI.tab!=="home")cxGo("home");}\nconst cxPb')
# phones and the menus
r('board:boardView,court:courtView};if(!VIEWS[UI.tab])','board:boardView,court:courtView,schools:schoolsView};if(!VIEWS[UI.tab])')
r('FOMENU.splice(pi,0,["History",[["Banners and honors","nav","legacy|lg|wall"],','FOMENU.splice(pi,0,["History",[["All schools","nav","schools"],["Banners and honors","nav","legacy|lg|wall"],')
r('<button class="btn sm pri" data-act="hyo" data-v="${u.id}">See the whole history</button>','<button class="btn sm pri" data-act="hyo" data-v="${u.id}">See the whole history</button>${cxOn()?"":`<button class="btn sm" data-act="nav" data-v="schools">All schools</button>`}')
k=s.index('.cx-h{display:flex;align-items:baseline');s=s[:k]+'''.pv-b{padding:0 0 .7rem!important;position:static!important;background:none!important}.pv-b select{width:13rem!important}.pv-b input{width:12rem!important;margin:0!important;min-height:0!important;padding:.42rem .7rem!important;font-size:.95rem!important}.pv-b .pv-n{margin-left:auto;font-size:.86rem}.pv-b.ph{display:flex;gap:8px;margin-bottom:10px}.pv-b.ph select{width:50%!important;margin:0}
.pv-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(14.2rem,1fr));gap:.4rem}.pv-g.w{grid-template-columns:repeat(auto-fill,minmax(16.4rem,1fr))}.pv-s{margin-bottom:1.1rem}.cx .cx-f .pv-t{display:flex;align-items:center;gap:.7rem;background:linear-gradient(90deg,var(--t) .38rem,var(--pn) .38rem);padding:.5rem .8rem .5rem 1rem;color:#eef2f6;border:0;text-align:left;font:inherit;cursor:pointer;min-width:0}.cx .cx-f .pv-t[hidden],.pv-s[hidden]{display:none}.cx .cx-f .pv-t:hover{background:linear-gradient(90deg,var(--t) .38rem,#212b37 .38rem)}.cx .cx-f .pv-t.me{box-shadow:inset 0 0 0 .13rem var(--am)}.pv-t .bdg2{width:2.5rem;height:2.5rem;flex:none}.pv-t>span{flex:1;min-width:0}.pv-t b{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;font-weight:600;font-size:1rem;line-height:1.15}.pv-t small{display:block;color:var(--mu);font-size:.84rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.pv-t em{font:700 1.35rem/1 var(--rg);font-style:normal}.pv-t i{font:700 1rem/1 var(--rg);font-style:normal;color:var(--mu);min-width:1.5rem;text-align:right}
'''+s[k:]
open(F,"w",encoding="utf8").write(s);print("schools ok",len(s))
