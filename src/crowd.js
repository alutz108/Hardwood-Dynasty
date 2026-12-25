/* ============ the building: a home crowd with a mood, a voice and an effect on the game ============ */
const CRL=[["Quiet",0],["Awake",.26],["Loud",.46],["Rocking",.66],["Deafening",.86]],CRV={off:["Off",0],q:["Quiet",.45],n:["Normal",.9],l:["Loud",1.35]};
function crVol(){if(!UI.crv){const v=lsGet("hdCrv");UI.crv=CRV[v]?v:"n";}return UI.crv;}
function crFx(){if(UI.crfx===undefined)UI.crfx=lsGet("hdCrfx")!=="0";return UI.crfx;}
const crLv=e=>{let k=0;CRL.forEach((z,i)=>{if(e>=z[1])k=i;});return k;};
/* how good is this building tonight: the program, how full it is and who's in town */
function crGet(){const A=ARC;if(A.cr)return A.cr;const h=A.vn.t?(A.home?0:1):-1,t=h===0?A.u:A.o,pr=h<0?(A.u.pr+A.o.pr)/2-12:t.pr||60,fill=A.gl&&A.gl.fill!==undefined?A.gl.fill:.8;let big=false;try{big=gameKind(A.g).big;}catch(e){}const b=clamp(.13+(pr-50)*.0046+(fill-.6)*.28+(big?.09:0),.12,.50);return A.cr={h,b,e:b,st:0,lv:-1,q:[],hush:0,wv:0,bt:0,lvv:0,sil:0,top:b,ch:0};}
function crBase(){const A=ARC,C=crGet(),H=A.mins*60,m=C.h<0?-Math.abs(A.score[0]-A.score[1])*.5:A.score[C.h]-A.score[1-C.h],late=A.per>=2?clamp(1-A.clock/(H*.35),0,1):0,k=Math.max(6,18*Math.min(1,A.mins/10+.3));let b=C.b;if(Math.abs(m)<=6)b+=late*.30;if(m<-k)b-=.14+late*.16;else if(m>k*1.3)b-=.05*late;return clamp(b,.05,.92);}
function crAdd(v){const C=crGet(),r=v>0&&C.h>=0&&ARC.rn?(ARC.rn[C.h]>=10?1.7:ARC.rn[C.h]>=6?1.35:1):1,o=C.e;v*=2.1;C.e=clamp(o+v*r*(v>0?1.15-o*.55:.55+o*.8),.03,1);C.top=Math.max(C.top,C.e);}
/* the help a loud building gives. Nothing until it's loud, and never more than a nudge */
const crB=()=>{const A=ARC,C=A&&A.cr;return !C||C.h<0||!crFx()?0:clamp((C.e-.45)/.5,0,1);};
const crShot=t=>1+(t===(ARC.cr&&ARC.cr.h)?.022:-.028)*crB();
const crFtX=t=>t===(ARC.cr&&ARC.cr.h)?0:.06*crB();
const crTOx=t=>t===(ARC.cr&&ARC.cr.h)?1:1+.18*crB();
function crScore(q,pts,ft){const A=ARC,C=crGet(),s=A.ball.shot||{},t=q.team,dunk=s.kind==="dunk",bz=A.clock<=.05,late=A.per>=2&&A.clock<45&&Math.abs(A.score[0]-A.score[1])<=4,home=C.h<0||t===C.h,bigp=dunk||pts===3||bz;
 if(ft){if(home)crAdd(.012);else crAdd(-.012);if(home&&late)crPlay("roar",.45);return;}
 if(home){crAdd((dunk?(s.vic?.17:.10):pts===3?.085:.045)+(arcHL(q)>1?.04:0)+(late?.12:0)+(bz?.4:0));C.st=0;crPlay("roar",clamp((bigp?.62:.32)+C.e*.42+(late?.25:0)+(bz?.4:0),0,1.25),{r:.96+R()*.08});crPlay("clap",(bigp?.5:.35)+C.e*.2,{at:.25});if(bigp&&R()<.7)crPlay("woo",.4,{at:.2+R()*.3});C.ch=dunk||pts===3?.9:C.ch;}
 else{const loud=C.e;crAdd(-(dunk?.08:pts===3?.075:.035)-(late?.12:0)-(bz?.5:0)-(A.rn[t]>=8?.05:0));if(bigp||late||A.rn[t]>=6){crPlay("aww",.35+loud*.5);if(loud>.42||bz||late){C.st=bz?6:2.2+loud*1.4;C.sil++;if(loud>.6||late)C.say=["That quiets the crowd.",1.1];}}crPlay("roar",.10+(bz?.2:0),{at:.1,r:1.05});}}
