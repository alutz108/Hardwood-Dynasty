/* ============ the whistle: traveling, goaltending, held balls, block or charge, technicals. Each one counted, so a game gets a real night's worth ============ */
const whN=k=>{const C=ARC.whN||(ARC.whN={});C[k]=(C[k]||0)+1;},whTm=t=>(t?ARC.o:ARC.u).name,whTO=t=>{(ARC.tov=ARC.tov||[0,0])[t]++;};
/* the closest official who isn't holding the ball gives the real signal */
function whSig(k){const g=ARC&&ARC.gl;if(g)g.sg9={k,t:g.t,T:k==="tech"?2.3:1.75,r:null};}
function whPose(r,RH){const A=ARC,g=A.gl,s=g&&g.sg9;if(!s)return null;const u=g.t-s.t;if(u>s.T||u<0){g.sg9=null;return null;}if(!s.r){const b=A.ball,L=g.rf.filter(z=>!(A.rh&&A.rh.r===z)).sort((a,c)=>Math.hypot(a.x-b.x,a.y-b.y)-Math.hypot(c.x-b.x,c.y-b.y));s.r=L[0]||g.rf[0];}if(RH||s.r!==r)return null;
 const w=clamp(Math.min(u/.16,(s.T-u)/.25),0,1)*.97,c=Math.cos(u*12),n=Math.sin(u*12),e=clamp((u-.5)/.14,0,1);
 const P={trav:{L:[-.26,4.35+.36*c,1.12+.36*n],R:[.26,4.35-.36*c,1.12-.36*n],dL:[1,0,.1],dR:[-1,0,.1]},
  block:{L:[-.72,3.42,.12],R:[.72,3.42,.12],dL:[.9,-.3,.2],dR:[-.9,-.3,.2],eL:[-1,.1,-.3],eR:[1,.1,-.3]},
  charge:{R:[.34,5.75,-.30],dR:[-.9,.3,0],eR:[1,.35,-.1],L:[-.42,4.35+.35*e,.7+1.25*e],dL:[0,.1,1]},
  held:{L:[-.66,5.30+.12*c,1.05],R:[.66,5.30+.12*c,1.05],dL:[0,1,.2],dR:[0,1,.2]},
  tech:{L:[-.04,5.02,1.16],R:[.03,4.70,1.16],dL:[1,0,0],dR:[0,1,0]},
  goal:{R:[.42,6.7-1.5*clamp((u-.35)/.3,0,1),1.0+.5*clamp((u-.35)/.3,0,1)],dR:[0,-.7,.7],L:[-.72,3.5,.3]},
  foul:{R:[.36,7.35,.18],dR:[0,1,0],L:[-.72,3.5,.3]}}[s.k];return P?{look:null,ik:{...P,w}}:null;}
