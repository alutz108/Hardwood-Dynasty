# Classic and Classic wide get the TV lens: farther back and zoomed in, so men away from the ball keep their size and the floor stops stretching. Whatever is between the camera and the play (seats, walls, the other basket) is cut away. And less work for a laptop: shadows every other frame, no redrawing a scoreboard nobody can see
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- the lens ----------
r("const V=g.vs||{},xe=V.xe||19;if(V.win&&!V.er){ex=clamp(ex,-xe-4.5,94+xe+4.5);ez=clamp(ez,-11,62);}else{","const V=g.vs||{},xe=V.xe||19,lz=kl&&!port;if(lz){}else if(V.win&&!V.er){ex=clamp(ex,-xe-4.5,94+xe+4.5);ez=clamp(ez,-11,62);}else{")
r("return {e:[ex,hh,ez],c:[g.fp[0]+c*(hi?10:kl?10.5:12),(hi?.4:kl?1.3:port?2.6:1.9)+sk+(me.rz||0)*.25,g.fp[1]+s*(kl?10.5:12)],fv:(port?60:hi?52:kw?50:kl?45:47)*Math.PI/180};}",
"if(lz)return lnFit(g,[ex,hh,ez],[g.fp[0],3+sk*.6+(me.rz||0)*.12,g.fp[1]],(kw?50:45)*Math.PI/180,kw,xe,!!ibv,cut?9:dt);g.lnx=0;return {e:[ex,hh,ez],c:[g.fp[0]+c*(hi?10:kl?10.5:12),(hi?.4:kl?1.3:port?2.6:1.9)+sk+(me.rz||0)*.25,g.fp[1]+s*(kl?10.5:12)],fv:(port?60:hi?52:kw?50:kl?45:47)*Math.PI/180};}")
r("function g3FollowCam(dt,port){","""/* e0 is where the old camera stood, S is the man it follows. Same line of sight, about twice as far away, less than half the lens */
function lnFit(g,e0,S,f0,kw,xe,ib,dt){const oT=ib?0:kw?.46:.42;g.lno=g.lno===undefined?oT:g.lno+(oT-g.lno)*(1-Math.exp(-dt*3));const fv=.425,d=g3V.sub(e0,S),L=g3V.len(d)||1,h=Math.hypot(d[0],d[2])||1,p0=Math.asin(clamp(d[1]/L,-1,1)),p=p0*.86,D=L*Math.tan(f0/2)/Math.tan(fv/2)*(kw?1.07:1.02),hx=d[0]/h,hz=d[2]/h,e=[S[0]+hx*Math.cos(p)*D,S[1]+Math.sin(p)*D,S[2]+hz*Math.cos(p)*D],a=p-Math.atan(Math.tan(fv/2)*g.lno),f=[-hx*Math.cos(a),-Math.sin(a),-hz*Math.cos(a)],dp=(x,y,z)=>(x-e[0])*f[0]+(y-e[1])*f[1]+(z-e[2])*f[2];
 let nr=dp(...S)-22;for(const [w,sd] of[[-xe+1.2,-1],[94+xe-1.2,1]])if((e[0]-w)*sd>0)nr=Math.max(nr,...[-11,0,11].map(z=>dp(w,0,S[2]+z)-.2));g.lnh=Math.cos(p)*D;g.lnx=Math.max(0,g.lnh-h);return {e,c:g3V.add(e,f,D),fv,nr:Math.max(1.5,Math.min(nr,dp(...S)-5))};}
function g3FollowCam(dt,port){""")
r("if(g3Follow()&&!g.rp){const F=g3FollowCam(dt,port);c.splice(0,3,...F.c);e=F.e;fv=F.fv;}","let F9=null;if(g3Follow()&&!g.rp){const F=F9=g3FollowCam(dt,port);c.splice(0,3,...F.c);e=F.e;fv=F.fv;}else g.lnx=0;if(g3Follow()&&!g.rp){}")
r("g.eye=e;g.look=c;g.fov=fv;g.as=as;g.vp=g3Mul(g3Persp(fv,as,1.5,320),g3Look(e,c));}","g.nr=F9&&F9.nr&&e===F9.e?F9.nr:1.5;g.eye=e;g.look=c;g.fov=fv;g.as=as;g.vp=g3Mul(g3Persp(fv,as,g.nr,320),g3Look(e,c));}")
# the basket behind him gets out of the way from farther off
r("if(ah<(A.state==='inbound'&&!A.ibs?26:9)&&Math.abs(RIMX[i]-g.eye[0])<24||","const lx=g.nr>1.5?g.lnx||0:0;if(ah<(A.state==='inbound'&&!A.ibs?26:9)+lx&&Math.abs(RIMX[i]-g.eye[0])<24+lx||lx&&ah<g.lnh+9&&Math.cos(g.yaw)*(RIMX[i]>47?-1:1)>.2||")
r("&&ah<36&&Math.abs(RIMX[i]-g.eye[0])<38&&","&&ah<36+lx&&Math.abs(RIMX[i]-g.eye[0])<38+lx&&")
# the full-quality picture reads depth, so it has to know where the picture starts
r("const float N=1.5,F=320.;","uniform float uN;const float F=320.;")
r("return N*F/(F-texture(uD,p).r*(F-N));","return uN*F/(F-texture(uD,p).r*(F-uN));")
r("uniform vec2 uPx;uniform vec3 uF;uniform float uT;out vec4 o;\nvoid main(){vec3 c=texture(uS,v).rgb;float z=480./(320.-texture(uD,v).r*318.5),","uniform vec2 uPx;uniform vec3 uF;uniform float uT,uN;out vec4 o;\nvoid main(){vec3 c=texture(uS,v).rgb;float z=uN*320./(320.-texture(uD,v).r*(320.-uN)),")
r('g.pa=pr(G3_PA,["uD","uK"])','g.pa=pr(G3_PA,["uD","uK","uN"])');r('g.pc=pr(G3_PC,["uS","uB","uA","uD","uPx","uF","uT"])','g.pc=pr(G3_PC,["uS","uB","uA","uD","uPx","uF","uT","uN"])')
r("gl.uniform2fv(g.pa.u.uK,K);","gl.uniform2fv(g.pa.u.uK,K);gl.uniform1f(g.pa.u.uN,g.nr||1.5);")
r("gl.uniform1f(u.uT,g.t%10);const fd=","gl.uniform1f(u.uT,g.t%10);gl.uniform1f(u.uN,g.nr||1.5);const fd=")
# from up here you look down on everything, so the roof and whatever hangs from it stay out of the shot
r(" g.stat=flush();\n"," g.stat=flush();\n part(true);walls(true);g.sth=flush();\n")
r("PT,dm});part(true);walls(true);","PT,dm});")
r("if(top)DQ(g.ceil);","if(top){DQ(g.sth);if(!(g.nr>1.5))DQ(g.ceil);}")
r("if(g.jt&&(top||g.jw)){","if(g.jt&&(top&&!(g.nr>1.5)||g.jw)){")
# ---------- lighter on a laptop ----------
# the board over center court: only drawn when somebody can see it
r("function g3Jumbo(g){const A=ARC,k=","function g3Jumbo(g){{const A=ARC,cm=g.cam%8;if(g.jt&&!g.jw&&!g.rp&&!A.show&&!(A.intro>0)&&!A.cc&&!A.cu&&!A.ft&&(cm>4||cm===2||cm===4))return;}const A=ARC,k=")
r('{width:512,height:256})),c=cv.getContext("2d");c.fillStyle="#070a12"','{width:512,height:256})),c=cv.getContext("2d",{willReadFrequently:true});c.fillStyle="#070a12"')
# shadows: one frame old is close enough, and it's a third of the drawing
r("on=!!(m&&m.f&&g.hq&&!(g.lv>1));if(on){const vp=g.vp;","on=!!(m&&m.f&&g.hq&&!(g.lv>1)),sk9=on&&g.lap&&!g.rp&&!ARC.show&&(m.k9=(m.k9||0)+1)%2===0;if(on&&!sk9){const vp=g.vp;")
r("width:13.4em;filter:drop-shadow(0 .2em .5em rgba(0,0,0,.45))}","width:13.4em;filter:none}.tv-cl .v-row{box-shadow:0 .2em .6em rgba(0,0,0,.4)}")
# bodies: full detail close up, half at normal playing distance, a fifth for the bench and for shadows. You can't see the difference at that size, but the graphics card can
import base64
b2,b3=[base64.b64encode(open(f,"rb").read()).decode() for f in("L2.bin","L3.bin")]
r("function hpInit(g,A){","const HPL={a:'"+b2+"',b:'"+b3+"'};['a','b'].forEach(k=>{const s=atob(HPL[k]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);HPL[k]=new Uint16Array(u.buffer);});\nfunction hpInit(g,A){")
r("fcCat(D.mesh.subarray(M.nv*M.st),new Uint16Array(FCD.ti))","fcCat(fcCat(fcCat(D.mesh.subarray(M.nv*M.st),new Uint16Array(FCD.ti)),HPL.a),HPL.b)")
r("(r<10&&d<(g.hq&&!g.lv&&!g.lap?46:g.hq&&!g.lap?28:16)?near:far).push(r);}h.list=[near,far];}","if(r<10&&d<(g.hq&&!g.lv&&!g.lap?46:g.hq&&!g.lap?28:16)){near.push(r);continue;}/* how much of the picture he fills, head to toe */const z9=6.5/(d*tf),pl=r<10;(z9>(pl?g.lap?.36:.20:.30)?far:z9>(pl?.13:.23)?l2:l3).push(r);}h.list=[near,far,l2,l3];}")
r("const E=g.eye,A=ARC,near=[],far=[];for(let r=0;r<h.n;r++){","const E=g.eye,A=ARC,near=[],far=[],l2=[],l3=[],tf=2*Math.tan((g.fov||.45)/2);for(let r=0;r<h.n;r++){")
r("const [nr,fa]=h.list;if(mode===0){go(nr,M.i0,0);if(g.hq)go(nr,FCD.ti.length,M.i0+M.i1);go(fa,M.i1,M.i0);}else go(","const [nr,fa,m2=[],m3=[]]=h.list,o2=M.i0+M.i1+FCD.ti.length,n2=HPL.a.length;if(mode===0){go(nr,M.i0,0);if(g.hq)go(nr,FCD.ti.length,M.i0+M.i1);go(fa,M.i1,M.i0);go(m2,n2,o2);go(m3,HPL.b.length,o2+n2);}else go(")
r("?nr.concat(fa):nr.concat(fa).filter(r=>r<(all?12:10)),M.i1,M.i0);}","?nr.concat(fa,m2,m3):nr.concat(fa,m2,m3).filter(r=>r<(all?12:10)),...(g.lap?[HPL.b.length,o2+n2]:[n2,o2]));}")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok lens")
