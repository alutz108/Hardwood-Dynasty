# The other 230 home floors, a few new things the floors can do, and four schools whose team colors were off. Runs after patch_update
import re,json,os
F=os.environ.get("HF","index_fo.html");s=open(F,encoding="utf8").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
i=s.index("const FLD={")+len("const FLD=");j=s.index("};",i)+1;FL=json.loads(s[i:j]);n0=len(FL)
OK=set("w wa a aa l fc lp b b2 bs bw o bp bg t ln tp L R bi bo bf s2 fs wm ws wc cn c ef ei eo ez ex art ac ao sx cb yr ed bord bon sp".split())
VN=dict(re.findall(r'"([^"]+)":\["([^"]+)","[^"]+, [A-Z]{2}",',s))
wd=lambda z:set(re.sub(r"[^a-z& ]"," ",z.lower().replace("gym ","gymnasium ").replace("'","")).split())-{"center","arena","the","at","of","and","&","hall","fieldhouse","coliseum","gymnasium","gym","court","events","convocation"}
for l in open("floors_rest.txt",encoding="utf8"):
    l=l.strip()
    if not l or l[0]=="#":continue
    a,b=l.split(" = ",1);assert a not in FL,a;assert a+"|" in s,a
    for e in b.split():assert e.split(":")[0] in OK,(a,e)
    # the building's own name is on the sideline already, so only a court named for somebody gets written on the wood
    m=re.search(r"(?:^| )cn:(\S+)",b)
    if m and not m[1].endswith("Court") and wd(m[1].replace("_"," ")):b=b.replace(m[0],"")
    FL[a]=b.strip()
s=s[:i]+json.dumps(FL,ensure_ascii=False,separators=(",",":"))+s[j:]
# paler maple and ash
r("CWOOD.black=[225,6,13];","CWOOD.black=[225,6,13];CWOOD.pale=[39,42,80];CWOOD.ash=[36,13,71];")
# paint inside the arc at any strength
r("else paint(s?60:0,3,34,44,flC(t,Z.a),.5);});","else paint(s?60:0,3,34,44,flC(t,Z.a),+Z.aa||.5);});if(Z.art===\"honeycomb\")inArc(s=>flHex(c,k,px,py,s?60:0,2,34,46));")
# a second color across the far end, and sides in a color of their own
r(' if(bc){paint(BX,BY,BX1-BX,BY1-BY,bc,.95);',''' if(bW&&Z.art==="honeycomb"&&!N9){c.save();c.beginPath();c.rect(px(BX),py(BY),(BX1-BX)*k,(BY1-BY)*k);c.clip();c.fillStyle="rgba(84,44,10,.30)";c.fillRect(0,0,W,H);flHex(c,k,px,py,BX,BY,BX1-BX,BY1-BY);c.restore();}
 if(bc){paint(BX,BY,BX1-BX,BY1-BY,bc,.95);if(Z.b2){c.save();c.globalAlpha=.95;c.fillStyle=col(Z.b2);c.beginPath();[[62,BY],[BX1,BY],[BX1,BY1],[72,BY1]].forEach(([x,y],i)=>i?c.lineTo(px(x),py(y)):c.moveTo(px(x),py(y)));c.fill();c.restore();}if(Z.bs){paint(0,BY,94,-BY,flC(t,Z.bs),1);paint(0,50,94,BY1-50,flC(t,Z.bs),1);}''')
r('ctArt(c,{art:Z.art,wood:wB},','ctArt(c,{art:Z.art,wood:wB,ac:Z.ac&&flC(t,Z.ac),ao:Z.ao&&flC(t,Z.ao),p1:flC(t,"1"),p2:flC(t,"2")},')
r("if(wp)paint(0,0,94,50,wp,.92);","if(wp)paint(0,0,94,50,wp,+Z.wa||.92);")
# three rows of squares past each baseline
r(' if(Z.bp==="check"){',' if(Z.bp==="squares"){const q=2.5,a=col("1"),b=col("2");for(const s of[0,1])for(let i=0;i<3;i++)for(let j=0;j<20;j++){c.fillStyle=(i+j)%2?a:b;R9(s?94+i*q:-(i+1)*q,j*q,q+.04,q+.04);}}\n  if(Z.bp==="check"){')
# a state can be painted and outlined instead of stained
r('P.forEach(R=>{c.beginPath();R.forEach(([x,y],i)=>i?c.lineTo(px(ox+x*z),py(oy+y*z)):c.moveTo(px(ox+x*z),py(oy+y*z)));c.closePath();c.fill();});}}',
  'if(C.ac)c.fillStyle="#"+C.ac;P.forEach(R=>{c.beginPath();R.forEach(([x,y],i)=>i?c.lineTo(px(ox+x*z),py(oy+y*z)):c.moveTo(px(ox+x*z),py(oy+y*z)));c.closePath();c.fill();if(C.ao){c.strokeStyle="#"+C.ao;c.lineWidth=.55*k;c.lineJoin="round";c.stroke();}});}}')
