# Smarter play: dunks for athletes with a clear path, patient computer, honest shooting, steals that cost something
import re
s=open('index_fo.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---- dunks
r("lob||fin&&fin!=='flt'&&!nd9&&(q.team===0?A.keys.Shift||bigIn:R()<(con<3.5&&q.r.dnk<76&&q.i<3?.12:con<3&&!arcAhead(q)?(bigIn?.42:.22)+arcSk(q,'dnk')*.08:bigIn||arcAhead(q)?.9:.6)*(q.i<3&&A.gl?clamp((q.r.dnk-54)/30,.05,1):q.i===3?.85:1))&&q.r.dnk>=55",
  "lob||fin&&fin!=='flt'&&!nd9&&dkOK(q,d,con)")
r("con<3.2?clamp(.61+adv,.42,.80):.86;","con<3?clamp(.74+adv,.60,.88):1.02;")
r("function arcShoot(q,qual,lob,fin){","""/* who gets to dunk: legs, a runway and a clear path. Everybody else lays it in */
function dkPath(q,d){const rim=rimOf(q.team),ux=(rim-q.x)/(d||1),uy=(25-q.y)/(d||1);let n=0;ARC.P.forEach(z=>{if(z.team===q.team||z.kd9||z.stuck>.3)return;const dx=z.x-q.x,dy=z.y-q.y,f=dx*ux+dy*uy,e=Math.abs(-dx*uy+dy*ux);if(f>.4&&f<d+1&&e<2.7)n++;});return n;}
function dkOK(q,d,con){const A=ARC,k=q.r.dnk,me=q.team===0,big=q.i>=3||(q.p.ht||78)>=81,sp=Math.hypot(q.vx,q.vy),n=dkPath(q,d),sh=me&&A.keys.Shift;
 /* standing under the rim: only a big man with room */
 if(sp<8.5)return big&&d<4.6&&k>=(sh?64:70)&&con>(sh?2.6:3.4)&&!n&&(me&&sh||R()<clamp((k-60)/36,0,.8));
 if(n||con<2.4)return k>=(sh?80:86)&&n<2&&(sh?R()<.45+(k-80)*.03:R()<.10+(k-86)*.025);
 if(sh)return k>=(big?62:66);
 return k>=(big?66:70)&&(con>3.6||arcAhead(q))&&R()<clamp((k-60)/(big?30:34),.1,.92);}
/* the computer has to earn it too */
const CPK={three:.96,mid:.88,lay:1.02,dunk:1};
function arcShoot(q,qual,lob,fin){""")
r("*shK(q,kind,qual,cn9,fty,lob)*","*shK(q,kind,qual,cn9,fty,lob)*(q.team===1?CPK[kind]:1)*")
r('kind="lay";base=(.55+clamp((con-3)/3,0,1)*.11)','kind="lay";base=(.64+clamp((con-3)/3,0,1)*.09)')
# ---- the computer's patience
r("-(fast?.28:0)+(HD?.34:0)","-(fast?.10:0)+(HD?.34:0)")
r("{if(con>2.2||d<4.4||lanes.n<.6){","{if(con>2.7||d<3.8||lanes.n<.5){")
# ---- steals
r("({d1211:.20,run:.13,d131:.17,man:.08,face:.08,d221:.07}[pr]||.045)","({d1211:.10,run:.07,d131:.085,man:.045,face:.045,d221:.04}[pr]||.02)")
r("R()<(b.pass.from.team?.20:.115)*","R()<(b.pass.from.team?.082:.058)*")
r("R()<dt*(h.team?.085:.07)*(A.cls?.72:1)","R()<dt*(h.team?.075:.062)*(A.cls?.72:1)")
r("{if(R()<.45&&A.gl){const s=R()<.5?-1:1;arcSay(`${arcName(def[0])} knocks it loose!`",
  "{const u9=R();if(u9<.42&&A.gl){/* a hand on it and out of bounds: whose ball? */const z=def[0],off=u9<.17;h.pas=0;A.ltq=off?h:z;arcSfx('whistle');if(off){arcTO9(h,`Off ${arcName(h)}'s leg and out of bounds.`);}else{arcSay(`${arcName(z)} pokes it out of bounds.`);arcOut(h.team,h.x,h.y<25?-1:51,{foul:1});}return;}if(u9<.72&&A.gl){const s=R()<.5?-1:1;arcSay(`${arcName(def[0])} knocks it loose!`")
r("  else if(def.length&&h.team===0&&R()<dt*.03)arcFoul(1,h,\"reach\");}",
  "  else if(def.length&&h.team===0&&R()<dt*.03)arcFoul(1,h,\"reach\");\n  else if(def.length>=2&&h.team===1&&!h.rbT&&h.z<=0&&R()<dt*.045*(1.5-h.r.drb/100)){arcSfx('whistle');arcTO9(h,`${arcName(h)} travels in the trap.`);return;}}")
i=s.index("  if(R()<(.07+me.r.stl/600-h.r.drb/900)*(trap?2:1))");j=s.index('else arcSay("Reached in... no call.");}',i)+len('else arcSay("Reached in... no call.");}')
s=s[:i]+"""  /* reach and miss and you are out of the play */
  const nw=performance.now();if(nw-(A.rcT9||0)<700)return;A.rcT9=nw;me.pas=.22;const busy=h.mvT>0||h.pr8>0,vs=Math.hypot(h.vx,h.vy)>12,p=(.045+(me.r.stl-60)/520-(h.r.drb-65)/800)*(trap?1.9:1)*(h.post?.6:1)*(busy?1.5:1)*(vs?.7:1),u=R();
  if(u<clamp(p,.015,.24)){if(R()<.55)arcTurnover(me,"PICKED!",`${arcName(me)} with the steal!`);else{arcSay(`${arcName(me)} knocks it loose!`,"LOOSE BALL");arcLoose(me,h.vx*.4+(R()-.5)*16,h.vy*.4+(R()<.5?-1:1)*(5+R()*10),3+R()*5);}}
  else if(R()<.20)arcFoul(0,h,"reach");else{me.lag=Math.max(me.lag||0,trap?.24:.42);arcSay(`${arcName(me)} reaches and misses.`);}}"""+s[j:]
r("function arcTurnover(by,big,txt){","""/* he gives it away himself: nobody gets a steal */
function arcTO9(h,txt){const A=ARC;(A.tov=A.tov||[0,0])[h.team]++;A.to9=(A.to9||0)+1;arcHeat(h,-.08);crPlayBy(1-h.team,.04,.3);arcSay(txt);arcOut(1-h.team,clamp(h.x,3,91),h.y,{foul:1});}
function arcTurnover(by,big,txt){""")
r('if(fty)return old*(H?.80:.88)','if(fty)return old*(H?.84:.96)')
# ---- blocks
r("if(!V||R()>=p)return;const pinny","if(!V||R()>=p*.5)return;const pinny")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok smart")
