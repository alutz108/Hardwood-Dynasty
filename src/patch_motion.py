# L1 runs your offense. Five styles, five different motions, and every coach has his favorites. One tap keeps it flowing until you attack
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r(""" pnr:{n:"High screen",d:"Four""",""" /* ---- motion offense: everybody touches it. pass, screen away, curl */
 mof1:{n:"Screen away",ph:[
  {m:{d:[74,-13.5,1.08],c:[76.5,-19.4,.9],e:[86.6,8.6,.9],a:[75.5,19,.9]},w:"d",to:1.7},
  {m:{d:[74,-13.5,.5,"s","c"],c:[[71.5,-9.5,1.2],[79,-.5,1.28],[87,1.2,1.32]],a:[70.5,15.5,.8]},rd:"c",w:"c",to:2.2},
  {m:{d:[66.8,-8,1.1],c:[[90.2,-8,1.05],[88,-21.8,1.05]],e:[84.4,8.8,.7],a:[74,18,.7]},rd:"dec",to:2.0}]},
 /* ---- pace and space: five out, empty lane, everything ends in a three */
 mos1:{n:"Cut and fill",ph:[
  {m:{a:[73.4,18.2,1.05],c:[88,-22.4,1.05],d:[73.2,-18,1.05],e:[66.2,-7.5,1.05]},w:"ad",to:1.8},
  {m:{a:[[80.5,9.5,1.32],[87.2,-1.5,1.38]],d:[70.5,-15,.8],e:[66,-5,.6]},rd:"a",w:"a",to:1.7},
  {m:{a:[[90.2,-10,1.05],[88.4,-22.5,1.08]],c:[74.2,-18.8,1.12],d:[66.8,-8.5,1.08],e:[72.4,17.6,1.12]},rd:"cde",to:2.4}]},
 mos2:{n:"Flare screen",ph:[
  {m:{a:[66.2,-5.5,1.08],d:[70.8,-12.4,1.12],c:[88,-22.4,1.05],e:[88.2,22.3,1.0]},w:"ad",to:1.9},
  {m:{d:[70.8,-12.4,.5,"s","a"],a:[[68.4,-16.4,1.26],[74.8,-19.6,1.2]],c:[88.4,-22.4,.6]},rd:"ac",w:"a",to:2.0},
  {m:{d:[[78,-6,1.2],[87.2,-2,1.26]],e:[78,19.9,1.05]},rd:"dae",to:1.8}]},
 mos3:{n:"Hammer",ph:[
  {m:{e:[82.6,-17.2,1.1],c:[74.6,-18.8,1.05],a:[88,22.4,1.1],d:[67.4,-9,1.05]},w:"ec",to:1.9},
  {m:{e:[82.6,-17.2,.5,"s","c"],c:[[82.4,-20.8,1.24],[88.5,-22.5,1.2]],d:[66,-5,.7]},rd:"ca",w:"c",to:2.0},
  {m:{e:[[88.6,-10,1.1],[87.4,-4.5,1.1]],d:[70.5,-14.6,1.05],a:[80,20.6,1.0]},rd:"ecd",to:1.7}]},
 mos4:{n:"Ghost screen",ph:[
  {m:{d:[70.4,7.5,1.22],a:[88,22.4,1.12],c:[73.6,-18.2,1.05],e:[89.8,-12,1.0]},w:"d",to:1.6},
  {m:{d:[[69,13,1.3],[73.2,18.3,1.26]],c:[69.6,-13.4,.9]},rd:"da",w:"d",to:1.7},
  {m:{a:[[84,16,1.25],[87,4,1.34]],d:[70.6,15.8,.8],c:[66.4,-6.8,.95],e:[89,-13.5,.6]},rd:"adc",to:1.8}]},
 mos5:{n:"Stagger away",ph:[
  {m:{a:[88,-21.8,1.12],d:[81.5,-15.6,1.08],e:[75,-12,1.08],c:[88,22.4,1.05]},w:"ade",to:2.1},
  {m:{d:[81.5,-15.6,.5,"s","a"],e:[75,-12,.5,"s","a"],a:[[80.4,-19.2,1.24],[72.6,-15.6,1.24],[66,-5,1.18]]},rd:"ac",w:"a",to:2.8},
  {m:{e:[[81,-5,1.2],[87.2,-1.5,1.24]],d:[88.2,-22.3,1.1],a:[66,-6,.5]},rd:"aed",to:1.7}]},
 /* ---- run and gun: corners full, lane open, everything at a sprint */
 mor1:{n:"Open the lane",ph:[
  {m:{a:[88.2,22.5,1.26],c:[88.2,-22.5,1.26],d:[72.2,-17.6,1.2],e:[90,-11.8,1.2]},w:"ac",to:1.5},
  {m:{d:[[79,-9.5,1.36],[87,-1.4,1.42]],e:[90,-13,.8]},rd:"dac",w:"d",to:1.6},
  {m:{d:[[90.2,8,1.15],[90,13.5,1.1]],c:[[80,-20,1.25],[70.6,-14.8,1.22]],a:[86.6,22.4,.6]},rd:"cad",to:1.9}]},
 mor2:{n:"Drag screen",ph:[
  {m:{a:[88.2,22.5,1.26],c:[88.2,-22.5,1.26],d:[70.6,-15.6,1.18],e:[70.8,4,1.34]},w:"e",to:1.4},
  {pr:"e",m:{},rd:"acd",to:5}]},
 mor3:{n:"Rim run",ph:[
  {m:{e:[74.4,3.5,1.24],d:[69.4,-13.4,1.18],a:[88.2,22.5,1.26],c:[88.2,-22.5,1.26]},w:"e",to:1.5},
  {m:{e:[[83,3.6,1.42],[87.6,1.2,1.42]]},rd:"eac",w:"e",to:1.3},
  {m:{e:[88.6,-8.8,1.0],a:[[82,20.4,1.24],[72.8,17.6,1.22]],d:[74.6,-18.8,1.1]},rd:"ade",to:1.8}]},
 mor4:{n:"Loop up",ph:[
  {m:{a:[[82,20.8,1.26],[71.4,16.6,1.28]],c:[[82,-20.8,1.26],[70,-14,1.28]],e:[89.8,11.5,1.15],d:[88.2,-22.5,1.24]},w:"ac",rd:"ac",to:2.0},
  {m:{c:[[78,-4,1.38],[87.2,1,1.42]],d:[[80,-20.4,1.24],[71,-15.2,1.22]],a:[74.8,19,.9]},rd:"cad",w:"c",to:1.8},
  {m:{c:[[90.2,-9,1.15],[88.2,-22.4,1.18]],e:[88,22.4,1.12]},rd:"dac",to:1.6}]},
 /* ---- post-centric: get the big man deep, then play off him */
 mop1:{n:"High-low",ph:[
  {m:{d:[75.4,4.2,1.12],e:[87.4,-7.8,.95],a:[77.5,19.8,.95],c:[72.4,-17.6,.9]},w:"de",to:1.9},
  {m:{e:[[86.2,-.6,1.2],[85,2.6,1.05]],d:[75.4,4.2,.4]},rd:"ed",to:2.3,hold:1},
  {m:{e:[84.4,8.4,1.0],d:[80,-8.4,1.0],c:[68.4,-10.5,.8]},rd:"edc",to:1.9}]},
 mop2:{n:"Small for big",ph:[
  {m:{e:[86.6,-9.4,.95],c:[85.4,-2.4,1.2],d:[74.6,-6.4,.95],a:[78,20.2,.95]},w:"ce",to:1.9},
  {m:{c:[85.4,-2.4,.5,"s","e"],e:[[88.7,-.6,1.14],[84.6,8.4,1.24]]},rd:"e",w:"e",to:2.1},
  {m:{d:[80,-6.2,1.08,"s","c"],c:[[80.4,-10,1.16],[67,-7.4,1.22]],e:[83.8,8.7,.5]},rd:"ec",to:2.4}]},
 mop3:{n:"Post and split",ph:[
  {m:{e:[84,8.6,1.18],a:[88,22.4,1.0],d:[72.6,-9.5,1.0],c:[67.6,-6,.95]},w:"e",to:1.9},
  {m:{d:[71.6,-7,.6,"s","c"],c:[[76,-3,1.2],[87.2,-3.4,1.3]],e:[83.6,8.8,.4]},rd:"ec",w:"c",to:2.1},
  {m:{c:[[90,-12,1.0],[88,-22.2,1.0]],d:[66.6,-6.4,1.0],e:[83.4,8.9,.4]},rd:"edc",to:2.0}]},
 mop4:{n:"Double block",ph:[
  {m:{e:[84.4,8.4,1.1],d:[84.8,-8.4,1.1],a:[76,19.4,.95],c:[72,-17.6,.95]},w:"ed",to:1.9},
  {m:{e:[[88.2,2,1.0],[85.2,-8,1.1]],d:[[82,-1,1.15],[76,5.2,1.18]],a:[87.8,22.2,.9]},rd:"de",w:"d",to:2.0},
  {m:{e:[[86,-1,1.18],[85,3.4,1.0]],d:[75.8,4.6,.4]},rd:"ed",to:2.0,hold:1}]},
 /* ---- grind it out: slow feet, hard screens, screen the screener */
 mog1:{n:"Wide pin-downs",ph:[
  {m:{d:[80.6,-15,.92],e:[80.6,15,.92],c:[88.2,-17.4,.85],a:[88.2,17.4,.85]},w:"deac",to:2.6},
  {m:{d:[80.6,-15,.4,"s","c"],e:[80.6,15,.4,"s","a"],c:[[79.4,-18.6,1.1],[70.4,-15.4,1.1]],a:[[79.4,18.6,1.1],[72,17,1.1]]},rd:"ac",w:"ac",to:2.8},
  {m:{d:[86.4,-7.4,.95],e:[85.6,7.8,.95]},rd:"eda",to:1.9}]},
 mog2:{n:"Flex",ph:[
  {m:{c:[88,-20.6,.88],e:[85.2,-9.4,.95],d:[73.6,-7.4,.85],a:[73,17.8,.85]},w:"ec",to:2.4},
  {m:{e:[85.2,-9.4,.4,"s","c"],c:[[90.2,-8.4,1.12],[87.2,4.8,1.16]]},rd:"c",w:"c",to:2.4},
  {m:{d:[80.4,-7.6,1.0,"s","e"],e:[[79.8,-11,1.05],[74,-8,1.05]],c:[[89.6,14,.9],[88,21.9,.9]]},rd:"ec",to:2.6}]},
 mog3:{n:"Floppy",ph:[
  {m:{a:[88.2,0,.98],d:[82.6,-11.6,.92],e:[83.2,11,.92],c:[70.2,-15.6,.8]},w:"ade",to:2.6},
  {m:{d:[82.6,-11.6,.4,"s","a"],a:[[87.4,-13.6,1.12],[79.6,-18.6,1.16],[73.6,-18.2,1.1]],c:[66.6,-5,.85],e:[84.4,8.6,.6]},rd:"ae",w:"a",to:2.8},
  {m:{d:[86.8,-5.6,1.0],e:[84,8.8,.5]},rd:"dea",to:1.7}]},
 mog4:{n:"Back screen",ph:[
  {m:{d:[74.8,8,.95],a:[70,17,.88],e:[87,-8.8,.88],c:[71,-17.2,.85]},w:"da",to:2.3},
  {m:{d:[74.8,8,.4,"s","a"],a:[[76.6,12,1.12],[86,7.8,1.18]]},rd:"a",w:"a",to:2.2},
  {m:{d:[[70,1,1.0],[68.2,-6.4,1.0]],a:[85.2,8.2,.5],c:[76,-19.2,.85],e:[88.2,-9.4,.5]},rd:"ad",to:2.0}]},
 pnr:{n:"High screen",d:"Four""")
