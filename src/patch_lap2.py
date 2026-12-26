# Laptop mode, second pass: skip the finishing work nobody sees while the game is being played
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# a short version of the last step: same color and sharpening, no corner shading, no background blur
r("const G3_PV=`#version 300 es","""const G3_PL=`#version 300 es
precision highp float;in vec2 v;uniform sampler2D uS,uB;uniform vec2 uPx;uniform float uT;out vec4 o;
void main(){vec3 c=texture(uS,v).rgb,b=texture(uB,v).rgb;vec3 e=(texture(uS,v+uPx*vec2(.7,.7)).rgb+texture(uS,v-uPx*vec2(.7,.7)).rgb)*.5;c+=(c-e)*.24;c*=vec3(.955,.965,.99);c+=max(b-.66,0.)*.8;
c=max(c,0.);c=c*(1.08+.10*c)/(1.+.17*c);float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.10);c=mix(c,c*c*(3.-2.*c),.30);vec2 q=v-.5;c*=1.-dot(q,q)*.24;o=vec4(c,1);}`;
const G3_PV=`#version 300 es""")
r('g.pc=pr(G3_PC,["uS","uB","uA","uD","uPx","uF","uT"]);','g.pc=pr(G3_PC,["uS","uB","uA","uD","uPx","uF","uT"]);g.pl9=pr(G3_PL,["uS","uB","uPx","uT"]);')
r("if(o&&o.w===w&&o.h===h)return o;","if(o&&o.w===w&&o.h===h&&o.lap===!!g.lap)return o;")
r("const n={w,h,t:[],r:[],f:[]},T=(iw,ih","const n={w,h,lap:!!g.lap,t:[],r:[],f:[]},T=(iw,ih")
r("const sm=Math.min(4,gl.getParameter(gl.MAX_SAMPLES)||4)","const sm=Math.min(g.lap?2:4,gl.getParameter(gl.MAX_SAMPLES)||4)")
r("function g3Post(g,w,h){const gl=g.gl,t=g.tg,","function g3Post(g,w,h){const L9=g.lap&&!g.rp&&!(ARC&&ARC.show),gl=g.gl,t=g.tg,")
r("gl.blitFramebuffer(0,0,w,h,0,0,w,h,gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT,gl.NEAREST);gl.disable(gl.DEPTH_TEST);","gl.blitFramebuffer(0,0,w,h,0,0,w,h,L9?gl.COLOR_BUFFER_BIT:gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT,gl.NEAREST);if(L9&&gl.invalidateFramebuffer)gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER,[gl.COLOR_ATTACHMENT0,gl.DEPTH_STENCIL_ATTACHMENT]);gl.disable(gl.DEPTH_TEST);")
r("gl.useProgram(g.pa.p);gl.uniform1i(g.pa.u.uD,0);gl.uniform2fv(g.pa.u.uK,K);tx(0,t.dt);full(t.ao.f,t.ao.w,t.ao.h);","if(!L9){gl.useProgram(g.pa.p);gl.uniform1i(g.pa.u.uD,0);gl.uniform2fv(g.pa.u.uK,K);tx(0,t.dt);full(t.ao.f,t.ao.w,t.ao.h);}")
r(" gl.useProgram(g.pc.p);const u=g.pc.u;"," if(L9){const u=g.pl9.u;gl.useProgram(g.pl9.p);gl.uniform1i(u.uS,0);gl.uniform1i(u.uB,1);tx(0,t.rs.t);tx(1,t.b1.t);gl.uniform2f(u.uPx,1/w,1/h);full(null,w,h);gl.activeTexture(gl.TEXTURE0);gl.bindVertexArray(null);return;}\n gl.useProgram(g.pc.p);const u=g.pc.u;")
# fur and pompoms: fewer layers when they are small on screen
r("const n=g.lv||g.lap?3:(px>40","const n=g.lap?(px>40?3:px>16?1:0):g.lv?3:(px>40")
# shadows: half the samples per pixel
r("s=0.;for(int i=0;i<10;i++){float k=(float(i)+.5)/10.,t=a+k*15.1;","s=0.;int N9=uShOn>.8?10:5;float R9=1./float(N9);if(N9<10)r*=.5;for(int i=0;i<N9;i++){float k=(float(i)+.5)*R9,t=a+k*15.1;")
r("q.z-.0009));}return s*.1;}","q.z-.0009));}return s*R9;}")
r("gl.uniform1f(p.lk.o,on?1:0);","gl.uniform1f(p.lk.o,on?g.lap?.6:1:0);")
# step in a little sooner, so it settles nearer to 60
r("const slow=Math.max(22,G.cap*1.3);","const slow=Math.max(g.lap?20.5:19.5,G.cap*1.3);")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok lap2")
