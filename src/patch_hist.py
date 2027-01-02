# Program > History opens on the wall: every banner, All-American jersey and player of the year for all 365 programs, and your dynasty adds to it. Runs after patch_menus
import os
F=os.environ.get("HF","index_fo.html");s=open(F,encoding="utf8").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function legacyView(){",open("histdata.js",encoding="utf8").read()+open("hist.js",encoding="utf8").read()+"function legacyView(){")
k=s.index('.cx-h{display:flex;align-items:baseline');s=s[:k]+open("hist.css",encoding="utf8").read()+s[k:]
# ---------- a shirt by itself, any number
r('function kitPic(t,w,W=132){const K=kitOf(t,w),id="kp"+(kitPic.n=(kitPic.n||0)+1);','function kitPic(t,w,W=132,o9={}){const K=kitOf(t,w),id=o9.id||"kp"+(kitPic.n=(kitPic.n||0)+1);')
r('const c=cv.getContext("2d"),U=cv.width/6.3,X=x=>cv.width/2+x*U,','const c=cv.getContext("2d"),U=cv.width/(o9.top?4.5:6.3),X=x=>cv.width/2+x*U,')
r('kFront(f,K,kWord(K),"23");const pn=','kFront(f,K,kWord(K),o9.n||"23");const pn=')
r('c.lineTo(X(-2.92),YS(6.85));c.closePath();};sh();c.clip();if(K.pt==="camo"','c.lineTo(X(-2.92),YS(6.85));c.closePath();};if(!o9.top){sh();c.clip();if(K.pt==="camo"')
r('c.lineTo(X(0),YS(9.6));c.stroke();c.restore();c.lineWidth=1.5;c.strokeStyle="rgba(0,0,0,.35)";sh();c.stroke();\n /* jersey */','c.lineTo(X(0),YS(9.6));c.stroke();}c.restore();if(!o9.top){c.lineWidth=1.5;c.strokeStyle="rgba(0,0,0,.35)";sh();c.stroke();}\n /* jersey */')
r('c.strokeStyle="rgba(0,0,0,.40)";jy();c.stroke();};setTimeout(()=>lgPre([t],()=>go(0)),0);});','c.strokeStyle="rgba(0,0,0,.40)";jy();c.stroke();if(o9.cb)o9.cb(cv);};setTimeout(()=>lgPre([t],()=>go(0)),0);});')
r('height="${Math.round(W*3.32)}" style="width:${W}px;','height="${Math.round(W*(o9.top?2.733:3.32))}" style="width:${W}px;')
# ---------- the tabs
r('function cxLeg(){const v=UI.seg.lg||"hof",O=[["hof","Hall of Fame"]','function cxLeg(){const v=UI.seg.lg||"wall",O=[["wall","Banners and honors"],["hof","Hall of Fame"]')
r('let h;if(v==="alm")h=histTabs();else h=legacyView()','let h;if(v==="alm")h=histTabs();else if(v==="wall")h=hyView(1);else h=legacyView()')
r('${v==="alm"?`<div class="cx-p cx-o" data-sc="a">${h}</div>`:cxCols(cxH3(h),30)}','${v==="wall"?h:v==="alm"?`<div class="cx-p cx-o" data-sc="a">${h}</div>`:cxCols(cxH3(h),30)}')
r('function legacyView(){const v=UI.seg.lg||"hof",u=T(S.user);let h=seg("lg",[["hof","Hall of Fame"]','function legacyView(){const v=UI.seg.lg||"wall",u=T(S.user);let h=seg("lg",[["wall","Banners"],["hof","Hall of Fame"]')
r(' if(v==="coach")return h+coachCareerView();\n',' if(v==="wall")return h+hyView(0);if(v==="coach")return h+coachCareerView();\n')
r('FOMENU.splice(pi,0,["History",[','FOMENU.splice(pi,0,["History",[["Banners and honors","nav","legacy|lg|wall"],')
r('if(UI.seg.lg==="alm")UI.seg.lg="hof";','if(UI.seg.lg==="alm")UI.seg.lg="wall";')
# ---------- picking a school
r('if(a==="seg"){if(el.dataset.name==="bk")','if(a==="hys"){if(v==="me"){UI.hyt=S.user;UI.cxNew=1;render();}else hyStep(+v);return;}\n if(a==="hyo"){UI.hyt=+v;UI.seg.lg="wall";UI.tab="legacy";UI.modal=null;UI.cxNew=1;render();if(!cxOn())scrollTo(0,0);return;}\n if(a==="seg"){if(el.dataset.name==="bk")')
r(' if(a==="confview"){UI.confView=el.value;render();}',' if(a==="confview"){UI.confView=el.value;render();}\n if(a==="hyt"){UI.hyt=+el.value;UI.hyTop=1;render();}')
r(' for(const k in keep){const e=document.querySelector(`#app [data-sc="${k}"]`);',' if(UI.hyTop){UI.hyTop=0;delete keep.a;}for(const k in keep){const e=document.querySelector(`#app [data-sc="${k}"]`);')
# up and down move the wall before they leave it
r(" b=pn?pick(cxAll(pn)):null;if(b&&!V&&",' if(V&&pn&&pn.matches(".hy")){const y=pn.scrollTop;pn.scrollTop+=s*pn.clientHeight*.55;if(Math.abs(pn.scrollTop-y)>3)return;}\n b=pn?pick(cxAll(pn)):null;if(b&&!V&&')
# ---------- the books: a season ends in the spring, so that's the year on the banner
r("function recordSeason(){if(!S.rb)","function recordSeason(){hyFix();if(!S.rb)")
r("if(t.tb.rd>=4)P.f4.push(S.year);if(t.tb.rd===6)P.t.push(S.year);","if(t.tb.rd>=4)P.f4.push(S.year+1);if(t.tb.rd===6)P.t.push(S.year+1);")
r("try{seasonHonors();boardYear();","try{hyYear();}catch(e){console.warn('history',e);}try{seasonHonors();boardYear();")
r("calcStr();try{rxFix();}","calcStr();hyFix();try{rxFix();}")
# ---------- the trophy room on the overview page hangs the same cloth
i=s.index("function trophyRoom(){");j=s.index("function mediaDays(){",i)
s=s[:i]+'''function trophyRoom(){hyFix();const u=T(S.user),P=progRec(u),o=hyAll(u),m=hyMarch(u,o),l=hyLeague(o,4);return `<h2>Trophy room</h2>${jerseyWall(u.id)}${m||l?`<div class="hy mini" style="${hyCol(u)}"><div class="hy-w">${m?`<div class="hyb-r">${m}</div>`:""}${l?`<div class="hyb-r">${l}</div>`:""}</div></div>`:`<p class="sm muted">No banners yet. Win something and they go up in the rafters.</p>`}<div class="btns" style="margin:10px 0"><button class="btn sm pri" data-act="hyo" data-v="${u.id}">See the whole history</button>${(P.t||[]).length?`<button class="btn sm" data-act="relive">🏆 Relive the latest title</button>`:""}</div>`;}
'''+s[j:]
r('const real=`<h3 style="margin-top:14px">Championship history</h3>','const real=`<button class="btn sm" data-act="hyo" data-v="${t.id}" style="margin-top:12px">Banners, All-Americans and honors</button><h3 style="margin-top:14px">Championship history</h3>')
open(F,"w",encoding="utf8").write(s);print("hist ok",len(s))
# ---------- the same history in the rafters: every building hangs its own league titles, and a school with few Final Fours shows its other March runs
s=open(F,encoding="utf8").read()
i=s.index("function arBanners(v){");j=s.index("const ret=((S&&S.ret||{})[t.id]||[])",i)
s=s[:i]+'''function arBanners(v){const t=v.t;if(!t)return {n:[],f:[],c:[],L:[],r:[]};const X=RFX[t.name]||{},H=hyAll(t),n=H.C,f=X.f===0?[]:H.R.concat(H.F).sort((a,b)=>a-b),c=[];
 if(X.f!==0&&n.length+f.length<4){if(H.E.length)c.push(["ELITE EIGHT",H.E,"NCAA TOURNAMENT"]);if(H.S.length)c.push(["SWEET SIXTEEN",H.S,"NCAA TOURNAMENT"]);}
 if(X.c!==0){const L=[];["T","G"].forEach(k=>Object.keys(H[k]).forEach(l=>L.push([hyLg(l).toUpperCase()+(k==="T"?" TOURNAMENT":""),H[k][l]])));L.sort((a,b)=>(b[1][b[1].length-1]+b[1].length*.7)-(a[1][a[1].length-1]+a[1].length*.7));c.push(...L.slice(0,5));}
 '''+s[j:]
r('N.c.length?"League champions":"Around the league"','N.c.length?N.c.some(q=>q[2])?"March and the league":"League champions":"Around the league"')
r('(X.r===0?[]:(RTN[t.name]||"").split(" ")','(X.r===0?[]:(RTN[t.name]||HYR[t.name]||"").split(" ")')
r('const cf=([l,ys])=>{const nC=ys.length>16?3:ys.length>5?2:1,rw=Math.ceil(ys.length/nC),w0=nC===3?214:nC===2?168:128,','const cf=([l,ys,l2])=>{const nC=ys.length>32?4:ys.length>16?3:ys.length>5?2:1,rw=Math.ceil(ys.length/nC),w0=nC===4?270:nC===3?214:nC===2?168:128,')
r('a.length>1?"TOURNAMENT CHAMPIONS":"CHAMPIONS"','l2||(a.length>1?"TOURNAMENT CHAMPIONS":"CHAMPIONS")')
open(F,"w",encoding="utf8").write(s);print("rafters ok",len(s))
# the short lists this replaces
s=open(F,encoding="utf8").read()
i=s.index("/* the two teams that lost in the semifinals, year by year.");j=s.index("/* numbers that hang. Numbers only */",i);s=s[:i]+s[j:]
open(F,"w",encoding="utf8").write(s);print("short lists out",len(s))
