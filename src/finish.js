/* ============ finishing: layups, euro steps, reverses, floaters and runners. Real steps, a real jump, the right hand ============ */
/* to = how far out he leaves the floor, ra = when he lets it go (share of his air time), rh/ry = how far and how high he reaches, c = room it buys, k = how hard it is, bl = how often it gets blocked */
const LAYS={lay:{to:4.6,ra:.50,rh:1.0,ry:1.19,c:0,k:1,bl:.20,say:"lays it in",n:"Layup"},
 finger:{to:5.7,ra:.53,rh:1.75,ry:1.13,c:.35,k:.97,bl:.17,say:"rolls it in off the fingertips",n:"Finger roll"},
 scoop:{to:5.2,ra:.50,rh:1.85,ry:1.00,c:.35,k:.965,bl:.15,say:"scoops it up and in",n:"Scoop layup"},
 euro:{to:4.4,ra:.50,rh:1.4,ry:1.18,c:.8,k:.965,bl:.13,say:"euro-steps through and finishes",n:"Euro step"},
 rvl:{to:3.4,ra:.57,rh:.95,ry:1.19,c:.6,k:.95,bl:.12,say:"goes under the rim and reverses it in",n:"Reverse layup"},
 acro:{to:5.3,ra:.64,rh:1.25,ry:1.12,c:.9,k:.92,bl:.12,say:"hangs, switches hands and flips it in",n:"Up-and-under layup"},
 power:{to:3.5,ra:.48,rh:.85,ry:1.20,c:.3,k:1,bl:.19,two:1,say:"goes up strong and scores",n:"Power layup"},
 flt:{ra:.45,rh:.85,ry:1.21,fl:1,bl:.07,say:"drops in the floater",n:"Floater"},
 run:{ra:.47,rh:.75,ry:1.21,fl:1,bl:.07,say:"hits the runner in the lane",n:"Runner"},
 hop:{ra:.45,rh:.70,ry:1.23,fl:1,bl:.08,two:1,say:"stops on two feet and floats it in",n:"Floater"}};
const LYG=34,lyTouch=q=>q.r.fin*.5+q.r.mid*.5+(q.i<3?2:-2);
/* is there a body between him and the rim, and how close */
function lyWall(q){const A=ARC,rim=rimOf(q.team),dx=rim-q.x,dy=25-q.y,d=Math.hypot(dx,dy)||.01,ux=dx/d,uy=dy/d;let n=0,p0=99;A.P.forEach(z=>{if(z.team===q.team||z.stuck>0&&z.kd9)return;const p=(z.x-q.x)*ux+(z.y-q.y)*uy,l=Math.abs(-(z.x-q.x)*uy+(z.y-q.y)*ux);if(p>1.3&&p<d+1.5&&l<2.7){n++;p0=Math.min(p0,p);}});return {n,p:p0,d};}
/* the hand away from the middle of the floor */
const lySide=(q,o)=>Math.abs(q.y-25)>(o||2.2)?((q.y-25)*dirOf(q.team)>0?1:-1):(q.sd<0?-1:1);
/* which finish. The situation picks it, and the stick can ask for one */
function lyPick(q,d,con){const A=ARC,r=q.r.fin,h9=(q.r.fin+q.r.drb)/2,big=q.i>=3||(q.p.ht||78)>=81,sp=Math.hypot(q.vx,q.vy),off=Math.abs(q.y-25),rim=rimOf(q.team),ux=(rim-q.x)/(d||1),uy=(25-q.y)/(d||1),L=(...a)=>{const b=a.filter(x=>x!==A.lyT);return A.lyT=pick(b.length?b:a);},me=q.team===0;q.lyH=0;
 if(q.z>.3)return "lay";if(q.post||sp<6&&d<4.8)return big||d<3?"power":"lay";const W=lyWall(q);
 if(me){const k=arcKeyDir2(),lt=k.m?-k.x*uy+k.y*ux:0;if(Math.abs(lt)>.62&&d>5&&sp>7){q.lyH=lt>0?-1:1;return "euro";}}
 if(d>(me?6.4:5.6)&&W.n&&W.p<d-.6&&lyTouch(q)>=(me?62:60)&&R()<(big?.3:me?.5:.6))return lyFlt(q);
 if(off>4.5&&Math.abs(ux)<.62&&r>=58&&d>3.2&&R()<.7)return "rvl";
 if(d>5.4&&sp>9&&W.n&&h9>=(big?74:64)&&R()<.22+(h9-64)*.014)return "euro";
 if(big&&con<4&&R()<.55)return "power";
 if(con<3.4&&r>=76&&R()<.24)return "acro";
 if(con<3.4&&r>=64&&R()<.35)return L("scoop","finger","lay");
 return r>=62&&d>4.5?L("finger","lay","lay","scoop"):"lay";}
