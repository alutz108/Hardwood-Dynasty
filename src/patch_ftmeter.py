# Free throws: the meter is up before you press, it fills slowly, and the shooter's touch sets the speed and the size of the green
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("/* pass button: let the rest of them go up without you */",'''/* a good foul shooter has a calm, slow meter and a wide green. A poor one has to be quicker and sharper.
   Tired legs and a loud road gym speed it up too, because they are already in his percentage */
const FTMG=.72;
function ftmK(q){return clamp((arcFtPct(q)-.52)/.24,0,1);}
function ftmT(q){return 1.0+.70*ftmK(q);}
function ftmW(q){return .062+.078*ftmK(q);}
/* the body waits with the ball, then goes up so it leaves his hand right at the green */
function ftmRaw(q,raw){const F=ARC.ft;if(!F||F.q!==q||q.team!==0)return raw;const rt=formOf(q).rt,T=F.T9||ftmT(q),L=T-rt,h=.10*rt;return raw<L?h*raw/L:h+(rt-h)*(raw-L)/rt;}
function ftmGrade(F,off){const a=Math.abs(off)/F.W9;return a<=1?0:a<=2.3?1:a<=4?2:3;}
function ftmHud(c,g){const A=ARC,F=A.ft;if(!F||F.q.team!==0||F.q.rx===undefined)return;const q=F.q,on=A.aDown&&F.ph==="set";if(F.ph==="set"&&!on)F.mk=null;if(F.ph==="air"&&F.live&&F.mk&&g.t-F.mk.t>.9)return;
 const T=on&&F.T9||ftmT(q),W=on&&F.W9||ftmW(q),M=F.mk,H=clamp(g.chh*.34,120,270),w=clamp(H*.105,14,26),p=g3Pt([q.rx,3.2,q.ry]),e=g3Pt([q.rx,3.2,q.ry+1]);if(!(p[2]>0))return;const u=Math.max(20,Math.hypot(e[0]-p[0],e[1]-p[1])),x=clamp(p[0]-u*2.3-w,16,g.cw-w-16),y=clamp(p[1]-H*.62,g.cw<600?130:100,g.chh-H-16),tw=M?M.w:W/T*FTMG,f=M?M.f:on?clamp((performance.now()-A.aT)/1000/T*FTMG,0,1):0,Y=v=>y+H*(1-v),bar=(a,b,col,q2)=>{const z=q2||0;c.fillStyle=col;c.fillRect(x+z,Y(b),w-z*2,Math.max(1,Y(a)-Y(b)));};
 c.globalAlpha=1;c.fillStyle="rgba(8,12,20,.88)";c.beginPath();if(c.roundRect)c.roundRect(x-5,y-5,w+10,H+10,7);else c.rect(x-5,y-5,w+10,H+10);c.fill();bar(0,1,"rgba(255,255,255,.13)");
 const lo=FTMG-tw,hi=Math.min(1,FTMG+tw);bar(Math.max(0,FTMG-tw*2.3),Math.min(1,FTMG+tw*2.3),"rgba(255,206,74,.55)");
 if(f>0)bar(0,f,M?M.c:f>hi?"#ff5a4a":"#ffffff",3);bar(lo,hi,f>=lo&&f<=hi?"#5dffa3":"rgba(46,214,118,.88)");
 c.fillStyle="#fff";c.fillRect(x-5,Y(f)-2,w+10,4);
 if(M){c.font=g3Font(900,g.cw<600?14:19);c.textAlign="center";c.textBaseline="middle";c.lineWidth=5;c.strokeStyle="rgba(6,10,18,.9)";const tx=Math.max(x+w/2,46);c.strokeText(M.s,tx,y-20);c.fillStyle=M.c;c.fillText(M.s,tx,y-20);}}
/* pass button: let the rest of them go up without you */''')
# the button
r("if(F.w<.25)return;A.aDown=1;A.aT=performance.now();return;}","if(F.w<.25)return;A.aDown=1;A.aT=performance.now();F.T9=ftmT(q);F.W9=ftmW(q);return;}")
r("rt=formOf(q).rt;if(t<.13){A.aDown=0;return;}const v=clamp(1-Math.abs(t-rt)/.34,0,1),p=arcFtPct(q),c=v>=.85?p+(1-p)*.62:v>.6?p:v>.3?p-.22:p-.45,off=t-rt;A.fbk={q,t:1.1,s:v>=.85?\"PERFECT\":off<0?\"EARLY\":\"LATE\",c:v>=.85?\"#3df08a\":v>.6?\"#ffd45a\":\"#ff7a6b\"};arcFtShot(R()<c,off);}",
  "T=F.T9||ftmT(q);if(t<.20){A.aDown=0;return;}const off=t-T,v=ftmGrade(F,off),p=arcFtPct(q),c=[p+(1-p)*.62,p,p-.22,p-.45][v],col=[\"#3df08a\",\"#ffd45a\",\"#ff7a6b\",\"#ff7a6b\"][v];F.mk={t:A.gl?A.gl.t:0,f:clamp(t/T*FTMG,0,1),w:F.W9/T*FTMG,c:col,s:v===0?\"PERFECT\":off<0?\"EARLY\":\"LATE\"};arcFtShot(R()<c,clamp(off,-.3,.3));}")
r("(performance.now()-A.aT)/1000>formOf(q).rt*1.95)arcFtBtn(false)","(performance.now()-A.aT)/1000>(F.T9||ftmT(q))/FTMG)arcFtBtn(false)")
# the body
r("const rel=.95-q.fol,raw=q.team===0?(q.pmp>0?.1:(performance.now()-A.aT)/1000)","const rel=.95-q.fol,raw=q.team===0?(q.pmp>0?.1:ftmRaw(q,(performance.now()-A.aT)/1000))")
r("raw=q.team===0?(q.pmp>0?(.24-q.pmp)*1.7:(performance.now()-A.aT)/1000)","raw=q.team===0?(q.pmp>0?(.24-q.pmp)*1.7:ftmRaw(q,(performance.now()-A.aT)/1000))")
# the picture
r("if(A.aDown&&A.ball.h===me){const f=clamp(","if(A.aDown&&A.ball.h===me&&!A.ft){const f=clamp(")
r("function arcFtHud(c,g){const A=ARC,F=A.ft;if(!F)return;","function arcFtHud(c,g){const A=ARC,F=A.ft;if(!F)return;ftmHud(c,g);")
r("LET GO AT THE TOP","LET GO IN THE GREEN")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok ftmeter")