function crMiss(q,s){const C=crGet();if(s.ft){if(C.h>=0&&q.team!==C.h){crAdd(.03);crPlay("roar",.35+C.e*.35);}else crPlay("aww",.22);return;}if(C.h<0)return;if(q.team!==C.h){crAdd(.018);if(s.airb){crAdd(.06);C.ab=.9;crPlay("roar",.4);}else if(C.e>.4)crPlay("clap",.2+C.e*.25,{at:.3});}else if(s.pts===3||C.e>.55)crPlay("aww",.16+C.e*.2);}
function crPlayBy(t,v,k){const C=crGet();if(C.h<0||t===C.h){crAdd(v);crPlay("roar",clamp(k+C.e*.4,0,1));if(C.e>.5)crPlay("clap",.4,{at:.2});}else{crAdd(-v*.7);crPlay("aww",.2+C.e*.25);}}
function crFoul(q){const C=crGet();if(C.h<0)return;if(q.team===C.h){crAdd(.012);if(C.e>.24)crPlay("boo",.22+C.e*.55,{at:.35});}else{crAdd(.02);crPlay("roar",.16+C.e*.25,{at:.2});}}
function crTO(t){const A=ARC,C=crGet();if(C.h<0)return;if(t!==C.h&&A.rn&&A.rn[C.h]>=5){crAdd(.10);crPlay("roar",.95);crPlay("clap",.6,{at:.4});C.drum=5;}else if(C.e>.4)C.drum=4;}
function crFinal(){const A=ARC,C=crGet(),w=A.score[0]>A.score[1]?0:1;C.q.length=0;if(C.h<0||w===C.h){C.e=Math.max(C.e,.9);C.st=0;C.end=1;crPlay("roar",1.2);crPlay("roar",.9,{at:1.3,r:.95});crPlay("clap",.8,{at:.6});if(A.gl)A.gl.exT=1;}else{C.e=Math.min(C.e,.2);C.st=9;C.end=-1;crPlay("aww",.8);crPlay("roar",.18,{at:.4});}}
/* every frame: the mood drifts back to normal, the chants start, the meter moves */
function crTick(dt,g){const A=ARC;if(!A||!A.vn||A.result&&!A.show)return;const C=crGet(),b=A.ball,h=b&&b.h,run=!A.paused&&!A.dm;if(!run)return;const on=A.state==="live"||A.state==="shot";
 if(!C.end){const B=crBase(),T=C.e>B?20+A.mins*1.6:16;C.e+=(B-C.e)*(1-Math.exp(-dt/T));}C.st=Math.max(0,C.st-dt);C.hush=0;C.wv=Math.max(0,C.wv-dt*3);C.bt=Math.max(0,C.bt-dt*4.5);if(C.drum>0)C.drum-=dt;
 const F=A.ft,late=A.per>=2&&A.clock<40;if(F&&C.h>=0){if(F.t===C.h)C.hush=1;else if(F.ph==="set"){C.wv=1;C.ftn=(C.ftn||0)+dt;}}C.dis=F&&C.h>=0&&F.t!==C.h&&F.ph==="set"?1:0;
 /* chants, on the audio clock so claps stay in time */
 C.cT=(C.cT||0)-dt;const def=on&&!F&&C.h>=0&&A.off!==C.h&&A.crossed&&!(A.brk>0)&&A.ball.h,go=on&&!F&&C.h>=0&&A.off===C.h&&!(A.brk>0);
 if(C.cT<=0&&C.st<=0&&!A.show){if(C.ab>0&&def!==undefined){C.ab=0;C.n9=3;C.k9="air";}
  if(C.k9==="air"&&C.n9>0){C.n9--;crPlay("air",.5+C.e*.3);C.bt=1;C.cT=2.1;}
  else if(def&&(C.e>.54||late&&C.e>.36)){crPlay("def",.30+C.e*.5);[1.12,1.40].forEach(a=>crPlay("hit",.35+C.e*.35,{at:a}));C.bt=1;C.cT=2.24;}
  else if((C.drum>0||go&&C.ch>0)&&C.e>.44){crPlay("lets",.28+C.e*.42);[1.0,1.3,1.6,1.8,2.0].forEach(a=>crPlay("hit",.3+C.e*.3,{at:a}));C.bt=1;C.cT=2.7;C.ch=0;}
  else{C.cT=.4;if(R()<.02+C.e*.05)crPlay("woo",.10+C.e*.2,{r:.85+R()*.4});}}
 /* everybody leans in on a big shot */
 const s=b&&b.shot;if(s&&s!==C.s9&&!s.ft){C.s9=s;if((s.pts===3||late)&&(C.h<0||s.by.team===C.h)&&C.e>.34)crPlay("ooh",.16+C.e*.28+(late?.15:0));}
 if(C.say&&!F){C.say[1]-=dt;if(C.say[1]<=0){arcSay(C.say[0]);C.say=null;}}
 /* they start for the parking lot */
 const m=C.h<0?0:A.score[C.h]-A.score[1-C.h],H=A.mins*60,gone=A.per>=2&&A.clock<H*.3&&Math.abs(m)>=Math.max(12,A.mins*1.3)?clamp((1-A.clock/(H*.3))*(m<0?.62:.30),0,.62):0;C.lvv+=((C.end?C.lvv:gone)-C.lvv)*(1-Math.exp(-dt*.12));
 const k=crLv(C.e),qk=C.st>0&&C.e>.26||C.end===-1;if(k!==C.lv||qk!==C.qk){C.qk=qk;const up=C.lv>=0&&k>C.lv;C.lv=k;if(up&&k===3&&!C.sd&&C.h>=0&&on){C.sd=1;C.say=[`${A.vn.nm} is rocking!`,1.4];}crMeter();}
 if(g){g.exT=Math.max(g.exT||0,.07+.52*Math.pow(C.e,1.8)+(C.dis?.45:0)+(C.end===1?.5:0));const M=C.st>0?.22:C.hush?.45:1;g.crx=(g.crx===undefined?1:g.crx)+(M-(g.crx===undefined?1:g.crx))*(1-Math.exp(-dt*6));}}
