import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("/* ============ dunk packages ============ */",'''/* ============ alley-oops ============ */
/* can this teammate be thrown a lob, where is it caught, how long does it hang, and is it open */
function arcOop(from,to){const A=ARC,tm=from.team,rim=rimOf(tm),d=dirOf(tm),H=(to.p.ht||78)/12;if(to===from||to.r.dnk<58||to.z>0||to.stuck>0||!(A.crossed||A.brk>0))return null;const sd=to.y>=25?1:-1,base=mir(tm,to.x)>84.5&&Math.abs(to.y-25)>6,C=[rim-d*(base?.7:2.0),10.9,25+sd*(base?2.1:.8)];let ux=C[0]-to.x,uy=C[2]-to.y;const L=Math.hypot(ux,uy)||1;ux/=L;uy/=L;const run=Math.max(0,L-5.4),TP=[C[0]-ux*Math.min(5.4,L),C[2]-uy*Math.min(5.4,L)],pd=Math.hypot(C[0]-from.x,C[2]-from.y);if(pd<6||pd>52)return null;
 const T0=.58+pd*.0145,need=run/(23+to.r.spd*.05)+.36;if(need>T0+.38)return null;const O=A.P.filter(z=>z.team!==tm),rd=z=>Math.hypot(rim-z.x,25-z.y),on=O.reduce((a,z)=>Math.hypot(z.x-to.x,z.y-to.y)<Math.hypot(a.x-to.x,a.y-to.y)?z:a),nc=Math.min(...O.map(z=>Math.hypot(z.x-C[0],z.y-C[2])));
 return {T:Math.max(T0,need),C,TP,ux,uy,base,zc:clamp(10.9-H*1.13,1.4,4.7),open:((to.cut&&to.cut.k&&(to.cut.go||to.cut.k!=='back')||A.brk>0)&&(to.vx*ux+to.vy*uy)>9&&rd(to)<24&&(rd(to)<rd(on)-1.4||Math.hypot(on.x-to.x,on.y-to.y)>5)&&nc>4.4)};}
function arcOopBest(me,dir){const A=ARC;let b=null,bs=-1e9;A.P.filter(q=>q.team===me.team&&q!==me).forEach(q=>{const o=arcOop(me,q);if(!o)return;const rd=Math.hypot(rimOf(q.team)-q.x,25-q.y);if(!o.open&&rd>13)return;let v=(o.open?10:0)+q.r.dnk/18+(q.cut?2:0);if(dir&&dir.m){const x=q.x-me.x,y=q.y-me.y,L=Math.hypot(x,y)||1;v+=(x*dir.x+y*dir.y)/L*7;}if(v>bs){bs=v;b={to:q,o};}});return b;}
/* the receiver times his run, leaves his feet, and meets the ball above the rim */
function arcOopFly(dt){const s=ARC.ball.pass,o=s.o,q=s.to,tj=s.dur-.36;q.cut=null;q.vz=0;if(s.t<tj){const dx=o.TP[0]-q.x,dy=o.TP[1]-q.y,L=Math.hypot(dx,dy),v=Math.min(31,L/Math.max(.02,tj-s.t));q.z=0;q.vx=L>.05?dx/L*v:0;q.vy=L>.05?dy/L*v:0;return;}
 if(!s.up){s.up=[q.x,q.y];arcSfx("squeak");}const u=clamp((s.t-tj)/.36,0,1);q.vx=q.vy=0;q.x=s.up[0]+(o.C[0]-o.ux*.95-s.up[0])*u;q.y=s.up[1]+(o.C[2]-o.uy*.95-s.up[1])*u;q.z=o.zc*Math.sin(u*Math.PI/2);}
function arcOopCatch(s){const A=ARC,b=A.ball,q=s.to,o=s.o,f=s.from,O=A.P.filter(z=>z.team!==q.team).sort((a,c)=>Math.hypot(a.x-o.C[0],a.y-o.C[2])-Math.hypot(c.x-o.C[0],c.y-o.C[2]))[0],od=Math.hypot(O.x-o.C[0],O.y-o.C[2]);const brk=od<3?.10+O.r.blk/240+(O.z>.5?.18:0):od<4.4?.06:0,bad=clamp(.20-f.r.pas/520,.02,.15)+(o.open?0:.24)+Math.min(.30,(A.oopN||[0,0])[q.team]*.07);A.oopN=A.oopN||[0,0];A.oopN[q.team]+=1;const r=R();b.pass=null;
 if(r<brk+bad){b.h=null;b.free=true;b.x=o.C[0];b.y=o.C[2];b.z=10.2;b.vz=r<brk?5:1;b.vx=-dirOf(q.team)*(5+R()*7);b.vy=(R()-.5)*14;q.vz=-1;if(r<brk){O.vz=Math.max(O.vz,9);arcSay(`${arcName(O)} breaks up the lob!`,"DENIED!");arcSfx("block");}else arcSay(`${arcName(q)} can't corral the lob.`);return;}
 b.h=q;q.oob=0;if(q.team===0)A.ctrl=A.P.indexOf(q);A.lobBy=q;A.oopB=o.base;arcShoot(q,.95,"oop");}
/* send your best leaper to the rim: baseline if he is in the corner, back door from the wing */
function arcCallOop(){const A=ARC;if(!A||A.paused||A.off!==0||A.state!=="live")return;const me=A.P[A.ctrl],c=arcMates().filter(q=>q.r.dnk>=58&&!q.scr).sort((a,b)=>b.r.dnk-a.r.dnk+(Math.hypot(a.x-rimOf(0),a.y-25)-Math.hypot(b.x-rimOf(0),b.y-25))*.25)[0];if(!c){arcSay("Nobody out there can finish a lob.");return;}arcCut(c);arcSay(`${arcName(c)} ${c.cut.k==="base"?"sneaks along the baseline":"cuts back door"}. Throw it up!`);}
function arcCut(z){const sd=z.y>25?1:-1,cx=mir(z.team,z.x),k=cx>79&&Math.abs(z.y-25)>9?"base":Math.abs(z.y-25)>8?"back":"dive";z.cut={t:2.5,k,sd,s:-sd,x:z.x,y:z.y};}
/* ============ dunk packages ============ */''')
r('put:{t:.36,','oop1:{t:.27,hang:.48,ap:"split",bump:.1,air:1,say:"catches the lob and flushes it with one hand"},oop2:{t:.27,hang:.70,ap:"two",two:1,bump:.1,air:1,say:"goes up, gets the lob and hammers it with two"},oopt:{t:.37,hang:.44,ap:"split",bump:.35,air:1,say:"catches the lob behind his head and tomahawks it"},oopr:{t:.38,hang:.46,ap:"one",two:1,rot:Math.PI,bump:.3,air:1,say:"catches it off the baseline and slams it in reverse"},put:{air:1,t:.36,')
r('if(lob==="put")return "put";','if(lob==="put")return "put";if(lob==="oop")return A.oopB&&k>=68&&R()<.75?"oopr":big?(k>=80?L("oop2","oop2","oopt"):"oop2"):k>=76?L("oop1","oopt","oop2"):"oop1";')
r('base=lob==="put"?.88:','base=lob==="oop"?.98:lob==="put"?.88:')
r('(lob==="put"?0:d-5)','(typeof lob==="string"?0:d-5)')
r('put=k.ty==="put",g0','put=!!D.air,g0')
r('oop?"ALLEY-OOP!"','oop?(s.dty==="oopr"?"REVERSE OOP!":"ALLEY-OOP!")')
# pose
r('rev=ty==="rev",put=ty==="put",','rev=ty==="rev"||ty==="oopr",put=!!D.air,')
r('put?[[0,S],[.45,[0,1.20*H,.05*s]],[1,end]]','put?[[0,S],ty==="oopt"?[.46,[.28*s,1.05*H,-.62*s]]:ty==="oopr"?[.55,[0,1.20*H,-.10*s]]:[.42,[(two?0:.22)*s,1.20*H,.02*s]],...(ty==="oopt"?[[.76,[.18*s,1.19*H,.40*s]]]:[]),[1,end]]')
# throwing it
r('const lb=q.team===0&&(A.pk===\'l\'||A.keys.Shift&&!GP.use&&!A.kb)&&A.state==="live"&&to.r.dnk>=58&&Math.hypot(rimOf(0)-to.x,25-to.y)<13&&A.crossed;if(lb)arcSay(`${arcName(q)} throws it up...`);','const oo=A.oopTo&&A.oopTo.to===to&&A.state==="live"?A.oopTo.o:null,lb=!!oo;A.oopTo=null;if(lb)arcSay(`${arcName(q)} throws it up to ${arcName(to)}...`);')
r("A.ball.pass={from:q,to,lob:lb,k:A.pk||'c',t:0,dur:Math.max(","A.ball.pass={from:q,to,lob:lb,o:oo,k:lb?'l':A.pk||'c',t:0,dur:lb?oo.T:Math.max(")
i=s.index("if(b.pass.lob){const to=b.pass.to;");j=s.index("to.vz=14;}",i)+len("to.vz=14;}");s=s[:i]+"if(b.pass.lob)arcOopFly(dt);"+s[j:]
r("else if(f>=1){const lob=b.pass.lob;b.pass=null;","else if(f>=1&&b.pass.lob)arcOopCatch(b.pass);else if(f>=1){const lob=false;b.pass=null;")
r('if(k==="l"){const near=arcMates().filter(q=>q.r.dnk>=55&&Math.hypot(rimOf(0)-q.x,25-q.y)<15).sort((a,b)=>arcContest(b)-arcContest(a))[0];if(near&&A.crossed){arcPassTo(me,near);A.pk=null;return;}}','if(k==="l"){const c=arcOopBest(me,d.m?d:null);if(c){A.oopTo=c;arcPassTo(me,c.to);A.pk=null;return;}}')
r("if(A.ball.h===me){arcPassFrom(me,","if(A.ball.h===me){if(A.keys.Shift&&!GP.use&&!A.kb){const c=arcOopBest(me,null);if(c&&c.o.open){A.oopTo=c;arcPassTo(me,c.to);return;}}arcPassFrom(me,")
# the ball's path to the rim
r("p=g3V.mix(a,e,f);const pk=s.k;","if(s.o)e=s.o.C;p=g3V.mix(a,e,f);const pk=s.k;if(s.o)p[1]+=4*f*(1-f)*32.2*s.dur*s.dur/8;else ")
r("to=s.to,e=W(to,[0,.72*g3Look2(to).H,1.2]);","to=s.to;let e=W(to,[0,.72*g3Look2(to).H,1.2]);")
# cuts
r("const z=pick(c);z.cut={t:1.5,s:z.y>25?-1:1};","A.cutT=2.4+R()*2.2;const z=R()<.55?c.slice().sort((a,b)=>b.r.dnk-a.r.dnk)[0]:pick(c);if(z.r.dnk>=58&&R()<.55)arcCut(z);else z.cut={t:1.5,s:z.y>25?-1:1};")
r("if(q.cut){q.cut.t-=dt;if(q.cut.t<=0){q.cut=null;}else return","if(q.cut){const c=q.cut;c.t-=dt;if(c.t<=0){q.cut=null;}else if(c.k){const el=2.5-c.t;if(c.k==='base'){const near=Math.abs(q.y-25)<9.5;return near?[mir(off,88.5),25+c.sd*4.2,1.25]:[mir(off,91.2),25+c.sd*8.6,1.32];}if(c.k==='back'){if(el<.42)return [mir(off,Math.max(60,mir(off,c.x)-4)),c.y+c.sd*2,1.0];if(!c.go){c.go=1;const D=arcNearest(q,1-q.team);if(D&&Math.hypot(D.x-q.x,D.y-q.y)<9&&R()<.62)D.lag=.55;arcSfx('squeak');}}return [mir(off,87),25+c.sd*2.6,1.36];}else return")
# computer throws them too
r("if(con<3&&R()<.45)arcPassFrom(h,null);}","if((A.oopCd||0)<=0&&R()<.22){const c=arcOopBest(h,null);if(c&&c.o.open){A.oopCd=38;A.oopTo=c;arcPassTo(h,c.to);return;}}if(con<3&&R()<.45)arcPassFrom(h,null);}")
r("A.brk=Math.max(0,(A.brk||0)-dt);","A.brk=Math.max(0,(A.brk||0)-dt);A.oopCd=Math.max(0,(A.oopCd||0)-dt);if(A.oopN)A.oopN=A.oopN.map(v=>Math.max(0,v-dt/45));")
# show who is open for one
r("const SL=skPlay(q).slice(0,2),z=","if(A.off===0&&h===me&&!ic&&A.state==='live'){const o=arcOop(me,q);if(o&&o.open){const pu=.5+.5*Math.sin(g.t*11),bx=clamp(p[0],34,g.cw-34),by=p[1]-36;c.strokeStyle=`rgba(255,189,26,${.55+pu*.45})`;c.lineWidth=2.5;c.beginPath();c.arc(p[0],p[1]-7,12+pu*3,0,7);c.stroke();c.fillStyle='#ffbd1a';c.font=g3Font(900,13);const tx=GP.use?'LOB '+gpName('t'):A.kb?'LOB (I)':'LOB',w=c.measureText(tx).width+12;c.fillRect(bx-w/2,by-9,w,18);c.fillStyle='#14181f';c.fillText(tx,bx,by+.5);}}const SL=skPlay(q).slice(0,2),z=")
# call for the cut
r("if(hit(12))arcCam();","if(hit(12))arcCam();if(hit(13))arcCallOop();")
r('if(k==="h")A.l2=true;','if(k==="h")A.l2=true;if(k==="o"&&!e.repeat)arcCallOop();')
r('${row("D-pad up","Camera","Camera")}','${row("D-pad up","Camera","Camera")}${row("D-pad down","Call a cut for an alley-oop","")}')
r("I lob or double team,","I lob or double team, O call an alley-oop cut,")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok oop")
