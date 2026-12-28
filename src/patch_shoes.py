# Shoe companies and shoes. Five invented companies with their own marks and models. Schools that share a real outfitter share a company here. No real names, logos or shoe designs
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("/* Our own designs in school colors, with open-licensed lettering. No logos or maker marks.","/* Our own designs in school colors, with open-licensed lettering. The makers' marks are invented too, see the shoe companies below.")
JS=r'''/* ============ shoe companies and shoes ============ */
/* All invented: names, marks and shoes. Only the grouping follows real life, so schools with the same outfitter share a company here.
   0 is the default, the lists hold everybody else */
const OFB=[{n:"Lowmoon",d:"Clean shapes and big color. The biggest company in the college game."},{n:"Rookline",d:"Basketball only. Leather, high collars and a castle on the side."},{n:"Moraine",d:"Layered like rock and cut low and light."},{n:"Kilnworks",d:"Built like a brick house. Tough, heavy grip."},{n:"Lamplight",d:"The small shop. Only a few schools wear it."}];
const OFT=(()=>{const o={},p=(i,x)=>x.split("|").forEach(n=>o[n]=i);
 p(1,"North Carolina|Michigan|UCLA|Florida|Oklahoma|Houston|Marquette|Georgetown|Howard|San Diego State|Cincinnati|California");
 p(2,"Tennessee|Louisville|St. John's|Penn State|Kansas|Indiana|Miami|Mississippi State|NC State|Nebraska|Texas A&M|Texas Tech|Washington|Arizona State|Rutgers|Grambling State|Arkansas State|Central Michigan|East Carolina|Eastern Michigan|Florida Atlantic|FIU|Georgia Southern|Louisiana|ULM|Louisiana Tech|UMass|Miami (OH)|Nevada|Northern Illinois|Ohio|Rice|South Alabama|South Florida|Southern Miss|Texas State|Troy|Tulsa|UTSA|Western Michigan|Wyoming|Delaware");
 p(3,"Maryland|Wisconsin|Notre Dame|Georgia Tech|Northwestern|Utah|Colorado State|Navy|Hawaii|Seton Hall|Saint Mary's|Wichita State|Davidson|Fordham|Belmont|Bradley|Indiana State|Southern Illinois|Coastal Carolina|Georgia State|Kent State|New Mexico State|Old Dominion|Sam Houston|San Jose State|UAB|Abilene Christian|Austin Peay|Campbell|The Citadel|Colgate|Elon|Gardner-Webb|Hampton|Houston Christian|Jackson State|Lamar|Lehigh|LIU|McNeese|Mercer|Merrimack|Monmouth|Montana State|Morehead State|Morgan State|Northern Colorado|Robert Morris|South Dakota State|Southeastern Louisiana|Southeast Missouri|Southern|Stephen F. Austin|Tennessee State|East Texas A&M|Texas Southern|UT Martin|Towson|VMI|William & Mary|Yale|American|Boston University|CSU Bakersfield|Cal State Northridge|Charleston|Fairleigh Dickinson|Lipscomb|Loyola Maryland|Manhattan|Mount St. Mary's|New Orleans|Northeastern|North Florida|Purdue Fort Wayne|Queens|Siena|UC San Diego|UMass Lowell|UMBC|UNC Greensboro|UNC Wilmington|UT Arlington|UT Rio Grande Valley");
 p(4,"Boston College|Bryant|Maine");return o;})();
function ofBrand(t){const k=S&&S.kx&&S.kx.o&&t&&S.kx.o[t.id];return k===undefined||k===null||k===false?(t&&OFT[t.name]||0):k;}
/* the marks, drawn in a box from -1 to 1 */
function ofMark(c,b,x,y,z,col,up){c.save();c.translate(x,y);c.scale(z,up?-z:z);c.fillStyle=c.strokeStyle="#"+col;const P=a=>{c.beginPath();a.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();c.fill();};
 if(b===0){c.rotate(-.42);c.beginPath();c.arc(0,-.02,.98,0,Math.PI);c.closePath();c.fill();c.beginPath();c.arc(0,-.52,.33,0,7);c.fill();}
 else if(b===1)P([[-.74,-1],[-.38,-1],[-.38,-.66],[-.18,-.66],[-.18,-1],[.18,-1],[.18,-.66],[.38,-.66],[.38,-1],[.74,-1],[.74,-.34],[.42,-.12],[.52,.52],[.82,.60],[.82,1],[-.82,1],[-.82,.60],[-.52,.52],[-.42,-.12],[-.74,-.34]]);
 else if(b===2){const ring=(q,w,ox,oy)=>{for(let i=0;i<=40;i++){const a=(w>0?i:40-i)/40*Math.PI*2,R=q*(1+.10*Math.sin(a*3+1)+.09*Math.cos(a*2));c[i?"lineTo":"moveTo"](ox+Math.cos(a)*R,oy+Math.sin(a)*R*.86);}c.closePath();};c.beginPath();ring(1,1,0,0);ring(.68,-1,.03,.05);ring(.38,1,.12,.12);c.fill();}
 else if(b===3){c.fillRect(-.48,-.72,.96,.62);c.fillRect(-1,.08,.92,.62);c.fillRect(.08,.08,.92,.62);}
 else{c.lineWidth=.17;c.beginPath();c.arc(0,-.72,.24,0,7);c.stroke();P([[-.50,-.30],[-.28,-.54],[.28,-.54],[.50,-.30]]);P([[-.62,.78],[.62,.78],[.62,1],[-.62,1]]);c.lineWidth=.18;c.beginPath();c.moveTo(-.44,-.18);c.lineTo(-.54,.70);c.moveTo(.44,-.18);c.lineTo(.54,.70);c.stroke();P([[0,-.16],[.24,.28],[0,.62],[-.24,.28]]);}
 c.restore();}
/* the shoes. b company, h 1 low 0 mid -1 high, so sole, f the upper */
const KSM=[
 {b:0,n:"Tidal",h:1,so:3,f:k=>{for(let i=0;i<7;i++)k.L([[-.9,.62+i*.17],[-.2,.52+i*.155],[.6,.60+i*.115],[1.4,.44+i*.075],[2.8,.36+i*.05]],k.a,.042-.003*i,.95-.10*i);k.B([[-.95,.4],[-.45,.4],[-.36,.8],[-.5,1.25],[-.95,1.3]],k.a);k.m(-.60,.86,.17,k.k2);}},
 {b:0,n:"Eclipse",h:0,so:0,f:k=>{k.toe();k.heel();k.eye();k.B([[-.30,.44],[-.22,.86],[.12,1.12],[.50,1.05],[.78,.78],[.92,.46],[.30,.36]],k.a);k.st([[-.24,.50],[-.15,.84],[.13,1.05],[.47,.98],[.71,.75],[.83,.48]]);k.m(.30,.74,.21,k.k);}},
 {b:0,n:"Gravity",h:-1,so:1,f:k=>{k.toe();k.P([[-.95,1.02],[.62,1.20],[.52,1.48],[-.95,1.36]],k.a);k.st([[-.9,1.07],[.58,1.24]]);k.B([[-.95,.4],[-.34,.4],[-.10,.75],[-.34,1.0],[-.95,.98]],k.a);k.eye();k.m(-.02,1.24,.13,k.k);k.m(.62,.60,.12,k.a);}},
 {b:1,n:"Castle",h:-1,so:0,f:k=>{const T=[];for(let i=0;i<6;i++){const y=.30+i*.075,z=1.60-.03*i;T.push([z+(i%2?.12:0),y],[z+(i%2?.12:0),y+.075]);}k.P([[2.9,.2],...T,[1.62,.85],[2.9,.7]],k.a);k.P([[-.95,.4],[-.30,.4],[-.30,.62],[-.16,.62],[-.16,.84],[-.30,.84],[-.30,1.06],[-.42,1.12],[-.95,1.12]],k.a);k.eye(1);k.P([[-.95,1.34],[.50,1.38],[.42,1.8],[-.95,1.8]],k.a);k.st([[-.9,1.30],[.44,1.34]]);k.m(-.10,1.12,.19,k.k);}},
 {b:1,n:"Gambit",h:0,so:4,f:k=>{k.eye();k.toe();for(let i=0;i<5;i++)for(let j=0;j<5;j++)if((i+j)%2===0)k.P([[-.92+i*.20,.40+j*.17],[-.72+i*.20,.40+j*.17],[-.72+i*.20,.57+j*.17],[-.92+i*.20,.57+j*.17]],k.a);k.L([[.09,.36],[.09,1.26],[-.9,1.27]],k.a,.03);k.m(.48,.74,.20,k.k);}},
 {b:1,n:"Blitz",h:1,so:5,f:k=>{const a=[[-.95,1.8],[-.95,.3],[1.36,.3]];for(let i=0;i<7;i++){const z=1.36-i*.24,y=.42+i*.17;a.push([z,y],[z-.24,y]);}k.P(a,k.a);k.B([[2.02,.1],[2.0,.36],[2.24,.45],[2.95,.54],[2.95,.1]],k.a);k.m(-.02,.74,.20,k.k2);}},
 {b:2,n:"Contour",h:1,so:2,f:k=>{for(let i=0;i<6;i++){const q=.16+i*.17,a=[];for(let j=0;j<=26;j++){const t=j/26*Math.PI*2,R=q*(1+.12*Math.sin(t*3+i*.35)+.09*Math.cos(t*2+i*.2));a.push([.12+Math.cos(t)*R*1.55,.80+Math.sin(t)*R*.82]);}k.L(a,k.a,.030,.95-.09*i);}k.B([[1.98,.2],[1.97,.36],[2.2,.45],[2.9,.54],[2.9,.2]],k.a);k.m(.12,.80,.145,k.k);}},
 {b:2,n:"Ridge",h:0,so:2,f:k=>{k.eye();k.P([[-.95,.3],[-.95,1.22],[-.62,1.34],[-.34,1.02],[-.10,1.12],[.28,.72],[.52,.82],[.98,.48],[1.30,.54],[1.9,.3]],k.a);k.P([[-.95,.3],[-.95,.86],[-.60,.98],[-.30,.70],[-.02,.78],[.42,.48],[.72,.52],[1.2,.3]],k.mix(k.a,k.u,.45));k.m(-.42,.64,.17,k.k2);}},
 {b:2,n:"Bedrock",h:-1,so:2,f:k=>{k.toe();k.eye();const w=(y,q,o)=>{const a=[];for(let i=0;i<=8;i++)a.push([-1+i*.19,y+.035*Math.sin(i*1.3+o)]);for(let i=8;i>=0;i--)a.push([-1+i*.19,y+q+.045*Math.sin(i*1.1+o+1)]);return a;};k.P(w(.98,.27,0).map(([z,y])=>[z,y+Math.max(0,z)*.12]),k.a);k.P(w(1.33,.10,2).map(([z,y])=>[z,y+Math.max(0,z)*.12]),k.mix(k.a,k.u,.45));k.B([[-.95,.3],[-.30,.3],[-.22,.62],[-.42,.90],[-.95,.90]],k.a);k.m(.34,.70,.19,k.k);}},
 {b:3,n:"Ember",h:1,so:5,f:k=>{k.gr(-.8,1.5,k.a,k.u);let s=9;const R1=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<70;i++){const z=-.8+Math.pow(R1(),.7)*2.6,y=.36+R1()*1.2,q=.018+.030*R1();k.P([[z,y+q*1.7],[z+q,y],[z,y-q*1.2],[z-q,y]],i%3?k.u:k.k2);}k.B([[2.0,.2],[1.98,.36],[2.2,.45],[2.9,.54],[2.9,.2]],k.a);k.m(-.05,.80,.20,k.k2);}},
 {b:3,n:"Mason",h:0,so:4,f:k=>{k.eye();k.toe();for(let j=0;j<6;j++)for(let i=0;i<6;i++){const z=-.98+i*.28+(j%2?.14:0),y=.42+j*.145;if(z+.24<1.02-j*.16)k.P([[z,y],[z+.245,y],[z+.245,y+.110],[z,y+.110]],k.a);}k.m(.92,.60,.17,k.k);}},
 {b:3,n:"Stack",h:-1,so:1,f:k=>{k.toe();k.P([[-.95,.3],[.10,.3],[.10,.62],[-.10,.62],[-.10,.94],[-.30,.94],[-.30,1.26],[-.95,1.26]],k.a);k.eye(1);k.P([[-.95,1.42],[.45,1.46],[.45,1.8],[-.95,1.8]],k.a);k.m(.42,.80,.20,k.k);}},
 {b:4,n:"Wick",h:1,so:3,f:k=>{for(let i=0;i<9;i++){const a=.02+i*.165,q=1.1+(i%2)*.55;k.L([[-.52+Math.cos(a)*.40,.46+Math.sin(a)*.34],[-.52+Math.cos(a)*q*1.5,.46+Math.sin(a)*q*.8]],k.a,.036,.9);}k.B([[-.95,.3],[-.28,.3],[-.24,.62],[-.42,.86],[-.95,.86]],k.a);k.m(-.55,.62,.17,k.k2);}},
 {b:4,n:"Beacon",h:0,so:0,f:k=>{k.toe();k.eye();k.P([[-.60,.66],[1.55,.30],[1.55,.86],[.95,1.10]],k.a);k.B([[-.95,.3],[-.42,.3],[-.38,.9],[-.95,1.0]],k.a);k.m(-.62,1.20,.16,k.k);}}];
const KSH={"1":"Low","0":"Mid","-1":"High"};
/* one shoe from the side, heel on the left. The canvas covers -0.85 to 2.75 long and 0 to 1.75 high */
function ksPaint(c,W,H,m,C){const M=KSM[m]||KSM[0],X=z=>(z+.85)/3.6*W,Y=y=>H-y/1.75*H,U=W/3.6,rg=h=>[0,2,4].map(i=>parseInt(h.slice(i,i+2),16)),hx=a=>a.map(v=>Math.round(clamp(v,0,255)).toString(16).padStart(2,"0")).join(""),
 k={...C,mix:(a,b,t)=>{const x=rg(a),y=rg(b);return hx(x.map((v,i)=>v+(y[i]-v)*t));}};
 const far=(v,on)=>cdst(v,on)>.30?v:lxn(on)>.5?"17181C":"F4F4F1";k.k2=far(C.k,C.a);
 const sm=(a,cl)=>{c.beginPath();const n=a.length,md=(p,q)=>[(p[0]+q[0])/2,(p[1]+q[1])/2];if(cl){const s0=md(a[n-1],a[0]);c.moveTo(X(s0[0]),Y(s0[1]));for(let i=0;i<n;i++){const e=md(a[i],a[(i+1)%n]);c.quadraticCurveTo(X(a[i][0]),Y(a[i][1]),X(e[0]),Y(e[1]));}c.closePath();}else{c.moveTo(X(a[0][0]),Y(a[0][1]));for(let i=1;i<n-1;i++){const e=i<n-2?md(a[i],a[i+1]):a[n-1];c.quadraticCurveTo(X(a[i][0]),Y(a[i][1]),X(e[0]),Y(e[1]));}if(n===2)c.lineTo(X(a[1][0]),Y(a[1][1]));}};
 const edge=()=>{c.strokeStyle="rgba(0,0,0,.20)";c.lineWidth=U*.014;c.stroke();};
 k.P=(a,v)=>{c.beginPath();a.forEach((q,i)=>i?c.lineTo(X(q[0]),Y(q[1])):c.moveTo(X(q[0]),Y(q[1])));c.closePath();c.fillStyle="#"+v;c.fill();if(a.length>4)edge();};
 k.B=(a,v)=>{sm(a,1);c.fillStyle="#"+v;c.fill();edge();};
 k.L=(a,v,w,al)=>{sm(a);c.strokeStyle="#"+v;c.globalAlpha=al||1;c.lineWidth=U*w;c.lineCap="round";c.lineJoin="round";c.stroke();c.globalAlpha=1;};
 k.st=a=>{sm(a);c.strokeStyle="rgba(0,0,0,.28)";c.lineWidth=U*.012;c.setLineDash([U*.045,U*.03]);c.stroke();c.setLineDash([]);};
 k.gr=(a,b,v,w)=>{const g=c.createLinearGradient(X(a),0,X(b),0);g.addColorStop(0,"#"+v);g.addColorStop(1,"#"+w);c.fillStyle=g;c.fillRect(0,0,W,H);};
 k.m=(z,y,q,v)=>ofMark(c,M.b,X(z),Y(y),U*q,v);
 k.toe=()=>{k.B([[1.92,.1],[1.94,.34],[2.12,.44],[2.4,.46],[2.95,.56],[2.95,.1]],k.a);k.st([[2.0,.28],[2.04,.36],[2.2,.40],[2.5,.40]]);};
 k.heel=()=>{k.B([[-1,.2],[-.34,.2],[-.32,.70],[-.46,1.06],[-1,1.16]],k.a);k.st([[-.40,.44],[-.39,.70],[-.52,1.0],[-.8,1.08]]);};
 k.eye=q=>{k.P([[.26,1.80],[1.70,1.05],[1.66,.70],[1.42,.66],[1.14,.78],[.84,.98],[.54,1.22],[.36,1.40],[.24,1.44]],q?k.a:k.mix(k.u,k.a,lxn(k.u)>.5?.16:.30));for(let i=0;i<5;i++){c.beginPath();c.arc(X(.52+i*.22),Y(1.34-i*.145),U*.026,0,7);c.fillStyle="rgba(0,0,0,.5)";c.fill();}};
 c.save();c.beginPath();c.rect(0,0,W,H);c.clip();c.fillStyle="#"+C.u;c.fillRect(0,0,W,H);
 {/* weave */c.globalAlpha=.05;c.fillStyle=lxn(C.u)>.4?"#000":"#fff";const q=Math.max(2,Math.round(W/170));for(let y=0;y<H;y+=q*2)c.fillRect(0,y,W,q);c.globalAlpha=1;}
 M.f(k);
 /* padded collar */sm([[-1,1.52],[-.5,1.50],[-.1,1.46],[.3,1.56],[.5,1.70]]);c.strokeStyle="#"+k.mix(C.l,"000000",.25);c.lineWidth=U*.11;c.stroke();
 /* the sole */const so=M.so,top=[[-.95,.47],[-.45,.44],[.25,.35],[.95,.30],[1.7,.27],[2.25,.28],[2.85,.44]],tk=so===1||so===4?.05:0,line=(d,ex)=>top.map(([z,y])=>[z,y+tk-d]).concat(ex||[]);
 const S0=v=>{sm(line(0));c.lineTo(X(2.85),H+4);c.lineTo(X(-.95),H+4);c.closePath();c.fillStyle="#"+v;c.fill();};sm(line(-.03));c.strokeStyle="rgba(0,0,0,.26)";c.lineWidth=U*.05;c.stroke();S0(C.s);const sd=k.mix(C.s,lxn(C.s)>.4?"000000":"FFFFFF",.16);
 if(so===1){for(let i=0;i<8;i++)k.P([[-.70+i*.42,.02],[-.64+i*.42,.02],[-.60+i*.42,.40-.02*i],[-.66+i*.42,.40-.02*i]],i%2?sd:C.a);}
 else if(so===2){k.L(line(.09),C.a,.045);k.L(line(.17),sd,.035);k.L(line(.24),C.a,.03);}
 else if(so===3){c.save();sm(line(.13));c.lineTo(X(2.85),H+4);c.lineTo(X(-.95),H+4);c.closePath();c.fillStyle="#"+C.a;c.fill();c.restore();}
 else if(so===4){for(let i=0;i<4;i++)k.B([[-.62+i*.24,.12],[-.45+i*.24,.12],[-.43+i*.24,.32],[-.60+i*.24,.32]],i%2?sd:C.a);k.L(line(.05),sd,.02);}
 else if(so===5){k.B([[-1,.06],[-.1,.08],[.35,.22],[-.1,.33],[-1,.42]],C.a);k.L(line(.07),sd,.025);}
 else{k.L(line(.08),sd,.028);k.L(line(.14),sd,.014);}
 /* rubber */sm([[-.95,.10],[-.3,.095],[1.2,.075],[2.0,.09],[2.5,.19],[2.85,.36]]);c.lineTo(X(2.85),H+4);c.lineTo(X(-.95),H+4);c.closePath();c.fillStyle="#"+C.o;c.fill();
 c.restore();}
/* ---- who wears what */
const KSW="F4F4F1",KSK="17181C",KSG="B4B9C0",KSAU="CDA349",KSN=[["Home","White with school color"],["Team","School color"],["Blackout","All black"],["Gray","Gray with school color"],["Loud","Bright, no school colors"],["Flip","Second school color"],["Player edition","School color with gold"]];
const KSX=[["F25C1F","17181C","17181C","F4F4F1","F25C1F","17181C"],["39E0B0","173B57","173B57","F4F4F1","39E0B0","F4F4F1"],["FF5FA8","F4F4F1","F4F4F1","F4F4F1","17181C","F4F4F1"],["D9F23A","17181C","17181C","17181C","D9F23A","17181C"],["7A5CE0","39E0B0","F4F4F1","F4F4F1","39E0B0","F4F4F1"],["33A9F0","F25C1F","F4F4F1","F4F4F1","F25C1F","F4F4F1"]];
function ksCol(t,n,u){const c1=t.c1,c2=lxn(t.c2)>.86?KSW:t.c2,vs=(v,on,q)=>cdst(v,on)>(q||.30)?v:lxn(on)>.45?KSK:KSW,mk=(u,a,k,s,o,l)=>{a=vs(a,u);return {u,a,k:vs(k,u),s,o,l};};const lt=lxn(c1)>.80;
 if(n===1)return mk(c1,cdst(c2,c1)>.3?c2:KSW,cdst(c2,c1)>.3?c2:KSW,KSW,cdst(c2,c1)>.3?c2:c1,KSW);if(n===2)return mk(KSK,lxn(c1)>.10?c1:KSG,lxn(c1)>.10?c1:KSG,KSK,lxn(c1)>.10?c1:KSK,KSK);if(n===3)return mk(KSG,c1,c1,KSW,c1,KSW);if(n===4){const q=KSX[(u||0)%KSX.length];return {u:q[0],a:q[1],k:q[2],s:q[3],o:q[4],l:q[5]};}
 if(n===5)return mk(cdst(c2,KSW)<.2?KSG:c2,c1,c1,KSW,c1,KSW);if(n===6)return mk(lt?KSK:c1,KSAU,KSAU,cdst(c2,c1)>.3?c2:KSW,KSAU,cdst(c2,c1)>.3?c2:KSW);return mk(KSW,lt?KSK:c1,lt?KSK:c1,KSW,lt?KSK:c1,KSW);}
function ksRnd(id,k){let x=((+id||0)*2654435761+k*40503+97)>>>0;x=Math.imul(x^x>>>15,x|1);x^=x+Math.imul(x^x>>>7,x|61);return ((x^x>>>14)>>>0)/4294967296;}
const ksFor=b=>KSM.map((m,i)=>i).filter(i=>KSM[i].b===b);
/* his shoes when nobody has picked them: the school's company, a cut that suits his position, a color most teams would wear */
function ksDef(p,t){const L=ksFor(ofBrand(t)),pos=POSMAP[p.pos]||"W",w=L.map(i=>({G:{"1":6,"0":3,"-1":1},W:{"1":3,"0":5,"-1":3},B:{"1":1,"0":4,"-1":6}})[pos][KSM[i].h]);let u=ksRnd(p.id,1)*w.reduce((a,b)=>a+b,0),j=0;for(;j<L.length-1&&(u-=w[j])>0;j++);
 const v=ksRnd(p.id,2),top=(t.roster||[]).reduce((a,q)=>!a||q.ovr>a.ovr?q:a,null),n=top&&top.id===p.id&&p.ovr>=80?6:v<.38?0:v<.64?1:v<.82?2:v<.89?3:v<.95&&cdst(t.c2,KSW)>.2?5:4;return {m:L[j],n,c:ksCol(t,n,Math.floor(ksRnd(p.id,3)*6))};}
function ksOf(p,t){const K=S&&S.kx,mine=t&&S&&t.id===S.user&&!S.qm;if(K&&mine){const o=K.p&&K.p[p.id]||K.t;if(o&&KSM[o.m]&&KSM[o.m].b===ofBrand(t))return o;}return ksDef(p,t);}
/* the sheet for a game: ten men, then a team shoe for each bench. 2 columns, 6 rows */
function ksList(A){return A.P.slice(0,10).map(q=>ksOf(q.p,q.team?A.o:A.u)).concat([A.u,A.o].map((t,i)=>{const L=ksFor(ofBrand(t)),K=!i&&S&&!S.qm&&S.kx&&S.kx.t;return K&&KSM[K.m]&&KSM[K.m].b===ofBrand(t)?K:{m:L[1]||L[0],c:ksCol(t,0)};}));}
function ksSheet(A,h){const W=h.jw>=2048?512:256,H=W/2;let Z=h.ksz;if(!Z){Z=h.ksz={cv:document.createElement("canvas"),k:[]};Z.cv.width=W*2;Z.cv.height=H*6;}const c=Z.cv.getContext("2d");ksList(A).forEach((o,i)=>{const k=o.m+JSON.stringify(o.c);if(Z.k[i]===k)return;Z.k[i]=k;c.save();c.translate((i%2)*W,Math.floor(i/2)*H);ksPaint(c,W,H,o.m,o.c);c.restore();});return Z.cv;}
function ksDress(g,A){const h=g.hp;try{const t=g.tex(ksSheet(A,h));if(h.sho)g.gl.deleteTexture(h.sho);h.sho=t;}catch(e){console.warn("shoes",e);}}
/* tell the shader which shoe: x is the row of numbers from lookPar */
function ksPut(P,cell,o){if(!P||!P.x||!o)return P;const l=g3Hex(o.c.l),u=g3Hex(o.c.u);P.shoe=u;P.x[28]=l[0];P.x[29]=l[1];P.x[30]=l[2];P.x[31]=20+cell;P.x[35]=KSM[o.m].h;return P;}
/* ---- a picture of a shoe for the menus */
const KSO=[[-.70,.03],[-.82,.18],[-.82,.46],[-.74,.80],[-.66,1.05],[-.74,1.36],[-.72,1.58],[-.54,1.62],[-.20,1.50],[.10,1.50],[.30,1.62],[.40,1.76],[.55,1.74],[.62,1.50],[.84,1.24],[1.10,1.02],[1.40,.90],[1.76,.84],[2.12,.80],[2.44,.70],[2.68,.50],[2.74,.28],[2.60,.10],[2.24,.03],[1.6,.0],[.4,.0]];
function ksDraw(cv,o){const W=cv.width,H=cv.height,a=document.createElement("canvas"),w=Math.round(W*.94),h=Math.round(w/3.6*1.75);a.width=w;a.height=h;const c=a.getContext("2d"),X=z=>(z+.85)/3.6*w,Y=y=>h-y/1.75*h,out=()=>{c.beginPath();const n=KSO.length,md=(p,q)=>[(p[0]+q[0])/2,(p[1]+q[1])/2],s0=md(KSO[n-1],KSO[0]);c.moveTo(X(s0[0]),Y(s0[1]));for(let i=0;i<n;i++){const e=md(KSO[i],KSO[(i+1)%n]);c.quadraticCurveTo(X(KSO[i][0]),Y(KSO[i][1]),X(e[0]),Y(e[1]));}c.closePath();};
 c.save();out();c.clip();ksPaint(c,w,h,o.m,o.c);
 let g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,"rgba(255,255,255,.16)");g.addColorStop(.55,"rgba(255,255,255,0)");g.addColorStop(1,"rgba(0,0,0,.24)");c.fillStyle=g;c.fillRect(0,0,w,h);g=c.createRadialGradient(X(2.05),Y(.70),0,X(2.05),Y(.70),w*.16);g.addColorStop(0,"rgba(255,255,255,.26)");g.addColorStop(1,"rgba(255,255,255,0)");c.fillStyle=g;c.fillRect(0,0,w,h);
 for(let i=0;i<6;i++){const z=.60+i*.175,y=1.50-i*.125;c.beginPath();c.lineCap="round";c.moveTo(X(z-.10),Y(y-.17));c.lineTo(X(z+.05),Y(y+.02));c.strokeStyle="rgba(0,0,0,.35)";c.lineWidth=w*.022;c.stroke();c.strokeStyle="#"+o.c.l;c.lineWidth=w*.015;c.stroke();}c.restore();out();c.strokeStyle="rgba(8,12,20,.55)";c.lineWidth=Math.max(1,w*.005);c.stroke();
 const q=cv.getContext("2d"),hh=KSM[o.m].h,wp=y=>{const t=clamp((y-.75)/.95,0,1);return y-t*t*(3-2*t)*(hh>0?.34:.20)*hh;};q.clearRect(0,0,W,H);const ox=(W-w)/2,k=w/3.6,by=H-H*.06;g=q.createRadialGradient(W*.5,by,0,W*.5,by,W*.42);g.addColorStop(0,"rgba(0,0,0,.34)");g.addColorStop(1,"rgba(0,0,0,0)");q.save();q.translate(0,by);q.scale(1,.10);q.translate(0,-by);q.fillStyle=g;q.fillRect(0,by-W/2,W,W);q.restore();
 for(let j=0;j<h;j++){const y0=(h-j)/h*1.75,y1=(h-j-1)/h*1.75,a0=by-wp(y0)*k,a1=by-wp(y1)*k;q.drawImage(a,0,j,w,1,ox,a0,w,Math.max(.6,a1-a0)+.6);}}
let ksN=0;
function ksPic(o,w){const id="ksp"+(++ksN),r=Math.min(2,window.devicePixelRatio||1),h=Math.round(w*.60);const go=n=>{const cv=document.getElementById(id);if(!cv){if(n<8)setTimeout(()=>go(n+1),50);return;}ksDraw(cv,o);};setTimeout(()=>go(0),0);return `<canvas id="${id}" width="${Math.round(w*r)}" height="${Math.round(h*r)}" style="width:${w}px;max-width:100%;height:auto;display:block" aria-hidden="true"></canvas>`;}
function ofPic(b,w,col){const id="ofp"+(++ksN);const go=n=>{const cv=document.getElementById(id);if(!cv){if(n<8)setTimeout(()=>go(n+1),50);return;}ofMark(cv.getContext("2d"),b,cv.width/2,cv.height/2,cv.width*.42,col||"FFFFFF");};setTimeout(()=>go(0),0);return `<canvas id="${id}" width="${w*2}" height="${w*2}" style="width:${w}px;height:${w}px;flex:none;vertical-align:middle" aria-hidden="true"></canvas>`;}
const ofInk=()=>{const v=getComputedStyle(document.documentElement).getPropertyValue("--ink").trim().replace("#","");return /^[0-9a-f]{6}$/i.test(v)?v:document.documentElement.classList.contains("fo")?"E9EEF6":"1A2233";};
const ofLine=t=>{const b=ofBrand(t);return `<div class="row" style="gap:8px;margin:-4px 0 10px">${ofPic(b,18,ofInk())}<span class="sm">Outfitted by <b>${OFB[b].n}</b></span></div>`;};
/* ---- the Shoes page */
const KSP=[["u","Upper"],["a","Panels"],["k","Mark"],["s","Midsole"],["o","Bottom"],["l","Laces and collar"]];
function kicksView(){const t=T(S.user),b=ofBrand(t),K=S.kx||{},L=playable(t).slice().sort((x,y)=>y.ovr-x.ovr),p=L.find(q=>q.id===UI.ksP)||L[0],o=p?ksOf(p,t):null,own=p&&K.p&&K.p[p.id],nm=n=>KSN[n][0];if(!p)return `<h2>Shoes</h2><p>No players yet.</p>`;
 const sw=[...new Set([t.c1,t.c2,KSW,KSK,KSG,KSAU,"C8102E","F25C1F","FFC72C","D9F23A","1E8F4E","39E0B0","33A9F0","1D3F8F","7A5CE0","FF5FA8"].map(x=>x.toUpperCase()))],nl=n=>["White","Black"][[KSW,KSK].indexOf(n)]||"#"+n;
 return `<h2>Shoes</h2><p class="sm" style="margin-top:-4px">Every player's shoes show up in the games you play. Pick a player, then pick his shoe and colors.</p>
 <div class="panel"><div class="row" style="gap:12px">${ofPic(b,40,ofInk())}<div class="grow"><b>${esc(t.name)} wears ${OFB[b].n}</b><div class="sm muted">${OFB[b].d}</div></div></div>
 <div class="seg" role="group" aria-label="Shoe company">${OFB.map((x,i)=>`<button data-act="ksb" data-v="${i}" class="${i===b?"on":""}" aria-pressed="${i===b}">${x.n}</button>`).join("")}</div><div class="sm muted">The mark goes on your uniforms too. Schools that share an outfitter in real life share a company here.</div></div>
 <div class="ks-ed"><div class="panel ks-big"><div class="ks-pc">${ksPic(o,420)}</div><b>${esc(p.fn+" "+p.ln)}</b><div class="sm muted">${OFB[KSM[o.m].b].n} ${KSM[o.m].n}, ${KSH[KSM[o.m].h].toLowerCase()} cut${own?"":K.t?", team shoe":""}</div>
  <div class="btns" style="margin-top:10px"><button class="btn" data-act="ksall">Whole team wears this</button>${own?`<button class="btn" data-act="ksrs">Undo his changes</button>`:""}${K.t||K.p&&Object.keys(K.p).length?`<button class="btn" data-act="ksra">Reset everybody</button>`:""}</div></div>
 <div class="panel ks-op"><div class="sm muted">Shoe</div><div class="ks-mo">${ksFor(b).map(i=>`<button data-act="ksm" data-v="${i}" class="${i===o.m?"on":""}" aria-pressed="${i===o.m}">${ksPic({m:i,c:o.c},104)}<span>${KSM[i].n}</span><small>${KSH[KSM[i].h]}</small></button>`).join("")}</div>
  <div class="sm muted" style="margin-top:10px">Quick colors</div><div class="ks-q">${KSN.map((x,i)=>`<button class="btn sm" data-act="ksn" data-v="${i}" title="${x[1]}">${nm(i)}</button>`).join("")}</div>
  ${KSP.map(([k,n])=>`<div class="ks-r"><span class="sm">${n}</span><div>${sw.map(v=>`<button class="ks-s${o.c[k].toUpperCase()===v?" on":""}" data-act="ksc" data-k="${k}" data-v="${v}" style="background:#${v}" aria-label="${n} ${nl(v)}" aria-pressed="${o.c[k].toUpperCase()===v}"></button>`).join("")}</div></div>`).join("")}</div></div>
 <h3>Team</h3><div class="ks-g">${L.map(q=>{const z=ksOf(q,t);return `<button data-act="ksp" data-v="${q.id}" class="${q.id===p.id?"on":""}" aria-pressed="${q.id===p.id}">${ksPic(z,132)}<b>${esc(q.fn[0]+". "+q.ln)}</b><small>${q.pos} ${q.ovr} · ${KSM[z.m].n}</small></button>`;}).join("")}</div>`;}
document.addEventListener("click",e=>{const el=e.target.closest&&e.target.closest("[data-act]");if(!el||!S)return;const a=el.dataset.act,v=el.dataset.v;if(!/^ks(b|p|m|n|c|all|rs|ra)$/.test(a))return;const t=T(S.user),K=S.kx=S.kx||{},L=playable(t).slice().sort((x,y)=>y.ovr-x.ovr),p=L.find(q=>q.id===UI.ksP)||L[0];if(!p)return;const cur=()=>{const o=ksOf(p,t);return {m:o.m,c:{...o.c}};},put=o=>{(K.p=K.p||{})[p.id]=o;};let msg="";
 if(a==="ksb"){(K.o=K.o||{})[t.id]=+v;delete K.t;delete K.p;msg=`${t.name} signs with ${OFB[+v].n}.`;}
 else if(a==="ksp")UI.ksP=L.find(q=>String(q.id)===v).id;
 else if(a==="ksm"){const o=cur();o.m=+v;put(o);}
 else if(a==="ksn"){const o=cur();if(+v===4)UI.ksL=(UI.ksL||0)+1;o.c=ksCol(t,+v,UI.ksL||0);put(o);}
 else if(a==="ksc"){const o=cur();o.c[el.dataset.k]=v;put(o);}
 else if(a==="ksall"){K.t=cur();delete K.p;msg="Everybody's in the same shoe.";}
 else if(a==="ksrs"){if(K.p)delete K.p[p.id];}
 else if(a==="ksra"){delete K.t;delete K.p;msg="Everybody's back in his own shoes.";}
 save();const y=scrollY,k=el.dataset.k;render();if(a==="ksp"&&innerWidth<900){const z=document.querySelector(".ks-ed");if(z)z.scrollIntoView({block:"start"});}else scrollTo(0,y);const n=[...document.querySelectorAll(`[data-act="${a}"]`)].find(z=>z.dataset.v===v&&z.dataset.k===k);if(n)n.focus({preventScroll:true});if(msg)toast(msg);});
'''
r("const KNM={h:\"Home\",a:\"Away\",c:\"Classic\"};",JS+"const KNM={h:\"Home\",a:\"Away\",c:\"Classic\"};")
# ---- the mark on the uniform
r("const front=(K,ti,n)=>{c.drawImage(wc[ti],512-174,226,348,226);","const mkc=K=>cdst(K.trim,K.base)>.35?K.trim:K.num,front=(K,ti,n)=>{c.drawImage(wc[ti],512-174,226,348,226);ofMark(c,ofBrand(K.t),512+146,206,25,mkc(K));")
r("cell(t,5,()=>{kBody(c,2048,1024,K,K.sb);});","cell(t,5,()=>{kBody(c,2048,1024,K,K.sb);const v=[K.trim,K.num,K.base].find(z=>cdst(z,K.sb)>.35)||(lxn(K.sb)>.5?KSK:KSW);ofMark(c,ofBrand(K.t),512+292,770,30,v);});")
r("c.drawImage(wc[t],512-174,226,348,226);c.restore();});return cv;}","c.drawImage(wc[t],512-174,226,348,226);ofMark(c,ofBrand(K.t),512+146,206,25,cdst(K.trim,K.base)>.35?K.trim:K.num);c.restore();});return cv;}")
# ---- the players
r("hpPar(h,i,{cell:i,base:g3Hex(K.base),trim:g3Hex(K.trim),flag:0,fat:clamp((bodyOf(q.p).B.be-1)*.28,-.02,.04),...lookPar(q.p,{...K,...kitPar(K,q.team),acc:lkAcc(q.team?A.o:A.u)})});","hpPar(h,i,{cell:i,base:g3Hex(K.base),trim:g3Hex(K.trim),flag:0,fat:clamp((bodyOf(q.p).B.be-1)*.28,-.02,.04),...ksPut(lookPar(q.p,{...K,...kitPar(K,q.team),acc:lkAcc(q.team?A.o:A.u)}),i,ksOf(q.p,q.team?A.o:A.u))});")
r("...lookPar(o.bp,{...K,...kitPar(K,o.cell===11?1:0),acc:lkAcc(t)})});}","...ksPut(lookPar(o.bp,{...K,...kitPar(K,o.cell===11?1:0),acc:lkAcc(t)}),o.cell===11?11:10,ksList(ARC)[o.cell===11?11:10])});}")
r("h.jer=g.tex(hpJerseys(A,h.jw));if(!kitFonts.d)","h.jer=g.tex(hpJerseys(A,h.jw));{const q={tex:g.tex,gl,hp:h};ksDress(q,A);}if(!kitFonts.d)")
r("g.hp.jer=j;hpKits(g,A);}","g.hp.jer=j;ksDress(g,A);hpKits(g,A);}")
r("T(7,h.ink,u.uInk);","T(7,h.ink,u.uInk);if(h.sho)T(8,h.sho,u.uSho);")
r('"uJer","uInk"','"uJer","uInk","uSho"')
r("uniform sampler2D uSkin,uJer,uInk;uniform int uMode;","uniform sampler2D uSkin,uJer,uInk,uSho;uniform int uMode;")
r("if(pt==5&&texelFetch(uK,ivec2(14,r),0).w>.5){float t=smoothstep(.75,1.7,p0.y);p.y-=t*.42;}","if(pt==5){float lw=texelFetch(uK,ivec2(14,r),0).w,t=smoothstep(.80,1.7,p0.y);p.y-=t*(lw>0.?.26:.26)*lw;float cx=sign(p0.x)*(2.31+(p0.z-.11)*.105);p.x=mix(p.x,cx,.11*smoothstep(.3,1.8,p0.z));}if(k2.w<.5&&(pt==4||pt==0&&p0.y<2.3)){float lo9=smoothstep(2.05,1.50,p0.y);p.xz=mix(p.xz,vec2(2.29*sign(p0.x),.10),(pt==0?.36:.24)*lo9);}")
r("ak,.17*smoothstep(.75,1.35,p0.y)","ak,.05*smoothstep(.75,1.35,p0.y)")
r("float sp=k13.w;c=U;gl=.30;","""float sp=k13.w;c=U;gl=.30;if(sp>19.5){float ci=sp-20.;vec2 cr=vec2(mod(ci+.01,2.)-.01,floor((ci+.01)/2.)),q=clamp(vec2((R.z+.85)/3.6,1.-R.y/1.75),.006,.994);c=texture(uSho,vec2((cr.x+q.x)*.5,(cr.y+q.y)/6.)).rgb;c*=c*.12+.88;
 float l=abs(R.x)-(2.31+(R.z-.11)*.105),al=abs(l),tz=sst(.38,.46,R.z)*sst(1.42,1.34,R.z)*step(.45,y);c=mix(c,A*.62,tz*sst(.24,.20,al));float zz=abs(fract(R.z*5.2+l*(step(.5,fract(R.z*2.6))-.5)*1.1)-.5);c=mix(c,mix(A*.45,A,sst(.30,.22,zz)),tz*sst(.25,.21,al));
 if(R.y<.09)c*=1.-.22*step(.5,fract(R.z*7.));}else{""")
