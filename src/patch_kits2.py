# Uniforms closer to what schools really wear: shoulder stripes, V-necks, hem stripes, separate shorts art, stacked words, alternates. Colors, lettering style and trim only, no logos
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---- new words in the uniform code
r("/* \"all ; home ; away ; classic\" */","""/* "all ; home ; away ; classic ; alternate"
   ss shoulder stripes (1 cut to a point, 2 colored shoulders) sX sY their colors, vn V at the neck, hm stripes at the hem of the shorts (1 one, 2 two) hX hY their colors, sp side art for the shorts only,
   db two thin stripes for trim, st first word over the number and second under it, wc wo color and outline of the word only, o2 a second outline */""")
r("sb,nb:!!o.nb};}","""sb,nb:!!o.nb,ss:+o.ss||0,sX:C(o.sX,t.c2),sY:C(o.sY,wh),vn:+o.vn||0,hm:+o.hm||0,hX:C(o.hX,tr),hY:C(o.hY,t2),sp:o.sp===undefined?(+o.sd||0):+o.sp,db:+o.db>0,st:+o.st>0,wc:C(o.wc)||num,wo:o.wo===undefined?ol:C(o.wo),o2:C(o.o2)};}
const kHas=(t,w)=>w!=="x"||((KD[t.name]||"").split(";")[4]||"").trim().length>0,kAll=t=>["h","a","c","x"].filter(w=>kHas(t,w));""")
r('v==="1"?t.c1:v==="2"?t.c2:v==="w"?wh','v==="1"?o.r1||t.c1:v==="2"?o.r2||t.c2:v==="w"?wh')
r("...kParse(t,D[{h:1,a:2,c:3}[w]])}","...kParse(t,D[{h:1,a:2,c:3,x:4}[w]])}")
r("b:pick(c2w||lxn(t.c2)<.18?[\"cr\",\"cr\",gray]:[\"2\",\"2\",\"cr\"],3)}}[w];","b:pick(c2w||lxn(t.c2)<.18?[\"cr\",\"cr\",gray]:[\"2\",\"2\",\"cr\"],3)},x:{b:\"k\"}}[w];")
r('let w=UI.kit;if(!["h","a","c"].includes(w))w=home?"h":"a";','let w=UI.kit;if(!["h","a","c","x"].includes(w)||!kHas(u,w))w=home?"h":"a";')
# ---- one front, used by the game and the pictures
r("function hpJerseys(A,W){","""const kX=x=>512+x/8.4*1024,kY=y=>1024-(y-10.6)*138.4,kSY=y=>1024-(y-5.9)*170.7,kSX=x=>512+x/6.8*1024;
const KAR=[[18.2,2.02],[17.8,2.0],[17.5,1.98],[17.2,1.95],[16.9,1.91],[16.6,1.87],[16.3,1.83],[16,1.80],[15.7,1.77],[15.4,1.78],[15.1,1.95]];
/* stripes and color on the shoulders, front or back */
function kShoulder(c,K){if(!K.ss)return;const ex=y=>{for(let i=0;i<KAR.length-1;i++)if(y>=KAR[i+1][0]){const [a,b]=[KAR[i],KAR[i+1]],u=(a[0]-y)/(a[0]-b[0]);return a[1]+(b[1]-a[1])*clamp(u,0,1);}return 1.9;},band=(d0,d1,y1,col,y2)=>{c.fillStyle="#"+col;for(const q of[-1,1]){c.beginPath();for(let y=18.2;y>=y1;y-=.1)c.lineTo(kX(q*(ex(y)-d0)),kY(y));for(let y=y2;y<=18.2;y+=.1)c.lineTo(kX(q*(ex(y)-d1)),kY(y));c.closePath();c.fill();}};
 if(K.ss===1){band(.28,.46,16.05,K.sX,16.35);band(.46,.62,16.35,K.sY,16.62);band(.62,.67,16.62,lxn(K.base)>.5?K.trim:"111318",16.70);}
 else{c.fillStyle="#"+K.sX;for(const q of[-1,1]){c.beginPath();c.moveTo(kX(q*.4),kY(18.4));c.lineTo(kX(q*2.3),kY(18.4));c.lineTo(kX(q*2.3),kY(15.5));c.quadraticCurveTo(kX(q*1.45),kY(16.3),kX(q*.66),kY(16.95));c.closePath();c.fill();}}}
/* a V under the collar */
function kVee(c,K){if(!K.vn)return;const P=(w,y,col)=>{c.fillStyle="#"+col;c.beginPath();c.moveTo(kX(-w),kY(16.98));c.lineTo(kX(w),kY(16.98));c.lineTo(kX(w*.92),kY(16.62));c.lineTo(kX(0),kY(y));c.lineTo(kX(-w*.92),kY(16.62));c.closePath();c.fill();};P(.62,16.08,K.t2);P(.52,16.22,K.trim);if(K.vn===2)P(.34,16.42,K.base);}
/* the word on the chest, on its own sheet */
function kWord(K){const m=document.createElement("canvas");m.width=460;m.height=260;const q=m.getContext("2d"),wd=K.st&&K.word.includes(" ")?kSplit(K.word)[0]:K.word,two=!K.st&&K.word.length>13&&K.word.includes(" ")&&K.f!=="c",tx=(a,x,y,mx,px,ar)=>{if(K.o2&&K.wo){const W=document.createElement("canvas");W.width=460;W.height=260;const z=W.getContext("2d");kText(z,a,x,y,mx-10,px,K.f,K.o2,K.o2,ar);for(const [i,j] of[[-4,0],[4,0],[0,-4],[0,4],[-3,-3],[3,3],[3,-3],[-3,3]])q.drawImage(W,i,j);kText(q,a,x,y,mx-10,px,K.f,K.wc,K.wo,ar);}else kText(q,a,x,y,mx,px,K.f,K.wc,K.wo,ar);};
 if(two){const [a,b]=kSplit(K.word);tx(a,230,82,a.length<=6?250:350,74,K.ar===1?1:0);tx(b,230,166,390,b.length>8?80:96,0);}else{const sp="yp".includes(K.f);tx(wd,230,sp?140:K.ar===1?160:146,sp?410:400,sp?190:wd.length<6?170:124,K.ar);}return m;}
function kFront(c,K,wc,n){kShoulder(c,K);kVee(c,K);{const L=(K.st?kSplit(K.word)[0]:K.word).length,q=!K.st&&L>=7&&!"yp".includes(K.f)?256:226;c.drawImage(wc,512-180,(K.st?206:226)-(q-226)*.6,360,q);}ofMark(c,ofBrand(K.t),kX(-.98),kY(16.50),21,K.ss===2?K.num:cdst(K.trim,K.base)>.35?K.trim:K.num);
 if(n!==""&&n!==undefined){kText(c,n,512,K.st?560:566,340,K.st?200:n.length>1?250:262,K.n,K.num,K.ol,0);if(K.st&&K.word.includes(" "))kText(c,kSplit(K.word)[1],512,712,300,86,K.f,K.wc,K.wo,0);}}
/* one side of the shorts: stripes at the hem */
function kHem(c,K,dx){if(!K.hm)return;const R=(y0,y1,col)=>{c.fillStyle="#"+col;c.fillRect(dx,kSY(y1),1024,kSY(y0)-kSY(y1));};if(K.hm===1)R(6.95,7.42,K.hX);else{R(7.02,7.24,K.hX);R(7.40,7.62,K.hY);}}
function hpJerseys(A,W){""")
a=s.index(" const wc=A.gk.map(K=>{const m=document.createElement(\"canvas\");m.width=460;");b=s.index(" A.P.forEach((q,i)=>{const K=A.gk[q.team],n=String(jnum(q.p));cell(",a)
s=s[:a]+" const wc=A.gk.map(kWord),front=(K,ti,n)=>kFront(c,K,wc[ti],n);\n"+s[b:]
r("front(K,q.team,n);if(!K.nb)","front(K,q.team,n);c.save();c.translate(1024,0);kShoulder(c,K);c.restore();if(!K.nb)")
r("cell(t,5,()=>{kBody(c,2048,1024,K,K.sb);","cell(t,5,()=>{kBody(c,2048,1024,K,K.sb);kHem(c,K,0);kHem(c,K,1024);")
r("kPanel(c,cw*.25,0,cw*.25,ch,KS,true);","kPanel(c,cw*.25,0,cw*.25,ch,{...KS,sd:K.sp},true);")
r("kBody(c,1024,1024,K,K.base);c.drawImage(wc[t],512-174,226,348,226);ofMark(c,ofBrand(K.t),512+146,206,25,cdst(K.trim,K.base)>.35?K.trim:K.num);c.restore();","kBody(c,1024,1024,K,K.base);kFront(c,K,wc[t]);c.restore();")
# shorts art 23: a dark panel, two stripes and a flag at the bottom. 24: one wide panel with thin edges
r(" else if(sd===22){",""" else if(sd===23){F(B);R(.08,.92,0,1);F(A);R(.22,.40,0,1);F(C);R(.40,.56,0,1);const q=.15,Y=.665;if(C==="F6F6F2"&&K.t&&K.t.name==="Maryland"){for(let i=0;i<6;i++){F(i%2?"111318":"F2C500");R(.08+i*.07,.08+(i+1)*.07,Y,Y+q/2);F(i%2?"111318":"F2C500");R(.50+i*.07,.50+(i+1)*.07,Y+q/2,Y+q);}F("F6F6F2");R(.50,.92,Y,Y+q/2);R(.08,.50,Y+q/2,Y+q);F("C8102E");R(.50,.71,Y,Y+q/4);R(.71,.92,Y+q/4,Y+q/2);R(.08,.29,Y+q/2,Y+q*.75);R(.29,.50,Y+q*.75,Y+q);}}
 else if(sd===24){F(B);R(.10,.90,0,1);F(A);R(.17,.83,0,1);}
 else if(sd===22){""")
