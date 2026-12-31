# v144: the dips. No more repainting every jersey at a sub, no backs of players painted, no waiting on the chip, a lot less garbage
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("function arcRedress(){",open("/home/claude/fo/swift.js").read()+"function arcRedress(){")
# ---- 1. subs
r("const j=g.tex(hpJerseys(A,g.hp.jw));g.gl.deleteTexture(g.hp.jer);g.hp.jer=j;ksDress(g,A);hpKits(g,A);","const j=g.tex(hpJerseys(A,g.hp.jw));g.gl.deleteTexture(g.hp.jer);g.hp.jer=j;g.hp.jcQ=null;jcMark(A,g.hp);ksDress(g,A);hpKits(g,A);")
r("if(!g)return;try{const t=g.tex(g3Jerseys(A));","if(!g)return;if(g.hp&&jcQueue(g,A)){hpKits(g,A);g.fade=Math.max(g.fade||0,1.1);return;}try{const t=g.tex(g3Jerseys(A));")
r("if(h.sho)g.gl.deleteTexture(h.sho);h.sho=t;}","if(h.sho)g.gl.deleteTexture(h.sho);h.sho=t;kcMark(A,h);}")
r("h.jer=g.tex(hpJerseys(A,h.jw));","h.jer=g.tex(hpJerseys(A,h.jw));jcMark(A,h);")
r("const t=g.tex(hpJerseys(A,h.jw));gl.deleteTexture(h.jer);h.jer=t;","const t=g.tex(hpJerseys(A,h.jw));gl.deleteTexture(h.jer);h.jer=t;h.jcW=null;h.jcQ=null;jcMark(A,h);")
r("if(UI.hpOff){A.gl.hp=null;","if(UI.hpOff){A.gl.hp=null;if(A.gl.jerD){A.gl.jerD=0;const t9=A.gl.tex(g3Jerseys(A));A.gl.gl.deleteTexture(A.gl.jer);A.gl.jer=t9;}")
r(" g.dt=dt;g.t+=dt;if(dt>0)gvTick(g);"," g.dt=dt;g.t+=dt;if(dt>0)gvTick(g);jcTick(g);")
# ---- 2. never ask the chip a question mid-frame
r("const cull=gl.isEnabled(gl.CULL_FACE);if(cull)gl.disable(gl.CULL_FACE);","")
r(" if(cull)gl.enable(gl.CULL_FACE);gl.bindVertexArray(null);}"," gl.bindVertexArray(null);}")
# ---- 3. the far side of a player is never seen
r("gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,fcCat(fcCat(fcCat(D.mesh.subarray(M.nv*M.st),new Uint16Array(FCD.ti)),HPL.a),HPL.b),gl.STATIC_DRAW);","{const ix9=new Uint16Array(fcCat(fcCat(fcCat(D.mesh.subarray(M.nv*M.st),new Uint16Array(FCD.ti)),HPL.a),HPL.b).buffer);h.cut=hpSplit(D,M,ix9);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,ix9,gl.STATIC_DRAW);}")
r("if(mode===0){go(nr,M.i0,0);if(g.hq)go(nr,FCD.ti.length,M.i0+M.i1);go(fa,M.i1,M.i0);go(m2,n2,o2);go(m3,HPL.b.length,o2+n2);}","if(mode===0){const cl9=g.rp||ARC&&(ARC.show||ARC.cc||ARC.cu),two=(L,n,o,c)=>{if(!L.length)return;gl.enable(gl.CULL_FACE);go(L,c,o);gl.disable(gl.CULL_FACE);gl.drawElementsInstanced(gl.TRIANGLES,n-c,gl.UNSIGNED_SHORT,(o+c)*2,L.length);},one=(L,n,o)=>{if(!L.length)return;gl.enable(gl.CULL_FACE);go(L,n,o);gl.disable(gl.CULL_FACE);};two(nr,M.i0,0,h.cut[0]);if(g.hq)go(nr,FCD.ti.length,M.i0+M.i1);two(fa,M.i1,M.i0,h.cut[1]);if(cl9)two(m2,n2,o2,h.cut[2]);else one(m2,n2,o2);one(m3,HPL.b.length,o2+n2);}")
# a man that small on the screen looks the same with fewer triangles
r("z9>(pl?g.lap?.36:.20:.30)?far:z9>(pl?.13:.23)?l2:l3","z9>(pl?g.lap?g.rp||A.cc?.60:.40:.20:.30)?far:z9>(pl?g.lap&&!A.show?g.rp||A.cc?.24:.44:.13:.23)?l2:l3")
# ---- 4. thin things (net, chairs, rim) from across the arena
r("g.dyn=ivao(g3Mesh(12,3),g.inst,true);","g.dyn=ivao(g3Mesh(12,3),g.inst,true);g.dyl=ivao(g3Mesh(7,1),g.inst.subarray(0,16),true);gl.bindBuffer(gl.ARRAY_BUFFER,g.dyl.ib);gl.bufferData(gl.ARRAY_BUFFER,g.inst.byteLength,gl.DYNAMIC_DRAW);")
r("gl.bindBuffer(gl.ARRAY_BUFFER,g.dyn.ib);gl.bufferSubData(gl.ARRAY_BUFFER,0,g.inst.subarray(nP*16,g.n*16));DI(g.n-nP);}else DI(g.n);","const M9=g.lap&&!g.rp&&!A.show&&!A.cc?g.dyl:g.dyn;gl.bindBuffer(gl.ARRAY_BUFFER,M9.ib);gl.bufferSubData(gl.ARRAY_BUFFER,0,g.inst.subarray(nP*16,g.n*16));gl.bindVertexArray(M9.vao);gl.drawElementsInstanced(gl.TRIANGLES,M9.n,gl.UNSIGNED_SHORT,0,g.n-nP);}else DI(g.n);")
# ---- 5. soft shadows: same five looks, one turn of the wheel instead of five
r("int N9=uShOn>.8?10:5;","if(uShOn<.8){float c=cos(a),e=sin(a);r*=.5;mat2 m=mat2(c,e,-e,c);vec2 k=vec2(.00083,.00125)*r;float z=q.z-.0009;return (texture(uShT,vec3(q.xy+m*vec2(.01921,.31564)*k,z))+texture(uShT,vec3(q.xy+m*vec2(-.09935,-.53864)*k,z))+texture(uShT,vec3(q.xy+m*vec2(.21165,.67469)*k,z))+texture(uShT,vec3(q.xy+m*vec2(-.34541,-.76203)*k,z))+texture(uShT,vec3(q.xy+m*vec2(.49357,.81018)*k,z)))*.2;}int N9=uShOn>.8?10:5;")
# ---- 7. replays and close-ups on a laptop: same light setup as live play, and their own sharpness so a slow replay doesn't blur the game after it
r("const L9=g.lap&&!g.rp&&!(ARC&&ARC.show)","const L9=g.lap,sh9=ARC&&ARC.show")
r("L9?gl.COLOR_BUFFER_BIT:gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT","L9&&!sh9?gl.COLOR_BUFFER_BIT:gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT")
r("gl.uniform1i(u.uS,0);gl.uniform1i(u.uB,1);tx(0,t.rs.t);","gl.uniform1i(u.uS,0);gl.uniform1i(u.uB,1);tx(0,RT);")
r("if(!g.lo&&!(g.lap&&lkC()&&!A.show&&!g.rp)){ip(1)","if(!g.lo&&!(g.lap&&lkC()&&!A.show)){ip(1)")
r("if(!gvOn()){if(G.n)gvSet(g,0);g.ft=[];return;}","if(!gvOn()){if(G.n)gvSet(g,0);g.ft=[];return;}const cz=!(g.lap&&ARC)?0:ARC.show?2:g.rp||ARC.cc&&ARC.cc.k==='sq'?1:0;if(cz!==(G.cz||0)){const L=G.L9||(G.L9=[]),o=G.cz||0;L[o]=[G.n,G.cap];G.cz=cz;const z=L[cz]||[0,0];G.cap=z[1];G.t0=null;G.up=0;gvSet(g,Math.max(cz,z[0]));return;}")
r('lsSet("hdLvl",String(n));','if(!G.cz)lsSet("hdLvl",String(n));')
r("&&G.n>0&&G.hold<=0)","&&G.n>(G.cz||0)&&G.hold<=0)")
r("G.cap=UI.gvCap=m;","G.cap=m;if(!G.cz)UI.gvCap=m;")
# ---- 6. garbage
r("nl:(a,b,t)=>{const s=a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3]<0?-1:1,o=[0,1,2,3].map(i=>a[i]*(1-t)+s*b[i]*t),l=Math.hypot(...o)||1;return o.map(v=>v/l);}","nl:(a,b,t)=>{const s=a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3]<0?-1:1,u=1-t,x=a[0]*u+s*b[0]*t,y=a[1]*u+s*b[1]*t,z=a[2]*u+s*b[2]*t,w=a[3]*u+s*b[3]*t,l=Math.sqrt(x*x+y*y+z*z+w*w)||1;return [x/l,y/l,z/l,w/l];}")
i=s.index("function hpFK(P,st,from){");j=s.index("\n",i)
s=s[:i]+"""function hpFK(P,st,from){const {NB,par}=HP,sp=st.sp,off=sp?sp.off:HP.off,G=st.G,X=st.X,Q=P.q;let Z=st.fk9;if(!Z){Z=st.fk9={G:[],X:[]};for(let i=0;i<NB;i++){Z.G.push([0,0,0,1]);Z.X.push([0,0,0]);}}
 for(let i=from||0;i<NB;i++){const j=i*4;let x=Q[j],y=Q[j+1],z=Q[j+2],w=Q[j+3];const l=Math.sqrt(x*x+y*y+z*z+w*w)||1,p=par[i],g=Z.G[i],o=Z.X[i];x/=l;y/=l;z/=l;w/=l;
  if(p<0){g[0]=x;g[1]=y;g[2]=z;g[3]=w;const h=P.h;if(sp){o[0]=h[0]*sp.lL;o[1]=.85*sp.ft+(h[1]-.85)*sp.lL;o[2]=h[2]*sp.lL;}else{o[0]=h[0];o[1]=h[1];o[2]=h[2];}}
  else{const a=G[p],a0=a[0],a1=a[1],a2=a[2],a3=a[3],b=X[p],v=off[i],v0=v[0],v1=v[1],v2=v[2],e=2*(a1*v2-a2*v1),f=2*(a2*v0-a0*v2),m=2*(a0*v1-a1*v0),X0=b[0],X1=b[1],X2=b[2];g[0]=a3*x+a0*w+a1*z-a2*y;g[1]=a3*y-a0*z+a1*w+a2*x;g[2]=a3*z+a0*y-a1*x+a2*w;g[3]=a3*w-a0*x-a1*y-a2*z;o[0]=X0+(v0+a3*e+a1*m-a2*f);o[1]=X1+(v1+a3*f+a2*e-a0*m);o[2]=X2+(v2+a3*m+a0*f-a1*e);}
  G[i]=g;X[i]=o;}}"""+s[j:]
