import os
P="/home/claude/fo/"+os.environ.get("HF","index_fo.html")
s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
J=open("/home/claude/fo/hoop.js").read()
r("/* ============ the horn ============ */",J+"/* ============ the horn ============ */")
r("arcFbTick(dt);arcTeamHelpTick(dt);","arcFbTick(dt);arcTeamHelpTick(dt);hoTick(dt);if(A.state!=='live'&&b.pass)return;")
# passes
r("A.pk=pk0;A.ball.pass.sail=arcSail(A.ball.pass);A.ball.z=5;}","A.pk=pk0;A.ball.pass.sail=arcSail(A.ball.pass);A.ball.z=5;hoPass(A.ball.pass,q,to);}")
r("b.y=b.pass.sy+(to.y-b.pass.sy)*f;b.z=5+Math.sin(f*Math.PI)*2;","b.y=b.pass.sy+(to.y-b.pass.sy)*f;b.z=5+Math.sin(f*Math.PI)*2;if(b.pass.bow){const L8=Math.hypot(to.x-b.pass.sx,to.y-b.pass.sy)||1,w8=Math.sin(Math.min(1,f)*Math.PI)*b.pass.bow;b.x-=(to.y-b.pass.sy)/L8*w8;b.y+=(to.x-b.pass.sx)/L8*w8;}")
r("else p[1]+=Math.sin(f*Math.PI)*(s.lob?5.5:pk==='l'?4.2:.7);","else p[1]+=Math.sin(f*Math.PI)*(s.lob?5.5:pk==='l'?4.2:s.ovr||(pk==='h'?.1:.7));if(s.bow&&!s.o){const X8=e[0]-a[0],Y8=e[2]-a[2],L8=Math.hypot(X8,Y8)||1,w8=Math.sin(f*Math.PI)*s.bow;p[0]-=Y8/L8*w8;p[2]+=X8/L8*w8;}")
r('if(S){S.mv=null;S.ov={c:b.pass.k==="b"?"passB"','if(S&&b.pass.k==="h"){S.mv=null;S.ov=null;}else if(S){S.mv=null;S.ov={c:b.pass.k==="b"?"passB"')
r('if(g.hw9==="p")S.ov={c:"catch"','if(g.hw9==="p"&&h.hoG>0)S.ov=null;else if(g.hw9==="p")S.ov={c:"catch"')
r("else if(q.pas>0&&!(S&&S.ov)){o.ik={L:[-.34,.70*H,1.85],R:[.34,.70*H,1.85]","else if(q.pas>0&&!(S&&S.ov)){o.ik=q.hoT>0?{L:[-.30,.52*H,1.55],R:[.30,.52*H,1.55],dL:[.2,.1,.95],dR:[-.2,.1,.95]}:{L:[-.34,.70*H,1.85],R:[.34,.70*H,1.85]")
# looking off a defender
r("else if(q.pas>0&&q.ptg&&!q.dk&&!(q.fol>0))want=Math.atan2(q.ptg.ry-q.ry,q.ptg.rx-q.rx);","else if(q.pas>0&&q.ptg&&!q.dk&&!(q.fol>0))want=Math.atan2(q.ptg.ry-q.ry,q.ptg.rx-q.rx)+(q.nlT>0?.62*q.nlS:0);")
r("""/* a new dribble move */
  if(has&&q.mvT>0""","""/* a new dribble move */
  if(q.nlT>0&&q.ptg){const e=Math.atan2(q.ptg.ry-q.ry,q.ptg.rx-q.rx)+1.5*q.nlS;o.look=[q.rx+Math.cos(e)*18,q.ry+Math.sin(e)*18];}
  if(has&&q.mvT>0""")