function lyFlt(q){const d0=dirOf(q.team),rim=rimOf(q.team),d=Math.hypot(rim-q.x,25-q.y)||1,sp=Math.hypot(q.vx,q.vy)||.01,al=(q.vx*(rim-q.x)+q.vy*(25-q.y))/d/sp;return sp>6&&al<.80?"run":q.i>=3||sp<8||((q.p.id||0)%3===0&&R()<.6)?"hop":"flt";}
/* a guard who drives and sees a big waiting stops short and floats it */
function lyCpuFlt(h,dt,d,con){if(d<5.6||d>12.5||h.z>0||h.post||ARC.brk>0&&d<8||!ARC.gl)return false;const sp=Math.hypot(h.vx,h.vy);if(!(h.dv9>0||sp>9)||sp<5)return false;const t=lyTouch(h);if(t<60||h.i>=3&&t<72)return false;const W=lyWall(h);if(!W.n||W.p<1.8&&con<2)return false;if(R()>dt*(1.5+(t-60)*.14)*(W.d<10?1.25:.7))return false;arcShoot(h,.62+R()*.32,false,"flt");return true;}
/* steps to the spot, the jump, where he comes down, when he lets go */
function lyPlan(q,ty,rim){const D=LAYS[ty],d0=dirOf(q.team),H=(q.p.ht||78)/12;let ux=rim-q.x,uy=25-q.y,d=Math.hypot(ux,uy)||.01;ux/=d;uy/=d;if(ux*d0<.10){ux=.10*d0;uy=(uy<0?-1:1)*Math.sqrt(1-.01);}const side=lySide(q),hd=q.lyH||(ty==="euro"?-side:side),rx=-uy,ry=ux,sp=Math.hypot(q.vx,q.vy),v=clamp(sp*1.0,10.5,17),P={ty,fin:1,x:q.x,y:q.y,z:q.z,hd,two:!!D.two,ux,uy,d0,rim},hop=clamp((q.r.dnk-45)/50,0,1);q.lyH=0;let zp=1.75+hop*.95+(ty==="acro"?.4:ty==="rvl"?.15:0);
 if(D.fl){/* he keeps a little of his speed, and he fades across the lane on a runner */
  const vx=sp>1?q.vx/sp:ux,vy=sp>1?q.vy/sp:uy,gd=clamp(sp*.20,.8,Math.max(.8,Math.min(3.2,d-4.2)));zp*=ty==="hop"?.80:.92;P.gx=q.x+vx*gd;P.gy=q.y+vy*gd;P.gd=gd;P.tg=clamp(gd/v+.06,.22,.34);P.vh=ty==="run"?clamp(sp*.55,4,8):ty==="flt"?clamp(sp*.38,2.5,5.5):1.4;P.dx=vx;P.dy=vy;P.a1=Math.atan2(25-P.gy,rim-P.gx);}
 else{const to=Math.min(d,D.to+(ty==="finger"||ty==="lay"?hop*.5:0)),gd=Math.max(0,d-to);P.gd=gd;const e=ty==="euro"&&gd>1.2;
  if(e){P.eu=1;P.l1=1.75*hd;P.l2=-1.55*hd;P.gx=q.x+ux*gd+rx*P.l2;P.gy=q.y+uy*gd+ry*P.l2;P.tg=clamp(gd/v+.24,.46,.64);}
  else{const l=gd>.7?.7*hd:0;P.gx=q.x+ux*gd+rx*l;P.gy=q.y+uy*gd+ry*l;P.tg=clamp(gd>.7?gd/v+.05:.20,D.two?.24:.18,.60);}
  /* where his body should be when he lets it go, then carry that line through to the landing */
  const via=(x,y)=>[P.gx+(x-P.gx)/D.ra,P.gy+(y-P.gy)/D.ra],E=ty==="rvl"?via(rim-d0*1.25,25-(q.y>25?1:-1)*3.0):ty==="power"?[rim-ux*1.45+rx*hd*.9,25-uy*1.45+ry*hd*.9]:ty==="acro"?via(rim-ux*1.1-rx*hd*2.1,25-uy*1.1-ry*hd*2.1):ty==="euro"?via(rim-ux*2.0-rx*hd*1.6,25-uy*2.0-ry*hd*1.6):[rim+ux*.9+rx*hd*1.6,25+uy*.9+ry*hd*1.6];P.ex=E[0];P.ey=E[1];}
 if(q.z>.3){P.tg=0;P.gx=q.x;P.gy=q.y;P.gd=0;zp=Math.max(zp,q.z+.35);}
 const z0=q.z>.3?q.z:0;P.v0=Math.sqrt(2*LYG*(zp-z0));P.z0=z0;P.ta=(P.v0+Math.sqrt(P.v0*P.v0+2*LYG*z0))/LYG;
 if(D.fl){P.ex=P.gx+P.dx*P.vh*P.ta;P.ey=P.gy+P.dy*P.vh*P.ta;}
 if(d0>0?P.ex>rim+3:P.ex<rim-3)P.ex=rim+d0*3;P.ey=clamp(P.ey,2,48);
 P.vx=(P.ex-P.gx)/P.ta;P.vy=(P.ey-P.gy)/P.ta;if(!D.fl)P.a1=Math.hypot(P.vx,P.vy)>1.5?Math.atan2(P.vy,P.vx):Math.atan2(uy,ux);P.a0=P.gd>.7?Math.atan2(uy,ux):P.a1;P.ra=D.ra;P.rt=P.tg+P.ta*P.ra;P.T=P.tg+P.ta;P.L=D.fl?.26:.30;return P;}
