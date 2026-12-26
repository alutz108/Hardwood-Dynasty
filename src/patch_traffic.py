# Dunks in traffic: over a man, through a man, or around him. Who is waiting at the rim decides it, and he can win too
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("/* the hard ones get missed now and then","""Object.assign(DUNKS,{pst:{t:.62,hang:.46,bump:.6,say:"goes right at him and throws it down"},twp:{t:.6,hang:.78,two:1,bump:.4,say:"powers up through the contact and slams it with two"},hng:{t:.7,hang:.34,bump:.9,say:"hangs, pulls it around the defender and dunks it"}});
/* the big man waiting at the basket, if there is one */
function dtW(q){const rim=rimOf(q.team),dx=rim-q.x,dy=25-q.y,d=Math.hypot(dx,dy)||1,tx=rim-dx/d*2.2,ty=25-dy/d*2.2;let b=null,bs=-1;ARC.P.forEach(z=>{if(z.team===q.team||z.kd9||z.stuck>.3||z.lag>.3||z.dk)return;const e=Math.hypot(z.x-tx,z.y-ty),dr=Math.hypot(rim-z.x,25-z.y);if(e>4.4||dr>d+.6)return;const v=z.r.blk-e*7;if(v>bs){bs=v;b=z;}});return b;}
const dtEdge=(q,W)=>(q.r.dnk-62)/36+((q.p.ht||78)-(W.p.ht||78))/18+arcStr(q)*.12-(W.r.blk-68)/60;
function dtPick(q,d,con){const A=ARC,k=q.r.dnk,big=q.i>=3||(q.p.ht||78)>=81,W=dtW(q),L=(...a)=>{const b=a.filter(x=>x!==A.ldt);return A.ldt=pick(b.length?b:a);};if(!W&&con>=3.4)return null;
 /* only a man on his back: go get it before he catches up */
 if(!W)return big?(k>=76?L("two","tom","twp"):"two"):k>=78?L("ham","tom","one"):k>=69?L("one","two"):null;
 if(Math.abs(q.y-25)>8&&k>=74&&R()<.6)return "rev";
 if(big)return k>=80?L("twp","twp","tom","pst"):"twp";
 const e=dtEdge(q,W);if(k>=78&&e>.35)return L("pst","pst","hng","tom");if(k>=73)return e>-.1?L("hng","pst","one"):L("hng","two");return L("one","two");}
/* he waits there for a reason: a shot blocker can meet it, and a leaper can end up on a poster */
function dtRoll(q,s){if(!s||s.kind!=="dunk"||s.blk||!s.dkp||s.dkp.air)return;const W=dtW(q),A=ARC;if(!W)return;const k=q.r.dnk,ty=s.dty,go=ty==="pst"||ty==="twp"||ty==="tom",sl=ty==="hng"||ty==="rev";
 if(W!==A.P[A.ctrl]&&R()<clamp((W.r.blk-44)/100,.03,.5)*clamp(1.15-(k-60)/46,.32,1.1)*(sl?.15:go?.28:.32)*(q.i>=3?.85:1)*(1+arcBd(W).rc*.03)){dcPlan(q,s,W,"stuff",0);return;}
 if(s.made&&!s.vic&&!s.foul&&go&&R()<clamp((dtEdge(q,W)+.15)*.24,.02,.32))s.vic=W;}
/* the hard ones get missed now and then""")
r('Object.assign(DUNKS,{pst','Object.assign(DUNKS,{pst')
r("rdb:.76,bsc:.55};","rdb:.76,bsc:.55,pst:.66,twp:.40,hng:.98};")
r('"s3w","rdb","bsc"];','"s3w","rdb","bsc","hng"];')
r("sp>8.5&&arcAhead(q))return dnPick(q,d);","sp>8.5&&arcAhead(q))return dnPick(q,d);if(!lob&&!q.post&&A.gl&&!q.md9x&&sp>5){const t9=dtPick(q,d,con);if(t9)return t9;}")
r("if(!lob)dcRoll(q,A.ball.shot,kind);","if(!lob){dcRoll(q,A.ball.shot,kind);dtRoll(q,A.ball.shot);}")
# holding the button in a crowd: go right at him
r("if(r<70||con<2.2)return;const L=(q.i>=3","const tw=dtW(q),tr=r>=74&&(con<3||tw);if(r<70||con<2.2&&!tr||tr&&(k.ty===\"pst\"||k.ty===\"twp\"))return;const L=tr?[q.i>=3?\"twp\":\"pst\"]:(q.i>=3")
r("s.dty=ty;s.dur=s.t+P.ta;if(","s.dty=ty;s.dur=s.t+P.ta;if(s.blk)s.blk.t=s.dur-.035;if(tr&&!s.blk&&!s.vic&&s.made&&!s.foul){const V=tw||arcNearest(q,1);if(V&&!V.kd9&&arcD2(V,q)<7&&R()<.16+(r-74)*.012)s.vic=V;}if(tr&&!s.vic&&s.made&&R()<.05){s.made=false;k.made=false;}if(!tr&&")
# chest to chest when he goes at him, room to slide by when he doesn't
r("tx=k.rim-P.ux*1.9-P.uy*1.25*sd,ty=25-P.uy*1.9+P.ux*1.25*sd","w9=k.ty===\"pst\"||k.ty===\"twp\"?.85:k.ty===\"hng\"?1.45:1.25,tx=k.rim-P.ux*1.9-P.uy*w9*sd,ty=25-P.uy*1.9+P.ux*w9*sd")
r("DKG*a*a/2);q.ap=\"a\";return;}","DKG*a*a/2);if(k.ty===\"hng\"&&!P.air){/* around him */const w=Math.sin(e*Math.PI)*1.15*(k.vs||(q.y>25?-1:1));q.x+=P.uy*w;q.y-=P.ux*w;}q.ap=\"a\";return;}")
r(" hang:[2,0,-6,0,0,2,6,9,30,46,14,9,44,46],tuck",""" pst:[[0,[4,0,2,-8,0,-10,-20,5,8,50,82,8,104,22]],[.34,[2,-2,-4,-26,-4,-14,-24,9,30,50,88,12,118,28]],[.68,[-2,-4,-14,-30,-6,-18,-22,12,62,50,62,16,108,38]],[1,[22,2,24,16,4,4,14,12,60,34,38,15,72,32]]],
 twp:[[0,[6,0,8,0,0,-8,-8,7,12,50,10,7,16,48]],[.32,[4,0,16,0,0,-10,34,13,84,40,42,13,92,36]],[.66,[-6,0,-16,0,0,-22,12,15,98,44,20,15,102,42]],[1,[24,0,28,0,0,6,50,15,86,30,46,15,80,30]]],
 hng:[[0,[4,0,-4,-6,0,-14,-20,5,8,48,74,8,98,24]],[.34,[-2,2,-12,-14,4,-20,-18,11,58,44,54,13,96,36]],[.60,[10,6,20,-8,10,-8,42,16,98,36,60,16,108,34]],[.82,[-2,3,-10,-14,4,-18,8,17,92,42,30,17,92,40]],[1,[16,2,18,12,4,2,12,14,66,34,24,15,62,32]]],
 hang:[2,0,-6,0,0,2,6,9,30,46,14,9,44,46],tuck""")
