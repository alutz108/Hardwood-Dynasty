# Clean look: quiet crowd, even floor, one small box in the corner, nothing over the players
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function hudC(){","""function lkC(){if(UI.look9===undefined)UI.look9=lsGet("hdLook")==="tv"?"tv":"clean";return UI.look9==="clean";}
function lkCls(){const e=document.getElementById("arcade");if(e)e.classList.toggle("lkc",lkC());}
function hudC(){""")
r('{t:"Speed readout",','{t:"Look",v:lkC()?"Clean":"Broadcast",s:lkC()?"Quiet crowd, small score box, clear floor":"Bright crowd, signs and the full TV scoreboard",off:!G,lr:()=>{UI.look9=lkC()?"tv":"clean";lsSet("hdLook",UI.look9);lkCls();tvBuild();}},{t:"Speed readout",')
# score box
r('const TVN={hw:','const TVN={cl:{n:"",s:"",f:"Clean box",ac:"#ffffff",ink:"#10141c",d:"A small score box in the corner and nothing else."},hw:')
r('if(!A)return "hw";if(!A.tv9)','if(!A)return "hw";if(lkC())return "cl";if(!A.tv9)')
r('return k==="cs"||k==="rw"?56:','return k==="cs"||k==="rw"||k==="cl"?56:')
r('el.className="tvb tv-"+k;','el.className="tvb tv-"+k;lkCls();')
css='''.tv .tv-cl{right:max(22px,2.4vw);bottom:max(20px,3.6vh);flex-direction:column;align-items:stretch;width:13.4em;filter:drop-shadow(0 .2em .5em rgba(0,0,0,.45))}
.tv-cl .v-net,.tv-cl .v-lg,.tv-cl .v-l2,.tv-cl .v-cr,.tv-cl .v-x{display:none!important}
.tv-cl .v-row{flex-direction:column;align-items:stretch;border-radius:.3em;overflow:hidden}
.tv-cl .v-t{order:1;height:2.05em;background:linear-gradient(90deg,var(--c) 58%,color-mix(in srgb,var(--c) 72%,#000));color:var(--k);padding-left:.7em;position:relative;border-bottom:2px solid rgba(8,12,20,.9)}
.tv-cl .v-t:last-child{order:2}
.tv-cl .v-w{flex:1}.tv-cl .v-ab{font-size:1.55em}.tv-cl .v-rk{font-size:.85em}
.tv-cl .v-sc{align-self:stretch;display:flex;align-items:center;justify-content:center;min-width:2em;font-size:1.65em;background:#f4f5f7;color:#10141c}
.tv-cl .v-ps{border-width:.36em 0 .36em .46em;border-left-color:currentColor;margin-right:.5em}
.tv-cl .v-bn{position:absolute;right:4.9em;top:50%;transform:translateY(-50%);font-size:.66em;opacity:.95}
.tv-cl .v-m{order:3;background:rgba(10,14,22,.94);height:1.9em;padding:0 .7em;justify-content:space-between}
.tv-cl .v-ck{font-size:1.4em}.tv-cl .v-sh{font-size:1.2em;color:#ffd45a;text-align:right;min-width:1.2em}.tv-cl .v-pe{opacity:.8}
.tv.lkc .arc-call{left:max(22px,2.4vw);right:auto;bottom:max(20px,3.6vh);max-width:44vw;text-align:left;font-size:14px;font-weight:600;opacity:.92}
'''
i=s.index('.v-tb{display:none}');s=s[:i]+css+s[i:]
# crowd: darker, softer color, and only a few signs
r('uniform float uDim;out vec4 o;void main(){vec4 t=texture(uTex,vU);if(t.a<.45)discard;o=vec4(t.rgb/max(t.a,.5)*uDim*vL,1);}','uniform float uDim,uCl;out vec4 o;void main(){vec4 t=texture(uTex,vU);if(t.a<.45)discard;vec3 c=t.rgb/max(t.a,.5);c=mix(c,vec3(dot(c,vec3(.3,.59,.11))),uCl*.34);o=vec4(c*uDim*vL*(1.-.30*uCl),1);}')
r("uniform mat4 uVP;uniform vec3 uEye;uniform float uT,uEx;uniform vec4 uCr;uniform vec4 uF[5];","uniform mat4 uVP;uniform vec3 uEye;uniform float uT,uEx,uCl;uniform vec4 uCr;uniform vec4 uF[5];")
r("if(prop){float k=aK.x-72.;c=288.","if(prop){float k=aK.x-72.;if(uCl>.5&&k<15.5&&fract(ph*61.3)>.16)sc=0.;c=288.")
r('"uTex","uDim","uCr","uF"]','"uTex","uDim","uCl","uCr","uF"]')
r("gl.uniform1f(s.u.uDim,","gl.uniform1f(s.u.uCl,lkC()&&!A9show()?1:0);gl.uniform1f(s.u.uDim,")
r("function lkCrowdDraw(g,top){","const A9show=()=>!!(ARC&&(ARC.show||ARC.cc&&ARC.cc.t>0));\nfunction lkCrowdDraw(g,top){")
# an even floor
r("c.fillStyle=`hsl(${hu+b*5},${sa+b*9}%,${li-4+b*8.5}%)`;c.fillRect(xx,yy,l,ph+.6);c.fillStyle=`rgba(80,42,10,${.05+rn()*.07})`;c.fillRect(xx,yy+ph*(.2+rn()*.5),l,.8);c.fillStyle=\"rgba(50,26,6,.22)\";","c.fillStyle=lkC()?`hsl(${hu+2+b*2},${sa+b*3}%,${li+1.5+b*3.2}%)`:`hsl(${hu+b*5},${sa+b*9}%,${li-4+b*8.5}%)`;c.fillRect(xx,yy,l,ph+.6);c.fillStyle=`rgba(80,42,10,${(.05+rn()*.07)*(lkC()?.5:1)})`;c.fillRect(xx,yy+ph*(.2+rn()*.5),l,.8);c.fillStyle=lkC()?\"rgba(50,26,6,.04)\":\"rgba(50,26,6,.22)\";")
# one soft ring and a plain label
r("if(me)flat(me.rx,me.ry,1.9+Math.sin(g.t*5)*.08,[1,.74,.1,1]);if(me&&A.off===1","if(me)lkC()?flat(me.rx,me.ry,1.75,[1,1,1,.62]):flat(me.rx,me.ry,1.9+Math.sin(g.t*5)*.08,[1,.74,.1,1]);if(me&&!lkC()&&A.off===1")
r("if(fo){const u=g3Pt([me.rx,0,me.ry]);pill(","if(fo&&lkC()){const u=g3Pt([me.rx,0,me.ry]),y=Math.min(g.chh-16,u[1]+34),q=['PG','SG','SF','PF','C'][me.i]+'  '+t;c.font=g3Font(800,14);c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=3.5;c.strokeStyle='rgba(8,12,20,.8)';c.strokeText(q,p[0],y);c.fillStyle=arcHL(me)>1?'#ffb36b':'#fff';c.fillText(q,p[0],y);}else if(fo){const u=g3Pt([me.rx,0,me.ry]);pill(")
# no mirror images of the players on a small chip
r("if(!g.lo){ip(1);","if(!g.lo&&!(g.lap&&lkC()&&!A.show&&!g.rp)){ip(1);")
r('"uK","uSh","uSA"].forEach','"uK","uSh","uSA","uCl"].forEach')
r("qp(2,g.led);DQ(g.lq);","qp(2,g.led);gl.uniform1f(V.uCl,lkC()&&!A9show()?1:0);DQ(g.lq);")
r("uniform int uK;uniform sampler2D uTex;uniform float uT;uniform vec3 uEye;out vec4 o;","uniform int uK;uniform sampler2D uTex;uniform float uT,uCl;uniform vec3 uEye;out vec4 o;")
r("float d=.72+.14*step(.3,fract(vU.y*18.));o=vec4(t*d,1);","float d=.72+.14*step(.3,fract(vU.y*18.));t=mix(t,mix(vec3(dot(t,vec3(.3,.59,.11))),t,.75)*.55,uCl);o=vec4(t*d,1);")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok look")
