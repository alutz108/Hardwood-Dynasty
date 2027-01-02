/* ============ at the line: everybody stands up straight and waits. They get low when the shooter starts his motion ============ */
function ftEasy(q){const A=ARC,F=A&&A.ft;return !!(F&&F.q!==q&&F.ph==="set"&&!A.aDown&&!(A.cpuShoot>0)&&!A.ball.shot&&!A.ball.free);}
function ftLook(q){const F=ARC.ft;return F.lane.indexOf(q)>=0&&(q.i+q.team)%3===0?[rimOf(F.q.team),25]:[F.q.rx===undefined?F.q.x:F.q.rx,F.q.ry===undefined?F.q.y:F.q.ry];}
/* the basket stand: a padded base on the floor behind the baseline, a padded post, and a steel arm that bends at the top and carries the board */
function kStand(g,Q,hc,sd){const x=RIMX[sd],d=sd?1:-1,l=dot3(hc),pad=hc.map(v=>(v*.95+l*.05)*.74+.02),st=[.80,.81,.83],W=(u,y,z)=>[x+d*u,y,25+z],cl=(c,k)=>c.map(v=>v*k);
 /* a box from eight corners: P[0..3] the near face going around, P[4..7] the far face */const box=(P,c,k)=>{const f=[[0,1,2,3],[5,4,7,6],[4,0,3,7],[1,5,6,2],[3,2,6,7],[4,5,1,0]];f.forEach((i,n)=>{const a=P[i[0]],b=P[i[1]],e=P[i[3]],N=g3V.nrm(g3V.crs(g3V.sub(b,a),g3V.sub(e,a))),m=[0,1,2].map(j=>P.reduce((s,p)=>s+p[j],0)/8),o=[0,1,2].map(j=>(P[i[0]][j]+P[i[2]][j])/2-m[j]),s=o[0]*N[0]+o[1]*N[1]+o[2]*N[2]<0?-1:1,ny=N[1]*s,nz=N[2]*s,nx=N[0]*s;Q(P[i[0]],P[i[1]],P[i[2]],P[i[3]],cl(c,(k||1)*(.66+.36*Math.max(0,ny)-.22*Math.max(0,-ny)+.16*nz-.05*nx)));});};
 const B=(u0,u1,y0,y1,w0,w1,c,k)=>box([W(u0,y0,-w0),W(u0,y0,w0),W(u0,y1,w1),W(u0,y1,-w1),W(u1,y0,-w0),W(u1,y0,w0),W(u1,y1,w1),W(u1,y1,-w1)],c,k);
 /* base: a kick strip, the padded body, a sloped front */B(9.3,16.4,.03,.28,2.05,2.05,[.07,.075,.085]);B(9.9,16.2,.28,3.05,1.95,1.95,pad);box([W(9.35,.28,-1.95),W(9.35,.28,1.95),W(9.72,3.0,1.90),W(9.72,3.0,-1.90),W(9.95,.28,-1.95),W(9.95,.28,1.95),W(9.95,3.05,1.95),W(9.95,3.05,-1.95)],pad,1.06);
 /* post */box([W(10.0,3.05,-.72),W(10.0,3.05,.72),W(10.25,8.9,.56),W(10.25,8.9,-.56),W(11.8,3.05,-.72),W(11.8,3.05,.72),W(11.45,8.9,.56),W(11.45,8.9,-.56)],pad,1.03);
 B(10.45,11.25,8.9,9.7,.42,.42,st,.62);
 /* arm: out to the board, and down behind */const A=(a,b,h0,h1,w0,w1,k)=>box([W(a[0],a[1]-h0,-w0),W(a[0],a[1]-h0,w0),W(a[0],a[1]+h0,w0),W(a[0],a[1]+h0,-w0),W(b[0],b[1]-h1,-w1),W(b[0],b[1]-h1,w1),W(b[0],b[1]+h1,w1),W(b[0],b[1]+h1,-w1)],st,k);
 A([1.55,10.75],[10.9,10.55],.36,.60,.34,.46,1.05);A([10.9,10.55],[16.1,8.1],.60,.42,.46,.40,1);
 [-1.2,1.2].forEach(z=>box([W(15.3,3.0,z-.14),W(15.3,3.0,z+.14),W(15.6,3.0,z+.14),W(15.6,3.0,z-.14),W(15.2,8.3,z*.25-.12),W(15.2,8.3,z*.25+.12),W(15.5,8.3,z*.25+.12),W(15.5,8.3,z*.25-.12)],st,.55));}
const dot3=c=>c[0]*.3+c[1]*.59+c[2]*.11;