/* ---- traveling */
function whTrav(q,tx){const A=ARC;if(A.state!=="live"||A.ball.h!==q||A.clock<=0)return false;const t=1-q.team;whN("trav");whTO(q.team);arcHeat(q,-.08);crPlayBy(t,.04,.35);arcSfx("whistle");whSig("trav");if(q.team===0&&q===A.P[A.ctrl])gpBuzz(160,.5);arcSay(`${arcName(q)} ${tx||"travels"}. ${whTm(t)} ball.`,"TRAVELING");q.ig=null;q.post=false;arcOut(t,clamp(q.x,3,91),q.y,{});return true;}
/* picking it up on the way to the rim: a shaky handle in a crowd takes one step too many */
function whGather(q,lob,fin){const A=ARC;if(lob||!fin||fin==="flt"||A.state!=="live"||A.ball.h!==q||q.z>0||A.clock<1.5||(A.clk9||0)-(q.gb9===undefined?-9:q.gb9)<.9)return false;const d=rd9(q);if(d<3||Math.hypot(q.vx,q.vy)<7)return false;const n=A.P.filter(z=>z.team!==q.team&&arcD2(z,q)<4.6).length;if(R()>=(.008+n*.008)*clamp(1.8-(q.r.drb+q.r.fin)/165,.45,1.3)*(q.team?1:.8))return false;A.aDown=0;A.cpuShoot=0;return whTrav(q,n?"takes an extra step in traffic":"takes one step too many");}
/* ---- held balls. The arrow was set by the opening tip and turns over every time it's used */
function whHeld(d,h){const A=ARC;if(A.state!=="live"||A.clock<=0)return false;const t=A.arrow||0;A.arrow=1-t;if(t!==h.team)whTO(h.team);whN("held");arcSfx("whistle");whSig("held");arcThud(d,h,.4);if(d===A.P[A.ctrl]||h===A.P[A.ctrl])gpBuzz(150,.5);h.ig=null;h.post=false;arcSay(`${arcName(d)} ties up ${arcName(h)}. The arrow gives it to ${whTm(t)}.`,"HELD BALL");arcOut(t,clamp(h.x,1,93),clamp(h.y,1,49),{});return true;}
/* ---- a drive runs into a body. Set feet is a charge, sliding feet is a block, and in between it can go either way */
function whCharge(h,D,tx){const A=ARC,me=A.P[A.ctrl];D.ank=.8;A.tf[h.team]++;whTO(h.team);arcPF(h);arcThud(h,D,1);whN("charge");whSig("charge");arcSay(tx,"CHARGE!");arcSfx("whistle");if(h===me||D===me)gpBuzz(260,.8);arcOut(D.team,h.x,h.y,{});}
function whBang(h,D,sp,dv){const A=ARC;if(sp<12.5||dv<3.2||dv>10||R()>=.055*arcSoftD(D))return false;const pc=clamp(.53-(dv-5.5)*.075+(D.r.idf-h.r.drb)*.003+(A.vn&&A.vn.t?(D.team===0)===!!A.home?.05:-.05:0),.2,.8);if(R()<pc)whCharge(h,D,`Bang-bang play, and it's a charge. ${whTm(D.team)} ball.`);else{D.ank=.5;arcThud(h,D,.9);A.flB=D;A.bb9=1;arcFoul(D.team,h,"block");}return true;}
/* ---- goaltending: he got a hand on it, but it was already coming down or off the glass */
function whGoal(s,V){const A=ARC,b=A.ball,q=s.by,t=1-q.team,Z=bx(q);whN("goal");b.shot=null;b.h=null;b.free=true;b.made=0;Z.fgm++;if(s.pts===3)Z.tpm++;if(q.asf&&q.asf.f!==q&&A.clk9-q.asf.t<3.8)bx(q.asf.f).ast++;q.asf=null;s.made=true;arcLog(q,s);arcSfx("whistle");whSig("goal");if(V===A.P[A.ctrl]&&V.team===0)gpBuzz(200,.6);arcScore(q,s.pts,"GOALTENDING",`Goaltending on ${arcName(V)}. The basket counts.`);if(ARC!==A)return;A.state="dead";A.loose=0;arcOut(t,mir(t,1),25,{});}
/* your block comes a beat late and you still reach it */
function whLate(me,s,P,a){const A=ARC;if(!P||!P.every(Number.isFinite)||s.wl||s.blk||s.dkp||me.z<.7||A.state!=="shot")return false;const e=Math.hypot(P[0]-me.x,P[2]-me.y),rc=(me.p.ht||78)/12*1.33+me.z,lay=s.fnp&&!LAYS[s.fty].fl,nr=Math.hypot(P[0]-s.rim,P[2]-25);if(e>2.7||rc<P[1]-.35||P[1]<8.8||nr>(lay?3.4:2.6)||!lay&&!(s.t>s.dur*.72))return false;s.wl=1;if(R()>=.45)return false;me.dc={ty:"hit",t:0,B:P.slice(),q:s.by,k:"tip",s:1};const b=A.ball;b.x=P[0];b.y=P[2];b.z=P[1];b.vx=-dirOf(s.by.team)*(5+R()*5);b.vy=(R()-.5)*14;b.vz=2;whGoal(s,me);return true;}
/* ---- technicals. About one every eight or ten games: two shots for their best shooter, then play picks up where it was */
function whTech(by,tm,tx,back,sh){const A=ARC,t=1-tm;whN(sh?"flag":"tech");A.tf[tm]++;if(by)arcPF(by);arcSfx("whistle");whSig(sh?"foul":"tech");crPlayBy(t,.06,.6);const s=sh||A.P.filter(q=>q.team===t&&!q.e.out).sort((a,b)=>b.r.ft-a.r.ft)[0];arcSay(`${tx} ${arcName(s)} shoots two.`,sh?"FLAGRANT":"TECHNICAL");arcFtStart(s,2,{tk:back,wait:1.9,fl:!!sh});return true;}
function whTemper(by,who){const A=ARC,C=A.whN||{},x=who.x,y=who.y,t=who.team,d=by?by.team:1-t,back=()=>arcOut(t,x,y,{foul:1,wait:1.2});if(!by||C.tech||A.per>=2&&A.clock<10)return false;
 const pf=by.e?by.e.pf:0;if(R()<.0015+(pf>=arcFL()-1?.011:0)+(arcHL(by)<-1?.004:0))return whTech(by,d,`${arcName(by)} has plenty to say about that one. Technical foul.`,back);
 if(d===1&&A.per>=2&&arcMg(1)<=-8&&R()<.010)return whTech(null,1,`The ${A.o.name} bench won't let it go. Technical foul.`,back);return false;}
