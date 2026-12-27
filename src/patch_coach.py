# Coaches: normal builds, real clothes. Suits with a shirt and tie, open collars, quarter-zips and polos, slacks and dress shoes
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- who he is ----------
r("/* officials, benches and coaches use the same body */","""/* a coach: same man all season. Clothes, build, age and hair come from his name */
const COB=[["fit",24.6,.97,0],["average",26.6,1.04,.10],["average",27.4,1.06,.16],["stocky",29.4,1.11,.30],["big",31.6,1.18,.55]],COC=[[.125,.132,.152],[.066,.092,.180],[.052,.052,.058],[.27,.28,.30],[.17,.178,.20],[.066,.092,.180],[.175,.150,.130]],COP=[[.075,.08,.095],[.44,.36,.25],[.030,.030,.034],[.05,.065,.12],[.20,.205,.22]];
function coLook(s,a){const A=ARC,M=A.coK||(A.coK={}),k=s+"-"+a;if(M[k])return M[k];const t=s?A.o:A.u;let nm=(t&&t.name)||"x";try{if(typeof S!=="undefined"&&S&&t.id===S.user&&S.coach)nm=S.coach.name||nm;else if(t.coach)nm=t.coach.fn+t.coach.ln;}catch(e){}
 let h=2166136261;for(const c of nm+"|"+a)h=Math.imul(h^c.charCodeAt(0),16777619)>>>0;const R1=()=>{h=(h+0x6D2B79F5)>>>0;let t=Math.imul(h^h>>>15,h|1);t^=t+Math.imul(t^t>>>7,t|61);return ((t^t>>>14)>>>0)/4294967296;},pk=x=>x[Math.floor(R1()*x.length)];
 const head=a?coLook(s,0):null,u=R1(),out=head?(R1()<.75?head.out:pk([0,1,2,2,3])):u<.46?0:u<.58?1:u<.92?2:3,B=pk(COB),ht=70+Math.floor(R1()*7),cc=ARC.gl.K[s].cc,lm=c=>c[0]*.3+c[1]*.6+c[2]*.1,
  id=9000000+(h%900000),p={id},L=lookOf(p),old=R1(),g=old<.30?[.36,.355,.35]:old<.48?[.60,.595,.585]:old<.72?[.15,.14,.135]:L.f==="b"?[.13,.08,.05]:[.05,.042,.04];
 Object.assign(L,{st:+pk(L.f==="a"?[0,0,1,1,1,3]:[0,1,11,11,11,11,1]),hair:g,bd:+pk([0,0,0,0,1,1,3,6]),T:[0,0,0,0,0,0,0],arm:0,leg:0,wr:0,el:0,hb:0,tip:0,low:0,m2:L.m2*.6,sp:0,sock:0});
 const suit=out<2,j=suit?pk(COC):out===2?pk([cc,cc,[.045,.047,.055],[.34,.35,.37],[.80,.80,.81]]):pk([cc,cc,[.85,.85,.86],[.045,.047,.055]]),pants=suit?j:pk(COP),brt=c=>lm(c)<.09?c.map(v=>Math.min(1,v*2.2+.05)):c,sh=pk([[.90,.90,.91],[.90,.90,.91],[.62,.72,.88],[.86,.82,.84]]),tie=lm(cc)>.75?[.55,.08,.08]:brt(cc);
 return M[k]={out,p,L,j,pants,sh,tie:suit?tie:Math.abs(lm(j)-lm(cc))<.12?[.92,.92,.93]:brt(cc),shoe:suit?pk([[.022,.020,.020],[.022,.020,.020],[.13,.065,.035]]):pk([[.022,.020,.020],[.16,.09,.05],[.80,.80,.80]]),belly:B[3],bod:{wt:Math.round(B[1]*ht*ht/703),ht,ws:ht+2,bmi:B[1],B:{sh:.97,be:B[2],lg:0,th:.97,ar:.84},v:[R1()-.5,(R1()-.5)*.6,0,0,0]}};}
const RFB=[{wt:184,ht:73,ws:75,bmi:24.3,B:{sh:.96,be:1.0,lg:0,th:.97,ar:.88},v:[0,0,0,0,0]},{wt:198,ht:73,ws:75,bmi:26,B:{sh:.96,be:1.06,lg:0,th:.98,ar:.88},v:[.2,0,.3,0,0]}];
/* officials, benches and coaches use the same body */""")
r("const q=h.ex[r]&&!h.ex[r].par?h.ex[r]:(h.ex[r]={i:r});","const q=h.ex[r]&&!h.ex[r].par?h.ex[r]:(h.ex[r]={i:r});/* a row can go to somebody else when the man before him is out of the picture */const k9=o.bp?o.bp:(co?\"c\"+(o.cs===undefined?\"\":o.cs+\"-\"+(o.ca||0)):\"x\")+o.cell+\"|\"+(o.hs||0)+\"|\"+(o.skin?o.skin[0]:0);if(q.k9!==k9){q.k9=k9;q.kit=0;if(!o.bp)q.p=null;if(q.hp)q.hp.sp=null;}const CK=co&&o.cs!==undefined?coLook(o.cs,o.ca||0):null;if(CK&&!q.kit){q.kit=1;const L=CK.L,P=lookPar(CK.p,{base:o.kit.hx||\"333333\",trim:\"ffffff\",acc:0,j:[CK.out,CK.belly,0]});hpPar(h,r,{...P,cell:-1,base:CK.j,trim:CK.pants,flag:4,fat:0,shoe:CK.shoe,kx:[...CK.sh,0,...CK.tie,0,0,0,0,0,0,0,0,0]});}")
r("hand:1,mode:o.seated?\"sit\":\"loco\",set:\"free\",look:[ARC.ball.x,ARC.ball.y],ik:null,","hand:1,mode:o.seated?\"sit\":\"loco\",set:\"free\",look:[ARC.ball.x,ARC.ball.y],ik:null,bod:CK?CK.bod:ref?RFB[r%2]:null,")
r("if(!st.sp&&q.p)st.sp=hpShape(bodyOf(q.p));","if(!st.sp&&(q.p||o.bod))st.sp=hpShape(q.p?bodyOf(q.p):o.bod);")
r("H:6.15,big:1.03,skin:G3_SKIN[s?0:1],hair:[.32,.30,.29],hs:s?0:4,coach:1,","H:g.hp&&g.hq?coLook(s,0).bod.ht/12:6.15,big:1.03,skin:G3_SKIN[s?0:1],hair:[.32,.30,.29],hs:s?0:4,coach:1,cs:s,ca:0,")
# an assistant takes the seat next to him
r("(g.hp&&g.hq?hpExtra:g3Body)(g,{x:bs?x+(s?1.6:-1.6):x,y:bz,z:(up?j:0)+(bs?0:yb),ang:bs?(s?3.14:0):1.57,H:A.bn&&A.bn[s][i]?(A.bn[s][i].ht||78)/12:6.3+(i%4)*.15,bp:A.bn&&A.bn[s][i],big:1,",
  "const as9=g.hp&&g.hq&&i===(s?0:7),b9=A.bn&&A.bn[s][s&&g.hp&&g.hq?i-1:i];(g.hp&&g.hq?hpExtra:g3Body)(g,{...(as9?{coach:1,cs:s,ca:1}:{}),x:bs?x+(s?1.6:-1.6):x,y:bz,z:(up?j:0)+(bs?0:yb),ang:bs?(s?3.14:0):1.57,H:as9?coLook(s,1).bod.ht/12:b9?(b9.ht||78)/12:6.3+(i%4)*.15,bp:as9?null:b9,big:1,")
