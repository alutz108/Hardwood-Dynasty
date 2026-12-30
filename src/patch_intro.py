# v138: starting lineups. Lights down, one man at a time, with a button for the next one and a button for the tip
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("/* ---- building the rundown */\n",open("/home/claude/fo/intro.js").read()+"/* ---- building the rundown */\n")
# ---- the rundown: the talk comes first, the lineups come last, right before the tip
r('add("match",4.6);for(const t of[vi,ho])for(let i=0;i<5;i++)add("start",i===4?2.0:1.65,{t,i});const kp=','add("match",4.6);const kp=')
r('add("keys",5.4,{keys:shKeys(A)});add("gath",5.0);}','add("keys",5.4,{keys:shKeys(A)});siAdd(add,vi,ho,m);add("gath",5.0);}')
r('add("match",3.6,{open:1});for(const t of[vi,ho])for(let i=0;i<5;i++)add("start",i===4?1.55:1.15,{t,i});add("gath",4.3);','add("match",3.6,{open:1});siAdd(add,vi,ho,m);add("gath",4.3);')
r('S0.cut=1;if(S0.rc)rcBeat();A.gl.exT=Math.max(','S0.cut=S0.b.k==="siv"&&S0.b.n?0:1;if(S0.rc)rcBeat();siBeat(S0.b);A.gl.exT=Math.max(')
r("const ex={open:.4,stu:.95,start:S0.b.t===S0.ho?.6:.2}[S0.b.k]||.3;","siStep();const ex=siOn(S0.b)?siEx(S0):{open:.4,stu:.95,start:S0.b.t===S0.ho?.6:.2}[S0.b.k]||.3;")
r('A.show=null;if(S0.rc){dbClose();rcStop();rcBack();}showMusic(false);','A.show=null;siDrop();if(S0.rc){dbClose();rcStop();rcBack();}showMusic(false);')
r('else if(b.k==="stu")s=`The student section','else if(siOn(b))s=siSay(b);else if(b.k==="stu")s=`The student section')
r('if(nt9)s=nt9;try{','if(nt9)s=nt9;if(!s)return;try{')
# ---- people
r('if(role!==W.role){W.role=role;o.cut=true;','if(siOn(b))role=siRole(q,b);if(role!==W.role){W.role=role;o.cut=true;')
r('if(role==="hero"){const M=showMark(q);','if(role==="siv"||role==="sil"||role==="sir"||role==="sid"||role==="sio"||role==="sim"||role==="sit")siAnim(q,role,o,W,b,S0,dt,ov);else if(role==="hero"){const M=showMark(q);')
r("ovk:up?(i%3?'clap':'cheer'):g.clT>0&&g.clTm===s&&i%5!==2?'clap':null,ph:0,amp:0,mv:[1,0],crouch:0,lean:.12,air:0,seated:!up,hL:up?[-.7,7.5,.3]:[-.5,2.7,1.5],hR:up?[.7,7.5,.3]:[.5,2.7,1.5]});}",
  "ovk:up?(i%3?'clap':'cheer'):g.clT>0&&g.clTm===s&&i%5!==2?'clap':null,ph:0,amp:0,mv:[1,0],crouch:0,lean:.12,air:0,seated:!up,hL:up?[-.7,7.5,.3]:[-.5,2.7,1.5],hR:up?[.7,7.5,.3]:[.5,2.7,1.5],...(as9?null:siBench(s,i))});}")
