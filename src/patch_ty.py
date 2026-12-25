import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
r("function gameVenue(g){if(!g)return null;if(!g.n)return venueOf(T(g.h));",open("tourney.js").read()+"function gameVenue(g){if(!g)return null;if(!g.n)return venueOf(T(g.h));{const o=evInfo(g);if(o)return o.V;}")
# the floor
r('t=v.t||{name:v.neu||"NEUTRAL",ab:"",c1:"1d2b45",c2:"c9a24a"},C=neu?{','t=v.t||{name:v.ev?cty(v.city):v.neu||"NEUTRAL",ab:"",c1:v.ev?v.ev.c[0]:"1d2b45",c2:v.ev?v.ev.c[1]:"c9a24a"},C=neu&&v.ct?v.ct:neu?{')
r('ar(47,25,6,0,7);if(neu){c.fillStyle="#"+t.c1;','ar(47,25,6,0,7);if(neu&&v.ev){evLogo(c,v.ev,px(47),py(25),(v.ev.ty==="ff"?10.6:9)*k);}else if(neu){c.fillStyle="#"+t.c1;')
r('neu?"HARDWOOD DYNASTY":(NICKS[t.name]||t.name).toUpperCase(),px(x)','neu?v.ev?(x<40?v.ev.b1:v.ev.b2):"HARDWOOD DYNASTY":(NICKS[t.name]||t.name).toUpperCase(),px(x)')
r('?"rgba(255,225,180,.20)":"rgba(74,38,8,.36)"','?"rgba(255,225,180,.20)":v.ev?"rgba(74,38,8,.15)":"rgba(74,38,8,.36)"')
s=s.replace('esc(g.ev||(g.c','esc(evTitle(g)&&g.n?evTitle(g)+", "+evCity(g):g.ev||(g.c')
# the building
r('ht=v.t||{c1:"24324d",c2:"8a94a6",name:v.neu,ab:"NEUTRAL"}','ht=v.t||{c1:v.ev?v.ev.c[0]:"24324d",c2:v.ev?v.ev.c[1]:"8a94a6",name:v.neu,ab:"NEUTRAL"}')
r('t=A.vn.t||{c1:"1d2b45",c2:"8a94a6",name:A.vn.neu};const S4=[','t=A.vn.t||{c1:"1d2b45",c2:"8a94a6",name:A.vn.neu},E=A.vn.ev;const S4=E?[[E.c[0],E.b1],["0c1424",A.vn.nm.toUpperCase()],[E.c[1],E.b2],["0c1424",A.u.ab+" vs "+A.o.ab]]:[')
# crowd and lights follow the event colors on a neutral floor
r('g.tc=g3Hex((A.vn.t||{c1:"1d2b45"}).c1)','g.tc=g3Hex((A.vn.t||{c1:A.vn.ev?A.vn.ev.c[0]:"1d2b45"}).c1)') if s.count('g.tc=g3Hex((A.vn.t||{c1:"1d2b45"}).c1)') else r("g.tc=g3Hex((A.vn.t||{c1:'1d2b45'}).c1)","g.tc=g3Hex((A.vn.t||{c1:A.vn.ev?A.vn.ev.c[0]:'1d2b45'}).c1)")
# the broadcast
r('A.tvC={};A.tvS=A.score.slice();tvTick();}','A.tvC={};A.tvS=A.score.slice();evBug();tvTick();}')
r("el.style.visibility=hid?'hidden':'';}","el.style.visibility=hid?'hidden':'';const e9=document.getElementById('tvE');if(e9)e9.style.visibility=hid?'hidden':'';}")
r('hd(K.t.toUpperCase(),x,y);','evShow(c,x+(P?44:70),y-(P?74:112),P?42:68);hd(K.t.toUpperCase(),x,y);')
r('box(VW/2-w/2,yy,w,36,GOLD,8);','evShow(c,VW/2,yy-(P?50:86),P?40:70);box(VW/2-w/2,yy,w,36,GOLD,8);')
r('const conf=h.conf===a.conf&&g.d>=CONF0,t=post?','const E9=evTitle(g),conf=h.conf===a.conf&&g.d>=CONF0,t=E9?E9:post?')
# the office
r('<p class="sm"><b>${esc(gameVenue(g).nm)}</b> · ${esc(gameVenue(g).city)}</p>','${evLine(g)||`<p class="sm"><b>${esc(gameVenue(g).nm)}</b> · ${esc(gameVenue(g).city)}</p>`}')
r('return `<div class="col"><h4>${cname}</h4>${cells.join("")}</div>`;}).join("")}</div>`;','const st=ncSites(S.year+1),pd=ncPods();if(rd<2&&pd)cells=cells.map((x,i)=>i%(rd?1:2)===0?`<div class="bksite">${esc(NV[pd[ri_][rd?i:i>>1]][1])}</div>`+x:x);return `<div class="col"><h4>${cname}${rd>1?`<span class="bksite" style="display:block">${esc(NV[st.r[ri_]][1])}</span>`:""}</h4>${cells.join("")}</div>`;}).join("")}</div>`;')
r('else{h+=`<div class="bk"><div class="col"><h4>National semifinals</h4>','else{h+=`<div class="bksite">${esc(NV[ncSites(S.year+1).f].slice(0,2).join(", "))}</div><div class="bk"><div class="col"><h4>National semifinals</h4>')
r('+(i+1)}</h4>' if False else 'const rounds=c.hist.slice();if(c.cur)rounds.push(c.cur);\n','const rounds=c.hist.slice();if(c.cur)rounds.push(c.cur);{const f=CTV[cf],k=f&&f(S.year+1),v=k&&k[0]!=="@"&&NV[k];h+=`<div class="bksite">${v?esc(v[0]+", "+v[1]):k&&k.length>1?esc("At "+k.slice(1)):"On campus: the better seed hosts"}</div>`;}\n')
r('h+=`<h2>${esc(m.name)}</h2><div class="list">${(done','h+=`<h2>${esc(evTitle({n:1,ev:m.name,id:"m"+m.name,h:0})||m.name)}</h2>${evHead(m.name)}<div class="list">${(done')
r('else if(v==="events"){S.mte.forEach','else if(v==="events"){h+=siteList();S.mte.forEach')
# selection show knows the sites
r('ssHead(c,`${RNAME[s.r].toUpperCase()} REGION`,"ROUND OF 64",t)','ssHead(c,`${RNAME[s.r].toUpperCase()} REGION`,NV[ncSites(S.year+1).r[s.r]][1].toUpperCase(),t)')
r('ssTx(c,me?(s.sub||','ssTx(c,me?((s.sub&&sd&&ncPods()?s.sub+"  ·  "+cty(NV[ssPod(m.id)][1]):s.sub)||')
r('const ssStar=t=>','/* the city he opens in */function ssPod(id){const r=ssRg(id),i=S.ncaa.reg[r].findIndex(e=>e===id||e<0&&(S.ncaa.pi[-e-1].a===id||S.ncaa.pi[-e-1].b===id));return S.ncaa.pi.some(p=>p.a===id||p.b===id)?"day":ncPods()[r][i>>2];}\nconst ssStar=t=>')
i=s.rindex("</style>",0,s.index("const NV={"));s=s[:i]+open("tourney.css").read()+s[i:]
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok ty")
