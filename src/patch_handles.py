# Handles: crossovers, between the legs, behind the back and in-and-outs drawn from the ball outward, combos that set each other up,
# and bounce passes that bounce where a real one does
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function hpMove(q,S,sp){const k=q.mvK,H=q.mvH;","""/* ---- the moves. Ball path in feet (out to the ball hand, up, forward), when it leaves the hand, hits the floor and is caught, and the body that sells it.
   Written for a ball in the right hand going to the left */
const BHM={
 cross:{rel:.27,fl:.47,ca:.67,pre:[[.20,[1.60,1.95,.72]],[.27,[1.42,1.72,.92]]],f:[.10,1.42],post:[[.67,[-1.38,1.50,.98]],[.83,[-1.52,2.25,.72]],[1,[-1.22,2.70,.78]]],
  b:[[0,[14,0,14,-8,-4,-16,40,14,58,0,36,14,58,0]],[.25,[22,3,20,-22,-14,-24,24,27,48,0,60,16,88,0]],[.50,[23,0,22,4,2,-22,46,22,74,0,46,22,74,0]],[.74,[18,-4,18,24,14,-22,64,15,86,0,12,29,38,0]],[1,[14,-2,14,12,6,-16,54,10,64,0,8,14,40,0]]]},
 legs:{rel:.27,fl:.47,ca:.67,sp:1,pre:[[.20,[1.18,2.10,.45]],[.27,[1.05,1.85,.38]]],f:[.05,-.18],post:[[.67,[-1.12,1.55,-.42]],[.84,[-1.42,2.25,.20]],[1,[-1.22,2.70,.72]]],
  b:[[0,[14,0,14,-8,-4,-14,42,12,58,0,28,12,54,0]],[.26,[20,2,22,-16,-6,-12,56,8,62,0,-10,9,38,0]],[.50,[24,0,27,2,0,-10,64,10,72,0,-22,9,44,0]],[.76,[20,-2,21,16,8,-14,52,9,64,0,-8,12,50,0]],[1,[14,-2,14,10,5,-16,44,10,58,0,16,13,50,0]]]},
 back:{rel:.34,fl:.53,ca:.72,pre:[[.18,[1.42,2.65,.05]],[.34,[.98,2.40,-1.12]]],f:[-.38,-1.05],post:[[.72,[-1.36,1.70,-.05]],[.86,[-1.46,2.35,.45]],[1,[-1.22,2.70,.78]]],
  b:[[0,[12,0,12,-8,-3,-14,40,13,58,0,34,13,58,0]],[.28,[8,2,2,-32,-8,-16,38,15,62,0,34,16,64,0]],[.52,[6,0,-2,-28,-2,-16,46,17,72,0,40,17,72,0]],[.76,[14,-3,12,18,10,-18,60,13,78,0,14,19,48,0]],[1,[14,-2,14,12,6,-16,54,10,64,0,8,14,40,0]]]},
 inout:{rel:.62,fl:.78,ca:1.0,same:1,pre:[[.20,[1.0,2.45,1.05]],[.40,[-.05,2.25,1.36]],[.62,[1.30,1.85,1.0]]],f:[1.62,.95],post:[[1,[1.55,2.10,.85]]],
  b:[[0,[14,0,14,-6,-4,-16,40,14,58,0,36,14,58,0]],[.36,[19,-3,19,18,13,-22,58,18,82,0,24,26,48,0]],[.66,[20,3,19,-14,-12,-22,18,28,42,0,60,15,84,0]],[1,[14,2,14,-10,-6,-16,10,14,42,0,54,10,64,0]]]}};
/* where the ball is: in the hand, on its way down, on its way up, back in a hand */
function bhBall(D,u,p0){const c=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),fl=[D.f[0],.42,D.f[1]];if(u<D.rel){const K=[[0,p0],...D.pre];let i=0;while(i<K.length-2&&u>=K[i+1][0])i++;return c(K[i][1],K[i+1][1],dkS((u-K[i][0])/(K[i+1][0]-K[i][0])));}
 if(u<D.fl)return c(D.pre[D.pre.length-1][1],fl,(u-D.rel)/(D.fl-D.rel));if(u<D.ca){const t=(u-D.fl)/(D.ca-D.fl);return c(fl,D.post[0][1],t*(1.18-.18*t));}const K=D.post;if(K.length<2)return K[0][1].slice();let i=0;while(i<K.length-2&&u>=K[i+1][0])i++;return c(K[i][1],K[i+1][1],dkS((u-K[i][0])/(K[i+1][0]-K[i][0])));}
