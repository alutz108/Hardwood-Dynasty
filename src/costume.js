/* ============ the costume shop: mascots sculpted as one soft shape, with real fur, and the cheer squad's skirts and poms ============
   A costume is described as a handful of soft forms melted together, then skinned over with triangles once when the game loads.
   It hangs on the same bones as the players. All of it is our own design. */
const CS_TAU=6.283185307,csMix=(a,b,t)=>a+(b-a)*t,csCol=(a,b,t)=>a.map((v,i)=>v+((b[i]===undefined?v:b[i])-v)*t),csN=v=>{const l=Math.hypot(v[0],v[1],v[2])||1;return [v[0]/l,v[1]/l,v[2]/l];},csX=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const csFrame=(d,n)=>{const z=csN(d);let x=csX(n||(Math.abs(z[1])>.9?[1,0,0]:[0,1,0]),z);if(Math.hypot(...x)<1e-4)x=csX([0,.3,1],z);x=csN(x);return [x,csX(z,x),z];};
class CsF{constructor(k){this.k=k||.12;this.a=[];this.s=[];this.p=[];}
 _(L,t,k,c,v){L.push({t,k:k===undefined?this.k:k,c,v});return this;}
 e(c,r,col,k){return this._(this.a,0,k,col,[...c,...(r.length?r:[r,r,r])]);}
 c(a,ra,b,rb,col,k){return this._(this.a,1,k,col,[...a,ra,...b,rb]);}
 /* a flat leaf of an ellipsoid lying from a to b */l(a,b,w,h,col,k,n,L){const F=csFrame([b[0]-a[0],b[1]-a[1],b[2]-a[2]],n),q=[(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2],l=Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2])/2;return this._(L||this.a,2,k,col,[...q,w,h,l,...F[0],...F[1],...F[2]]);}
 se(c,r,col,k){return this._(this.s,0,k===undefined?.05:k,col,[...c,...(r.length?r:[r,r,r])]);}
 sc(a,ra,b,rb,col,k){return this._(this.s,1,k===undefined?.05:k,col,[...a,ra,...b,rb]);}
 sl(a,b,w,h,col,k,n){return this.l(a,b,w,h,col,k===undefined?.05:k,n,this.s);}
 /* cut below (d=1) or above (d=-1) a height */sy(y,d,col,k){return this._(this.s,3,k===undefined?.04:k,col,[y,d]);}
 pe(c,r,col,s){return this._(this.p,0,s||.06,col,[...c,...(r.length?r:[r,r,r])]);}
 pc(a,ra,b,rb,col,s){return this._(this.p,1,s||.05,col,[...a,ra,...b,rb]);}
 pl(a,b,w,h,col,s,n){return this.l(a,b,w,h,col,s||.05,n,this.p);}
 pf(f){this.p.push({f});return this;}
 d1(q,x,y,z){const v=q.v;if(q.t===0){const X=x-v[0],Y=y-v[1],Z=z-v[2],a=X/v[3],b=Y/v[4],c=Z/v[5],k0=Math.sqrt(a*a+b*b+c*c);if(k0<1e-5)return -Math.min(v[3],v[4],v[5]);const A=a/v[3],B=b/v[4],C=c/v[5];return k0*(k0-1)/Math.sqrt(A*A+B*B+C*C);}
  if(q.t===1){const bx=v[4]-v[0],by=v[5]-v[1],bz=v[6]-v[2],px=x-v[0],py=y-v[1],pz=z-v[2],h=Math.max(0,Math.min(1,(px*bx+py*by+pz*bz)/(bx*bx+by*by+bz*bz+1e-9))),X=px-bx*h,Y=py-by*h,Z=pz-bz*h;return Math.sqrt(X*X+Y*Y+Z*Z)-(v[3]+(v[7]-v[3])*h);}
  if(q.t===2){const X=x-v[0],Y=y-v[1],Z=z-v[2],p=X*v[6]+Y*v[7]+Z*v[8],r=X*v[9]+Y*v[10]+Z*v[11],s=X*v[12]+Y*v[13]+Z*v[14],a=p/v[3],b=r/v[4],c=s/v[5],k0=Math.sqrt(a*a+b*b+c*c);if(k0<1e-5)return -Math.min(v[3],v[4],v[5]);const A=a/v[3],B=b/v[4],C=c/v[5];return k0*(k0-1)/Math.sqrt(A*A+B*B+C*C);}
  return (v[0]-y)*v[1];}
 d(x,y,z){let d=1e9;const a=this.a,s=this.s;for(let i=0;i<a.length;i++){const q=a[i],e=this.d1(q,x,y,z),k=q.k;if(d>1e8){d=e;continue;}const h=k-Math.abs(d-e);d=Math.min(d,e)-(h>0&&k>0?h*h/(4*k):0);}
  for(let i=0;i<s.length;i++){const q=s[i],e=-this.d1(q,x,y,z),k=q.k,h=k-Math.abs(d-e);d=Math.max(d,e)+(h>0&&k>0?h*h/(4*k):0);}return d;}
 col(x,y,z){let W=0,C=[0,0,0,0];for(const q of this.a){const e=this.d1(q,x,y,z),w=Math.exp(-Math.max(e,-.02)*(q.k>.3?16:34)/(this.u||1));W+=w;for(let i=0;i<4;i++)C[i]+=w*(q.c[i]===undefined?.35:q.c[i]);}C=C.map(v=>v/(W||1));
  for(const q of this.p){if(q.f){C=q.f(x,y,z,C)||C;continue;}const e=this.d1(q,x,y,z),t=clamp(.5-e/q.k*.5,0,1);if(t>0)C=csCol(C,q.c,t*t*(3-2*t));}
  for(const q of this.s)if(q.c){const e=this.d1(q,x,y,z),t=clamp(1-(e-(q.pd||0))/(.035*(this.u||1)),0,1);if(t>0)C=csCol(C,q.c,t);}return C;}
 box(){const L=[1e9,1e9,1e9],H=[-1e9,-1e9,-1e9];for(const q of this.a){const v=q.v;const P=q.t===1?[[v[0],v[1],v[2],v[3]],[v[4],v[5],v[6],v[7]]]:q.t===2?[0,1,2].flatMap(j=>{const r=v[3+j],n=[v[6+j*3],v[7+j*3],v[8+j*3]];return [-1,1].map(e=>[v[0]+n[0]*r*e,v[1]+n[1]*r*e,v[2]+n[2]*r*e,Math.min(v[3],v[4])]);}):null;if(P)P.forEach(p=>{for(let i=0;i<3;i++){L[i]=Math.min(L[i],p[i]-p[3]);H[i]=Math.max(H[i],p[i]+p[3]);}});else for(let i=0;i<3;i++){L[i]=Math.min(L[i],v[i]-v[3+i]);H[i]=Math.max(H[i],v[i]+v[3+i]);}}return [L,H];}}