function crMeter(){const A=ARC,C=A.cr,el=document.getElementById("arcCr");if(!el||!C)return;const t=C.h<0?null:C.h?A.o:A.u;el.innerHTML=`<span>${t?esc(t.ab)+" CROWD":"CROWD"}</span><i>${CRL.map((z,i)=>`<b class="${i<=(C.qk?-1:C.lv)?"on":""}${C.lv>=3&&!C.qk?" hi":""}"></b>`).join("")}</i><em>${C.qk?"SILENCED":CRL[C.lv][0].toUpperCase()}</em>`;el.setAttribute("aria-label",`Crowd: ${CRL[C.lv][0]}`);}
/* ---- the voices. No recordings: a few dozen people built from pitch and vowels, then an arena echo */
const CRF={a:[760,1220,2550],o:[500,880,2500],u:[330,820,2300],e:[560,1780,2500],i:[310,2250,2950],A:[660,1650,2450],r:[640,1500,1750],O:[600,880,2500]};
/* seg: [start, vowel, pitch, loudness, hiss]; each voice reads the same line a little early or late */
const CRS={
 def:{d:1.05,n:30,s:[[0,"i",1.04,0,0],[.03,"i",1.08,1,0],[.36,"i",1.04,.9,0],[.42,"e",1,.05,.5],[.52,"e",1.02,1,0],[.74,"e",.92,.8,0],[.82,"e",.9,.04,.9],[1.0,"e",.9,0,0]],j:.035},
 lets:{d:.95,n:30,s:[[0,"e",1.02,0,0],[.03,"e",1.06,1,0],[.20,"e",1.02,.8,0],[.27,"e",1,.05,.8],[.40,"o",1.05,1,0],[.72,"u",.95,.8,0],[.88,"u",.9,0,0]],j:.03},
 air:{d:1.9,n:32,p:1,s:[[0,"r",1.189,0,0],[.06,"e",1.189,1,0],[.70,"r",1.189,.9,0],[.80,"r",1,.15,0],[.86,"O",1,1,0],[1.55,"O",1,.8,0],[1.8,"O",1,0,0]],j:.04},
 roar:{d:3,n:44,s:[[0,"A",1,0,.1],[.10,"A",1.55,1,.2],[.7,"a",1.62,1,.2],[1.6,"a",1.42,.62,.15],[2.9,"a",1.15,0,.05]],j:.16,v:.28},
 aww:{d:1.5,n:34,s:[[0,"O",1.18,0,0],[.12,"O",1.22,1,.03],[.55,"o",1.02,.75,.03],[1.35,"o",.74,0,0]],j:.10,v:.12},
 ooh:{d:1.1,n:30,s:[[0,"u",.9,0,0],[.25,"u",1.0,.6,.02],[.8,"o",1.28,1,.03],[1.05,"o",1.3,0,0]],j:.08,v:.14},
 boo:{d:2.2,n:34,s:[[0,"u",.92,0,0],[.22,"u",.95,1,.02],[1.4,"u",.90,.9,.02],[2.1,"u",.82,0,0]],j:.18,v:.10},
 woo:{d:1.1,n:5,s:[[0,"u",1.6,0,0],[.12,"u",2.1,1,.05],[.5,"u",2.7,1,.05],[1.0,"u",2.2,0,0]],j:.12,v:.2}};
