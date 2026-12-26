# Smoother jump shots: one motion from the pocket to the release, a ball that leaves the hand clean, a held follow-through
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function jmBody(st,q,o,P,c){","""/* the arms run on their own clock: even speed up to the set point, a beat there (his own), then one long push */
const FMT={pure:[.70,.55],rise:[.66,.28],std:[.70,.45],quick:[.64,.85],set:[.70,.75],cat:[.66,.22],side:[.70,.45]};
function fmTab(c){if(c.fm9)return c.fm9;const P=hpBuf(),t={G:[],X:[]},B=HP.BI,T=[0];let pv=null,L=0;const N=92,sp=[];for(let i=0;i<=N;i++){hpSamp(c,50+i*.5,P);hpFK(P,t);const a=t.X[B.RightHand],b=t.X[B.Spine1],p=[a[0]-b[0],a[1]-b[1],a[2]-b[2]];if(pv){const d=Math.hypot(p[0]-pv[0],p[1]-pv[1],p[2]-pv[2]);L+=d;T.push(L);sp.push(d);}pv=p;}
 let k=56,bd=9;for(let i=54;i<84;i++){const d=(sp[i-1]+sp[i]+sp[i+1])/3;if(d<bd){bd=d;k=i;}}for(let i=0;i<=N;i++)T[i]/=L||1;return c.fm9={T,s:clamp(T[k],.4,.9)};}
function fmAt(c,f,k){if(f<=50||f>=96)return f;const W=fmTab(c),u=(f-50)/46,[us,mk]=FMT[k]||FMT.std,ls=W.s,g1=ls/us,g2=(1-ls)/(1-us),ms=Math.min(g1,g2)*mk,H=(a,b,m0,m1,w,x)=>{const x2=x*x,x3=x2*x;return a*(2*x3-3*x2+1)+b*(3*x2-2*x3)+m0*w*(x3-2*x2+x)+m1*w*(x3-x2);},v=u<us?H(0,ls,g1*.75,ms,us,u/us):H(ls,1,ms,g2*1.7,1-us,(u-us)/(1-us)),T=W.T;let i=0,j=T.length-1;while(j-i>1){const m=i+j>>1;if(T[m]<=v)i=m;else j=m;}return 50+.5*(i+clamp((v-T[i])/((T[j]-T[i])||1),0,1));}
function fmArms(st,q,o,P,c){const f=o.f;if(f<=50||f>=96)return;const fa=fmAt(c,f,formOf(q).k),B=st.B,BI=HP.BI,R0=BI.RightHand;if(Math.abs(fa-f)<.05)return;hpSamp(c,fa,B);hpFK(B,st);const rb=HQ.rot(HQ.inv(st.G[R0]),g3V.sub(B.b,st.X[R0]));for(const L of[JMARR,JMARM])for(const n of L)for(let j=0;j<4;j++)P.q[BI[n]*4+j]=B.q[BI[n]*4+j];hpFK(P,st);const b=g3V.add(st.X[R0],HQ.rot(st.G[R0],rb));for(let j=0;j<3;j++)P.b[j]=b[j];}
/* after it is gone: snap, hold it up there, let it down easy */
function fmFol(rel,h){const e=.95,a=.13+(Math.min(rel,h)-.13)*.10;if(rel<.13)return rel;if(rel<h)return a;return a+(.60-a)*dkS((rel-h)/(e-h));}
function jmBody(st,q,o,P,c){if(HPF[formOf(q).k]===o.clip)fmArms(st,q,o,P,c);""")
r("hpSamp(c,97+66*(rel<.15?rel:rel<h?.15+(rel-.15)*.12:.15+(h-.15)*.12+(rel-h)*1.9),B);arm(JMARR,B,1);hpSamp(c,97+66*rel*1.45,B);","hpSamp(c,97+66*fmFol(rel,h),B);arm(JMARR,B,1);hpSamp(c,97+66*Math.min(rel*1.2,.72),B);")
r("h=clamp(fm.hold*.92,.24,.62),B=st.B","h=clamp(fm.hold*.80,.24,.54),B=st.B")
r('st.bl=st.bd=o.mode==="shot"?.13:','st.bl=st.bd=o.mode==="shot"?.17:')
# the ball goes straight from the fingertips into its flight
r('s.kind==="lay"?.385:.075;if(s.t<t0||!s.h2){','s.kind==="lay"?.385:g.hp?0:.075;if(!s.h2&&t0===0&&s.hx&&s.hx.every(Number.isFinite))s.h2=s.hx.slice();if(s.t<t0||!s.h2){')
r(":.075+.075;s.blk={",":.085;s.blk={")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok form")
