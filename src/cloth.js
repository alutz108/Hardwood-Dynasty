/* ============ cloth: the shorts and the jersey tail trail behind the legs, settle, and lift on a landing ============ */
function clTick(g){const h=g.hp,A=ARC,dt=Math.min(.05,g.dt||0);if(!h||!HP||g.rp||!(dt>.0005))return;const near=h.list?h.list[0]:null;if(!h.cl)h.cl=[];const B=HP.BI,bn=[B.LeftUpLeg,B.RightUpLeg],n=Math.min(h.n,10),pt=[[1.7,7,.3],[-1.7,7,.3]];
 for(let r=0;r<n;r++){const S=h.cl[r]||(h.cl[r]=[{o:[0,0,0],v:[0,0,0]},{o:[0,0,0],v:[0,0,0]}]);for(let s=0;s<2;s++){const C=S[s],i=r*372+bn[s]*12,b=h.bone,p=pt[s],P=[0,1,2].map(k=>b[i+k*4]*p[0]+b[i+k*4+1]*p[1]+b[i+k*4+2]*p[2]+b[i+k*4+3]);
   if(!C.p||Math.hypot(P[0]-C.p[0],P[1]-C.p[1],P[2]-C.p[2])>3){C.p=P;C.o=[0,0,0];C.v=[0,0,0];continue;}
   for(let k=0;k<3;k++){const vel=(P[k]-C.p[k])/dt,tg=clamp(-vel*(k===1?.010:.0085),-.15,.15);let m=dt;while(m>0){const e=Math.min(m,1/90);C.v[k]+=((tg-C.o[k])*260-C.v[k]*17)*e;C.o[k]+=C.v[k]*e;m-=e;}C.o[k]=clamp(C.o[k],-.19,.19);}C.p=P;
   h.par.set([C.o[0],C.o[1],C.o[2],0],r*96+88+s*4);}}
 h.dirty=1;}
