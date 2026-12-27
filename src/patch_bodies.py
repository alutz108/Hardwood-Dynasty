# Bodies: real proportions (a waist, a chest, shorts that fit), posture, and arms that swing with the legs
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- 1. the base body, re-cut once when it loads ----------
r("function hpData(){if(HP&&HP.CL)return HP;","""/* the model came in square: as deep as he was wide, no waist, shorts to the shins. Measured against real 6'6" players and re-cut.
   [height on the body, how wide, how deep] */
const PCT=[[11.2,.87,.80],[12.3,.845,.775],[13.4,.855,.785],[14.4,.92,.845],[15.4,.98,.905],[16.5,1,.945],[17.6,1,1]],PCS=[[6.7,.735],[7.5,.765],[8.5,.82],[9.5,.90],[10.6,1]];
function pcAt(T,y,k){if(y<=T[0][0])return T[0][k];for(let i=1;i<T.length;i++)if(y<=T[i][0]){const u=(y-T[i-1][0])/(T[i][0]-T[i-1][0]);return T[i-1][k]+(T[i][k]-T[i-1][k])*u;}return T[T.length-1][k];}
function pcSculpt(M,mesh){const v=new DataView(mesh.buffer,mesh.byteOffset),st=M.st,lo=M.lo,hi=M.hi,tor=new Set(["Hips","LowerBack","Spine","Spine1","LHipJoint","RHipJoint","Neck"].map(n=>M.bones.findIndex(b=>b.n===n)));
 for(let i=0;i<M.nv;i++){const a=i*st,pt=mesh[a+6];if(pt!==0&&pt!==2&&pt!==3)continue;const p=[0,1,2].map(j=>lo[j]+v.getUint16(a+j*2,true)/65535*(hi[j]-lo[j]));let [x,y,z]=p,fx=1,fz=1;const sg=x<0?-1:1;
  if(pt===0){if(y>11&&y<17.7&&Math.abs(x)<2.3){let w=0;for(let k=0;k<4;k++)if(tor.has(mesh[a+20+k]))w+=mesh[a+24+k]/255;fx=1+(pcAt(PCT,y,1)-1)*w;fz=1+(pcAt(PCT,y,2)-1)*w;x*=fx;z=.36+(z-.36)*fz;}
   else if(y>6.35&&y<7.6&&Math.abs(x)>.5&&Math.abs(x)<2.4){/* thigh: carry it up inside the shorter shorts */const y1=6.35+(y-6.35)*2.35,u=(y1-6.35)/2.4,cx=1.62-.13*u,g=1-.10*u;x=sg*(cx+(Math.abs(x)-1.55)*g);z=.33+(z-.33)*g;y=y1;}else continue;}
  else if(pt===2){fx=pcAt(PCT,y,1);fz=pcAt(PCT,y,2);x*=fx;z=.40+(z-.40)*fz;}
  else{if(y>10.6){fx=Math.min(1,pcAt([[10.6,.95],[11.5,.885],[12.3,.862]],y,1));fz=pcAt([[10.6,.94],[11.5,.835],[12.3,.80]],y,1);x*=fx;z=.40+(z-.40)*fz;}
   else{const e=(10.6-y)/3.9,k=pcAt(PCS,y,1),cx=1.18+.52*e,zz=.32+.10*e,q=.95+(1-.95)*Math.min(1,e*3);x=sg*Math.max(.02,(cx+(Math.abs(x)-cx)*k)*(e<.33?q:1));z=zz+(z-zz)*k*(e<.33?.94+.06*e*3:1);y=10.6-(10.6-y)*.905;fx=fz=k;}}
  [x,y,z].forEach((c,j)=>v.setUint16(a+j*2,Math.round(clamp((c-lo[j])/(hi[j]-lo[j]),0,1)*65535),true));
  if(fx!==1||fz!==1){let nx=v.getInt8(a+8)/127/fx,ny=v.getInt8(a+9)/127,nz=v.getInt8(a+10)/127/fz;const l=Math.hypot(nx,ny,nz)||1;v.setInt8(a+8,Math.round(nx/l*127));v.setInt8(a+9,Math.round(ny/l*127));v.setInt8(a+10,Math.round(nz/l*127));}}
 return mesh;}
function hpData(){if(HP&&HP.CL)return HP;""")
r("head:M.bones.map(b=>b.h),mesh:b64(D.mesh)};","head:M.bones.map(b=>b.h),mesh:pcSculpt(M,b64(D.mesh))};")
# ---------- 2. less puff in the cloth ----------
r("p+=n*tuck*(.035+.13*t+.17*bl*(.8+.2*sin(th*5.+1.)));","p+=n*tuck*(.02+.06*t+.10*bl*(.8+.2*sin(th*5.+1.)));")
r("p.xz+=u*inr*(.10*t+.44*t*t+.075*t*sin(","p.xz+=u*inr*(.05*t+.15*t*t+.055*t*sin(")
r("p.y-=.42*t*t;hem=","p.y-=.10*t*t;hem=")
r("if(pt==2)p.xz*=mix(.70,1.,smoothstep(12.5,13.3,p0.y));if(pt==3){p.y=max(p.y,10.7);p.xz*=.72;}","if(pt==2)p.xz*=mix(.83,1.,smoothstep(12.5,13.3,p0.y));if(pt==3){p.y=max(p.y,10.7);p.xz*=.84;}")
r("fat:clamp((bodyOf(q.p).B.be-1)*.5+.02,-.02,.10)","fat:clamp((bodyOf(q.p).B.be-1)*.28,-.02,.04)")
# ---------- 3. frames that look like college players ----------
for a,b in (("b:27.7,w:2,sh:1.07,be:1.03,lg:-.035,th:1.07,ar:1.08","b:26.5,w:2,sh:1.05,be:1.05,lg:-.03,th:1.06,ar:1.07"),
 ("b:24.6,w:3,sh:1.01,be:1,lg:-.01","b:24.1,w:3,sh:1.01,be:.99,lg:-.01"),("b:26,w:4,sh:1.06,be:.99","b:25.1,w:4,sh:1.05,be:.98"),("b:24.2,w:3,sh:1.01,be:.98","b:23.9,w:3,sh:1.01,be:.97"),
 ("b:26,w:4,sh:1.07,be:.98,lg:0,th:1.04,ar:1.08","b:25.0,w:4,sh:1.06,be:.95,lg:0,th:1.03,ar:1.08"),("b:28.4,w:4,sh:1.06,be:1.16,lg:-.02,th:1.08,ar:1.05","b:26.7,w:4,sh:1.04,be:1.12,lg:-.02,th:1.06,ar:1.04"),
 ("b:24.6,w:6,sh:1.06,be:.95","b:24.2,w:6,sh:1.06,be:.93"),("b:28,w:6,sh:1.09,be:1.05,lg:-.03,th:1.08,ar:1.1","b:26.6,w:6,sh:1.07,be:1.03,lg:-.025,th:1.06,ar:1.09"),("b:24.2,w:4,sh:1.02,be:1,lg:.005","b:23.8,w:4,sh:1.02,be:.98,lg:.005")):r(a,b)