/* keep holding the button and he hangs, brings it down and finishes on the other side */
function lyShow(q,k){const A=ARC,s=A.ball.shot,P=k.pl;if(q.team!==0||!A.shH||!s||s.by!==q||s.fnp!==P||P.z0||!["lay","finger","scoop","euro"].includes(P.ty)||q.r.fin<66)return;const con=arcContest(q),x=q.x,y=q.y;q.lyH=P.hd;const N=lyPlan(q,"acro",P.rim);if(!N)return;N.x=P.x;N.y=P.y;N.gx=x;N.gy=y;N.gd=P.gd;N.tg=k.t;N.eu=0;N.vx=(N.ex-x)/N.ta;N.vy=(N.ey-y)/N.ta;N.a0=P.a0;N.a1=Math.atan2(N.vy,N.vx);N.rt=N.tg+N.ta*N.ra;N.T=N.tg+N.ta;k.pl=N;k.ty="acro";s.fnp=N;s.fty="acro";s.dur=N.rt+.5;
 /* worth it in traffic, a waste when nobody is there */if(!s.made&&!s.foul&&con<3.2&&R()<.06+(q.r.fin-66)*.006){s.made=true;s.rx=s.ry=0;}else if(s.made&&con>4&&R()<.12)s.made=false;}
/* a helper who gets there goes up with him */
function lyMeet(q,k,dt){const A=ARC,P=k.pl,s=A.ball.shot;if(!s||s.by!==q)return;if(k.V===undefined){k.V=null;const tx=P.gx+(P.ex-P.gx)*P.ra,ty=P.gy+(P.ey-P.gy)*P.ra,me=A.P[A.ctrl];let b=null,bd=LAYS[k.ty].fl?5.2:6.2;A.P.forEach(z=>{if(z.team===q.team||z===me||z.dk||z.z>0||z.stuck>0||z.lag>.2||z.kd9)return;const e=Math.hypot(z.x-tx,z.y-ty);if(e<bd){bd=e;b=z;}});if(b&&R()<.35+b.r.blk*.005){k.V=b;k.vx=tx;k.vy=ty;}}
 const V=k.V;if(!V||V.dk||V.z>0&&!k.vj)return;const w=k.t-(P.rt-.30);if(w>-.25&&w<.30){const dx=k.vx+(P.rim-k.vx)*.38-V.x,dy=k.vy+(25-k.vy)*.38-V.y,e=Math.hypot(dx,dy),m=Math.min(Math.max(0,e-1.1),9*dt);if(e>.1){V.x+=dx/e*m;V.y+=dy/e*m;}}if(w>0&&!k.vj){k.vj=1;V.vz=10.2+V.r.blk*.02;}}
