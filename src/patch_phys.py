import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,b)
# swap in the new computer post game
i=s.index("function arcCpuPost(");j=s.index("function arcCpuOffense(",i);s=s[:i]+s[j:]
i=s.index("function arcScram(");s=s[:i]+open("phys.js").read()+s[i:]
# every frame
r("arcRunJump(dt);arcScram(dt);","arcRunJump(dt);arcScram(dt);arcPostTick(dt);if(A.state==='dead')return;arcGlass(dt);")
r('&&rd<26&&A.crossed);','&&rd<26&&A.crossed&&!(me.fcT>0));')
# hooks go straight up, fades drift
r("if(me.post||A.md9){me.fade=1;","if(A.md9||me.post&&rd9(me)>11.5){me.fade=1;")
s=s.replace("function arcScram(","const rd9=q=>Math.hypot(rimOf(q.team)-q.x,25-q.y);\nfunction arcScram(",1)
r("q.hk9=(q.post||q.ps9>0)&&","q.hk9=(q.post||q.ps9>0)&&!(q.team===0&&A.md9)&&")
r("(q.post?.55:tb?","(q.post?arcPostSpd(q):tb?")
# stick moves out of the post
r("function arcDrib(q,dx,dy,force){","function arcDrib(q,dx,dy,force,raw){if(!raw&&q.post&&q.team===0&&(!force||force===\"spin\")&&ARC&&!ARC.paused){arcPostMove(q,dx,dy);return;}")
# finishing with a man on you
r("if(me.post?d<6&&me.i>=3&&me.r.dnk>=60:","if(me.post?arcPostFin(me,d):")
r("if(lob||fin&&(q.team===0?","const nd9=A.nodk;A.nodk=0;const eS=(()=>{if(d>12||three)return 0;const D=arcOnBody(q,3.4);return D?clamp(arcStr(q)-arcStr(D,true),-1.6,1.6):0;})();if(lob||fin&&!nd9&&(q.team===0?")
r("base=.43+Math.max(0,9-d)*.022;rat=q.r.mid;}","base=.43+Math.max(0,9-d)*.022;rat=q.r.mid;if((q.post||q.ps9>0)&&d<11.5){rat=Math.max(rat,q.r.fin*.96);base+=.045;}}")
r("const p=base*1.12*(kind===\"dunk\"","if(eS&&fin&&d<7){const D=arcOnBody(q,3.4);if(D)arcThud(q,D,clamp(.5+Math.hypot(q.vx,q.vy)*.03,.4,1));}const p=(1+eS*(kind===\"mid\"?.045:.065))*base*1.12*(kind===\"dunk\"")
# collisions use strength
r("pw=h&&h.post?clamp(.62-(h.r.fin-(h===a?c:a).r.idf)/160-((h.p.ht||78)-((h===a?c:a).p.ht||78))*.02,.25,.7):","pw=h&&h.post?clamp(.52-arcEdge(h,h===a?c:a)*.13,.18,.84):")
r("wa=opp&&h===a&&firm(c)?pw:opp&&h===c&&firm(a)?1-pw:.5,","wa=opp&&h===a&&firm(c)?pw:opp&&h===c&&firm(a)?1-pw:opp&&(b9.shot||b9.free&&!A.loose)?clamp(.5-(arcStr(a,1)-arcStr(c,1))*.10-(a.bxo?.16:0)+(c.bxo?.16:0),.14,.86):.5,")
r("const P=A.P;for(let i=0;i<P.length;i++)for(let j=i+1;","const P=A.P,b9=A.ball;for(let i=0;i<P.length;i++)for(let j=i+1;")
r("*(h.post?.4:1)){","*(h.post?.27:1)*(h.rbT>0?.3:1)){")
# room under the rim
r("if(d<(a.team!==c.team?A.gl&&A.gl.hp?2.12:1.9:1.5)&&d>0){","const gz9=(b9.shot||b9.free&&!A.loose)&&!a.dk&&!c.dk?.42:a.team!==c.team&&A.ball.h&&A.ball.h.post&&(A.ball.h===a||A.ball.h===c)&&!a.dk&&!c.dk?.38:0;if(d<(a.team!==c.team?(A.gl&&A.gl.hp?2.12:1.9)+gz9*.6:1.5+gz9*1.7)&&d>0){")
r("const R1=opp?A.gl&&A.gl.hp?2.12:1.9:1.5,","const R1=opp?(A.gl&&A.gl.hp?2.12:1.9)+gz9*.6:1.5+gz9*1.7,")
r("(1-Math.exp(-dt*(scrA||scrC?40:13)))","(1-Math.exp(-dt*(scrA||scrC?40:gz9?24:13)))")
# rebounds
r("const off=s.by.team,rim=s.rim,d=dirOf(off);if(q.team===off){","const off=s.by.team,rim=s.rim,d=dirOf(off);{const g=arcGuess(q,s);if(g){arcMove(q,g[0],g[1],spd*(q.bxo?1.1:1.0));return true;}}if(q.team===off){")
r("slice(0,2);if(close.includes(q)){const u=","slice(0,A.loose?2:3);if(close.includes(q)){const ld=A.loose||b.made?null:arcLand(8.8);if(ld){arcMove(q,clamp(ld[0],2,92),clamp(ld[1],2,48),spd*1.18*(q.bxo?.86:1));return;}const u=")
r("r=q.i===2?9.5:6;arcMove(q,rim-d","r=q.i===2?8:5.4+(q.i===3?1.2:0);arcMove(q,rim-d")
i=s.index("else if(b.free){const near=A.P.filter(");j=s.index("{b.free=false;b.h=near;",i);s=s[:i]+"else if(b.free){const near=arcGrab();if(ARC!==A||A.state==='dead')return;if(near)"+s[j:]
r("`${arcName(near)} grabs the ${ch?\"rebound\":\"offensive board\"}.`","near.rbC&&R()<.6?(ch?`${arcName(near)} rips it down in traffic.`:`${arcName(near)} muscles in for the offensive board!`):`${arcName(near)} grabs the ${ch?\"rebound\":\"offensive board\"}.`")
i=s.index("else if(near.i>=2&&near.r.dnk>=62&&");j=s.index("arcShoot(near,.9,\"put\");return;}",i)+len("arcShoot(near,.9,\"put\");return;}");s=s[:i]+"else if(!ls&&arcPutback(near))return;"+s[j:]
r("arcPlHud(c,g,me);","arcGlassHud(c,g);arcPlHud(c,g,me);")
# a shot that starts from nowhere can't poison the ball
r("function hpBallShot(s,a,t0){","function hpBallShot(s,a,t0){if(!a||!a.every(Number.isFinite))a=[s.sx,8.7,s.sy];")
# descending carom is live as soon as it leaves the rim
r("if(p[1]<8.6||hits&&r>2.4&&p[1]<10.6||i*h>3.6)","if(p[1]<8.6&&(v[1]<0||hits)||hits&&r>2.4&&p[1]<10.6||hits&&r>1.45&&v[1]<0&&p[1]<11.6&&(v[0]*dx+v[2]*dz)>0||i*h>3.6)")
# long shots kick out long
r("[b.vx,b.vz,b.vy]=s.end.v;{","[b.vx,b.vz,b.vy]=s.end.v;{const lg=1+clamp(.12+(sd0-9)/50,.1,.45);const hv=Math.hypot(b.vx,b.vy)||1,u=s.airb?1:Math.max(lg,(5.5+R()*R()*13)/hv);b.vx*=u;b.vy*=u;}{")
# gather it before going back up
r("if(h.mvT>0)return;const rim=rimOf(1),d=Math.hypot(h.x-rim,h.y-25),con=","if(h.rbT>.22){arcSteer(h,0,0);return;}if(h.mvT>0)return;const rim=rimOf(1),d=Math.hypot(h.x-rim,h.y-25),con=")
# livelier rim
r("const q=hpHit(v,w,n,.50,.45);","const q=hpHit(v,w,n,.66,.45);")
# sound
r('else if(k==="pass")noise(','else if(k==="body"){tone("sine",105,48,.10,.42);noise("lowpass",430,.8,.07,.34);}else if(k==="pass")noise(')
# poses: forearm in the back, wide base on the box out, a big target hand
r("   else if(has){if(A.state===\"inbound\"","   else if(q.pdf9&&q.z<=0){o.set=\"def\";o.low=.35;o.cr=Math.max(o.cr,.95);o.ik={L:[-.26,.68*H,.98],R:q===A.P[A.ctrl]&&A.hu?[.7,1.2*H,.5]:[.95,.72*H,.75],eL:[-.95,-.15,.2],dL:[.85,.25,.3],w:.92};}\n   else if(q.bxo&&q.z<=0&&sp<9){o.set=\"def\";o.low=.4;o.cr=Math.max(o.cr,1.15);o.ik={L:[-1.55,.66*H,-.25],R:[1.55,.66*H,-.25],eL:[-.6,-.2,-.7],eR:[.6,-.2,-.7],w:.85};}\n   else if(off&&q.slT>0&&live&&h&&!has&&sp<7&&Math.hypot(rimOf(q.team)-q.x,25-q.y)<13){o.cr=Math.max(o.cr,.9);const u=(q.slS||1)*dirOf(q.team)>0;o.ik=u?{L:[-.95,1.0*H,.8],R:[1.1,.6*H,-.1],w:.9}:{R:[.95,1.0*H,.8],L:[-1.1,.6*H,-.1],w:.9};}\n   else if(has){if(A.state===\"inbound\"")
# help text
r('[n("hold"),"Post up, protect the ball"]','[n("hold"),"Post up. Push at the rim to back him down"]')
r('[md+" + right stick","Spin, behind the back, between the legs"]]','[md+" + right stick","Spin, behind the back, between the legs"],["Posted up + "+n("sprint"),"Hard shoulder"],["Posted up + right stick","Sideways: drop step or spin. Out: step-back"]]')
r('[n("block"),"Block, rebound"]','[n("block"),"Block, rebound. Time it to the top"]');r('[n("hold"),"Lock down your man"]','[n("hold"),"Lock down. Holds your ground in the post"]')
r('const n=gpAct,j=L=>','const PH=ARC&&ARC.off===0&&ARC.P[ARC.ctrl]&&ARC.P[ARC.ctrl].post,n=gpAct,j=L=>');r('k.textContent=!GP.use?k._t:','k.textContent=!GP.use?k._t:PH&&!GP.md?`Posting up: push at the rim to back him down · ${n("sprint")} hard shoulder · right stick sideways drop step or spin · ${n("shoot")} hook · ${md} + ${n("shoot")} fadeaway · ${n("pass")} kick it out`:')
r("if(GP.off!==off||GP.md!==mod){","const ph=!!(A.P[A.ctrl]&&A.P[A.ctrl].post);if(GP.off!==off||GP.md!==mod||GP.ph!==ph){GP.ph=ph;")
r("back for a step-back, forward to hesitate, and roll it to spin.</p>","back for a step-back, forward to hesitate, and roll it to spin.</p><p class=\"sm\"><b>In the post:</b> hold ${gpAct(\"hold\")} and push at the rim to back him down. Weight and strength decide who wins ground. Hold ${gpAct(\"sprint\")} for a hard shoulder, which burns turbo and can be a charge. Flick the right stick to the baseline for a drop step or to the middle for a spin. After a couple of shoulders he leans, and the spin works better. On defense hold ${gpAct(\"hold\")} to hold your ground, or ${gpAct(\"charge\")} to take the charge.</p><p class=\"sm\"><b>Rebounds:</b> the white ring shows where a miss is coming down. Get inside your man, then press ${gpAct(\"block\")} so you meet the ball at the top of your jump.</p>")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok phys")
