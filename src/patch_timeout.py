# Timeout is one press, any time. With the ball or on a dead ball it's right away, otherwise it comes at the next whistle. No full screen
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
i=s.index("function arcTimeout(){if(ARC&&ARC.ft){return;}");j=s.index("\n",i)
s=s[:i]+"""function arcTimeout(){const A=ARC;if(!A||A.result||A.show||A.showW||A.intro>0||A.eh||A.state==="tip")return;const h=A.ball.h,L=A.tos[0];
 if(L<=0){toTab("No timeouts left","");arcSay("You're out of timeouts.");return;}
 if(!A.ft&&A.off===0&&(A.state==="live"&&h&&h.team===0||A.state==="inbound"&&h)){A.toQ=0;const x=A.ibs?A.ibs.gx:h.x,y=A.ibs?A.ibs.y:h.y,qk=GP.use&&qkOn();toUse();A.ibs=null;arcOut(0,x,y,{cut:1,wait:qk?2.7:0});if(A.ibs&&!qk&&!UI.noTo)arcDMenu(true);else toCard(A.ibs?"ib":"off");return;}
 /* they have it: it waits for the whistle. Press again and it's off */
 if(A.toQ){A.toQ=0;toTab("Timeout canceled","");return;}A.toQ=1;A.toP=A.per;if(A.state!=="dead")toTab("Timeout at the next whistle","Or their next basket. Press again to cancel");}
function toUse(){const A=ARC;crTO(0);A.tos[0]--;A.rn=[0,0];A.leg=A.leg.map(v=>Math.min(1,v+.25));arcRest(.14);const b=document.getElementById("arcTO");if(b)b.textContent=`Timeout (${A.tos[0]})`;arcSfx("whistle");if(A.gl)A.gl.exT=1;arcSay(`Timeout, ${A.u.name}. ${A.tos[0]} left.`,"TIMEOUT");}
function toTab(t,sb){if(ARC.qk&&!ARC.qk.fin)ARC.qk=null;qkDraw(`<div class="qkr ok to"><i>T</i><b>${esc(t)}</b>${sb?`<span>${esc(sb)}</span>`:""}</div>`,sb?2600:1500);}
/* coming out of it you can call something, or just play */
function toCard(side){const A=ARC;if(!(GP.use&&qkOn())){toTab(`Timeout, ${A.tos[0]} left`,"");return;}A.qk={side,d:"u",pg:0,to:1};qkShow();}
/* a dead ball: take it now if it was asked for */
function toHas(){const A=ARC;if(!A.toQ)return false;if(A.toP!==A.per||A.tos[0]<=0||A.clock<=0||A.eh){A.toQ=0;return false;}return true;}
function toRun(team){if(!toHas())return false;const A=ARC;A.toQ=0;toUse();A.mk9=0;A.state="dead";A.timer=2.7;A.nx=team;A.next=()=>arcInbound(team);toCard(team?"def":"off");return true;}
function toIb(){if(!toHas())return false;const A=ARC,S=A.ibs;A.toQ=0;toUse();if(A.ros)arcSubs(null,1);A.timer=2.7;A.next=arcIbReady;toCard(S.team?"def":"ib");return true;}"""+s[j:]
r("function arcInbound(team){if(ARC.clock<=0){arcPeriodEnd();return;}if(arcRunTO(team))return;","function arcInbound(team){if(ARC.clock<=0){arcPeriodEnd();return;}if(toRun(team)||arcRunTO(team))return;")
r("function arcIbReady(){const A=ARC,S=A.ibs;if(!S)return;","function arcIbReady(){const A=ARC,S=A.ibs;if(!S)return;if(toIb())return;")
# the list after a timeout says so and stays up longer
r("qkDraw(`<h4>${esc(I.T)}</h4>${I.L.map((z,i)=>qkRow(\"ulrd\"[i],z.t,z.s,z.on?\" on\":\"\")).join(\"\")}`,4200);}","qkDraw(`<h4>${A.qk.to?`<em>Timeout, ${A.tos[0]} left</em>`:\"\"}${esc(I.T)}</h4>${I.L.map((z,i)=>qkRow(\"ulrd\"[i],z.t,z.s,z.on?\" on\":\"\")).join(\"\")}`,A.qk.to?7500:4200);}")
r(".qkr.ok i{background:#2fae62;color:#fff}",".qkr.ok i{background:#2fae62;color:#fff}.qkr.to i{background:#ffbd1a;color:#111;font-weight:800}.qkr.to span{white-space:normal;line-height:1.2}#arcQk h4 em{display:block;font-style:normal;color:#ffbd1a;font-size:1.15em;margin-bottom:2px}")
# everywhere else it's offered
r('const to=A.off===0&&A.tos[0]>0&&!A.ft&&(A.state==="live"&&A.ball.h||A.state==="inbound"&&A.ibs);return [','const to=A.tos[0]>0&&!busy,to1=!A.ft&&A.off===0&&(A.state==="live"&&A.ball.h||A.state==="inbound");return [')
r('s:to?"Rests your players and draws up a play":A.tos[0]<=0?"You\'re out of timeouts":"You need the ball to call one"','s:A.tos[0]<=0?"You\'re out of timeouts":to1?"Rests your players and stops their run":"Comes at the next whistle or basket"')
r('if(k==="z"&&!e.repeat)arcHelpSw();','if(k==="z"&&!e.repeat)arcHelpSw();if(k==="t"&&!e.repeat)arcTimeout();')
r('["C","Camera"],["P or Esc","Pause"]];','["C","Camera"],["T","Timeout"],["P or Esc","Pause"]];')
r('[n("cam"),"Camera"],[n("tmo"),"Timeout"],','[n("cam"),"Camera"],[n("tmo")+" or touchpad","Timeout"],',1) if s.count('[n("cam"),"Camera"],[n("tmo"),"Timeout"],')==1 else r('[n("tmo"),"Timeout"]','[n("tmo")+" or touchpad","Timeout, any time"]',2)
r('tmo:["Timeout",""]','tmo:["Timeout","Any time. Without the ball it comes at the next whistle or basket"]')
open("index_fo.html","w").write(s)
print("ok timeout")
