import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("function arcShoot(q,qual,lob,fin){",'''/* ============ dunk packages ============ */
/* t: flight time, hang: time on the rim, ap: legs, two: both hands, rot: body turn, bump: extra lift */
const DUNKS={one:{t:.56,hang:.34,ap:"one",bump:.35,say:"throws it down"},two:{t:.56,hang:.72,ap:"two",two:1,bump:.30,say:"hammers it home with two hands"},tom:{t:.62,hang:.46,ap:"split",bump:.75,say:"cocks it back and throws down a tomahawk"},wind:{t:.72,hang:.30,ap:"split",bump:1.0,say:"goes windmill"},cradle:{t:.72,hang:.34,ap:"split",bump:1.0,say:"rocks the cradle"},rev:{t:.68,hang:.44,ap:"one",two:1,rot:Math.PI,bump:.7,say:"finishes with a reverse slam"},spin:{t:.76,hang:.26,ap:"one",rot:Math.PI*2,bump:1.1,say:"goes three-sixty"},put:{t:.36,hang:.42,ap:"two",two:1,bump:.1,say:"cleans it up with a putback slam"},drop:{t:.50,hang:.85,ap:"two",two:1,bump:.15,say:"drop-steps and punishes the rim"}};
function arcAhead(q){const rim=rimOf(q.team),d=Math.hypot(rim-q.x,25-q.y);return !ARC.P.some(z=>z.team!==q.team&&Math.hypot(rim-z.x,25-z.y)<d-1);}
function arcDunkType(q,d,con,lob){const A=ARC,k=q.r.dnk,big=q.i>=3||(q.p.ht||78)>=81,sp=Math.hypot(q.vx,q.vy),open=con>4.5&&arcAhead(q),L=(...a)=>{const b=a.filter(x=>x!==A.ldt);return A.ldt=pick(b.length?b:a);};
 if(lob==="put")return "put";if(q.post)return "drop";if(lob)return big?L("two","tom"):k>=80?L("tom","one","rev"):L("one","two");
 if(open&&sp>11&&k>=70)return big?(k>=82?L("two","tom","rev"):L("two","tom")):k>=86?L("wind","spin","cradle","tom","rev"):k>=78?L("wind","tom","rev","cradle"):L("tom","rev","one");
 if(big)return d<5?"two":L("two","two","tom","one");if(Math.abs(q.y-25)>8&&k>=74&&con>3)return L("rev","one");return k>=76?L("tom","one"):L("one","two");}
function arcShoot(q,qual,lob,fin){''')
r('if(lob||fin&&(q.team===0?A.keys.Shift:R()<.6)&&q.r.dnk>=55)','const bigIn=q.i>=3&&d<5.2&&q.r.dnk>=60;let dty=null;if(lob||fin&&(q.team===0?A.keys.Shift||bigIn:R()<(bigIn||arcAhead(q)?.9:.6))&&q.r.dnk>=55)')
r('kind="dunk";base=lob?.80:con<3.2?.76:.9;','kind="dunk";dty=arcDunkType(q,d,con,lob);const near=arcNearest(q,1-q.team),adv=near?((q.p.ht||78)-(near.p.ht||78))*.012+(q.r.dnk-near.r.blk)*.0022:0;base=lob==="put"?.88:lob?.80:con<3.2?clamp(.72+adv,.52,.86):.93;')
r("if(blocker&&!lob&&R()<(blocker.r.blk/100)*(kind===\"dunk\"?.11:.2)*(blocker.z>0?2.2:1))","if(blocker&&!lob&&R()<(blocker.r.blk/100)*(kind===\"dunk\"?.13*(q.i>=3?.75:1):.2)*(blocker.z>0?2.2:1))")
r('kind==="dunk"?(A.gl?.56+Math.max(0,d-5)*.02:.35)','kind==="dunk"?(A.gl?DUNKS[dty].t+Math.max(0,(lob==="put"?0:d-5))*.022:.35)')
r('airb:kind!=="dunk"','dty,vic:kind==="dunk"&&blocker&&con<2.7&&Math.hypot(blocker.x-rim,blocker.y-25)<d+.3&&R()<.22+(q.r.dnk-60)/110?blocker:null,airb:kind!=="dunk"')
r('foul,rim};A.state="shot";}','foul,rim};if(dty&&A.ball.shot.vic&&A.ball.shot.vic.z<=0){const v=A.ball.shot.vic;v.vz=11.5;}A.state="shot";}')
# takeoff rules: bigs power up without turbo, flyers can leave from farther out, drop step from the post
r('A.state==="live"&&!me.post){const dx','A.state==="live"){const dx')
r("if(d<8.5&&to>5||d<3.6||A.keys.Shift&&to>11&&d<12.5&&me.r.dnk>=62){","if(me.post?d<6&&me.i>=3&&me.r.dnk>=60:d<8.5&&to>5||d<(me.i>=3?4.6:3.6)||A.keys.Shift&&to>11&&me.r.dnk>=62&&d<(me.r.dnk>=84&&arcAhead(me)?15.5:12.5)){")
# scoring calls and posters
r('const oop=s.kind==="dunk"&&A.lobBy===q;A.lobBy=null;const big=oop?"ALLEY-OOP!":s.kind==="dunk"?"SLAM!"','const oop=s.kind==="dunk"&&A.lobBy===q;A.lobBy=null;const vic=s.kind==="dunk"&&s.vic&&!oop?s.vic:null;if(vic){vic.ank=1.2;vic.stuck=1.2;vic.biT=.34;vic.bix=dirOf(q.team)*7;vic.biy=(vic.y>25?5:-5);vic.biS=0;if(A.gl)A.gl.exT=1;}const big=vic?"POSTER!":oop?"ALLEY-OOP!":s.kind==="dunk"?({wind:"WINDMILL!",spin:"360!",cradle:"CRADLE!",rev:"REVERSE!",tom:"TOMAHAWK!",put:"PUTBACK!"})[s.dty]||"SLAM!"')
r('s.kind==="dunk"?"throws it down"','vic?`puts ${arcName(vic)} on a poster`:s.kind==="dunk"?(DUNKS[s.dty]||DUNKS.one).say')
# putbacks
r("else A.ctrl=A.P.indexOf(arcNearest(near,0));arcSay(`${arcName(near)} grabs the ${ch?\"rebound\":\"offensive board\"}.`);","else A.ctrl=A.P.indexOf(arcNearest(near,0));arcSay(`${arcName(near)} grabs the ${ch?\"rebound\":\"offensive board\"}.`);if(ch){A.brk=5;A.P.forEach(z=>{if(z.team!==near.team&&Math.hypot(z.x-near.x,z.y-near.y)<11)z.lag=Math.max(z.lag||0,.5);});}else if(near.i>=2&&near.r.dnk>=62&&Math.hypot(rimOf(near.team)-near.x,25-near.y)<6&&R()<(near.team===0?(A.aDown?1:.3):.4)){A.aDown=0;near.mvT=0;arcShoot(near,.9,\"put\");return;}")
# fast break: fill the lanes
r("function arcTurnover(by,big,txt){const A=ARC;","function arcTurnover(by,big,txt){const A=ARC;A.brk=5;A.P.forEach(z=>{if(z.team!==by.team)z.lag=Math.max(z.lag||0,Math.hypot(z.x-by.x,z.y-by.y)<14?.75:.35);});")
r('if(!A.crossed&&A.state!=="inbound"){','if(A.brk>0&&q.i&&A.state!=="inbound"){const hb=b.h||b,back=A.P.filter(z=>z.team!==off&&(z.x-hb.x)*dirOf(off)>-2).length;if(back>=4&&A.crossed)A.brk=0;else{const T=[null,[86,13],[86,37],[85,26],[70,25]][q.i];arcMove(q,mir(off,T[0]),T[1],spd*(q.i===4?1.1:1.3));return;}}if(!A.crossed&&A.state!=="inbound"){')
r("A.dbl=Math.max(0,(A.dbl||0)-dt);","A.dbl=Math.max(0,(A.dbl||0)-dt);A.brk=Math.max(0,(A.brk||0)-dt);")
r("arcSpd(h)*.85);return;}","arcSpd(h)*(A.brk>0&&arcContest(h)>3?1.28:.85));return;}")
r("A.nx=null;set();","A.nx=null;A.brk=0;set();")
# air poses
r("else if(o.air>0){const a=o.air;","else if(o.air>0&&o.ap===\"two\"){const a=o.air;fr=i*.42*w;fu=.17+.62*a;ff=(-.55+(i>0?.12:0))*a;toe=-.42*a;}else if(o.air>0&&o.ap===\"split\"){const a=o.air;fr=i*.62*w;fu=.17+(i>0?.72:.34)*a;ff=(i>0?.95:-1.0)*a;toe=-.40*a;}else if(o.air>0&&o.ap===\"hang\"){const a=o.air;fr=i*.34*w;fu=.17-.25*a;ff=(o.sw||0)*(i>0?1:.8)+.08;toe=-.45*a;}else if(o.air>0){const a=o.air;")
r("jsh:q.jsh,lg:q.lg}).top;});","jsh:q.jsh,lg:q.lg,ap:q.dk&&!q.dk.lay?q.ap:null,sw:q.sw||0}).top;});")
# flight
r("T:b.shot.dur,x:q.x","T:b.shot.dur,ty:b.shot.dty||'one',a0:Math.atan2(25-q.y,b.shot.rim-q.x),x:q.x")
i=s.index(" const H=(q.p.ht||78)/12,top=Math.max(1.1,10.2-H*1.09)");j=s.index("}});}",i)+len("}});}")
s=s[:i]+''' const H=(q.p.ht||78)/12,D=DUNKS[k.ty]||DUNKS.one,put=k.ty==="put",g0=put?0:.18,top=Math.max(1.1,10.2-H*1.09),fl=D.bump+clamp((q.r.dnk-66)/50,0,.7)*(D.bump>.3?1:.3),e=put?f:f<g0?f*1.15:.207+(f-g0)/(1-g0)*.793,u=clamp((f-g0)/(1-g0),0,1),hg=k.t-k.T,rx=k.rim-k.d*1.28;q.x=k.x+(rx-k.x)*e;q.y=k.y+(25-k.y)*e;q.z=(put?k.z*(1-u):0)+top*Math.sin(u*Math.PI/2)+Math.sin(u*Math.PI)*fl;
 if(hg>0){q.z=top-.12*Math.min(1,hg*5);q.sw=Math.sin(hg*9)*.75*Math.exp(-hg*1.6)+.25;q.ap="hang";if(A.gl&&k.made&&!k.sh){k.sh=1;A.gl.rs=A.gl.rs||[0,0];A.gl.rs[k.rim>47?1:0]=q.i>=3?1.5:1;}}else q.ap=D.ap;
 if(hg>(k.made?D.hang:.05)){q.dk=null;q.vz=-1;q.sw=0;}});}'''+s[j:]