# four new pictures, all drawn here
i=s.index(' else if(C.art==="beach"){c.save();');s=s[:i]+r''' else if(C.art==="mission")S9(()=>{/* any old mission: bell gable, arches, tile roofs, palms */const arch=(x,y,w,h)=>{c.beginPath();c.moveTo(px(x),py(y));c.lineTo(px(x),py(y-h+w/2));c.arc(px(x+w/2),py(y-h+w/2),w/2*k,Math.PI,0);c.lineTo(px(x+w),py(y));c.closePath();};const cut=f=>{c.save();c.globalCompositeOperation="destination-out";f();c.restore();};
   const t2=document.createElement("canvas");t2.width=94*k;t2.height=50*k;const o=c,X0=px(0),Y0=py(0),g=t2.getContext("2d");g.fillStyle="#4a2608";const R=(x,y,w,h)=>g.fillRect(x*k,y*k,w*k,h*k),P=A=>{g.beginPath();A.forEach(([x,y],i)=>i?g.lineTo(x*k,y*k):g.moveTo(x*k,y*k));g.closePath();g.fill();},A2=(x,y,w,h)=>{g.save();g.globalCompositeOperation="destination-out";g.beginPath();g.moveTo(x*k,y*k);g.lineTo(x*k,(y-h+w/2)*k);g.arc((x+w/2)*k,(y-h+w/2)*k,w/2*k,Math.PI,0);g.lineTo((x+w)*k,y*k);g.closePath();g.fill();g.restore();};
   R(34,20,26,30);P([[32,20],[38,20],[40,14],[43,13],[44,8],[47,5.5],[50,8],[51,13],[54,14],[56,20],[62,20],[62,22],[32,22]]);A2(45.4,13.4,3.2,4.4);A2(43.6,50,6.8,12);A2(37,38,3.4,6);A2(53.6,38,3.4,6);g.save();g.globalCompositeOperation="destination-out";g.beginPath();g.arc(47*k,27*k,2.5*k,0,7);g.fill();g.restore();R(26.4,11,7.6,39);P([[25.6,11],[30.2,5],[34.8,11]]);A2(28.6,20,3.2,6);A2(28.6,31,3.2,6);R(60,31,24,19);P([[59,31],[61,27.5],[83,27.5],[85.4,31]]);for(let i=0;i<5;i++)A2(61.8+i*4.5,50,3.2,11);R(8,34,18.4,16);P([[6.6,34],[9,30.5],[26.4,30.5],[26.4,34]]);for(let i=0;i<3;i++)A2(10+i*5.3,50,3.4,10);
   [[4.5,17,1],[89.6,14,-1]].forEach(([x,y,d])=>{g.beginPath();g.moveTo((x-.6)*k,50*k);g.quadraticCurveTo((x+d*1.6)*k,(y+17)*k,x*k,y*k);g.lineTo((x+.8)*k,y*k);g.quadraticCurveTo((x+d*1.6+1)*k,(y+17)*k,(x+.8)*k,50*k);g.fill();g.strokeStyle="#4a2608";g.lineWidth=.9*k;g.lineCap="round";for(let q=0;q<8;q++){const a=Math.PI*(1+q/7),X=Math.cos(a),Y=Math.sin(a);g.beginPath();g.moveTo((x+.3)*k,y*k);g.quadraticCurveTo((x+.3+X*4.4)*k,(y-3+Y*2)*k,(x+.3+X*7.4)*k,(y+3+Y*5)*k);g.stroke();}});
   o.save();o.globalAlpha=.26;o.drawImage(t2,X0,Y0);o.restore();});
 else if(C.art==="cypress")S9(()=>{/* a swamp at dusk, from the water up */const tr=(x,w,top)=>{c.beginPath();c.moveTo(px(x-w*1.5),py(41));c.quadraticCurveTo(px(x-w*.4),py(36),px(x-w*.36),py(24));c.lineTo(px(x-w*.25),py(top));c.lineTo(px(x+w*.25),py(top));c.lineTo(px(x+w*.36),py(24));c.quadraticCurveTo(px(x+w*.4),py(36),px(x+w*1.5),py(41));c.fill();for(let q=0;q<7;q++){const y=top+1+q*2.4,L=(3.4+rn()*5)*(q%2?1:-1);c.lineWidth=.34*k;c.beginPath();c.moveTo(px(x),py(y+1.2));c.quadraticCurveTo(px(x+L*.5),py(y-.8),px(x+L),py(y));c.stroke();for(let m=0;m<5;m++){const X=x+L*(.3+m*.17),h=1.2+rn()*3.4;c.beginPath();c.ellipse(px(X),py(y+h*.45),.75*k,h*.55*k,0,0,7);c.fill();}}};c.lineCap="round";[[4,2.0,5],[11,1.4,10],[18.5,2.3,2],[27,1.5,9],[35,1.9,4],[43,1.2,12],[51,1.7,7],[60,2.2,3],[68,1.4,10],[75.5,2.1,4],[84,1.5,9],[91,2.2,3]].forEach(a=>tr(...a));for(let i=0;i<70;i++){const y=41+rn()*9,w=3+rn()*13;c.fillRect(px(rn()*94-3),py(y),w*k,(.16+rn()*.38)*k);}c.fillRect(px(0),py(41),94*k,.5*k);},"rgba(74,38,8,.27)");
 else if(C.art==="bolts"){c.save();c.beginPath();c.rect(px(0),py(0),94*k,50*k);c.clip();[0,1].forEach(s=>{const q=(a,b)=>[px(s?94-a:a),py(s?50-b:b)];/* a flash bent around the arc */c.beginPath();c.moveTo(...q(13,1.2));c.quadraticCurveTo(...q(28.5,1.4),...q(33.2,13.4));c.lineTo(...q(30.6,13.0));c.quadraticCurveTo(...q(34.6,22),...q(32.4,31.6));c.lineTo(...q(29.9,29.9));c.quadraticCurveTo(...q(29.6,39.5),...q(40.4,48.6));c.quadraticCurveTo(...q(24.2,46),...q(21.6,33.2));c.lineTo(...q(24.0,34.2));c.quadraticCurveTo(...q(21.2,25.6),...q(23.4,17.6));c.lineTo(...q(25.8,18.9));c.quadraticCurveTo(...q(24.6,7.4),...q(13,1.2));c.closePath();c.fillStyle="#"+C.p2;c.globalAlpha=.86;c.fill();c.globalAlpha=.95;c.strokeStyle="#"+C.p1;c.lineWidth=.3*k;c.lineJoin="miter";c.stroke();});c.restore();}
 else if(C.art==="claws"){c.save();c.beginPath();c.rect(px(0),py(0),94*k,50*k);c.clip();c.fillStyle="#"+C.p2;c.globalAlpha=.88;[0,1].forEach(s=>{[[2,0,25,46,3.1],[12,-2,31,38,2.7],[22,-4,36,27,2.1]].forEach(([x,y,X,Y,w])=>{const q=(a,b)=>[px(s?94-a:a),py(s?50-b:b)];c.beginPath();c.moveTo(...q(x-w,y));c.quadraticCurveTo(...q((x+X)/2-w*1.9,(y+Y)/2+2.5),...q(X,Y));c.quadraticCurveTo(...q((x+X)/2+w*1.2,(y+Y)/2-3.5),...q(x+w*1.5,y));c.closePath();c.fill();});});c.restore();}
'''+s[i:]
r("function ctArt(c,C,k,px,py,rn,tone,wp,v){",'''/* honeycomb, cell by cell */
function flHex(c,k,px,py,x0,y0,w,h){const q=1.72,dx=q*1.732,dy=q*1.5;let n=0;c.save();c.lineWidth=.17*k;c.strokeStyle="rgba(58,28,6,.62)";for(let j=-1;j*dy<h+3;j++)for(let i=-1;i*dx<w+3;i++){const x=x0+i*dx+(j&1?dx/2:0),y=y0+j*dy;n=(n*31+i*17+j*7+13)%97;c.beginPath();for(let a=0;a<6;a++){const e=a*1.0472+.5236;c[a?"lineTo":"moveTo"](px(x+Math.cos(e)*q),py(y+Math.sin(e)*q));}c.closePath();c.fillStyle=n%3===0?"rgba(112,58,14,.34)":n%3===1?"rgba(160,92,30,.16)":"rgba(255,226,170,.16)";c.fill();c.stroke();}c.restore();}
function ctArt(c,C,k,px,py,rn,tone,wp,v){''')
# lanes in diamonds
r('  if(Z.lp==="tiger"){','''  if(Z.lp==="argyle"){c.save();c.beginPath();c.rect(px(x),py(19),19*k,12*k);c.clip();for(let i=0;i<7;i++)for(let j=0;j<3;j++){const X=x+1.58+i*3.17,Y=21+j*4;[[0,"rgba(247,246,241,.80)"],[1,"rgba(126,80,34,.42)"]].forEach(([o,f])=>{const a=X+o*1.585-.8,b=Y+o*2;c.fillStyle=f;c.beginPath();c.moveTo(px(a-1.585),py(b));c.lineTo(px(a),py(b-2));c.lineTo(px(a+1.585),py(b));c.lineTo(px(a),py(b+2));c.fill();});}c.restore();}
  if(Z.lp==="tiger"){''')