function bhStep(st,q,o,P,m,dt,sp,hand){m.f+=dt;const D=BHM[m.hk],u=clamp(m.f/m.e,0,1),s=m.s,z=o.H/6.5,B=bhBall(D,u,m.p0),k=st.k;
 dkPut(P,dkCurve(D.b,u),s,{gr:1});/* on the run his legs keep running, except while the ball goes through them */const sp9=D.sp?1-.85*Math.sin(clamp((u-.10)/.72,0,1)*Math.PI):1;hpRunLegs(st,P,sp,k,hand,dt,{f:m.f*60,f0:0,e:m.e*60,lw:sp9});dkFeet(P,st,0,true);
 const y=B[1]<=1?B[1]:1+(B[1]-1)*z,b=[B[0]*z*s,y,B[2]*z],top=(p,i)=>[p[0]+(i?.14:-.14),p[1]+.40,p[2]-.06];
 /* the hand that pushes it stays on top, then follows through. The other one is already waiting */
 const off=[-1.15*z*s,.50*o.H,.62*z],hs=D.pre[D.pre.length-1][1],he=D.post[0][1],E=p=>[p[0]*z*s,p[1]*z,p[2]*z],R0=s>0;let F,G;const mx=(a,c,t)=>a.map((v,i)=>v+(c[i]-v)*t);
 if(D.same){F=u<D.rel?top(b,R0):mx(top(E(hs),R0),top(E(he),R0),dkS((u-D.rel)/(D.ca-D.rel)));if(u>D.rel&&u<D.fl)F[1]-=.35*Math.sin((u-D.rel)/(D.fl-D.rel)*Math.PI);G=off;}
 else{const a=dkS((u-D.rel)/.16),w=dkS((u-(D.fl-.16))/.18);F=u<D.rel?top(b,R0):mx(mx(top(E(hs),R0),[E(hs)[0]*.45,1.55*z,E(hs)[2]+.15],a),[1.0*z*s,.56*o.H,.62*z],dkS((u-.62)/.3));const wt=top(E(he),!R0);wt[1]+=.25;G=u<D.ca?mx(off,wt,w):top(b,!R0);if(u<D.ca&&u>D.fl)G=mx(G,top(b,!R0),dkS((u-D.fl)/(D.ca-D.fl)));}
 const dy=hpWrap(Math.PI/2-o.ang-(st.ya===undefined?Math.PI/2-o.ang:st.ya)),cy=Math.cos(dy),sy=Math.sin(dy);P.b[0]=(-b[0]*cy+b[2]*sy)/k;P.b[1]=b[1]/k;P.b[2]=(b[0]*sy+b[2]*cy)/k;
 const E9={eL:[-.40,-.50,-.75],eR:[.40,-.50,-.75],hk:1};return Object.assign(R0?{R:F,L:G}:{L:F,R:G},E9);}
