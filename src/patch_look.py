import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("/* center-hung scoreboard */",open("look.js").read()+"/* center-hung scoreboard */")
# ---- shadows into the three shaders
r("uniform float uDim,uSA;out vec4 o;float hs(vec2 p)","uniform float uDim,uSA;out vec4 o;\n${LK_SH}float hs(vec2 p)")
r("uniform int uK;uniform sampler2D uTex;uniform float uT;uniform vec3 uEye;out vec4 o;\nvoid main(){","uniform int uK;uniform sampler2D uTex;uniform float uT;uniform vec3 uEye;out vec4 o;\n${LK_SH}void main(){")
r("uniform float uSA,uHQ;uniform vec2 uJg;out vec4 o;\n","uniform float uSA,uHQ;uniform vec2 uJg;out vec4 o;\n${LK_SH}")
# LK_SH must exist before the shader strings
i=s.index("const LK_SH=`");j=s.index("`;\n",i)+3;blk=s[i:j];s=s[:i]+s[j:];k=min(s.index(x) for x in("const HP_VS=`","const G3_VS=`"));s=s[:k]+blk+s[k:]
r("if(uMode==2){o=vec4(0,0,0,uSA);return;}int pt","if(uMode==2||uMode==5){o=vec4(0,0,0,uSA);return;}int pt")
# people: warmer key, deeper shade, sweat
r("vec3 li=vec3(.36,.38,.43)*mix(.70,1.18,h)+vec3(.80,.76,.68)*k+vec3(.24,.25,.30)*kk;","float SH=uMode==0?shd(vW,n,1.):1.;k*=mix(.30,1.,SH);kk*=mix(.72,1.,SH);vec3 li=vec3(.33,.35,.41)*mix(.62,1.22,h)*mix(.86,1.,SH)+vec3(.88,.83,.74)*k+vec3(.24,.26,.32)*kk;")
r("sp=pow(max(dot(n,hv),0.),sk>.5?26.:pt==5?48.:pt==6?220.:14.)*gl,","sp=pow(max(dot(n,hv),0.),sk>.5?30.:pt==5?48.:pt==6?220.:14.)*gl*mix(.35,1.,SH)*(sk>.5?1.+max(uHQ-1.,0.)*1.5:1.),")
r("gl.uniform1f(u.uHQ,g.hq&&mode===0?1:0);","gl.uniform1f(u.uHQ,g.hq&&mode===0?1+clamp(1-(ARC?ARC.clock/(ARC.mins*60):1)+(ARC&&ARC.per>1?.5:0),0,1):0);")
r("float k=max(dot(n,normalize(vec3(-.25,.9,.5))),0.),k2","float SH=uMode==0&&em<.5?shd(vW,n,1.):1.;float k=max(dot(n,normalize(vec3(-.25,.9,.5))),0.)*mix(.35,1.,SH),k2")
# hardwood: deeper color, light pools, sharper reflections near the edge of the view
r("o=vec4(t.rgb*1.04*vg+vec3(1.,.95,.85)*g*.11,.87);}","float SH=shd(vW,vec3(0,1,0),2.1),fr=pow(1.-max(v.y,0.),4.);float pool=.93+.09*sin(vW.x*.137+.9)*cos((vW.z-25.)*.12);vec3 fc=pow(t.rgb,vec3(1.10))*1.03;o=vec4(fc*vg*pool*mix(vec3(.50,.50,.56),vec3(1.),SH)+vec3(1.,.95,.86)*(g*.15+fr*.05),mix(.89,.70,fr));}")
r("float vg=1.-.34*smoothstep(28.,75.,","float vg=1.-.20*smoothstep(34.,80.,")
r("vec2 q=v-.5;c*=1.-dot(q,q)*.42;","vec2 q=v-.5;c*=1.-dot(q,q)*.24;");r("c=mix(vec3(l),c,1.04);","c=mix(vec3(l),c,1.10);")
r("el.textContent=`${pn} · SHOT ${Math.max(0,Math.ceil(A.shot))} · FOULS","el.textContent=`${pn}${lkDesk()?'':` · SHOT ${Math.max(0,Math.ceil(A.shot))}`} · FOULS")
r("vec3 z=c*li+sp+sq+rim*vec3(.8,.88,1.)*(.4+.6*max(c.r,max(c.g,c.b)));","if(sk>.5){float lu=dot(c,vec3(.33));c=mix(c,c*vec3(.97,.90,.84),smoothstep(.55,.85,lu));}vec3 z=c*li+sp+sq+rim*vec3(.8,.88,1.)*(.4+.6*max(c.r,max(c.g,c.b)));z=mix(z,1.-exp(-z*1.55),smoothstep(.55,1.1,max(z.r,max(z.g,z.b)))*.75);")
# draw order
r("gl.viewport(0,0,w,h);gl.stencilMask(255);gl.depthMask(true);gl.clearColor(","lkShadow(g,ip,DI);gl.bindFramebuffer(gl.FRAMEBUFFER,HP?g.tg.ms:null);gl.viewport(0,0,w,h);gl.stencilMask(255);gl.depthMask(true);gl.clearColor(")
# the helpers and buffers used by the shadow pass are defined just below: move the clear after them
i=s.index("lkShadow(g,ip,DI);gl.bindFramebuffer(");j=s.index("\n",i);line=s[i:j];s=s[:i]+s[j+1:];k=s.index(" if(!g.lo){ip(1);DI(nP);if(g.hp)hpDraw(g,1);}");s=s[:k]+" "+line+"\n"+s[k:]
r("ip(2);gl.uniform2f(U.uSh,.16,-.34);gl.uniform1f(U.uSA,g.hq?.26:.34);DI(g.n);if(g.hp)hpDraw(g,2,.16,-.34,g.hq?.26:.34,true);","if(!g.shOn){ip(2);gl.uniform2f(U.uSh,.16,-.34);gl.uniform1f(U.uSA,g.hq?.26:.34);DI(g.n);if(g.hp)hpDraw(g,2,.16,-.34,g.hq?.26:.34,true);}")
r("gl.uniform1f(U.uSA,.12);DI(nP);if(g.hp)hpDraw(g,2,x,y,.12);","gl.uniform1f(U.uSA,.08);DI(nP);if(g.hp)hpDraw(g,2,x,y,.08);")
# crowd
r("const fan=(x,y,z,ax,fc)=>{if(R0()>fill)return;","g.fans=[];g.spr=null;const fan=(x,y,z,ax,fc)=>{if(R0()>fill)return;g.fans.push([x,y,z,shade(Math.round((y-yb-2.1)/s.rise)*.55)]);")
r("g.crowdM=cr.length/16;for(","g.crowdM=cr.length/16;g.fansM=g.fans.length;for(")
r("ip(3);gl.bindVertexArray(g.crowd.vao);gl.drawElementsInstanced(gl.TRIANGLES,g.crowd.n,gl.UNSIGNED_SHORT,0,top?g.crowdN:g.crowdM);","if(g.spr)lkCrowdDraw(g,top);else{ip(3);gl.bindVertexArray(g.crowd.vao);gl.drawElementsInstanced(gl.TRIANGLES,g.crowd.n,gl.UNSIGNED_SHORT,0,top?g.crowdN:g.crowdM);}")
r("try{hpInit(g,A);}catch(e){console.warn(e);g.hp=null;}","try{hpInit(g,A);}catch(e){console.warn(e);g.hp=null;}if(g.hp)try{lkCrowd(g,A);}catch(e){console.warn(e);g.spr=null;gl.bindFramebuffer(gl.FRAMEBUFFER,null);}")
r(" g3Arena(g,A,qvao,ivao);if("," try{lkInit(g);}catch(e){console.warn(e);g.lk={};}g3Arena(g,A,qvao,ivao);if(")
# broadcast camera is the default on a computer
r('["Sideline",20,60]','["Broadcast",21,50]');r('localStorage.getItem("hdCam2")','localStorage.getItem("hdCam3")');s=s.replace('localStorage.setItem("hdCam2"','localStorage.setItem("hdCam3"')
r("UI.arcCam=v===null?0:","UI.arcCam=v===null?(lkDesk()?2:0):")
r("arcTipSetup();arcBind();arcLabels();","arcTipSetup();arcBind();arcLabels();lkScreen(ARC);")
r(".arc-bar{display:flex;gap:8px;",""".tv .arc-top{position:absolute;left:50%;bottom:18px;transform:translateX(-50%);z-index:4;padding:0;background:none;border:0;pointer-events:none;filter:drop-shadow(0 6px 14px rgba(0,0,0,.55))}.tv .arc-sc{height:46px;border-radius:3px;background:#0d1420;border:1px solid rgba(255,255,255,.16)}.tv .arc-sc b{background:#0d1420;color:#fff;font-size:33px;min-width:58px}.tv .arc-tm{min-width:104px;font-size:23px;position:relative;padding:0 16px 9px}.tv .arc-tm::after{content:attr(data-r);position:absolute;left:0;right:0;bottom:3px;text-align:center;font:600 12px "Saira Condensed","Arial Narrow",sans-serif;letter-spacing:.04em;opacity:.85}.tv .arc-clk{min-width:92px;font-size:29px;background:#f3f5f8;color:#0c1220}.arc-shot{display:none}.tv .arc-shot{display:flex;font-style:normal;min-width:46px;font-size:24px;background:#2a3344;color:#ffd675;font-variant-numeric:tabular-nums}.tv .arc-shot.low{background:#c62828;color:#fff}.tv .arc-sub{font-size:13px;margin-top:0;background:rgba(8,12,20,.82);padding:2px 12px 3px;color:#d3dbea}.tv .arc-vig{display:none}.tv .arc-call{bottom:92px;font-size:16px}.tv .arc-bar{position:absolute;left:0;right:0;top:0;bottom:auto;z-index:5;background:linear-gradient(rgba(5,8,14,.86),rgba(5,8,14,0));border:0;padding:12px 14px 26px;opacity:0;pointer-events:none;transition:opacity .25s}.tv.awake .arc-bar,.tv .arc-bar:focus-within{opacity:1;pointer-events:auto}.tv:not(.awake) .arc-wrap{cursor:none}
.arc-bar{display:flex;gap:8px;""")
r("Math.min(g.chh-30,u[1]+42)","Math.min(g.chh-(lkDesk()?122:30),u[1]+42)")
r("clamp(b[2],15,35)*.22+22.5;","clamp(b[2],13,41)*.27+(lkDesk()?24.6:21.2);")
# keep on-canvas prompts clear of the score bug
r("pill(`POINT AND PRESS ${GP.use?gpName(\"x\"):\"PASS\"}`,g.cw/2,g.chh-34","pill(`POINT AND PRESS ${GP.use?gpName(\"x\"):\"PASS\"}`,g.cw/2,g.chh-(lkDesk()?132:34)")
r("pill(g.cw/2,g.chh-34,`PRESS","pill(g.cw/2,g.chh-(lkDesk()?124:34),`PRESS")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok look")
