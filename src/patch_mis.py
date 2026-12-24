import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
i=s.index("function arcPnrCpu(h,dt){");s=s[:i]+open("mis.js").read()+s[i:]
r("playable(t).slice(0,5).map((p,i)=>({p,team:side,","arcFive(t).map((p,i)=>({p,team:side,")
# moves, recovery
r("e=clamp(.46+(q.r.drb-d.r.pdf)/120+","G9=arcMM(q,d),e=clamp(.46+G9.g*.20-(G9.b>.3&&q.i>=3?.12:0)+(q.r.drb-d.r.pdf)/120+")
r("if(R()<e*(.07+chain*.05+(wrong?.06:0)))","if(R()<e*(.07+chain*.05+(wrong?.06:0)+G9.g*.07))")
r("at.sg=sg;at.k=k;}else q.mvA=null;}","at.sg=sg;at.k=k;at.g=G9.g;}else q.mvA=null;}")
r('if(at.r==="ank"){d.stuck=1.2;','d.lag*=1+(at.g||0)*.55;if(at.r==="ank"){d.stuck=1.2;')
# strength on drives and in the post
r(".25,.7):A.cls?.9:.78,wa=",".25,.7):(A.cls?.9:.78)-(opp&&h&&(h===a||h===c)?arcMQ(h).b*.42:0),wa=")
# finishing over a smaller man, and drawing the foul
r("three=d>21.5,con=arcContest(q)+(q.post?1.2:0)-","three=d>21.5,sz=d<11?arcMQ(q).b:0,con=arcContest(q)+(q.post?1.2:0)-")
r('const foul=kind!=="three"&&con<2.2&&R()<.14;','const foul=kind!=="three"&&con<2.4&&R()<.14+sz*.10;')
r("*arcCF(q,kind,con)*(q.asT","*arcCF(q,kind,con+(kind==='dunk'?0:sz*.9))*(q.asT")
r("if(!(Math.hypot(on.x-h.x,on.y-h.y)>3.6||","if(!(hd<9.5&&arcMQ(h).b>.35||Math.hypot(on.x-h.x,on.y-h.y)>3.6||")
r("const m=A.P[q.man];if(!m)return;const hasB=b.h===m,","const m=A.P[q.man];if(!m)return;const hasB=b.h===m;if(!hasB&&h&&A.crossed&&Math.hypot(rim-m.x,25-m.y)<14&&arcMQ(m).b>.35){const L=arcD2(h,m)||1;arcMove(q,m.x+(h.x-m.x)/L*2.1,m.y+(h.y-m.y)/L*2.1,spd*1.05);return;}const ")
# the CPU sees it
r("adv=on?(h.r.spd+h.r.drb-on.r.spd-on.r.pdf)/150:.3,","mq=on?arcMM(h,on):{g:0,b:0},adv=on?(h.r.spd+h.r.drb-on.r.spd-on.r.pdf)/150+mq.g*.12+mq.b*.10:.3,")
r("post=q.i>=3&&d<11&&d>4&&(q.r.fin>=70)?.10+(q.r.fin-70)*.008:0,","mq=arcMQ(q),post=(q.i>=3&&d<11&&d>4&&(q.r.fin>=70)?.10+(q.r.fin-70)*.008:0)+(d<13&&con>1.6?mq.b*.20:0),")
r('if(p.cov==="switch"&&p.rt>.35&&p.ds.r.spd+6<h.r.spd&&con<6&&R()<.5){','if(p.cov==="switch"&&p.sw&&p.rt>.3){const M=arcMQ(h),B=arcMQ(sc);if(B.b>.35&&B.b>=M.g-.1&&sd<15&&arcD2(p.dh,sc)>1.4&&arcLaneRisk(h,sc,h.r.pas,h.team)<.4&&R()<.55){A.pk="b";arcPassTo(h,sc);A.pk=null;return true;}if(M.g>.28&&R()<.4+M.g*.5&&arcIsoGo(h)){A.pr=null;if(sc.scr)sc.scr=null;return true;}}\n  if(p.cov==="switch"&&p.rt>.35&&p.ds.r.spd+6<h.r.spd&&con<6&&R()<.5){')
r(' if(h.i>=3&&!(HD&&d>6)&&d<13.5&&d>2.8&&A.brk<=0&&(h.r.fin>=64||',' const MQ=arcMQ(h);if(A.hT<=dt*1.5)h.bd9=MQ.b>.35&&h.i>=3&&R()<.3;if(h.bd9&&d>5&&d<20&&A.hT>.25&&!(h.dv9>0)&&A.brk<=0){h.bd9=0;h.ps9=0;h.dv9=1.8;}\n if(arcIsoCpu(h,dt,rim,d,con,sp))return;\n if((h.i>=3||MQ.b>.4&&h.r.fin>=66)&&!(h.dv9>0&&MQ.b>.35)&&!(HD&&d>6&&MQ.b<.35)&&d<(MQ.b>.35?18.5:13.5)&&d>2.8&&A.brk<=0&&(h.r.fin>=(MQ.b>.35?56:64)||')
r('&&(h.ps9>0||A.hT<.5||','&&(h.ps9>0||A.hT<.5||MQ.b>.35||')
r("if(h.pT>1.1+R()*.9||A.shot<3){","const mb=arcMQ(h).b;if(h.pT>1.1+R()*.9+mb*1.5||A.shot<3){")
r("*3>D.r.idf?.42:.26));return true;}","*3>D.r.idf?.42+mb*.2:.26));return true;}")
r("   else if(dv>T-(HD?.02:.10)&&d>7&&","   else if(MQ.g>.4&&d>15&&d<28&&!late&&R()<(.10+MQ.g*.3)*(HD?.4:1)&&arcIsoGo(h))return;\n   else if(dv>T-(HD?.02:.10)&&d>7&&")
# plays that go at it
r("post:()=>r(R.e).fin*.98-3+((R.e.p.ht||80)-81)*.8,","post:()=>r(R.e).fin*.98-3+((R.e.p.ht||80)-81)*.8+arcMQ(R.e).b*12,")
r("*.6+r(R.a).drb*.4;return a+1;})()","*.6+r(R.a).drb*.4;return a+1+arcMQ(R.a).g*9;})()")
r("if(!h||A.state!==\"live\"||!A.crossed||A.brk>0||A.pr||","if(!h||A.state!==\"live\"||!A.crossed||A.brk>0||A.mmK>0||A.iso9||A.pr||")
# switching, sealing, trading back
r('const gap=(ds.p.ht||80)-(h.p.ht||75);if(h.team===0)arcSay(gap>=5?"They switch it. You have a big on you: attack!":"They switch the screen.");',"arcSwitched(p);")
r("  const sp=arcSpot(q,off,dt);arcMove(","  if(arcSeal(q,off,spd,dt))return;const sp=arcSpot(q,off,dt);arcMove(")
r("arcPrTick(dt);arcRunJump(dt);","arcPrTick(dt);arcRunJump(dt);arcScram(dt);")
# a big on a guard gives him room; a posted guard gets help
r("f=hasB?.14+clamp((66-G)/260,-.03,.07)","f=hasB?.14+clamp((66-G)/260,-.03,.07)+(Math.hypot(rim-m.x,25-m.y)>17?arcMQ(m).g*.07:0)")
r("const want=t===0&&A.dbl>0||","const want=t===0&&A.dbl>0||t===1&&man&&A.digT>1.2&&arcMQ(h).b>.4||")
r("function arcPlHud(c,g,me){const A=ARC,p=A.pl;","function arcPlHud(c,g,me){arcMisHud(c,g,me);const A=ARC,p=A.pl;")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok mis")