r("const KZ=[0,.34,.42,.52,.34,.50,.48,.52,.4,.4,.46,.4,.48,.52,.44,.54,.46,.46,.50,.50,.50,.46,.50];","const KZ=[0,.34,.42,.52,.34,.50,.48,.52,.4,.4,.46,.4,.48,.52,.44,.54,.46,.46,.50,.50,.50,.46,.50,.50,.44];")
r("return {j:[ti,K.sd?KZ[K.sd]||.4:0,K.sd?(KZ[K.sd]||.4)*.95:0],kx:[...x(K.trim),.17,...x(K.t2),.30,","return {j:[ti,K.sd?KZ[K.sd]||.4:0,K.sp?(KZ[K.sp]||.4)*.95:0],kx:[...x(K.trim),K.db?.115:.17,...x(K.db?K.trim:K.t2),K.db?-1:.30,")
r("c=mix(c,k19.rgb,sst(k19.w+.03,k19.w,e));","c=mix(c,k19.rgb,k19.w<0.?sst(.17,.19,e)*sst(.275,.255,e):sst(k19.w+.03,k19.w,e));")
# ---- the picture: jersey and shorts, laid flat, from the same art
a=s.index("function kitPic(t,w,W=132){");b=s.index("\n",a)
s=s[:a]+"""function kitPic(t,w,W=132){const K=kitOf(t,w),id="kp"+(kitPic.n=(kitPic.n||0)+1);kitFonts(()=>{const go=n=>{const cv=document.getElementById(id);if(!cv){if(n<8)setTimeout(()=>go(n+1),60);return;}const c=cv.getContext("2d"),U=cv.width/6.3,X=x=>cv.width/2+x*U,Y=y=>(18.35-y)*U,YS=y=>(18.35-12.35+(12.35-y)*.80)*U;c.clearRect(0,0,cv.width,cv.height);
 const NK=[[1.14,18.05],[1.10,17.6],[.86,17.2],[.5,16.93],[0,16.80]],AR=[[1.98,18.05],[1.98,17.5],[1.95,17.2],[1.87,16.6],[1.80,16],[1.77,15.5],[1.86,15.2],[2.08,15.0]],sm=(a,q,mv)=>a.forEach((p,i)=>{if(!i){mv?c.moveTo(X(p[0]*q),Y(p[1])):c.lineTo(X(p[0]*q),Y(p[1]));}else if(i<a.length-1)c.quadraticCurveTo(X(p[0]*q),Y(p[1]),X((p[0]+a[i+1][0])/2*q),Y((p[1]+a[i+1][1])/2));else c.lineTo(X(p[0]*q),Y(p[1]));}),jy=()=>{c.beginPath();sm(NK,-1,1);sm(NK.slice().reverse(),1);sm(AR,1);c.lineTo(X(2.0),Y(12.25));c.lineTo(X(-2.0),Y(12.25));sm(AR.slice().reverse(),-1);c.closePath();};
 const F=document.createElement("canvas");F.width=F.height=1024;const f=F.getContext("2d");kBody(f,1024,1024,K,K.base);kFront(f,K,kWord(K),"23");const pn=(k,sh)=>{const q=document.createElement("canvas");q.width=120;q.height=360;kPanel(q.getContext("2d"),0,0,120,360,k,sh);return q;},KS=K.sb===K.base?K:{...K,A:cdst(K.A,K.sb)<.2?K.base:K.A,B:cdst(K.B,K.sb)<.12?K.base:K.B};
 /* shorts */c.save();const sh=()=>{c.beginPath();c.moveTo(X(-1.98),YS(12.35));c.lineTo(X(1.98),YS(12.35));c.lineTo(X(2.92),YS(6.85));c.lineTo(X(.30),YS(6.65));c.lineTo(X(0),YS(9.6));c.lineTo(X(-.30),YS(6.65));c.lineTo(X(-2.92),YS(6.85));c.closePath();};sh();c.clip();c.fillStyle="#"+K.sb;c.fillRect(0,0,cv.width,cv.height);
 if(K.sp){const q=pn({...KS,sd:K.sp},true);for(const g of[-1,1])for(let y=0;y<60;y++){const u=y/60,o=1.98+.94*u,v=clamp(1-(12.35-5.6*u-5.9)/5.7,0,.98);c.save();if(g<0){c.translate(cv.width,0);c.scale(-1,1);}c.drawImage(q,0,v*354,60,6,X(o-.46),YS(12.35-5.6*u),.46*U,5.6*.8*U/60+1);c.restore();}}
 if(K.hm){const B=(y0,y1,v)=>{c.fillStyle="#"+v;c.fillRect(0,YS(y1),cv.width,YS(y0)-YS(y1));};if(K.hm===1)B(6.5,7.4,K.hX);else{B(6.95,7.2,K.hX);B(7.4,7.65,K.hY);}}else if(K.sb===K.base&&cdst(K.trim,K.sb)>.16){c.strokeStyle="#"+K.trim;c.lineWidth=U*.30;c.beginPath();c.moveTo(X(-3),YS(6.85));c.lineTo(X(-.3),YS(6.65));c.moveTo(X(.3),YS(6.65));c.lineTo(X(3),YS(6.85));c.stroke();}
 c.fillStyle="#"+(cdst(K.trim,K.sb)>.16?K.trim:K.base);c.fillRect(0,YS(12.35),cv.width,U*.30);ofMark(c,ofBrand(t),X(1.35),YS(7.95),U*.13,cdst(K.trim,K.sb)>.35?K.trim:K.num);c.strokeStyle="rgba(0,0,0,.16)";c.lineWidth=U*.03;c.beginPath();c.moveTo(X(0),YS(12));c.lineTo(X(0),YS(9.6));c.stroke();c.restore();c.lineWidth=1.5;c.strokeStyle="rgba(0,0,0,.35)";sh();c.stroke();
 /* jersey */c.save();jy();c.clip();c.drawImage(F,X(-4.2),Y(18),8.4*U,7.4*U);if(K.sd){const q=pn(K,false);for(const g of[-1,1]){c.save();if(g<0){c.translate(cv.width,0);c.scale(-1,1);}c.drawImage(q,0,0,60,360,X(1.62),Y(15.05),.44*U,2.85*U);c.restore();}}
 const rim=()=>{c.beginPath();sm(NK,-1,1);sm(NK.slice().reverse(),1);sm(AR,1,1);sm(AR,-1,1);};c.lineJoin="round";if(K.db){c.strokeStyle="#"+K.trim;c.lineWidth=U*.56;rim();c.stroke();c.strokeStyle="#"+K.base;c.lineWidth=U*.36;rim();c.stroke();c.strokeStyle="#"+K.trim;c.lineWidth=U*.22;rim();c.stroke();}else{c.strokeStyle="#"+K.t2;c.lineWidth=U*.60;rim();c.stroke();c.strokeStyle="#"+K.trim;c.lineWidth=U*.36;rim();c.stroke();}
 const G=c.createLinearGradient(X(-2),0,X(2),0);G.addColorStop(0,"rgba(0,0,0,.16)");G.addColorStop(.2,"rgba(0,0,0,0)");G.addColorStop(.8,"rgba(0,0,0,0)");G.addColorStop(1,"rgba(0,0,0,.16)");c.fillStyle=G;c.fillRect(0,0,cv.width,cv.height);c.restore();c.lineWidth=1.5;c.strokeStyle="rgba(0,0,0,.40)";jy();c.stroke();};setTimeout(()=>go(0),0);});return `<canvas id="${id}" width="${W*2}" height="${Math.round(W*3.32)}" style="width:${W}px;height:auto;max-width:100%;display:block;margin:0 auto" role="img" aria-label="${esc(t.name)} ${KNM[w]} uniform"></canvas>`;}"""+s[b:]