# giant letters stained behind the middle
r('if(N9)xfMark(c,Z,t,v,px(47),py(25),k);else ctEm(c,Z,t,px(47),py(25),k);','if(!N9&&Z.sx){c.save();c.globalAlpha=.22;ctTxt(c,Z.sx,px(47),py(25),52*k,27*k,"a","7a4310");c.restore();}if(N9)xfMark(c,Z,t,v,px(47),py(25),k);else ctEm(c,Z,t,px(47),py(25),k);')
# sideline words keep off a border of nearly their own color
r('i2=bo?bo[0][0]:ink;','i2=bo&&(bc?Math.abs(lum(bo[0][0])-lum(bc))>.20:1)?bo[0][0]:ink;')
# team colors that were wrong: Iona is maroon, not purple; Coppin State is navy; Southern is Columbia blue; Purdue Fort Wayne is black and gold
for a,o,n in[("Iona","6F2C91|FFB81C","6F2C3F|F2A900"),("Coppin State","2E1A47|FFC72C","003056|FFC915"),("Southern","0033A0|FDD023","58B6E7|FFCE34"),("Purdue Fort Wayne","003DA5|CFB991","000000|CFB991")]:
    r('"'+a+"|"+o if s.count('"'+a+"|"+o)else";"+a+"|"+o,('"' if s.count('"'+a+"|"+o)else";")+a+"|"+n)
