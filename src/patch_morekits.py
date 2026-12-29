# Five more uniforms for every school: a throwback, a white out, a blackout, a color out in the school's brightest color, and a pink one
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("/* which: \"h\" home, \"a\" away, \"c\" classic */\nfunction kitOf(t,w){","""/* ---- special uniforms. r throwback, w white out, b blackout, o the color out, p pink. Hand-made ones go here, everybody else gets one built from the school's own colors and lettering */
const KTX={
"Maryland":{on:"Gold Rush",o:"b:2 nc:1 ol:k sd:0 sp:23 A:1 B:k C:w tr:k t2:1 ss:1 sX:1 sY:k wd:MARYLAND",r:"b:1 nc:2 ol:w sd:3 A:2 B:w tr:2 t2:w hm:2 hX:2 hY:w wd:MARYLAND",b:"nc:2 ol:0"},
"Duke":{r:"b:w nc:1 sd:3 A:1 B:w tr:1 nb:1 hm:2 hX:1 hY:1 wd:DUKE"},
"North Carolina":{on:"Carolina Blue Out",r:"b:w nc:1 nb:1 tr:1 hm:1 hX:1 sd:1 A:1 wd:CAROLINA"},
"NC State":{r:"b:1 nc:w ol:k wd:N.C._STATE tr:w hm:2 hX:w hY:k sd:1 A:w"},
"Kentucky":{r:"b:w nc:1 nb:1 tr:1 hm:2 hX:1 hY:1 wd:KENTUCKY sd:3 A:1 B:w"},
"Kansas":{o:"b:1 nc:w wd:JAYHAWKS",on:"Blue Out",r:"b:w nc:1 wd:JAYHAWKS sd:3 A:1 B:2 tr:1 t2:2 hm:2 hX:1 hY:2"},
"Indiana":{on:"Crimson Out",r:"b:w nc:1 wd:HOOSIERS sd:3 A:1 B:w tr:1 nb:1 hm:2 hX:1 hY:1"},
"Michigan":{on:"Maize Out",r:"b:1 nc:2 tr:2 db:1 hm:2 hX:2 hY:2 wd:MICHIGAN"},
"Michigan State":{r:"b:1 nc:w st:1 ar:0 wd:MICHIGAN_STATE sd:3 A:w B:1 tr:w hm:2 hX:w hY:w"},
"Ohio State":{on:"Scarlet Out",r:"b:w nc:1 wd:OHIO_STATE sd:1 A:1 nb:1 tr:1 hm:2 hX:1 hY:g"},
"UCLA":{r:"b:w nc:1 wd:UCLA ss:1 sX:1 sY:2 nb:1 tr:1 hm:1 hX:1"},
"Georgetown":{r:"b:A9ADB0 nc:1 wd:GEORGETOWN sd:3 A:1 B:w tr:1 hm:2 hX:1 hY:w",o:"b:A9ADB0 nc:1 ol:w",on:"Gray Out"},
"Villanova":{r:"b:w nc:1 wd:VILLANOVA sd:3 A:1 B:7FB2E5 tr:1 hm:2 hX:1 hY:7FB2E5",o:"b:7FB2E5 nc:1 ol:w A:1 B:w tr:1",on:"Light Blue Out"},
"St. John's":{r:"b:1 nc:w sd:3 A:w B:1 tr:w nb:1 hm:2 hX:w hY:w"},
"Syracuse":{r:"b:1 nc:w ol:2 wd:SYRACUSE sd:3 A:2 B:w tr:2 t2:w hm:2 hX:2 hY:w"},
"UConn":{on:"Blue Out",r:"b:1 nc:w ol:E4002B f:y ar:2 wd:Huskies sd:1 A:E4002B tr:E4002B t2:w"},
"Louisville":{r:"b:1 nc:w wd:LOUISVILLE sd:3 A:w B:k tr:w hm:2 hX:w hY:k"},
"Arkansas":{r:"b:1 nc:w wd:ARKANSAS sd:2 A:w B:k tr:w nb:1 hm:1 hX:w"},
"Florida":{r:"b:1 nc:w ol:2 wd:FLORIDA tr:2 t2:w hm:2 hX:2 hY:w"},
"Vanderbilt":{on:"Gold Out"},"Butler":{on:"Blue Out"},"UNLV":{r:"b:1 nc:w ol:k wd:REBELS sd:3 A:w B:k tr:w hm:2 hX:w hY:k"},
"Houston":{r:"b:w nc:1 wd:HOUSTON sd:3 A:1 B:w tr:1 hm:2 hX:1 hY:1"},
"Arizona":{r:"b:w nc:2 ol:1 wd:ARIZONA sd:13 A:1 B:2 tr:1 t2:2"},
"Purdue":{r:"b:k nc:1 wd:PURDUE sd:3 A:1 B:w tr:1 hm:2 hX:1 hY:w"},
"Iowa":{r:"b:w nc:k ol:1 wd:IOWA sd:3 A:k B:1 tr:k t2:1 hm:2 hX:k hY:1"},
"Illinois":{r:"b:w nc:1 ol:2 wd:ILLINOIS sd:3 A:1 B:2 tr:1 t2:2 hm:2 hX:1 hY:2"},
"Tennessee":{r:"b:w nc:1 wd:TENNESSEE sd:3 A:1 B:w tr:1 hm:2 hX:1 hY:1"},
"Memphis":{r:"b:w nc:1 st:1 ar:0 wd:MEMPHIS_STATE sd:3 A:1 B:g tr:1 hm:2 hX:1 hY:g"},
"Marquette":{r:"b:w nc:1 ol:2 wd:MARQUETTE sd:3 A:1 B:2 tr:1 hm:2 hX:1 hY:2"},
"Creighton":{o:"b:9CC7EA nc:1 ol:w A:1 B:w tr:1",on:"Powder Blue Out",r:"b:w nc:1 wd:OMAHA sd:3 A:1 B:9CC7EA tr:1 hm:2 hX:1 hY:9CC7EA"},
"Alabama":{on:"Crimson Out"},"Oklahoma":{on:"Crimson Out"},"Harvard":{on:"Crimson Out"},"Washington State":{on:"Crimson Out"},"Texas":{on:"Burnt Orange Out"},"West Virginia":{on:"Gold Rush"},"Providence":{o:"b:A7ADB0 nc:k ol:w A:k B:w tr:k",on:"Gray Out"}};
const kMul=(h,f)=>g3Hex(h).map(x=>Math.round(clamp(f>1?x+(1-x)*(f-1):x*f,0,1)*255).toString(16).padStart(2,"0")).join("").toUpperCase();
function kHsv(h){const [r,g,b]=g3Hex(h),M=Math.max(r,g,b),m=Math.min(r,g,b),d=M-m;let q=d?M===r?((g-b)/d)%6:M===g?(b-r)/d+2:(r-g)/d+4:0;q*=60;return [q<0?q+360:q,M?d/M:0,M];}
/* what you'd call a color if you were telling people what to wear */
function kHue(h){const [q,a,v]=kHsv(h);if(v<.17)return "Black";if(a<.14)return v>.85?"White":"Gray";if(q>=195&&q<255)return v<.46?"Navy":a<.52&&v>.7?"Light Blue":"Blue";if(q<9||q>=330)return v<.595?"Maroon":"Red";if(q<35)return v<.5?"Brown":a<.6&&q>28?"Gold":"Orange";if(q<66)return v<.45?"Brown":"Gold";if(q<172)return "Green";if(q<195)return "Teal";return "Purple";}
/* the color out: whichever school color is loudest */
function kOutC(t){const v=h=>{const [,a,m]=kHsv(h);return a>.26&&m>.46;},D=kParse(t,(KD[t.name]||"").split(";")[0]),c1=D.r1||t.c1,c2=D.r2||t.c2,a=v(c1),b=v(c2);if(a&&b)return yl(c2)-yl(c1)>.10?c2:c1;if(b)return c2;if(!a&&kHsv(c1)[2]<.17)return kHsv(c2)[2]<.17||lxn(c2)>.86?"8A9096":c2;return lxn(c1)>.86?c2:c1;}
/* one word fits across the chest in script, or it goes in block letters */
function kNew(t,w,G,d0){const X=KTX[t.name]||{},own=!!KD[t.name],S0=own?kParse(t,d0):G,st={wd:"S",ar:0},h=hstr(t.name+"rk");["f","n","ar","sd","sp","wd","st","r1","r2"].forEach(k=>{if(S0[k]!==undefined)st[k]=S0[k];});let o;
 const c1=S0.r1||t.c1;
 const vv=h=>{const [,a,m]=kHsv(h);return a>.26&&m>.46;},c2=S0.r2||t.c2,/* lettering that can be read on a light jersey */ik=S0.nc||(yl(c1)<.62?"1":yl(c2)<.62&&lxn(c2)<.7?"2":"k");
 if(w==="w")o={...st,nc:ik,b:"FFFFFF",A:"D6DBE1",B:"F3F4F5",C:"E4E8EC",tr:"D6DBE1",t2:"F3F4F5",ol:"0"};
 else if(w==="b"){const dk=/\\bb:k\\b/.test((KD[t.name]||"").split(";")[4]||""),br=c=>yl(c)>.30&&vv(c),n=dk?"w":br(c1)?"1":br(c2)?"2":"w";o={...st,b:"0A0B0E",A:"2B3038",B:"14171C",C:"23272E",tr:"2B3038",t2:"14171C",nc:n,ol:n==="w"&&cdst(c1,"0A0B0E")>.3?"1":"0"};}
 else if(w==="p")o={...st,b:"F5A8C5",A:"F6F6F2",B:"E67FA8",C:"F6F6F2",tr:"F6F6F2",t2:"E67FA8",ol:"w",nc:yl(c1)<.30&&!/Red|Maroon|Orange/.test(kHue(c1))&&kHue(c1)!=="Black"?"1":"k"};
 else if(w==="o"){const b=kOutC(t),lt=yl(b)>.5,two=cdst(b,c1)>.2;o=two?{...st,b,A:"1",B:lt?"w":"k",tr:"1",ol:"0"}:{...st,b,A:kMul(b,lt?.78:.72),B:kMul(b,lt?.9:1.16),C:kMul(b,.86),tr:lt?"k":"w",t2:kMul(b,.78),ol:"0",nc:lt?"k":"w",wd:"N"};}
 else{/* throwback: four eras, never the same look as the classic */const cl=kitOf(t,"c"),lt=lxn(cl.base)>.6,nk=(NICKS[t.name]||t.name),n1=nk.length>12&&nk.includes(" ")?nk.split(" ").pop():nk,sc=n1.length<=10&&n1.length>3,ti=q=>q.replace(/\\w\\S*/g,z=>z[0].toUpperCase()+z.slice(1).toLowerCase()).replace(/ /g,"_"),c2w=lxn(t.c2)>.86,ac=c2w?"w":"2";let e=h%4;if(e===1&&(cl.f==="y"||!sc))e=2;if(e===3&&cl.pt)e=0;
  const D=lt?{b:"1",tr:ac,hX:ac,hY:"w"}:{b:h&64?"w":"cr",tr:"1",hX:"1",hY:c2w?"1":"2"},ln=lt?{A:ac,B:c2w?"1":"w"}:{A:"1",B:c2w?"w":"2"};
  o={f:"b",n:"b",ar:1,ol:"0",sd:0,wd:"S",...(S0.r1?{r1:S0.r1}:{}),...(S0.r2?{r2:S0.r2}:{}),...D,...ln,...[{sd:3,hm:2},{f:"y",ar:2,wd:ti(n1),sd:1,hm:2},{f:["r","q","m"][h>>>4&1?0:h%3],n:"b",ar:0,sd:[13,18,25,19][(h>>>5)%4],wd:"S"},{pt:"pin",pA:lt?ac:"1",sd:0,nb:1,wd:"N"}][e]};if(!lt)o.nc=ik;else if(lxn(t.c1)>.55)o.nc=lxn(t.c2)<.3?"2":"k";}
 if(w==="o"&&o.wd==="N")delete o.st;
 if(X[w]){if(w==="r")o={f:"b",n:"b",ar:1,ol:"0",sd:0,wd:"S",...(S0.r1?{r1:S0.r1}:{}),...(S0.r2?{r2:S0.r2}:{})};Object.assign(o,kParse(t,X[w]));if(w==="o"&&!/A:/.test(X[w])){const b=kOutC(t);o.A=kMul(b,.76);}}
 return o;}
/* what each one is called */
const KNM={h:"Home",a:"Away",c:"Classic",r:"Throwback",x:"Alternate",o:"Color Out",w:"White Out",b:"Blackout",p:"Pink Out"},kNm=(t,w)=>w==="o"?(KTX[t.name]||{}).on||kHue(kOutC(t))+" Out":KNM[w],kNl=(t,w)=>"hacx".includes(w)?KNM[w].toLowerCase():kNm(t,w);
/* which: "h" home, "a" away, "c" classic, "x" alternate, and the special ones */
function kitOf(t,w){""")
r('const o={...G,wd:"S",...(own&&w!=="h"&&!/wd:/.test(D[0])?{}:{}),','const o="rwbop".includes(w)?kNew(t,w,G,D[0]):{...G,wd:"S",...(own&&w!=="h"&&!/wd:/.test(D[0])?{}:{}),')
r('kAll=t=>["h","a","c","x"].filter(w=>kHas(t,w));','kAll=t=>["h","a","c","r","x","o","w","b","p"].filter(w=>kHas(t,w));')
i=s.index("function kitPair(u,o,home){");j=s.index("\n",i)
s=s[:i]+"""function kitPair(u,o,home,g){const ok=(t,w)=>!!w&&!!KNM[w]&&kHas(t,w),far=(a,b)=>Math.abs(lxn(a.base)-lxn(b.base))>.33&&cdst(a.base,b.base)>.4,th=g?thOf(g):null,hk=th&&th.kit;let w=UI.kit;
 /* on a theme night the home team dresses for it, and the visitors wear whatever stands out against that */
 if(!ok(u,w)){w=home?hk||"h":"a";if(!home&&hk&&!ok(o,UI.kit2)){const H=kitOf(o,hk);w=["a","h","c"].find(v=>far(kitOf(u,v),H))||["a","h","c"].sort((x,y)=>cdst(kitOf(u,y).base,H.base)-cdst(kitOf(u,x).base,H.base))[0];}}
 const K0=kitOf(u,w);if(ok(o,UI.kit2))return [K0,kitOf(o,UI.kit2)];const opts=(!home&&hk?[hk]:[]).concat(lxn(K0.base)>.6?["a","c","h"]:["h","a","c"]).map(v=>kitOf(o,v)),k1=opts.find(k=>far(k,K0))||opts.sort((x,y)=>cdst(y.base,K0.base)-cdst(x.base,K0.base))[0];return [K0,k1];}"""+s[j:]
