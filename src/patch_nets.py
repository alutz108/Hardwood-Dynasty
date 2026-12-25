s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
r("function celebrateOpen(){",open("nets.js").read()+"function celebrateOpen(){")
i=s.rindex("</style>",0,s.index("const STU3="));s=s[:i]+open("nets.css").read()+s[i:]
# opening the floor for the ceremony
r("const P=mk(u,0).concat(mk(o,1));P.forEach","const P=NT9?NT9.C.L.map((p,i)=>({p,team:i<5?0:1,i:i%5,x:47,y:25,z:0,vz:0,vx:0,vy:0,phase:0,r:X(p),pts:0,hot:0,man:0,stuck:0,scr:null,oob:0})):mk(u,0).concat(mk(o,1));P.forEach")
r("arcRoster(ARC);arcTipSetup();arcBind();","arcRoster(ARC);arcTipSetup();if(NT9)ARC.P.forEach(q=>q.team=0);arcBind();")
r("ARC.showW=showPref()!=='off'?1:0;}arcSndInit();","ARC.showW=NT9||showPref()!=='off'?1:0;}arcSndInit();")
r("A.showW=0;kitFonts();showStart();}else if(!A.gl||!hpOn()||A.showT>7)A.showW=0;}","A.showW=0;kitFonts();A.nt?ntStart():showStart();}else if(!A.gl||!hpOn()||A.showT>(A.nt?20:7)){A.showW=0;if(A.nt){ntFail();return;}}}")
r("function showEnd(){const A=ARC,S0=A&&A.show;if(!S0)return;","function showEnd(){const A=ARC,S0=A&&A.show;if(!S0)return;if(S0.nt){ntDone();return;}")
r("function rcBeat(){const A=ARC,b=A.show&&A.show.b;","function rcBeat(){const A=ARC,b=A.show&&A.show.b;if(A.show&&A.show.nt){if(b)ntBeat(b);return;}")
r("function showAnim(dt){const A=ARC,g=A.gl,S0=A.show,b=S0.b,T0=S0.T;","function showAnim(dt){const A=ARC,g=A.gl,S0=A.show,b=S0.b,T0=S0.T;if(S0.nt){ntAnim(dt);return;}")
r("function showCam(){const A=ARC,g=A.gl,S0=A.show,b=S0.b,","function showCam(){if(ARC.show.nt)return ntCam();const A=ARC,g=A.gl,S0=A.show,b=S0.b,")
r("function showHud(c,g){const A=ARC,","function showHud(c,g){if(ARC.show.nt){ntHud(c,g);return;}const A=ARC,")
r('if(b.k==="desk"){dbSay(b);return;}','if(b.k==="desk"){dbSay(b);return;}const nt9=b.k==="nt"?b.say:"";')
r("try{const y=speechSynthesis;y.cancel();const u=new SpeechSynthesisUtterance(s);u.rate=1.08;","if(nt9)s=nt9;try{const y=speechSynthesis;y.cancel();const u=new SpeechSynthesisUtterance(s);u.rate=1.08;")
r("function g3Extras(g){const A=ARC,","function g3Extras(g){if(ARC.show&&ARC.show.nt){ntExtras(g);return;}const A=ARC,")
# feet that can stand on something, and extra people who can use their hands
r("const S9=q.hp;if(o.ovk){","const S9=q.hp;if(o.x9&&S9.ov)S9.ov=null;if(o.ovk){")
r("look:[ARC.ball.x,ARC.ball.y],ik:null});const S9","look:[ARC.ball.x,ARC.ball.y],ik:null,...(o.x9||{}),cut:!!(ARC.show&&ARC.show.nt&&ARC.show.t<.06)});const S9")
r("if(!o.seated&&o.z)q.hp.ry=","if(!o.seated&&o.z&&!o.x9)q.hp.ry=")
r("hpArm(st,S,t,e?lv(e):t[1]>16.5?[s*.8,-.3,.55]:[s*.75,-.8,-.25],hf,hn,w);}\n","hpArm(st,S,t,e?lv(e):t[1]>16.5?[s*.8,-.3,.55]:[s*.75,-.8,-.25],hf,hn,w);}\n if(o.ft)for(const S of[\"Left\",\"Right\"]){const v=o.ft[S[0]];if(v)hpLeg(st,S,lp(v));}\n")
# the coach in slacks and a pullover, now that the camera gets close to him
r("if(fl>1.5&&(R.y<12.||ax>2.2&&ax<5.9)){","if(fl>1.5&&(R.y<12.||ax>(fl>2.5&&R.y<18.1?1.1:2.2)&&ax<5.9)){")
r("else{c=B;if(fl<.5){float a=abs(vRN.z)","else{c=fl>2.5?T:B;if(fl<.5){float a=abs(vRN.z)")
r("if(fl<.5)c=mix(c,T,sst(.16,.10,abs(vRN.z))*step(R.y,14.8));}bm=F;","if(fl<.5)c=mix(c,T,sst(.16,.10,abs(vRN.z))*step(R.y,14.8));if(fl>2.5)c=mix(B,B*.55,sst(.20,.17,e)+(1.-sst(.05,.10,abs(R.x)))*step(0.,vRN.z)*step(15.6,R.y)*.8);}bm=F;")
# the net comes apart
r("const lv=[[.76,10],[.62,9.45],[.50,8.95],[.45+fl*.16,8.4+Math.sin(fl*9)*.25*fl]],M=10,wv=Math.sin(g.t*14)*fl*.12;for(let k=0;k<3;k++)for(let i=0;i<M;i++){","const c9=ntNet(sd),lv=[[.76,10],[.62*(1-c9*.45),9.45-c9*.22],[.50*(1-c9*.45),8.95-c9*.42],[(.45+fl*.16)*(1-c9*.4),8.4-c9*.55+Math.sin(fl*9)*.25*fl]],M=10,wv=Math.sin(g.t*14)*fl*.12;if(c9<.995)for(let k=0;k<3;k++)for(let i=0;i<M;i++){if(c9>0&&!k&&i<c9*M)continue;")
r("P=(r,h,an)=>[x+Math.cos(an)*r+wv*(10-h),h,25+Math.sin(an)*r];[-.5,.5]","P=(r,h,an)=>{const q9=c9&&h<9.99?c9*.55:0,m9=(c9+1)*Math.PI;return [x+Math.cos(an)*r+wv*(10-h)+Math.cos(m9)*q9,h,25+Math.sin(an)*r+Math.sin(m9)*q9];};[-.5,.5]")
r("A.tvI=setInterval(()=>{if(ARC!==A){","A.tvI=setInterval(()=>{if(ARC!==A||A.nt){")
# when it happens
r("if(N.champ===S.user&&typeof document!==\"undefined\")setTimeout(()=>{try{celebrateOpen();}catch(e){}},700);","if(N.champ===S.user)ntQueue(\"nat\",g.id);")
r("c.round++;c.cur=null;\n if(c.e.length===1){c.champ=c.e[0];","c.round++;c.cur=null;\n if(c.e.length===1){c.champ=c.e[0];if(c.champ===S.user&&c.hist.length){const z=c.hist[c.hist.length-1][0];if(z&&z[2]!==null)ntQueue(\"ct\",z[2]);}")
r("if(o.after)o.after(hit);maybeSel();showAlerts();};","if(o.after)o.after(hit);const k9=()=>{maybeSel();showAlerts();};if(!ntRun(k9))k9();};")
r('if(a==="relive"){celebrateOpen();return;}','if(a==="relive"){const N=S.ncaa,g=N&&N.r&&N.r[5]&&N.r[5][0]!==null?G(N.r[5][0]):null;ntOpen("nat",g&&winner(g)===S.user?g:null);return;}if(a==="ntnets"){const g=G(+v),k=ntTitle(g);if(k){UI.modal=null;render();ntOpen(k,g);}return;}')
r('${tbl(a,g.box.a,g.as)}${tbl(h,g.box.h,g.hs)}<button class="btn"','${ntTitle(g)&&ntCan()?`<button class="btn pri" data-act="ntnets" data-v="${g.id}" style="width:100%;margin-top:14px">Cut down the nets</button>`:""}${tbl(a,g.box.a,g.as)}${tbl(h,g.box.h,g.hs)}<button class="btn"')
import re
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok nets")