r('const KNM={h:"Home",a:"Away",c:"Classic"};','const KNM={h:"Home",a:"Away",c:"Classic",x:"Alternate"};')
r('grid-template-columns:repeat(3,1fr);gap:8px;margin:8px 0 14px">${["h","a","c"].map(','grid-template-columns:repeat(${kAll(t).length},1fr);gap:8px;margin:8px 0 14px">${kAll(t).map(')
r('grid-template-columns:repeat(3,1fr);gap:8px;margin:6px 0">${["h","a","c"].map(','grid-template-columns:repeat(${kAll(u).length},1fr);gap:8px;margin:6px 0">${kAll(u).map(')
r('if(UI.kit!=="c")UI.kit=null;','if(UI.kit!=="c"&&UI.kit!=="x")UI.kit=null;')
# ---- the schools
KD=open("kits_major.txt").read()
s=s.replace("K.sd===5||K.sd===7||K.sd===6?.0:.30","K.hm||K.sp===5||K.sp===7||K.sp===6?.0:.30");import json
D={}
for ln in KD.splitlines():
    ln=ln.strip()
    if not ln or ln.startswith("#"):continue
    k,v=ln.split("=",1);k=k.strip();v=v.strip();assert v.count(";")<=4,(k,v);assert k not in D,k;D[k]=v
i=s.index("function lxn(h){return lum(h);}")
s=s[:i]+"Object.assign(KD,"+json.dumps(D,ensure_ascii=False,separators=(",",":"))+");\n"+s[i:]
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok kits2",len(D))