r("return kitPair(A.u,A.o,A.home);","return kitPair(A.u,A.o,A.home,A.g);")
r('const KNM={h:"Home",a:"Away",c:"Classic",x:"Alternate"};\n',"")
r('if(UI.kit!=="c"&&UI.kit!=="x")UI.kit=null;UI.kit2=null;UI.kitT="kit";}\n const K=kitPair(u,o,hm),','if(UI.kit!=="c"&&UI.kit!=="x"||hm&&thOf(g))UI.kit=null;UI.kit2=null;UI.kitT="kit";}\n const K=kitPair(u,o,hm,g),')
r('${KNM[K[i].w].toLowerCase()}','${esc(kNl(t,K[i].w))}')
r('aria-label="${esc(t.name)} ${KNM[w]}" aria-pressed="${w===w0}">${kitPic(t,w,96)}<span>${KNM[w]}</span>','aria-label="${esc(t.name)} ${esc(kNm(t,w))}" aria-pressed="${w===w0}">${kitPic(t,w,80)}<span>${esc(kNm(t,w))}</span>')
r('<div class="ktcs" style="grid-template-columns:repeat(${kAll(t).length+tb},1fr)">','<div class="ktcs">')
r(".ktcs{display:grid;gap:8px;",".ktcs{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;")
r(".ktc.on{background:rgba(255,255,255,.2)}","@media(max-width:560px){.ktcs{grid-template-columns:repeat(4,1fr);padding:7px}.ktc{font-size:.76rem}}.ktc span{line-height:1.15;text-align:center}\n.ktc.on{background:rgba(255,255,255,.2)}")
r('<div style="display:grid;grid-template-columns:repeat(${kAll(t).length},1fr);gap:8px;margin:8px 0 14px">','<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(${W?64:100}px,1fr));gap:10px 8px;margin:8px 0 14px">')
r('<div class="sm muted">${KNM[w]}</div></div>`','<div class="sm muted">${esc(kNm(t,w))}</div></div>`')
open("index_fo.html","w").write(s)
