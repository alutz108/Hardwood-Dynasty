# The moment before the tip: both fives gather at the circle, the ref walks the ball in and tosses it. And the TV corner camera pushes in when the ball goes to the rim
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("function arcTipSetup(){","""/* around the circle for a jump ball: centers in the middle, everybody else on the ring, one man from each side mixed in with the other team */
const TPA=[180,142,-142,56,0];
function tpSpot(q,R0){const d=dirOf(q.team);if(q.i===4)return [47-d*2.0,25];const a=TPA[q.i]*Math.PI/180*(q.team&&q.i===3?-1:1);return [47+d*Math.cos(a)*(R0||7),25+Math.sin(a)*(R0||7)*.96];}
/* how he waits */
const TPW=["stand","knees","loose","knees"];
function arcTipSetup(){""")
r("q.x=47-d*(q.i===4?1.5:[6,10,12,14][q.i]);q.y=q.i===4?25:[25,10,40,18][q.i];","const S9=tpSpot(q);q.x=S9[0];q.y=S9[1];")
r("const A=ARC;A.state=\"tip\";A.timer=1.4;","const A=ARC;A.state=\"tip\";A.timer=1.55;A.tpj=0;")
# the toss: up out of his hand, both men go get it
r("A.timer-=dt;b.z=10+Math.sin(A.timer*3)*3;if(A.timer<=0){","A.timer-=dt;{const u=1.55-A.timer-.62;b.x=47;b.y=u<0?23.95:25-1.05*Math.exp(-u*7);b.z=u<0?4.7+.5*Math.max(0,1+u*3):5.2+15.2*u-8.2*u*u;}if(A.timer<=.33&&!A.tpj){A.tpj=1;A.P.forEach(q=>{if(q.i===4&&q.z<=0)q.vz=13.2;});}if(A.timer<=0){")
r("?c0:c1;w.vz=14;A.off=w.team;","?c0:c1;if(!(w.z>.2))w.vz=14;A.off=w.team;")
r(' if(A.state==="tip")p=[47,b.z,25];',' if(A.state==="tip")p=[47,b.z,b.y];')
# how they stand while he does it
r("   else if(q.chg>0){o.low=.25;","   else if(A.state===\"tip\"&&!(q.z>0)){const m=TPW[(q.i+q.team)%4];if(q.i===4){o.set=\"def\";o.low=A.timer<.75?.35:0;o.cr=A.timer<.75?1.0:0;o.po={k:\"loose\",s:1};}else if(m===\"loose\"){o.set=\"def\";o.po={k:m,s:1};}else if(m===\"knees\"){o.po={k:m,s:1};o.cr=.75;}}\n   else if(q.chg>0){o.low=.25;")
# the ref brings it in
r("const dx=tx-r.x,dy=ty-r.y,d=Math.hypot(dx,dy),v=Math.min(17,Math.max(0,d-1.5)*2.2),dt=g.dt;","""const ga=A.show&&A.show.b&&A.show.b.k==="gath",tp9=r.i===1&&(ga||A.state==="tip"&&!A.show),dt=g.dt;if(tp9){/* he walks it in, holds it between them, and throws it up */const u=ga?clamp((A.show.t-.2)/2.3,0,1):1,e=u*u*(3-2*u);r.x=47+(1-e)*1.4;r.y=22.75-(1-e)*8.5;r.v=u<1&&u>0?5.4*(1-Math.abs(2*u-1)*.6):0;r.ph+=r.v*dt*.8;r.a=Math.PI/2;const T=ga?-1:1.55-A.timer-.62,up=T>-.28,b9=up?clamp((T+.28)/.3,0,1):0,hd=[0,4.15+b9*1.0,1.12];if(!ga||g.wb){if(ga&&g.wb)g.wb.push([r.x,hd[1]+.15,r.y+1.2]);}(g.hp?hpExtra:g3Body)(g,{x:r.x,y:r.y,z:0,ang:r.a,H:6.05,big:.96,skin:G3_SKIN[r.i],hair:G3_HAIR[r.i%2],hs:0,kit:{...ref,sh:[.07,.08,.09]},cell:12,ovk:null,ph:r.ph,amp:clamp(r.v/13,0,1),mv:[1,0],crouch:0,lean:0,air:0,sock:[.06,.06,.07],hL:[-.4,hd[1],hd[2]],hR:[.4,hd[1],hd[2]],x9:{look:[47,40],ik:T>.12?{L:[-.42,6.2,.9],R:[.42,6.5,.9],w:.9}:{L:[-.40,hd[1],hd[2]],R:[.40,hd[1],hd[2]],dL:[.3,.2,.95],dR:[-.3,.2,.95],w:.95}}});return;}
  const dx=tx-r.x,dy=ty-r.y,d=Math.hypot(dx,dy),v=Math.min(17,Math.max(0,d-1.5)*2.2);""")