const crJit=()=>Math.random()*2-1;
function crVoice(L,Rr,sr,d,seg,o){const N=L.length,fem=Math.random()<.45,f0=(o.p?(fem?294:147)*(1+crJit()*.012):(fem?205:122)*(1+crJit()*(.10+(o.v||.05)))),off=Math.max(0,(o.j||.04)*(1+crJit())),len=(fem?1.14:1)*(1+crJit()*.05),pan=Math.random(),gl=Math.cos(pan*1.57),gr=Math.sin(pan*1.57),am=.6+Math.random()*.6,vb=4.5+Math.random()*2,vd=.012+Math.random()*.02;let ph=Math.random(),k=0,nz=0,y=[0,0,0,0,0,0],c=[0,0,0,0,0,0],G=[1,.75,.32],P=1,am2=0,hs=0,lp=0,ps=0;const st=Math.floor(off*sr);
 for(let n=0;n<N-st;n++){if(n%48===0){const t=n/sr;while(k<seg.length-2&&t>=seg[k+1][0])k++;const a=seg[k],b=seg[Math.min(k+1,seg.length-1)],u=clamp((t-a[0])/Math.max(.001,b[0]-a[0]),0,1),A1=CRF[a[1]],B1=CRF[b[1]];P=f0*(a[2]+(b[2]-a[2])*u)*(1+Math.sin(t*vb*6.28)*vd);am2=a[3]+(b[3]-a[3])*u;hs=a[4]+(b[4]-a[4])*u;for(let i=0;i<3;i++){const f=(A1[i]+(B1[i]-A1[i])*u)*len,bw=[95,130,210][i],r=Math.exp(-3.1416*bw/sr);c[i*2]=2*r*Math.cos(6.2832*f/sr);c[i*2+1]=-r*r;G[i]=[1,1.25,1.1][i]*(1-r)*4;}}
  ph+=P/sr;if(ph>1)ph-=1;const w=Math.random()*2-1,s0=((1-2*ph)*.8+(ph<.12?.9:0)+w*.16)*am2,src=s0-ps*.88;ps=s0;let v=0;for(let i=0;i<3;i++){const q=src*G[i]+c[i*2]*y[i*2]+c[i*2+1]*y[i*2+1];y[i*2+1]=y[i*2];y[i*2]=q;v+=q;}const hp=w-lp;lp=w;v+=hp*hs*.26;v*=am;L[n+st]+=v*gl;Rr[n+st]+=v*gr;}}