r("ham:[[.32,[.34*s,.98*H,.52*s]]","""pst:[[.30,[.36*s,.86*H,.46*s]],[.58,[.46*s,1.14*H,-.36*s]],[.72,[.42*s,1.19*H,-.30*s]],[.87,[.22*s,1.22*H,.48*s]]],twp:[[.30,[.02*s,.60*H,.62*s]],[.48,[0,.78*H,.50*s]],[.68,[0,1.12*H,-.06*s]],[.86,[0,1.19*H,.58*s]]],
   hng:[[.32,[.20*s,1.02*H,.56*s]],[.42,[.24*s,1.08*H,.46*s]],[.58,[.62*s,.70*H,.46*s]],[.72,[.66*s,.96*H,.16*s]],[.88,[.28*s,1.20*H,.42*s]]],
   ham:[[.32,[.34*s,.98*H,.52*s]]""")
r('k.ty==="ham"?[-.92*s,.84*H,.98]','k.ty==="pst"?[-.46*s,.82*H,1.12]:k.ty==="ham"?[-.92*s,.84*H,.98]')
# recap names
r('long:"Long-distance dunk"}','long:"Long-distance dunk",ham:"One-hand hammer",rwm:"Reverse windmill",btl:"Between-the-legs dunk",s3w:"360 windmill",rdb:"Double-pump reverse",bsc:"Backscratcher dunk",hng:"Hanging dunk in traffic"}')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok traffic")