# ---- the scene in the pregame show
r('add("keys",5.4,{keys:shKeys(A)});}','add("keys",5.4,{keys:shKeys(A)});add("gath",5.0);}')
r('add("start",i===4?1.55:1.15,{t,i});}\n shBadge','add("start",i===4?1.55:1.15,{t,i});add("gath",4.3);}\n shBadge')
r('role="hero";else if(b.k==="keys")role="huddle";','role="hero";else if(b.k==="gath")role="gath";else if(b.k==="keys")role="huddle";')
r('  else if(role==="huddle"){const n=q.i,','''  else if(role==="gath"){const u=clamp(S0.t/(1.5+q.i*.13),0,1),e=1-(1-u)*(1-u),S9=tpSpot(q,7+(1-e)*4.4),d9=dirOf(q.team);o.x=q.i===4?47-d9*(2.05+(1-e)*4.2):S9[0];o.y=S9[1]+(q.i===4?(1-e)*1.2*d9:0);if(W.gx!==undefined&&!o.cut&&dt>0){o.vx=(o.x-W.gx)/dt;o.vy=(o.y-W.gy)/dt;}W.gx=o.x;W.gy=o.y;o.ang=Math.atan2(25-o.y,47-o.x);o.look=[47,22+S0.t*.2];
   if(u>=1){const m=TPW[(q.i+q.team)%4],lt=S0.t>1.9+((q.p.id||0)%5)*.22;if(q.i===4){o.set="def";o.po={k:"loose",s:1};}else if(m==="loose"){o.set="def";o.po={k:lt?m:"wide",s:1};}else if(m==="knees"&&lt){o.po={k:m,s:1};o.cr=.75;}else if(m==="stand"&&!q.team&&lt&&S0.t<3.6)o.po={k:"point",s:1};}}
  else if(role==="huddle"){const n=q.i,''')
r(' else if(b.k==="match"){e=[47+(u-.5)*9',' else if(b.k==="gath"){e=[47-9.5+ea*8.6,10.2-u*2.4,43.5-u*4.2];c=[47,3.3,24.4];fv=port?.80:.54;}\n else if(b.k==="match"){e=[47+(u-.5)*9')
r("if(!S0.half){arcTipSetup();A.intro=1.5;}","if(!S0.half){arcTipSetup();A.intro=S0.gt9?0:1.5;}")
r("S0.i=i;S0.t=0;S0.b=S0.B[i];","S0.i=i;S0.t=0;S0.b=S0.B[i];if(S0.b&&S0.b.k===\"gath\")S0.gt9=1;")
# ---- the push toward the rim
r("fv:(port?.98:.60)-.045*g.tvk};}","fv:(port?.98:.60)-.115*g.tvk};}")
r("zm=A.state===\"live\"||A.state===\"shot\"?clamp((20-rd)/20,0,1):0;","zm=A.state===\"live\"||A.state===\"shot\"?Math.min(1,clamp((21-rd)/15,0,1))*(1-.6*clamp((Math.hypot((me?me.rx||47:47)-b0[0],(me?me.ry||25:25)-b0[2])-14)/12,0,1)):0;")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok tipoff")
