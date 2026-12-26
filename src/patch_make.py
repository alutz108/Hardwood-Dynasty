import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
# no more big words over the action; the small line at the bottom still says what happened
r('if(big){const m=document.getElementById("arcMsg");if(m){m.textContent=big;m.classList.remove("on");void m.offsetWidth;m.classList.add("on");}}','if(big){const m=document.getElementById("arcMsg");if(m)m.textContent=big;}')
r('.arc-msg.on{animation:arcmsg 1.1s ease-out}','.arc-msg{display:none}')
r('#fnC.on{opacity:.95;transform:none}','#fnC{display:none}')
# the pause after a make
r('A.state="dead";A.timer=A.gl?1.5:1.1;A.nx=1-q.team;A.mk9=s.foul?0:1;','A.state="dead";A.timer=arcMkT(q.team);A.mkH=0;A.nx=1-q.team;A.mk9=s.foul?0:1;')
r('if(A.timer<=0){const f=A.next;A.next=null;if(f)f();else arcInbound(1-A.off);}arcPhys(dt);return;}','if(A.timer<=0&&!arcMkHold(dt)){const f=A.next;A.next=null;if(f)f();else arcInbound(1-A.off);}arcPhys(dt);return;}')
r('A.state="inbound";A.timer=A.cls?1.25:.9;','A.state="inbound";A.timer=A.cls?(team===1?(A.prOn?1.75:1.55):1.25):.9;')
r('if(!A.prOn&&arcRunR(team)>.72)A.timer=.7;','if(!A.prOn&&arcRunR(team)>.72)A.timer=A.cls?1.0:.7;')
# a pressing team goes to its press, not back down the floor
r('const X=[[17,25],[29,25],[37,25],[43,25]][k],w=k?clamp(q.y-25,-9,9):0;','if(s.made&&arcWill(off)){const p=arcPressSpot(off,1-off,q);arcMove(q,mir(1-off,p[0]),p[1],spd*.85);return true;}const X=[[17,25],[29,25],[37,25],[43,25]][k],w=k?clamp(q.y-25,-9,9):0;')
k=s.index("function arcGetBack(q,s,spd){")
s=s[:k]+r'''/* after a basket: somebody has to get the ball out of the net, step out and look up */
function arcMkT(t){const A=ARC;if(!A.gl)return 1.4;if(!A.cls)return arcWill(t)?2.0:1.6;return (arcWill(t)?2.6:arcRunR(1-t)>.72?1.9:2.4)/Math.sqrt(GSPD[arcGsp()][1]);}
/* nobody throws it in before he is out of bounds, or before a press has had time to set up */
function arcMkHold(dt){const A=ARC,t=A.nx;if(!A.gl||!A.mk9||A.ft||A.ibs||t!==0&&t!==1)return false;A.mkH=(A.mkH||0)+dt;if(A.mkH>2.2)return false;const ib=A.P.find(q=>q.team===t&&q.i===3);if(Math.hypot(ib.x-mir(t,-1.2),ib.y-30)>2.5)return true;if(arcWill(1-t)){let far=0;A.P.forEach(q=>{if(q.team===t||q.dk)return;const s=arcPressSpot(1-t,t,q);if(arcWill(1-t)!=="face"&&Math.hypot(q.x-mir(t,s[0]),q.y-s[1])>5)far++;});if(far>1)return true;}return false;}
/* one button turns your press on or off while they take it out */
function arcPrWin(){const A=ARC;return !!A&&!A.ft&&!A.ibs&&(A.state==="dead"&&A.nx===1&&!!A.mk9||A.state==="inbound"&&A.off===1);}
function arcPrTog(){const A=ARC,D=A.d[0],on=!!arcWill(0);if(on){UI.prL=D.press;D.press="off";if(A.state==="inbound"){A.prOn=false;A.prC=null;}arcSay("Press off. Get back.");}else{if(D.press==="off")D.press=DPRESS[UI.prL]&&UI.prL!=="off"?UI.prL:"man";if(UI.pwhen==="trail")UI.pwhen="make";if(A.state==="inbound"){arcPrStart(1);A.timer=Math.max(A.timer,1.75);}else A.timer=Math.max(A.timer,1.2);arcSay(DPRESS[D.press][0]+". Stay up and pick them up!");}UI.dcall={...D};arcSfx("squeak");}
'''+s[k:]
_n=len(re.findall(r'else if\(off\)\{\s*if\(hits\("shoot"\)\)\{GP\.shoot=M\.shoot;A\.md9=mod;',s));assert _n==1,_n
s=re.sub(r'else if\(off\)\{(\s*if\(hits\("shoot"\)\)\{GP\.shoot=M\.shoot;A\.md9=mod;)',r'else if(arcPrWin()&&hits("dbl"))arcPrTog();else if(off){\1',s)
r('if(k==="i"&&!e.repeat)A.off===0?','if(k==="i"&&!e.repeat)arcPrWin()?arcPrTog():A.off===0?')
r('if(A.state==="inbound"&&A.off===0&&A.prOn&&!A.ibs){const e=.9-A.timer;','if(arcPrWin()){const on=arcWill(0),b=GP.use?gpAct("dbl"):"I";pill(on?`${DPRESS[on][0]}  ·  ${b}: off`:`${b}: press`,g.cw/2,g.chh-(lkDesk()?tvUp()+34:60),on?"rgba(8,12,20,.85)":"rgba(8,12,20,.7)",on?"#ffd675":"#dfe6f2",small?11:13);}\n if(A.state==="inbound"&&A.off===0&&A.prOn&&!A.ibs){const e=.9-A.timer;')
assert "arcPrWin()&&hits" in s
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok make")
