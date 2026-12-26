# New dunks (one-hand hammer, reverse windmill, between the legs, 360 windmill, reverse double clutch, backscratcher)
# and alley-oops rebuilt: the runner keeps his speed, jumps once, meets the ball at his real reach and brings it down in the same jump
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- the dunks ----------
r("const DKG=38,DK2=","""Object.assign(DUNKS,{ham:{t:.62,hang:.34,bump:.6,say:"soars in and hammers it with one hand"},rwm:{t:.7,hang:.30,rot:Math.PI,bump:.9,say:"throws down a reverse windmill"},btl:{t:.78,hang:.24,bump:1.0,say:"goes BETWEEN THE LEGS and throws it down"},
 s3w:{t:.78,hang:.24,rot:Math.PI*2,bump:1.1,say:"spins three-sixty into a windmill"},rdb:{t:.68,hang:.50,two:1,rot:Math.PI,bump:.8,say:"double-pumps and slams it in reverse"},bsc:{t:.64,hang:.62,two:1,bump:.6,say:"brings it from behind his head with two hands"}});
/* the hard ones get missed now and then, even with nobody around */
const DNM={btl:.07,s3w:.06,rwm:.035,spin:.02,wind:.01};
const DNF=(q,k,big,d)=>big?(k>=88?["bsc","rev","ham","wind","two"]:k>=74?["two","bsc","tom","rev"]:["two","two","one"]):k>=91?["btl","rwm","s3w","ham","wind","spin","cradle"].concat(d>9?["long"]:[]):k>=85?["ham","wind","rwm","rdb","spin","cradle"].concat(k>=88&&d>9?["long"]:[]):k>=77?["ham","wind","rev","tom","rdb","dbl"]:k>=69?["ham","tom","rev","one"]:["one","two"];
/* nobody near him: what does he do with it. Everybody has a favorite, and with the game on the line he takes the sure two */
function dnPick(q,d){const A=ARC,k=q.r.dnk,big=q.i>=3&&(q.p.ht||78)>=80||(q.p.ht||78)>=82,tight=A.per>=2&&A.clock<45&&Math.abs(A.score[0]-A.score[1])<=5;let L=DNF(q,k,big,d);if(tight)L=big?["two"]:k>=74?["ham","one","two"]:["one","two"];else if(Math.abs(q.y-25)>9&&k>=77)L=k>=85&&!big?["rwm","rdb","rev"]:["rev","rdb"];
 const h=Math.abs(Math.imul((q.p.id||0)+7,2654435761)>>>8),fav=L[h%L.length];if(!tight&&R()<.38&&fav!==A.ldt)return A.ldt=fav;const M=L.filter(x=>x!==A.ldt);return A.ldt=pick(M.length?M:L);}
const DKG=38,DK2=""")
r("spin:.92,dbl:.72,long:.62,drop:.14};","spin:.92,dbl:.72,long:.62,drop:.14,ham:.62,rwm:.92,btl:1.02,s3w:1.08,rdb:.76,bsc:.55};")
r('const DKF=["tom","wind","cradle","spin","rev","dbl","long"];','const DKF=["tom","wind","cradle","spin","rev","dbl","long","ham","rwm","btl","s3w","rdb","bsc"];')
r("ty!=='rev'?lySide(q,4):1}","!['rev','rwm','rdb'].includes(ty)?lySide(q,4):1}")
r("const zp=top+(DKB[ty]||.25)+clamp((k-66)/50,0,.6)*.35;","const zp=top+(DKB[ty]||.25)+clamp((k-66)/50,0,.6)*.35+(DKF.includes(ty)?clamp((k-84)/14,0,1)*.22:0);")
r('const L=r>=86?["wind","spin","cradle","dbl"].concat(far&&r>=88?["long"]:[]):r>=78?["wind","dbl","tom","rev"]:["tom","dbl"],ty=pick(L.filter(x=>x!==A.ldt))||L[0];','const L=(q.i>=3?["bsc","tom","rev"]:r>=90?["btl","s3w","rwm","wind"].concat(far?["long"]:[]):r>=85?["rwm","wind","spin","rdb"]:r>=77?["wind","dbl","ham","rdb"]:["tom","ham","dbl"]),ty=pick(L.filter(x=>x!==A.ldt))||L[0];')
r('if(k.ty==="spin"||k.ty==="long")k.hang','if(["spin","long","s3w","btl"].includes(k.ty))k.hang')
# who does what
r(" if(q.team===0&&!q.md9x&&A.gl)return big?"," if(q.oj&&lob===\"oop\"&&q.oj.ty)return q.oj.ty;if(!lob&&!q.post&&A.gl&&!q.md9x&&(q.team===0?con>4.2:con>4.5)&&sp>8.5&&arcAhead(q))return dnPick(q,d);\n if(q.team===0&&!q.md9x&&A.gl)return big?")
r('if(lob==="put")return "put";if(lob==="oop")return A.oopB','if(lob==="put")return "put";if(lob==="oop"&&q.oj&&q.oj.ty)return q.oj.ty;if(lob==="oop")return A.oopB')
r("made:R()<clamp(foul?p*.62:p,.03,.97),pts","made:R()<clamp(foul?p*.62:p,.03,.97)*(kind==='dunk'?1-(DNM[dty]||0):1),pts")
# bodies
r(" hang:[2,0,-6,0,0,2,6,9,30,46,14,9,44,46],tuck",""" ham:[[0,[6,0,-6,-8,0,-16,-24,5,8,50,76,8,96,24]],[.34,[8,-2,-18,-22,-4,-22,-36,10,40,50,52,13,96,38]],[.70,[4,-4,-28,-30,-6,-20,-38,13,88,50,-4,16,96,48]],[1,[24,2,24,16,4,4,18,12,58,34,30,15,52,32]]],
 rwm:[[0,[5,0,-3,4,0,-12,-18,5,10,48,72,8,98,24]],[.34,[6,0,12,10,2,-6,20,14,70,42,70,14,96,34]],[.68,[-4,2,-10,12,3,-26,-20,18,70,48,30,18,78,42]],[1,[-13,0,-22,4,0,-34,-12,15,62,40,8,16,58,38]]],
 btl:[[0,[4,0,4,-6,0,-6,-18,6,10,48,82,10,92,24]],[.24,[12,2,34,4,3,18,-12,14,34,46,112,24,74,20]],[.44,[14,3,38,6,4,20,-8,18,52,44,116,30,58,18]],[.66,[2,-3,-2,-18,-4,-14,-24,18,70,48,66,24,70,34]],[.84,[-4,-3,-16,-20,-5,-18,-26,17,78,48,34,20,74,40]],[1,[20,2,20,15,4,4,10,15,62,34,30,16,56,32]]],
 s3w:[[0,[5,0,2,10,0,-8,-16,4,10,48,70,7,98,24]],[.30,[4,0,6,6,0,-6,4,14,72,44,72,14,96,34]],[.62,[-2,-5,-8,-26,-6,-14,-28,22,60,48,54,24,54,36]],[.82,[0,-3,-14,-18,-5,-16,-20,20,64,46,42,22,56,36]],[1,[18,2,18,15,4,4,4,16,62,34,34,17,58,32]]],
 rdb:[[0,[5,0,-3,0,0,-12,-18,5,10,48,72,8,98,24]],[.34,[0,0,-10,0,0,-18,-12,11,64,46,52,12,96,36]],[.60,[8,0,22,0,0,-6,56,15,106,36,64,15,110,34]],[.84,[-9,0,-14,0,0,-32,4,14,88,44,12,15,92,42]],[1,[-15,0,-24,0,0,-36,-14,14,66,40,4,15,60,38]]],
 bsc:[[0,[4,0,-6,0,0,-16,-16,6,8,48,62,8,92,26]],[.36,[-6,0,-20,0,0,-20,-22,13,84,46,16,13,100,42]],[.68,[-12,0,-32,0,0,-14,-32,16,112,48,-20,16,114,48]],[1,[26,0,30,0,0,8,50,15,74,30,46,15,70,30]]],
 hang:[2,0,-6,0,0,2,6,9,30,46,14,9,44,46],tuck""")