r("ws:ht+B.w+Math.round(rn(2)*3)};}","ws:ht+B.w+Math.round(rn(2)*3),v:[rn(3),rn(4),rn(5),rn(6),rn(7)]};}")
r("return (b.wt-215)/48+","return (b.wt-211)/43+")
a=s.index("function hpShape(b){");b=s.index("const off=D.off.map((o,i)=>{const p=D.par[i];if(p<0)return o;const k=p*9;",a)
s=s[:a]+"""function hpShape(b){const D=HP,NB=D.NB,M=D.M.bones,ht=b.ht,B=b.B,V=b.v||[0,0,0,0,0],g=clamp(Math.sqrt(b.wt/(206*Math.pow(ht/78,3))),.86,1.16),pw=e=>Math.pow(g,e),hd=clamp(Math.pow(78/ht,.72),.92,1.08),lL=1+B.lg+(ht-78)*.0022+V[0]*.016,
  /* muscle goes to the shoulders, chest and arms. Only the heavy builds carry it at the waist */
  sw=clamp(pw(.7),.92,1.09)*(.25+.75*B.sh)*(1-(ht-78)*.003)*(1+V[1]*.04),cw=pw(.95)*(.45+.55*B.sh)*(1+V[1]*.04),cd=pw(1.2)*(1+V[2]*.07),ww=pw(1.6)*B.be*(1+V[2]*.06),wd=pw(1.8)*B.be*(1+V[2]*.08),am=pw(1.7)*B.ar*(1+V[3]*.08),tm=pw(1.35)*B.th*(1+V[4]*.05),cm=pw(1.05)*(.5+.5*B.th)*(1+V[4]*.11),
  aL=clamp((b.ws/ht*10.4-2.32*sw)/8.05,.92,1.16),tL=(20.8-.85-10.6*lL-2.81*hd)/6.54,ft=clamp(1+(ht-78)*.004+(g-1)*.25,.94,1.06),nk=clamp(pw(1.3)*(.6+.4*B.sh),.9,1.14),cs=pw(1.55),fr=Math.max(0,B.be-1);
 const S=new Float32Array(NB*9),dg=(i,x,y,z)=>{S[i*9]=x;S[i*9+4]=y;S[i*9+8]=z;},ax=(i,c,L,W)=>{const u=g3V.nrm(D.off[c]);for(let r=0;r<3;r++)for(let q=0;q<3;q++)S[i*9+r*3+q]=(r===q?W:0)+(L-W)*u[r]*u[q];};
 M.forEach((m,i)=>{const n=m.n,L=n.startsWith("Left")||n[0]==="L"&&n!=="LowerBack",Sd=L?"Left":"Right";
  if(n==="Hips"||/HipJoint/.test(n))dg(i,.45+.55*ww,tL,.35+.65*wd);else if(n==="LowerBack")dg(i,ww,tL,wd*(1+fr*.5));else if(n==="Spine")dg(i,ww*.5+cw*.5,tL,(wd+cd)/2*(1+fr*.35));else if(n==="Spine1")dg(i,cw*.65+sw*.35,tL,cd);
  else if(/Shoulder/.test(n))dg(i,sw,.4+.6*pw(1.1),.3+.7*cd);else if(n==="Neck"||n==="Neck1")dg(i,.4*hd+.6*nk,hd,.4*hd+.6*nk);else if(n==="Head")dg(i,hd,hd,hd);
  else if(/ForeArm$/.test(n))ax(i,D.BI[Sd+"Hand"],aL,.35+.65*am);else if(/Arm$/.test(n))ax(i,D.BI[Sd+"ForeArm"],aL,am);else if(/Hand|Finger|Thumb/.test(n)){const h=clamp(.5+.5*aL+(ht-78)*.003,.95,1.1);dg(i,h,h,h);}
  else if(/UpLeg$/.test(n))ax(i,D.BI[Sd+"Leg"],lL,tm);else if(/Leg$/.test(n))ax(i,D.BI[Sd+"Foot"],lL,cm);else dg(i,ft,ft,ft);});
 """+s[b:]