# handoffs
r("if(arcPrScreener(q))return;if(arcPlMove(q,spd))return;","if(hoDhoMove(q,spd))return;if(arcPrScreener(q))return;if(arcPlMove(q,spd))return;")
r("function arcCallScreen(h,dir,quiet){if(!quiet&&ARC.pl)arcPlEnd();const A=ARC;","function arcCallScreen(h,dir,quiet){if(!quiet&&ARC.pl)arcPlEnd();const A=ARC;if(h&&h.team===0&&!quiet&&h.i>=3&&A.gl&&A.gl.hp&&A.crossed&&!h.post&&h.r.drb<76&&hoR(h)>12&&!arcIsZone(A.d[1].set)&&hoDhoGo(h)){arcSay(`${arcName(A.dho.g)} is coming for the handoff. Press pass when he gets there.`);return;}")
r("return;A.pk=k;const d=arcKeyDir2();if(k===\"l\")","return;if(A.dho&&A.dho.h===me&&k!==\"l\"&&arcD2(A.dho.g,me)<8.5){const g=A.dho.g;A.dho=null;arcPassTo(me,g);hoRoll(me);return;}A.pk=k;const d=arcKeyDir2();if(k===\"l\")")
r("+(t.x-q.x)*d0*.3;if(dir&&dir.m)","+(t.x-q.x)*d0*.3+(q.team===0&&t.fr9>.10?9:0);if(dir&&dir.m)")
# the computer's ball handler
r("const cm=hhC();if(A.xP9!==A.poN)","if(hoFind(h,dt))return;if(hoJabCpu(h,dt,d,con))return;if(h.hoD){h.hoD=0;if(d<27&&d>8&&arcLane(h).p>.5)h.dv9=1.3;A.br9=.10;}const cm=hhC();if(hoDhoCpu(h,dt,d,con))return;if(A.xP9!==A.poN)")
# jab
r("function arcMvPhys(q,dt){const A=ARC;","function arcMvPhys(q,dt){const A=ARC;if(q.jbt>0&&A.ball.h===q&&!(q.biT>0)){q.jbt-=dt;const u=1-q.jbt/.38,v=u<.34?10.5:u<.52?0:u<.96?-6.8:0;q.vx=q.jbx*v;q.vy=q.jby*v;q.acx=q.acy=0;return;}")
r("if(!(dt>0)||q.biT>0||q.mvT>0&&q.mvV&&A.ball.h===q)return;","if(!(dt>0)||q.biT>0||(q.mvT>0&&q.mvV||q.jbt>0)&&A.ball.h===q)return;")
r("if(sp>3.2||q.mvT>0||q.z>0||q.post||A.state!=='live')q.ttT=0;","if(q.tt9>0&&!(ov&&ov.c==='catch')&&(sp<4.2||q.jbt>0))q.ttT=Math.max(q.ttT,.12);if(sp>4.6&&!(q.jbt>0||q.jbC>.2)||q.mvT>0||q.z>0||q.post||A.state!=='live')q.ttT=0;")
r("if(c.k==='back'){if(el<.42)","if(c.k==='back'){if(el<(c.rd?0:.26))")
r("if(!A||A.paused||A.state!==\"live\"||A.ball.h!==q||q.z>0||q.mcd>0||A.aDown||A.cpuShoot>0)return;const human=q.team===0,","if(!A||A.paused||A.state!==\"live\"||A.ball.h!==q||q.z>0||q.mcd>0||A.aDown||A.cpuShoot>0)return;const human=q.team===0;if(human&&!force&&!raw&&A.crossed&&hoTT(q)&&!(A.brk>0)&&hoR(q)<31&&hoJab(q,dx,dy))return;const ")
r("q.jb=0;" if "q.jb=0;" in s and s.count("q.jb=0;")==1 else "o.stp=q.biT>0?10:","q.jb=0;" if "q.jb=0;" in s and s.count("q.jb=0;")==1 else "o.stp=q.jbt>0?14:q.biT>0?10:")
r("o.cr=Math.max(o.cr,2.1*tt);","o.cr=Math.max(o.cr,2.1*tt+(q.jbt>0?.7:0));")
# tips
r("if(o)arcThud(w,o[0],.35);w.rbT=.6;w.rbC=!!o;return w;}","if(o)arcThud(w,o[0],.35);if(hoTip(w))return null;w.rbT=.6;w.rbC=!!o;return w;}")
r('jf=q.fol>0&&!q.dk&&g.ls&&g.ls.by===q&&g.ls.kind!=="dunk"&&g.ls.kind!=="lay"','jf=q.fol>0&&!q.dk&&g.ls&&g.ls.by===q&&g.ls.kind!=="dunk"&&g.ls.kind!=="lay"&&g.ls.kind!=="tip"')
# bank shots
r("pts:three?3:2,t:0,dur:kind===\"dunk\"","pts:three?3:2,bk8:hoBank(q,kind,d,fty),t:0,dur:kind===\"dunk\"")
r("if(!best)for(let i=0;i<70&&!best;i++){","if(!best&&s.bk8){best=hoBankFly(s,a);if(!best)s.bk8=0;}\n if(!best)for(let i=0;i<70&&!best;i++){")
r(':s.kind==="lay"?"finishes at the rim":s.jty?',':s.kind==="lay"?"finishes at the rim":s.bk8?"banks it in":s.jty?')
# what you see
r("arcPrHud(c,g,me);arcIbHud(c,g,me);","arcPrHud(c,g,me);hoHud(c,g,me);arcIbHud(c,g,me);")
r("function arcPrHud(c,g,me){const A=ARC;if(A.dm)return;const small=g.cw<600,pill=(t,x,y,bg,fg,z)=>{","function hoPill(c,g,t,x,y,bg,fg,z){c.font=g3Font(900,z||13);const w=c.measureText(t).width+14,h=(z||13)*1.5;x=clamp(x,w/2+4,g.cw-w/2-4);c.fillStyle=bg;c.fillRect(x-w/2,y-h/2,w,h);c.fillStyle=fg;c.textAlign=\"center\";c.textBaseline=\"middle\";c.fillText(t,x,y+.5);}\nfunction arcPrHud(c,g,me){const A=ARC;if(A.dm)return;const small=g.cw<600,pill=(t,x,y,bg,fg,z)=>{")
r('pill("OPEN",pt[0],Math.max(48,pt[1]-36),"#3df08a","#0b1a10");});}\n/* ============ the horn','hoPill(c,g,"OPEN",pt[0],Math.max(48,pt[1]-36),"#3df08a","#0b1a10");});}\n/* ============ the horn')
# a loose cutter shows you his hand
r("else if(off&&live&&h&&!has&&A.crossed&&!(q.pas>0)&&!b.pass&&sp<7&&!q.scr)","else if(off&&live&&h&&!has&&q.fr9>.10&&!b.pass&&q.z<=0&&!q.scr){const u9=(h.ry-q.ry)*Math.cos(q.ang)-(h.rx-q.rx)*Math.sin(q.ang)>0;o.ik=u9?{R:[.75,1.06*H,.75],w:.9}:{L:[-.75,1.06*H,.75],w:.9};}\n   else if(off&&live&&h&&!has&&A.crossed&&!(q.pas>0)&&!b.pass&&sp<7&&!q.scr)")
# ---- feel: contests, fakes, whistles, finishes
r("D.j=1;z.vz=11.2+clamp(z.r.dnk-55,0,40)*.045;","D.j=1;z.vz=9.3+clamp(z.r.dnk-55,0,40)*.05;")
r("z.vz=10.8+clamp(z.r.dnk-55,0,40)*.05;z.lag=1.0;z.bit9=.95;","z.vz=9.6+clamp(z.r.dnk-55,0,40)*.05;z.lag=1.0;z.bit9=.95;")
r("if(R()<dt*(cl>7?2.6:.22)*(.5+h.r.mid/140)){h.pfT=A.clk9+5;","if(R()<dt*(cl>7?1.25:.09)*(.5+h.r.mid/140)){h.pfT=A.clk9+9;")
r("R()<(G.n?.22:.30)+(h.r.fin-65)*.008+(two?.10:0)","R()<(G.n?.12:.20)+(h.r.fin-65)*.007+(two?.08:0)")
r("(.10+.62*(1-ds))*(.72+(sh-60)*.012)","(.08+.52*(1-ds))*(.72+(sh-60)*.012)")
r('if(D===me){arcSay("You cut him off!");}','if(D===me){if((A.clk9||0)-(A.coS||-99)>80){A.coS=A.clk9||0;arcSay("You cut him off!");}}')
r("const c=n<2.4?.27:n<3.4?.17:n<4.4&&d<6?.08:0;","const c=n<2.4?.46:n<3.4?.31:n<4.4&&d<6?.13:0;")
r("h9>=(big?74:64)&&R()<.22+(h9-64)*.014)return \"euro\";","h9>=(big?72:61)&&R()<.34+(h9-61)*.014)return \"euro\";")
r('if(con<3.4&&r>=76&&R()<.24)return "acro";','if(con<3.4&&r>=72&&R()<.30)return "acro";')
r('if(con<3.4&&r>=64&&R()<.35)return L("scoop","finger","lay");','if(con<3.4&&r>=60&&!big&&R()<.55)return L("scoop","finger","lay");')
r("if(R()>dt*(1.5+(t-60)*.14)*(W.d<10?1.25:.7))return false;","if(R()>dt*(2.2+(t-60)*.17)*(W.d<10?1.25:.75))return false;")
# shot selection: fewer early threes with a man on you, more attacking
r("(.16+(con<6.2?.16:0))*({spc:.35,run:.55,mot:.9,post:1.15}[sy]||1)","(.19+(con<6.2?.20:0))*({spc:.55,run:.8,mot:1.15,post:1.4}[sy]||1.25)")
r("return (({spc:.205,run:.10,mot:.02,post:-.18,slow:-.015})[sy]||0)","return (({spc:.17,run:.06,mot:-.03,post:-.20,slow:-.05})[sy]||0)")
r("lbShot(h,d,con)+(h.r.mid-74)*.006-.08-(sy===\"spc\"?.09:0)","lbShot(h,d,con)+(h.r.mid-72)*.008-.04-(sy===\"spc\"?.07:0)")
r("R()<(d-17)/130*clamp(1.12","R()<(d-17)/240*clamp(1.12")
# a man chasing a cutter runs, and he runs to the rim side
r("hasB&&Math.hypot(m.vx,m.vy)>14.5?Math.max(spd,tbTop(q)*.93):spd*(hasB?1:.85)*(.93+q.r.pdf/1000));}","hasB&&Math.hypot(m.vx,m.vy)>14.5?Math.max(spd,tbTop(q)*.93):spd*(hasB?1:m.cut||hoR(m)<16&&Math.hypot(m.vx,m.vy)>9?1.07:.85)*(.93+q.r.pdf/1000));}")
r("D.lag=.55;arcSfx('squeak');","D.lag=.38;arcSfx('squeak');")
r("const CPK={three:.96,mid:.88,lay:1.02,dunk:1};","const CPK={three:.90,mid:.86,lay:.90,dunk:.96};")
r("*(1-clamp((G-72)/40,0,.5))*hlShade(q.team),px=","*(1-clamp((G-72)/40,0,.5))*hlShade(q.team)*(hoR(m)<11?.3:1),px=")
r("if(cm&&hhHold(h,q[0],q[1],2.4))return;arcMove(h,q[0],q[1],sp*","if(cm&&hhHold(h,q[0],q[1],2.4)){hoRhythm(h,dt,con);return;}arcMove(h,q[0],q[1],sp*")
r("A.hhN=now+(3.8+R()*3)*","A.hhN=now+(2.9+R()*2.5)*")
r("A.cutT=(A.cls?2.8:1)*(2.2+R()*2)","A.cutT=(A.cls?2.3:1)*(2.2+R()*2)")
r("let c=user?2.75:(","let c=user?(L>17?3.3:2.75):(")
r("L>13?3.15+qk*.55-","L>13?3.3+qk*.55-")
# the help screen
r('["Right stick",PAD.rs==="s"?"Flick to dribble, hold to shoot":"Dribble moves"]','["Right stick",PAD.rs==="s"?"Flick to dribble, hold to shoot. Right after a catch it is a jab step":"Dribble moves. Right after a catch it is a jab step"]')
r('[n("screen"),"Call a screen"],[n("walk"),"Walk it up"]','[n("screen"),"Call a screen. With a big, call a guard over for a handoff"],[n("walk"),"Walk it up"]')
r('[n("cut"),"Alley-oop cut"]]','[n("cut"),"Send a man to the rim"]]')
r('[md+" + "+n("lob"),"Alley-oop cut"]','[md+" + "+n("lob"),"Send a man to the rim: lob if he can dunk it, bounce pass if he can\'t"],["Hold "+n("shoot")+" on the offensive glass","Tip it back in"]')
r('if(q.post||sp<6&&d<4.8)return big||d<3?"power":"lay";','if(q.post||sp<6&&d<4.8){if(!q.post&&!big&&d>2.3&&con<4&&r>=60&&R()<.6)return r>=70&&R()<.4?"acro":L("scoop","finger");return big||d<3?"power":"lay";}')
# cut on command, even if nobody can dunk it
r('if(!c){arcSay("Nobody out there can finish a lob.");return;}','if(!c){const h9=me,z=arcMates().filter(q=>!q.scr&&!q.cut&&hoR(q)>11).map(q=>{const p=hoPlay(q,h9);return [q,(p&&p.over?2:0)-hoRim(q,hoD(q))*.5+q.r.fin/60+q.r.spd/90];}).sort((a,b)=>b[1]-a[1])[0];if(!z){arcSay("Everybody is already moving.");return;}arcCut(z[0]);arcSay(`${arcName(z[0])} cuts to the basket. Hit him in stride.`);return;}')
open(P,"w").write(s);print("hoop ok",len(s))
