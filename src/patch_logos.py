import os,re
F=os.environ.get("HF","/home/claude/fo/index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
J=open("/home/claude/fo/logos.js").read()
r('function badge(t,size){size=size||30;return hcLogo(',J+'function badge(t,size){size=size||30;const u9=lgUrl(t,size);if(u9)return `<img class="bdg2 lgi" aria-hidden="true" alt="" draggable="false" width="${size}" height="${size}" src="${u9}">`;return hcLogo(')
r('im.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(badge(t,512))','im.src=lgSrc(t,512)')
r('im.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(badge(A.home?A.u:A.o,512))','im.src=lgSrc(A.home?A.u:A.o,512)')
r('function ctEm(c,Z,t,x,y,k,W2){const str=Z.c||"";','function ctEm(c,Z,t,x,y,k,W2){if(!W2&&lgCourt(c,Z,t,x,y,k))return;const str=Z.c||"";')
r('function kLeg(c,K,x,y,px,an){if(!K.lg)return;','function kLeg(c,K,x,y,px,an){if(lgLeg(c,K,x,y,px,an))return;if(!K.lg)return;')
r('jy();c.stroke();};setTimeout(()=>go(0),0);});','jy();c.stroke();};setTimeout(()=>lgPre([t],()=>go(0)),0);});')
r('kitFonts(()=>{if(A.vn)redo(null);});','kitFonts(()=>lgPre([A.u,A.o,A.vn.t],()=>{if(A.vn)redo(null);}));')
r('go();try{const im=new Image();im.onload=()=>go(im);','lgPre([t],()=>go());try{const im=new Image();im.onload=()=>go(im);')
# signs that belong to the hanging scoreboard are only drawn when the scoreboard is
r("  /* what the ring on top of the board says */if(v.t&&BD.P&&BD.tr)","  g.arQ=flush();\n  /* what the ring on top of the board says */if(v.t&&BD.P&&BD.tr)")
r('g.arK=K.cv;g.arQ=flush();}','g.arK=K.cv;g.arB=flush();}')
r('if(g.arT){qp(6,g.arT);DQ(g.arQ);}','if(g.arT){qp(6,g.arT);DQ(g.arQ);if(top&&!(g.nr>1.5)&&g.arB)DQ(g.arB);}')
r('Conference names and center letters are our own lettering, not logos.','Conference names and center letters are our own lettering, unless you load your own logos.')
s=s.replace('svg.bdg2',':is(svg,img).bdg2')
r('data-act="rosterfile" hidden></label></div>\n','data-act="rosterfile" hidden></label></div>\n <h2>School logos</h2><p class="sm muted" style="margin-top:-4px">${lgN()?`${lgN()} of ${TEAMDEF.length} schools are using your own logo files. `:""}Load a folder of logo files you have and the game matches them to the schools. They stay in this browser.</p><div class="btns"><button class="btn" data-act="lg" data-v="open">School logos</button></div>\n')
r('<button class="btn" data-act="gpfull">Full screen</button><button class="btn pri" data-act="close">Done</button></div>`;render();}','<button class="btn" data-act="gpfull">Full screen</button><button class="btn" data-act="lg" data-v="open">School logos</button><button class="btn pri" data-act="close">Done</button></div>`;render();}')
i=s.rindex("\ninit();");s=s[:i]+"\nlgBoot();"+s[i:]
i=s.index("</style>");s=s[:i]+""".lgi{object-fit:contain}.lg-r{margin:12px 0 0;padding:9px 12px;border-left:4px solid var(--amber);background:rgba(127,127,127,.14);font-size:14px}.lg-b{display:flex;flex-direction:column;gap:6px;margin:14px 0 10px;font-size:15px}.lg-b span{display:block;height:8px;background:rgba(127,127,127,.28);border-radius:2px;overflow:hidden}.lg-b i{display:block;height:100%;background:var(--amber)}.lg-t{margin-top:12px}.lg-h{margin:10px 0 0}.lg-d{margin-top:22px;padding:16px;border:2px dashed rgba(127,127,127,.55);border-radius:6px;font-size:15px}.lg-d.on{border-color:var(--amber);background:rgba(127,127,127,.16)}.lg-d b{font-size:18px}.lg-d p{margin:4px 0 12px}.lg-d .btns{margin:0}
.lg-l{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:6px;max-height:42vh;overflow:auto;margin-top:8px;padding-right:4px}.lg-have{grid-template-columns:repeat(auto-fill,minmax(320px,1fr))}.lg-un{grid-template-columns:minmax(0,1fr)}.lg-c{display:flex;align-items:center;gap:9px;min-height:44px;padding:5px 9px;background:rgba(127,127,127,.12);border:0;border-radius:4px;color:inherit;font:inherit;text-align:left;min-width:0}.lg-c>span{flex:1;min-width:0;display:flex;flex-direction:column;line-height:1.25}.lg-c b,.lg-c i{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-style:normal}.lg-c b{font-size:14px}.lg-c i{font-size:12px;opacity:.72}.lg-c em{font-style:normal;font-weight:700;font-size:13px;color:var(--amber)}.lg-c button{background:none;border:0;color:var(--amber);font:600 13px/1 inherit;font-family:inherit;padding:8px 4px;cursor:pointer}button.lg-c{cursor:pointer}button.lg-c:hover,button.lg-c:focus-visible{background:rgba(127,127,127,.24)}.lg-c select{max-width:210px;flex:none}@media(max-width:560px){.lg-have,.lg-l{grid-template-columns:minmax(0,1fr)}.lg-c select{max-width:140px}}.lg-c img{object-fit:contain;flex:none}
"""+s[i:]
open(F,"w").write(s);print("logos ok",len(s))
