s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("const LK_CV=`");j=s.index("const LK_CF=`",i);s=s[:i]+s[j:]
r("[gl.VERTEX_SHADER,LK_CV]","[gl.VERTEX_SHADER,FNV]")
i=s.index("/* ============ the building: a home crowd with a mood");s=s[:i]+open("fans.js").read()+s[i:]
i=s.rindex("</style>",0,s.index("const STU3="));s=s[:i]+open("fans.css").read()+s[i:]
r("gl.uniform1f(s.u.uGo,C?C.lvv:0);}","gl.uniform4fv(s.u.uF,fnTick(g,g.dt));}")
# mood and chants
r("if(C.cT<=0&&C.st<=0&&!A.show){if(C.ab>0","if(fnChant(dt,def)){}else if(C.cT<=0&&C.st<=0&&!A.show){if(C.ab>0")
r("function crTO(t){const A=ARC,C=crGet();if(C.h<0)return;","function crTO(t){const A=ARC,C=crGet();if(C.h<0)return;C.brk9=5.5;if(t===1)fnCut();")
r("*(late?.12:0)" if False else "+(bz?.4:0));C.st=0;crPlay(","+(bz?.4:0));C.st=0;C.bu=bz?4:bigp?2.2:late?1.4:C.e>.6?.8:C.bu;crPlay(")
r("function crPlayBy(t,v,k){const C=crGet();if(C.h<0||t===C.h){","function crPlayBy(t,v,k){const C=crGet();if(C.h<0||t===C.h){C.bu=Math.max(C.bu||0,1.1);")
r("function crClose(){","function crClose(){try{fnBand(false);}catch(e){}")
# more things to yell
r(' woo:{d:1.1,n:5,',''' over:{d:1.65,n:32,p:1,s:[[0,"o",1.19,0,0],[.04,"o",1.19,1,0],[.34,"u",1.19,.7,0],[.40,"r",1.19,.8,0],[.66,"r",1.19,.2,0],[.78,"e",1.19,1,0],[1.10,"i",1.19,.7,0],[1.16,"e",1,.05,.4],[1.22,"e",1,1,0],[1.5,"e",.98,.5,0],[1.6,"e",.96,0,0]],j:.035},
 bel:{d:5.2,n:34,s:[[0,"a",1.02,0,0],[.05,"a",1.06,1,0],[.32,"i",1.02,.6,0],[.42,"i",1,.1,0],[.52,"i",1,.7,0],[.62,"i",1.08,1,0],[1.0,"i",1.02,.5,.2],[1.1,"A",1,.1,.4],[1.25,"A",1.02,.9,0],[1.5,"A",1,.05,.4],[1.62,"u",1.02,.3,0],[1.72,"i",1.06,1,0],[1.95,"u",1,.3,0],[2.05,"i",1.04,.9,0],[2.3,"u",1,.3,0],[2.42,"i",1.12,1,0],[2.95,"i",1.02,.3,0],[3.05,"i",1,0,0],[3.2,"a",1.1,0,0],[5.1,"a",1,0,0]],j:.03},
 lft:{d:.5,n:28,s:[[0,"e",1.05,0,0],[.04,"e",1.1,1,0],[.26,"e",1,.5,.3],[.40,"e",.95,0,.3]],j:.025},rgt:{d:.5,n:28,s:[[0,"a",.98,0,0],[.04,"a",1,1,0],[.26,"i",.95,.6,.2],[.40,"i",.9,0,.3]],j:.025},
 sit:{d:1.4,n:38,s:[[0,"i",1.15,0,.9],[.12,"i",1.22,1,.1],[.34,"i",1.1,.1,.4],[.46,"a",1.25,1,0],[.80,"u",1.1,.9,0],[1.25,"u",.8,0,0]],j:.03,v:.10},
 swell:{d:3.4,n:36,s:[[0,"u",.95,0,0],[.5,"u",1.0,.35,.02],[1.8,"o",1.25,.7,.05],[2.7,"a",1.6,1,.12],[3.0,"a",1.65,1,.15],[3.35,"a",1.3,0,0]],j:.14,v:.16},
 n5:{d:.55,n:26,s:[[0,"a",1,0,.4],[.06,"a",1.06,1,0],[.32,"i",1,.6,.1],[.48,"i",.9,0,.2]],j:.03},n4:{d:.55,n:26,s:[[0,"o",1,0,.4],[.06,"o",1.06,1,0],[.32,"r",1,.6,0],[.48,"r",.9,0,0]],j:.03},n3:{d:.55,n:26,s:[[0,"r",1.02,.1,.5],[.08,"i",1.08,1,0],[.36,"i",1,.7,0],[.5,"i",.9,0,0]],j:.03},n2:{d:.55,n:26,s:[[0,"u",1.02,0,.8],[.05,"u",1.1,1,0],[.36,"u",1,.7,0],[.5,"u",.9,0,0]],j:.03},n1:{d:.7,n:32,s:[[0,"u",1.05,0,0],[.05,"u",1.1,.8,0],[.14,"a",1.18,1,0],[.44,"a",1.05,.8,0],[.62,"a",.9,0,0]],j:.03},
 woo:{d:1.1,n:5,''')
