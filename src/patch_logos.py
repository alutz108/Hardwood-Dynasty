import os,re
F=os.environ.get("HF","/home/claude/fo/index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
J=open("/home/claude/fo/logos.js").read()+open("/home/claude/fo/evlogos.js").read()
r('function badge(t,size){size=size||30;return hcLogo(',J+'function badge(t,size){size=size||30;const u9=lgUrl(t,size);if(u9)return `<img class="bdg2 lgi" aria-hidden="true" alt="" draggable="false" width="${size}" height="${size}" src="${u9}">`;return hcLogo(')
r('im.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(badge(t,512))','im.src=lgSrc(t,512)')
r('im.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(badge(A.home?A.u:A.o,512))','im.src=lgSrc(A.home?A.u:A.o,512)')
r('function ctEm(c,Z,t,x,y,k,W2){const str=Z.c||"";','function ctEm(c,Z,t,x,y,k,W2){if(!W2&&lgCourt(c,Z,t,x,y,k))return;const str=Z.c||"";')
r('function kLeg(c,K,x,y,px,an){if(!K.lg)return;','function kLeg(c,K,x,y,px,an){if(lgLeg(c,K,x,y,px,an))return;if(!K.lg)return;')
r('jy();c.stroke();};setTimeout(()=>go(0),0);});','jy();c.stroke();};setTimeout(()=>lgPre([t],()=>go(0)),0);});')
r('kitFonts(()=>{if(A.vn)redo(null);});','kitFonts(()=>lgPre([A.u,A.o,A.vn.t,A.vn.ev],()=>{if(A.vn)redo(null);}));')
r('go();try{const im=new Image();im.onload=()=>go(im);','lgPre([t],()=>go());try{const im=new Image();im.onload=()=>go(im);')
# signs that belong to the hanging scoreboard are only drawn when the scoreboard is
r("  /* what the ring on top of the board says */if(v.t&&BD.P&&BD.tr)","  g.arQ=flush();\n  /* what the ring on top of the board says */if(v.t&&BD.P&&BD.tr)")
r('g.arK=K.cv;g.arQ=flush();}','g.arK=K.cv;g.arB=flush();}')
r('if(g.arT){qp(6,g.arT);DQ(g.arQ);}','if(g.arT){qp(6,g.arT);DQ(g.arQ);if(top&&!(g.nr>1.5)&&g.arB)DQ(g.arB);}')
r('Conference names and center letters are our own lettering, not logos.','Conference names and center letters are our own lettering, unless you load your own logos.')
s=s.replace('svg.bdg2',':is(svg,img).bdg2')
r('data-act="rosterfile" hidden></label></div>\n','data-act="rosterfile" hidden></label></div>\n <h2>School and tournament logos</h2><p class="sm muted" style="margin-top:-4px">${lgN()?`${lgN()} of ${TEAMDEF.length} schools are using your own logo files. `:""}${lgEvN()?`So are ${lgEvN()} tournaments and leagues. `:""}Load a folder of logo files you have and the game matches them to the schools, tournaments and leagues. They stay in this browser.</p><div class="btns"><button class="btn" data-act="lg" data-v="open">Open logos</button></div>\n')
r('<button class="btn" data-act="gpfull">Full screen</button><button class="btn pri" data-act="close">Done</button></div>`;render();}','<button class="btn" data-act="gpfull">Full screen</button><button class="btn" data-act="lg" data-v="open">Logos</button><button class="btn pri" data-act="close">Done</button></div>`;render();}')
# ---- events
r('M[k]&&(M[k].f||!kitFonts.d))return M[k].u;const c=document.createElement("canvas");c.width=c.height=z;evLogo(','M[k]&&(M[k].f||!kitFonts.d))return M[k].u;const c=document.createElement("canvas");c.width=c.height=z;evLogo(')
r('function evPic(o,z){','function evPic(o,z){const lk=lgEvK(o);if(lk)return LG.m[lk][z>64?"b":"s"];')
r('function evLogo(c,o,x,y,r){if(o.ty==="ff")','function evLogo(c,o,x,y,r,own){if(!own&&lgEvPut(c,o,x,y,r))return;if(o.ty==="ff")')
r('{evLogo(c,o,x,y,8.8*k);return;}','{evLogo(c,o,x,y,8.8*k,1);return;}')
r('function xfMark(c,Z,t,v,x,y,k){','function xfMark(c,Z,t,v,x,y,k){if(Z.ob&&lgMark(c,Z,t,v,x,y,k))return;')
r('ctBadge(c,t.conf,px(s?79.9:14.1),py(25),6.3*k,ink,Z.lp?(lc||"141519"):null);','lgConf(c,t.conf,px(s?79.9:14.1),py(25),6.3*k,lc||(tone(lw)[2]<45?"5a3a20":null))||ctBadge(c,t.conf,px(s?79.9:14.1),py(25),6.3*k,ink,Z.lp?(lc||"141519"):null);')
r('forEach(s=>ctBadge(c,t.conf,px(s?77:17),py(s?39.5:10.5),6.2*k,dkc,null));','forEach(s=>lgConf(c,t.conf,px(s?77:17),py(s?39.5:10.5),6.2*k,wp)||ctBadge(c,t.conf,px(s?77:17),py(s?39.5:10.5),6.2*k,dkc,null));')
r('XFF[o.k]||XFF.find','XFF[o.fk||o.k]||XFF.find',2)
r('raised:o.ty==="ff",','raised:o.ty==="ff"&&a[3]==="dome",')
r('if(g.qv){const q=g.qv;o={','if(g.qv&&flOk(g.qv.fl)){const q=g.qv,E=flEv(q.fl);o={...E,k:q.v,t:q.t||E.t,pre:q.p||"",b1:q.b1||E.b1,b2:q.b2||E.b2,fl:q.fl};}\n else if(g.qv){const q=g.qv;o={')
r('key=S.slot+"|"+S.year+"|"+g.id+"|"+g.ev+"|"+g.h;','key=S.slot+"|"+S.year+"|"+g.id+"|"+g.ev+"|"+g.h+(g.qv?JSON.stringify(g.qv):"");')
# the near wall never stands between the camera and the floor
r('const walls=near=>{if(BX){','g.wS9=wS;const walls=near=>{if(BX){')
r('&&(g.eye[1]<46||!!A.show);qp(0);','&&(g.eye[1]<46||!!A.show)&&!(g.eye[2]>(g.wS9||999)-.5);qp(0);')
# exhibition
r('v:NV[L[3]]?L[3]:"msg",last:null}','v:NV[L[3]]?L[3]:"msg",fl:flOk(L[4])?L[4]:"",last:null}')
r('[T(S.user).name,T(X.o).name,X.loc,X.v].join("|")','[T(S.user).name,T(X.o).name,X.loc,X.v,X.fl||""].join("|")')
r('function qxPlay(now){','const qxQv=()=>{const X=S.qx;return X.fl?{v:X.v,p:"",fl:X.fl,t:flEv(X.fl).t,b2:"EXHIBITION"}:{v:X.v,p:"",t:"Exhibition",l:["HARDWOOD","CLASSIC"],c:["12213d","f0a23b"],m:"star",b1:"EXHIBITION",b2:NV[X.v][1].toUpperCase()};};\nfunction qxPlay(now){')
r('qv:g.n?{v:X.v,p:"",t:"Exhibition",l:["HARDWOOD","CLASSIC"],c:["12213d","f0a23b"],m:"star",b1:"EXHIBITION",b2:NV[X.v][1].toUpperCase()}:null});if(now)','qv:g.n?qxQv():null});if(now)')
r('<div class="qxa"><div class="seg">','<div class="qxa${X.loc==="n"?" nt":""}"><canvas id="flP" width="640" height="360" role="img" aria-label="The court"></canvas><div class="qxq"><div class="seg">')
r('${X.loc==="n"?`<select data-act="qx-v" aria-label="Arena">${qmVen(X.v)}</select>`:""}<div class="qxn"><b>${esc(vn.nm)}</b> <span>${esc(vn.city||"")}</span></div></div>','${X.loc==="n"?`<div class="qxs2"><label>Court ${flSel("qx-fl",X.fl,"Exhibition court")}</label><label>Arena <select data-act="qx-v">${qmVen(X.v)}</select></label></div>`:`<div class="qxn"><b>${esc(vn.nm)}</b> <span>${esc(vn.city||"")}</span></div>`}</div></div>')
r('function qxView(){const X=S.qx,g=qxG(),','function qxView(){const X=S.qx,g=qxG();flShow(X.loc==="n"?evMake({n:1,ev:"Exhibition",h:g.h,qv:qxQv()}).V:venueOf(T(g.h)));const ')
r('else if(a==="qx-v"){X.v=v;qxKeep();render();}','else if(a==="qx-v"){X.v=v;qxKeep();render();}else if(a==="qx-fl"){X.fl=v;if(v){const h=flHome(v);if(h)X.v=h;}qxKeep();render();}else if(a==="qt-fl"){Q.fl=v;if(v){Q.nm=flEv(v).t.slice(0,28);Q.v=flHome(v)||"@";if(v[0]==="c"){Q.cf=v.slice(2);if(Q.was===undefined&&T(S.user).conf!==Q.cf)Q.was=S.user;Q.fill="conf";Q.size=[32,16,8,4].find(z=>z<=S.teams.filter(t=>t.conf===Q.cf).length)||4;}else{Q.size=v[0]==="f"||v==="n:1"||v[0]==="t"?4:v[0]==="e"?(/Champions|CBS/.test(v)?4:8):v[0]==="r"?16:Q.size===64?16:Q.size;if(Q.fill==="conf"||Q.fill==="real")Q.fill="best";if(Q.was!==undefined){qmTake(Q.was);Q.was=undefined;}}Q.dance=false;qtFill();}render();}')
# your own tournament
r('const qtO=(Q,t)=>{const w=','const qtO=(Q,t)=>{if(flOk(Q.fl))return {...flEv(Q.fl),v:Q.v,p:Q.nm,t:t||"",fl:Q.fl};const w=')
r('const qtPic=(Q,z)=>Q.dance?evTag({l:','const qtPic=(Q,z)=>Q.dance?evTag({ty:"nc",l:')
r('z):evTag({...qtO(Q),b1:"QT "+Q.nm+Q.col+Q.m},z);','z):evTag(flOk(Q.fl)?flEv(Q.fl):{...qtO(Q),b1:"QT "+Q.nm+Q.col+Q.m},z);')
r('col:o.col||0,m:o.m||"cup",','col:o.col||0,m:o.m||"cup",fl:flOk(o.fl)&&n!==64?o.fl:"",')
r('<div class="qtn">${qtPic(Q,88)}<div class="grow"><label for="qtnm">Tournament name</label>','<div class="qtn">${Q.v==="@"?qtPic(Q,88):`<canvas id="flP" width="640" height="360" role="img" aria-label="The court"></canvas>`}<div class="grow"><label class="qfl">Court ${flSel("qt-fl",Q.fl,"My own design")}</label><label for="qtnm">Tournament name</label>')
r('${qmVen(Q.v)}</select><select data-act="qt-col"','${qmVen(Q.v)}</select>${Q.fl?"":`<select data-act="qt-col"')
r('${c[0]===Q.m?"selected":""}>${c[1]}</option>`).join("")}</select></div></div></div>`}</section>','${c[0]===Q.m?"selected":""}>${c[1]}</option>`).join("")}</select>`}</div></div></div>`}</section>')
r('function qtSetup(){const Q=S.qt,','function qtSetup(){if(!S.qt.dance&&S.qt.v!=="@")flShow(evMake({n:1,ev:S.qt.nm,h:S.user,qv:{...qtO(S.qt,""),b1:S.qt.nm.toUpperCase(),b2:""}}).V);const Q=S.qt,')
i=s.rindex("\ninit();");s=s[:i]+"\nlgBoot();"+s[i:]
i=s.index("</style>");s=s[:i]+""".lgi{object-fit:contain}.lg-r{margin:12px 0 0;padding:9px 12px;border-left:4px solid var(--amber);background:rgba(127,127,127,.14);font-size:14px}.lg-b{display:flex;flex-direction:column;gap:6px;margin:14px 0 10px;font-size:15px}.lg-b span{display:block;height:8px;background:rgba(127,127,127,.28);border-radius:2px;overflow:hidden}.lg-b i{display:block;height:100%;background:var(--amber)}.lg-t{margin-top:12px}.lg-h{margin:10px 0 0}.lg-d{margin-top:22px;padding:16px;border:2px dashed rgba(127,127,127,.55);border-radius:6px;font-size:15px}.lg-d.on{border-color:var(--amber);background:rgba(127,127,127,.16)}.lg-d b{font-size:18px}.lg-d p{margin:4px 0 12px}.lg-d .btns{margin:0}
.lg-l{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:6px;max-height:42vh;overflow:auto;margin-top:8px;padding-right:4px}.lg-have{grid-template-columns:repeat(auto-fill,minmax(320px,1fr))}.lg-un{grid-template-columns:minmax(0,1fr)}.lg-c{display:flex;align-items:center;gap:9px;min-height:44px;padding:5px 9px;background:rgba(127,127,127,.12);border:0;border-radius:4px;color:inherit;font:inherit;text-align:left;min-width:0}.lg-c>span{flex:1;min-width:0;display:flex;flex-direction:column;line-height:1.25}.lg-c b,.lg-c i{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-style:normal}.lg-c b{font-size:14px}.lg-c i{font-size:12px;opacity:.72}.lg-c em{font-style:normal;font-weight:700;font-size:13px;color:var(--amber)}.lg-s{margin:12px 0 -4px}.lg-k{background:none;border:0;padding:4px;color:var(--amber);font:inherit;font-weight:600;cursor:pointer}.lg-g{grid-column:1/-1;margin:12px 0 2px;font-size:15px;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}.lg-g:first-child{margin-top:0}.lg-g span{font-weight:400;font-size:13px;opacity:.75}.lg-ev{grid-template-columns:repeat(auto-fill,minmax(300px,1fr))}.lg-z{width:34px;height:34px;flex:none;border:1px dashed rgba(127,127,127,.55);border-radius:50%}#flP{width:320px;max-width:100%;aspect-ratio:16/9;height:auto;background:#26272c;border-radius:4px;opacity:.25;transition:opacity .25s;flex:none}#flP.on{opacity:1}.qxq{flex:1 1 300px;min-width:0;display:flex;flex-direction:column;gap:10px;align-items:flex-start}.qxs2{display:flex;gap:12px;flex-wrap:wrap;width:100%}.qxs2 label{flex:1 1 220px;min-width:0;font-size:13px;color:var(--muted)}.qxs2 select{display:block;width:100%;max-width:none!important;margin-top:4px}.qtn #flP{width:min(300px,42%)}.qtn .qfl{display:block;margin-bottom:8px}.qtn .qfl select{display:block;width:100%;margin-top:4px}@media(max-width:620px){.qtn{flex-wrap:wrap}.qtn #flP{width:100%}.qtn .grow{flex:1 1 100%}}@media(prefers-reduced-motion:reduce){#flP{transition:none}}.lg-c button{background:none;border:0;color:var(--amber);font:600 13px/1 inherit;font-family:inherit;padding:8px 4px;cursor:pointer}button.lg-c{cursor:pointer}button.lg-c:hover,button.lg-c:focus-visible{background:rgba(127,127,127,.24)}.lg-c select{max-width:210px;flex:none}@media(max-width:560px){.lg-have,.lg-l{grid-template-columns:minmax(0,1fr)}.lg-c select{max-width:140px}}.lg-c img{object-fit:contain;flex:none}
"""+s[i:]
open(F,"w").write(s);print("logos ok",len(s))