function lyStep(q,k,dt){const P=k.pl,t=k.t;q.vx=q.vy=q.vz=0;if(dt)lyMeet(q,k,dt);
 if(t<P.tg){const w=t/P.tg;q.z=0;q.ap="g";if(P.eu){const S=dkS,l=w<.5?P.l1*S(w*2):P.l1+(P.l2-P.l1)*S(w*2-1);q.x=P.x+P.ux*P.gd*w-P.uy*l;q.y=P.y+P.uy*P.gd*w+P.ux*l;k.a=P.a0+clamp((w<.5?S(w*2):1-1.6*S(w*2-1))*.30*P.hd,-.4,.4);if(!k.s1&&w>=.5){k.s1=1;arcSfx("squeak");}}else{q.x=P.x+(P.gx-P.x)*w;q.y=P.y+(P.gy-P.y)*w;k.a=P.a0;}return;}
 if(!k.up){k.up=1;if(!P.z0)arcSfx("squeak");lyShow(q,k);if(k.pl!==P)return lyStep(q,k,0);}
 k.a=P.a1;if(t<P.T){const a=t-P.tg;q.x=P.gx+P.vx*a;q.y=P.gy+P.vy*a;q.z=Math.max(0,P.z0+P.v0*a-LYG*a*a/2);q.ap="a";return;}
 const g=t-P.T,L=P.L,u=Math.min(1,g/L);q.z=0;q.ap="l";k.lt=u;if(!k.ld){k.ld=1;arcSfx("body",.18);}const m=L*.75*(u-u*u*.35);const X=P.ex+P.vx*m;q.x=P.d0>0?Math.min(X,P.rim+4.2):Math.max(X,P.rim-4.2);q.y=clamp(P.ey+P.vy*m,1.5,48.5);if(g>=L){q.dk=null;q.pz=0;q.vx=P.vx*.45;q.vy=P.vy*.45;}}