r("if(y<.36)c*=1.-.18*step(.5,fract(s*26.))*step(y,.12);}}","if(y<.36)c*=1.-.18*step(.5,fract(s*26.))*step(y,.12);}}}")
# ---- menus
r('["Rotations","nav","rot"],','["Rotations","nav","rot"],["Shoes","nav","kicks"],')
r("rot:rotView,recruit:recruitView","rot:rotView,kicks:kicksView,recruit:recruitView")
r("<h3>Uniforms</h3>${kitRow(t)}<h3>R","<h3>Uniforms</h3>${kitRow(t)}${ofLine(t)}<h3>R")
s=s.replace("</style>",""".ks-ed{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:10px;align-items:start}@media(max-width:820px){.ks-ed{grid-template-columns:minmax(0,1fr)}}
.ks-pc{background:radial-gradient(circle at 50% 45%,#dfe5ec,#a9b4c1);border-radius:6px;padding:6px 10px;margin-bottom:10px;display:flex;justify-content:center}
.ks-mo{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}.ks-mo button,.ks-g button{border:2px solid transparent;background:#c9d1da;color:#141a24;border-radius:6px;padding:6px;text-align:center;cursor:pointer;font:inherit;line-height:1.2}
.ks-mo button{width:120px}.ks-mo span{display:block;font-weight:700;font-size:13px}.ks-mo small,.ks-g small{color:#3c4757;font-size:12px}.ks-mo button.on,.ks-g button.on{border-color:#e8a317;background:#eef1f5}
.ks-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:8px}.ks-g canvas{margin:0 auto}.ks-g b{display:block;font-size:13px}
.ks-q{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px}.ks-r{display:grid;grid-template-columns:110px 1fr;gap:8px;align-items:center;padding:5px 0;border-top:1px solid var(--line)}.ks-r>div{display:flex;flex-wrap:wrap;gap:5px}
.ks-s{width:26px;height:26px;border-radius:5px;border:1px solid rgba(140,150,170,.55);padding:0;cursor:pointer}.ks-s.on{outline:3px solid #e8a317;outline-offset:1px}
.ks-mo button:focus-visible,.ks-g button:focus-visible,.ks-s:focus-visible{outline:3px solid #3df08a;outline-offset:1px}</style>""",1)
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok shoes")