# a screener knows who he's screening for
r("return [mir(p.t,m[0]),25+p.sg*m[1],m[2]||.95,m[3]];}","return [mir(p.t,m[0]),25+p.sg*m[1],m[2]||.95,m[3],m[4]];}")
r("let [x,y,v,act]=s;","let [x,y,v,act,fr9]=s;")
r('const tg=p.R[p.k==="flex"&&p.ph>=2?"e":','const tg=p.R[fr9||(p.k==="flex"&&p.ph>=2?"e":')
r('p.k==="mo2"?"c":p.k==="mo5"?"e":"a"],','p.k==="mo2"?"c":p.k==="mo5"?"e":"a")],')
# which ones belong to whom, and who on the floor makes each one worth running
r("function moRun(t,quiet){","""const MOS={mot:["mo1","mo2","mo3","mo4","mof1"],spc:["mos1","mos2","mos3","mos4","mos5"],run:["mor1","mor2","mor3","mor4"],post:["mo5","mop1","mop2","mop3","mop4"],slow:["mog1","mog2","mog3","mog4"]},MOZ={over:{spc:8,run:5,post:-4},hilo:{post:9,mot:3,spc:-4},zscr:{slow:5,spc:3,mot:2}},MOC={mot:4,spc:3,run:3,post:3,slow:4};
function moFit(k,R9,D,t){const r=q=>q.r,{h,a,c,d,e}=R9,dy=ARC.d[1-t].set==="deny",pk=ARC.d[1-t].set==="pack",cl=D(a)<3.6?5:-3;return ({mo1:()=>r(e).fin*.6+r(c).thr*.4+3,mo2:()=>r(c).thr+r(d).idf*.08-3,mo3:()=>(r(a).spd+r(a).fin)/2+(dy?14:0)+cl,mo4:()=>(r(d).pas+r(d).mid)/2+(h.i>=3?-16:4),mo5:()=>r(e).fin+arcMQ(e).b*8-3,mof1:()=>(r(c).fin+r(c).spd)/2+1,
 mos1:()=>(r(a).spd+r(c).thr)/2+cl*.6,mos2:()=>r(a).thr+(pk?5:0),mos3:()=>r(c).thr+1,mos4:()=>r(d).thr+3,mos5:()=>r(a).thr+(pk?4:-1),mor1:()=>(r(h).drb+r(h).fin)/2+(pk?-4:3),mor2:()=>(r(h).drb+Math.max(r(e).dnk,r(e).thr))/2+3,mor3:()=>r(e).dnk*.7+r(e).spd*.3+2,mor4:()=>(r(c).spd+r(a).thr)/2,
 mop1:()=>r(e).fin*.7+r(d).pas*.3+2,mop2:()=>r(e).fin*.7+r(c).thr*.3+1,mop3:()=>r(e).fin+arcMQ(e).b*8,mop4:()=>(r(e).fin+r(d).fin)/2+2,mog1:()=>(r(a).thr+r(c).thr)/2,mog2:()=>(r(c).fin+r(e).mid)/2+2,mog3:()=>r(a).thr,mog4:()=>(r(a).fin+r(d).mid)/2+2}[k]||(()=>60))();}
/* every coach leans on two of them */
function moFav(c,sy){return (MOS[sy]||MOS.mot).slice().sort((a,b)=>ctH(c,b)-ctH(c,a)).slice(0,2);}
function moCo(t){return t.id===S.user?{fn:S.coach.name}:t.coach||{};}
function moTxt(t){const sy=OMAP[styleOf(t).off]||"mot",F=moFav(moCo(t),sy).map(k=>PLAYS[k].n.toLowerCase());return F.join(" and ");}
function moRun(t,quiet,pick9){""")
r('<div style="margin-top:6px">${esc(ctWhat(o))}</div></div>','<div style="margin-top:6px">${esc(ctWhat(o))}</div><div class="muted" style="margin-top:4px">In their motion, watch for the ${esc(moTxt(o))}.</div></div>')
r('<div class="sm muted">${OFFS[s.off]}</div>','<div class="sm muted">${OFFS[s.off]} Tap L1 in a game and your team runs: ${esc((MOS[OMAP[s.off]]||MOS.mot).map(k=>PLAYS[k].n.toLowerCase()).join(", "))}. You lean on the ${esc(moTxt(T(S.user)))}.</div>')
i=s.index('const L=["over","hilo","zscr"].map(k=>[k,arcFit(t,k,h)+(A.moL===k?-12:0)])')
r('const L=["over","hilo","zscr"].map(k=>[k,arcFit(t,k,h)+(A.moL===k?-12:0)])','const L=["over","hilo","zscr"].map(k=>[k,arcFit(t,k,h)+(MOZ[k][arcSys(t)]||0)+(A.moL===k?-12:0)])')
i=s.index("R9=moCast(t,h,sg),dy=A.d[1-t].set");j=s.index("let s=R()*w.reduce((a,c)=>a+c,0),i=0;while(i<w.length-1&&(s-=w[i])>0)i++;const k=K[i];U.unshift(k);",i)
s=s[:i]+"""R9=moCast(t,h,sg),D=q=>{const z=arcNearest(q,1-t);return z?arcD2(z,q):9;},K=(MOS[arcSys(t)]||MOS.mot).filter(k=>h.i<3||k!=="mor2"&&k!=="mor1"),co=moCo(t?A.o:A.u),U=A.moU||(A.moU=[]),w=K.map(k=>Math.exp(moFit(k,R9,D,t)/9)*(U[0]===k?.03:U[1]===k?.3:1)*(moFav(co,arcSys(t)).includes(k)?1.8:1));"""+s[j:]
r("while(i<w.length-1&&(s-=w[i])>0)i++;const k=K[i];U.unshift(k);","while(i<w.length-1&&(s-=w[i])>0)i++;const k=pick9||K[i];U.unshift(k);")
# one tap and it keeps going
r("function arcPhase(n,quiet){const A=ARC,p=A.pl,P=PLAYS[p.k].ph[n];if(!P){arcPlEnd();return;}","function arcPhase(n,quiet){const A=ARC,p=A.pl,P=PLAYS[p.k].ph[n];if(!P){const go=p.t===0&&isMo(p.k)&&A.moG>0;arcPlEnd();if(go){A.moG--;A.moW=.35;}return;}")
r("else if(A.moQ<=0)moRun(0);}","else if(A.moQ<=0){A.moW=0;A.moG=moRun(0)?(MOC[arcSys(0)]||3)-1:0;}}\n if(A.moW>0){const h9=A.ball.h,me=A.P[A.ctrl];if(A.off!==0||A.state!==\"live\"||A.ball.shot||A.pl||A.pr||A.aDown||A.q9||me.post||A.shot<6||h9&&(h9.team!==0||Math.hypot(h9.x-rimOf(0),h9.y-25)<16.5))A.moW=A.moG=0;else if(h9){A.moW-=dt;if(A.moW<=0&&!moRun(0))A.moG=0;}}")
r("if(P.pr){if(!A.pr&&p.pt>.3)arcPlEnd();return;}","if(P.pr){if(!A.pr&&p.pt>.3)isMo(p.k)?arcPhase(p.ph+1):arcPlEnd();return;}")
# going to the rim ends it, so the other four space for the drive
r("function moTick(dt){const A=ARC;","function moTick(dt){const A=ARC;{const p=A.pl,h9=A.ball.h;if(p&&p.t===0&&isMo(p.k)&&h9&&h9===A.P[A.ctrl]&&!h9.post){const rm=rimOf(0),dx=rm-h9.x,dy=25-h9.y,L=Math.hypot(dx,dy)||1;if(L<17.5&&(dx*h9.vx+dy*h9.vy)/L>9){arcPlEnd();A.moG=A.moW=0;}}}")
r("function arcRun(k,quiet){const A=ARC,h=A.ball.h;if(!h||A.state!==\"live\"||A.off!==h.team){return false;}","function arcRun(k,quiet){const A=ARC,h=A.ball.h;if(!h||A.state!==\"live\"||A.off!==h.team){return false;}A.moG=A.moW=0;")
r("A.poN=(A.poN||0)+1;A.pl&&arcPlEnd();","A.poN=(A.poN||0)+1;A.moG=A.moW=0;A.pl&&arcPlEnd();")
# defenders see motion coming and fight over it better than a called play
r("*(isMo(p.k)?.62:1);D.lag=Math.max(D.lag||0,D.stuck+.12);","*(isMo(p.k)?.36:1);D.lag=Math.max(D.lag||0,D.stuck+(isMo(p.k)?.02:.12));")
# computer teams run theirs as much as their coach would
r("R()<(t?.34:.46)&&moRun(t))return;","R()<(t?{mot:.58,spc:.46,run:.34,post:.40,slow:.52}[arcSys(1)]||.4:.5)&&moRun(t))return;")
# a small tab with its name, on the way in
r("||!p||p.t!==0||isMo(p.k))return;","||!p||p.t!==0||isMo(p.k)&&p.t0===undefined)return;")
for k,n in (("mo1","Cross and cut"),("mo2","Pin-down"),("mo3","Backdoor"),("mo4","Elbow split"),("mo5","Big to big")):r(k+':{n:"Motion",ph:[',k+':{n:"'+n+'",ph:[')
r("if(e<2&&p.ph===0){const P=PLAYS[p.k].ph[0]","if(e<2&&p.ph===0&&!isMo(p.k)){const P=PLAYS[p.k].ph[0]")
r("const e=g.t-p.k9;if(e<2.4){const t=PLAYS[p.k].n,sm=g.cw<600;c.globalAlpha=clamp(Math.min(e*6,(2.4-e)*3),0,1);","const e=g.t-p.k9,E9=isMo(p.k)?1.7:2.4;if(e<E9){const t=PLAYS[p.k].n,sm=g.cw<600;c.globalAlpha=clamp(Math.min(e*6,(E9-e)*3),0,1);")
open("index_fo.html","w").write(s)
print("ok motion")
