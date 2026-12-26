# Pump fakes: a tap is a fake, anywhere. Who leaves his feet depends on who he is
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index("function arcPump(q){");j=s.index("function arcExtras(dt)",i)
s=s[:i]+r'''/* discipline: good defenders and older players stay down, and some kids just love to block shots. Same player, same habit */
function arcDisc(z){if(z.dsc9===undefined||z.dscP!==z.p){z.dscP=z.p;const nm=String(z.p.ln||"")+(z.p.fn||"");let h=7;for(let i=0;i<nm.length;i++)h=(h*31+nm.charCodeAt(i))%997;z.dsc9=clamp((z.r.pdf-52)/42*.50+((z.p.yr||2)-1)*.08+h/997*.36-Math.max(0,z.r.blk-72)*.004,.04,.95);}return z.dsc9;}
function arcPump(q){const A=ARC,me=A.P[A.ctrl],rim=rimOf(q.team);q.pmp=.5;q.vx*=.25;q.vy*=.25;q.pfB=null;q.pfN=(q.pfN||[]).filter(t=>A.clk9-t<30);const seen=q.pfN.length;q.pfN.push(A.clk9);
 const L=A.P.filter(z=>z.team!==q.team&&z!==(q.team?me:null)&&z.z<=0&&!z.dk&&!z.kd9&&!(z.stuck>0)&&Math.hypot(z.x-q.x,z.y-q.y)<6.5).sort((a,b)=>arcD2(a,q)-arcD2(b,q)).slice(0,2);
 const d=Math.hypot(rim-q.x,25-q.y),sh=d>21.5?q.r.thr:d>8?q.r.mid:q.r.fin,far=d>27?.15:1;
 L.forEach((z,k)=>{const dx=q.x-z.x,dy=q.y-z.y,D=Math.hypot(dx,dy)||1,cl=(z.vx*dx+z.vy*dy)/D,ds=arcDisc(z);
  const p=clamp((.10+.62*(1-ds))*(.72+(sh-60)*.012)*(cl>7?1.5:1)*(A.shot<5?1.25:1)*Math.pow(.62,seen)*(k?.35:1)*far,.02,.80),u=R();
  if(u<p){/* he goes up, and drifts where he was headed */z.dc=null;z.vz=10.8+clamp(z.r.dnk-55,0,40)*.05;z.lag=.62;z.bit9=.75;const v=Math.max(3,Math.min(9,cl));z.vx=dx/D*v;z.vy=dy/D*v;if(!q.pfB){q.pfB=z;arcSay(`${arcName(z)} bites on the pump fake!`);}}
  else if(u<p+.10+.22*(1-ds)){z.lag=Math.max(z.lag||0,.24);z.vz=4.2;}
  else{z.pas=Math.max(z.pas||0,.2);if(!k&&seen>0&&!q.pfB)arcSay(`${arcName(z)} isn't falling for it.`);}});}
/* the computer uses it too */
function arcPumpCpu(h,dt,d,con){const A=ARC;if(h.pmp>0){arcSteer(h,0,0);return true;}if(h.pfW){h.pfW=0;const z=h.pfB;h.pfB=null;if(z&&z.bit9>0){if(arcContest(h)>3&&d<24.5&&d>6&&R()<.45+(h.r.mid-60)*.008)arcJump(h);else if(d>5)h.dv9=1.5;}return false;}
 if(!A.crossed||A.brk>0||h.z>0||h.post||h.dv9>0||d>25||d<3||con<1.4||con>5.2||(h.pfT||0)>A.clk9)return false;const z=arcNearest(h,0),cl=z?(z.vx*(h.x-z.x)+z.vy*(h.y-z.y))/(arcD2(z,h)||1):0;if(R()<dt*(cl>7?2.6:.22)*(.5+h.r.mid/140)){h.pfT=A.clk9+5;h.pfW=1;arcPump(h);return true;}return false;}
'''+s[j:]
r("q.pmp=Math.max(0,(q.pmp||0)-dt);","q.pmp=Math.max(0,(q.pmp||0)-dt);q.bit9=Math.max(0,(q.bit9||0)-dt);")
r("if(h.rbT>.22){arcSteer(h,0,0);return;}if(h.mvT>0)return;","if(h.rbT>.22){arcSteer(h,0,0);return;}if(h.mvT>0)return;if(A.gl&&A.gl.hp&&arcPumpCpu(h,dt,Math.hypot(h.x-rimOf(1),h.y-25),arcContest(h)))return;")
r("A.aDown&&A.P[A.ctrl]===q||q.pmp>0:A.cpuShoot>0)","A.aDown&&A.P[A.ctrl]===q||q.pmp>0:A.cpuShoot>0||q.pmp>0)",2)
r("A.aDown&&A.P[A.ctrl]===h||h.pmp>0:A.cpuShoot>0)","A.aDown&&A.P[A.ctrl]===h||h.pmp>0:A.cpuShoot>0||h.pmp>0)")
# a man in the air can't contest, and if you go up into him it's a foul
r("function arcContest(q){return Math.min(...ARC.P.filter(z=>z.team!==q.team).map(z=>Math.hypot(z.x-q.x,z.y-q.y)));}","function arcContest(q){return Math.min(...ARC.P.filter(z=>z.team!==q.team).map(z=>Math.hypot(z.x-q.x,z.y-q.y)+(z.bit9>0?2.6:0)));}")
r("fD=blocker||arcNearest(q,1-q.team),foul=R()<arcFoulP(q,fD,kind,d,con,sz)*(fty&&LAYS[fty].fl?.5:1)","fD=blocker||arcNearest(q,1-q.team),foul=R()<Math.max(arcFoulP(q,fD,kind,d,con,sz)*(fty&&LAYS[fty].fl?.5:1),fD&&fD.bit9>0&&fD.z>0&&arcD2(fD,q)<3.4?.42:0)")
# the button: a tap is a fake, also close to the basket when you're standing still
r("{A.aDown=0;me.mvT=0;arcShoot(me,.76+R()*.2,false,true);return;}}A.aDown=1;","{if(A.gl&&A.gl.hp&&!me.post&&!A.keys.Shift&&Math.hypot(me.vx,me.vy)<5){A.aDown=1;A.aT=performance.now();me.mvT=0;A.aJ=0;A.fn9=1;return;}A.aDown=0;me.mvT=0;arcShoot(me,.76+R()*.2,false,true);return;}}A.fn9=0;A.aDown=1;")
r("if(t<.13){arcPump(me);return;}","if(t<.20){A.fn9=0;arcPump(me);return;}if(A.fn9){A.fn9=0;arcShoot(me,.76+R()*.2,false,true);return;}")
r("if(!me)return;\n if(A.aDown&&A.aJ===0&&","if(!me)return;\n if(A.fn9&&A.aDown){if(A.ball.h!==me||A.state!=='live'){A.fn9=0;}else if(performance.now()-A.aT>200){A.fn9=0;A.aDown=0;arcShoot(me,.76+R()*.2,false,true);}}\n if(A.aDown&&A.aJ===0&&")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok pump")