r("return {S,off,aL,lL,ft,cs};}","return {S,off,aL,lL,ft,cs,sx:(sw+ww)/2,V};}")
# ---------- 4. posture and arms ----------
r("/* when the motion changes, keep the speed every joint already had","""/* how he carries himself. The recordings had everybody folded at the waist with both arms out front. Stand him up, level his head,
   and let each arm swing with the opposite leg, the way people run */
const pcQ=(P,n)=>{const i=HP.BI[n]*4;return [P.q[i],P.q[i+1],P.q[i+2],P.q[i+3]];},pcTilt=q=>{const u=HQ.rot(q,[0,1,0]);return Math.atan2(u[2],u[1]);};
function pcPose(st,P,o,sp,dt,ik,yaw){const N=o.set==="free",DF=o.set==="def",H=o.H,k=st.k,V=st.sp&&st.sp.V||[0,0,0,0,0],lp=(n,t,r)=>st[n]=st[n]===undefined||o.cut?t:st[n]+(t-st[n])*(1-Math.exp(-dt*r)),S1=(a,b)=>{const u=clamp((sp-a)/(b-a),0,1);return u*u*(3-2*u);};
 const hip=pcQ(P,"Hips");let qT=hip;for(const b of ["LowerBack","Spine","Spine1"])qT=HQ.mul(qT,pcQ(P,b));let qN=HQ.mul(HQ.mul(qT,pcQ(P,"Neck")),pcQ(P,"Neck1"));const qH=HQ.mul(qN,pcQ(P,"Head"));
 const t0=lp("tpT",pcTilt(qT),5),n0=lp("tpN",pcTilt(qN),5),h0=lp("tpH",pcTilt(qH),5),low=clamp((o.low||0)*2,0,1),hand=o.hand<0?"L":"R",rn=S1(7,14);
 st.rdy=st.rdy===undefined?0:st.rdy+((o.rdy?1:0)-st.rdy)*(1-Math.exp(-dt*5));const rd=st.rdy*(1-S1(3,7));
 let pre=null;if(!N&&!DF&&!ik&&sp>4){hpFK(P,st);const X=st.X[HP.BI[(hand==="L"?"Left":"Right")+"Hand"]];pre=X.slice();}
 /* degrees forward: standing tall, a little more the faster he goes */
 const want=(DF?.46-.26*S1(9,17):N?.045+.065*S1(3,10)+.12*S1(10,21)+rd*.17+V[2]*.05:.20+.11*S1(8,20)),w=(1-low)*(N||DF?1:.75*S1(3,8)),c=clamp(want-t0,-.75,N?.12:0)*w;
 if(Math.abs(c)>.004)for(const [b,m] of [["LowerBack",.36],["Spine",.34],["Spine1",.30]])hpPre(P,b,HQ.ax(1,0,0,c*m));
 const cn=clamp(want*.55+.06-(n0+c),-.7,.35)*(1-low)*(N||DF?1:.6);if(Math.abs(cn)>.004){hpPre(P,"Neck",HQ.ax(1,0,0,cn*.5));hpPre(P,"Neck1",HQ.ax(1,0,0,cn*.5));}
 const ch=clamp((N?.03:.06)-(h0+c+cn),-.6,.5)*(1-low);if(Math.abs(ch)>.004)hpPre(P,"Head",HQ.ax(1,0,0,ch));
 if(st.ov||o.low>.2&&!DF)return ik;
 const fw=S=>HQ.rot(HQ.mul(HQ.mul(hip,pcQ(P,S[0]+"HipJoint")),pcQ(P,S+"UpLeg")),[0,-1,0])[2],D=fw("Right")-fw("Left"),wx=st.sp?st.sp.sx:1,z0=Math.sin(want)*.27*H,arm=(S)=>{const sg=S==="L"?-1:1,f=clamp((S==="L"?D:-D)/(.72+.45*rn),-1.05,1.05)*(st.bk?.4:1),q3=(m,z,p)=>m.map((a,i)=>z[i]+f*(p[i]-a)/2+f*f*((p[i]+a)/2-z[i]));
   /* walking: long and loose. Running: elbows bent, hand to the chin, then back past the hip */
   const a=q3([.93,.470*H,-.34],[.93,.452*H,.34],[.82,.488*H,.92]),b=q3([1.02,.575*H,-.40],[.88,.625*H,.66],[.46,.765*H,1.02]);let p=a.map((v,i)=>v+(b[i]-v)*rn);
   if(rd>.01){const y=.60+V[3]*.04;p=p.map((v,i)=>v+([.62+V[1]*.1,y*H,.98][i]-v)*rd);}
   return [p[0]*sg*(1+(wx-1)*1.2),p[1],p[2]+z0*(.4+.6*rn)*(1-rd*.4)];};
 const pole=sg=>[sg*(.30+.55*rd),-.35,-1+.6*rd];
 if(DF){/* one hand in the passing lane, one down on the ball, and both arms run when he has to chase */if(ik||st.opn&&Math.abs(st.opn)>.5&&sp<13)return ik;const e=S1(9,15),up=o.row%2?1:-1,A9=S=>{const sg=S==="L"?-1:1,hi=sg===up,b=[(hi?1.62:1.45)*sg*(1+(wx-1)),(hi?.61:.43)*H,hi?.78:.95],c=arm(S);return b.map((v,i)=>v+(c[i]-v)*e);};return {L:A9("L"),R:A9("R"),eL:[-.75+.4*e,-.45,-.45-.5*e],eR:[.75-.4*e,-.45,-.45-.5*e],ez:16+18*e,w:.92};}
 if(N){if(ik)return ik;return {L:arm("L"),R:arm("R"),eL:pole(-1),eR:pole(1),ez:34,cu:.85+.35*rn-.45*rd};}
 if(ik||!pre)return ik;
 /* dribbling on the run: the ball hand stays with the ball, the other arm runs */
 const dy=hpWrap(Math.PI/2-o.ang-yaw),cy=Math.cos(dy),sy=Math.sin(dy),bh=[(-pre[0]*cy+pre[2]*sy)*k,pre[1]*k,(pre[0]*sy+pre[2]*cy)*k],R={ez:70,w:S1(4,8)};R[hand]=bh;const of=hand==="L"?"R":"L";R[of]=arm(of);R["e"+of]=pole(of==="L"?-1:1);return R;}
/* when the motion changes, keep the speed every joint already had""")
r(" if(o.ftb&&o.mode==='loco'&&sp<1)ftBody("," if(o.mode==='loco'&&!o.ftb){ik=pcPose(st,P,o,sp,dt,ik,yaw);if(st.rdy>.02)wantC=Math.max(wantC,1.05*st.rdy);}\n if(o.ftb&&o.mode==='loco'&&sp<1)ftBody(")
r("const ez=o.mode==='loco'&&!ik.B&&!o.cut?1-Math.exp(-dt*15):1;","const ez=o.mode==='loco'&&!ik.B&&!o.cut?1-Math.exp(-dt*(ik.ez||15)):1;")
# off the ball in the half court: knees bent, hands ready
r("   else if(q.pas>0&&!(S&&S.ov)){o.ik={L:[-.34,.70*H,1.85]","   else if(off&&live&&h&&!has&&A.crossed&&!(q.pas>0)&&!b.pass&&sp<7&&Math.hypot(h.x-q.x,h.y-q.y)<34&&!q.scr){o.rdy=1;}\n   else if(q.pas>0&&!(S&&S.ov)){o.ik={L:[-.34,.70*H,1.85]")
r("if(g3V.len(hn)<.2)hn=[0,0,1];}hpArm(st,S,t,e?lv(e):t[1]>16.5?[s*.8,-.3,.55]:[s*.75,-.8,-.25],hf,hn,w);}","if(g3V.len(hn)<.2)hn=[0,0,1];}hpArm(st,S,t,e?lv(e):t[1]>16.5?[s*.8,-.3,.55]:[s*.75,-.8,-.25],hf,hn,w,E.cu);}")
r("(g.bk9||0)>.03&&ah<36&&","((g.bk9||0)>.03||!A.ibs&&!A.crossed&&(A.off===0||A.nx===0)&&(A.state==='live'||A.state==='inbound'||A.state==='dead'))&&ah<36&&")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok bodies")
