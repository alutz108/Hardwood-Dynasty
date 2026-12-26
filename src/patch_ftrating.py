# A real free throw rating. 74 means a 74% foul shooter. Old saves fill it in the first time a player is looked at
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r('"stl","blk","reb","spd"];\nconst XN={mid:"Mid-range",thr:"3-point",','"stl","blk","reb","spd","ft"];\nconst XN={ft:"Free throws",mid:"Mid-range",thr:"3-point",')
r('[["Scoring",["mid","thr","fin","dnk"]]','[["Scoring",["mid","thr","ft","fin","dnk"]]')
r("function X(p){return p.x||genX(p);}","""/* touch helps, but plenty of big men are money at the line and plenty of guards are not. Same answer every time for the same player */
function ftGen(p,x){const h=k=>(Math.imul(hstr(k+"|"+(p.id||0)+"|"+(p.fn||"")+(p.ln||""))^0x9e3779b9,2654435761)>>>0)/4294967296,P=POSMAP[p.pos]||p.pos,z=(h("fa")+h("fb")+h("fc")+h("fd")-2)*1.73,o=h("fo"),big=P==="B";
 return clamp(Math.round(71.5+((x.mid||60)*.5+(x.thr||60)*.5-FTAV)*.34+({G:2,B:-1.5}[P]||0)+z*(big?8:6.5)+(o<(big?.13:.04)?-15:o>(big?.86:.95)?(big?15:9):0)),32,96);}
const FTAV=58;
function X(p){const x=p.x||genX(p);if(!(x.ft>0))x.ft=ftGen(p,x);return x;}
/* what he shoots from the line, before tired legs and the crowd */
const ftBase=x=>clamp((x&&x.ft>0?x.ft:71)/100,.32,.96);
const ftSay=x=>Math.round(ftBase(x)*100)+"%";""")
r('</i></div>${rv(x[k])}</div>`','</i></div>${k==="ft"?`<b class="num">${ftSay(x)}</b>`:rv(x[k])}</div>`')
r('Shooting:{thr:2,mid:2}','Shooting:{thr:2,mid:2,ft:3}')
# real numbers when the real roster has them
r('if(ft>0)bl("mid",x.mid+(ft-.7)*40,.4);}','if(ft>0){bl("mid",x.mid+(ft-.7)*40,.4);const t=X(p).ft;x.ft=clamp(Math.round(t*.15+ft*100*.85),34,96);}}')
# simmed box scores, quick free throws, the line itself, the coach question
r("pft=clamp(.69+(x.mid-50)/250+gauss()*.04,.5,.94)","pft=clamp(ftBase(x)+gauss()*.04,.34,.97)")
r("pct=clamp(.55+(q.r.mid-50)/200,.4,.92);","pct=ftBase(q.r);")
r("clamp(.55+(q.r.mid-50)/200-arcTired(q)*.06-crFtX(q.team),.4,.92)","clamp(ftBase(q.r)-arcTired(q)*.06-crFtX(q.team),.3,.96)")
r("const ftp=clamp(.55+(O.mid-50)/200,.45,.85);","const ftp=clamp(O.ft/100,.5,.88);")
r("clamp((arcFtPct(q)-.52)/.24,0,1)","clamp((arcFtPct(q)-.50)/.36,0,1)")
# tags and the bench screen
r('function roleTags(p){const r=roles(p);','function roleTags(p){const r=roles(p),f9=X(p).ft;if(f9>=86)r.push("Money at the line");else if(f9<=54)r.push("Shaky at the line");')
r("${rv(e.p.ovr)} overall · ${e.pts} pts","${rv(e.p.ovr)} overall · ${ftSay(X(e.p))} FT · ${e.pts} pts")
# ---- late in games
r("const lim=Math.min(45,A.mins*7);return m<0","const lim=Math.min(45,A.mins*7)+(h.r.ft<=58&&m<=-3&&A.tf[t]+1>=arcBN()[0]?20:0);return m<0")
r("function arcMustFoul(dt){const A=ARC,h=A.ball.h;A.mf9=null;","""/* they go right at a poor foul shooter, and give a good one a moment to give the ball up */
function ftHunt(h){const A=ARC,f=h.r.ft||71;return f<=60?4:f>=80&&A.clock>12&&A.mfT<2.2?.35:1.8;}
/* the computer is ahead and about to be fouled: get it to somebody who makes them */
function ftSafe(dt){const A=ARC,h=A.ball.h,m=arcMg(1);if(!h||h.team!==1||A.state!=="live"||A.per<2||m<1||m>9||A.clock>45||A.clock<2||h.z>0||A.cpuShoot>0||h.dk||h.r.ft>=72||A.ball.pass||A.fk9!==undefined&&Math.abs(A.fk9-A.clock)<3||R()>dt*3.2)return false;
 const q=A.P.filter(z=>z.team===1&&z!==h&&z.r.ft>=h.r.ft+12&&!(z.stuck>0)&&!z.oob&&arcD2(z,h)<36&&arcContest(z)>4.5&&(!A.crossed||(z.x-47)*dirOf(1)>1)).sort((a,b)=>b.r.ft-a.r.ft)[0];if(!q)return false;A.fk9=A.clock;arcPassTo(h,q);return true;}
function arcMustFoul(dt){const A=ARC;ftSafe(dt);const h=A.ball.h;A.mf9=null;if(h!==A.mfh){A.mfh=h;A.mfT=0;}else A.mfT+=dt;""")
r("&&R()<dt*1.8){A.flB=D;","&&R()<dt*(t===1?ftHunt(h):1.8)){A.flB=D;")
r("if(close&&Math.abs(A.score[0]-A.score[1])<=16)return e.p.ovr*1.25","if(close&&Math.abs(A.score[0]-A.score[1])<=16)return ((M=>A.per>=2&&A.clock<60&&M>0&&M<=9?(X(e.p).ft-70)*.3:0)(A.score[e.team]-A.score[1-e.team]))+e.p.ovr*1.25")
r("if(m>0)return `${u}. Use the clock and make them foul you.`;","if(m>0){const B=A.P.filter(q=>q.team===0).sort((a,b)=>b.r.ft-a.r.ft)[0];return B&&B.r.ft>=74?`${u}. Get it to ${B.p.ln}, ${ftSay(B.r)} at the line.`:`${u}. Use the clock and make them foul you.`;}")
r("return last||m<-3?`${u}. Foul now: ${fb}.`","const W9=A.P.filter(q=>q.team===1).sort((a,b)=>a.r.ft-b.r.ft)[0];return last||m<-3?W9&&W9.r.ft<=62?`${u}. Foul ${W9.p.ln}, ${ftSay(W9.r)} at the line: ${fb}.`:`${u}. Foul now: ${fb}.`")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok ftrating")