function crNorm(L,Rr,g){[L,Rr].forEach(b=>{for(let p=0;p<2;p++){let x=0,y=0;for(let i=0;i<b.length;i++){const v=b[i];y=.972*(y+v-x);x=v;b[i]=y;}}});let m=0;for(let i=0;i<L.length;i++)m=Math.max(m,Math.abs(L[i]),Math.abs(Rr[i]));if(m>0)for(let i=0;i<L.length;i++){L[i]=L[i]/m*g;Rr[i]=Rr[i]/m*g;}}
/* fold the end over the start so it loops without a click */
function crLoop(L,n){const F=L.length-n,o=new Float32Array(F);for(let i=0;i<F;i++){const u=i<n?i/n:1;o[i]=i<n?L[i]*Math.sqrt(u)+L[F+i]*Math.sqrt(1-u):L[i];}return o;}
function crJobs(){const J=[],sr=22050,B={};const mk=(k,d,n,seg,o,loop)=>{const L=new Float32Array(Math.floor(d*sr)),Rr=new Float32Array(L.length);for(let i=0;i<n;i++)J.push(()=>crVoice(L,Rr,sr,d,typeof seg==="function"?seg():seg,o));J.push(()=>{let a=L,b=Rr;if(loop){a=crLoop(L,Math.floor(.5*sr));b=crLoop(Rr,Math.floor(.5*sr));}crNorm(a,b,.9);B[k]=[a,b];});},V="aoueAO";
 /* talking, and a steady yell under it */
 mk("walla",6.5,34,()=>{const s=[[0,"a",1,0,0]];let t=Math.random()*.6;while(t<6.3){const n=2+Math.floor(Math.random()*6);for(let i=0;i<n&&t<6.3;i++){const v=V[Math.floor(Math.random()*6)],p=.9+Math.random()*.4,d=.09+Math.random()*.13;s.push([t,v,p,.05,.1],[t+d*.35,v,p*1.05,.5+Math.random()*.5,.02],[t+d,v,p*.95,.05,.15]);t+=d+.015;}t+=.15+Math.random()*1.1;}s.push([6.5,"a",1,0,0]);return s;},{j:.01,v:.1},1);
 ["roar","def","aww"].forEach(k=>mk(k,CRS[k].d+.25,CRS[k].n,CRS[k].s,CRS[k]));
 mk("din",5.5,34,()=>{const s=[[0,"A",1.3,.4,.1]];let t=.1;while(t<5.3){const v="aAoe"[Math.floor(Math.random()*4)],p=1.25+Math.random()*.55,d=.35+Math.random()*.8;s.push([t,v,p*.92,.2,.1],[t+d*.3,v,p,1,.12],[t+d,v,p*.9,.25,.1]);t+=d+.05;}s.push([5.5,"A",1.3,.4,.1]);return s;},{j:.01,v:.2},1);
 ["lets","boo","ooh","air","woo"].forEach(k=>mk(k,CRS[k].d+.25,CRS[k].n,CRS[k].s,CRS[k]));
 /* hands */
 const cl=(L,Rr,at,g)=>{const f=900+Math.random()*1500,r=Math.exp(-3.1416*520/sr),a=2*r*Math.cos(6.2832*f/sr),b=-r*r,p=Math.random(),N=Math.floor(.05*sr),s=Math.floor(at*sr);let y1=0,y2=0;for(let i=0;i<N&&s+i<L.length;i++){const y=crJit()*Math.exp(-i/sr*95)*.4+a*y1+b*y2;y2=y1;y1=y;L[s+i]+=y*g*(1-p*.7);Rr[s+i]+=y*g*(.3+p*.7);}};
 J.push(()=>{const n=Math.floor(3*sr),L=new Float32Array(n),Rr=new Float32Array(n);for(let i=0;i<70;i++){const T=.17+Math.random()*.11,q=.5+Math.random()*.6;let t=Math.random()*.35;while(t<2.85){cl(L,Rr,t,q*Math.min(1,t*4+.3)*Math.pow(1-t/2.95,.8));t+=T*(1+crJit()*.08);}}crNorm(L,Rr,.8);B.clap=[L,Rr];});
 J.push(()=>{const n=Math.floor(.35*sr),L=new Float32Array(n),Rr=new Float32Array(n);for(let i=0;i<60;i++)cl(L,Rr,.012+Math.abs(crJit()*crJit())*.045,.6+Math.random()*.5);for(let i=0;i<n;i++){const t=i/sr,v=Math.sin(6.28*(95*t-60*t*t))*Math.exp(-t*17)*1.6;L[i]+=v;Rr[i]+=v;}{let m=0;for(let i=0;i<n;i++)m=Math.max(m,Math.abs(L[i]),Math.abs(Rr[i]));for(let i=0;i<n;i++){L[i]*=.9/m;Rr[i]*=.9/m;}}B.hit=[L,Rr];});
 return {J,B,sr};}
