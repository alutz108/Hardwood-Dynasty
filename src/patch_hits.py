# Bodies feel hits: torsos give, hips shift, feet stay planted, and weight decides who moves
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# the push, finally shown. A spring in the trunk, pushed by every bump
r("\n hpFK(P,st);if(st.cr>.02){","""
 {const R=st.rc9||(st.rc9=[0,0,0,0]);let ix=st.hx||0,iz=st.hz||0;st.hx=st.hz=0;const im=Math.hypot(ix,iz);if(im>5.2){ix*=5.2/im;iz*=5.2/im;}R[2]+=ix;R[3]+=iz;let m9=Math.min(dt,.1);while(m9>0){const e=Math.min(m9,1/90);R[2]+=(-R[0]*105-R[3-1]*12.5)*e;R[3]+=(-R[1]*105-R[3]*12.5)*e;R[0]+=R[2]*e;R[1]+=R[3]*e;m9-=e;}const L9=Math.hypot(R[0],R[1]);st.rcA=L9;if(!Number.isFinite(L9))st.rc9=null;else if(L9>.006){const ya=yaw+(st.tw||0),cy=Math.cos(ya),sy=Math.sin(ya),k9=Math.min(1,.16/L9),lx=(R[0]*cy-R[1]*sy)*k9,lz=(R[0]*sy+R[1]*cy)*k9,L=Math.hypot(lx,lz)||1,A9=Math.min(.52,L*4.2),ax=[lz/L,0,-lx/L];hpPre(P,"Spine",HQ.ax(...ax,A9*.50));hpPre(P,"Spine1",HQ.ax(...ax,A9*.42));hpPre(P,"Neck1",HQ.ax(...ax,-A9*.38));st.rcH=[lx*5,L*2.2,lz*5];}else st.rcH=null;}
 hpFK(P,st);if(st.rcH&&!(o.z>.1)){const a=st.X[HP.BI.LeftFoot].slice(),b=st.X[HP.BI.RightFoot].slice();P.h[0]+=st.rcH[0];P.h[1]-=st.rcH[1];P.h[2]+=st.rcH[2];hpFK(P,st);hpLeg(st,"Left",a);hpLeg(st,"Right",b);}if(st.cr>.02){""")
# weight: the lighter man gives more ground and shows it more
r("function hpBump(a,c,ux,uy,push){const A=ARC;if(!A.gl||!A.gl.hp||!a.hp||!c.hp)return;const rel=(a.vx-c.vx)*ux+(a.vy-c.vy)*uy;if(rel<5||(a.hpB||0)>A.gl.t)return;a.hpB=c.hpB=A.gl.t+.3;const k=clamp(rel/16,.25,1);a.hp.ux-=ux*k*2.6;a.hp.uz-=uy*k*2.6;c.hp.ux+=ux*k*3.4;c.hp.uz+=uy*k*3.4;}",
"""function hpMass(a,c){const d=(arcBd(c).wt-arcBd(a).wt)/110;return [clamp(1+d,.55,1.6),clamp(1-d,.55,1.6)];}
function hpBump(a,c,ux,uy,push){const A=ARC;if(!A.gl||!A.gl.hp||!a.hp||!c.hp)return;const rel=(a.vx-c.vx)*ux+(a.vy-c.vy)*uy;if(rel<3.4||(a.hpB||0)>A.gl.t)return;a.hpB=c.hpB=A.gl.t+.3;const k=clamp(rel/15,.24,1),M=hpMass(a,c);a.hp.hx=(a.hp.hx||0)-ux*k*3*M[0];a.hp.hz=(a.hp.hz||0)-uy*k*3*M[0];c.hp.hx=(c.hp.hx||0)+ux*k*3.4*M[1];c.hp.hz=(c.hp.hz||0)+uy*k*3.4*M[1];
 if(rel>8&&A.state==="live"){arcSfx("body",clamp(k*.55,.2,.6));const me=A.P[A.ctrl];if(a===me||c===me)gpBuzz(50+40*k,.18+.25*k);
  /* a real collision away from the ball: the lighter man needs a step to get going again */if(rel>15&&A.ball.h!==a&&A.ball.h!==c){const w=M[0]>M[1]?a:c,q=Math.max(...M);if(q>1.12&&w!==me&&!w.scr&&!w.stuck)w.stuck=.07+(q-1)*.14;}}}""")
r("if(a.hp&&c.hp){a.hp.ux-=ux*k*1.6;a.hp.uz-=uy*k*1.6;c.hp.ux+=ux*k*3.6;c.hp.uz+=uy*k*3.6;}","if(a.hp&&c.hp){const M=hpMass(a,c);a.hp.hx=(a.hp.hx||0)-ux*k*1.9*M[0];a.hp.hz=(a.hp.hz||0)-uy*k*1.9*M[0];c.hp.hx=(c.hp.hx||0)+ux*k*4*M[1];c.hp.hz=(c.hp.hz||0)+uy*k*4*M[1];}")
r("clamp(.5-(arcStr(a,1)-arcStr(c,1))*.10-(a.bxo?.16:0)+(c.bxo?.16:0),.14,.86):.5,push=","clamp(.5-(arcStr(a,1)-arcStr(c,1))*.10-(a.bxo?.16:0)+(c.bxo?.16:0),.14,.86):opp?clamp(.5-(arcBd(a).wt-arcBd(c).wt)*.0026,.36,.64):.5,push=")
# through contact at the rim: he's knocked off his line and the man under him gives
r("if(eS&&fin&&d<7){const D=arcOnBody(q,3.4);if(D)arcThud(q,D,clamp(.5+Math.hypot(q.vx,q.vy)*.03,.4,1));}","if((eS||A.gl&&A.gl.hp)&&fin&&d<8){const D=arcOnBody(q,3.4);if(D){const pw=clamp(.5+Math.hypot(q.vx,q.vy)*.03,.4,1);arcThud(q,D,pw);const L9=arcD2(q,D)||1,nx=(D.x-q.x)/L9,ny=(D.y-q.y)/L9,M=hpMass(q,D);if(!D.dk&&D.z<=0){D.vx+=nx*5*pw*M[1];D.vy+=ny*5*pw*M[1];}q.hit9={x:-nx*1.1*pw*M[0],y:-ny*1.1*pw*M[0]};}else q.hit9=null;}")
r("const a=t-P.tg;q.x=P.gx+P.vx*a;q.y=P.gy+P.vy*a;q.z=Math.max(0,P.z0","const a=t-P.tg,h9=q.hit9,hw=h9?dkS(clamp(a*2.6,0,1))*.75:0;q.x=P.gx+P.vx*a+(h9?h9.x*hw:0);q.y=P.gy+P.vy*a+(h9?h9.y*hw:0);q.z=Math.max(0,P.z0")
r("const X=P.ex+P.vx*m;","const h9=q.hit9,X=P.ex+P.vx*m+(h9?h9.x*.75:0);")
r("q.y=clamp(P.ey+P.vy*m,1.5,48.5);if(g>=L){","q.y=clamp(P.ey+P.vy*m+(h9?h9.y*.75:0),1.5,48.5);if(g>=L){q.hit9=null;")
r("function arcShoot(q,qual,lob,fin){","function arcShoot(q,qual,lob,fin){q.hit9=null;")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok phys")