/* the pile of triangles a costume ends up as */
class CsB{constructor(){this.v=[];this.f=[];this.o=[];this.n=0;this.X=p=>p;this.Z=1;this.w=null;}
 vert(p,n,c,m,a,b){const q=this.X(p),w=this.w(q);this.v.push(q[0],q[1],q[2],n[0],n[1],n[2],c[0],c[1],c[2],m,a||0,b||0,...w);return this.n++;}
 tri(m,a,b,c){(m===0||m===10?this.f:this.o).push(a,b,c);}
 /* melt the forms, skin them over */
 melt(F,cell,m){const [L,H]=F.box(),pd=cell*2.2,N=[0,1,2].map(i=>Math.ceil((H[i]-L[i]+pd*2)/cell)+1),O=L.map(v=>v-pd),nx=N[0],ny=N[1],nz=N[2],V=new Float32Array(nx*ny*nz),B=4,at=(i,j,k)=>i+nx*(j+ny*k),hd=cell*B*.87*1.5+.02;
  for(let k0=0;k0<nz;k0+=B)for(let j0=0;j0<ny;j0+=B)for(let i0=0;i0<nx;i0+=B){const d=F.d(O[0]+(i0+B/2-.5)*cell,O[1]+(j0+B/2-.5)*cell,O[2]+(k0+B/2-.5)*cell),far=Math.abs(d)>hd+cell*B;for(let k=k0;k<Math.min(nz,k0+B);k++)for(let j=j0;j<Math.min(ny,j0+B);j++)for(let i=i0;i<Math.min(nx,i0+B);i++)V[at(i,j,k)]=far?d:F.d(O[0]+i*cell,O[1]+j*cell,O[2]+k*cell);}
  const id=new Int32Array(nx*ny*nz).fill(-1),h=cell*.4,gr=(x,y,z)=>csN([F.d(x+h,y,z)-F.d(x-h,y,z),F.d(x,y+h,z)-F.d(x,y-h,z),F.d(x,y,z+h)-F.d(x,y,z-h)]),E=[[0,1],[0,2],[0,4],[1,3],[1,5],[2,3],[2,6],[3,7],[4,5],[4,6],[5,7],[6,7]];
  for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){const c=[];let s=0;for(let q=0;q<8;q++){const v=V[at(i+(q&1),j+(q>>1&1),k+(q>>2&1))];c.push(v);if(v<0)s|=1<<q;}if(s===0||s===255)continue;let x=0,y=0,z=0,n=0;for(const [a,b] of E){if((c[a]<0)===(c[b]<0))continue;const t=c[a]/(c[a]-c[b]);x+=(a&1)+((b&1)-(a&1))*t;y+=(a>>1&1)+((b>>1&1)-(a>>1&1))*t;z+=(a>>2&1)+((b>>2&1)-(a>>2&1))*t;n++;}
   let p=[O[0]+(i+x/n)*cell,O[1]+(j+y/n)*cell,O[2]+(k+z/n)*cell];const g=gr(...p),d=clamp(F.d(...p),-cell*.5,cell*.5);p=[p[0]-g[0]*d*.8,p[1]-g[1]*d*.8,p[2]-g[2]*d*.8];const C=F.col(...p);id[at(i,j,k)]=this.vert(p,gr(...p),C,m,C[3]);}
  for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const a=V[at(i,j,k)]<0;const q=(A,B,C,D,f)=>{if(A<0||B<0||C<0||D<0)return;if(f){this.tri(m,A,B,C);this.tri(m,A,C,D);}else{this.tri(m,A,C,B);this.tri(m,A,D,C);}};
   if(a!==V[at(i+1,j,k)]<0)q(id[at(i,j-1,k-1)],id[at(i,j,k-1)],id[at(i,j,k)],id[at(i,j-1,k)],a);if(a!==V[at(i,j+1,k)]<0)q(id[at(i-1,j,k-1)],id[at(i-1,j,k)],id[at(i,j,k)],id[at(i,j,k-1)],a);if(a!==V[at(i,j,k+1)]<0)q(id[at(i-1,j-1,k)],id[at(i,j-1,k)],id[at(i,j,k)],id[at(i-1,j,k)],a);}return this;}
 /* a tube through points [x,y,z,r] */
 tube(P,col,m,n=10){const R=[],D=P.map((p,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(P.length-1,i+1)];return csN([b[0]-a[0],b[1]-a[1],b[2]-a[2]]);});let u=csFrame(D[0])[0];P.forEach((p,i)=>{const d=D[i],k=u[0]*d[0]+u[1]*d[1]+u[2]*d[2];u=csN([u[0]-d[0]*k,u[1]-d[1]*k,u[2]-d[2]*k]);const w=csX(d,u),r=[],C=Array.isArray(col[0])?col[i%col.length]:col;for(let j=0;j<n;j++){const a=j/n*CS_TAU,c=Math.cos(a),s=Math.sin(a),N=[u[0]*c+w[0]*s,u[1]*c+w[1]*s,u[2]*c+w[2]*s];r.push(this.vert([p[0]+N[0]*p[3],p[1]+N[1]*p[3],p[2]+N[2]*p[3]],N,C,m,C[3]||0));}R.push(r);});
  for(let i=0;i<R.length-1;i++)for(let j=0;j<n;j++){const a=R[i][j],b=R[i][(j+1)%n],c=R[i+1][(j+1)%n],d=R[i+1][j];this.tri(m,a,b,c);this.tri(m,a,c,d);}
  [[0,-1],[P.length-1,1]].forEach(([i,e])=>{const p=P[i],d=D[i],C=Array.isArray(col[0])?col[i%col.length]:col,t=this.vert([p[0]+d[0]*e*p[3]*.8,p[1]+d[1]*e*p[3]*.8,p[2]+d[2]*e*p[3]*.8],[d[0]*e,d[1]*e,d[2]*e],C,m,0);for(let j=0;j<n;j++){const a=R[i][j],b=R[i][(j+1)%n];e>0?this.tri(m,a,b,t):this.tri(m,b,a,t);}});return this;}
 /* a round thing; cap <1 leaves only the part near its pole */
 ball(c,r,col,m,o={}){const F=o.f||[[1,0,0],[0,1,0],[0,0,1]],nu=o.nu||20,nv=o.nv||12,R=r.length?r:[r,r,r],T=(o.cap||1)*Math.PI,G=[];for(let i=0;i<=nv;i++){const t=i/nv*T,g=[];for(let j=0;j<=nu;j++){const a=j/nu*CS_TAU,l=[Math.sin(t)*Math.cos(a),Math.sin(t)*Math.sin(a),Math.cos(t)],q=l.map((v,k)=>v*R[k]),nn=l.map((v,k)=>v/R[k]),W=v=>[0,1,2].map(k=>F[0][k]*v[0]+F[1][k]*v[1]+F[2][k]*v[2]),p=W(q);g.push(this.vert([c[0]+p[0],c[1]+p[1],c[2]+p[2]],csN(W(nn)),typeof col==="function"?col(l):col,m,o.uv?l[0]*(l[2]>0?1:9):(col[3]||0),l[1]));}G.push(g);}
  for(let i=0;i<nv;i++)for(let j=0;j<nu;j++){const a=G[i][j],b=G[i][j+1],d=G[i+1][j],e=G[i+1][j+1];this.tri(m,a,d,e);this.tri(m,a,e,b);}return this;}
 leaf(a,b,w,h,col,m,n){const d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]];return this.ball([(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2],[w,h,Math.hypot(...d)/2],col,m,{f:csFrame(d,n),nu:12,nv:8});}
 /* spun on a wheel: profile [r,y], then bent by q */
 spin(P,c,col,m,q,sz=1){const n=36,R=[];P.forEach((p,i)=>{const r=[];for(let j=0;j<=n;j++){const a=j/n*CS_TAU;let v=[Math.cos(a)*p[0],p[1],Math.sin(a)*p[0]*sz];if(q)v=q(v,a,i);r.push([c[0]+v[0],c[1]+v[1],c[2]+v[2]]);}R.push(r);});const I=R.map((r,i)=>r.map((p,j)=>{const a=R[Math.max(0,i-1)][j],b=R[Math.min(R.length-1,i+1)][j],e=r[(j+1)%n],f=r[(j-1+n)%n],N=csN(csX([b[0]-a[0],b[1]-a[1],b[2]-a[2]],[e[0]-f[0],e[1]-f[1],e[2]-f[2]])),C=typeof col==="function"?col(i,j/n):col;return this.vert(p,N,C,m,C[3]||0);}));for(let i=0;i<R.length-1;i++)for(let j=0;j<n;j++){const a=I[i][j],b=I[i][j+1],d=I[i+1][j],e=I[i+1][j+1];this.tri(m,a,d,e);this.tri(m,a,e,b);}return this;}}
