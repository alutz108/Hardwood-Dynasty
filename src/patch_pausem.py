import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
i=s.index("function arcFeelBtn(");s=s[:i]+open("pausem.js").read()+s[i:]
# pause, quit, menus
r('document.getElementById("arcPause").onclick=()=>{A.paused=!A.paused;document.getElementById("arcPause").textContent=A.paused?"Resume":"Pause";};','document.getElementById("arcPause").onclick=()=>arcPM(!A.paused);')
r('document.getElementById("arcQuit").onclick=()=>{A.paused=true;arcEndScreen(true);};','document.getElementById("arcQuit").onclick=()=>arcPM(true,"quit");')
r(' if(A.paused||A.intro>0||A.show||A.showW)return;if(!A.dm){A.dm={r:0};',' if(A.paused&&!A.pmR||A.intro>0||A.show||A.showW)return;if(!A.dm){A.dm={r:0};')
r('if(A.ibs&&A.ibs.team===0){A.dm.o=1;','if(A.ibs&&A.ibs.team===0&&!A.dm.fd){A.dm.o=1;')
r('["ArrowUp","ArrowDown","ArrowLeft","ArrowRight","Shift"].forEach(k=>A.keys[k]=false);arcLabels();return;}','["ArrowUp","ArrowDown","ArrowLeft","ArrowRight","Shift"].forEach(k=>A.keys[k]=false);arcLabels();if(A.pmR)arcPM(true);return;}')
r("if(A.dm&&A.dm.sub)A.dm=null;A.keys={};A.joy={x:0,y:0,on:false};gpLet();return;}","if(A.dm&&A.dm.sub)A.dm=null;A.keys={};A.joy={x:0,y:0,on:false};gpLet();if(A.pmR)arcPM(true);return;}")
r("function arcCallPlay(k){const A=ARC;arcDMenu(false);","function arcCallPlay(k){const A=ARC;if(A.pmR)arcPM(false);else arcDMenu(false);")
r("function arcIbPick(k){const A=ARC;arcDMenu(false);","function arcIbPick(k){const A=ARC;if(A.pmR)arcPM(false);else arcDMenu(false);")
# keyboard
r("A.kd=e=>{if(!ARC)return;","A.kd=e=>{if(!ARC||A.result)return;if(A.pm){arcPMKey(e);return;}if(e.key==='Escape'&&!e.repeat&&!A.dm){arcPM(true);e.preventDefault();return;}")
# controller: Options opens and closes it. Circle only ever goes back
r('if(hit(9)){document.getElementById("arcPause").click();}','if(hit(9)){gpLet();A.aDown=0;arcPM(!A.paused);return;}\n if(A.pm){gpLet();const t=performance.now(),v=Math.abs(ly)>.55?(ly>0?"d":"u"):Math.abs(lx)>.65?(lx>0?"r":"l"):"";if(v&&(v!==GP.pv||t>GP.pt)){GP.pt=t+(v===GP.pv?150:380);arcPMNav(v);}GP.pv=v;if(!A.pm)return;if(hit(12))arcPMNav("u");if(hit(13))arcPMNav("d");if(hit(14))arcPMNav("l");if(hit(15))arcPMNav("r");if(hit(0))arcPMNav("ok");else if(hit(1))arcPMNav("back");return;}')
r('if(hit(2)){arcSubMenu(true);return;}if(hit(1))document.getElementById("arcQuit").click();return;}','return;}')
r("if(A.paused&&!A.result){c.fillStyle=\"rgba(4,6,12,.55)\"","if(A.paused&&!A.result&&!A.pm&&!A.dm){c.fillStyle=\"rgba(4,6,12,.55)\"")
r("g3Draw(run||rp?dt:0)","g3Draw(run||rp||A.pmC>now&&!A.result?dt:0)")
r(' · ${gpName("s")} substitutions · ${gpName("o")} to quit',"",2)
r("Pause and press ${n(\"s\")} to see energy and fouls and make subs, or let your staff do it.","Pause and pick Substitutions to see energy and fouls and make changes, or let your staff do it.")
# possessions, for stretching the stats
r("function arcFatigue(dt){const A=ARC;if(!A.ros)return;","function arcFatigue(dt){const A=ARC;if(!A.ros)return;if(A.state==='live'&&A.ball.h&&A.pz!==A.off){A.pz=A.off;(A.pzN=A.pzN||[0,0])[A.off]++;}")
# the final
r("const A=ARC;if(!A)return;A.result=1;const u=A.u,o=A.o,mine=","const A=ARC;if(!A)return;A.result=1;arcPMHide();{const x=document.querySelector('.arc-end');if(x)x.remove();}const short=!quit&&A.mins<20;if(!quit){if(!A.fg9)A.fg9={a:arcSnap()};if(short&&!A.fg9.f)A.fg9.f=arcStretch(A.fg9.a);arcSnapSet(short&&arcFullOn()?A.fg9.f:A.fg9.a);arcTos();}const u=A.u,o=A.o,mine=")
r('The rest was simulated.</p>`:""}','The rest was simulated.</p>`:short?`<p class="sm">${arcFullOn()?`You played it to <b>${A.fg9.a.sc[0]}-${A.fg9.a.sc[1]}</b> in ${A.mins} minute halves. This is that game over a full 40 minutes.`:`Score and stats exactly as you played it, in ${A.mins} minute halves.`} <button class="btn sm" id="arcFG">${arcFullOn()?"Use the score as played":"Stretch it to a full game"}</button></p>`:""}')
r('document.getElementById("arcToss").onclick=','if(short)document.getElementById("arcFG").onclick=()=>{UI.full9=!arcFullOn();lsSet("hdFull",UI.full9?"1":"0");arcEndScreen(false);};\n document.getElementById("arcToss").onclick=')
# setup screen
r('"Real college length. Plan on close to an hour. Quit any time and the rest is simmed."','"Real college length. Plan on about an hour."')
r(' <div class="sm muted" style="margin-top:8px">Feel</div>',' ${m<20?`<div class="sm muted" style="margin-top:8px">Final stats</div><div class="seg">${bt("full","1",arcFullOn(),"Full 40 minute game")}${bt("full","0",!arcFullOn(),"As played")}</div><p class="sm">${arcFullOn()?"Play a short game and the final score and stats are stretched to a full college game for your season.":"A short game goes in your season with short game scores."}</p>`:""}<div class="sm muted" style="margin-top:8px">Game speed</div><div class="seg">${Object.keys(GSPD).map(k=>bt("gsp",k,k===arcGsp(),GSPD[k][0])).join("")}</div>\n <div class="sm muted" style="margin-top:8px">Style</div>')
r('else if(el.dataset.k==="kit")UI.kit=v;','else if(el.dataset.k==="kit")UI.kit=v;else if(el.dataset.k==="gsp")arcGspSet(v);else if(el.dataset.k==="full"){UI.full9=v==="1";lsSet("hdFull",v);}')
r('"The other team works the shot clock more.`','"`',0)
r('`${m*2} minutes of game clock. The other team works the shot clock more.`','`${m*2} minutes of game clock.`')
r(">Feel: ${AFEEL[arcFeel()][0]}<",">Style: ${AFEEL[arcFeel()][0]}<")
r('b.textContent="Feel: "','b.textContent="Style: "');r('+" feel.")','+" style.")')
s=s.replace("</style>",""".pm{position:absolute;inset:0;z-index:20;background:linear-gradient(90deg,rgba(4,8,16,.88),rgba(4,8,16,.35) 62%,rgba(4,8,16,.15));display:flex;align-items:center;padding:14px clamp(10px,5vw,70px)}.pm-in{width:min(470px,100%);max-height:100%;overflow:auto;color:#fff}.pm-in.wide{width:min(900px,100%)}.pm-h{display:flex;justify-content:space-between;align-items:flex-end;border-left:6px solid var(--t);padding:2px 0 2px 12px;margin-bottom:12px}.pm-h>b{font-size:34px;line-height:1.05}.pm-h span{font-size:13.5px;color:#c9d5e8;text-align:right;line-height:1.35}.pm-r{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:48px;padding:6px 14px;margin:4px 0;background:rgba(18,30,54,.94);border:2px solid transparent;border-radius:6px;cursor:pointer}.pm-r.on{border-color:#ffbd1a;background:#223a68}.pm-r.dim{opacity:.45;cursor:default}.pm-r.bk{margin-top:12px}.pm-t b{display:block;font-size:18px;line-height:1.2}.pm-t small{display:block;font-size:13px;color:#b5c3da;line-height:1.3;margin-top:1px}.pm-v{display:flex;align-items:center;gap:4px;white-space:nowrap}.pm-v em{font-style:normal;font-weight:700;font-size:15px;color:#ffd479;min-width:84px;text-align:center}.pm-v i{font-style:normal;font-size:22px;line-height:1;padding:6px 9px;border-radius:5px;color:#fff}.pm-v i:hover{background:#36507f}.pm-f{font-size:13px;color:#d5dff0;margin-top:10px;padding:8px 14px;background:rgba(8,14,26,.92);border-radius:6px}.pm-c{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:4px 26px;background:rgba(18,30,54,.94);border-radius:6px;padding:12px 16px}.pm-k{display:block;font-size:17px;color:#ffbd1a;margin-bottom:4px}.pm-c p{display:grid;grid-template-columns:130px 1fr;gap:8px;margin:2px 0;font-size:13.5px;line-height:1.3}.pm-c span{color:#d5dff0}
</style>""",1)
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok pausem")
