import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("function arcAhead(q){");s=s[:i]+open("finish.js").read()+s[i:]
# --- choosing the finish and the odds
r("const eS=(()=>{if(d>12||three)return 0;","let fty=null,fnq=null,cn9=con;const eS=(()=>{if(d>12||three)return 0;")
r("if(lob||fin&&!nd9&&(q.team===0","if(lob||fin&&fin!=='flt'&&!nd9&&(q.team===0")
r('else if(fin||d<3.4&&!q.z){kind="lay";base=.55;rat=q.r.fin;}','else if(fin||d<3.4&&!q.z){fty=A.gl?fin==="flt"?lyFlt(q):lyPick(q,d,con):null;if(fty&&LAYS[fty].fl||fin==="flt"){kind="mid";base=.475-Math.max(0,d-8)*.010;rat=lyTouch(q);}else{kind="lay";base=(.55+clamp((con-3)/3,0,1)*.11)*(fty?LAYS[fty].k:1);rat=q.r.fin;}if(fty){fnq=lyPlan(q,fty,rim);cn9=lyCon(q,fnq,con);}}')
r("arcCF(q,kind,con+(kind==='dunk'?0:sz*.9))","arcCF(q,kind,cn9+(fty?LAYS[fty].fl?1.5:LAYS[fty].c:0)+(kind==='dunk'?0:sz*.9))")
r('(kind==="dunk"?.13*(q.i>=3?.75:1):.2)','(kind==="dunk"?.13*(q.i>=3?.75:1):fty?LAYS[fty].bl:.2)')
r("foul=R()<arcFoulP(q,fD,kind,d,con,sz);","foul=R()<arcFoulP(q,fD,kind,d,con,sz)*(fty&&LAYS[fty].fl?.5:1),fnp=fnq;")
r("A.ball.shot={by:q,dkp,","A.ball.shot={by:q,dkp,fnp,fty,")
r('kind==="lay"&&A.gl?.80:','fnp?fnp.rt+.5:kind==="lay"&&A.gl?.80:')
r("arc:formOf(q).arc,airb:kind!==","arc:fnp&&LAYS[fty].fl?.17:formOf(q).arc,airb:kind!==")
r("if(fin&&d<9&&!lob){const D=arcOnBody(q,3.3)","if(fin&&d<9&&!lob&&!(fty&&LAYS[fty].fl)){const D=arcOnBody(q,3.3)")
# guards who can barely dunk lay it in
r("bigIn||arcAhead(q)?.9:.6))&&q.r.dnk>=55)","bigIn||arcAhead(q)?.9:.6)*(q.i<3&&A.gl?clamp((q.r.dnk-54)/30,.05,1):q.i===3?.85:1))&&q.r.dnk>=55)")
# --- start it
r('if(b.shot.kind==="lay"&&!q.dk){const dd=','if(b.shot.fnp){q.dk={t:0,T:b.shot.fnp.T,lay:1,pl:b.shot.fnp,ty:b.shot.fty,x:q.x,y:q.y,z:q.z,rim:b.shot.rim,d:dirOf(q.team),made:b.shot.made};q.fol=0;q.kd9=null;}else if(b.shot.kind==="lay"&&!q.dk){const dd=')
r("s.bank=s.kind==='lay'","s.bank=!s.fnp&&s.kind==='lay'")
r("if(k.lay){const e=1-Math.pow(1-f,1.7)","if(k.lay&&k.pl){lyStep(q,k,dt);return;}if(k.lay){const e=1-Math.pow(1-f,1.7)")
r("else if(q.dk&&q.dk.pl)want=q.dk.pl.a1;","else if(q.dk&&q.dk.pl)want=q.dk.lay&&q.dk.a!==undefined?q.dk.a:q.dk.pl.a1;")
r('q.dk&&q.dk.ty&&DUNKS[q.dk.ty].air','q.dk&&q.dk.ty&&(DUNKS[q.dk.ty]||{}).air')
# --- hands: right-hander math, then a mirror for lefties
r(" const S=q.shS;let B,R,L,cr=null,ln=0;"," const hd9=q.dk&&q.dk.pl&&q.dk.pl.hd<0,S=hd9?lyMir(q.shS):q.shS;let B,R,L,cr=null,ln=0;")
r(" if(q.dk&&q.dk.lay){const f="," if(q.dk&&q.dk.lay&&q.dk.pl){const Z=lyHands(q,H,s,S);B=Z.B;R=Z.R;L=Z.L;q.wr=Z.wr;q.wl=Z.wl;q.elR=Z.eR;q.elL=Z.eL;q.jsh=false;q.shB=B;}\n else if(q.dk&&q.dk.lay){const f=")
r(" q.cr=cr===null?q.cr:cr;q.ln=ln;return {L,R};}"," q.cr=cr===null?q.cr:cr;q.ln=ln;if(hd9)return lyFlip(q,{L,R});return {L,R};}")
# --- body
r('if(q.dk&&q.dk.lay){o.mode="lay";','if(q.dk&&q.dk.lay&&!q.dk.pl){o.mode="lay";')
r('o.mode="dunk";o.rot=(DUNKS[q.dk.ty]||DUNKS.one).rot;','o.mode="dunk";o.rot=q.dk.lay?0:(DUNKS[q.dk.ty]||DUNKS.one).rot;')
r("function dkBody(st,q,o,P,dt){const k=q.dk,pl=k.pl,s=q.sd<0?-1:1,","function dkBody(st,q,o,P,dt){if(q.dk.lay)return lyBody(st,q,o,P,dt);const k=q.dk,pl=k.pl,s=pl.hd<0?-1:1,")
r("sR:(s>0?1:0)*24*up(q.hR[1])+(D.two?20*up(q.hL[1]):0),sL:(s<0?1:0)*24*up(q.hR[1])+(D.two?20*up(q.hL[1]):0)};if(s<0&&D.two)sh.sR=sh.sL;","sR:24*up(q.hR[1]),sL:24*up(q.hL[1])};")
# dunks use the outside hand too, if he has the hops for it
r("a1:Math.atan2(uy,ux)};\n if(put)","a1:Math.atan2(uy,ux),hd:!put&&!two&&k>=72&&Math.abs(q.y-25)>4&&ty!=='rev'?lySide(q,4):1};\n if(put)")
r("P=dkPlan(q,ty,k.rim);P.tg=k.t;","P=dkPlan(q,ty,k.rim);P.hd=k.pl.hd;P.tg=k.t;")
r("return [-n*dx+c*dy,z-(q.z||0),c*dx+n*dy];},px=","return [(-n*dx+c*dy)*(pl.hd||1),z-(q.z||0),c*dx+n*dy];},px=")
r("const flip=c*pl.ux+n*pl.uy<0?-1:1;","const flip=(c*pl.ux+n*pl.uy<0?-1:1)*(pl.hd||1);")
# --- the ball leaves the hand when he lets go
r('const t0=s.kind==="lay"?.385:.075;','const t0=s.fnp?s.fnp.rt:s.kind==="lay"?.385:.075;')
r(" if(lay){const T=[];for(const t of"," if(s.fnp&&!LAYS[s.fty].fl){const L=lyLaunch(s,a);if(L)best={v:L.v,w:[0,0,0]};}\n if(lay&&!best){const T=[];for(const t of")
# a jump at the ball only counts when the ball is leaving his hand
r('if(f<.35&&s.kind!=="dunk"){const bl=A.P.find(z=>z.team!==s.by.team&&z.z>2.5&&Math.hypot(z.x-b.x,z.y-b.y)<2.6);if(bl&&R()<bl.r.blk/100*.5)','if(s.fnp){b.x=s.by.x+(s.rim-s.by.x)*.25;b.y=s.by.y+(25-s.by.y)*.25;}if(s.fnp?s.t>s.fnp.rt-.10&&s.t<s.fnp.rt+.07:f<.35&&s.kind!=="dunk"){const fl=s.fnp&&LAYS[s.fty].fl,bl=A.P.find(z=>z.team!==s.by.team&&z.z>(fl?3:2.5)&&Math.hypot(z.x-b.x,z.y-b.y)<(fl?2.0:2.6));if(bl&&R()<bl.r.blk/100*(!s.fnp?.5:bl===A.P[A.ctrl]?(s.fty==="acro"?.10:fl?.12:.24):.012))')
# --- the CPU looks for it
r(" A.br9-=dt;const lanes=arcLane(h),fast=A.brk>0;if("," if(!HD&&!arcNeed3(1)&&lyCpuFlt(h,dt,d,con))return;\n A.br9-=dt;const lanes=arcLane(h),fast=A.brk>0;if(")
# --- your button
r("if(down){if(me.z>0)return;if(A.ball.h===me&&A.state===\"live\"&&!(A.md9","if(down){if(me.z>0)return;if(A.gl&&A.md9&&A.ball.h===me&&A.state===\"live\"&&!me.post){const dx=rimOf(0)-me.x,dy=25-me.y,d=Math.hypot(dx,dy)||1,sp=Math.hypot(me.vx,me.vy);if(d>4&&d<15&&sp>5&&(me.vx*dx+me.vy*dy)/d>sp*.25){A.aDown=0;me.mvT=0;A.md9=false;arcShoot(me,.74+R()*.22,false,\"flt\");return;}}if(A.ball.h===me&&A.state===\"live\"&&!(A.md9")
# --- words
r('s.kind==="lay"?"finishes at the rim":','s.fty?LAYS[s.fty].say:s.kind==="lay"?"finishes at the rim":')
r('"FROM WAY OUT!"})[s.dty]||"SLAM!":s.pts===3?"SPLASH!":null','"FROM WAY OUT!"})[s.dty]||"SLAM!":s.pts===3?"SPLASH!":s.fty==="euro"?"EURO STEP!":s.fty==="acro"?"HANG TIME!":null')
r('else if(s.kind==="lay"){v=1.2;n="Layup";}','else if(s.fty){v={euro:2,acro:2.4,rvl:1.8,flt:1.5,run:1.6}[s.fty]||1.2;n=LAYS[s.fty].n;}else if(s.kind==="lay"){v=1.2;n="Layup";}')
r('[md+" + "+n("shoot"),"Fadeaway or floater"]','[n("shoot")+" near the rim","Layup. Push the stick sideways for a euro step, keep holding to hang and switch hands"],[md+" + "+n("shoot"),"Driving: floater. Standing: fadeaway"]')
r("or keep holding it through the jump and he shows off.","or keep holding it through the jump and he shows off. <b>Layups:</b> shoot on a drive and he picks the right finish. Push sideways as you shoot for a euro step, or keep holding to hang and switch hands.")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok finish")