/* he dunked on somebody and stood there looking at him */
function whStare(q,v){const A=ARC;if(!v||(A.whN||{}).tech||A.clock<8||R()>=.016)return;const t=1-q.team;A.next=()=>whTech(q,q.team,`${arcName(q)} stares down ${arcName(v)}. Technical foul.`,()=>{A.mk9=0;arcInbound(t);});A.timer=Math.min(A.timer,1.1);}
/* grabbing a man from behind when nobody is between him and the rim */
function whPath(me,h){const A=ARC,rim=rimOf(h.team),dh=Math.hypot(rim-h.x,25-h.y),to=(h.vx*(rim-h.x)+h.vy*(25-h.y))/(dh||1);return A.crossed!==false&&(h.x-47)*dirOf(h.team)>-8&&to>8&&dh>5&&!A.P.some(z=>z.team!==h.team&&Math.hypot(rim-z.x,25-z.y)<dh+.4);}
function whFlag(me,h){const A=ARC,x=h.x,y=h.y,t=h.team;if(!whPath(me,h)||arcMustF9())return false;arcThud(me,h,.9);return whTech(me,me.team,`${arcName(me)} grabs him on a clear path to the rim. Flagrant foul, and they keep the ball.`,()=>arcOut(t,x,y,{foul:1,wait:1.2}),h);}
/* trailing late everybody knows you have to foul, and they call it a common one */
const arcMustF9=()=>{const A=ARC;return A.per>=2&&A.clock<45&&arcMg(0)<0;};
/* ---- every frame while the ball is live */
function whTick(dt){const A=ARC,b=A.ball,h=b.h,W=A.wh9||(A.wh9={h:null,t:0,st:0,due:0});if(A.state!=="live"||A.eh||A.ft){W.h=null;W.ps=null;W.due=0;return;}
 if(h!==W.h){const ps=W.ps;W.h=h;W.t=0;W.st=0;W.due=0;W.sp=0;if(h&&ps&&ps.to===h&&A.crossed&&h.z<=0&&Math.hypot(h.vx,h.vy)>10&&R()<.022*clamp(1.75-h.r.drb/90,.45,1.25)*(h.team?1:.8)){W.due=.24;W.tx="takes an extra step on the catch";}}
 W.ps=b.pass||null;if(!h||h.dk||A.cpuShoot>0||A.aDown)return;W.t+=dt;if(W.due>0){W.due-=dt;if(W.due<=0&&h.z<=0)whTrav(h,W.tx);return;}
 const N=A.P.filter(z=>z.team!==h.team&&z.z<=0&&!(z.stuck>0)&&arcD2(z,h)<2.8),sp=Math.hypot(h.vx,h.vy);
 /* a spin in a crowd */if(h.mvT>0&&h.mvA==="spin"&&!W.sp){W.sp=1;if(N.length&&R()<.014*clamp(1.8-h.r.drb/85,.4,1.3)){W.due=.22;W.tx="travels on the spin";return;}}else if(!(h.mvT>0))W.sp=0;
 /* two men on him and nowhere to go */W.st=N.length>1&&sp<4&&!h.post?W.st+dt:0;
 if(W.st>.8&&R()<dt*(h.team?.26:.20)){const me=A.P[A.ctrl],d=N.includes(me)?me:N[0];if(h.team===0&&R()<.4)whTrav(h,"travels in the trap");else whHeld(d,h);return;}
 /* smothered on the block */if(h.post&&N.length&&W.t>1.6&&R()<dt*.016*(N.length>1?2.6:1)){R()<.5?whTrav(h,"shuffles his feet on the block"):whHeld(N[0],h);}}
