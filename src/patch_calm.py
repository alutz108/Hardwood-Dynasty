# The way the old TV-style games play: five men, five spots. A man holds his ground, one thing happens at a time, the ball handler sets it up, and the defense only shifts when the ball does
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- helpers ----------
r("function arcSpot(q,off,dt){","""/* ---- the settled half court ---- */
function hhC(){const A=ARC;return !!(A&&A.cls&&A.crossed&&A.state==='live'&&!(A.brk>0)&&!A.fb&&!arcPressing(1-A.off)&&!arcHurry(A.off));}
/* once he's on his spot he stays there until the spot has really moved */
function hhHold(q,x,y,Rr){const d=Math.hypot(x-q.x,y-q.y);if(q.hhS&&(ARC.clk9||0)-q.hhA<.2?d<Rr:d<.9){q.hhS=1;q.hhA=ARC.clk9||0;arcSteer(q,0,0);return true;}q.hhS=0;return false;}
/* only one man away from the ball is on the move at a time */
function hhBusy(q){const K=ARC.hhK;return !!(K&&K.u>(ARC.clk9||0)&&K.q!==q);}
function hhTake(q,t){ARC.hhK={q,u:(ARC.clk9||0)+t};}
const HHS=[-1.4,-.85,-.42,0,.42,.85,1.4];
function hhNew(q,off,h){const A=ARC,O=A.P.filter(z=>z.team===off&&z!==q&&z!==h&&z.ring&&!z.cut).map(z=>z.th||0),ht=arcTh(off,h.x,h.y);let b=0,bs=-9;for(const t of HHS){const v=Math.min(.8,Math.abs(ht-t)*1.05,...O.map(o=>Math.abs(o-t)))-Math.abs(t-(q.th||0))*.22;if(v>bs){bs=v;b=t;}}return b;}
function hhSpot(q,off,h,dt,zone,sy){const A=ARC,now=A.clk9||0,ht=arcTh(off,h.x,h.y),hd=Math.hypot(h.x-rimOf(off),h.y-25);let gap=9;for(const z of A.P)if(z.team===off&&z!==q&&(z===h?hd>13:z.ring&&!z.cut))gap=Math.min(gap,Math.abs(q.th-(z===h?ht:z.th||0)));
 /* somebody is standing where he's standing: go find room */
 if(gap<.25||arcD2(q,h)<7.5){q.hhX=(q.hhX||0)+dt;if(q.hhX>.5&&(!hhBusy(q)||q.hhX>1.3)){q.hhX=0;q.th=hhNew(q,off,h);hhTake(q,1.9);}}else q.hhX=0;
 /* now and then a man works to get open: a step in and right back out, or a slide to the next spot over */
 if(A.hhN===undefined||A.hhP!==A.poN){A.hhP=A.poN;A.hhN=now+2.2+R()*2;}if(now>A.hhN&&!hhBusy(null)&&!A.pr){const L=A.P.filter(z=>z.team===off&&z!==h&&z.ring&&!z.cut&&!z.scr),z=L.length?pick(L):null;A.hhN=now+(3.8+R()*3)*({mot:.7,spc:1.15,slow:1.25,run:.8}[sy]||1);if(z){if(R()<.62){z.hhV=now+.62;hhTake(z,1.5);}else{const o=z.th;z.th=-9;const e=o+(R()<.5?-1:1)*.5,ok=e>-1.42&&e<1.42&&A.P.every(m=>m.team!==off||m===z||!m.ring&&m!==h||Math.abs((m===h?ht:m.th||0)-e)>.5);z.th=ok?e:o;if(ok)hhTake(z,1.8);}}}
 const v=q.hhV>now,p=arcRing(off,q.th,(zone||sy==='spc'?24.8:24.2)-(v?6.5:0));if(v&&Math.abs(q.th)>1.1){p[0]+=(rimOf(off)-p[0])*.12;p[1]+=(25-p[1])*.3;}const d=Math.hypot(p[0]-q.x,p[1]-q.y);if(!v&&hhHold(q,p[0],p[1],2.4))return [q.x,q.y,0];q.hhS=v?0:q.hhS;return [p[0],p[1],v?1.05:d>10?.95:d>4?.82:.62];}
function arcSpot(q,off,dt){""")
# ---------- away from the ball ----------
r("if(q.i===1){A.cutT-=dt;if(A.cutT<=0){A.cutT=1.5+R()*1.4;const c=","const hc9=hhC()&&!!h&&!zone9(zd);if(q.i===1){A.cutT-=dt;if(A.cutT<=0&&hc9&&hhBusy(null))A.cutT=.5;if(A.cutT<=0){A.cutT=1.5+R()*1.4;const c=")
r("function hhBusy(q){","const zone9=z=>z in DZ;\nfunction hhBusy(q){")
r("A.cutT=(A.cls?1.65:1)*(2.2+R()*2)","A.cutT=(A.cls?2.8:1)*(2.2+R()*2)")
r("if(z.r.dnk>=58&&R()<.55)arcCut(z);else z.cut={t:1.7,s:z.y>25?-1:1};}}}","if(z.r.dnk>=58&&R()<.55)arcCut(z);else z.cut={t:1.7,s:z.y>25?-1:1};if(hc9)hhTake(z,2.6);}}}")
r("if(R()<({mot:.5,spc:.2,slow:.3}[arcSys(off)]||.36)*(A.cls?.65:1))z.cut={t:1.7,s:z.y>25?-1:1};","if(R()<({mot:.5,spc:.2,slow:.3}[arcSys(off)]||.36)*(A.cls?.36:1)&&!(hc9&&hhBusy(z))){z.cut={t:1.7,s:z.y>25?-1:1};if(hc9)hhTake(z,2);}")
r("q.mo=q.fl9?1.5+R()*1.1:2+R()*2.4;if(Math.abs(by-25)>3)q.sd9=","q.mo=(q.fl9?1.5+R()*1.1:2+R()*2.4)*(hc9?2.3:1);if(Math.abs(by-25)>(hc9?7:3))q.sd9=")
r("return q.fl9?[mir(off,75.5),25+(by>25?5.5:-5.5),.95]:[mir(off,hd<14?89.5:87.5),25+q.sd9*(hd<14?11.5:9),hd<17?.8:.42];}","{const T=q.fl9?[mir(off,75.5),25+(hc9?q.fs9||(q.fs9=by>25?1:-1):by>25?1:-1)*5.5,.95]:[mir(off,hd<14?89.5:87.5),25+q.sd9*(hd<14?11.5:9),hd<17?.8:hc9?.7:.42];if(!q.fl9)q.fs9=0;if(hc9&&hhHold(q,T[0],T[1],2.2))return [q.x,q.y,0];return T;}}")
r("q.ring=true;if(q.th===undefined)q.th=[0,-.85,.85,-1.4,1.4][q.i];let F=0,gap=9;","q.ring=true;if(q.th===undefined)q.th=[0,-.85,.85,-1.4,1.4][q.i];if(hc9)return hhSpot(q,off,h,dt,zone,sy9);let F=0,gap=9;")
# a drive: only move if it really gets him open
r("q.rlT=.22+R()*.12;","q.rlT=(A.cls?.38:.22)+R()*.12;")
r("-Math.abs(e)*3.2-Math.max(0,11-g)*.45;","-Math.abs(e)*(A.cls?4.4:3.2)+(A.cls&&!e?1.5:0)-Math.max(0,11-g)*.45;")
# ---------- walking it up: everybody goes to his spot instead of waiting at half court ----------
r("if(q.i){const tgt=[null,[50,42],[50,8],[56,32],[58,18]][q.i];","if(q.i&&A.cls&&!arcPressing(1-off)&&!(A.brk>0)&&!arcHurry(off)&&q.i<5){if(A.wkP!==A.poN){A.wkP=A.poN;A.wkS=R()<.5?-1:1;}const sg=A.wkS,sy=arcSys(off),big=q.i===4&&((q.r.thr||0)<(sy==='spc'?60:70)||sy==='post');let p;if(q.i===1&&b.h&&mir(off,b.h.x)<36)p=[mir(off,56),25+sg*15];else if(big){q.sd9=sg;q.fl9=0;q.mo=2.5+R()*2;p=[mir(off,87.5),25+sg*9];}else{q.th=sg*[0,.85,-1.4,-.72,1.4][q.i];q.ring=true;p=arcRing(off,q.th,24.2);}if(!hhHold(q,p[0],p[1],2.2))arcMove(q,p[0],p[1],spd*(q.i===1?.95:1.16));return;}if(q.i){const tgt=[null,[50,42],[50,8],[56,32],[58,18]][q.i];")
# ---------- defense: hold the gap, shift when the ball does ----------
r("ty=25+(h?(h.y-25)*.32:0);arcMove(q,px+(tx-px)*sg,py+(ty-py)*sg,","ty=25+(h?(h.y-25)*.32:0);if(!hasB&&hhC()&&!(h&&h.dv9>0)&&Math.hypot(m.vx,m.vy)<9&&!arcDriveOn(off)&&arcD2(q,m)<Math.hypot(px+(tx-px)*sg-m.x,py+(ty-py)*sg-m.y)+1&&hhHold(q,px+(tx-px)*sg,py+(ty-py)*sg,h&&arcD2(h,m)<19?1.7:2.4))return;arcMove(q,px+(tx-px)*sg,py+(ty-py)*sg,")
r("if(!hasB&&L>16){x=rim+(x-rim)*16/L;y=25+(y-25)*16/L;}arcGo(","if(!hasB&&L>16){x=rim+(x-rim)*16/L;y=25+(y-25)*16/L;}if(!hasB&&hhC()&&Math.hypot(m.vx,m.vy)<9&&!arcDriveOn(off)&&arcD2(q,m)<Math.hypot(x-m.x,y-m.y)+1&&hhHold(q,x,y,2.4))return true;arcGo(")
r("rx=now=>now-(z.ch||0)<.12+Math.max(0,72-q.r.pdf)*.004;arcGo(","rx=now=>now-(z.ch||0)<.12+Math.max(0,72-q.r.pdf)*.004;if(hhC()&&!flying&&!arcDriveOn(off)&&hhHold(q,x,clamp(y,2,48),2))return true;arcGo(")
# ---------- the computer's ball handler sets it up ----------
r("if(A.hb9!==h){A.hb9=h;A.hT=0;A.br9=.14+R()*.20;h.dv9=0;h.pT=0;}A.hT+=dt;","""const cm=hhC();if(A.xP9!==A.poN){A.xP9=A.poN;A.xT9=0;A.su9=({mot:1.1,spc:1.4,run:.4,post:1.7,slow:2.5}[sy]||1.2)+R()*1.5;}if(A.crossed)A.xT9+=dt;else A.xT9=0;if(A.hb9!==h){A.hb9=h;A.hT=0;A.br9=.14+R()*.20+(cm&&!(con>4.6&&h.r.thr>=68)&&d>14?.35+R()*.45:0);h.dv9=0;h.pT=0;h.prT=0;if(cm&&d>14){h.pr9=clamp(arcTh(1,h.x,h.y),-1.1,1.1);h.prT=1.3+R()*1.8;h.hhS=1;h.hhA=A.clk9||0;}}A.hT+=dt;const su=cm&&A.xT9<A.su9&&A.shot>10;""")
r("  const rush=con<2.4&&A.hT>.8?.05:0,","  /* he's still getting everybody where they belong */\n  if(su&&!p&&!(sNow>T+.10&&con>5)&&!(bp&&bp.v>T+.16)&&!(d<14)){hhRoam(h,dt,d,con,sp,cm);return;}\n  const rush=con<2.4&&A.hT>.8?.05:0,")
r("function arcCpuOffense(dt){","""/* up top with a live dribble, in no hurry: he picks a spot and stands in there unless somebody crowds him */
function hhRoam(h,dt,d,con,sp,cm){if(h.pr9===undefined||(h.prT=(h.prT||0)-dt)<=0){h.prT=cm?2.2+R()*2.4:.9+R()*1.1;const t0=arcTh(1,h.x,h.y);h.pr9=clamp(t0+(R()-.5)*(cm?.6:.9),-1.0,1.0);if(cm){/* where nobody else is standing */const O=ARC.P.filter(z=>z.team===h.team&&z!==h&&z.ring&&!z.cut).map(z=>z.th||0);let bs=-9;for(const e of[0,-.25,.25,-.5,.5]){const t=clamp((ARC.xT9<3?t0*.5:t0)+e,-1,1),v=Math.min(.5,...O.map(o=>Math.abs(o-t)))-Math.abs(e)*.25+R()*.08-Math.abs(t)*.1;if(v>bs){bs=v;h.pr9=t;}}}}const q=arcRing(1,h.pr9,d<20&&h.i>=3?Math.max(13,d):cm?26:25.2);if(cm&&hhHold(h,q[0],q[1],2.4))return;arcMove(h,q[0],q[1],sp*(con<3?.62:cm?.55:.45));}
function arcCpuOffense(dt){""")
r("else if(bp&&A.hT>.35&&bp.v>Math.max(sNow,dv,T-.16)+rush*-1){","else if(bp&&A.hT>(cm?.5:.35)&&bp.v>Math.max(sNow,dv,T-(cm&&A.hT<1.5+OPACE[sy]*.7&&!late?.02:.16))+rush*-1){")
r("else if(bp&&A.hT>1.0+OPACE[sy]*.7&&bp.r<.45&&bp.d>9){","else if(bp&&A.hT>(cm?2.3-urg*.9:1.0)+OPACE[sy]*(cm?1.1:.7)&&bp.r<.45&&bp.d>9){")
r("if(h.pr9===undefined||(h.prT=(h.prT||0)-dt)<=0){h.prT=.9+R()*1.1;h.pr9=clamp(arcTh(1,h.x,h.y)+(R()-.5)*.9,-1.0,1.0);}const q=arcRing(1,h.pr9,d<20&&h.i>=3?Math.max(13,d):25.2);arcMove(h,q[0],q[1],sp*(con<3?.62:.45));}","hhRoam(h,dt,d,con,sp,cm);}")
r("else if(dv>T-(HD?.02:.10)&&d>7","else if(dv>T-(HD?.02:cm?.31:.10)&&d>7")
r("if(sNow>=T&&sNow>=(bp?bp.v:0)-.05","if(sNow>=T+(cm&&d>21.5&&A.shot>6?.16+(con<6.2?.16:0):0)&&sNow>=(bp?bp.v:0)-.05")
# clock running down: put it on the floor and make something happen, don't settle for a covered three
r("late=clk<6,urg=","late=clk<(cm?8:6),urg=")
r("-urg*.52-(late?.2:0)","-urg*.52-(clk<6?.2:0)")
r("if(sNow>=T+(cm&&d>21.5","if(!(cm&&d>21.5&&con<3.8&&clk>2.8&&clk<11&&dv>.5)&&sNow>=T+(cm&&d>21.5")
r("late&&dv>.7&&d>7","late&&dv>(cm?.5:.7)&&d>7")
# plays start once he has it set up, and the simplest one is the best one: a big comes up and screens the ball
r("if(A.plT===undefined)A.plT=t?(arcSys(1)===\"slow\"?2.4:.35)+R()*.7:.75;","if(A.plT===undefined)A.plT=A.cls?(t?({slow:2.6,run:.5}[arcSys(1)]||1.3)+R()*1.1:1.5):t?(arcSys(1)===\"slow\"?2.4:.35)+R()*.7:.75;")
r("con>3.3&&(d>21.6&&d<25.5&&h.r.thr>=62&&R()<(p.cov===\"under\"?.75:.4)","con>(A.cls?3.9:3.3)&&(d>21.6&&d<25.5&&h.r.thr>=(A.cls?68:62)&&R()<(p.cov===\"under\"?.75:A.cls?.26:.4)")
r(" const L=arcBest(t,h,4),w=L.map("," if(A.cls&&d>20&&d<31&&A.shot>9&&!arcIsZone(A.d[1-t].set)){const u=R();if(u<(t?.38:.25)){arcCallScreen(h,null,1);A.plT=3.4+R()*2;return;}if(t&&u<.60){/* throw it inside */const Z=arcCast(t,h,'post');if(Z&&Z.e&&Z.e.r.fin>=64){arcRun('post',1);return;}}}\n const L=arcBest(t,h,4),w=L.map(")
# ---------- the TV corner, shot the way TV shoots it: farther back with a longer lens, so men are bigger and the floor doesn't slide around. It holds still while they run their offense ----------
r("const sk=g.shk?Math.sin(g.t*60)*g.shk*.3:0,e=[47-g.tvu*4.5,24.2+g.tvz*.22,63.2],c=[47+g.tvu*24.6+g.tvx,2.5+sk,22.4+g.tvz];g.yaw=Math.atan2(c[2]-e[2],c[0]-e[0]);return {e,c,fv:(port?.98:.60)-.115*g.tvk};}","const sk=g.shk?Math.sin(g.t*60)*g.shk*.3:0,ru=1-Math.abs(g.tvu),e=[47-g.tvu*11,29+g.tvz*.15,86],c=[47+g.tvu*24+g.tvx,3.4+sk,22.6+g.tvz];g.yaw=Math.atan2(c[2]-e[2],c[0]-e[0]);return {e,c,fv:(port?.70:.425)+.05*ru-.075*g.tvk};}")
r("cut=g.fade>.95||g.tvu===undefined,u=clamp((b[0]+d*(A.crossed?12:7)-47)/20,-1,1),rd=","cut=g.fade>.95||g.tvu===undefined,H9=g.tvh&&!cut?g.tvh:(g.tvh=[b[0],b[2]]),bx9=A.crossed&&A.state==='live'&&!(A.brk>0)?[5.5,7]:[1.5,2],_h=[0,2].forEach((k,i)=>{const e=b[k]-H9[i];if(Math.abs(e)>bx9[i])H9[i]=b[k]-Math.sign(e)*bx9[i];}),u=clamp((H9[0]+d*(A.crossed?12:7)-47)/20,-1,1),rd=")
r("const fx=(b[0]-(47+u*24))*(.24+.16*clamp((b[2]-30)/14,0,1)),fz=b[2]>25?clamp(b[2]-25,0,22)*.46:clamp(b[2]-25,-22,0)*.16,","const fx=(H9[0]-(47+u*24))*(.30+.16*clamp((H9[1]-30)/14,0,1)),fz=H9[1]>25?clamp(H9[1]-25,0,22)*.44:clamp(H9[1]-25,-22,0)*.20,")
# ---------- the catch: he brings it in to his hip and looks before he puts it on the floor ----------
r("function hpPose(dt){","""function ttHold(q,dt,sp,ov){const A=ARC,b=A.ball;if(ov&&ov.c==='catch'&&!q.ttO&&A.crossed&&!(A.brk>0)&&!A.fb&&!q.post&&!q.dc){q.ttT=1.15+Math.random()*.7;}q.ttO=!!(ov&&ov.c==='catch');q.ttT=Math.max(0,(q.ttT||0)-dt);if(sp>3.2||q.mvT>0||q.z>0||q.post||A.state!=='live')q.ttT=0;const w=q.ttT>0?1:0;q.ttW=(q.ttW||0)+(w-(q.ttW||0))*(1-Math.exp(-dt*(w?8:11)));if(q.ttW<.02)q.ttW=0;return q.ttW;}
function hpPose(dt){""")
r("}else{o.set=\"ball\";o.cr=Math.max(o.cr,q.post?1.7:0);if(q.mvT>0&&q.mvB){","}else{o.set=\"ball\";o.cr=Math.max(o.cr,q.post?1.7:0);const tt=ttHold(q,dt,sp,S&&S.ov);{const w9=A.crossed&&sp<2.6&&!q.post&&!(q.mvT>0)&&!(q.z>0)?1:0;q.dbW=(q.dbW||0)+(w9-(q.dbW||0))*(1-Math.exp(-dt*6));if(q.dbW>.03){o.wd=.62*q.dbW;o.cr=Math.max(o.cr,1.5*q.dbW);}}if(tt>.02&&!(q.mvT>0)){const s9=q.sd>0?1:-1,k9=tt;o.cr=Math.max(o.cr,2.1*tt);o.wd=Math.max(o.wd||0,tt);o.ik={L:[s9*.34-.36,.555*H,.80],R:[s9*.34+.36,.555*H,.72],eL:[-.9,-.35,-.25],eR:[.9,-.35,-.25],dL:[.30,.55,.75],dR:[-.30,.55,.75],w:k9};}else if(q.mvT>0&&q.mvB){")
r(":o.frt?frBall(o,hpW(T,B)):hpW(T,B);q.hpb=w;",":o.frt?frBall(o,hpW(T,B)):q.ttW>0&&o.mode==='loco'?g3V.mix(hpW(T,B),hpHold(T),Math.min(1,q.ttW*1.25)):hpW(T,B);q.hpb=w;")
r("if(Math.abs(cr)>.02){const a=st.X[HP.BI.LeftFoot].slice(),b=st.X[HP.BI.RightFoot].slice();P.h[1]-=cr;","if(Math.abs(cr)>.02||o.wd>.02){const a=st.X[HP.BI.LeftFoot].slice(),b=st.X[HP.BI.RightFoot].slice();if(o.wd){/* feet under his shoulders, one a little ahead */const s9=a[0]<b[0]?-1:1,e=Math.max(0,6.2-Math.abs(a[0]-b[0]))*.5*o.wd,f=(2.7*(o.hand>0?1:-1)-(a[2]-b[2]))*.5*o.wd;a[0]+=s9*e;b[0]-=s9*e;a[2]+=f;b[2]-=f;}P.h[1]-=cr;")
r("g3V.mix(hpW(T,B),hpHold(T),clamp((T.ov.ww||0)*1.6,0,1))","g3V.mix(hpW(T,B),hpHold(T),clamp(Math.max((T.ov.ww||0)*1.6,(q.ttW||0)*1.4),0,1))")
r("""localStorage.setItem("hdCamW","1");}catch(e){}UI.arcCam=v===null?(lkDesk()?2:0):(+v||0)%8;}""","""localStorage.setItem("hdCamW","1");if(lkDesk()&&localStorage.getItem("hdCamT")!=="1"){/* one time: move computers over to the TV corner. Any pick after this sticks */v="7";localStorage.setItem("hdCam3","7");localStorage.setItem("hdCamT","1");}}catch(e){}UI.arcCam=v===null?(lkDesk()?7:0):(+v||0)%8;}""")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok calm")