/* ---- the body. Same order as the dunk poses, for a right-hander going off his left foot */
const LYP={
 lay:[[0,[4,0,0,-4,0,-12,-20,5,8,48,76,8,98,22]],[.42,[0,-2,-6,8,5,-22,-14,8,28,46,74,10,98,28]],[.68,[1,-1,-4,8,3,-18,4,9,36,38,44,10,66,30]],[1,[8,0,8,0,0,0,24,9,34,10,16,8,26,10]]],
 finger:[[0,[6,0,2,-6,0,-10,-22,5,8,48,72,8,92,22]],[.44,[5,-3,-4,12,7,-22,-22,9,24,48,70,11,88,28]],[.70,[4,-2,-2,12,5,-20,-4,10,38,42,46,11,64,30]],[1,[9,0,8,0,0,0,24,9,34,10,14,8,24,10]]],
 scoop:[[0,[8,0,8,-6,0,-14,-20,5,10,46,70,8,92,22]],[.42,[9,-5,10,14,8,-26,-20,10,30,46,68,12,90,28]],[.70,[6,-3,4,12,5,-20,-2,10,40,40,46,11,66,30]],[1,[9,0,8,0,0,0,24,9,34,10,14,8,24,10]]],
 euro:[[0,[4,5,2,6,-4,-12,-18,9,10,46,70,12,94,22]],[.42,[2,2,-4,10,4,-20,-14,10,28,46,70,12,94,28]],[.70,[2,0,-3,8,3,-16,2,10,38,38,44,11,66,30]],[1,[8,0,8,0,0,0,24,9,34,10,16,8,26,10]]],
 rvl:[[0,[4,0,0,0,0,-16,-18,5,10,48,74,8,98,22]],[.45,[-3,-2,-14,-6,3,-34,-12,9,40,44,66,11,98,32]],[.72,[-4,-1,-16,-6,2,-34,2,10,46,40,42,12,72,34]],[1,[8,0,6,0,0,-4,24,9,36,10,16,8,28,10]]],
 acro:[[0,[4,0,-2,-8,0,-14,-20,5,8,48,76,8,98,22]],[.32,[0,-3,-10,-14,2,-20,-14,9,36,46,72,12,104,30]],[.54,[9,2,18,10,-3,-14,30,13,84,38,66,14,104,34]],[.76,[2,4,-4,-14,-7,-22,20,12,72,38,36,13,72,34]],[1,[8,0,8,0,0,0,24,9,38,10,16,9,30,10]]],
 power:[[0,[4,0,2,-4,0,-14,-4,8,8,48,-2,8,10,48]],[.42,[0,0,-4,8,3,-22,2,10,40,44,10,10,44,44]],[.70,[1,0,-3,6,2,-18,10,11,46,36,14,11,48,36]],[1,[9,0,9,0,0,0,24,10,38,8,22,10,36,8]]],
 flt:[[0,[2,0,0,-4,0,-10,-14,5,10,46,64,8,96,22]],[.42,[-2,0,-4,8,3,-14,-6,7,26,44,62,9,100,30]],[.70,[-1,0,-2,8,2,-12,6,8,32,36,40,9,68,30]],[1,[7,0,7,0,0,-2,20,8,30,8,18,8,28,8]]],
 run:[[0,[2,4,0,-4,3,-10,-14,9,12,46,62,11,92,22]],[.42,[-3,6,-6,10,6,-14,-8,14,30,44,58,13,96,30]],[.70,[-2,4,-3,8,4,-12,6,13,36,36,38,12,68,30]],[1,[7,0,7,0,0,-2,20,10,32,8,18,10,30,8]]],
 hop:[[0,[2,0,0,-3,0,-10,-3,8,8,48,-2,8,10,48]],[.42,[-1,0,-4,7,2,-14,2,9,30,44,8,9,34,44]],[.70,[0,0,-2,6,1,-12,8,9,34,36,12,9,36,36]],[1,[8,0,8,0,0,-2,22,9,34,8,22,9,34,8]]],
 p1:[-4,2,6,-4,0,-8,28,5,40,0,-12,6,74,30],p2:[26,0,12,0,0,-18,56,11,76,0,54,11,74,0],
 e1:[8,-9,12,-10,-6,-6,34,14,62,20,24,20,46,0],e2:[2,9,8,8,5,-10,28,20,44,0,2,12,82,30],
 land:[24,0,10,0,0,-4,46,11,60,0,40,11,56,0],up:[5,0,4,0,0,0,10,6,16,0,6,6,12,0]};