/* ============ TV timeouts: the first whistle past the mark. One at the middle of each half in the shorter games, the real 16, 12, 8 and 4 in a 20 minute half ============ */
function tvtPref(){if(!UI.tvt9){const v=lsGet("hdTvt");UI.tvt9=v==="off"?"off":"on";}return UI.tvt9;}
const tvtMarks=()=>{const m=ARC.mins;return (m>=20?[16,12,8,4]:m>=5?[m/2]:[]).map(v=>v*60);};
function tvtAt(){const A=ARC;return A.tvD&&A.tvD.per===A.per?A.tvD:(A.tvD={per:A.per,i:0});}
function tvtPass(c){const D=tvtAt(),M=tvtMarks();while(D.i<M.length&&M[D.i]>=c)D.i++;}
function tvtDue(){const A=ARC;if(A.per>2||A.result||A.tour||tvtPref()==="off"||!A.ros)return false;const m=tvtMarks()[tvtAt().i];return m!==undefined&&A.clock<=m&&A.clock>55;}
/* no whistle for a while: the short halves don't wait forever, so it comes after the next basket */
function tvtMade(t){const A=ARC,m=tvtMarks()[tvtAt().i];if(m===undefined||A.clock>m-(A.mins>=20?100:35))return false;return tvtRun(null,()=>arcInbound(t),t);}
/* somebody calls one right around the mark: that's the break, same as the real rule */
function tvtEat(){const A=ARC;if(!A||!A.mins||A.per>2)return;tvtPass(A.clock-30*Math.min(1,A.mins/20));}
function tvtRun(keep,next,t9){const A=ARC;if(!tvtDue())return false;tvtPass(A.clock);A.tvT=t9;if(t9!==undefined){A.mk9=0;A.nx=null;}whN("tvt");A.toQ=0;A.rn=[0,0];A.leg=A.leg.map(v=>Math.min(1,v+.35));arcRest(.2);A.ros.forEach(L=>L.forEach(e=>{if(e.ht)e.ht*=.6;}));arcSubs(keep||null,1);A.state="dead";A.timer=1;A.next=next||arcIbReady;const C=crGet();C.brk9=8;C.e+=(.38-C.e)*.45;const s=Math.ceil(A.clock),ck=Math.floor(s/60)+":"+String(s%60).padStart(2,"0");arcSay(`TV timeout with ${ck} left in the ${A.per===1?"first":"second"} half.`);
 const S0={tv:1,ck};if(A.gl&&A.gl.hp&&A.loop9&&showPref()!=="off"){const ho=A.vn.t?(A.home?0:1):0,n=A.tvtN=(A.tvtN||0)+1;let L=[];try{L=rcAdjust().filter(x=>!/first four minutes/.test(x));}catch(e){}A.show={m:"half",half:1,tv:1,K:gameKind(A.g),B:[{k:"tvt",d:7.5,n,ck,tip:L[0]||""}],i:-1,t:0,T:0,ho,vi:1-ho,wu:{}};shBadge(A.u);shBadge(A.o);showBeat(0);showMusic(true);const el=document.getElementById("arcade");if(el)el.classList.add("show");}else tvtBack();return true;}
