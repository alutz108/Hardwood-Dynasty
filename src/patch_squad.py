import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("/* a look at the crowd",0) if 0 else s.index("function fnCut(){");s=s[:i]+open("costume.js").read()+open("costume2.js").read()+open("costume3.js").read()+open("squad.js").read()+s[i:]
r("const HP_ROWS=40;","const HP_ROWS=42;")
r("const q=h.ex[r]||(h.ex[r]={i:r});","const q=h.ex[r]&&!h.ex[r].par?h.ex[r]:(h.ex[r]={i:r});")
r("nP=g.n;g3Extras(g);if(g.hp)hpUpload(g);","nP=g.n;g3Extras(g);try{sqDraw(g);}catch(e){if(!g.sqE){g.sqE=1;UI.noSq=1;console.warn('squad',e);}}if(g.hp)hpUpload(g);")
r("[g.bp,...(A.show&&g.wb||[])].forEach","[...(sqOut()?[]:[g.bp]),...(A.show&&g.wb||[])].forEach")
r("const me=g.rp||A.show?null:A.P[A.ctrl];if(me)flat(","const me=g.rp||A.show||sqOut()?null:A.P[A.ctrl];if(me)flat(")
r('{t:"Players",v:hpOn()?"New":"Classic",','{t:"Mascots and cheerleaders",v:sqWant()?"On":"Off",off:!G||!hpOn()||!g3HQ(),lr:()=>{UI.noSq=sqWant();lsSet("hdSq",UI.noSq?"0":"1");}},{t:"Players",v:hpOn()?"New":"Classic",')
# the flat ones step aside for the real ones
r("if(z>4.5&&z<5.5){fr=0.;bob=0.;}","if(z>4.5&&z<5.5){fr=0.;bob=0.;}")
r("vec3 mv=vec3(0.);float sc=1.;","vec3 mv=vec3(0.);float sc=1.;if(chr&&uF[4].z<-.5)sc=0.;")
r("F.band,F.pp,F.dance,g.yb||0]","F.band,F.pp,g.sqOn&&g.hq?-1:F.dance,g.yb||0]")
r("F.nc=(F.nc||0)+1;const bd=","F.nc=(F.nc||0)+1;if(F.nc%2===1&&sqCut())return;const bd=")
r("(F.nc||0)>=4||A.clock<4","(F.nc||0)>=5||A.clock<4")
r('if(!U||U.t<0||A.state!=="dead")return null;','if(!U||U.t<0||A.state!=="dead")return null;if(U.k==="sq")return sqCam(U);')
r("function hpDraw(g,mode,sx,sy,al,all){","function hpDraw(g,mode,sx,sy,al,all){hpDraw0(g,mode,sx,sy,al,all);if(g.cs&&g.cs.L.length)csDraw(g,mode,sx,sy,al);}\nfunction hpDraw0(g,mode,sx,sy,al,all){")
r("if(pt==2)p-=n*.24*smoothstep(12.55,12.15,p0.y);","if(pt==2)p-=n*.24*smoothstep(12.55,12.15,p0.y);if(texelFetch(uK,ivec2(0,r),0).w<-1.5){if(pt==2)p.xz*=mix(.70,1.,smoothstep(12.5,13.3,p0.y));if(pt==3){p.y=max(p.y,10.7);p.xz*=.72;}}")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok squad")
