# Attack the rim: athletes who drive throw it down, bodies meet in the air, open threes are worth taking
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---- who dunks
i=s.index("function dkOK(q,d,con){");j=s.index("/* the computer has to earn it too */")
s=s[:i]+'''/* the legs it takes at each spot: point guards need real hops, everybody bigger just needs a runway */
const RRK=[73,62,60,56,54],RRC=[76,68,66,62,60];
function rrLeg(q){const tall=(q.p.ht||78)>=79,T=q.team===0?RRK:RRC;return q.r.dnk>=Math.min(T[q.i]||60,tall?T[2]:99)-(q.team===0&&ARC.keys.Shift?3:0);}
function rrTo(q,d){return ((rimOf(q.team)-q.x)*q.vx+(25-q.y)*q.vy)/(d||1);}
/* your stick is pushed at the basket: that means attack */
function rrGo(q,d){if(q!==ARC.P[ARC.ctrl]||q.team!==0||q.post)return false;const k=arcKeyDir2();return !!k.m&&(k.x*(rimOf(0)-q.x)+k.y*(25-q.y))/((d||1)*(Math.hypot(k.x,k.y)||1))>.6;}
function dkOK(q,d,con){const k=q.r.dnk,me=q.team===0,big=q.i>=3||(q.p.ht||78)>=81,sp=Math.hypot(q.vx,q.vy),n=dkPath(q,d);if(!rrLeg(q))return false;
 /* no runway: he has to be right there with a little room */
 if((sp<6||rrTo(q,d)<2.5)&&!(me&&d<8&&rrGo(q,d)))return d<(big?4.8:3.8)&&(big||q.i>=1&&k>=70)&&n<2&&(me?con>2||k>=78:con>3&&R()<clamp((k-60)/36,0,.8));
 /* on the move: you pushed the button, he goes and gets it. Only a real wall makes him think */
 if(me)return n<2||k>=82||R()<clamp((k-55)/45,.15,.6);
 if(n>1)return k>=84&&R()<.25;if(n||con<2.2)return k>=70&&R()<clamp((k-62)/40,.1,.55);return R()<clamp((k-48)/36,.3,.95);}
'''+s[j:]
r("base=lob===\"oop\"?.98:lob===\"put\"?.88:lob?.80:con<3?clamp(.74+adv,.60,.88):1.02;","base=lob===\"oop\"?.98:lob===\"put\"?.88:lob?.80:con<3?clamp(.74+adv,.60,.88):dkPath(q,d)?.93:1.02;")
r("me.post?arcPostFin(me,d):d<8.5&&to>5||","me.post?arcPostFin(me,d):d<8.5&&to>5||rrLeg(me)&&dkPath(me,d)<2&&(d<11&&to>7||d<8&&rrGo(me,d))||")
r("!A.keys.Shift&&Math.hypot(me.vx,me.vy)<5)","!A.keys.Shift&&Math.hypot(me.vx,me.vy)<5&&!(rrLeg(me)&&rrGo(me,d)))")
r("jt=k.t-(k.T-.34);if(jt>0){V.z=Math.min(2.1,8.6*jt-9*jt*jt);","jt=k.t-(k.T-.46);if(jt>0){V.z=Math.min(1.9+clamp((V.r.blk-50)/50,0,1)*.7,10.6*jt-10.5*jt*jt);")
# ---- somebody goes up with him
r("V=s&&s.by===q&&s.vic;if(!V||V.dk||s.blk||V===A.P[A.ctrl]||k.t>=k.T)return;","V=s&&s.by===q&&(s.vic||(s.ac===undefined?s.ac=rrUp(q,k,s):s.ac));if(!V||V.dk||s.blk||V===A.P[A.ctrl]||k.t>=k.T)return;")
r("/* the shot blocker who meets him up there */",'''/* a helper near the basket decides to challenge it */
function rrUp(q,k,s){const A=ARC,P=k.pl,me=A.P[A.ctrl];if(s.blk||P.air)return null;if(s.foul&&s.flr&&s.flr!==me&&!s.flr.dk&&!(s.flr.stuck>0))return s.flr;const tx=k.rim-P.ux*1.9,ty=25-P.uy*1.9;let b=null,bd=2+(k.T-k.t)*8;A.P.forEach(z=>{if(z.team===q.team||z===me||z.dk||z.z>0||z.stuck>0||z.lag>.2||z.kd9)return;const e=Math.hypot(z.x-tx,z.y-ty);if(e<bd){bd=e;b=z;}});return b&&R()<.42+b.r.blk*.005?b:null;}
/* bodies meet up there. The stronger man holds his line, the other one feels it */
function rrHit(q,k){const A=ARC,s=A.ball.shot,g=A.gl;if(k.ac9||q.ap!=="a"||q.z<.45||!g||!g.hp||!s||s.by!==q||k.pl&&k.pl.air)return;let V=null,bd=2.35;A.P.forEach(z=>{if(z.team===q.team||z.kd9||z.dk)return;const e=arcD2(z,q)+(z.z>.25?0:.75);if(e<bd&&Math.abs(z.z-q.z)<3){bd=e;V=z;}});if(!V)return;k.ac9=1;
 const me=A.P[A.ctrl],air=V.z>.25,L=arcD2(V,q)||1,nx=(V.x-q.x)/L,ny=(V.y-q.y)/L,M=hpMass(q,V),pw=clamp(.55+(k.pl?Math.hypot(k.pl.ex-k.pl.gx,k.pl.ey-k.pl.gy)/(k.pl.ta||.6)*.03:.2),.5,1)*(air?1:.7),e=arcStr(q)-arcStr(V,true);
 arcThud(q,V,pw*1.15);q.hp.hx-=nx*pw*2.2*M[0];q.hp.hz-=ny*pw*2.2*M[0];if(q===me||V===me)gpBuzz(110,.35+.4*pw);
 if(k.lay)q.hit9={x:(q.hit9?q.hit9.x*.5:0)-nx*.9*pw*M[0],y:(q.hit9?q.hit9.y*.5:0)-ny*.9*pw*M[0],a:Math.max(0,k.t-k.pl.tg)};
 if(e>.25&&V!==me&&!s.blk&&!s.vic){V.biT=.20;V.bix=nx*(3+e*2);V.biy=ny*(3+e*2);V.biS=0;}
 const end=k.lay?k.pl&&k.pl.rt:k.T;if(s.made&&!s.blk&&!s.foul&&!s.vic&&k.t<end-.03&&R()<clamp(.13-e*.06+(air?.05:-.05)+(V===me&&air?.07:0),.02,.30)*(k.lay?1:.8)){s.made=false;if(!k.lay)k.made=false;s.ac8=1;}}
/* the shot blocker who meets him up there */''')
r("if(k.lay&&k.pl){lyStep(q,k,dt);return;}","if(k.lay&&k.pl){lyStep(q,k,dt);rrHit(q,k);return;}")
r("  dkStep(q,k,dt);});}","  dkStep(q,k,dt);rrHit(q,k);});}") if s.count("  dkStep(q,k,dt);});}")==1 else r(" dkStep(q,k,dt);});}"," dkStep(q,k,dt);rrHit(q,k);});}")
r("hw=h9?dkS(clamp(a*2.6,0,1))*.75:0;","hw=h9?h9.w=dkS(clamp((a-(h9.a||0))*2.6,0,1))*.75:0;")
r("(h9?h9.x*.75:0)","(h9?h9.x*(h9.w||0):0)");r("(h9?h9.y*.75:0)","(h9?h9.y*(h9.w||0):0)")
# a bump at the takeoff has to use its own ramp
# ---- room to shoot: the farther off he is, the easier the three
r("function arcShoot(q,qual,lob,fin){","""/* 0 with a man on him, 1 when nobody is within about nine feet */
const rrOpen=c=>clamp((c-3.6)/4.6,0,1);
/* how open he was when he started counts as much as how open he is when it leaves. A hand right in his face still kills it */
const rrOp=(q,c)=>{const J=q.jm;return J&&J.o0?Math.min(c+2.8,(c+Math.max(c,J.o0))/2):c;};
const rrWin=q=>Math.hypot(rimOf(q.team)-q.x,25-q.y)>21.5?1+.55*rrOpen(rrOp(q,arcContest(q))):1;
function arcShoot(q,qual,lob,fin){""")
r("*(q.team===1?CPK[kind]:1)*","*(q.team===1?CPK[kind]:1)*(kind==='three'&&d<30?1+rrOpen(rrOp(q,cn9))*(q.team===0?.26:.08):1)*")
r("rt=formOf(me).rt,q=clamp(1-Math.abs(t-rt)/.38,0,1);A.tm=t-rt;","rt=formOf(me).rt,q=clamp(1-Math.abs(t-rt)/(.38*rrWin(me)),0,1);A.tm=t-rt;")
r('arc(.40,.60,"rgba(52,211,120,.55)",7);if(f>.01)arc(0,f,Math.abs(f-.5)<.105?','const ow=.10*rrWin(me);arc(.5-ow,.5+ow,"rgba(52,211,120,.55)",7);if(f>.01)arc(0,f,Math.abs(f-.5)<ow+.005?')
r("if(!q.dk)q.jm=jmPick(q);return;}","if(!q.dk){q.jm=jmPick(q);if(q.jm)q.jm.o0=Math.min(12,arcContest(q));}return;}")
# ---- your own challenge bothers a dunk too
r("if(!s.fl&&s.made&&s.fnp&&R()<.30)s.made=false;","if(!s.fl&&s.made&&(s.fnp&&R()<.30||s.dkp&&!s.vic&&R()<.24)){s.made=false;if(s.dkp&&s.by.dk)s.by.dk.made=false;}")
# the computer's athletes look to attack
r("dv=lanes.v+((h.r.fin+h.r.dnk)/2-68)*.004","dv=lanes.v+(h.i>0&&h.i<4&&h.r.dnk>=72?.05+(h.r.dnk-72)*.002:0)+((h.r.fin+h.r.dnk)/2-68)*.004")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok rimrun")