function lyBody(st,q,o,P,dt){const k=q.dk,pl=k.pl,s=pl.hd,K=LYP[k.ty],{CL}=HP,t=k.t,H=o.H,up=v=>clamp((v-.84*H)/(.30*H),0,1),sh={sR:20*up(q.hR[1]),sL:20*up(q.hL[1])};
 if(t<pl.tg){const w=t/pl.tg,Rn=CL.run,v=pl.gd>.7?pl.gd/pl.tg:0,w0=pl.two?.17:.13;if(v){if(k.ph0===undefined){k.ph0=st.ph||0;const c=60/Rn.n*clamp(v/(Rn.v*st.k),.85,1.35),n=c*(pl.tg-w0*.4),want=s>0?.02:.52,e=((want-(k.ph0+n))%1+1.5)%1-.5;k.cd=c*(1+clamp(e/Math.max(.2,n),-.35,.35));}st.ph=(k.ph0+k.cd*t+1)%1;hpSamp(Rn,(st.ph+Rn.ph)*Rn.n,P);}else hpSamp(CL.idle,0,P);
  let V=null,u=0;if(pl.eu){u=dkS((w-.12)/.26);V=dkMx(LYP.e1,LYP.e2,dkS((w-.52)/.36));const lift=Math.sin(clamp((w-.52)/.40,0,1)*Math.PI);/* the long stride across */V[6]+=lift*26*1;V[8]+=lift*18;V[10]-=lift*22;}
  else{u=dkS((t-(pl.tg-w0))/w0);V=(pl.two?LYP.p2:LYP.p1).slice();}
  if(u>0){const Q=st.A;dkPut(Q,V,s,{...sh,gr:1});dkFeet(Q,st,0,true);hpMix(P,Q,u);}return;}
 if(t<pl.T){dkPut(P,dkCurve(K,pl.z0?.25+.75*(t-pl.tg)/pl.ta:(t-pl.tg)/pl.ta),s,{...sh});dkFeet(P,st,(o.z||0)/st.k,false);return;}
 const u=k.lt||0,E=K[K.length-1][1],V=u<.35?dkMx(E,LYP.land,dkS(u/.35)*(pl.two?.9:.7)):dkMx(dkMx(E,LYP.land,pl.two?.9:.7),LYP.up,dkS((u-.35)/.65));dkPut(P,V,s,{...sh,gr:u>.12});dkFeet(P,st,0,u>.12);}
/* ---- the ball and both hands. x right, y up, z out in front, written for a right hand. 0-1 on the floor, 1-2 up to the release, 2-3 down */
function lyBall(ty,H,s,S,v,E,eu){const G=eu?[[.20,[.62*s,.52*H,.45*s]],[.46,[.50*s,.60*H,.62*s]],[.74,[-.50*s,.62*H,.66*s]],[1,[-.18*s,.60*H,.72*s]]]:[[.35,[.32*s,.46*H,.80*s]],[1,[.28*s,.60*H,.68*s]]],
 M={lay:[[1.35,[.34*s,.84*H,.60*s]],[1.72,[.32*s,1.07*H,.66*s]]],euro:[[1.35,[.16*s,.80*H,.70*s]],[1.72,[.26*s,1.03*H,.85*s]]],finger:[[1.30,[.42*s,.62*H,.80*s]],[1.66,[.40*s,.88*H,1.15*s]]],scoop:[[1.32,[.52*s,.46*H,.85*s]],[1.70,[.46*s,.66*H,1.45*s]]],
  rvl:[[1.35,[.16*s,.74*H,.62*s]],[1.74,[.16*s,1.05*H,.34*s]]],acro:[[1.24,[.42*s,1.02*H,.62*s]],[1.42,[.42*s,1.10*H,.70*s]],[1.64,[.02*s,.66*H,.82*s]],[1.84,[-.36*s,.86*H,.78*s]]],power:[[1.32,[.04*s,.84*H,.55*s]],[1.70,[.16*s,1.07*H,.50*s]]],
  flt:[[1.32,[.32*s,.80*H,.56*s]],[1.68,[.30*s,1.02*H,.46*s]]],run:[[1.32,[.38*s,.80*H,.50*s]],[1.68,[.36*s,1.04*H,.42*s]]],hop:[[1.32,[.24*s,.80*H,.54*s]],[1.68,[.26*s,1.03*H,.44*s]]]};return kfr(v,[[0,S],...G,...M[ty],[2,E]]);}
