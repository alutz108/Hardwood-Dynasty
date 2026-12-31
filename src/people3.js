/* ============ between plays: nobody stands there like a mannequin ============ */
/* what he does until the ball is live again. Tired men bend over, somebody fixes his shorts, somebody wipes his face, somebody talks to a teammate */
function ddPick(q){const A=ARC,g=A.gl,en=q.e?q.e.en:.8,tr=clamp((.80-en)*.8,0,.20),nk=A.P.filter(z=>z.dd&&z.dd.k==='knees').length,u=Math.random(),mt=A.P.filter(z=>z.team===q.team&&z!==q).sort((a,b)=>arcD2(a,q)-arcD2(b,q))[0],bx=q.team?(A.vn.base?97:73):(A.vn.base?-3:21),by=A.vn.base?25:-7,v=Math.random(),
  T=v<.42&&mt?mt:v<.60?{x:bx,y:by}:v<.74?{x:rimOf(Math.random()<.5?0:1),y:25}:v<.86&&g.rf&&g.rf[0]?g.rf[0]:null;
 let k=u<.15+tr&&nk<3?"knees":u<.42+tr*.8?"hips":u<.53?"wipe":u<.63?"shorts":u<.71&&g.clT>0&&g.clTm===q.team?"clap":u<.80?"talk":u<.88?"down":"stand";if(q.dd&&q.dd.k===k)k=k==="hips"?"stand":"hips";
 return {k,t:0,T:k==="wipe"?1.5:k==="shorts"?1.2:k==="clap"?1.6:2.2+Math.random()*2.6,to:T,s:Math.random()<.5?1:-1};}
function ddOn(q,sp){const A=ARC;if(A.show||A.eh||A.cu||q.dk||q.z>0||q.fol>0||A.ball.h===q||A.ball.pk9===q||q.kd9&&q.kd9.t<1.7||q.ank>0)return false;if(A.ft)return A.ft.q!==q&&!A.ball.shot&&!A.ball.free&&(A.ft.lane.indexOf(q)<0||A.ft.ph==="set"&&A.ft.w<.4)&&sp<2.4;return A.state==="dead"&&sp<3.2&&!(A.ibs&&A.timer<.35);}
function ddLife(q,o,dt,H,sp){const A=ARC,S=q.hp;if(!ddOn(q,sp)){if(q.dd){q.dd=null;if(S&&S.ov&&S.ov.dd)S.ov.stop=1;}q.ddT=0;return;}q.ddT=(q.ddT||0)+dt;if(q.ddT<.25+(q.i*3+q.team*2)%5*.13)return;
 let d=q.dd;if(!d||(d.t+=dt)>d.T){if(S&&S.ov&&S.ov.dd)S.ov.stop=1;d=q.dd=ddPick(q);}
 if(d.to&&d.to.x!==undefined)o.look=[d.to.rx===undefined?d.to.x:d.to.rx,d.to.ry===undefined?d.to.y:d.to.ry];o.rdy=0;
 const w=Math.min(1,d.t/.3,(d.T-d.t)/.3),cl=d.k==="hips"?"hips":d.k==="clap"?"clap":null;
 if(S&&S.ov&&S.ov.dd&&S.ov.c!==cl)S.ov.stop=1;if(cl&&S&&!S.ov)S.ov={c:cl,f:cl==="hips"?Math.random()*20:0,r:cl==="hips"?.5:1.1,loop:1,q:4,dd:1};if(cl||S&&S.ov)return;
 if(d.k==="knees"){o.set="def";o.po={k:"knees",s:d.s};o.cr=Math.max(o.cr||0,.70);o.look=[q.rx+Math.cos(q.ang)*9,q.ry+Math.sin(q.ang)*9];}
 else if(d.k==="wipe"){o.ik={L:[-.13,.885*H,.50],R:[.13,.870*H,.52],eL:[-.9,-.4,.3],eR:[.9,-.4,.3],w:.95*w,ez:9};}
 else if(d.k==="shorts"){const y=.525*H+Math.sin(d.t*9)*.06;o.ik={L:[-.62,y,.20],R:[.62,y,.20],eL:[-.9,.1,-.5],eR:[.9,.1,-.5],w:.95*w,ez:9};}
 else if(d.k==="talk"){const n=Math.sin(d.t*4.2)*.5+.5,T={R:[.62,(.60+.10*n)*H,1.15],w:.9*w,ez:8};o.ik=d.s>0?T:{L:[-.62,(.60+.10*n)*H,1.15],w:.9*w,ez:8};}
 else if(d.k==="down")o.look=[q.rx+Math.cos(q.ang)*2.6,q.ry+Math.sin(q.ang)*2.6];}
/* he turns to whoever he's looking at instead of all ten facing the ball */
function ddWant(q,w){const d=q.dd;if(!d||!d.to||!ARC||!(ARC.state==="dead"||ARC.ft))return w;const x=d.to.rx===undefined?d.to.x:d.to.rx,y=d.to.ry===undefined?d.to.y:d.to.ry;if(Math.hypot(x-q.rx,y-q.ry)<1.6)return w;const a=Math.atan2(y-q.ry,x-q.rx);if(ARC.ft&&ARC.ft.lane.indexOf(q)>=0)return w;return a;}