# the arm and leg math, same answers with fewer throwaway lists
r("a=sp?{...AR[S],l1:AR[S].l1*sp.aL,l2:AR[S].l2*sp.aL}:AR[S],G=st.G","a=sp?sp['ar'+S]||(sp['ar'+S]={...AR[S],l1:AR[S].l1*sp.aL,l2:AR[S].l2*sp.aL}):AR[S],G=st.G")
r("v=v.map(q=>q/d);const ca=","v[0]/=d;v[1]/=d;v[2]/=d;const ca=",2)
r("E=g3V.add(v.map(q=>q*a.l1*ca),p,a.l1*Math.sqrt(1-ca*ca)),F=g3V.sub(v.map(q=>q*dm),E);","m0=a.l1*ca,E=g3V.add([v[0]*m0,v[1]*m0,v[2]*m0],p,a.l1*Math.sqrt(1-ca*ca)),F=[v[0]*dm-E[0],v[1]*dm-E[1],v[2]*dm-E[2]];")
r("const E=g3V.add(v.map(q=>q*l1*ca),p,l1*Math.sqrt(1-ca*ca)),F=g3V.sub(v.map(q=>q*dm),E),to=(a,b)=>{a=g3V.nrm(a);b=g3V.nrm(b);const c=g3V.crs(a,b),w=1+a[0]*b[0]+a[1]*b[1]+a[2]*b[2],l=Math.hypot(...c,w)||1;return [c[0]/l,c[1]/l,c[2]/l,w/l];};","const m0=l1*ca,E=g3V.add([v[0]*m0,v[1]*m0,v[2]*m0],p,l1*Math.sqrt(1-ca*ca)),F=[v[0]*dm-E[0],v[1]*dm-E[1],v[2]*dm-E[2]];")
r("G[h]=HQ.mul(to(g3V.sub(K,H),E),G[h]);G[k]=HQ.mul(to(g3V.sub(A,K),F),G[k]);","G[h]=HQ.mul(hpTo(K,H,E),G[h]);G[k]=HQ.mul(hpTo(A,K,F),G[k]);")
r("/* keep the ankle where it was when the hips move */","""/* the turn that takes the line from p to o onto b */
function hpTo(o,p,b){let ax=o[0]-p[0],ay=o[1]-p[1],az=o[2]-p[2],bx=b[0],by=b[1],bz=b[2];const la=Math.sqrt(ax*ax+ay*ay+az*az)||1,lb=Math.sqrt(bx*bx+by*by+bz*bz)||1;ax/=la;ay/=la;az/=la;bx/=lb;by/=lb;bz/=lb;const x=ay*bz-az*by,y=az*bx-ax*bz,z=ax*by-ay*bx,w=1+ax*bx+ay*by+az*bz,l=Math.sqrt(x*x+y*y+z*z+w*w)||1;return [x/l,y/l,z/l,w/l];}
/* keep the ankle where it was when the hips move */""")
r("const [x,y,z,w]=st.G[i],X=st.X[i],h=HP.head[i];","const G9=st.G[i],x=G9[0],y=G9[1],z=G9[2],w=G9[3],X=st.X[i],h=HP.head[i];")
r("const P=[[x-r,z-rz,0,0],[x+r,z-rz,1,0],[x+r,z+rz,1,1],[x-r,z+rz,0,1]];let o=n*54;for(const i of[0,1,2,0,2,3]){const p=P[i];D[o]=p[0];D[o+1]=y;D[o+2]=p[1];D[o+3]=p[2];D[o+4]=p[3];","let o=n*54;for(let i=0;i<6;i++){const u=i===1||i===2||i===4?1:0,v=i===2||i===4||i===5?1:0;D[o]=u?x+r:x-r;D[o+1]=y;D[o+2]=v?z+rz:z-rz;D[o+3]=u;D[o+4]=v;")
r("const g3V={","""/* the built-in one makes garbage and Safari doesn't speed it up */
Math.hypot=(h0=>function(a,b,c,d){const n=arguments.length;return n===2?Math.sqrt(a*a+b*b):n===3?Math.sqrt(a*a+b*b+c*c):n===4?Math.sqrt(a*a+b*b+c*c+d*d):h0.apply(Math,arguments);})(Math.hypot);
const g3V={""")
r('const lkDesk=()=>{try{return matchMedia("(hover:hover) and (pointer:fine)").matches;}catch(e){return false;}};','let lkDq=null;const lkDesk=()=>{try{return (lkDq||(lkDq=matchMedia("(hover:hover) and (pointer:fine)"))).matches;}catch(e){return false;}};')
open(P,"w").write(s);print("swift ok")
