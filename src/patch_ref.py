# Officials and coaches dress like officials and coaches: slacks, short-sleeve stripes, black collar. Refs signal
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# --- shape
r("if(pt==3)p+=n*.03*smoothstep(11.3,11.8,p0.y);if(pt==3){float t=","""bool pnt=k2.w>.5&&k2.w<1.5||k2.w>2.5;if(pnt&&(pt==0||pt==4)&&p0.y<11.6&&abs(p0.x)<4.2){float ub=smoothstep(11.6,10.4,p0.y);vec2 lc=vec2(sign(p0.x)*mix(2.24,1.55,smoothstep(1.,10.5,p0.y)),mix(.05,.30,smoothstep(1.,10.5,p0.y))),ld=vec2(p0.x,p0.z)-lc;float ll=max(length(ld),.01),wr=mix(.92,1.12,smoothstep(2.,8.5,p0.y));p.xz+=ld/ll*max(0.,wr-ll)*ub*smoothstep(.95,1.25,p0.y);p+=n*.10*ub;}
if(k2.w>.5&&k2.w<1.5&&pt==0&&p0.y>9.&&abs(p0.x)>2.&&abs(p0.x)<3.9)p+=n*.17*smoothstep(3.9,3.75,abs(p0.x))*smoothstep(2.,2.4,abs(p0.x));
if(pt==3)p+=n*.03*smoothstep(11.3,11.8,p0.y);if(pt==3&&pnt){float ub=smoothstep(11.4,9.6,p0.y);vec2 lc=vec2(sign(p0.x)*mix(2.24,1.55,smoothstep(1.,10.5,p0.y)),mix(.05,.30,smoothstep(1.,10.5,p0.y))),ld=vec2(p0.x,p0.z)-lc;float ll=max(length(ld),.01);p.xz=mix(p.xz,lc+ld/ll*(mix(.92,1.12,smoothstep(2.,8.5,p0.y))+.12+.25*smoothstep(8.8,10.6,p0.y)),ub);}if(pt==3&&!pnt){float t=""")
# --- color
r("if(fl>1.5&&(R.y<12.&&ax<4.2||","""if(fl>.5&&fl<1.5){if(R.y<12.&&ax<4.2){c=vec3(.045,.048,.055)*(.9+.2*n3(R*6.));sk=0.;gl=.05;}else if(R.y<18.1&&ax>1.05&&ax<3.78){c=ax>3.62?vec3(.06):mix(vec3(.94),vec3(.06),step(.5,fract(ax>2.3?R.z*1.25+.1:R.x*1.15+.25)));sk=0.;gl=.05;}else if(R.y>17.35&&R.y<18.0&&ax<1.3){c=vec3(.06);sk=0.;gl=.05;}}
if(fl>1.5&&(R.y<12.&&ax<4.2||""")
r("else{c=fl>2.5?T:B;if(fl<.5){","else{c=fl>2.5?T:fl>.5&&fl<1.5?vec3(.045,.048,.055):B;if(fl>.5&&R.y>12.0)c*=.55;if(fl<.5){")
r("else if(pt==4){c=fl>1.5?T:","else if(pt==4){c=fl>1.5?T:fl>.5?vec3(.045,.048,.055):")
# --- signals: the nearest official points on a whistle
r("function arcSfx(k,v){","function arcSfx(k,v){if(k==='whistle'&&ARC&&ARC.gl&&ARC.gl.rf){const g=ARC.gl,b=ARC.ball;g.wh9=g.t+1.5;g.whR=g.rf.slice().sort((a,c)=>Math.hypot(a.x-b.x,a.y-b.y)-Math.hypot(c.x-b.x,c.y-b.y))[0];}")
r("cell:12,ph:r.ph,","cell:12,ovk:g.whR===r&&g.wh9>g.t&&r.v<4?'point':null,ph:r.ph,")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok ref")
