import re
s=open("index_fo.html").read();m=open("motion.js").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("/* --- per-frame animation state --- */",m+"/* --- per-frame animation state --- */")
# body: arm length, elbow and wrist control, straight legs on jumpers
r("const a1=.158*H,a2=.150*H;","const a1=.176*H,a2=.152*H,tw3=v=>[Rt[0]*v[0]+F[0]*v[2],v[1],Rt[2]*v[0]+F[2]*v[2]];")
r("bd=g3V.add(g3V.add([0,0,0],Rt,i*.8),F,.5);const [el,ha]","bd=g3V.add(g3V.add([0,0,0],Rt,i*.8),F,.5);{const eo=i>0?o.elR:o.elL;if(eo)bd=tw3(eo);}const [el,ha]")
r("const hv=g3V.nrm(g3V.sub(ha,el));","let hv=g3V.nrm(g3V.sub(ha,el));{const wo=i>0?o.wr:o.wl;if(wo)hv=g3V.nrm(tw3(wo));}")
r("else if(o.air>0){const a=o.air;","else if(o.jsh&&o.air>0){const a=o.air;const G=o.lg||[.36,.16,-.20,.42];fr=i*G[0]*w;fu=.17-G[3]*a+(i>0?G[1]*G[1]*.55:0)*a;ff=(i>0?G[1]:G[2])*a+ln*-.6*a;toe=-G[3]*a;}else if(o.air>0){const a=o.air;")
r("hL:q.hL,hR:q.hR}).top;});","hL:q.hL,hR:q.hR,elR:q.elR,elL:q.elL,wr:q.wr,wl:q.wl,jsh:q.jsh,lg:q.lg}).top;});")
# animation state
r("q.fol=.75;b.shot.hx=","q.shR0=.95;q.fol=.95;b.shot.hx=")
r("b.shot.rx=b.shot.made?0:(Math.random()<.5?-.75:.75);b.shot.ry=b.shot.made?0:(Math.random()-.5)*.9;","{const s=b.shot,dd=dirOf(q.team),lg=s.tm>.03?Math.random()<.8:s.tm<-.03?Math.random()<.2:Math.random()<.5;s.rx=s.made?0:s.airb?-dd*2.5:lg?dd*.80:-dd*.80;s.ry=s.made?0:(Math.random()-.5)*(s.airb?2.4:.8);s.bank=s.kind==='lay'&&Math.abs(q.y-25)>1.6;}")
r('q.dk={t:0,x:q.x,y:q.y,z:q.z,rim:b.shot.rim,d:dirOf(q.team),made:b.shot.made}','q.dk={t:0,T:b.shot.dur,x:q.x,y:q.y,z:q.z,rim:b.shot.rim,d:dirOf(q.team),made:b.shot.made}')
r("d:dirOf(q.team),lay:1,","d:dirOf(q.team),lay:1,T:.66,")
r("  const m=1-Math.exp(-dt*hk);if(!q.hL)","  if(q.z<=0&&q.pz>.4)q.ldT=.30;q.pz=q.z;q.ldT=Math.max(0,(q.ldT||0)-dt);{const P=g3ShotPose(q,H,s,g,shooting);if(P){L=P.L;R_=P.R;hk=400;}}if(q.ldT>0)q.cr=Math.max(q.cr,Math.sin((1-q.ldT/.30)*Math.PI)*.75);\n  const m=1-Math.exp(-dt*hk);if(!q.hL)")
r("else q.ang=g3Turn(q.ang,want,1-Math.exp(-dt*11));","else q.ang=g3Turn(q.ang,want,1-Math.exp(-dt*(shooting?17:11)));")
# ball in hand and in flight
r('if(A.state==="inbound"||has)p=W(h,','if(has&&h.shB){p=W(h,h.shB);snap=1;}else if(A.state==="inbound"||has)p=W(h,')
i=s.index(' if(b.shot){const s=b.shot;const f=Math.min(1,s.t/s.dur);if(s.kind==="dunk"){');j=s.index("snap=1;}",i)
s=s[:i]+''' if(b.shot){const s=b.shot,q=s.by,f=Math.min(1,s.t/s.dur),HB=q.shB||[.2,7,1];if(s.kind==="dunk"){p=W(q,HB);p=g3V.mix(p,[s.rim,10.3,25],clamp((f-.86)/.14,0,1));}
  else{const t0=s.kind==="lay"?.385:.075;if(s.t<t0||!s.h2){p=W(q,HB);s.h2=p.slice();}else{const a=s.h2,T=Math.max(.05,s.dur-t0),u=clamp((s.t-t0)/T,0,1),e=[s.rim+s.rx,10.45,25+s.ry];if(s.bank){const bd=[s.rim+dirOf(q.team)*.88,11.45,25+(a[2]-25)*.30],k=.58;if(u<k){const v=u/k;p=g3V.mix(a,bd,v);p[1]+=4*v*(1-v)*.45;}else{const v=(u-k)/(1-k);p=g3V.mix(bd,e,v);p[1]+=4*v*(1-v)*.12;if(!s.bk){s.bk=1;arcSfx("rim",.35);}}}
   else{p=g3V.mix(a,e,u);p[1]+=4*u*(1-u)*(s.kind==="lay"?1.15:32.2*T*T/8);}}}'''+s[j:]
