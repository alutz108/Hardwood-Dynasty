# Tournament floors: the tournament's own logo sits dead center at full size, and the circle and half-court line give way to it. Runs after patch_repo
import os
F=os.environ.get("HF","index_fo.html");s=open(F,encoding="utf8").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
i=s.index("/* center court on a tournament floor */");j=s.index("/* the league's spot in the lane or on the wing */",i)
s=s[:i]+'''/* center court on a tournament floor. Only the logo, right in the middle: no ribbon and nothing behind it */
const lgMkS=(o,m)=>{const a=m.bx[2]/m.bx[3];return o.ty==="ff"?lgFit(m,28,20):lgSize(m,20.5,a>3?32:29,21);};
function lgMark(c,Z,t,v,x,y,k){const o=Z.ob,n=LG.ct&&lgEvK(o),m=lgHas(n);if(!m)return false;const [w,h]=lgMkS(o,m);return lgPut2(c,{name:n},x,y,w*k,h*k,Z.art==="beach"?t.c1:null);}
/* the jump circle and the half-court line on those floors. The line stops short of the logo, and the circle is only a shade of the wood, outside the logo */
function lgRing(c,o,ln,k,px,py,dk){const n=LG.ct&&lgEvK(o),m=lgHas(n),[w,h]=m?lgMkS(o,m):[0,0],X=px(47),Y=py(25),g=m?h/2+.9:0;c.save();c.strokeStyle=ln;c.beginPath();c.moveTo(X,py(0));c.lineTo(X,Y-g*k);c.moveTo(X,Y+g*k);c.lineTo(X,py(50));c.stroke();if(m){c.beginPath();c.rect(X-30*k,Y-30*k,60*k,60*k);c.rect(X-(w/2+.5)*k,Y-(h/2+.5)*k,(w+1)*k,(h+1)*k);c.clip("evenodd");}c.strokeStyle=dk?"rgba(255,255,255,.20)":"rgba(104,58,18,.26)";c.beginPath();c.arc(X,Y,6*k,0,7);c.stroke();c.restore();}
'''+s[j:]
r("c.strokeStyle=ln;li(47,0,47,50);c.beginPath();c.arc(px(47),py(25),6*k,0,7);c.stroke();c.lineWidth=k*.21;","c.strokeStyle=ln;if(N9&&Z.ob&&!Z.ffr&&(Z.ob.ty===\"cf\"||LG.ct&&lgHas(lgEvK(Z.ob))))lgRing(c,Z.ob,ln,k,px,py,tone(base)[2]<45);else{li(47,0,47,50);c.beginPath();c.arc(px(47),py(25),6*k,0,7);c.stroke();}c.lineWidth=k*.21;")
open(F,"w",encoding="utf8").write(s);print("center ok",len(s))
# ---------- pictures saved with a fake see-through background: a white and light gray checkerboard painted into the file
s=open(F,encoding="utf8").read()
r("at=(x,y)=>(y*W+x)*4,wh=i=>p[i+3]>250&&p[i]>244&&p[i+1]>244&&p[i+2]>244;","at=(x,y)=>(y*W+x)*4,C4=[[0,0],[W-1,0],[0,H-1],[W-1,H-1]],wh1=i=>p[i+3]>250&&p[i]>244&&p[i+1]>244&&p[i+2]>244,wh2=i=>lgLt(p,i),wh=!C4.every(([x,y])=>wh1(at(x,y)))&&C4.every(([x,y])=>wh2(at(x,y)))?wh2:wh1;")
r("async function lgClean(blob,name){","const lgLt=(p,i)=>p[i+3]>240&&Math.min(p[i],p[i+1],p[i+2])>226&&Math.max(p[i],p[i+1],p[i+2])-Math.min(p[i],p[i+1],p[i+2])<9;\n/* one that was saved before the game could do that gets cleaned again the first time it's needed */\nasync function lgRedo(n){const m=LG.m[n],r=await lgClean(await (await fetch(m.r)).blob(),\"again.png\"),o={n,v:2,g:m.g||0,z:m.z,f:m.f,b:r.b,s:r.s,r:r.r};lgSet(o);try{await lgDb(\"readwrite\",s=>s.put(o));}catch(e){}return LG.m[n];}\nasync function lgClean(blob,name){")
r('if(x1<x0)return null;for(let q=0;q<72;q++)','if(x1<x0)return null;const lt=n9>(x1-x0+1)*(y1-y0+1)*.985&&[[x0+1,y0+1],[x1-1,y0+1],[x0+1,y1-1],[x1-1,y1-1]].every(([i,j])=>lgLt(p,(j*128+i)*4));for(let q=0;q<72;q++)')
r('return {im,e:k?','return {im,lt,e:k?')
r('Promise.all(N.map(async n=>{const m=LG.m[n];try{const b=await lgImg(m.b),a=m.r?await lgImg(m.r):b,B=look(b),A=m.r?look(a):B;','Promise.all(N.map(async n=>{let m=LG.m[n];try{let b=await lgImg(m.b),a=m.r?await lgImg(m.r):b,B=look(b),A=m.r?look(a):B;if(m.r&&A&&A.lt){m=await lgRedo(n);b=await lgImg(m.b);a=await lgImg(m.r);B=look(b);A=look(a);}')
open(F,"w",encoding="utf8").write(s);print("checkerboards ok",len(s))
