# Throw-ins: he picks the ball out of the net with two hands, carries it over the line at his chest, turns to face the floor and holds it like a player does (chest, chin, over his head, low to the side when somebody is on him).
# On a whistle an official takes the ball to the spot and hands it to him. The man guarding him gets his hands up and follows the ball. The pass matches how he was holding it
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("/* ---- one frame for the ten on the floor, called after the game has decided what everybody is doing */","""/* ============ throw-ins ============ */
const tiHas=q=>{const A=ARC,b=A.ball;return A.state==="inbound"?b.h===q:A.state==="dead"&&!!b.made&&b.pk9===q&&!A.ft;};
/* hands as right, up (share of his height), forward; then fingers, bend, base, lean, turn */
const TIH={chest:{L:[-.33,.605,.88],R:[.37,.605,.82],f:[.30,.55,.75],cr:.85,wd:.50,ln:.05,an:0},chin:{L:[-.34,.695,.78],R:[.36,.695,.74],f:[.28,.75,.55],cr:.6,wd:.5,ln:.02,an:0},over:{L:[-.33,1.045,.34],R:[.33,1.045,.34],f:[.20,.95,.12],cr:.3,wd:.55,ln:-.04,an:0},low:{L:[.50,.475,.98],R:[1.14,.490,.70],f:[.25,.10,.90],cr:2.0,wd:.95,ln:.14,an:.30},load:{L:[-.20,.655,.50],R:[.50,.655,.42],f:[.25,.70,.55],cr:1.25,wd:.75,ln:-.08,an:0},carry:{L:[-.14,.590,.86],R:[.50,.575,.70],f:[.35,.45,.80],cr:.15,wd:0,ln:.03,an:0}};
function tiSpot(){const A=ARC,S=A.ibs,t=A.state==="dead"&&A.nx!==null&&A.nx!==undefined?A.nx:A.off;return S?[S.gx,S.y]:[mir(t,-1.2),30];}
/* which way he looks while he takes it out */
function tiWant(q,sp){const A=ARC,b=A.ball,S=A.ibs;if(S){if(q!==S.R.i||Math.hypot(q.rx-S.gx,q.ry-S.y)>4.5)return null;return Math.atan2(25-q.ry,mir(A.off,S.k==="b"?74:clamp(S.x+4,20,78))-q.rx);}
 if(!tiHas(q))return null;const P=tiSpot(),pg=A.P[q.team*5],out=mir(q.team,q.rx)<.8||Math.hypot(q.rx-P[0],q.ry-P[1])<3.4;if(!out&&sp>3)return Math.atan2(q.svy,q.svx);if(!out)return null;const cx=mir(q.team,22);return Math.atan2(((pg.ry||25)*.6+25*.4)-q.ry,(pg.rx===undefined||mir(q.team,pg.rx)<6?cx:pg.rx)-q.rx);}
function tiPose(q,dt,H,o,sp){const A=ARC,g=A.gl,fr=g.hp.frame,T=q.ti||(q.ti={});if(T.fr===undefined||fr-T.fr>1){/* just got it */T.k="chest";T.s=1;T.t=.7+Math.random()*.5;T.at=0;T.A=T.B=null;T.wd=0;T.an=0;T.lk=null;const p=g.bp;T.p0=p&&Math.hypot(p[0]-q.rx,p[2]-q.ry)<3.6&&!A.rh?p.slice():null;}T.fr=fr;T.at+=dt;T.t-=dt;
 const M=A.P.filter(z=>z.team===q.team&&z!==q),D=A.P.some(z=>z.team!==q.team&&Math.hypot(z.x-q.x,z.y-q.y)<7.2),on=A.state==="inbound"&&(D||A.prOn),rel=A.state==="inbound"&&!A.ibs&&!A.prOn&&A.off===1?A.timer:9;
 if(T.t<=0){const u=Math.random(),k0=T.k;T.k=on?(k0==="over"?(u<.45?"chest":u<.8?"low":"chin"):k0==="low"?(u<.6?"over":"chest"):u<.45?"over":u<.75?"low":k0==="chin"?"chest":"chin"):k0==="chest"?(u<.85||A.state==="dead"?"chin":"over"):"chest";T.s=Math.random()<.5?-1:1;T.t=T.k==="over"?.7+Math.random()*.7:T.k==="low"?.38+Math.random()*.25:on?.4+Math.random()*.4:.9+Math.random()*.9;T.lk=A.ibs||A.prOn?M[Math.floor(Math.random()*M.length)]:M.find(z=>z.i===0);}
 const k=rel<.26?"load":sp>4.5?"carry":T.k,P=TIH[k],m=k==="low"&&T.s<0?-1:1,X=(v,sg)=>[v[0]*m,v[1]*H,v[2]],e=1-Math.exp(-dt*(k==="carry"?17:14));let L=m>0?X(P.L):X(P.R),R=m>0?X(P.R):X(P.L);
 const sw=sp>4.5?Math.sin(q.rph||0)*.10:0,bb=sp<2?Math.sin(g.t*2.3+q.i)*.035:Math.abs(sw)*.5;L=[L[0]+sw,L[1]+bb,L[2]];R=[R[0]+sw,R[1]+bb,R[2]];
 /* two hands to the ball first */if(T.p0&&T.at<.20){const c=Math.cos(q.ang),s=Math.sin(q.ang),x=T.p0[0]-q.rx,y=T.p0[2]-q.ry,rt=clamp(-s*x+c*y,-1.1,1.1),fw=clamp(c*x+s*y,.35,1.7),up=clamp(T.p0[1],.22*H,1.22*H);L=[rt-.36,up,fw];R=[rt+.36,up,fw];T.A=T.B=[...L,...R,...P.f];}
 const Z=[...L,...R,...P.f];if(!T.B){T.A=Z.slice();T.B=Z.slice();}else{T.A=T.A.map((v,i)=>v+(Z[i]-v)*e);T.B=T.B.map((v,i)=>v+(T.A[i]-v)*e);}
 const e2=1-Math.exp(-dt*9);T.wd+=((sp>3?0:P.wd)-T.wd)*e2;T.an+=(P.an*m-T.an)*e2;const B=T.B,f=B.slice(6);o.set="free";o.po=null;o.cr=Math.max(o.cr||0,sp>4.5?.15:P.cr);o.wd=T.wd;o.ln=P.ln;o.ang=q.ang+T.an;
 o.ik={L:B.slice(0,3),R:B.slice(3,6),eL:[-.62,-.85,-.18],eR:[.62,-.85,-.18],dL:f,dR:[-f[0],f[1],f[2]],w:1,ez:70};const lk=T.lk&&T.lk.rx!==undefined?T.lk:A.P[q.team*5];o.look=lk&&lk!==q&&sp<4.5?[lk.rx,lk.ry]:null;}
/* the ball sits between his hands; for the first instant they are still closing on it */
function tiBp(q){const T=q.ti,w=hpHold(q.hp);if(!T||!T.p0||T.at>.26)return w;const u=clamp(T.at/.26,0,1);return g3V.mix(T.p0,w,u*u*(3-2*u));}
/* the man on the throw-in: big, hands where the ball is */
const tiGd=q=>{const A=ARC,h=A.ball.h;return A.state==="inbound"&&!!h&&q.team!==h.team&&!(q.z>0)&&Math.hypot(h.x-q.x,h.y-q.y)<7.2;};
function tiD(q,dt,H,o,sp){const g=ARC.gl,p=g.bp||[q.rx,6,q.ry],c=Math.cos(q.ang),s=Math.sin(q.ang),x=p[0]-q.rx,y=p[2]-q.ry,lr=clamp(-s*x+c*y,-1.3,1.3),hi=clamp((p[1]/H-.52)/.45,0,1),W=q.tD||(q.tD=[lr,hi]),e=1-Math.exp(-dt*8);W[0]+=(lr-W[0])*e;W[1]+=(hi-W[1])*e;const t=g.t*7.5+q.i*2,h=W[1],a=W[0],dn=(1-h)*.34,yl=(.86+.27*h-(a<0?dn:dn*.25))*H,yr=(.86+.27*h-(a>=0?dn:dn*.25))*H;q.po=null;q.poT=0;o.set="free";o.cr=.55+.75*(1-h)+.16*Math.sin(t*.8);o.wd=.75;o.ln=.05;o.ik={L:[-.98+a*.34,yl+.13*Math.sin(t),.78+.1*Math.cos(t)],R:[.98+a*.34,yr+.13*Math.sin(t+2.3),.78+.1*Math.cos(t+1.2)],eL:[-.9,-.25,.05],eR:[.9,-.25,.05],dL:[.05,.95,.25],dR:[-.05,.95,.25],w:.95,ez:22};}
/* whistle: the closest official gets the ball and brings it to the spot */
function tiRef(S){const A=ARC,g=A.gl;A.rh=null;if(!g||!g.rf||!g.hp||!g.bp)return;const d=dirOf(A.off),e=!S,x=e?mir(A.off,-1.2):S.gx,y=e?30:S.y,s=y>=25?1:-1,P=e||S.k==="b"?[x+(x>47?.3:-.3),y+s*3.4]:[x-d*3.4,y+s*.3],r=g.rf.slice().sort((a,b)=>Math.hypot(a.x-P[0],a.y-P[1])-Math.hypot(b.x-P[0],b.y-P[1]))[0];A.rh={r,x:P[0],y:P[1],t:0,ph:"toss",w:A.ball.free?.22:0};if(S&&S.cut){r.x=P[0];r.y=P[1];r.v=0;A.rh.ph="held";}}
const tiWait=()=>{const h=ARC.rh;return !!h&&!!h.dr&&!!h.r&&(h.ph==="toss"||Math.hypot(h.r.x-h.x,h.r.y-h.y)>1.5);};
/* where the ball is while an official has it, or on its way into the hands of the man taking it out */
function tiBall(dt){const A=ARC,g=A.gl,b=A.ball;let h=A.rh;if(!g.hp||A.ft||A.show||b.pass||b.shot||A.state!=="dead"&&A.state!=="inbound"){A.rh=null;return null;}
 const q=A.state==="inbound"?b.h:null,to=q&&q.hpb;if(!h&&to&&g.bp&&g.fade<.6&&g.tiq!==q&&g3V.len(g3V.sub(g.bp,to))>2.3)h=A.rh={t:0,ph:"held"};g.tiq=q;if(!h)return null;h.t+=dt;if(h.t>9){A.rh=null;return null;}
 if(q){if(!to)return g.bp;if(h.ph!=="give"){h.ph="give";h.g0=(g.bp||to).slice();h.t1=0;h.T=clamp(g3V.len(g3V.sub(h.g0,to))/22,.26,.75);}h.t1+=dt;const u=clamp((h.t1-.05)/h.T,0,1),v=u*u*(3-2*u),p=g3V.mix(h.g0,to,v);p[1]+=4*u*(1-u)*32.2*h.T*h.T/8*.8;if(u>=1)A.rh=null;return p;}
 const r=h.r;if(!r)return null;const hd=[r.x+Math.cos(r.a)*1.2,3.95,r.y+Math.sin(r.a)*1.2];if(h.ph==="toss"){if(h.t<h.w||!g.bp)return null;if(!h.p0){h.p0=g.bp.slice();h.t1=0;h.T=clamp(Math.hypot(h.p0[0]-hd[0],h.p0[2]-hd[2])/30,.28,1);b.free=false;b.made=0;b.vx=b.vy=b.vz=0;}h.t1+=dt;const u=Math.min(1,h.t1/h.T),p=g3V.mix(h.p0,hd,u);p[1]+=4*u*(1-u)*32.2*h.T*h.T/8;if(u>=1)h.ph="held";b.x=p[0];b.y=p[2];b.z=p[1];return p;}
 b.x=hd[0];b.y=hd[2];b.z=hd[1];return hd;}
/* how the official stands with it */
function tiRx(r){const A=ARC,h=A.rh;if(!h||h.r!==r)return null;h.dr=1;const I=A.ibs&&A.ibs.R&&A.ibs.R.i||A.P.find(q=>q.team===A.off&&q.i===3),nr=I&&Math.hypot(I.x-r.x,I.y-r.y)<9,u=h.ph==="give"?clamp(h.t1/.22,0,1):0,has=h.ph!=="toss"||h.p0&&h.t1/h.T>.35;return {a:nr?Math.atan2(I.y-r.y,I.x-r.x):Math.atan2(25-r.y,47-r.x),x9:has?{look:nr?[I.x,I.y]:[47,25],ik:{L:[-.40,3.80+u*.25,1.05+u*.75],R:[.40,3.80+u*.25,1.05+u*.75],dL:[.3,.2,.95],dR:[-.3,.2,.95],w:.95}}:null};}
/* ---- one frame for the ten on the floor, called after the game has decided what everybody is doing */""")
# ---------- poses ----------
r('   if(q.scr&&q.scr.ph==="set"){o.set="free";o.low=.45;','   if(tiHas(q))tiPose(q,dt,H,o,sp);else if(tiGd(q))tiD(q,dt,H,o,sp);else if(q.scr&&q.scr.ph==="set"){o.set="free";o.low=.45;')
r('else if(q.bxo&&q.z<=0&&sp<9){','else if(q.bxo&&live&&q.z<=0&&sp<9){')
r('else if(q.rd9&&!has&&q.z<=0){','else if(q.rd9&&live&&!has&&q.z<=0){')
r('else if(q.pdf9&&q.z<=0){','else if(q.pdf9&&live&&q.z<=0){')
r('else if(!off&&live&&!b.free&&sp<18&&(h||b.pass||b.shot)){','else if(off&&A.state==="inbound"&&h&&!q.scr&&sp<7){/* show him your hands */const d9=Math.hypot(h.x-q.x,h.y-q.y);if(A.ibs&&d9<34&&arcContest(q)>4.6&&(q.i+Math.floor(g.t*.7))%2)o.po={k:"call",s:q.y>h.y?1:-1};else if(d9<30)o.rdy=1;}\n   else if(!off&&(live||A.state==="inbound"&&(A.ibs||A.prOn))&&!b.free&&sp<18&&(h||b.pass||b.shot)){')
r('if(has&&A.state==="live"||o.mode==="lay"){const T=q.hp;','if(o.mode==="loco"&&tiHas(q)){q.hpb=tiBp(q);q.hbl=9;}else if(has&&A.state==="live"||o.mode==="lay"){const T=q.hp;')
# ---------- which way he faces, and where the ball is ----------
r('else if(A.state==="inbound"&&A.ibs&&has)want=','else if((q.tiW=tiWant(q,sp))!==null)want=q.tiW;else if(A.state==="inbound"&&A.ibs&&has)want=')
r(' let p;const W=(q,l)=>{const c=Math.cos(q.ang)',' let p;const T9=tiBall(dt);const W=(q,l)=>{const c=Math.cos(q.ang)')
r(' if(b.shot){const s=b.shot,q=s.by,f=Math.min(1,s.t/s.dur),HB=q.shB||[.2,7,1];',' if(T9){p=T9;snap=1;}\n else if(b.shot){const s=b.shot,q=s.by,f=Math.min(1,s.t/s.dur),HB=q.shB||[.2,7,1];')
r(' else p=[b.x,Math.max(.4,b.z),b.y];',' else if(b.made&&b.pk9&&b.pk9.hpb&&tiHas(b.pk9)){p=b.pk9.hpb;snap=1;}\n else p=[b.x,Math.max(.4,b.z),b.y];')
# ---------- the pass matches the hold ----------
r('c:b.pass.k==="b"?"passB":b.pass.lob||b.pass.k==="l"||f.oob?"passO":"passC"','c:b.pass.k==="b"?"passB":b.pass.lob||b.pass.k==="l"||f.oob&&(f.ti&&f.ti.k==="over"||Math.hypot(b.pass.to.x-f.x,b.pass.to.y-f.y)>34)?"passO":"passC"')
# ---------- officials ----------
r("g.rf.forEach(r=>{const bx=A.ball.x,tx=r.i===1?","g.rf.forEach(r=>{const RH=tiRx(r),bx=A.ball.x,tx=RH?A.rh.x:r.i===1?")
r("ty=r.i===1?-1.8:r.i===2?52:13;","ty=RH?A.rh.y:r.i===1?-1.8:r.i===2?52:13;")
r("v=Math.min(17,Math.max(0,d-1.5)*2.2);r.v=","v=RH?Math.min(15,Math.max(0,d-.2)*3.2):Math.min(17,Math.max(0,d-1.5)*2.2);r.v=")
r("r.a=g3Turn(r.a,r.v>7?Math.atan2(dy,dx):Math.atan2(A.ball.y-r.y,A.ball.x-r.x),","r.a=g3Turn(r.a,r.v>7?Math.atan2(dy,dx):RH?RH.a:Math.atan2(A.ball.y-r.y,A.ball.x-r.x),")
r("ovk:g.whR===r&&g.wh9>g.t&&r.v<4?'point':null,ph:r.ph","ovk:!RH&&g.whR===r&&g.wh9>g.t&&r.v<4?'point':null,...(RH&&RH.x9?{x9:RH.x9}:{}),ph:r.ph")
# ---------- the game side ----------
r('A.nx=o.cut?null:team;A.timer=o.wait||1.3;A.next=()=>arcInbound(team);return;}','A.nx=o.cut?null:team;A.timer=o.wait||1.3;A.next=()=>arcInbound(team);if(!o.cut)tiRef(null);return;}')
r('A.next=arcIbReady;if(o.cut){arcIbPlace();}arcLabels();}','A.next=arcIbReady;if(o.cut){arcIbPlace();}tiRef(S);arcLabels();}')
r('function arcIbReady(){const A=ARC,S=A.ibs;if(!S)return;const i=S.R.i;if(Math.hypot(i.x-S.gx,i.y-S.y)>2.2&&S.wt<3.6){','function arcIbReady(){const A=ARC,S=A.ibs;if(!S)return;const i=S.R.i;if(Math.hypot(i.x-S.gx,i.y-S.y)>2.2&&S.wt<5||tiWait()&&S.wt<3.4){')
r('i.oob=1;S.ready=1;S.t=-.35;','i.oob=1;S.ready=1;S.t=A.rh?-.55:-.35;')
r('arcSpd(q)*(c==="i"?1.05:.95));}','arcSpd(q)*(c==="i"?(d9=>d9>18?1.2:d9>8?1.05:.85)(Math.hypot(q.x-p[0],q.y-p[1])):.95));}')
# a press while the official is still handing it over counts
r('if(!S||!i||A.state!=="inbound"||S.t<.15)return;','if(!S||!i||A.state!=="inbound")return;if(S.t<.15){if(S.team===0)S.bf=[q,k,o];return;}')
r("S.t+=dt;const t=S.t,me=A.P[A.ctrl];","S.t+=dt;const t=S.t,me=A.P[A.ctrl];if(S.bf&&t>=.15){const f=S.bf;S.bf=null;arcIbPass(...f);if(A.state!=='inbound')return;}")
# no hurry walking it out unless somebody is pressing or his team runs
r("arcSpd(q)*(q.team===t?1.25:1.24","arcSpd(q)*(q.team===t?(A.ball.pk9===q&&A.ball.made&&!arcWill(1-t)&&!(arcRunR(t)>.72)?.66:1.25):1.24")
# both feet behind the line
import re
n0=len(re.findall(r"mir\((?:A\.off|team|t),-1\.2\)|\[-1\.2,30\]",s));assert n0==8,n0
s=re.sub(r"(mir\((?:A\.off|team|t)),-1\.2\)",r"\1,-1.85)",s).replace("[-1.2,30]","[-1.85,30]")
r("y:25+s*26.4","y:25+s*26.85");r('{k:"b",x:95.3','{k:"b",x:95.85')
open("index_fo.html","w").write(s)