r("g.bs=(g.bs||0)+dt*(b.shot?-9:7);","g.bs=(g.bs||0)+dt*(b.shot?dirOf(b.shot.by.team)*13:7);")
# jump arcs
i=s.index("function g3Dunk(dt){");j=s.index("\n",i)
s=s[:i]+'''function g3Dunk(dt){const A=ARC;A.P.forEach(q=>{const k=q.dk;if(!k)return;k.t+=dt;const f=Math.min(1,k.t/k.T);q.vx=q.vy=0;q.vz=0;if(k.lay){const e=1-Math.pow(1-f,1.7),u=clamp((f-.16)/.84,0,1);q.x=k.x+k.ux*k.go*e;q.y=k.y+k.uy*k.go*e;q.z=Math.sin(u*Math.PI)*2.35;if(f>=1){q.dk=null;q.z=0;}return;}
 const H=(q.p.ht||78)/12,top=Math.max(1.1,10.2-H*1.09),e=f<.18?f*1.15:.207+(f-.18)/.82*.793,u=clamp((f-.18)/.82,0,1);q.x=k.x+(k.rim-k.d*1.28-k.x)*e;q.y=k.y+(25-k.y)*e;q.z=top*Math.sin(u*Math.PI/2)+Math.sin(u*Math.PI)*.45;if(k.t>k.T+(k.made?.42:.06)){q.dk=null;q.vz=-1;}});}'''+s[j:]
