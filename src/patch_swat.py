import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("function arcAhead(q){");s=s[:i]+open("swat.js").read()+s[i:]
r("me=A.P[A.ctrl];jmTick(dt);","me=A.P[A.ctrl];jmTick(dt);dcTick(dt);")
r("if(q.jm&&jmDrive(q))return;const me=q===A.P[A.ctrl]","if(q.jm&&jmDrive(q))return;if(q.dc&&dcDrive(q))return;const me=q===A.P[A.ctrl]")
# --- the roll moves to after the shot is up, so the block happens at the ball
r("if(blocker&&!lob&&R()<(blocker.r.blk/100)","if(blocker&&!lob&&!(A.gl&&A.gl.hp)&&R()<(blocker.r.blk/100)")
r("{const v=A.ball.shot.vic;v.vz=11.5;}A.state=\"shot\";","{const v=A.ball.shot.vic;v.vz=11.5;}A.state=\"shot\";if(A.gl&&A.gl.hp){if(!lob)dcRoll(q,A.ball.shot,kind);dcTell(q,cn9,A.ball.shot);}")
r("base*=jmK(q,kind);","{base*=jmK(q,kind);cn9=dcCon(q,con,kind);if(A.gl)base*=DCB;}")
r("function dcCon(q,con,kind){","const DCB=1.0;function dcCon(q,con,kind){")
# --- contact
i=s.index("if(s.fnp?s.t>s.fnp.rt-.10&&s.t<s.fnp.rt+.07:f<.35&&s.kind!==\"dunk\"){const fl=");s=s[:i]+"if(s.blk&&s.t>=s.blk.t){dcHit(s);return;}\n  if(A.gl&&A.gl.hp){}else "+s[i:]
r("if(k.V===undefined){k.V=null;const tx=","if(k.V===undefined){k.V=null;if(s.blk)return;const tx=")
r("if(!V||V.dk||V===A.P[A.ctrl]||k.t>=k.T)return;","if(!V||V.dk||s.blk||V===A.P[A.ctrl]||k.t>=k.T)return;")
# --- the old random hop is gone, the button aims
r("R()<dt*(A.gl&&A.gl.hp?(A.aDown&&performance.now()-A.aT>200?2.4:0):.1))q.vz=12;","R()<dt*(A.gl&&A.gl.hp?0:.1))q.vz=12;")
r("if(A.ball.h!==me){A.aJ=1;me.vz=me.r.dnk>70?15:13;}","if(A.ball.h!==me){A.aJ=1;me.vz=me.r.dnk>70?14.6:13.2;if(A.gl&&A.off===1&&!A.ball.free)dcPress(me);}")
# --- words come from the hit, not from the roll
r("A.state=\"live\";arcSay(`${arcName(b)} blocks it!`,\"SWAT!\");","A.state=\"live\";if(!(A.gl&&A.gl.hp))arcSay(`${arcName(b)} blocks it!`,\"SWAT!\");")
r("rcMark(b,{v:3.4,n:`Blocks ${q.p.ln}`","rcMark(b,{v:b.dc&&b.dc.k==='stuff'?5:b.dc&&b.dc.k==='pin'?4.4:3.4,n:b.dc&&b.dc.k==='stuff'?`Stuffs ${q.p.ln} at the rim`:b.dc&&b.dc.k==='pin'?`Pins ${q.p.ln} on the glass`:`Blocks ${q.p.ln}`")
# --- arms
r("if(S&&S.ov&&S.ov.hold)o.ik=null;}\n","if(S&&S.ov&&S.ov.hold)o.ik=null;if(q.dc||!off&&!b.free&&(b.shot||h&&h.jm)){const Z=dcArms(q,H);if(Z){o.ik=Z;o.flip=q.dcH<0;}}}\n")
r("(h.team===0?A.aDown:A.cpuShoot>0)||q===A.P[A.ctrl]&&A.hu;}}}","(h.team===0?A.aDown:A.cpuShoot>0)||q===A.P[A.ctrl]&&A.hu;if(q.dc&&(q.dc.ty==='con'||q.dc.ty==='hit')||o.hu&&h&&h.jm&&dd<6){const Z=dcArms(q,H);if(Z){o.ik=Z;o.ik.w=(Z.w||1)*.9;}}else q.dcHt=0;}}}")
s=re.sub(r"A\.fb=\{q(:me)?,t:1\.1",lambda m:"A.fbk={q"+(m.group(1) or "")+",t:1.1",s);n9=0
while True:
    i=s.find("if(A.fb&&A.fb.t>0)")
    if i<0: break
    n9+=1;e=i
    while s[e:e+5]=="if(A." or s[e]!="{": e+=1
    d=0;k=e
    while True:
        d+=s[k]=="{";d-=s[k]=="}";k+=1
        if d==0: break
    s=s[:i]+s[i:k].replace("A.fb","A.fbk")+s[k:]
assert n9>=1,n9
r('A.fb&&A.fb.t>0&&A.fb.q===q','A.fbk&&A.fbk.t>0&&A.fbk.q===q')
# --- help
r('"Block, rebound. Time it to the top"','"Block, rebound. He goes to the ball, you time it so his hand is there at the release"')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok swat")
