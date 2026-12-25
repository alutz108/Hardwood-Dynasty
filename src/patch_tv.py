import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("function arcAhead(q){");s=s[:i]+open("tv.js").read()+s[i:]
i=s.rindex("</style>",0,s.index("function arcAhead(q){"));s=s[:i]+open("tv.css").read()+s[i:]
r('<div class="arc-call" id="arcCall">Jump ball!</div></div>','<div class="arc-call" id="arcCall">Jump ball!</div><div id="tvb" class="tvb"></div></div>')
# keep it current
a='cv.className="arc-shot";cv.id="arcShot";';r(a,a+'A.tvI=setInterval(()=>{if(ARC!==A){clearInterval(A.tvI);return;}try{const e=document.getElementById("tvb");if(e&&!e.firstChild)tvBuild();else tvTick();}catch(x){if(!A.tvX){A.tvX=1;console.warn(x);}}},100);')
r("rcFlow(q,pts);crScore(q,pts);if(A.clock<=.05)","rcFlow(q,pts);crScore(q,pts);tvScored(q,pts);if(A.clock<=.05)")
# show graphics and replays wear the same network
r('INK="#0a0f1c",GOLD="#f5b52e",F=(f,px)','N9=tvNow(),INK=N9.ink,GOLD=N9.ac,F=(f,px)')
r('box(x,y,40,30,GOLD,6);tx("HD",x+22,y+16,"h",21,INK,"center");box(x+44,y,150,30,"rgba(10,15,28,.88)",6);tx("HARDWOOD GAMEDAY",x+56,y+16,"o",15,"#fff","left",134);','c.font=F("h",19);const w9=c.measureText(N9.n).width+26;box(x,y,w9,30,GOLD,6);tx(N9.n,x+w9/2+3,y+16,"h",19,INK,"center");box(x+w9+4,y,104,30,"rgba(10,15,28,.88)",6);tx(S0.rc?"GAME RECAP":"GAMEDAY",x+w9+16,y+16,"o",15,"#fff","left",88);')
r("c.fillStyle='rgba(8,12,20,.85)';c.fillRect(18,18,118,34);c.fillStyle='#ff4336';c.beginPath();c.arc(36,35,6,0,7);c.fill();c.fillStyle='#fff';c.font=g3Font(900,20);c.textAlign='left';c.textBaseline='middle';c.fillText('REPLAY',50,36);",
"{const N9=tvNow();c.textBaseline='middle';c.textAlign='left';c.font=g3Font(900,20);const w1=c.measureText(N9.n).width+28;c.fillStyle=N9.ac;c.beginPath();c.moveTo(26,18);c.lineTo(26+w1,18);c.lineTo(18+w1,52);c.lineTo(18,52);c.fill();c.fillStyle=N9.ink;c.fillText(N9.n,35,36);c.fillStyle='rgba(8,12,20,.88)';c.beginPath();c.moveTo(30+w1,18);c.lineTo(136+w1,18);c.lineTo(128+w1,52);c.lineTo(22+w1,52);c.fill();c.fillStyle='#fff';c.fillText('REPLAY',42+w1,36);}")
i=s.index("to skip':'Tap or press any key to skip'");j=s.index("if(g.fade>0){",i);k=s.index("}return;}",j);s=s[:j]+"if(g.fade>0)tvWipe(c,g);"+s[k+1:]
# prompts sit above whichever scorebug is up
r('g.chh-(lkDesk()?132:34),"#ffbd1a"','g.chh-(lkDesk()?tvUp()+8:34),"#ffbd1a"')
r('g.chh-(lkDesk()?122:30)','g.chh-(lkDesk()?tvUp()-2:30)')
r('g.chh-(lkDesk()?124:34)','g.chh-(lkDesk()?tvUp():34)')
r('g.chh-(lkDesk()?96:sm?205:70)','g.chh-(lkDesk()?tvUpL(96):sm?205:70)')
r('g.cw<600?92:lkDesk()?196:78','g.cw<600?92:lkDesk()?tvUpL(196):78')
r("if(g.fade>0){c.globalAlpha=1;c.fillStyle=`rgba(4,6,12,${Math.min(1,g.fade)})`;c.fillRect(0,0,g.cw,g.chh);}return;}","if(g.fade>0)tvWipe(c,g);return;}")
r("if(g.fade>0){c.fillStyle=`rgba(4,6,12,${Math.min(1,g.fade)})`;c.fillRect(0,0,g.cw,g.chh);}","if(g.fade>0)tvWipe(c,g);")
# a wipe for replays and the show, a plain dip to black for everything else
r("g.rpL=g.t;g.fade=1;","g.rpL=g.t;g.fade=1;g.wp9=1;")
r("g.rp=null;g.fade=1;","g.rp=null;g.fade=1;g.wp9=1;")
r("A.gl.bp=null;A.gl.fade=1;}","A.gl.bp=null;A.gl.fade=1;A.gl.wp9=1;}")
# the rotations table's style was also hitting the record in the header, which made phones 725px wide
r(".rt{border-collapse:separate","table.rt{border-collapse:separate")
# your pick
r('{t:"Graphics",v:g3HQ()?','{t:"TV broadcast",v:tvPref()==="auto"?`Auto: ${TVN[tvKey()].f}`:TVN[tvPref()].f,s:TVN[tvKey()].d,off:!G,lr:d=>tvSet(d)},{t:"Graphics",v:g3HQ()?')
r('else if(el.dataset.k==="voice"){','else if(el.dataset.k==="tv"){UI.tv9=v;lsSet("hdTv",v);}else if(el.dataset.k==="voice"){')
r(' <button class="btn pri tipoff" data-act="arcgo"',' <div class="sm muted" style="margin-top:8px">TV broadcast</div><div class="seg" style="flex-wrap:wrap">${bt("tv","auto",tvPref()==="auto","Auto")}${Object.keys(TVN).map(x=>bt("tv",x,x===tvPref(),TVN[x].f)).join("")}</div><p class="sm">${(()=>{const p=tvPref(),k=p==="auto"?tvAuto(g,UI.kit==="c"):p;return `${p==="auto"?`Tonight on <b>${TVN[k].f}</b>. `:""}${TVN[k].d} Shows on a computer.`;})()}</p>\n <button class="btn pri tipoff" data-act="arcgo"')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok tv")