r("q.vz-=40*dt","q.vz-=34*dt")
r("b.vz-=30*dt","b.vz-=32.2*dt")
# release timing: load, rise, set, let go near the top
r("performance.now()-A.aT>100&&me.z<=0){A.aJ=1;me.vz=me.r.dnk>70?15:13;}","performance.now()-A.aT>(formOf(me).rt-formOf(me).lead)*1000&&me.z<=0){A.aJ=1;me.vz=Math.max(4.5,10.3+me.r.dnk/50+formOf(me).jump);if(me.post){me.fade=1;const L=Math.hypot(rimOf(0)-me.x,25-me.y)||1;me.vx=-(rimOf(0)-me.x)/L*6;me.vy=-(25-me.y)/L*6;}}if(A.aDown&&b.h===me&&performance.now()-A.aT>formOf(me).rt*1950)arcA(false);if(!A.gl&&me.z<=0)me.fade=0;")
r("q=clamp(1-Math.abs(t-.40)/.36,0,1);","rt=formOf(me).rt,q=clamp(1-Math.abs(t-rt)/.38,0,1);A.tm=t-rt;")
r("const off=t-.40;","const off=t-rt;")
r("performance.now()-A.aT)/800","performance.now()-A.aT)/(formOf(me).rt*2000)")
r("if(down){if(me.z>0)return;","if(down){if(me.z>0)return;if(A.ball.h===me&&A.state===\"live\"&&!me.post){const dx=rimOf(0)-me.x,dy=25-me.y,d=Math.hypot(dx,dy)||1,to=(me.vx*dx+me.vy*dy)/d;if(d<8.5&&to>5||d<3.6||A.keys.Shift&&to>11&&d<12.5&&me.r.dnk>=62){A.aDown=0;me.mvT=0;arcShoot(me,.76+R()*.2,false,true);return;}}")
r("const s=arcSpd(q)*(q.post?.55:tb?1.38:1);","const s=arcSpd(q)*(A.aDown&&b.h===q&&q.z<=0?.15:1)*(q.post?.55:tb?1.38:1);")
r("function arcShoot(q,qual,lob){","function arcShoot(q,qual,lob,fin){")
r("if(lob||d<7&&(q.team===0?A.keys.Shift:R()<.6)&&q.r.dnk>=55)","if(lob||fin&&(q.team===0?A.keys.Shift:R()<.6)&&q.r.dnk>=55)")
r('else if(d<7){kind="lay";','else if(fin||d<3.4&&!q.z){kind="lay";')
r('{kind="mid";base=.43;','{kind="mid";base=.43+Math.max(0,9-d)*.022;')
r('kind==="dunk"?(A.gl?.5:.35):kind==="lay"&&A.gl?.78:.75+d/60','kind==="dunk"?(A.gl?.56+Math.max(0,d-5)*.02:.35):kind==="lay"&&A.gl?.80:A.gl?.075+arcFlight(Math.max(1,d-1.2),(q.p.ht||78)/12*1.155+q.z,formOf(q).arc):.75+d/60,tm:q.team===0?A.tm||0:(R()-.5)*.2,airb:kind!=="dunk"&&kind!=="lay"&&d>13&&qual<.16&&R()<.6')
r("{h.vz=12;A.cpuShoot=.28;A.cpuT=.6;return;}","{if(d<8.2&&d<9){arcShoot(h,.66+R()*.3,false,true);}else{A.cpuShoot=formOf(h).rt+.02;h.csJ=0;}A.cpuT=.6;return;}")
r("if(A.cpuShoot>0){A.cpuShoot-=dt;","if(A.cpuShoot>0){A.cpuShoot-=dt;arcSteer(h,0,0);if(!h.csJ&&A.cpuShoot<formOf(h).lead&&h.z<=0){h.csJ=1;h.vz=Math.max(4.5,10.3+h.r.dnk/50+formOf(h).jump);}")
# misses come off the iron the way they hit it
r("const lx=s.rim-dirOf(q.team)*ri(2,8),ly=25+ri(-9,9);","const dd=dirOf(q.team),sd0=Math.hypot(s.sx-s.rim,s.sy-25),long=(s.rx||0)*dd>0,ld=s.airb?1:long?3+R()*(2+sd0*.30):1.5+R()*(2+sd0*.10),lx=s.rim-dd*ld*(long||s.kind===\"lay\"?1:.8),ly=25+(R()-.5)*(5+sd0*.42);")
r("b.z=10.5;b.vz=7;arcSfx('rim');","b.z=s.airb?9.6:10.5;b.vz=s.airb?-6:long?7.5:5.5;if(s.airb)b.x=s.rim+s.rx;else arcSfx('rim');")
r("arcSay(`${arcName(q)} misses. Rebound!`);","arcSay(s.airb?`${arcName(q)} puts up an air ball!`:`${arcName(q)} ${s.kind===\"lay\"?\"can't finish\":long?\"is long, off the back iron\":\"is short, off the front rim\"}. Rebound!`,s.airb?\"AIR BALL\":null);")
r("base*1.12*(.74+rat/100*.5)*","base*1.12*(kind===\"dunk\"?.74+rat/100*.5:.42+rat/100*.92)*")
r("</div>${skCard(p)}</div>","</div>${skCard(p)}${formRow(p,mine)}</div>")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok shot")