function lyHands(q,H,s,S){const k=q.dk,P=k.pl,D=LAYS[k.ty],ty=k.ty,hd=P.hd,t=k.t,mid=(a,c,u)=>a.map((v,i)=>v+(c[i]-v)*u),ad=(a,c)=>[a[0]+c[0],a[1]+c[1],a[2]+c[2]],cl=v=>clamp(v,0,1),c=Math.cos(q.ang),n=Math.sin(q.ang),
 v=t<P.tg?t/P.tg:t<P.rt?1+(t-P.tg)/(P.rt-P.tg):t<P.T?2+(t-P.rt)/(P.T-P.rt):3,sw=ty==="acro",dx=P.rim-q.rx,dy=25-q.ry,lx=(-n*dx+c*dy)*hd,lz=c*dx+n*dy,ld=Math.hypot(lx,lz)||.1,sx=(sw?-.55:.55)*s;
 /* where he lets it go: toward the rim, as far as the arm goes */
 if(v<2||!k.E){const rh=D.fl?clamp(ld,.25,D.rh*s):clamp(ld-1.8,-.7,D.rh*s);let E=[sx*.55+lx/ld*rh,D.ry*H,lz/ld*rh];const o=[sx,.86*H,.05],w=[E[0]-o[0],E[1]-o[1],E[2]-o[2]],m=Math.hypot(...w),M=.485*H;if(m>M)E=o.map((a,i)=>a+w[i]*M/m);k.E=E;}
 const E=k.E,B=lyBall(ty,H,s,S,Math.min(v,2),E,P.eu),un=ty==="finger"||ty==="scoop"||sw,f=cl((v-1.15)/.45),rel=v>2?cl((t-P.rt)/.10):0,dn=v>2?dkS((t-P.rt-.16)/.30):0,X={B};
 /* the hand under it (roll), behind it (layup) or behind and below (floater) */
 const own=un?[0,-.36,-.12]:D.fl?[.02,-.33,-.16]:[.02,-.29,-.24],dir=un?[0,.30,.95]:D.fl?[0,.90,-.35]:[0,.92,.36],flick=un?[0,.86,.50]:D.fl?[0,.35,.93]:[0,.55,.83];
 const rest=[.85*s,.56*H,.55*s],off=[-.85*s,.58*H,.50*s];
 let Rr=ad(B,mid([.26*s,-.10,-.24],own,f)),L=ad(B,mid([-.38*s,-.06,-.06],[-.36*s,-.05,-.03],f)),wr=mid([-.2,.1,1],dir,f),wl=[.1,.6,.7];
 if(sw){/* right hand shows it, left hand takes it and finishes */const w=dkS((v-1.56)/.16),R1=ad(B,mid([.26*s,-.10,-.24],[.03,-.30,-.18],cl((v-1.05)/.2))),lead=ad(B,[0,-.36,-.10]),gd=mid(ad(B,[-.38*s,-.04,-.05]),[-.80*s,.86*H,.60*s],dkS((v-1.12)/.18)*(1-dkS((v-1.38)/.2)));Rr=mid(R1,[.95*s,.74*H,.45*s],w);L=mid(gd,lead,w);wr=mid([-.1,.9,.4],[.4,.1,.9],w);wl=mid([.1,.6,.7],[0,.35,.93],w);
  if(rel>0){L=mid(L,ad(E,[0,-.16,.12]),rel);wl=mid(wl,flick,rel);L=mid(L,[-rest[0],rest[1],rest[2]],dn);Rr=mid([.95*s,.74*H,.45*s],[.9*s,.58*H,.5*s],dn);}X.eL=[-.45,-.5,.6];X.eR=[.9,-.4,.1];}
 else{/* the other arm: on the ball, then up to guard it, or out for balance */const lv=k.ty==="power"?1.78:P.eu?1.30:D.fl?1.52:1.42,w=dkS((v-lv)/.30),bar=D.fl?[-.80*s,.76*H,.62*s]:ty==="rvl"?[-1.05*s,.80*H,.10*s]:[-.92*s,.80*H,.62*s];L=mid(L,bar,w);wl=mid(wl,[.25,.75,.55],w);
  if(rel>0){const F=D.fl?ad(E,[-.02,-.10,.22]):ad(E,[0,un?-.12:-.18,un?.14:.02]);Rr=mid(Rr,F,rel);wr=mid(wr,flick,rel);const hold=D.fl?dkS((t-P.rt-.26)/.30):dn;Rr=mid(Rr,rest,hold);L=mid(L,off,dn);if(hold>.6)wr=mid(wr,[0,.2,1],(hold-.6)/.4);}X.eR=un?[.5,-.7,.45]:[.55,-.45,.60];X.eL=[-.85,-.45,.15];}
 X.L=L;X.R=Rr;X.wr=wr;X.wl=wl;return X;}
