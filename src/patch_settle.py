# After watching old TV-style college games: a corner TV camera, men who settle when they stop, and arena lights on the floor. All our own work
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- camera ----------
r('["Classic",20,60],["Classic wide",20,60]];','["Classic",20,60],["Classic wide",20,60],["TV corner",21,50]];')
r("(+v||0)%7;}return UI.arcCam;","(+v||0)%8;}return UI.arcCam;")
r("return !!(A&&A.gl&&(A.gl.cam%7<2||A.gl.cam%7>4));}","""if(!A||!A.gl)return false;const k=A.gl.cam%8;return k<2||k>4&&k<7;}
/* cameras where the stick turns with the picture */
const g3Rel=()=>g3Follow()||!!(ARC&&ARC.gl&&ARC.gl.cam%8===7);
/* the TV corner: up on the near side by half court, looking down at the basket on an angle. It pans to follow the ball and never swings around behind anybody */
function tvcCam(dt,port){const A=ARC,g=A.gl,b0=g.bp||[47,5,25],me=A.P[A.ctrl],mw=!me||me.rx===undefined?0:A.state==='inbound'?.5:.25,b=[b0[0]+((me?me.rx||b0[0]:0)-b0[0])*mw,b0[1],b0[2]+((me?me.ry||b0[2]:0)-b0[2])*mw*.6],tm=A.nx!==null&&A.nx!==undefined?A.nx:A.off,d=dirOf(tm),cut=g.fade>.95||g.tvu===undefined,u=clamp((b[0]+d*(A.crossed?12:7)-47)/20,-1,1),rd=Math.hypot(b[0]-rimOf(tm),b[2]-25);
 const fx=(b[0]-(47+u*24))*(.24+.16*clamp((b[2]-30)/14,0,1)),fz=b[2]>25?clamp(b[2]-25,0,22)*.46:clamp(b[2]-25,-22,0)*.16,zm=A.state==="live"||A.state==="shot"?clamp((20-rd)/20,0,1):0;if(cut){g.tvu=u;g.tvx=fx;g.tvz=fz;g.tvk=zm;g.tvu_v=g.tvx_v=g.tvz_v=0;}else{flS(g,'tvu',u,2.5,dt);flS(g,'tvx',fx,2.6,dt);flS(g,'tvz',fz,2.6,dt);g.tvk+=(zm-g.tvk)*(1-Math.exp(-dt*1.4));}
 const sk=g.shk?Math.sin(g.t*60)*g.shk*.3:0,e=[47-g.tvu*4.5,24.2+g.tvz*.22,63.2],c=[47+g.tvu*24.6+g.tvx,2.5+sk,22.4+g.tvz];g.yaw=Math.atan2(c[2]-e[2],c[0]-e[0]);return {e,c,fv:(port?.98:.60)-.045*g.tvk};}""")