r("cut:!!(ARC.show&&ARC.show.nt&&ARC.show.t<.06)","cut:!!(ARC.show&&(ARC.show.nt||o.x9&&siOn(ARC.show.b))&&ARC.show.t<.06)")
r("if(!bs)g3Add(g,[x-.7,1.2+yb,-7.2],.35","if(!bs&&siChair(s,i))g3Add(g,[x-.7,1.2+yb,-7.2],.35")
# ---- picture
r("""if(ARC.show.b.k==='storm'){const q=fnStormCam""","""if(siOn(ARC.show.b)){const S1=ARC.show,g1=ARC.gl,as1=g1.as||g1.cv.width/g1.cv.height,q=siCam(S1,S1.b,clamp(S1.t/S1.b.d,0,1.6),as1<1,g1);S1.eye=q.e;return q;}if(ARC.show.b.k==='storm'){const q=fnStormCam""")
r("function g3Jumbo(g){","function g3Jumbo(g){if(siJumbo(g))return;")
r("gl.bindVertexArray(g.pv);const K=[Math.tan(g.fov/2)*g.as,Math.tan(g.fov/2)];","gl.bindVertexArray(g.pv);const K=[Math.tan(g.fov/2)*g.as,Math.tan(g.fov/2)],RT=siLight(g,w,h,K)||t.rs.t;")
r("bl(t.rs.t,t.b2,bx*.5,0);","bl(RT,t.b2,bx*.5,0);")
r('["uS","uB","uA","uD"].forEach((n,i)=>gl.uniform1i(u[n],i));tx(0,t.rs.t);','["uS","uB","uA","uD"].forEach((n,i)=>gl.uniform1i(u[n],i));tx(0,RT);')
r(" else{const G=c.createLinearGradient(0,VH*.45,0,VH);"," else{if(siOn(b)){siDim(c,g,k,VW,VH);siSmoke(c,g,k);}const G=c.createLinearGradient(0,VH*.45,0,VH);")
r("""c.globalAlpha=.75;tx(S0.rc?`Any button for the next one${GP.use?`, ${gpName("o")} to finish`:""}`:"Any button to skip",VW-(P?16:26),y+16,"o",14,"#fff","right");}""",
  """c.globalAlpha=.75;if(!S0.rc&&!S0.half&&!S0.post&&S0.i<S0.B.length-1)siHint(c,g,k,VW,P,F,box,tx,GOLD,INK);else{S0.pl9=null;tx(S0.rc?`Any button for the next one${GP.use?`, ${gpName("o")} to finish`:""}`:"Any button to skip",VW-(P?16:26),y+16,"o",14,"#fff","right");}}""")
r(' else if(b.k==="stu"){const a=shE(t,.3,.5),h=S0.ho',' else if(siOn(b))siHud(c,{t,b,A,S0,P,VW,VH,box,tx,bd,al,tc,t2,on,GOLD,INK,wipe,k,g});\n else if(b.k==="stu"){const a=shE(t,.3,.5),h=S0.ho')
# ---- buttons
r("function arcSkip(){const A=ARC;if(!A)return false;","function arcSkip(k9){const A=ARC;if(!A)return false;")
r("if(A.show){showEnd();return true;}if(A.intro>0){","if(A.show){if(!siNext(k9))showEnd();return true;}if(A.intro>0){")
r("if(!e.repeat&&!/^(Shift|Control|Alt|Meta|F\\d+)$/.test(e.key))arcSkip();e.preventDefault();return;}","if(!e.repeat&&!/^(Shift|Control|Alt|Meta|F\\d+)$/.test(e.key))arcSkip(/^( |Enter|ArrowRight)$/.test(e.key)?'n':'');e.preventDefault();return;}")
r("if(B.some((b,i)=>b&&!GP.prev[i])&&!A.paused&&arcSkip()){GP.off=null;return;}","if(B.some((b,i)=>b&&!GP.prev[i])&&!A.paused&&arcSkip(hit(1)?'':'n')){GP.off=null;return;}")
# ---- the choice before a game
r("""Tonight: <b>${esc(gameKind(g).t)}</b>. Any button skips it.`:""}</p>""","""Tonight: <b>${esc(gameKind(g).t)}</b>.`:""}</p>${showPref()!=="off"?`<div class="sm muted" style="margin-top:8px">Starting lineups</div><div class="seg">${Object.keys(SIP).map(x=>bt("intro",x,x===siPref(),SIP[x][0])).join("")}</div><p class="sm">${SIP[siPref()][1]} During the show, ${esc(gpName("x"))} goes to the next part and ${esc(gpName("o"))} goes straight to the tip.</p>`:""}""")
r("""else if(el.dataset.k==="show"){UI.show=v;lsSet("hdShow",v);}""","""else if(el.dataset.k==="show"){UI.show=v;lsSet("hdShow",v);}else if(el.dataset.k==="intro"){UI.si9=v;lsSet("hdIntro",v);}""")
r('short:["Short","Matchup and starters, then','short:["Short","Matchup and starting lineups, then')
open(P,"w").write(s);print("intro ok")