const csTwo=f=>{f(1);f(-1);};
/* which bones pull on a point: the nearest few, by how near */
function csWt(L,p9){const H=HP.head,I=HP.BI,S=L.map(([a,b,m])=>[I[a],H[I[a]],H[I[b]],m||1]);return p=>{const W=S.map(([i,a,b,m])=>{const d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],q=[p[0]-a[0],p[1]-a[1],p[2]-a[2]],t=clamp((q[0]*d[0]+q[1]*d[1]+q[2]*d[2])/(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]+1e-6),0,1),e=Math.hypot(q[0]-d[0]*t,q[1]-d[1]*t,q[2]-d[2]*t);return [i,m/Math.pow(e+.25,p9||5)];}).sort((a,b)=>b[1]-a[1]).slice(0,4);while(W.length<4)W.push([0,0]);const s=W.reduce((a,b)=>a+b[1],0);return [...W.map(w=>w[0]),...W.map(w=>w[1]/s)];};}
const csRig=i=>()=>[i,0,0,0,1,0,0,0];
/* materials: 0 fur 1 foam 2 eye 3 shirt 4 cloth 5 metal 6 inside of a mouth 7 basketball 8 scales 9 rubber, shiny 10 pom strands */
const CSK={white:[.95,.95,.93],bk:[.035,.035,.04],pk:[.90,.46,.50],mouth:[.30,.035,.05],tong:[.88,.32,.36],og:[.97,.58,.08],horn:[.88,.80,.60],ivory:[.97,.95,.86],gold:[.90,.68,.20],steel:[.72,.75,.80],skin:[.93,.69,.52]};