r("hs:i%5,kit:K,far:1,cell:10+s,","hs:i%5,kit:K,far:1,cell:as9?-1:10+s,")
# ---------- the cut of the clothes ----------
r("if(pt==2){float y=p0.y,t=smoothstep(16.8,13.4,y)","bool co=k2.w>3.5;if(pt==2&&!co){float y=p0.y,t=smoothstep(16.8,13.4,y)")
r("if(pt==2)p-=n*.24*smoothstep(12.55,12.15,p0.y);","""if(pt==2&&!co)p-=n*.24*smoothstep(12.55,12.15,p0.y);
if(co){vec4 kc=texelFetch(uK,ivec2(17,r),0);float ot=kc.y,sax=abs(p0.x),y=p0.y;
 if(pt==2){/* hangs from the shoulders instead of hugging the ribs */p+=n*(ot<1.5?.10:.085);p.x*=1.+(ot<1.5?.085:.06)*smoothstep(15.2,13.6,y);p+=n*(ot<1.5?.05:.12)*smoothstep(12.6,11.6,y);float e=aU.x*20.;p-=n*.085*smoothstep(.22,.02,e)*step(13.,y);}
 if(pt==3){float jk=ot<1.5?smoothstep(10.62,10.72,y):0.;p+=n*(.13*jk-(ot<1.5?0.:.15*smoothstep(11.35,11.7,y)));p.x*=1.+.05*jk;}
 if(pt!=1&&y<15.6&&y>10.&&sax<2.3){float b=kc.z*exp(-(y-13.15)*(y-13.15)*.55);p.z+=b*.95*smoothstep(-.1,1.3,p0.z);p.x*=1.+b*.16;}
 if(pt==0&&y>9.&&sax>1.95&&(ot<2.5||sax<3.45)){vec3 q=vec3(sax,p0.y,p0.z),A=vec3(2.32,16.83,.23),E=vec3(4.41,14.45,.26),W=vec3(6.,12.91,2.58),u=E-A,v=W-E;float tu=clamp(dot(q-A,u)/dot(u,u),0.,1.),tv=clamp(dot(q-E,v)/dot(v,v),0.,1.);vec3 cu=A+u*tu,cv=E+v*tv;bool up=dot(q-cu,q-cu)<dot(q-cv,q-cv);vec3 c0=up?cu:cv,d=q-c0;float L=max(length(d),.01),R0=up?mix(.80,.63,tu):mix(.62,.46,tv),w=smoothstep(1.95,2.7,sax)*(up?1.:smoothstep(.965,.93,tv));if(ot>2.5)w*=smoothstep(3.45,3.38,sax);d/=L;d.x*=p0.x<0.?-1.:1.;p+=d*(max(0.,R0-L)*.85+.055)*w;}
 if(pt==0&&y>17.2&&y<18.3&&sax<1.25){float w=smoothstep(17.3,17.6,y)*smoothstep(18.13,18.06,y);p+=normalize(vec3(p0.x,0.,p0.z-.25))*.085*w;}}""")
