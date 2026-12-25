import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
def body(name):
    i=s.index("function "+name+"(");k=i+9+len(name);p=0
    while True:
        if s[k]=="(":p+=1
        elif s[k]==")":
            p-=1
            if p==0:break
        k+=1
    d=0
    for j in range(s.index("{",k),len(s)):
        if s[j]=="{":d+=1
        elif s[j]=="}":
            d-=1
            if d==0:return i,j+1
i,j=body("arcMustFoul");s=s[:i]+s[j:]
i=s.index("function arcHold(){");s=s[:i]+open("late.js").read()+open("recap.js").read()+s[i:]
# a shot in the air at the horn counts
r("if(A.clock<=0){A.clock=0;arcPeriodEnd();return;}}","if(A.clock<=0){A.clock=0;if(!(A.state==='shot'&&b.shot)){arcPeriodEnd();return;}if(!A.bz){A.bz=1;arcSfx('buzz');}}}")
r("function arcPeriodEnd(){const A=ARC;arcSfx('buzz');","function arcPeriodEnd(){const A=ARC;if(!A.bz)arcSfx('buzz');A.bz=0;if(A.clW){A.clW.t=0;rcTick(0);}A.lto=0;A.f3=undefined;")
r("function arcInbound(team){if(arcRunTO(team))return;","function arcInbound(team){if(ARC.clock<=0){arcPeriodEnd();return;}if(arcRunTO(team))return;")
r("function arcOut(team,x,y,o){","function arcOut(team,x,y,o){if(ARC.clock<=0){ARC.state='dead';ARC.timer=.6;ARC.next=arcPeriodEnd;ARC.ibs=null;return;}")
r("arcRunClock(dt);\n","rcTick(dt);arcRunClock(dt);\n")
r("if(A.state==='live')arcMustFoul(dt);","if(A.state==='live'){if(arcLateTick(dt))return;arcMustFoul(dt);}")
# the computer's last minute
r("function arcHold(){const A=ARC;","function arcHold(){const A=ARC;if(!(A.brk>0)&&!arcPressing(0)&&arcHoldEnd(1))return true;if(arcHurry(1))return false;")
r("t===1&&arcHold()||d<17","(t===1?arcHold():arcHoldEnd(0))||d<17")
r("const clk=A.shot,late=clk<6,","const clk=Math.min(A.shot,A.clock+.25),late=clk<6,")
r("+(HD?.34:0),sNow","+(HD?.34:0)-(arcHurry(1)?.15:0),sNow")
r("-(h.i>=3?(66-Math.min(66,h.r.drb))*.012:0);","-(h.i>=3?(66-Math.min(66,h.r.drb))*.012:0)-(arcNeed3(1)?.9:0);")
r("&&!(HD&&con<3&&d>3)){","&&!(HD&&con<3&&d>3)&&!(arcNeed3(1)&&A.clock>1.2)){")
r(" /* bring it up */\n"," /* the horn is coming */if(A.clock<1.15&&h.z<=0&&d>28){arcJump(h);return;}\n /* bring it up */\n")
r("||A.bc<4.5?1.2:","||A.bc<4.5||arcHurry(1)||A.clock<9?1.2:")
r("*(d>30?.5:1)","*(d>45?.14:d>30?.42:1)*(A.clock<12&&kind!=='dunk'&&kind!=='lay'&&arcCrunch()?.86:1)")
r("*arcHX(q,k==='lay');}","*arcHX(q,k==='lay')*arcE3(q.team,k);}")
r("const df=A.score[t]-A.score[1-t],late=A.per>=2&&A.clock<45;if(late&&df<=-3","if(arcNeed3(t))v+={stagger:30,elev:28,loop:5}[k]||-12;const df=A.score[t]-A.score[1-t],late=(A.per>=2||arcLastTrip())&&A.clock<45;if(late&&df<=-3")
r("function arcRunTO(team){const A=ARC;","function arcRunTO(team){const A=ARC;if(team===1&&arcLateTO()){arcLateTOSay();A.state='dead';A.timer=1.6;A.nx=1;A.next=()=>arcInbound(1);return true;}")
r(" const MQ=arcMQ(h);if(A.hT<=dt*1.5)"," if(A.brk<=0&&arcHoldEnd(1)&&!arcPressing(0)){arcHoldOut(h,dt,rim,d,con,sp);return;}\n const MQ=arcMQ(h);if(A.hT<=dt*1.5)")
r("if(z&&IBP[k].lob)v-=9;","if(z&&IBP[k].lob)v-=9;if(late&&IBP[k].lob)v-=16;")
# your calls
r('["pnr","Against screens",PNR]];}','["pnr","Against screens",PNR],["late","End of a close game",LATE_D]];}')
r('return k==="pnr"?A.pnr0||"auto":','return k==="late"?arcLT("d"):k==="pnr"?A.pnr0||"auto":')
r('const A=ARC,k=arcDRows()[r][0];if(k==="pnr"){','const A=ARC,k=arcDRows()[r][0];if(k==="late"){(A.lt=A.lt||{}).d=v;}else if(k==="pnr"){')
r('["oreb","When we shoot",OREB]];','["oreb","When we shoot",OREB],["lateo","End of a close game",LATE_O]];')
r('function arcOGet(k){','function arcOGet(k){if(k==="lateo")return arcLT("o");')
r('if(b.dataset.or){UI[b.dataset.or]','if(b.dataset.or==="lateo"){(A.lt=A.lt||{}).o=b.dataset.k;A.dm.r=6;arcDMenu(true);return true;}if(b.dataset.or){UI[b.dataset.or]')
r("Math.min(5,m.r+1)","Math.min(6,m.r+1)")
r('{t:"Timeout",v:`${A.tos[0]} left`','{t:"End of game, offense",v:LATE_O[arcLT("o")][0],s:LATE_O[arcLT("o")][1],lr:d=>{(A.lt=A.lt||{}).o=cyc(Object.keys(LATE_O),arcLT("o"),d);}},{t:"End of game, defense",v:LATE_D[arcLT("d")][0],s:LATE_D[arcLT("d")][1],lr:d=>{(A.lt=A.lt||{}).d=cyc(Object.keys(LATE_D),arcLT("d"),d);}},{t:"Timeout",v:`${A.tos[0]} left`')
r('{t:"Sound",v:SFX.on','{t:"Late game tips",v:arcTips()?"On":"Off",s:"Your bench tells you the score, the clock and what to do",lr:()=>{UI.tips9=!arcTips();lsSet("hdTips",UI.tips9?"1":"0");}},{t:"Sound",v:SFX.on')
r("arcFtHud(c,g);arcBenchHud(","arcLateHud(c,g);arcFtHud(c,g);arcBenchHud(")
# highlights and the story
r("s.n=g.n;s.nP=nP;","s.n=g.n;s.nP=nP;s.tm=g.t;")
r("if(!s.ft)arcHeatShot(q,s);","if(!s.ft){arcHeatShot(q,s);rcShot(q,s);}")
r("arcHeat(b,.12);","arcHeat(b,.12);rcMark(b,{v:3.4,n:`Blocks ${q.p.ln}`,w:.8,rim:rimOf(q.team),d:dirOf(q.team)});")
r("A.score[q.team]+=pts;q.pts+=pts;","A.score[q.team]+=pts;q.pts+=pts;rcFlow(q,pts);if(A.clock<=.05)big='AT THE BUZZER!';")
r("A.score[q.team]++;q.pts++;","A.score[q.team]++;q.pts++;rcFlow(q,1);")
r("showHalf();return;}\n","rcStart('half');return;}\n")
r("A.next=()=>arcTipSetup();return;}arcEndScreen(false);}","A.next=()=>arcTipSetup();return;}A.state='dead';A.timer=99;A.next=null;if(!rcFinal())arcEndScreen(false);}")
r("function g3RpTick(dt){const A=ARC,g=A.gl;if(!g)return false;","function g3RpTick(dt){const A=ARC,g=A.gl;if(!g||g.rp&&g.rp.hl)return false;")
r("function arcSkip(){const A=ARC;if(!A)return false;","function arcSkip(){const A=ARC;if(!A)return false;if(A.show&&A.show.rc){A.gl.fade=.5;showBeat(A.show.i+1);return true;}")
r("showEnd();return;}S0.cut=1;","showEnd();return;}S0.cut=1;if(S0.rc)rcBeat();")
r("S0.t+=dt;S0.T+=dt;","S0.t+=dt;S0.T+=dt;if(S0.rc)rcRun(dt);")
r("const S0=A&&A.show;if(!S0)return;A.show=null;","const S0=A&&A.show;if(!S0)return;A.show=null;if(S0.rc){rcStop();rcBack();}",0) if False else None
r("S0=A&&A.show;if(!S0)return;A.show=null;","S0=A&&A.show;if(!S0)return;A.show=null;if(S0.rc){rcStop();rcBack();}")
r("if(!S0.half){arcTipSetup();A.intro=1.5;}}","if(!S0.half){arcTipSetup();A.intro=1.5;}if(S0.post)arcEndScreen(false);}")
r('else if(b.k==="half")s=`At the half','else if(S0.rc&&b.k!=="half")s=rcSay(b);else if(b.k==="half")s=`At the half')
r('if(b.k==="start"&&b.t===q.team&&b.i===q.i||','if((b.k==="start"||b.k==="pog")&&b.t===q.team&&b.i===q.i||')
r('else if(b.k==="half")role="huddle";','else if(b.k==="half"||b.k==="adj"||S0.post)role="huddle";')
r('else if(b.k==="start"){const q=A.P[b.t*5+b.i],M=showMark(q)','else if(b.k==="start"||b.k==="pog"){const q=A.P[b.t*5+b.i],M=showMark(q)')
r('else if(b.k==="keys"||b.k==="half"){','else if(b.k==="fin"){const a=.85-u*.7;e=[47+44*Math.sin(a),15-u*3,25+44*Math.cos(a)];c=[47,7,22];fv=.86;}\n else if(b.k==="keys"||b.k==="half"||S0.rc){')
r('else if(b.k==="half")shHalf(','else if(S0.rc&&b.k!=="half")rcHud(c,{t,b,A,S0,P,VW,VH,box,tx,wrap,bd,al,tc,t2,on,hd,GOLD,INK,wipe});\n else if(b.k==="half")shHalf(')
r('b.k==="half"?"Any button to go on":"Any button to skip"','S0.rc?`Any button for the next one${GP.use?`, ${gpName("o")} to finish`:""}`:"Any button to skip"')
i,j=body("shHalf");c=s[i:j];assert c.count("A.P.filter(z=>z.team===s)")==1;s=s[:i]+c.replace("A.P.filter(z=>z.team===s)","A.ros[s].slice()")+s[j:]
r("q=r<10?A.P[r]:null,dx","q=r<10&&!(g.rp&&g.rp.hl)?A.P[r]:null,dx")
r('"Straight to the tip."]};','"Straight to the tip, with no halftime or postgame show."]};')
r("if(A.pm){gpLet();","if(A.show&&A.show.rc&&hit(1)){showEnd();return;}\n if(A.pm){gpLet();")
# five fouls to count screen keeps using the same settled numbers
r("const short=!quit&&A.mins<20;if(!quit){if(!A.fg9)A.fg9={a:arcSnap()};if(short&&!A.fg9.f)A.fg9.f=arcStretch(A.fg9.a);arcSnapSet(short&&arcFullOn()?A.fg9.f:A.fg9.a);arcTos();}","const short=!quit&&A.mins<20;if(!quit)arcSettle();")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok late")
