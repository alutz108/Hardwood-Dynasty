import os
F=os.environ.get("HF","/home/claude/fo/index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
J=open("/home/claude/fo/stad.js").read()
r('function arRoof({P,Q,H,',J+'function arRoof({P,Q,H,')
# the yearly rotation
r('function ncSites(y){const M=ncSites.m||(ncSites.m={});if(M[y])return M[y];','function ncSites(y){const r9=ffRot(),sg=r9?r9.y+":"+r9.s:"";if(ncSites.sg!==sg){ncSites.sg=sg;ncSites.m={};}const M=ncSites.m,W9=[];if(M[y])return M[y];')
r('out.f=R0.f||best(ff,new Set());ff[out.f]=Y;','out.f=ffAt(Y,W9)||R0.f||best(ff,new Set());ff[out.f]=Y;if(!r9||Y<r9.y)W9.push(out.f);')
r('function siteList(){if(!S)return "";const s=ncSites(S.year+1),','function siteList(){if(!S)return "";const nx9=ffNext(5).slice(1).map(([y,k])=>`${y} ${ffCity(k)}`).join(", ");const s=ncSites(S.year+1),')
r('<b>Final Four:</b> ${n(s.f)}</div>','<b>Final Four:</b> ${n(s.f)}</div><div class="sm"><b>After that:</b> ${esc(nx9)}</div>')
# the buildings
r('jb:3,lt:.62,su9:1,b:"dome",ff:1,st:""});}','jb:3,lt:.62,su9:1,b:"dome",ff:1,st:""});const F9=ARF[v.nm];if(F9){Object.assign(P,F9,{F9});if(F9.ring){P.jb=5;P.hr=F9.ring;}}}')
r('const nL=nd?P.el:P.lo,nU=nd?P.eu:P.up;','const gl9=P.gl&&P.gl.includes(side),nL=nd?gl9?Math.round(P.el*.66):P.el:P.lo,nU=P.open&&P.open.includes(side)?0:nd?P.eu:P.up;')
r('flat=(col,y)=>Q([X0-3,y,Z0-3],[X1+3,y,Z0-3],[X1+3,y,Z1+3],[X0-3,y,Z1+3],col,[[0,0],[(X1-X0)/4,0],[(X1-X0)/4,(Z1-Z0)/4],[0,(Z1-Z0)/4]]);','flat=(col,y)=>Q([X0-3,y,Z0-3],[X1+3,y,Z0-3],[X1+3,y,Z1+3],[X0-3,y,Z1+3],col,[[0,0],[(X1-X0)/4,0],[(X1-X0)/4,(Z1-Z0)/4],[0,(Z1-Z0)/4]]);if(P.rf9){arRoofF(P.rf9,{Q,H,X0,X1,Z0,Z1,LT,hq,bar,lamps,flat,P});return;}')
r(' g.stat=flush();\n part(true);walls(true);',' if(P.F9)arStad({P,Q,ring,PT,SD,dm,X0,X1,Z0,Z1,H,yb,far,LT,hq,v});\n g.stat=flush();\n part(true);walls(true);')
r('  g.arQ=flush();\n  /* what the ring on top of the board says */','  if(P.F9)arStad({P,Q,ring,PT,SD,dm,X0,X1,Z0,Z1,H,yb,far,LT,hq,K,v},1);\n  g.arQ=flush();\n  /* what the ring on top of the board says */')
# the halo: same ring as before, but each building can say how big
r('if(J9===5)for(let i=0;i<32;i++){const p=k=>{const a=k/32*6.2832;return [47+Math.cos(a)*37,25+Math.sin(a)*25];}','const HR=P.hr||[37,25,41,50];if(J9===5)for(let i=0;i<32;i++){const p=k=>{const a=k/32*6.2832;return [47+Math.cos(a)*HR[0],25+Math.sin(a)*HR[1]];}')
r('Q([a[0],41,a[1]],[b[0],41,b[1]],[d[0],41,d[1]],[c[0],41,c[1]],[.05,.06,.08]);if(i%4===0)Q([a[0],50,a[1]],[a[0]+.3,50,a[1]],','Q([a[0],HR[2],a[1]],[b[0],HR[2],b[1]],[d[0],HR[2],d[1]],[c[0],HR[2],c[1]],[.05,.06,.08]);if(i%4===0)Q([a[0],HR[3],a[1]],[a[0]+.3,HR[3],a[1]],')
r('return [47+Math.cos(a)*37*k,25+Math.sin(a)*25*k];},a=p(i),b=p(i+1),u=(i%4)/4','return [47+Math.cos(a)*HR[0]*k,25+Math.sin(a)*HR[1]*k];},a=p(i),b=p(i+1),u=(i%4)/4')
r('Q([a[0],41,a[1]],[b[0],41,b[1]],[b[0],50,b[1]],[a[0],50,a[1]],[1,1,1],jbUv((i>>2)%2?"stat":"main",U0,U1));','Q([a[0],HR[2],a[1]],[b[0],HR[2],b[1]],[b[0],HR[3],b[1]],[a[0],HR[3],a[1]],[1,1,1],jbUv((i>>2)%2?"stat":"main",U0,U1));')
r('"State Farm Arena":{t:"oval",h:20,c:170,ub:2,fr:3.5},','"State Farm Arena":{t:"oval",h:20,c:170,ub:2,fr:3.5},\n/* the football stadiums */\n"Ford Field":{t:"wedge",L:[26,50],S:[26,34],w:8,lr:4,ub:4,eb:[22,96],fr:3.5},"Allegiant Stadium":{t:"box",L:[27,58],S:[27,40],lr:4,ub:4,eb:[24,104],ebs:"W",fr:3.5},"Lucas Oil Stadium":{t:"wedge",L:[26,48],S:[26,34],w:7,lr:3.5,ub:4,cb:[22,40],fr:3.5},"AT&T Stadium":{t:"box",L:[40,98],S:[24,32],ub:4,fr:3.5},"Alamodome":{t:"box",L:[22,40],S:[22,40],lr:3,ub:4,eb:[15,54],fr:0},"NRG Stadium":{t:"wedge",L:[26,48],S:[26,34],w:7,lr:3.5,ub:4,eb:[30,126],fr:3.5},"State Farm Stadium":{t:"conv",L:[26,50],S:[26,36],w:6,lr:3.5,ub:4,eb:[24,84],ebs:"W",fr:3.5},"Caesars Superdome":{t:"oval",h:24,c:196,ub:4,eb:[22,112],fr:3.5},"U.S. Bank Stadium":{t:"wedge",L:[26,52],S:[26,36],w:7,lr:3.5,ub:4,cb:[24,42],fr:3.5},')
r('if(B.eb)["E","W"].forEach(sd=>{const s=sd==="E"?1:-1,','if(B.eb)["E","W"].forEach(sd=>{if(B.ebs&&!B.ebs.includes(sd))return;const s=sd==="E"?1:-1,')
r('B.eb?`Boards on both end walls, ${ft(B.eb[0])}','B.eb?`${B.ebs?"A board on the end wall":"Boards on both end walls"}, ${ft(B.eb[0])}')
# the Final Four opens on the stadium
r('const ho=A.vn.t?(A.home?0:1):0,vi=1-ho,B=[],add=(k,d,x)=>B.push({k,d,...x});','const ho=A.vn.t?(A.home?0:1):0,vi=1-ho,B=[],add=(k,d,x)=>B.push({k,d,...x});if(A.vn.raised)add("bld",5.6,{v:"wide"});')
# a logo from another year doesn't belong next to this year's date
r('sl:F.l+" "+yr,sr:F.l+" "+yr,','sl:F.l+(lgEvK(o)&&LG.ct?"":" "+yr),sr:F.l+(lgEvK(o)&&LG.ct?"":" "+yr),')
# look around any arena before you play in it
r('if(!ARC.gl){arcClose();toast("The tour needs the 3D view, and this browser can\'t draw it");return;}ARC.tour=1;ARC.intro=0;ARC.showW=1;ARC.vn=venueOf(T(id));}','if(!ARC.gl){arcClose();toast("The tour needs the 3D view, and this browser can\'t draw it");return;}ARC.tour=1;ARC.intro=0;ARC.showW=1;ARC.vn=venueOf(T(id));}\nfunction arTourX(){const X=S&&S.qx;if(!X)return;const g=qxG();UI.modal=null;arcOpen({...g,d:S.day,id:"look"+Date.now(),ev:g.n?"Exhibition":"",qv:g.n?qxQv():undefined},{mins:8});if(!ARC)return;if(!ARC.gl){arcClose();toast("This needs the 3D view, and this browser can\'t draw it");return;}ARC.tour=1;ARC.intro=0;ARC.showW=1;}')
r('e.preventDefault();arTour(UI.cd===undefined?S.user:UI.cd);}});','e.preventDefault();if(S.qx&&S.qm)arTourX();else arTour(UI.cd===undefined?S.user:UI.cd);}});')
r('<span>${esc(vn.city||"")}</span></div>`}</div></div>','<span>${esc(vn.city||"")}</span></div>`}${lkDesk()?`<button class="btn sm" data-act="artour">Look around the arena</button>`:""}</div></div>')
r('e=[D.box?Math.max(D.WL+2.5,-x):q<0?-x:94+x,Math.min(D.H-8,y+9),','e=[D.box?Math.max(D.WL+2.5,-x):q<0?-x:94+x,Math.min(D.H-8,y+(ARC.vn.raised?12.5:9)),')
r('v.yr?`opened ${v.yr}`:""].filter(Boolean).join("  ·  ")]','(v.t?v.yr:(ARF[v.nm]||{}).yr)?`opened ${v.t?v.yr:ARF[v.nm].yr}`:""].filter(Boolean).join("  ·  ")]')
open(F,"w").write(s);print("stad ok",len(s))