/* out of the break: everybody's in place, and you can call something */
function tvtBack(){const A=ARC,q=GP.use&&qkOn();if(A.ibs){const S=A.ibs;S.cut=1;arcIbPlace();tiRef(S);A.timer=q?2.7:1.1;if(q){A.qk={side:S.team?"def":S.k==="x"?"off":"ib",d:"u",pg:0,to:2};qkShow();}else toTab("TV timeout","");}else if(A.tvT!==undefined){A.nx=A.tvT;A.timer=q?2.7:1.1;if(q){A.qk={side:A.tvT?"def":"off",d:"u",pg:0,to:2};qkShow();}else toTab("TV timeout","");}else{A.timer=.6;toTab("TV timeout","");}}
const tvtRow=()=>{const m=ARC.mins,on=tvtPref()!=="off";return {t:"TV timeouts",v:!on?"Off":m>=20?"Every 4 minutes":m>=5?"One each half":"None this short",s:on?"The first whistle past the mark. Legs come back, runs cool off and you can make a call":"No breaks but the ones you and the other coach call",lr:()=>{UI.tvt9=on?"off":"on";lsSet("hdTvt",UI.tvt9);}};};
/* the picture while they're away: score, clock, and who's doing it */
function tvtHud(c,o){const {t,b,A,P,VW,VH,box,tx,bd,al,tc,t2,on,GOLD,INK,wipe}=o,a=shE(t,.15,.45),W1=P?VW-32:Math.min(1000,VW-130),mid=VW/2,x=mid-W1/2,h=P?78:88,rh=P?62:66,y=VH-(P?300:232);al(a);c.save();c.translate(0,(1-a)*50);box(x,y,W1/2,h,tc(0));box(mid,y,W1/2,h,tc(1));const cy=y+h/2;bd(A.u,x+(P?38:56),cy,P?52:72);bd(A.o,x+W1-(P?38:56),cy,P?52:72);tx(P?A.u.ab:A.u.name.toUpperCase(),x+(P?70:104),cy+2,"h",P?24:31,on(0),"left",W1/2-(P?170:262));tx(P?A.o.ab:A.o.name.toUpperCase(),x+W1-(P?70:104),cy+2,"h",P?24:31,on(1),"right",W1/2-(P?170:262));
 const cw=P?92:136;box(mid-cw/2,y,cw,h,INK);tx(b.ck,mid,cy-8,"h",P?28:38,GOLD,"center");tx(A.per===1?"1ST HALF":"2ND HALF",mid,cy+(P?20:25),"o",P?12:15,"#fff","center");tx(A.score[0],mid-cw/2-(P?28:44),cy+3,"h",P?42:58,on(0),"center",P?50:80);tx(A.score[1],mid+cw/2+(P?28:44),cy+3,"h",P?42:58,on(1),"center",P?50:80);c.restore();
 const y2=y+h+8;if(b.n%2){[0,1].forEach(s=>{const q=A.ros[s].filter(e=>e.sec>1).sort((p,r)=>bxVal(r)-bxVal(p))[0]||A.ros[s][0],w=P?W1:W1/2-4,X=P?x:x+s*(W1/2+4),Y=P?y2+s*(rh+6):y2;al(shE(t,.6+s*.2,.4));box(X,Y,w,rh,"rgba(10,15,28,.92)");box(X,Y,rh,rh,tc(s));tx(jnum(q.p),X+rh/2,Y+rh/2+3,"b",28,on(s),"center");tx(`${q.p.fn} ${q.p.ln}`.toUpperCase(),X+rh+16,Y+21,"o",19,"#fff","left",w-rh-30);tx(bxLine(q),X+rh+16,Y+46,"h",20,GOLD,"left",w-rh-30);});}
 else{const L=bxRows().filter(z=>["FIELD GOALS","THREES","REBOUNDS","TURNOVERS"].includes(z[0])),w=P?W1/2:W1/L.length;L.forEach(([n,p,q],i)=>{const X=x+(P?i%2:i)*w,Y=y2+(P?(i>>1)*(rh+6):0);al(shE(t,.5+i*.12,.35));box(X+(i?3:0),Y,w-(i?3:0),rh,"rgba(10,15,28,.92)");tx(n,X+w/2,Y+17,"o",13,"rgba(255,255,255,.72)","center",w-12);tx(p,X+w*.27,Y+43,"h",24,"#fff","center",w*.4);tx(q,X+w*.73,Y+43,"h",24,"#fff","center",w*.4);c.fillStyle="rgba(255,255,255,.3)";c.fillRect(X+w/2-.5,Y+30,1,24);});}
 if(b.tip){const Y=y2+(P?2*(rh+6):rh+8);al(shE(t,1.3,.45));box(x,Y,W1,P?44:42,"rgba(10,15,28,.92)");box(x,Y,P?76:96,P?44:42,GOLD);tx("BENCH",x+(P?38:48),Y+(P?23:22),"h",P?17:20,INK,"center");tx(b.tip,x+(P?88:114),Y+(P?23:22),"o",P?14:19,"#fff","left",W1-(P?100:130));}wipe(0);}
