import os
F=os.environ.get("HF","index_fo.html");s=open(F,encoding="utf8").read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:140]);s=s.replace(a,b)
J=open("calls.js",encoding="utf8").read()
r("/* ============ how it feels in your hands ============ */",J+"/* ============ how it feels in your hands ============ */")
# live ball: watch for travels and tie-ups, right after the bodies are sorted out
r("arcZTip();arcBody(dt);if(A.state==='dead')return;","arcZTip();arcBody(dt);if(A.state==='dead')return;whTick(dt);if(A.state==='dead')return;")
r("function arcShoot(q,qual,lob,fin){q.hit9=null;","function arcShoot(q,qual,lob,fin){if(whGather(q,lob,fin))return;q.hit9=null;")
# a stripped ball can end up in four hands
r("else arcTurnover(def[0],\"PICKED!\",`${arcName(def[0])} strips ${arcName(h)}!`);}","else if(u9>.90&&A.gl)whHeld(def[0],h);else arcTurnover(def[0],\"PICKED!\",`${arcName(def[0])} strips ${arcName(h)}!`);}")
r("if(u<clamp(p,.015,.24)){if(R()<.55)","if(u<clamp(p,.015,.24)){if(R()<.10){whHeld(me,h);return;}if(R()<.55)")
r('travels in the trap.`);return;}}',"travels in the trap.`);whN(\"trav\");whSig(\"trav\");return;}}")
# the three tie-ups already in the game use the same signal
r('"HELD BALL");arcOut(t,b.x,b.y,{});return null;}}','"HELD BALL");whN("held");whSig("held");arcOut(t,b.x,b.y,{});return null;}}')
r('"HELD BALL");arcThud(q,O,.5);','"HELD BALL");whN("held");whSig("held");arcThud(q,O,.5);')
r('"HELD BALL");arcOut(t,h.x,h.y,{});return true;}\n if(!me&&V.t>.42','"HELD BALL");whN("held");whSig("held");arcOut(t,h.x,h.y,{});return true;}\n if(!me&&V.t>.42')
# the arrow opens the second half, then turns over like any other time
r("A.nx=null;const tm=A.arrow;A.next=()=>arcOut(tm,47,3","A.nx=null;const tm=A.arrow||0;A.arrow=1-tm;A.next=()=>arcOut(tm,47,3")
# block or charge
r("{D.ank=.8;A.tf[h.team]++;arcPF(h);arcThud(h,D,1);arcSay(`${arcName(D)} beat him to the spot. ${arcName(h)} is called for the charge!`,\"CHARGE!\");arcSfx(\"whistle\");if(h===me||D===me)gpBuzz(260,.8);arcOut(D.team,h.x,h.y,{});return;}",
  "{whCharge(h,D,`${arcName(D)} beat him to the spot. ${arcName(h)} is called for the charge!`);return;}\n  if(!late&&whBang(h,D,sp,dv))return;")