function hpMove(q,S,sp){const k=q.mvK,H=q.mvH;if(BHM[k]){const g=ARC.gl,b=g.bp||[q.rx,2.5,q.ry],dx=b[0]-q.rx,dz=b[2]-q.ry,c=Math.cos(q.ang),n=Math.sin(q.ang),s=H<0?-1:1,z=g3Look2(q).H/6.5,y=clamp(b[1],.42,4);return {c:k,hk:k,s,f:0,e:(q.mvD||.42)*1.2,h:H,p0:[clamp((-n*dx+c*dz)*s,-1.8,1.9)/z,y<=1?y:1+(y-1)/z,clamp(c*dx+n*dz,-1.4,2.2)/z]};}""")
r("const m=st.mv,c=CL[m.c+(m.h<0?\"L\":\"\")];m.f+=dt*60*m.r;","const m=st.mv;if(m.hk){ik=bhStep(st,q,o,P,m,dt,sp,hand);key+=m.id;if(m.f>=m.e)st.mv=null;}else{const c=CL[m.c+(m.h<0?\"L\":\"\")];m.f+=dt*60*m.r;")
r("ik=null;key+=m.id;if(m.f>=m.e)st.mv=null;}","ik=null;key+=m.id;if(m.f>=m.e)st.mv=null;}}")
r("function hpRunLegs(st,P,sp,k,hand,dt,m){const w=clamp(","function hpRunLegs(st,P,sp,k,hand,dt,m){const w=(m.lw===undefined?1:m.lw)*clamp(")
s=s.replace("o.frt?70","(o.frt||ik&&ik.hk)?70");
r('["cross","legs","back","spin","hes"].includes(q.mvK)','["cross","legs","back","spin","hes","inout"].includes(q.mvK)')
r('["inout","step"].includes(q.mvK)','["step"].includes(q.mvK)')
# ---------- what your flick means, and combos ----------
r('const k=force||(fwd<-.62?"step":fwd>.8?"hes"','const DL9=human&&A.gl,k=force||(fwd<(DL9?-.86:-.62)?"step":fwd>.84?"hes":DL9&&cross&&fwd<-.40?"legs":DL9&&cross&&fwd>.48?"back"')
r("cross:.36,legs:.38,back:.40,inout:.38}[k]","cross:.40,legs:.44,back:.44,inout:.40}[k]")
r("q.mcd=q.mvD+(A.cls?(human?.22:.34):.12);","{/* good handles get to the next one sooner */const hq=clamp((q.r.drb-60)/35,0,1);q.mcd=q.mvD+(A.cls?(human?.24-hq*.16:.36-hq*.12):.12);}q.cS=chain&&q.lK9&&(q.lK9===\"hes\"||q.lK9===\"inout\"||q.lK9===\"step\")&&k!==q.lK9?.12:chain&&q.lK9===k?-.07*(q.rp9=(q.rp9||0)+1):(q.rp9=0);q.lK9=k;")
r("+chain*.07-(dd>4.3?.16:0)","+chain*.07+(q.cS||0)+(k===\"back\"&&dd<3?.05:0)-(dd>4.3?.16:0)")
# a ball between the legs or behind him is out of reach
r("else if(dd<2.1&&R()<.16*(1.25-e))at.r=\"strip\"","else if(dd<2.1&&R()<(k===\"legs\"||k===\"back\"?.07:k===\"cross\"?.19:.14)*(1.25-e)*clamp(1.5-(q.r.drb-55)/70,.7,1.6))at.r=\"strip\"")
r("const p=k===\"inout\"?.5:.36;","const p=k===\"inout\"?.5:.34;")
# ---------- bounce passes ----------
r("else if(pk==='b'){const lo=.42;p[1]=f<.55?a[1]+(lo-a[1])*(f/.55):lo+(e[1]-lo)*((f-.55)/.45);if(!s.bn&&f>=.55)","else if(pk==='b'){/* two thirds of the way there, a little slower off the floor, up into his hands at the waist */const lo=.42,fb=.585,xb=.64,T9=Math.max(.2,s.dur-.10);e=W(to,[0,.49*g3Look2(to).H,1.25]);const x9=f<fb?f/fb*xb:xb+(1-xb)*(f-fb)/(1-fb);p=g3V.mix(a,e,x9);if(f<fb){const u=f/fb,h=T9*fb;p[1]=a[1]+(lo-a[1])*u+16*h*h*u*(1-u);}else{const u=(f-fb)/(1-fb),h=T9*(1-fb);p[1]=lo+(e[1]-lo)*u+16*h*h*u*(1-u);}if(!s.bn&&f>=fb)")
r("else if(live&&b.pass&&b.pass.to===q){o.ik={L:[-.30,.70*H,1.35],R:[.30,.70*H,1.35],","else if(live&&b.pass&&b.pass.to===q&&b.pass.k==='b'){o.cr=Math.max(o.cr,1.3);o.ik={L:[-.30,.47*H,1.38],R:[.30,.47*H,1.38],dL:[0,-.2,1],dR:[0,-.2,1],w:clamp(b.pass.t/b.pass.dur*1.6,0,1)};}\n   else if(live&&b.pass&&b.pass.to===q){o.ik={L:[-.30,.70*H,1.35],R:[.30,.70*H,1.35],")
# short ones sneak under hands, long ones hang around too long
r("const p=.075*({b:1.45,l:.3}[ps.k]||.8)","const L8=Math.hypot(ps.to.x-ps.sx,ps.to.y-ps.sy),p=.075*({b:(L8<17?.62:L8<25?1.15:1.9)*((z.p.ht||78)>=81?.85:1.05),l:.3}[ps.k]||.8)")
r("(b.pass.k==='b'?.55:","(b.pass.k==='b'?clamp(.38+(Math.hypot(b.pass.to.x-b.pass.sx,b.pass.to.y-b.pass.sy)-14)*.045,.38,1.2):")
r("bounce passes get tipped more, chest passes get picked more","short bounce passes go under hands and long ones get tipped, chest passes get picked more")
# the computer feeds the post and hits cutters with it
r("A.ball.pass={from:q,to,lob:lb,","const pk0=A.pk;if(!lb&&!A.pk&&q.team===1&&A.crossed&&A.state==='live'){const L8=Math.hypot(to.x-q.x,to.y-q.y);if(L8<18&&L8>6&&Math.hypot(rimOf(1)-to.x,25-to.y)<15&&arcD2(arcNearest(q,0),q)<6)A.pk='b';}A.ball.pass={from:q,to,lob:lb,")
r("A.ball.pass.sail=arcSail(A.ball.pass);","A.pk=pk0;A.ball.pass.sail=arcSail(A.ball.pass);")
r("flick away from the ball hand to cross over, again for between the legs and behind the back, toward the ball hand for an in-and-out, back for a step-back, forward to hesitate, and roll it to spin.","flick straight across, away from the ball hand, to cross over. Across and back toward you goes between the legs. Across and toward the rim goes behind the back. Flick toward the ball hand for an in-and-out, straight back for a step-back, straight ahead to hesitate, and roll it to spin. Set a man up with a hesitation or an in-and-out, then hit him with the next move.")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok handles")