# hands
r('rev=ty==="rev"||ty==="oopr",put','rev=ty==="rev"||ty==="oopr"||ty==="rwm"||ty==="rdb",put')
r("spin:[[.34,[.10*s,.60*H,.66*s]]","""ham:[[.32,[.34*s,.98*H,.52*s]],[.62,[.44*s,1.20*H,-.62*s]],[.72,[.42*s,1.23*H,-.52*s]],[.87,[.24*s,1.24*H,.44*s]]],
   rwm:[[.30,[.34*s,.74*H,.80*s]],[.46,[.66*s,.42*H,.50*s]],[.60,[.86*s,.62*H,.30*s]],[.76,[.56*s,1.10*H,.34*s]],[.88,[.26*s,1.21*H,-.22*s]]],
   s3w:[[.30,[.30*s,.66*H,.80*s]],[.46,[.62*s,.42*H,.20*s]],[.60,[.74*s,.66*H,-.95*s]],[.74,[.52*s,1.08*H,-.66*s]],[.88,[.26*s,1.20*H,.50*s]]],
   btl:[[.24,[-.22*s,.62*H,.92*s]],[.34,[-.10*s,.47*H,.98*s]],[.43,[.26*s,.40*H,.92*s]],[.52,[.86*s,.50*H,.62*s]],[.64,[.84*s,.84*H,.10*s]],[.76,[.48*s,1.14*H,-.26*s]],[.88,[.26*s,1.21*H,.42*s]]],
   rdb:[[.34,[.02*s,.94*H,.62*s]],[.46,[0,1.06*H,.52*s]],[.64,[0,.62*H,.70*s]],[.80,[0,1.04*H,.46*s]],[.90,[0,1.21*H,-.20*s]]],bsc:[[.32,[.02*s,.92*H,.60*s]],[.60,[0,1.06*H,-.72*s]],[.70,[0,1.10*H,-.66*s]],[.86,[0,1.20*H,.40*s]]],
   spin:[[.34,[.10*s,.60*H,.66*s]]""")