r("function realignTeam(t){",'const TCF={Iona:["6F2C91","6F2C3F","F2A900"],"Coppin State":["2E1A47","003056","FFC915"],Southern:["0033A0","58B6E7","FFCE34"],"Purdue Fort Wayne":["003DA5","000000","CFB991"]};\nfunction realignTeam(t){const q=TCF[t.name];if(q&&t.c1===q[0]){t.c1=q[1];t.c2=q[2];}')
r("calcStr();hyFix();","calcStr();hyFix();(S.teams||[]).forEach(t=>{const q=TCF[t.name];if(q&&t.c1===q[0]){t.c1=q[1];t.c2=q[2];}});")
# buildings with new names, and one brand new building
for a,b in[('"Pepperdine":["Firestone Fieldhouse","Malibu, CA",3104,1973]','"Pepperdine":["Waves Arena","Malibu, CA",3600,2026]'),('"Youngstown State":["Beeghly Center"','"Youngstown State":["Zidian Family Arena"'),('"Stetson":["Edmunds Center"','"Stetson":["Insight Credit Union Arena"'),('"North Alabama":["Flowers Hall"','"North Alabama":["CB&S Bank Arena"'),('"Southeastern Louisiana":["University Center"','"Southeastern Louisiana":["Pride Roofing University Center"')]:r(a,b)
r("Floors follow published descriptions of the real ones where I could find them, and school colors where I couldn't.","Every floor follows drawings or photos of the real one: wood, paint, edge and lettering.")
open(F,"w",encoding="utf8").write(s);print("rest ok",len(FL)-n0,len(FL),len(s))
