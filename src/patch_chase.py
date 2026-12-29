# In the open floor only (27 feet out and more). Beat your man and you're gone. He has to turn and run, he doesn't get to run faster than he can, and with open floor in front the dribble hardly slows you down
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function tbTop(q){","""/* who's been beaten, and is there grass in front of the ball */
function chTick(dt){const A=ARC,h=A.ball.h;A.P.forEach(z=>{if(z!==h)z.opF=0;});if(!h||A.state!=="live"||h.post||h.z>0){A.P.forEach(z=>{z.chC=0;z.chB=0;});if(h)h.opF=0;return;}
 const rm=rimOf(h.team),dx=rm-h.x,dy=25-h.y,L=Math.hypot(dx,dy)||1,fx=dx/L,fy=dy/L,go=h.vx*fx+h.vy*fy,hv=Math.hypot(h.vx,h.vy);let op=1;
 for(const z of A.P){if(z.team===h.team){z.chC=0;z.chB=0;continue;}const ex=z.x-h.x,ey=z.y-h.y,fr=ex*fx+ey*fy,lt=Math.abs(-ex*fy+ey*fx);if(fr>.8&&fr<Math.min(16,L)&&lt<4.5+fr*.12)op=0;
  if(go>12.5&&fr<.4&&Math.hypot(ex,ey)<20&&(z.chB||L>27)){if(!z.chB){z.chB=1;z.chT9=clamp(.72+(74-(z.r.spd+z.r.pdf)/2)*.008,.2,.8);z.chF=.66;}z.chT9-=dt;const top=Math.min(tbTop(z)*.97,Math.max(13,hv)*(1+clamp((z.r.spd-h.r.spd-10)*.0045,-.12,.08)));z.chC=z.chT9>0?top*z.chF:top;}
  else{z.chC=0;if(fr>1.6||go<8)z.chB=0;}}
 if(L<27&&!(h.opF>0))op=0;h.opF=clamp((h.opF||0)+(op?4:-9)*dt,0,1);}
function tbTop(q){""")
r("(b?.885+clamp(q.r.drb-50,-10,49)*.0021:1)","(b?.885+clamp(q.r.drb-50,-10,49)*.0021+(q.opF||0)*(.078-clamp(q.r.drb-50,-10,49)*.0010):1)")
r("function arcMove(q,tx,ty,spd){const A=ARC,","function arcMove(q,tx,ty,spd){if(q.chC>0&&spd>q.chC)spd=q.chC;const A=ARC,")
r("if(tb||A.off!==0)A.walk=false;arcExtras(dt);if(A.state==='dead')return;","if(tb||A.off!==0)A.walk=false;arcExtras(dt);if(A.state==='dead')return;chTick(dt);")
open("index_fo.html","w").write(s)
print("ok chase")