r('mid(ty==="wind"||ty==="cradle"?[.12*s','mid(["wind","cradle","s3w","rwm"].includes(ty)?[.12*s')
r(" if(q.dk&&!q.dk.lay){const Z=dkHands("," if(q.dk&&q.dk.ty===\"btl\"&&q.dk.pl&&q.dk.t<q.dk.T){/* left hand takes it down, under the leg, right hand is waiting */const f=dkF(q.dk),a1=cl((f-.20)/.08),a2=cl((f-.42)/.07),a3=cl((f-.47)/.10),wt=[.80*s,.44*H,.42*s],on=ad(B,[.14*s,-.12,-.22]);if(f<.86){if(f<.52)R=mid(mid(R,wt,a1),on,a2);L=mid(ad(B,[-.16*s,.10,-.20]),[-.95*s,.62*H,.55*s],a3);if(f<.50){q.wl=[.2,-.5,.8];q.wr=[-.4,.1,.9];}}}\n if(q.dk&&!q.dk.lay){const Z=dkHands(")
r('if(a<.30||k.ty==="spin"&&a<.55)return null;const w=dkS((a-.30)/.25)','const a9=k.ty==="btl"||k.ty==="spin"?.55:.30;if(a<a9)return null;const w=dkS((a-a9)/.25)')
r('out=k.ty==="long"?[-.95*s,.72*H,.95]:["wind","cradle"].includes(k.ty)','out=k.ty==="long"?[-.95*s,.72*H,.95]:k.ty==="ham"?[-.92*s,.84*H,.98]:["wind","cradle","s3w","rwm","btl"].includes(k.ty)')
# a catch or a tip in the air starts from where the ball is, not halfway to the next pose
r("const dkF=k=>k.pl?(k.t<k.pl.tg?","const dkF=k=>k.pl&&k.pl.air?Math.min(1,k.t/k.pl.ta):k.pl?(k.t<k.pl.tg?")
# ---------- alley-oops ----------
a=s.index("function arcOop(from,to){");b=s.index("function arcOopBest(me,dir){")
s=s[:a]+r"""/* one jump, worked out before the ball leaves: where he takes off, how high he gets, when the ball is in his hand, when it goes through */
function ojGeo(q,ty){const tm=q.team,rim=rimOf(tm),d=dirOf(tm),H=(q.p.ht||78)/12;let ux=rim-q.x,uy=25-q.y;const L0=Math.hypot(ux,uy)||.01;ux/=L0;uy/=L0;if(ux*d<.22){ux=.22*d;uy=(uy<0?-1:1)*Math.sqrt(1-.0484);}
 const top=dkTop(q),hop=clamp((q.r.dnk-58)/40,0,1),zp=top+.62+hop*.55+(ty==="oopr"||ty==="oopt"?.22:0),v0=Math.sqrt(2*DKG*zp),Ta=v0/DKG+Math.sqrt(2*(zp-top)/DKG),tc=v0/DKG-.075,E=[rim-ux*1.28,25-uy*1.28],J=Math.min(5.4+hop*1.8,Math.max(1.6,Math.hypot(E[0]-q.x,E[1]-q.y))),TP=[E[0]-ux*J,E[1]-uy*J],e=tc/Ta,zc=v0*tc-DKG*tc*tc/2,bx=TP[0]+(E[0]-TP[0])*e,by=TP[1]+(E[1]-TP[1])*e;
 return {ux,uy,top,zp,v0,Ta,tc,E,J,TP,zc,C:[bx+ux*.28,Math.min(12.4,zc+H*1.20),by+uy*.28],run:Math.hypot(TP[0]-q.x,TP[1]-q.y)};}
/* can this teammate be thrown a lob, where is it caught, how long does it hang, and is it open */
function arcOop(from,to){const A=ARC,tm=from.team,rim=rimOf(tm);if(to===from||to.r.dnk<58||to.z>0||to.stuck>0||to.dk||!(A.crossed||A.brk>0))return null;const base=mir(tm,to.x)>84.5&&Math.abs(to.y-25)>6,G=ojGeo(to),C=G.C,ux=G.ux,uy=G.uy,pd=Math.hypot(C[0]-from.x,C[2]-from.y);if(pd<6||pd>52)return null;
 /* the ball waits for the runner, never the other way around */
 const al=to.vx*ux+to.vy*uy,vr=17+to.r.spd*.05,need=G.run/vr+clamp((13-al)/38,0,.30)*Math.min(1,G.run/6)+G.tc,T0=.50+pd*.0135;if(need>T0+.62)return null;const O=A.P.filter(z=>z.team!==tm),rd=z=>Math.hypot(rim-z.x,25-z.y),on=O.reduce((a,z)=>Math.hypot(z.x-to.x,z.y-to.y)<Math.hypot(a.x-to.x,a.y-to.y)?z:a),nc=Math.min(...O.map(z=>Math.hypot(z.x-C[0],z.y-C[2])));
 return Object.assign(G,{T:Math.max(T0,need),base,open:((to.cut&&to.cut.k&&(to.cut.go||to.cut.k!=='back')||A.brk>0||A.pr&&A.pr.s===to&&A.pr.ph==='roll'&&!A.pr.pop)&&al>9&&rd(to)<24&&(rd(to)<rd(on)-1.4||Math.hypot(on.x-to.x,on.y-to.y)>5)&&nc>4.4)});}
"""+s[b:]
a=s.index("function arcOopFly(dt){");b=s.index("/* send your best leaper to the rim: baseline")
s=s[:a]+r"""function arcOopFly(dt){const A=ARC,s=A.ball.pass,q=s.to,o=s.o;q.cut=null;
 if(!s.oj){/* pick the finish now, so the whole jump belongs to it */A.oopB=o.base;q.oj=null;const ty=arcDunkType(q,3,9,"oop"),G=ojGeo(q,ty);if(["oopr","oopt"].includes(ty))s.dur+=G.tc-o.tc;Object.assign(o,G);s.oj={ty,o,a:-1,p0:[q.x,q.y],v0:[q.vx,q.vy]};q.oj=s.oj;}
 const J=s.oj,tj=Math.max(.05,s.dur-o.tc);if(q.oj!==J)q.oj=J;q.vz=0;
 if(s.t<tj){/* the run: his own speed now, his takeoff speed at the end, no stops in between */const L=Math.hypot(o.TP[0]-J.p0[0],o.TP[1]-J.p0[1]),lim=1.6*L,u=clamp(s.t/tj,0,1),u2=u*u,u3=u2*u,cl=(x,y)=>{const m=Math.hypot(x,y)*tj;return m>lim?lim/m:1;},vj=o.J/o.Ta*1.6,k0=cl(J.v0[0],J.v0[1])*tj,k1=cl(o.ux*vj,o.uy*vj)*tj,h=(a,b,c,d)=>(2*u3-3*u2+1)*a+(u3-2*u2+u)*b*k0+(3*u2-2*u3)*c+(u3-u2)*d*k1,x=h(J.p0[0],J.v0[0],o.TP[0],o.ux*vj),y=h(J.p0[1],J.v0[1],o.TP[1],o.uy*vj);let vx=(x-q.x)/Math.max(dt,.004),vy=(y-q.y)/Math.max(dt,.004);const m=Math.hypot(vx,vy);if(m>27){vx*=27/m;vy*=27/m;}q.z=0;q.vx=vx;q.vy=vy;return;}
 if(!s.up){s.up=[q.x-o.TP[0],q.y-o.TP[1]];arcSfx("squeak");}
 const a=Math.min(o.tc,s.t-tj),e=a/o.Ta,f=1-clamp(a/o.tc,0,1);J.a=a;q.vx=q.vy=0;q.ap="a";q.x=o.TP[0]+(o.E[0]-o.TP[0])*e+s.up[0]*f;q.y=o.TP[1]+(o.E[1]-o.TP[1])*e+s.up[1]*f;q.z=Math.max(.02,o.v0*a-DKG*a*a/2);
 /* whoever is close goes up with him */
 if(!s.ch&&s.dur-s.t<.27){s.ch=1;const z=A.P.filter(z=>z.team!==q.team&&z!==A.P[A.ctrl]&&z.z<=0&&!z.kd9&&!(z.stuck>0)).sort((m,n)=>Math.hypot(m.x-o.C[0],m.y-o.C[2])-Math.hypot(n.x-o.C[0],n.y-o.C[2]))[0];if(z&&Math.hypot(z.x-o.C[0],z.y-o.C[2])<4.8){z.vz=11.5;z.vx*=.5;z.vy*=.5;}}}
function arcOopCatch(s){const A=ARC,b=A.ball,q=s.to,o=s.o,f=s.from,O=A.P.filter(z=>z.team!==q.team).sort((a,c)=>Math.hypot(a.x-o.C[0],a.y-o.C[2])-Math.hypot(c.x-o.C[0],c.y-o.C[2]))[0],od=Math.hypot(O.x-o.C[0],O.y-o.C[2]),air=O.z>.5;
 /* a man on the floor can't touch a ball two feet over the rim. A bad pass, a crowd, or a guy who isn't really a lob threat goes wrong */
 const brk=od<3?(air?.20+O.r.blk/230:.05):od<4.4&&air?.09:0,bad=clamp(.21-f.r.pas/520,.02,.15)+(f.oob?.30:0)+(o.open?0:.17)+clamp((70-q.r.dnk)/70,0,.14)+Math.min(.30,(A.oopN||[0,0])[q.team]*.05),r=R();A.oopN=A.oopN||[0,0];A.oopN[q.team]+=1;b.pass=null;
 const down=()=>{q.oj=null;q.vz=o.v0-DKG*o.tc;q.vx=o.ux*o.J/o.Ta*.6;q.vy=o.uy*o.J/o.Ta*.6;};
 if(r<brk+bad){const tip=r<brk;if(!tip&&R()<.42){/* not where he wanted it: he just brings it down */down();b.h=q;q.oob=0;if(q.team===0)A.ctrl=A.P.indexOf(q);arcSay(`${arcName(q)} has to come down with it.`);return;}
  b.h=null;b.free=true;b.x=o.C[0];b.y=o.C[2];b.z=o.C[1]-.3;if(tip){b.vz=3+R()*3;b.vx=-dirOf(q.team)*(6+R()*7);b.vy=(R()-.5)*14;}else{/* off his fingertips and on its way */const L=Math.hypot(o.C[0]-s.sx,o.C[2]-s.sy)||1,v=5+R()*4;b.vz=-1.5;b.vx=(o.C[0]-s.sx)/L*v;b.vy=(o.C[2]-s.sy)/L*v+(R()-.5)*4;}
  down();if(tip){arcSay(`${arcName(O)} breaks up the lob!`,"DENIED!");arcSfx("block");}else arcSay(`${arcName(q)} can't corral the lob.`);return;}
 b.h=q;q.oob=0;if(q.team===0)A.ctrl=A.P.indexOf(q);A.lobBy=q;A.oopB=o.base;arcShoot(q,.95,"oop");q.oj=null;}
/* legs and back in the air before the ball gets there: the same curve the dunk finishes */
function ojBody(st,q,o,P){const J=q.oj,K=DKP[J.ty]||DKP.one,H=o.H,up=v=>clamp((v-.80*H)/(.32*H),0,1);dkPut(P,dkCurve(K,Math.max(0,J.a)/J.o.Ta),1,{sR:24*up(q.hR[1]),sL:24*up(q.hL[1])});dkFeet(P,st,(o.z||0)/st.k,false);}
"""+s[b:]
r(" if(put){P.tg=0;"," if(put&&q.oj&&ty!==\"put\"){const o=q.oj.o;Object.assign(P,{tg:0,ta:o.Ta-o.tc,air:1,oj:o,gx:q.x,gy:q.y,ex:o.E[0],ey:o.E[1],ux:o.ux,uy:o.uy,a1:Math.atan2(o.uy,o.ux),v0:0});return dkDone(P);}\n if(put){P.tg=0;")
r("q.z=P.air?P.z*(1-e)","q.z=P.oj?Math.max(0,P.oj.v0*(a+P.oj.tc)-DKG*(a+P.oj.tc)*(a+P.oj.tc)/2):P.air?P.z*(1-e)")
r("const v0=P.air?0:Math.max","const v0=P.oj?Math.max(-3.5,P.oj.v0-DKG*P.oj.Ta):P.air?0:Math.max")
r("V=dkCurve(K,pl.air?.34+a*.66:a);","V=dkCurve(K,pl.oj?(pl.oj.tc+a*pl.ta)/pl.oj.Ta:pl.air?.34+a*.66:a);")
r('else if(o.mode==="dunk"){dkBody(st,q,o,P,dt);','else if(o.mode==="dunk"){if(q.dk)dkBody(st,q,o,P,dt);else ojBody(st,q,o,P);')
r("  else{q.hk8=0;if(S&&S.mv)o.mode=\"mv\";","  else if(q.oj&&b.pass&&b.pass.oj===q.oj&&q.oj.a>=0){q.hk8=0;o.mode='dunk';o.ik={L:q.hL.slice(),R:q.hR.slice()};if(S)S.ov=null;}\n  else{q.hk8=0;if(S&&S.mv)o.mode=\"mv\";")
# arms swing up to the ball
r("  if(q.pas>0){L=[-.35,.74*H,1.9]","  if(q.oj&&b.pass&&b.pass.oj===q.oj&&q.oj.a>=0&&!q.dk){}else if(q.pas>0){L=[-.35,.74*H,1.9]")
r("const m=1-Math.exp(-dt*hk);if(!q.hL)","if(q.oj&&b.pass&&b.pass.oj===q.oj&&q.oj.a>=0&&!q.dk){const u=dkS(q.oj.a/(q.oj.o.tc*.86)),w2=!!(DUNKS[q.oj.ty]||{}).two;R_=g3V.mix([.75,.50*H,.35],[w2?.40:.26,1.17*H,.14],u);L=g3V.mix([-.75,.50*H,.35],w2?[-.40,1.17*H,.14]:[-1.05,.92*H,.60],u);hk=60;}\n  const m=1-Math.exp(-dt*hk);if(!q.hL)")
# the passer really throws it
r("if(S&&!b.pass.o){S.mv=null;","if(S){S.mv=null;")
r("b.pass.from.hp.ov.hold&&!b.pass.o&&b.pass","b.pass.from.hp.ov.hold&&b.pass")
r("f=g.hp&&!s.o&&s.dur>.2?","f=g.hp&&s.dur>.2?")
r("if(s.o)p[1]+=4*f*(1-f)*32.2*s.dur*s.dur/8;","if(s.o){const T9=g.hp&&s.dur>.2?s.dur-.10:s.dur;p[1]+=4*f*(1-f)*32.2*T9*T9/8;}")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok dunk2")