/* a left-hander's finish is the same one in a mirror */
const lyMir=a=>a?[-a[0],a[1],a[2]]:a;
function lyFlip(q,o){let t=q.elL;q.elL=lyMir(q.elR);q.elR=lyMir(t);t=q.wl;q.wl=lyMir(q.wr);q.wr=lyMir(t);q.shB=lyMir(q.shB);return {L:lyMir(o.R),R:lyMir(o.L)};}
/* the ball off his fingers: a soft bank, or straight over the front of the rim. Every one is flown for real before it counts */
function lyLaunch(s,a){const rx=s.rim,sd=rx>47?1:-1,T=[],roll=s.fty==="finger"||s.fty==="scoop",want=roll?11.3:11.0,add=(v,x)=>{const pk=a[1]+(v[1]>0?v[1]*v[1]/64.4:0);if(pk>12.9)return;const f=hpFly(a,v,[0,0,0],rx);if(!!f.in!==!!s.made||f.t>1.9||!s.made&&!f.hits)return;T.push({v,c:Math.abs(pk-want)+x+Math.random()*.25+(s.made?Math.max(0,f.hits-1)*.25+Math.max(0,f.t-.9)*.8:0)});};
 for(const t of[.28,.34,.40,.46,.52]){for(const y of[.75,1.05,1.35,1.65,1.95])for(const k of[.08,.22,.36,.5])add([(rx+sd*(1.25-HPR.R)-a[0])/t,(10+y-a[1])/t+16.1*t,(25+(a[2]-25)*k-a[2])/t],roll?.5:0);}
 const dx=rx-a[0],dz=25-a[2],D=Math.hypot(dx,dz)||.01;for(const t of[.34,.42,.50,.58,.66])for(const e of s.made?[-.12,0,.12,.24]:[-.75,-.55,.5,.7])for(const l of s.made?[0]:[-.4,0,.4])add([(dx+dx/D*e-dz/D*l)/t,(10.1-a[1])/t+16.1*t,(dz+dz/D*e+dx/D*l)/t],roll?0:.45);
 if(!T.length)return null;T.sort((p,q)=>p.c-q.c);return T[Math.floor(Math.random()*Math.min(s.made?3:8,T.length))];}
/* the odds look at who is waiting where he finishes, not just who is near him when he starts */
function lyCon(q,P,con){const x=P.gx+P.vx*P.ta*P.ra,y=P.gy+P.vy*P.ta*P.ra;let m=con;ARC.P.forEach(z=>{if(z.team===q.team||z.stuck>.3||z.kd9)return;m=Math.min(m,Math.max(.2,Math.hypot(z.x-x,z.y-y)-P.rt*1.2+(70-z.r.idf)*.012+.5));});return m;}