# ---------- paint ----------
r("if(fl>1.5&&(R.y<12.&&ax<4.2||","if(fl>1.5&&fl<3.5&&(R.y<12.&&ax<4.2||")
r("vec3 n=normalize(vN);if(!gl_FrontFacing","""if(fl>3.5){vec4 kc=texelFetch(uK,ivec2(17,r),0);float ot=kc.y,ax=abs(R.x);vec3 W=texelFetch(uK,ivec2(18,r),0).rgb,Q=texelFetch(uK,ivec2(19,r),0).rgb;
 if(pt==5){c=k4.rgb*(vU.x<.32?.40:1.);gl=.42;}else if(pt==4){c=T;gl=.05;sk=0.;}
 else if(pt==0||pt==2||pt==3){vec3 k=B;float w=1.,g2=.05,fz=sst(-.05,.12,vRN.z)*step(-.1,R.z),y=R.y,fa=dot(vec3(ax,R.yz)-vec3(4.41,14.45,.26),vec3(1.59,-1.54,2.32))/10.28;bool arm=pt==0&&y>9.&&ax>2.1;
  if(pt==0&&y<12.&&ax<4.2||pt==3)k=T;
  if(arm){if(ot<1.5){k=fa>.925?W:B;if(fa>.955)w=0.;if(fa>.74&&fa<.88&&vRN.z<0.)k*=1.-.4*step(length(vec2(fract(fa*26.)-.5,0.)),.12);}else if(ot<2.5){k=fa>.86?B*.80*(.93+.07*step(.5,fract(fa*60.))):B;if(fa>.945)w=0.;}else{k=ax>3.28?B*.80:B;if(ax>3.42)w=0.;}}
  else if(pt==0&&y>18.10)w=0.;
  else if(y>9.&&!(pt==3&&ot>1.5)&&!(pt==3&&y<10.70)&&!(pt==0&&y<12.)){k=B;
   if(ot<1.5){/* jacket */float vw=.66*pow(clamp((y-14.55)/2.9,0.,1.),.85),lw=.40*sst(14.5,16.1,y)*sst(17.75,17.2,y);
    if(y>17.72&&ax<.92&&(pt==0||ax<.80))k=W;if(fz>.5){if(ax<vw&&y>14.55){k=W*(.96+.04*step(.03,ax));if(ot<.5){float tw=y>16.98?mix(.105,.165,clamp((y-16.98)/.36,0.,1.)):mix(.185,.095,clamp((y-14.6)/2.3,0.,1.));if(ax<tw&&y<17.40){float sp=step(.62,fract((R.x*.9+y)*1.55));k=mix(Q,mix(Q*.45,vec3(.92),.25),sp*.55);k*=1.-.35*sst(.03,.0,abs(y-16.98));g2=.12;}k*=1.-.45*sst(tw+.05,tw,ax)*step(tw,ax)*step(y,17.4);}else{float op=.24*clamp((y-16.55)/1.1,0.,1.);if(ax<op)w=pt==0?0.:1.;if(pt==2&&ax<op)k=k0.rgb*.92;k*=1.-.12*sst(.02,.0,ax)*step(op,ax+.02);}
      if(y>17.12&&y<17.72&&abs(ax-.20-(17.72-y)*.42)<.022)k*=.72;}
     else if(ax<vw+lw&&y>14.4){k=B*1.10+.008;k*=1.-.50*sst(.035,.0,abs(ax-vw-lw))-.45*sst(.03,.0,abs(ax-vw));float nt=abs(y-16.62-(ax-vw-lw*.55)*.45);if(ax>vw+lw*.5)k*=1.-.6*sst(.035,.01,nt);}
     if(y<14.55){k*=1.-.5*sst(.028,.0,abs(R.x-.05-(y<12.4?(12.4-y)*.16:0.)));for(int i=0;i<2;i++)k=mix(k,B*.35+.02,sst(.075,.055,length(vec2(R.x+.10,y-14.32+float(i)*.86))));if(pt==3&&ax<(12.2-y)*.26)k=T;}
     if(R.x>.74&&R.x<1.16&&abs(y-16.05-(R.x-.95)*.12)<.055)k=mix(W,Q,.25);if(abs(ax-1.22)<.40&&abs(y-12.72-(ax-1.22)*.08)<.035)k*=.52;}}
   else if(ot<2.5){/* quarter-zip */float op=.21*clamp((y-17.05)/.95,0.,1.);if(fz>.5){if(ax<op)k=vec3(.90);else if(y>15.75&&y<17.10&&ax<.030)k=vec3(.55,.56,.58)*(.7+.3*step(.5,fract(y*22.)));else if(y>15.70&&ax<.105+op)k*=.84;if(y>15.63&&y<15.72&&ax<.10)k*=.7;if(R.x>.80&&R.x<1.12&&y>16.02&&y<16.24)k=Q;}if(y>17.62)k*=.90;if(y<11.80)k=B*.80*(.94+.06*step(.5,fract(R.x*9.+R.z*9.)));k*=1.-.25*sst(.03,.0,abs(y-16.95-.12*ax))*step(.7,ax);}
   else{float op=.17*clamp((y-16.75)/1.2,0.,1.);if(y>17.55)k=B*.82;if(fz>.5){if(ax<op){w=pt==0?0.:1.;k=k0.rgb*.92;}else if(y>16.05&&ax<.10+op){k*=.90;for(int i=0;i<2;i++)k=mix(k,vec3(.85),sst(.035,.022,length(vec2(R.x,y-16.25-float(i)*.38))));}if(R.x>.80&&R.x<1.10&&y>16.05&&y<16.24)k=Q;}}}
  if(w>.5){float fo=n3(vec3(ax*1.3+y*.45,y*.55,R.z*1.3)),f2=n3(R*vec3(3.1,1.7,3.1));k*=(pt==0&&y<12.||pt==3&&y<11.)?.92+.10*fo:.88+.14*fo+.08*f2;if(pt==0&&y<12.||pt==3)k*=1.+.12*sst(.10,.0,abs(ax-mix(2.24,1.55,sst(1.,10.5,y))))*step(.2,vRN.z);c=k;sk=0.;gl=g2;ao=mix(ao,1.,.6);cav=0.;if(uHQ>.5)bm=(pt==3||pt==0&&y<12.)?fo*.22:(fo*.8+f2*.30)*.34;}}}
vec3 n=normalize(vN);if(!gl_FrontFacing""")
r("{const co={H:6.15,big:1.03,skin:G3_SKIN[1],hair:[.32,.30,.29],hs:4,coach:1,","{const co={H:6.15,big:1.03,skin:G3_SKIN[1],hair:[.32,.30,.29],hs:4,coach:1,cs:0,ca:0,")
# slacks, not sweats
r("float ll=max(length(ld),.01),wr=mix(.92,1.12,smoothstep(2.,8.5,p0.y));p.xz+=","float ll=max(length(ld),.01),wr=mix(.92,1.12,smoothstep(2.,8.5,p0.y))*(k2.w>3.5?.84:1.);p.xz+=")
r("p.xz=mix(p.xz,lc+ld/ll*(mix(.92,1.12,smoothstep(2.,8.5,p0.y))+.12+.25*smoothstep(8.8,10.6,p0.y)),ub);","p.xz=mix(p.xz,lc+ld/ll*(k2.w>3.5?mix(.92,1.12,smoothstep(2.,8.5,p0.y))*.84+.10+.09*smoothstep(8.8,10.6,p0.y):mix(.92,1.12,smoothstep(2.,8.5,p0.y))+.12+.25*smoothstep(8.8,10.6,p0.y)),ub);")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok coach")