r("if(q.dk||shooting||q.fol>0)want=","if(q.dk&&q.dk.ty&&(DUNKS[q.dk.ty]||{}).rot){want=q.ang;}else if(q.dk||shooting||q.fol>0)want=")
r("const mvf=q.mvT>0?1-q.mvT/q.mvD:1;","if(q.dk&&q.dk.ty&&(DUNKS[q.dk.ty]||{}).rot){const ff=clamp((q.dk.t/q.dk.T-.24)/.62,0,1),uu=ff*ff*(3-2*ff),ro=DUNKS[q.dk.ty].rot;q.ang=q.dk.a0+ro*uu*(q.dk.y>25?1:-1);want=q.ang;}const mvf=q.mvT>0?1-q.mvT/q.mvD:1;")
# rim flex
r("const N=18,o=[1,.33,.08],fl=g.net[sd];","const N=18,o=[1,.33,.08],fl=g.net[sd];if(g.rs&&g.rs[sd]>0)g.rs[sd]=Math.max(0,g.rs[sd]-g.dt*1.5);const rs=(g.rs&&g.rs[sd]||0),fx=rs>0?rs*(.16+.16*Math.sin(g.t*34)):0,ry=a=>10-fx*(1-d*Math.cos(a));")
r("p=[x+Math.cos(a)*.78,10,25+Math.sin(a)*.78]","p=[x+Math.cos(a)*.78,ry(a),25+Math.sin(a)*.78]")
r('say:"goes three-sixty"','say:"spins a full three-sixty"')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok dunk")