r('["lets","boo","ooh","air","woo"].forEach(','["lets","boo","ooh","air","woo","swell","n5","n4","n3","n2","n1","over","lft","rgt","sit","bel"].forEach(')
r("CRL[R.lv][0]","(CRL[R.lv]||CRL[0])[0]",s.count("CRL[R.lv][0]"))
# cameras
r("fv=U.fv;}}}g.eye=e;","fv=U.fv;}}if(A.cc){const U=fnCam();if(U){e=U.e;c.splice(0,3,...U.c);fv=U.fv;}}}g.eye=e;")
r('if(A.cu&&A.cu.on&&A.state==="dead"&&!g.rp&&!(g.fade>0))return;','if(A.cu&&A.cu.on&&A.state==="dead"&&!g.rp&&!(g.fade>0))return;if(A.cc&&A.cc.t>0&&A.state==="dead"&&!g.rp&&!A.show)return;')
r("function arcSkip(){const A=ARC;if(!A)return false;","function arcSkip(){const A=ARC;if(!A)return false;if(A.cc&&A.cc.t>0&&!A.show){A.cc=null;A.timer=Math.min(A.timer,.4);return true;}")
# storming the court
r('const ho=A.vn.t?(A.home?0:1):0;A.show={m:kind,rc:1,','const SB=post?fnStorm():null;if(SB)B.unshift({k:"storm",d:9,s:SB});const ho=A.vn.t?(A.home?0:1):0;A.show={m:kind,rc:1,sb:SB?1:0,')
i=s.index("A.show={m:kind,rc:1,sb:");j=s.index("showBeat(0);showMusic(true);return true;}",i);s=s[:j]+"showBeat(0);if(!SB)showMusic(true);return true;}"+s[j+len("showBeat(0);showMusic(true);return true;}"):]
r('if(A.show&&A.show.nt){if(b)ntBeat(b);return;}','if(A.show&&A.show.nt){if(b)ntBeat(b);return;}if(b&&A.show.sb&&b.k!=="storm"){A.show.sb=0;showMusic(true);}')
r('if(!s||!s.rc||A.db||s.i!==0||s.t<1.7','if(!s||!s.rc||A.db||!s.b||s.b.k!=="fin"&&s.b.k!=="half"||s.t<1.7')
r('if(b.k==="fin")return `Final.','if(b.k==="storm")return `They are storming the court! ${b.s.H.name} takes down ${b.s.rv?"number "+b.s.rv+" ":""}${b.s.V.name}!`;if(b.k==="fin")return `Final.')
r(' if(b.k==="fin"){const a=shE(t,.25,.45),W1',''' if(b.k==="storm"){const a=shE(t,.9,.45),y=VH-(P?210:176),W1=Math.min(P?VW-32:900,VW-60),x=mid-W1/2,s=b.s.h;al(a);c.save();c.translate(0,(1-a)*70);box(x,y,W1,P?84:92,tc(s),18);box(x-6,y+(P?84:92),W1,P?40:44,INK,8);box(x-4,y-7,W1,7,GOLD,2);bd(b.s.H,x+(P?52:78),y+(P?42:46),P?78:104);tx("STORMING THE COURT",x+(P?100:150),y+(P?44:49),"h",P?32:58,on(s),"left",W1-(P?120:180));tx(`${b.s.H.name} takes down ${b.s.rv?"No. "+b.s.rv+" ":""}${b.s.V.name}, ${sc[s]}-${sc[1-s]}`,x+(P?100:150),y+(P?105:115),"o",P?17:24,"#fff","left",W1-(P?120:180));c.restore();wipe(s);}
 else if(b.k==="fin"){const a=shE(t,.25,.45),W1''')
r("function showCam(){if(ARC.show.nt)return ntCam();","function showCam(){if(ARC.show.nt)return ntCam();if(ARC.show.b.k==='storm'){const q=fnStormCam(ARC.show,ARC.show.b);ARC.show.eye=q.e;return q;}")
r('else if(b.k==="keys")role="huddle";','else if(b.k==="keys")role="huddle";else if(b.k==="storm")role=q.team===b.s.h?"mob":"off";')
r('  else if(role==="huddle"){','  else if(role==="mob"){const a=q.i/5*6.2832+.4;o.x=47+Math.cos(a)*2.5;o.y=25+Math.sin(a)*2.5;o.ang=a+Math.PI;o.z=Math.max(0,Math.sin(S0.T*6+q.i*1.4))*.45;if(S0.t>.02)ov(q.i%3?"cheer":"clap",.95);}\n  else if(role==="off"){o.x=26-q.i*3-S0.t*1.6;o.y=-2.6;o.ang=Math.PI;o.vx=-1.6;}\n  else if(role==="huddle"){')
import re
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok fans")
