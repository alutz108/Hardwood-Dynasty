import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
i=s.index("function gpGame(");j=s.index("/* menus: D-pad or left stick moves",i);s=s[:i]+open("padmap.js").read()+s[j:]
# sticks, triggers, live picture, remap capture
r("B=p.buttons.map(b=>b.pressed||b.value>.45)","B=p.buttons.map((b,i)=>i===6||i===7?(b.value>.3||b.pressed&&!b.value):b.pressed||b.value>.45)")
r("if(ARC&&!ARC.result)gpGame(hit,B,lx,ly,rx,ry);","if(GP.wait&&gpWait(B)){GP.prev=B;return;}gpLive(B,p);if(ARC&&!ARC.result){const a=padStick(p.axes[0],p.axes[1]);gpGame(hit,B,a[0],a[1],rx,ry);}")
r("document.addEventListener(\"click\",e=>{const el=e.target.closest&&e.target.closest(\"[data-act]\");if(!el)return;const a=el.dataset.act;if(a===\"gphelp\")gpHelp();","document.addEventListener(\"click\",e=>{const el=e.target.closest&&e.target.closest(\"[data-act]\");if(!el)return;const a=el.dataset.act;if(a===\"gphelp\"){UI.gpRet=el.dataset.v===\"setup\";UI.gpT=\"lay\";gpHelp();}")
r('data-act="gphelp" style="width:100%;margin-top:8px">🎮 Use a PS5 controller','data-act="gphelp" data-v="setup" style="width:100%;margin-top:8px">🎮 Controller: ${PAD.p==="my"?"My layout":PAD_PRE[PAD.p][0]}. See or change the buttons')
r('PRESS ${GP.use?gpName("x"):"PASS"}','PRESS ${GP.use?gpAct("pass"):"PASS"}',2) if s.count('PRESS ${GP.use?gpName("x"):"PASS"}')==2 else r('PRESS ${GP.use?gpName("x"):"PASS"} TO INBOUND','PRESS ${GP.use?gpAct("pass"):"PASS"} TO INBOUND')
if 'AND PRESS ${GP.use?gpName("x")' in s: r('AND PRESS ${GP.use?gpName("x")','AND PRESS ${GP.use?gpAct("pass")')
r('"PlayStation controller connected":"Controller connected");','"PlayStation controller connected":"Controller connected");try{if(!localStorage.getItem("hdPadN")){localStorage.setItem("hdPadN","1");if(PAD.p==="ncaa")setTimeout(()=>toast(`New buttons: ${gpBn(5)} sprints, ${gpBn(4)} is the icon pass. See Controls to change them.`),2600);}}catch(x){}')
r('||Math.hypot(lx,ly)>.45){gpMode(true)','||Math.hypot(lx,ly)>.45||Math.hypot(rx,ry)>.6){gpMode(true)')
# pause screen
r('c.font=g3Font(900,44);c.textAlign="center";c.textBaseline="middle";c.fillText("PAUSED",g.cw/2,g.chh/2);if(GP.use){c.font=g3Font(700,16);c.fillText(`${gpName("opt")} to resume · ${gpName("o")} to quit`,g.cw/2,g.chh/2+38);}','c.textAlign="center";c.textBaseline="middle";if(!GP.use||!gpPauseHud(c,g)){c.fillStyle="#fff";c.textAlign="center";c.font=g3Font(900,44);c.fillText("PAUSED",g.cw/2,g.chh/2);}')
# fadeaway / floater
r("if(A.ball.h===me&&A.state===\"live\"){const dx=rimOf(0)-me.x","if(A.ball.h===me&&A.state===\"live\"&&!(A.md9&&Math.hypot(rimOf(0)-me.x,25-me.y)>3.6)){const dx=rimOf(0)-me.x")
r("if(me.post){me.fade=1;const L=","if(me.post||A.md9){me.fade=1;const L=")
r("con=arcContest(q)+(q.post?1.2:0)","fd9=q.team===0&&A.md9&&!q.post&&!fin&&!lob,con=arcContest(q)+(q.post?1.2:fd9?1.0:0)")
r("const p=base*1.12*(kind===\"dunk\"","if(fd9)base*=.92;if(q.team===0)A.md9=false;const p=base*1.12*(kind===\"dunk\"")
# walk it up, box out
r("(q.post?.55:tb?(A.cls?1.25:1.31):1)","(q.post?.55:tb?(A.cls?1.25:1.31):A.walk&&A.off===0?.5:1)")
r("arcExtras(dt);if(A.state==='dead')return;","if(tb||A.off!==0)A.walk=false;arcExtras(dt);if(A.state==='dead')return;")
r("if(q===me&&arcLock(q,dt))return;","if(q===me&&(arcLock(q,dt)||arcBoxOut(q,dt)))return;")
# keyboard matches
r('if(k==="c"&&!e.repeat)arcCam();','if(k==="c"&&!e.repeat)arcCam();if(k==="x"&&!e.repeat)A.off===0?arcWalk():arcBoxBtn();if(k==="z"&&!e.repeat)arcHelpSw();')
s=s.replace("</style>",""".padbox{overflow-x:auto;margin:6px 0}.padsvg{display:block;width:100%;min-width:600px;height:auto;color:var(--ink)}.padsvg .pc{fill:var(--surface2);stroke:var(--line);stroke-width:2}.padsvg .pbn circle,.padsvg .pbn rect{fill:var(--surface);stroke:var(--muted);stroke-width:1.5}.padsvg .pbn text{fill:var(--ink);font:700 12px sans-serif}.padsvg .pbn.on circle,.padsvg .pbn.on rect{fill:var(--amber,#f2a900);stroke:var(--amber,#f2a900)}.padsvg .pbn.on text{fill:#14181f}.padsvg .pk{fill:none;stroke:var(--muted);stroke-width:1.2;opacity:.6}.padsvg .pl{fill:var(--ink);font-size:13px;font-weight:600}.padsvg .pb{fill:var(--amber,#b87900);font-weight:800}
.padx{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:14px;border-top:1px solid var(--line);padding-top:10px}.padx>b{flex-basis:100%}.padh{font-weight:800;margin:14px 0 6px}.padg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:6px}.padr{display:flex;align-items:center;justify-content:space-between;gap:10px;text-align:left;background:var(--surface2);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:8px 10px;font:inherit;font-size:14px;cursor:pointer;min-height:44px}.padr i{display:block;font-style:normal;color:var(--muted);font-size:12.5px;line-height:1.3}.padr em{font-style:normal;font-weight:800;white-space:nowrap;border:1px solid var(--line);border-radius:5px;padding:4px 9px;background:var(--surface)}.padr.w em{background:var(--amber,#f2a900);color:#14181f}
</style>""",1)
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok padmap")
