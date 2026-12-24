import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
i=s.index("function arcFL(){");s=s[:i]+open("heat.js").read()+open("rot.js").read()+s[i:]
# hot and cold
r("*(q.hot>=3?1.12:1)*(d>30?.5:1)","*arcHX(q,kind==='dunk'||kind==='lay')*(d>30?.5:1)")
r("*(q.hot>=3?1.1:1);}","*arcHX(q,k==='lay');}")
r("b.shot.by.hot>=3||h&&h.hot>=3","arcHL(b.shot.by)>1||h&&arcHL(h)>1")
r("me.hot>=3?","arcHL(me)>1?",2)
r("q.pts+=pts;q.hot=(q.hot||0)+1;A.P.filter(z=>z!==q).forEach(z=>z.hot=0);if(q.hot===3)txt+=` ${arcName(q)} is locked in!`;","q.pts+=pts;")
r("function arcLog(q,s){arcPlLog(q,s);","function arcLog(q,s){arcPlLog(q,s);if(!s.ft)arcHeatShot(q,s);")
r("function arcBlocked(q,b){const A=ARC;","function arcBlocked(q,b){const A=ARC;arcHeat(q,-.22);arcHeat(b,.12);")
r("bx(by).stl++;","bx(by).stl++;arcHeat(by,.10);")
r("+q.pts*2.2;return v(b)-v(a)","+q.pts*2.2+arcHL(q)*9;return v(b)-v(a)")
r(" arcFtHud(c,g);arcBenchHud("," arcHeatHud(c,g,me,h);arcFtHud(c,g);arcBenchHud(")
# rotations feed the minutes everywhere
r("let m=d.map((p,i)=>MIN[i]||0);","const M0=S&&t.id===S.user&&ROTM[rotSz()][2]||MIN;let m=d.map((p,i)=>M0[i]||0);")
r("S.mins[p.id]!==undefined?S.mins[p.id]:(MIN[i]||0))","S.mins[p.id]!==undefined?S.mins[p.id]:(M0[i]||0))")
r('["Roster and lineup","nav","roster"],','["Roster and lineup","nav","roster"],["Rotations","nav","rot"],')
r("roster:rosterView,recruit:","roster:rosterView,rot:rotView,recruit:")
r('data-act="lineup">${custom?"Switch to auto":"Set my own"}</button></div>','data-act="lineup">${custom?"Switch to auto":"Set my own"}</button><button class="btn sm" data-act="nav" data-v="rot">Rotations</button></div>')
# setup and pad
r(' <div class="sm muted" style="margin-top:8px">Style</div>',' <div class="sm muted" style="margin-top:8px">Auto subs</div><div class="seg">${bt("subs","auto",UI.subs!=="me","On")}${bt("subs","me",UI.subs==="me","Off")}</div>\n <div class="sm muted" style="margin-top:8px">Style</div>')
r('else if(el.dataset.k==="gsp")arcGspSet(v);','else if(el.dataset.k==="gsp")arcGspSet(v);else if(el.dataset.k==="subs"){UI.subs=v;lsSet("hdSubs",v);}')
r("if(hit(3))arcSubAuto();if(hit(1))arcSubMenu(false);return;}","if(hit(3))arcSubAuto();if((hit(4)||hit(5))&&ARC.dm)arcSubTab(ARC.dm.tab==='rot'?'now':'rot');if(hit(1))arcSubMenu(false);return;}")
r("else if(/^(Escape|r|R)$/.test(e.key)&&!e.repeat)arcSubMenu(false);return;}","else if(e.key==='Tab'){arcSubTab(A.dm.tab==='rot'?'now':'rot');e.preventDefault();}else if(/^(Escape|r|R)$/.test(e.key)&&!e.repeat)arcSubMenu(false);return;}")
r("Pause and pick Substitutions to see","Pause and pick Subs and rotation to see")
r('At the line, hold ','Make a few in a row and a player heats up: a flame means his shots fall more, a bigger one means he is on fire. Miss a few and he gets an ice cube and shoots worse until he sees one go in. At the line, hold ')
s=s.replace("</style>",""".hti{vertical-align:-3px}.sb-tb button{min-width:92px}.sb-au{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:8px 0 2px;font-size:14px}.sb-au span{color:#b9c6df;font-size:13px;flex:1 1 240px}.sb-k{margin-top:8px}.rt-w{overflow-x:auto;margin:8px 0}.rt{border-collapse:separate;border-spacing:3px 3px;width:100%;min-width:560px;font-size:13px}.rt th{font-weight:600;font-size:11.5px;padding:2px;text-align:center;background:none;border:0;position:static}.rt td{padding:0;border:0;text-align:center;background:none}.rt .rt-n{text-align:left;white-space:nowrap;padding-right:8px;width:1%}.rt .rt-n b{font-size:14px}.rt .rt-n span{opacity:.75;font-size:12px}.rt .rt-m{font-weight:800;font-size:14px;width:34px}.rt-c{display:block;width:100%;min-width:32px;height:30px;border-radius:5px;border:2px solid rgba(140,160,190,.32);background:rgba(120,140,170,.10);cursor:pointer;padding:0}.rt-c.on{background:#e8a317;border-color:#e8a317}.rt-c:disabled{opacity:.35;cursor:default}.rt-c.rt-can{border-color:#3df08a;border-style:dashed}.rt-c.on.rt-can{border-style:solid;box-shadow:inset 0 0 0 2px #0f1a30}.rt-c.rt-sel{outline:3px solid #fff;outline-offset:0;box-shadow:0 0 0 5px #1d6fe0}.rt-c.rt-cur{outline:3px solid #3df08a;outline-offset:1px}.arc-dm .rt-c{height:25px}.arc-dm .rt th{padding:1px 2px}.rt-h{padding-left:9px!important}.rt-now{color:#ffbd1a}.rt-o .rt-n{opacity:.5}.rt-tip{font-weight:600;margin:10px 0 0;min-height:22px}.pm-r{min-height:44px}
</style>""",1)
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok rot")