function crBuild(){if(SFX.crB||SFX.crJ||!SFX.c)return;const W=SFX.crJ=crJobs();const step=()=>{const t=performance.now();while(W.J.length&&performance.now()-t<5)W.J.shift()();if(W.J.length)setTimeout(step,12);else{const o={},c=SFX.c;try{for(const k in W.B){const [L,Rr]=W.B[k],b=c.createBuffer(2,L.length,W.sr);b.getChannelData(0).set(L);b.getChannelData(1).set(Rr);o[k]=b;}SFX.crB=o;crOpen();}catch(e){console.warn("crowd sound",e);}}};setTimeout(step,300);}
function crOpen(){const c=SFX.c;if(!c||!SFX.crB||SFX.crN)return;try{const g=c.createGain(),dry=c.createGain(),wet=c.createGain(),cv=c.createConvolver(),lp=c.createBiquadFilter(),cp=c.createDynamicsCompressor(),n=Math.floor(c.sampleRate*1.7),ir=c.createBuffer(2,n,c.sampleRate);for(let k=0;k<2;k++){const d=ir.getChannelData(k);let l=0;for(let i=0;i<n;i++){const t=i/n;l+=((Math.random()*2-1)-l)*(.75-.6*t);d[i]=l*Math.pow(1-t,3.2);}}cv.buffer=ir;lp.type="lowpass";lp.frequency.value=6200;dry.gain.value=.62;wet.gain.value=.85;cp.threshold.value=-16;cp.ratio.value=3.5;cp.attack.value=.01;cp.release.value=.25;g.gain.value=0;const inn=c.createGain();inn.connect(dry);inn.connect(cv);cv.connect(wet);dry.connect(lp);wet.connect(lp);lp.connect(cp);cp.connect(g);g.connect(c.destination);
 const lo=k=>{const s=c.createBufferSource(),a=c.createGain();s.buffer=SFX.crB[k];s.loop=true;a.gain.value=0;s.connect(a);a.connect(inn);s.start(0,Math.random()*4);return {s,a};};SFX.crN={g,inn,w:lo("walla"),d:lo("din")};}catch(e){SFX.crN=null;}}
function crClose(){const N=SFX.crN;if(!N)return;SFX.crN=null;try{N.w.s.stop();N.d.s.stop();N.g.disconnect();}catch(e){}}
function crPlay(k,v,o){const N=SFX.crN,c=SFX.c;if(ARC)(ARC.crLog=ARC.crLog||{})[k]=(ARC.crLog[k]||0)+1;if(!N||!c||!SFX.on||!(v>.02)||!SFX.crB[k])return;try{const t=c.currentTime+((o&&o.at)||0),s=c.createBufferSource(),a=c.createGain();s.buffer=SFX.crB[k];s.playbackRate.value=(o&&o.r)||1;a.gain.value=v*({clap:.42,hit:.75,woo:.45}[k]||.8);s.connect(a);a.connect(N.inn);s.start(t);}catch(e){}}
/* called with every picture: how loud the room is right now */
function crMix(ex,mute){const A=ARC,c=SFX.c;if(!c||!SFX.on)return false;if(!SFX.crB){crBuild();return false;}if(!SFX.crN)crOpen();const N=SFX.crN;if(!N)return false;const C=A&&A.cr,e=C?C.e:.3,t=c.currentTime,q=C&&C.st>0?.28:C&&C.hush?.34:1;let talk=1;try{talk=window.speechSynthesis&&speechSynthesis.speaking?.5:1;}catch(x){}N.g.gain.setTargetAtTime(mute?0:CRV[crVol()][1]*talk*(A&&A.dm?.45:1)*(A&&A.show?.7:1),t,.12);N.w.a.gain.setTargetAtTime((.10+.10*e)*(q<1?.75:1),t,.3);N.d.a.gain.setTargetAtTime(q*(.012+Math.pow(e,2.1)*.42+Math.max(0,ex-.45)*.12+(C&&C.dis?.12+.34*e:0)),t,.22);return true;}