r("const g=ARC&&ARC.gl;if(!g3Follow()||g.yaw===undefined)return {x,y};","const g=ARC&&ARC.gl;if(!g3Rel()||g.yaw===undefined)return {x,y};")
r("const hi=g.cam%7===1,kw=g.cam%7===6,kl=g.cam%7===5||kw,","const hi=g.cam%8===1,kw=g.cam%8===6,kl=g.cam%8===5||kw,")
r("cm=G3_CAMS[g.cam%7],port","cm=G3_CAMS[g.cam%8],port")
r("const F=g3FollowCam(dt,port);c.splice(0,3,...F.c);e=F.e;fv=F.fv;}","const F=g3FollowCam(dt,port);c.splice(0,3,...F.c);e=F.e;fv=F.fv;}else if(g.cam%8===7&&!g.rp){const F=tvcCam(dt,port);c.splice(0,3,...F.c);e=F.e;fv=F.fv;}")
r("A.gl.cam=UI.arcCam=(A.gl.cam+1)%7;","A.gl.cam=UI.arcCam=(A.gl.cam+1)%8;")
r("A.gl.cam=(A.gl.cam+d+6)%7;arcCam();","A.gl.cam=(A.gl.cam+d+7)%8;arcCam();")
r("const fo=g3Follow();if(fo&&lkC()){","const fo=g3Rel();if(fo&&lkC()){")
r("(q.tp||g3Follow())){let p=","(q.tp||g3Rel())){let p=");r("if(g3Follow()&&(p[2]<=0||p[0]<14","if(g3Rel()&&(p[2]<=0||p[0]<14")
r("const fo=g3Follow()&&q===me;let y=","const fo=g3Rel()&&q===me;let y=")
# ---------- settling ----------
r("function hpPose(dt){","""/* what a man does with himself when he stops: hands on his knees, arms hanging, a hand out for the ball, a point at his man. He picks one, holds it a few seconds, then shifts */
function poPick(q,dt,sp,off){const A=ARC,b=A.ball,me=q===A.P[A.ctrl]&&A.gl&&!A.watch;if(sp>(q.po?2.4:1.3)||b.shot||b.free||b.pass&&b.pass.to===q||A.hu&&me){q.poT=0;q.po=null;return null;}q.poT=(q.poT||0)+dt;if(q.poT<(me?.9:off?.25:.35))return null;
 if(!q.po||(q.poU-=dt)<=0){const d=Math.hypot(b.x-q.x,b.y-q.y),u=Math.random(),tr=q.e&&q.e.en<.6?.16:0,l=q.po&&q.po.k;let k;if(off)k=u<.16+tr?'knees':u<.60?'stand':u<.84?(d<25?'ready':'stand'):d<27?'call':'stand';else k=d>15?(u<.40+tr?'knees':u<.78?'loose':u<.90?'point':'stand'):(u<.18+tr?'knees':u<.78?'loose':'wide');if(k===l&&k!=='stand')k=off?'stand':'loose';q.po={k,s:Math.random()<.5?1:-1};q.poU=2.4+Math.random()*3.8;}return q.po;}
function hpPose(dt){""")
r("&&Math.hypot(h.x-q.x,h.y-q.y)<34&&!q.scr){o.rdy=1;}","&&!q.scr){const z=poPick(q,dt,sp,1);if(z){if(z.k==='ready')o.rdy=1;else{o.po=z;if(z.k==='knees')o.cr=Math.max(o.cr,.75);}}else if(sp<3&&Math.hypot(h.x-q.x,h.y-q.y)<24)o.rdy=1;}")
r("if(dd<24||A.P[q.man]&&Math.hypot(A.P[q.man].x-q.x,A.P[q.man].y-q.y)<16){o.set=\"def\";","if(dd<24||A.P[q.man]&&Math.hypot(A.P[q.man].x-q.x,A.P[q.man].y-q.y)<16){o.set=\"def\";if(h&&dd<7&&(A.P[q.man]===h||dd<4.5)&&!(h.jm)){q.po=null;q.poT=0;const e=b.x-q.x,f=b.y-q.y;o.onb=-Math.sin(q.ang)*e+Math.cos(q.ang)*f>=0?1:-1;if(sp<5)o.cr=Math.max(o.cr,.5);}else if(h||b.pass){const z=poPick(q,dt,sp,0);if(z){if(z.k==='stand')o.set='free';else o.po=z;if(z.k==='knees')o.cr=Math.max(o.cr,.45);}}")
r(" let pre=null;if(!N&&!DF&&!ik&&sp>4){hpFK(P,st);"," const po=o.po?o.po.k:'',ps=o.po?o.po.s:st.pos9||1;st.pos9=ps;const kn=lp(\"poK\",po==='knees'?1:0,po==='knees'?4.2:7),lo=lp(\"poL\",po==='loose'?1:0,5),ca=lp(\"poC\",po==='call'?1:0,6),pt=lp(\"poP\",po==='point'?1:0,5),ob=lp(\"poO\",o.onb?1:0,7),os=lp(\"poS\",o.onb||st.poS||1,6);\n let pre=null;if(!N&&!DF&&!ik&&sp>4){hpFK(P,st);")
r("const want=(DF?.46-.26*S1(9,17):","const wt0=(DF?.46-.26*S1(9,17)+.10*ob:")
r(":.20+.11*S1(8,20)),w=(1-low)*(N||DF?1:.75*S1(3,8)),c=clamp(want-t0,-.75,N?.12:0)*w;",":.20+.11*S1(8,20)),want=wt0+(.86-wt0)*kn+(.60-wt0)*lo*(1-kn)*(DF?.7:0),w=(1-low)*(N||DF?1:.75*S1(3,8)),c=clamp(want-t0,-.75,(N?.12:0)+.80*kn)*w;")
r("p=p.map((v,i)=>v+([.62+V[1]*.1,y*H,.98][i]-v)*rd);}","p=p.map((v,i)=>v+([.62+V[1]*.1,y*H,.98][i]-v)*rd);}\n   if(N&&(ca>.01||pt>.01)&&sg===ps){p=p.map((v,i)=>v+([.74,1.0*H,.80][i]-v)*ca);p=p.map((v,i)=>v+([1.25,.70*H,1.55][i]-v)*pt);}")
r("b=[(hi?1.62:1.45)*sg*(1+(wx-1)),(hi?.61:.43)*H,hi?.78:.95],c=arm(S);return b.map(","b0=[(hi?1.62:1.45)*sg*(1+(wx-1)),(hi?.61:.43)*H,hi?.78:.95],mx=(a,t,k)=>a.map((v,i)=>v+(t[i]-v)*k),oh=clamp(os*sg,0,1),b=mx(mx(mx(b0,[.86*sg*(1+(wx-1)),.405*H,1.02],lo),sg===ps?[1.30*sg,.69*H,1.60]:[.95*sg,.42*H,.80],pt),[(1.42-.72*oh)*sg,(.45+.145*oh)*H,.72+1.38*oh],ob),c=arm(S);return b.map(")
r("eR:[.75-.4*e,-.45,-.45-.5*e],ez:16+18*e,w:.92};}","eR:[.75-.4*e,-.45,-.45-.5*e],ez:16+18*e,w:.92,kn:kn*(1-e)};}")
r("eL:pole(-1),eR:pole(1),ez:34,cu:.85+.35*rn-.45*rd};}","eL:pole(-1),eR:pole(1),ez:34-22*Math.max(kn,ca,pt)*(1-rn),cu:.85+.35*rn-.45*rd,kn:kn*(1-S1(2,5))};}")
r("{const t=lp(T);let hf=null,hn=null;","{const t=lp(T);if(E.kn>.01){/* palms on the knees, wherever the knees are */const K=st.X[HP.BI[S+\"Leg\"]];t[0]+=(K[0]+s*.12-t[0])*E.kn;t[1]+=(K[1]+.80-t[1])*E.kn;t[2]+=(K[2]+.10-t[2])*E.kn;}let hf=null,hn=null;")
r("[.62+V[1]*.1,y*H,.98][i]-v)*rd);}\n","[.52+V[1]*.1,(y+.055)*H,1.28][i]-v)*rd);}\n")
r("const pole=sg=>[sg*(.30+.55*rd),-.35,-1+.6*rd];","const pole=sg=>[sg*(.30+.30*rd),-.35-.55*rd,-1+.65*rd];")
r("let pre=null;if(!N&&!DF&&!ik&&sp>4){hpFK(P,st);","lp(\"poR\",(DF&&!ik?kn*1.15+lo*1.05*(1-kn)+pt*.85-ob*.45:0)*(1-S1(1.5,4.5)),4.5);let pre=null;if(!N&&!DF&&!ik&&sp>4){hpFK(P,st);")
r("if(st.cr>.02){const a=st.X[HP.BI.LeftFoot].slice(),b=st.X[HP.BI.RightFoot].slice();P.h[1]-=st.cr;hpFK(P,st);hpLeg(st,\"Left\",a);hpLeg(st,\"Right\",b);P.h[1]+=st.cr;}","{if(o.mode!=='loco'&&st.poR)st.poR*=Math.exp(-dt*14);const cr=st.cr-(st.poR||0);if(Math.abs(cr)>.02){const a=st.X[HP.BI.LeftFoot].slice(),b=st.X[HP.BI.RightFoot].slice();P.h[1]-=cr;hpFK(P,st);hpLeg(st,\"Left\",a);hpLeg(st,\"Right\",b);P.h[1]+=cr;}}")
# ---------- lights on the floor ----------
r("float g=0.;for(int i=0;i<4;i++){vec3 l=vec3(12.+float(i)*23.,46.,-14.);vec3 r=reflect(-normalize(l-vW),vec3(0,1,0));g+=pow(max(dot(r,v),0.),70.);}","""/* rows of arena lights seen in the finish, stretched toward you the way a waxed floor does it */float g=0.;{vec2 h=vW.xz-v.xz/max(v.y,.12)*40.,vd=normalize(v.xz+vec2(1e-4)),q=(h-vec2(-2.,-13.))/vec2(25.,31.),f=(fract(q)-.5)*vec2(25.,31.);float a=dot(f,vd),p=dot(f,vec2(-vd.y,vd.x)),n9=.80+.20*sin(vW.x*3.1)*sin(vW.x*1.27+vW.z*.21);g=exp(-(p*p/7.+a*a/320.))*(1.-smoothstep(8.5,15.5,abs(f.y)))*(1.-smoothstep(7.5,12.5,abs(f.x)))*n9*smoothstep(-40.,-22.,h.y)*smoothstep(96.,78.,h.y)*smoothstep(-30.,-14.,h.x)*smoothstep(124.,108.,h.x);}""")
r("vec3(1.,.95,.86)*(g*.15+fr*.05)","vec3(1.,.95,.84)*(g*(.165+.25*fr)*mix(.55,1.,SH)+fr*.05)")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok settle")
