# Turbo you can feel. Top speed now comes from his speed rating (a quick guard near 24 feet a second, a slow center near 15), first for the man you control, then for everybody who has a reason to run:
# fast break lanes, drives, men getting back and the man guarding a sprinter. The price is the ball: at full speed it is harder to turn, easier to strip, and a loose handle can lose it.
# And an open shooter who gets a kick-out from a drive lets it go.
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function arcSpd(q){","""/* ============ flat out ============ */
function tbTop(q){const A=ARC,b=A.ball.h===q;return (13.0+(clamp(q.r.spd,35,99)-40)*.224)*(1-.14*arcTired(q))*(.92+.08*A.leg[q.team])*(b?.885+clamp(q.r.drb-50,-10,49)*.0021:1)*(A.cls?GSPD[arcGsp()][1]:1.04)*(q.bdS>0?.2:q.rdS>0&&b?q.rdS:1)*(q.z>0?.5:1)*(q.lgK===undefined?1:q.lgK);}
/* how well he keeps it on a string: 0 is a shaky big man, 1 is a point guard */
const tbCt=q=>clamp((q.r.drb+arcSk(q,'drb')*4-50)/44,0,1);
/* how hard the man with the ball is running, and what that does to his dribble. True when he loses it */
function tbTick(dt){const A=ARC,b=A.ball,h=b.h;A.P.forEach(q=>{if(q!==h&&q.tbv)q.tbv=0;if(q.ko>0)q.ko-=dt;if(q.bob>0)q.bob-=dt;});if(!h||A.state!=="live"||A.ft||A.ibs)return false;const v=Math.hypot(h.vx,h.vy),on=h.team===0&&h===A.P[A.ctrl]?A.keys.Shift&&A.turbo[0]>.05&&!h.post:true,w=on&&h.z<=0&&!h.post&&!h.dk&&!h.jm?clamp((v-13.5)/4.5,0,1):0;h.tbv=(h.tbv||0)+(w-(h.tbv||0))*(1-Math.exp(-dt*7));
 const rim=rimOf(h.team),L=Math.hypot(rim-h.x,25-h.y)||1;if(A.crossed&&L<18&&((rim-h.x)*h.vx+(25-h.y)*h.vy)/L>6)h.kd7=A.clk9||0;
 if(h.tbv>.6)h.tbs=A.clk9||0;
 if(v>2){const ux=h.vx/v,uy=h.vy/v,e=1-Math.exp(-dt*5.5);h.tbx=(h.tbx===undefined?ux:h.tbx)+(ux-(h.tbx||0))*e;h.tby=(h.tby===undefined?uy:h.tby)+(uy-(h.tby||0))*e;}
 if(h.tbv<.5||h.mvT>0||h.bob>0||L<6)return false;const ct=tbCt(h),m=Math.hypot(h.tbx,h.tby)||1,tn=(h.vx*h.tbx+h.vy*h.tby)/(v||1)/m;let k=.004+.014*(1-ct);if(tn<.84)k+=2.0-1.85*ct;/* yanking the stick across at full speed: one roll per cut */let ck=0;if(h.team===0&&on){const d9=arcKeyDir2();h.tct=(h.tct||0)-dt;if(d9.m>.5&&h.tct<=0&&(d9.x*h.vx+d9.y*h.vy)/((d9.m||1)*(v||1))<.55){h.tct=.7;ck=R()<.34-.32*ct;}}
 const D=A.P.some(z=>z.team!==h.team&&z.z<=0&&!(z.stuck>0)&&arcD2(z,h)<4.6&&((z.x-h.x)*h.vx+(z.y-h.y)*h.vy)>v*.8);if(D)k+=2.6-2.35*ct;if(!ck&&R()>=k*h.tbv*(h.team?.55:1)*dt)return false;
 if(R()<.42-.18*ct){arcSay(`${arcName(h)} loses the handle!`);if(h.team===0)gpBuzz(140,.5);h.tbv=0;arcLoose(h,h.vx*1.12+(R()-.5)*7,h.vy*1.12+(R()-.5)*7,2+R()*2);return true;}
 h.bob=.75;h.bdS=.26;h.tbv=0;if(h===A.P[A.ctrl]&&h.team===0){arcSay(`${arcName(h)} bobbles it.`);gpBuzz(80,.35);}return false;}
/* a jumper right out of a full sprint is a harder shot */
function tbSh(q,k){const A=ARC;if(k!=='three'&&k!=='mid'||(A.clk9||0)-(q.tbs===undefined?-9:q.tbs)>.55)return 1;const r=k==='three'?q.r.thr:q.r.mid;return clamp(.84+(r-65)*.004,.80,.95);}
/* a pass out of a drive: does the open man let it go? Decided once, on the catch */
function koGo(h,d,con){const A=ARC;if(!(h.ko>0)||h.koD)return false;h.koD=1;const three=d>21.5,r=three?h.r.thr:h.r.mid;if(d>26||d<9||r<(three?56:62)||arcLate(1)>0&&A.shot>10||arcHoldEnd(1)||A.clock<1)return false;const op=con-(4.3-(r-70)*.035);if(op<-.7||R()>clamp(.62+(r-66)*.020+op*.15,.05,.97))return false;h.dv9=0;arcJump(h);return true;}
function arcSpd(q){""")
# the man you control
r("tb?(A.cls?1.33:1.31):A.walk&&A.off===0?.5:1)","tb?Math.max(1.14,tbTop(q)/Math.max(.1,arcSpd(q))):A.walk&&A.off===0?.5:1)")
r("-.35*(1-arcSk(me,'spd')*.09)","-.30*(1-arcSk(me,'spd')*.09)")
r("lt=W*(68+sq*.16);f=clamp(f,-dn,up);","lt=W*(68+sq*.16)*(A.ball.h===q&&q.tbv>0?1-(.52-.36*tbCt(q))*q.tbv:1);f=clamp(f,-dn,up);")
r("const up=W*(46+sq*.24)*(1-.42*Math.min(1,sp/24)),dn=","const up=W*(46+sq*.24)*(1-.42*Math.min(1,sp/24))*(A.keys.Shift&&A.turbo[0]>.05&&!q.post?1.32:1),dn=")
# everybody else who has a reason to run
r("function arcFbMove(q,spd){const A=ARC,F=A.fb;if(!F||F.t!==q.team||q===A.ball.h||q.z>0)return false;","function arcFbMove(q,spd){const A=ARC,F=A.fb;if(!F||F.t!==q.team||q===A.ball.h||q.z>0)return false;if(!F.sec)spd=Math.max(spd,tbTop(q)/1.34);")
r("function arcBack(q,spd){const A=ARC,b=A.ball,t=q.team,off=1-t;if(A.state!==\"live\"||!(A.brk>0||A.bt9>0)||arcPressing(t))return false;","function arcBack(q,spd){const A=ARC,b=A.ball,t=q.team,off=1-t;if(A.state!==\"live\"||!(A.brk>0||A.bt9>0)||arcPressing(t))return false;spd=Math.max(spd,tbTop(q)*.97/1.24);")
r("arcMove(h,x,y,sp*(1.05+.10*F.run));return true;}","arcMove(h,x,y,Math.max(sp*(1.05+.10*F.run),tbTop(h)*(.86+.10*F.run)));return true;}")
r("25+(h.y>25?1:-1)*Math.min(3,d*.12),sp*(fast?1.17:1.2));return;}","25+(h.y>25?1:-1)*Math.min(3,d*.12),Math.max(sp*(fast?1.17:1.2),tbTop(h)*(fast?.95:.84)));return;}")
r("if(fast&&d>9){arcMove(h,rim-dirOf(1)*3,25+(h.y>25?2:-2),sp*1.13);return;}","if(fast&&d>9){arcMove(h,rim-dirOf(1)*3,25+(h.y>25?2:-2),Math.max(sp*1.13,tbTop(h)*.93));return;}")
# guarding a man who is flying
r("const slide=.86+(q.r.pdf-65)*.0042,rush=user&&A.keys.Shift&&A.turbo[0]>.05;arcMove(q,gx,gy,spd*(beat?1.13:q.rdg>0?1.12:rush?1.14:user?Math.max(slide,.93)+.03:slide));","const slide=.86+(q.r.pdf-65)*.0042,rush=user&&A.keys.Shift&&A.turbo[0]>.05,k9=clamp((Math.hypot(h.vx,h.vy)-13.5)/4,0,1),v9=spd*(beat?1.13:q.rdg>0?1.12:rush?1.14:user?Math.max(slide,.93)+.03:slide);arcMove(q,gx,gy,v9+(Math.max(v9,tbTop(q)*(beat?1.03:.89+(q.r.pdf-65)*.0036+(user?.03:0)))-v9)*k9);")
r("arcMove(q,px+(tx-px)*sg,py+(ty-py)*sg,spd*(hasB?1:.85)*(.93+q.r.pdf/1000));}","arcMove(q,px+(tx-px)*sg,py+(ty-py)*sg,hasB&&Math.hypot(m.vx,m.vy)>14.5?Math.max(spd,tbTop(q)*.93):spd*(hasB?1:.85)*(.93+q.r.pdf/1000));}")
# the help has to run too
r("const A=ARC,b=A.ball,off=A.off,spd=arcSpd(q);\n if(b.free&&!b.shot){","const A=ARC,b=A.ball,off=A.off;let spd=arcSpd(q);if(q.team!==off&&A.crossed&&b.h&&Math.hypot(b.h.vx,b.h.vy)>14.5&&A.state==='live'&&!(q.stuck>0))spd=Math.max(spd,tbTop(q)*.82);\n if(b.free&&!b.shot){")
# easier to strip at full speed
r("trap*(def[0].r.stl/100)*(1.2-h.r.drb/150)*","trap*(1+(h.tbv||0)*(1.35-1.05*tbCt(h)))*(h.bob>0?2.2:1)*(def[0].r.stl/100)*(1.2-h.r.drb/150)*")
r("(busy?1.5:1)*(vs?.7:1),u=R();","(busy?1.5:1)*(h.bob>0?1.9:vs?(h.tbv>.5?1.15-.45*tbCt(h):.7):1),u=R();")
r("else if(b.h){const h=b.h;b.x=h.x+dirOf(h.team)*.8;","else if(b.h){const h=b.h;if(tbTick(dt)){arcPhys(dt);return;}b.x=h.x+dirOf(h.team)*.8;")
r('*shK(q,kind,qual,cn9,fty,lob)*','*shK(q,kind,qual,cn9,fty,lob)*tbSh(q,kind)*')
# ---------- drive and kick ----------
r("function arcPassTo(q,to){const A=ARC;A.ball.h=null;","function arcPassTo(q,to){const A=ARC;A.ball.h=null;to.koP=A.state===\"live\"&&(A.clk9||0)-(q.kd7===undefined?-9:q.kd7)<.75&&Math.hypot(rimOf(q.team)-to.x,25-to.y)>13&&arcD2(q,to)>8?1:0;")
r("b.pass=null;b.h=to;to.oob=0;if(to.team===0){A.ctrl=A.P.indexOf(to);to.ctG=.34;}","b.pass=null;b.h=to;to.oob=0;to.koD=0;to.ko=to.koP?1.25:0;to.koP=0;if(to.team===0){A.ctrl=A.P.indexOf(to);to.ctG=.34;}")
r("sp=arcSpd(h),sy=arcSys(1),p=A.pl,P=p&&PLAYS[p.k].ph[p.ph],HD=arcHold();","sp=arcSpd(h),sy=arcSys(1),p=A.pl,P=p&&PLAYS[p.k].ph[p.ph],HD=arcHold();if(h.ko>0&&koGo(h,d,con))return;")
r("if(q===arcStar(1)&&r.con>3.4)r.v+=.06;","if(q===arcStar(1)&&r.con>3.4)r.v+=.06;if(h.dv9>0&&r.d>21&&q.r.thr>=66&&r.con>5&&r.r<.36)r.v+=.16+(q.r.thr-66)*.005;")
r('<p class="sm"><b>Fast breaks:</b> after a steal or a rebound,','<p class="sm"><b>Turbo:</b> top speed comes from his speed rating, so a quick guard pulls away from a big man. The ball is harder to handle at full speed. Cut hard or run at a set defender with a weak handle and he can bobble it or lose it, and it is easier to strip. Let go of turbo before you make a move.</p><p class="sm"><b>Fast breaks:</b> after a steal or a rebound,')
r('kind="three";base=.35;','kind="three";base=.336;')
open("index_fo.html","w").write(s)
print("ok run")