r("takes the charge!`,\"CHARGE!\");arcSfx(\"whistle\");if(!h.team||!D.team)","takes the charge!`,\"CHARGE!\");whN(\"charge\");whTO(h.team);whSig(\"charge\");arcSfx(\"whistle\");if(!h.team||!D.team)")
r("takes the charge! Your ball.`,\"CHARGE!\");","takes the charge! Your ball.`,\"CHARGE!\");whN(\"charge\");whTO(1);whSig(\"charge\");")
r("A.flB=null;arcPF(by);\n if(n>=B[1]){arcSay(`Foul on ${arcName(by)}. Double bonus","A.flB=null;arcPF(by);const bk7=kind===\"block\",F7=(A.bb9?\"Bang-bang play, and it's a block. \":\"\")+(bk7?\"Blocking foul on \":\"Foul on \");A.bb9=0;if(bk7)whN(\"block\");whSig(bk7?\"block\":\"foul\");\n if(n>=B[1]){arcSay(`${F7}${arcName(by)}. Double bonus")
r("else if(n>=B[0]){arcSay(`Foul on ${arcName(by)}.","else if(n>=B[0]){arcSay(`${F7}${arcName(by)}.")
r("else{arcSay(`Foul on ${arcName(by)} (${n} team foul","else{arcSay(`${F7}${arcName(by)} (${n} team foul")
r('ball.`,"FOUL");arcOut(who.team,who.x,who.y,{foul:1});}}','ball.`,bk7?"BLOCK":"FOUL");if(kind!=="int"&&whTemper(by,who))return;arcOut(who.team,who.x,who.y,{foul:1});}}')
r("sp>13&&dv<3.2&&R()<.05+Math.max(0,D.r.idf+D.r.pdf-140)*.0012)","sp>13&&dv<3.2&&R()<.085+Math.max(0,D.r.idf+D.r.pdf-140)*.0016)")
r("R()<((late?.13:.06)+(D===me","R()<((late?.10:.045)+(D===me")
# goaltending
r('V.dc={ty:"hit",t:0,B:P.slice(),q,k:ty,s:lt};','V.dc={ty:"hit",t:0,B:P.slice(),q,k:ty,s:lt};if(B.gt){V.vz=Math.min(V.vz||0,0);b.x=P[0];b.y=P[2];b.z=P[1];b.vx=-d0*(5+R()*5);b.vy=lt*(3+R()*6);b.vz=1;whGoal(s,V);return;}')
r("s.blk={V,ty,ch,t};","s.blk={V,ty,ch,t,gt:ty===\"pin\"&&V!==A.P[A.ctrl]&&R()<clamp(.20-(V.r.blk-60)*.003,.07,.24)};")
r("else if(s.t>a[1]&&!D.tl){D.tl=1;","else if(s.t>a[1]&&!D.gt8&&(s.t<a[1]+.5||!s.fnp)&&me.z>.7&&whLate(me,s,P,a)){D.gt8=1;return;}else if(s.t>a[1]&&!D.tl){D.tl=1;")
# technicals: two shots with nobody on the lane, then the ball goes back where it was
r("F.lane.filter(z=>z.team===q.team)","(F.tk?[]:F.lane.filter(z=>z.team===q.team))")
r("lane:[D[0],D[1],D[2],O[0],O[1]],and:!!o.and};","lane:[D[0],D[1],D[2],O[0],O[1]],and:!!o.and,tk:o.tk||null,fl9:!!o.fl};if(o.tk)A.P.filter(z=>z!==q).forEach((z,i)=>{z.x=X(50-(i%3)*3);z.y=9+i*4;z.vx=z.vy=0;});")
r("if(last&&s.t>s.dur*.5){F.live=1;","if(last&&!F.tk&&s.t>s.dur*.5){F.live=1;")
r("if(last){arcFtEnd(false);b.free=true;","if(last){arcFtEnd(false);if(F.tk){b.free=true;b.made=0;return;}b.free=true;")
r("arcSay(`${arcName(q)} ${tot}`);A.ft=null;","arcSay(`${arcName(q)} ${tot}`);A.ft=null;if(F.tk){A.ball.shot=null;A.state=\"dead\";A.timer=1.0;A.nx=null;A.next=F.tk;return;}")
r('F.one&&F.i===0?"ONE AND ONE":`FREE THROW','F.one&&F.i===0?"ONE AND ONE":F.tk?`${F.fl9?"FLAGRANT":"TECHNICAL"}, ${Math.min(F.n,F.i+1)} OF ${F.n}`:`FREE THROW')
r("else b.z=5;}\n   else if(s.foul)","else b.z=5;if(vic&&!s.foul)whStare(q,vic);}\n   else if(s.foul)")
r('{arcSay("Get closer to foul him.");return;}arcFoul(0,h,"reach");}','{arcSay("Get closer to foul him.");return;}if(whFlag(me,h))return;arcFoul(0,h,"reach");}')
# officials
r("g.rf.forEach(r=>{const RH=tiRx(r),","g.rf.forEach(r=>{const RH=tiRx(r),SG=g.hp?whPose(r,RH):null,")
r("...(RH&&RH.x9?{x9:RH.x9}:{}),ph:r.ph","...(RH&&RH.x9?{x9:RH.x9}:SG&&r.v<6?{x9:SG}:{}),ph:r.ph")
r("ovk:!RH&&g.whR===r","ovk:!RH&&!SG&&g.whR===r")
# who has the arrow
r('<span class="v-cr"></span></div><div class="v-st" aria-live="off"></div>`;','<span class="v-cr"></span></div><div class="v-aw">ARROW</div><div class="v-st" aria-live="off"></div>`;')
r(' vsTick(el);\n',' {const w=A.state!=="tip"&&(A.arrow===0||A.arrow===1)?A.arrow:-1;if(C.aw!==w){C.aw=w;const e=el.querySelector(".v-aw"),q=w<0?null:el.querySelector(`.v-t[data-s="${w}"]`);if(e){e.classList.toggle("on",!!q);if(q){const a=q.getBoundingClientRect(),z=el.getBoundingClientRect();if(a.height)e.style.top=(a.top-z.top+a.height/2)+"px";else C.aw=undefined;}}}}\n vsTick(el);\n')
r('|${A.off}|${A.off===0?arcOppD():""}`;','|${A.off}|${A.arrow}|${A.off===0?arcOppD():""}`;')
r('${esc(A.o.ab)} ${A.tf[1]}</span>${A.off===0','${esc(A.o.ab)} ${A.tf[1]}</span>${A.arrow===0||A.arrow===1?`<span class="q">ARROW ${esc((A.arrow?A.o:A.u).ab)}</span>`:""}${A.off===0')
# TV timeouts
r("if(toRun(team)||arcRunTO(team))return;","if(tvtMade(team)||toRun(team)||arcRunTO(team))return;")
r("if(toIb())return;const i=S.R.i;","if(tvtRun()||toIb())return;const i=S.R.i;")
r("function arcFtBegin(e,t,n,o){const A=ARC;arcSubs([e]);","function arcFtBegin(e,t,n,o){const A=ARC;if(tvtRun([e],()=>arcFtBegin(e,t,n,o)))return;arcSubs([e]);")
r("function crTO(t){const A=ARC,C=crGet();","function crTO(t){tvtEat();const A=ARC,C=crGet();")
r("if(S0.post)arcEndScreen(false);}","if(S0.tv)tvtBack();if(S0.post)arcEndScreen(false);}")
r("${A.qk.to?`<em>Timeout, ${A.tos[0]} left</em>`:\"\"}","${A.qk.to===2?`<em>TV timeout</em>`:A.qk.to?`<em>Timeout, ${A.tos[0]} left</em>`:\"\"}")
r('else if(b.k==="half"||b.k==="adj"||S0.post)role="huddle";','else if(b.k==="half"||b.k==="tvt"||b.k==="adj"||S0.post)role="huddle";')
r(' else if(b.k==="keys"||b.k==="half"||S0.rc){',' else if(b.k==="tvt"){const v=u*u*(3-2*Math.min(1,u));e=[47+Math.sin(u*1.1-.9)*(port?30:44),27-v*12,66-v*16];c=[47-Math.sin(u*1.1-.9)*6,6-v*2.2,14-v*3];fv=port?1.0:.86;}\n else if(b.k==="keys"||b.k==="half"||S0.rc){')
r(' else if(b.k==="half")shHalf(c,{',' else if(b.k==="tvt")tvtHud(c,{t,b,A,P,VW,VH,box,tx,bd,al,tc,t2,on,GOLD,INK,wipe});\n else if(b.k==="half")shHalf(c,{')
r('S0.rc?"GAME RECAP":S0.tour?"ARENA TOUR":"GAMEDAY"','S0.rc?"GAME RECAP":S0.tour?"ARENA TOUR":S0.tv?"TV TIMEOUT":"GAMEDAY"')
r('br&&dead||k==="half"||C.end===1||k==="stu"||C.bu>0?1:0','br&&dead||k==="half"||k==="tvt"||C.end===1||k==="stu"||C.bu>0?1:0')
r('(br&&dead||k==="half"||k==="storm"||k==="stu")?1:0','(br&&dead||k==="half"||k==="tvt"||k==="storm"||k==="stu")?1:0')
r('{t:"Late game tips",v:arcTips()','tvtRow(),{t:"Late game tips",v:arcTips()')
# the on and off switch, before the game and on the main menu too
r('"A little shorter than standard."}</p>\n','"A little shorter than standard."}</p>\n ${m>=5?`<div class="sm muted" style="margin-top:8px">TV timeouts</div><div class="seg">${bt("tvt","on",tvtPref()!=="off","On")}${bt("tvt","off",tvtPref()==="off","Off")}</div><p class="sm">${tvtPref()==="off"?"No breaks but the ones you and the other coach call.":m>=20?"A break at the first whistle under 16, 12, 8 and 4.":"One break about halfway through each half. Your guys rest and you can make a call."}</p>`:""}\n')
r('else if(el.dataset.k==="gsp")arcGspSet(v);','else if(el.dataset.k==="tvt"){UI.tvt9=v;lsSet("hdTvt",v);}else if(el.dataset.k==="gsp")arcGspSet(v);')
r('arcGspSet(v);else arcFeelSet(v);qmMus();','arcGspSet(v);else if(k==="tvt"){UI.tvt9=v;lsSet("hdTvt",v);}else arcFeelSet(v);qmMus();')
r('${row("Game speed",Object.keys(GSPD)','${row("TV timeouts",bt("tvt","on",tvtPref()!=="off","On")+bt("tvt","off",tvtPref()==="off","Off"))}${row("Game speed",Object.keys(GSPD)')
css=""".v-aw{display:none}.tvb.tv-cl .v-aw.on,.tvb.tv-rw .v-aw.on{display:block;position:absolute;right:calc(100% + .5em);transform:translateY(-50%);font-weight:700;font-size:.56em;line-height:1.55;letter-spacing:.06em;padding:0 .55em;border-radius:.25em;background:rgba(10,15,28,.84);color:#fff;white-space:nowrap}.tvb.tv-rw .v-aw.on{right:auto;left:calc(100% + .5em)}
"""
i=s.index("</style>",s.index(".scb-k{display:flex") if ".scb-k{display:flex" in s else s.index("html.cx .modal{align-items:center"));s=s[:i]+css+s[i:]
open(F,"w",encoding="utf8").write(s);print("calls ok",len(s))
