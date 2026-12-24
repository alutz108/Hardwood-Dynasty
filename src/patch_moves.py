import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("/* center-hung scoreboard */",open("moves.js").read()+"/* center-hung scoreboard */")
r("players.js?v=1","players2.js")
# gaits
i=s.index('const N=set==="free",sf=N?"N":hand,');j=s.index("hpMix(P,st.A,e*e*(3-2*e));}",i)+len("hpMix(P,st.A,e*e*(3-2*e));}");s=s[:i]+'const N=set==="free";hpLoco(st,P,N,hand,sp,k,dt);'+s[j:]
r("df=hpWrap(mv-yaw);want=Math.abs(df)<1.75?mv:mv+Math.PI;","df=hpWrap(mv-yaw),ad=Math.abs(Math.abs(df)-1.57);st.sdd=set==='ball'&&sp<(st.sdd?9.5:8)&&ad<(st.sdd?.8:.6);st.sdg=df>0?1:-1;want=Math.abs(df)<1.75?mv:mv+Math.PI;")
r("want=st.bk?mv+Math.PI:mv;}else st.bk=false;","want=st.bk?mv+Math.PI:mv;if(st.sdd){want=yaw;st.bk=false;}}else{st.bk=false;st.sdd=false;}")
# overlays
r(" if(st.bl>0){st.bl-=dt;"," hpOver(st,P,dt);\n if(st.bl>0){st.bl-=dt;")
r("else if(q.pas>0){o.ik=","else if(q.pas>0&&!(S&&S.ov)){o.ik=")
r("if(q.pas>0||has)o.ik={L:q.hL.slice(),R:q.hR.slice()};}","if((q.pas>0||has)&&!(S&&S.ov))o.ik={L:q.hL.slice(),R:q.hR.slice()};if(S&&S.ov&&S.ov.hold)o.ik=null;}")
r("g.hp.frame=(g.hp.frame||0)+1;","g.hp.frame=(g.hp.frame||0)+1;hpEvents(g,A,dt);")
r("const w=hpW(T,B);q.hpb=w;","const w=T.ov&&T.ov.hold&&o.mode!=='shot'&&o.mode!=='lay'?g3V.mix(hpW(T,B),hpHold(T),clamp((T.ov.ww||0)*1.6,0,1)):hpW(T,B);q.hpb=w;")
r('||o.mode==="loco"&&o.set==="ball"&&!(q.mvT>0&&q.mvB)){const B=','||o.mode==="jump"&&T.ov&&T.ov.hold||o.mode==="loco"&&(o.set==="ball"||T.ov&&T.ov.hold)&&!(q.mvT>0&&q.mvB)){const B=')
# moves
i=s.index("S.mv=q.mvK===\"spin\"?{c:");j=s.index("S.mv.id=",i);s=s[:i]+"S.mv=hpMove(q,S,sp);"+s[j:]
r('["cross","legs","back","spin"].includes(q.mvK)','["cross","legs","back","spin","hes"].includes(q.mvK)')
r("if(S&&S.mv&&(!has||shooting||","if(S&&S.mv&&(!has&&!S.mv.nb||shooting||");r('["inout","hes","step"].includes(q.mvK)','["inout","step"].includes(q.mvK)')
r("else hpRunLegs(","else if(!m.nb)hpRunLegs(")
# finishes
r("lay:1,T:.66,","lay:1,lc:hpLayPick(q,arcContest(q)),T:.66,")
r('if(q.dk&&q.dk.lay){o.mode="lay";','if(q.dk&&q.dk.lay){o.mode="lay";o.lc=q.dk.lc;')
r('CL["layup"+hand]','CL[(o.lc||"layup")+hand]')
r('o.clip=HPF[fm.k]||"shot";','if(!q.hk8){q.hk8=1;q.hk9=(q.post||q.ps9>0)&&Math.hypot(rimOf(q.team)-q.rx,25-q.ry)<11.5;}o.clip=q.hk9?"hook":HPF[fm.k]||"shot";')
r("raw=q.team===0?(q.pmp>0?(.24-q.pmp)*1.9:","raw=q.team===0?(q.pmp>0?.1:")
r("(raw>fm.rt?Math.min(1.5,(raw-fm.rt)*3):0));}","(raw>fm.rt?Math.min(1.5,(raw-fm.rt)*3):0));if(q.pmp>0&&!jf){o.clip='pump';o.f=clamp(1-q.pmp/.5,0,1)*60;}}")
r("q.pmp=.24;","q.pmp=.5;")
r('  else if(S&&S.mv)o.mode="mv";','  else{q.hk8=0;if(S&&S.mv)o.mode="mv";')
# the chain above now needs its closing brace after the last branch
r("  const r=hpAnimate(q,Math.max(dt,1e-4),o);q.hpt=r.top;","  }const r=hpAnimate(q,Math.max(dt,1e-4),o);q.hpt=r.top;")
# passer turns to his man; the ball leaves after the wind-up
r("else if(q.dk||shooting||q.fol>0)want=","else if(q.pas>0&&q.ptg&&!q.dk&&!(q.fol>0))want=Math.atan2(q.ptg.ry-q.ry,q.ptg.rx-q.rx);else if(q.dk||shooting||q.fol>0)want=")
r("else if(b.pass){const s=b.pass,f=Math.min(1,s.t/s.dur),a=s.hx","else if(b.pass){const s=b.pass,f=g.hp&&!s.o&&s.dur>.2?clamp((s.t-.10)/(s.dur-.10),0,1):Math.min(1,s.t/s.dur),a=s.hx")
r("b.pass.hx=g.bp?g.bp.slice():null;}","b.pass.hx=b.pass.hx||(g.bp?g.bp.slice():null);}")
# reactions
r("if(by){g.net[","g.clT=2.4;g.clTm=t;if(by){if(bigp&&Math.random()<.4)by.fs9=.75;g.net[")
r("ik:up&&!ref&&!co?{L:o.hL,R:o.hR}:co&&o.hR[1]>5?{R:o.hR}:null});","ik:null});const S9=q.hp;if(o.ovk){if(!S9.ov||S9.ov.c!==o.ovk)S9.ov={c:o.ovk,f:(r*7)%30,r:.9+(r%4)*.1,loop:1,q:5};}else if(S9.ov)S9.ov.stop=1;")
r("cell:10+s,ph:0,amp:0,","cell:10+s,ovk:up?(i%3?'clap':'cheer'):g.clT>0&&g.clTm===s&&i%5!==2?'clap':null,ph:0,amp:0,")
r("cell:-1,ph:0,amp:0,mv:[1,0],crouch:0,lean:0,","cell:-1,ovk:g.clT>0&&g.clTm===s?'clap':sg?'point':Math.sin(t*.13+s*2)>-.2?'cross_arms':'hips',ph:0,amp:0,mv:[1,0],crouch:0,lean:0,")
# weight: a touch slower, more time to get going
r("(12.6+q.r.spd*.083)","(11.7+q.r.spd*.078)");r("(46+sq*.24)*(1-.42*","(40+sq*.21)*(1-.44*");r("q.post?.55:tb?1.33:1)","q.post?.55:tb?1.31:1)")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok moves")
