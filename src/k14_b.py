# ---------- the mirror
r("if(uMode==1)z*=exp(-abs(vW.y)*.16);o=vec4(z,1);\n}`;" if s.count("if(uMode==1)z*=exp(-abs(vW.y)*.16);o=vec4(z,1);\n}`;") else "if(uMode==1)z*=exp(-abs(vW.y)*.16);o=vec4(z,1);}`;","if(uMode==1){float hh=abs(vW.y);o=vec4(z*exp(-hh*.07),exp(-hh*.20));return;}o=vec4(z,1);}`;",s.count("if(uMode==1)z*=exp(-abs(vW.y)*.16);o=vec4(z,1);}`;"))
r("if(uMode==1)z*=exp(-abs(vW.y)*.16);\nif(uMode==3)","if(uMode==1){float hh=abs(vW.y);o=vec4(z*exp(-hh*.07),exp(-hh*.20));return;}\nif(uMode==3)")
i=s.index("else if(uK==1){vec4 t=texture(uTex,vU);vec3 v=normalize(uEye-vW);/* rows of arena");j=s.index("else if(uK==2){",i)
s=s[:i]+open("k14_floor.glsl").read().strip()+"\n"+s[j:]
r("else if(uK==2){vec3 t=texture","else if(uK==8){vec3 t=texture(uTex,vec2(vU.x+uT*.02,vU.y)).rgb;o=vec4(t*.75,exp(-max(vW.y,0.)*.20));}\nelse if(uK==2){vec3 t=texture")
r("uniform int uK;uniform sampler2D uTex;uniform float uT,uCl;uniform vec3 uEye,uH1,uH2;out vec4 o;","uniform int uK;uniform sampler2D uTex,uRf;uniform mediump sampler3D uN3;uniform mat4 uKM;uniform vec4 uRs;uniform float uT,uCl,uAm;uniform vec3 uEye,uH1,uH2;out vec4 o;")
r('"uSh","uSA","uCl","uH1","uH2"].forEach(n=>u[n]=gl.getUniformLocation(p,n));return {p,u};};\n A.vn=','"uSh","uSA","uCl","uH1","uH2","uRf","uRs","uAm","uN3","uKM"].forEach(n=>u[n]=gl.getUniformLocation(p,n));return {p,u};};\n A.vn=')
r("lkShadow(g,ip,DI);gl.bindFramebuffer(","lkShadow(g,ip,DI);kMirror(g,w,h,ip,qp,DQ);gl.bindFramebuffer(")
r("if(!g.lo&&!(g.lap&&lkC()&&!A.show)){ip(1);","if(0){ip(1);")
r("qp(1,g.floor);DQ(g.fq);","qp(1,g.floor);kFloorU(g,w,h,V);DQ(g.fq);")
# ---------- the stands fall away into the dark
DK="float kdk(vec3 p){vec2 e=max(max(vec2(-13.,-9.)-p.xz,p.xz-vec2(107.,59.)),0.);return .36+.64*exp(-(length(e)+max(p.y-5.,0.)*.55)*.034);}"
r("void main(){if(uK==0){o=vec4(vC.rgb,1);",DK+"void main(){if(uK==0){o=vec4(vC.rgb*mix(1.,kdk(vW),uAm),1);")
r("o.rgb=mix(c,av,fa)*vC.r;}","o.rgb=mix(c,av,fa)*vC.r*mix(1.,kdk(vW),uAm);}")
r("gl.uniform1i(V.uTex,0);if(t)gl.bindTexture(gl.TEXTURE_2D,t);}","gl.uniform1i(V.uTex,0);gl.uniform1i(V.uN3,10);gl.uniform1i(V.uRf,11);gl.uniform1f(V.uAm,A9show()?0:1);if(t)gl.bindTexture(gl.TEXTURE_2D,t);}")
i=s.index("const FNV=`");j=s.index("}`;",i);P=s[i:j]
assert P.count("void main(){")==1 and P.count("vL=aK.z;")==1
P=P.replace("void main(){",DK+"void main(){").replace("vL=aK.z;","vL=aK.z*mix(1.,kdk(P),uAm);").replace("uniform float uT,uEx,uCl;","uniform float uT,uEx,uCl,uAm;")
s=s[:i]+P+s[j:]
r("o=vec4(c*uDim*mix(vL,max(vL,.70),uCl),1);}`;","float l9=dot(c,vec3(.3,.59,.11));c=mix(vec3(l9),c,.86);o=vec4(c*uDim*mix(vL,vL*.82+.10,uCl),1);}`;")
r('const u={};["uVP","uEye","uT","uEx","uTex","uDim","uCl","uCr","uF"]','const u={};["uVP","uEye","uT","uEx","uTex","uDim","uCl","uCr","uF","uAm"]')
r("gl.uniform1f(s.u.uCl,lkC()&&!A9show()?1:0);","gl.uniform1f(s.u.uCl,lkC()&&!A9show()?1:0);gl.uniform1f(s.u.uAm,A9show()?0:1);")

# ---------- cloth: deeper folds, and a knit you can see up close
i=s.index("const HP_FS=`");j=s.index("}`;",i);P=s[i:j]
def q(a,b):
    global P
    assert P.count(a)==1,(P.count(a),a[:90]);P=P.replace(a,b)
q("vec2 e=(t.rg*2.-1.)*(pt==2?mix(.92,.46,w):mix(1.,.72,w));","vec2 e=(t.rg*2.-1.)*(pt==2?mix(1.45,.80,w):mix(1.5,1.1,w));")
q("vec3 q9=cloth(pt,R,vC,nr);ao=mix(1.,q9.b,.92);","vec3 q9=cloth(pt,R,vC,nr);ao=q9.b*mix(1.,q9.b,.55);{float px=max(length(dFdx(R)),length(dFdy(R))),kv=sst(.020,.007,px);if(kv>.01){vec2 k9=vec2(atan(R.x,R.z-.3)*(pt==2?34.:26.),R.y*17.);k9.x+=.5*mod(floor(k9.y),2.);float h9=sst(.34,.16,length(fract(k9)-.5));cv*=1.-.22*h9*kv;}}")
s=s[:i]+P+s[j:]

# ---------- hair that lies down at the sides and has an uneven edge, collars that aren't torn
i=s.index("const HP_VS=`");j=s.index("}`;",i);P=s[i:j]
q("if(pt==1&&k6.x>.5){float st=k6.x,up=","if(pt==1&&k6.x>.5){float s9=k6.x,sd9=smoothstep(20.55,19.45,p0.y),kk=s9<2.5?.060+.030*sd9:s9>10.5&&s9<12.5?.020+.075*sd9:s9>9.5&&s9<10.5||s9>12.5&&s9<14.5?.055*sd9:s9<4.5?.030*sd9:0.;p-=(p0-vec3(0.,19.75,.28))*vec3(kk,kk*.55,kk);}\nif(pt==1&&k6.x>.5){float st=k6.x,up=")
s=s[:i]+P+s[j:]
i=s.index("const HP_FS=`");j=s.index("}`;",i);P=s[i:j]
q("else if(pt==1){float st=k6.x;vec3 H=k3.rgb;float th=atan(R.x,R.z-.35),fd=k6.w;","else if(pt==1){float st=k6.x;vec3 H=k3.rgb;float th=atan(R.x,R.z-.35),fd=k6.w;if(st>.5&&uHQ>.5&&vU.x<.55&&R.y<20.45&&vU.x<.05+.50*n3(vec3(th*19.,R.y*(R.z>.8?5.:13.),R.z*9.)))discard;")
q("else if(pt==2||pt==3){float F=0.,cv=1.;","else if(pt==2||pt==3){if(pt==2&&vU.x<.07&&fl<.5&&R.y>13.)discard;float F=0.,cv=1.;")
s=s[:i]+P+s[j:]

# ---------- everything built out of round shapes (ball, rims, padding, chairs, benches) gets the same lamps
i=s.index("const G3_FS=`");j=s.index("}`;",i);P=s[i:j]
a="float SH=uMode==0&&em<.5?shd(vW,n,1.):1.;float k=";b="if(uMode==1){float hh=abs(vW.y);";assert P.count(a)==1 and P.count(b)==1
P=P[:P.index(a)]+"""float SH=uMode==0&&em<.5?shd(vW,n,1.):1.;const mat4x3 LM=mat4x3(vec3(-.34,.84,.42),vec3(.62,.60,.50),vec3(-.58,.56,-.59),vec3(.66,.50,-.56));bool bl=vM>138.&&vM<142.;float nv=max(dot(n,v),0.),h=n.y*.5+.5,f5=pow(1.-nv,5.);
if(bl){/* a leather ball: pebbles you can catch the light on */float pb=vn(vJ.xy*46.+vJ.z*23.);n=normalize(n+(vec3(pb,vn(vJ.yz*46.+vJ.x*19.),vn(vJ.zx*46.+vJ.y*29.))-.5)*.28);gl=.5;}
vec4 d4=n*LM,lv=v*LM,nl=max(d4,0.)*vec4(mix(.12,1.,SH),mix(.75,1.,SH),1.,1.),nh=clamp((d4+nv)/sqrt(2.+2.*clamp(lv,-.96,1.)),0.,1.);vec3 a9=c*c;float pw=gl>.25?36.:16.;vec4 s1=pow(nh,vec4(pw))*(pw+8.)*.04;const vec3 W1=vec3(1.00,.955,.88)*2.05;const vec4 W2=vec4(0.,.34,.34,.30);
vec3 li=W1*nl.x+vec3(.96,.97,1.)*dot(W2,nl)+mix(vec3(.24,.19,.14),vec3(.105,.115,.14),h);vec3 z=a9*li*.60+(W1*s1.x*nl.x+vec3(dot(W2,s1*nl)*1.5))*(.035+.5*f5)*gl*2.2+vec3(.5,.55,.62)*f5*.10*h;if(wr>.5)z+=a9*.05;
z=z*(2.51*z+.03)/(z*(2.43*z+.59)+.14);z=mix(sqrt(clamp(z,0.,1.)),c,em);
"""+P[P.index(b):]
s=s[:i]+P+s[j:]
# ---------- the picture: a little warmer where it's bright, a little cooler where it's dark, and lamps that bloom
r("c+=max(b-.66,0.)*.8;\nc=max(c,0.);","c+=max(b-.60,0.)*.85;{float l0=dot(c,vec3(.3,.59,.11));c*=mix(vec3(.95,.985,1.045),vec3(1.005,1.,.985),smoothstep(.06,.62,l0));}\nc=max(c,0.);",2)

r("c=mix(vec3(l),c,1.10);c=mix(c,c*c*(3.-2.*c),.30);","c=mix(vec3(l),c,1.0);c=mix(c,c*c*(3.-2.*c),.30);",2)

# ---------- cheerleaders and the mascot read their noise from the same block
i=s.index("const CS_FS=`");j=s.index("}`;",i);P=s[i:j]
a="float n3(vec3 p){vec3 i=floor(p),f=fract(p);";assert P.count(a)==1
k=P.index(a);e=P.index("f.y),f.z);}",k)+len("f.y),f.z);}")
P=P[:k]+"uniform mediump sampler3D uN3;float n3(vec3 p){vec3 i=floor(p),f=p-i;return texture(uN3,(i+f*f*(3.-2.*f)+.5)*.03125).r;}"+P[e:]
s=s[:i]+P+s[j:]
r('"uSA","uC","uJer","uK2"].forEach(n=>u[n]=gl.getUniformLocation(p,n));return g.cs=','"uSA","uC","uJer","uK2","uN3"].forEach(n=>u[n]=gl.getUniformLocation(p,n));gl.useProgram(p);gl.uniform1i(u.uN3,10);gl.uniform1i(u.uJer,0);if(!g.n3t)g.n3t=kNoise(gl);return g.cs=')

# ---------- men too small on the screen to see pores on don't get pores
i=s.index("const HP_FS=`");j=s.index("}`;",i);P=s[i:j]
q("uniform vec3 uGl;","uniform vec3 uGl;uniform float uFar;")
q("if(uHQ>.5&&hd<.4){float lu=dot(S,vec3(.33)),","if(uHQ>.5&&uFar>.5)c*=(1.-.20*clamp(-cav*1.5,0.,1.))*(1.+clamp(cav,0.,1.)*.10);else if(uHQ>.5&&hd<.4){float lu=dot(S,vec3(.33)),")
q("if(uHQ>.5&&bm!=0.){vec3 dx=","if(uHQ>.5&&uFar<.5&&bm!=0.){vec3 dx=")
q("if(sk>.5&&swt>.25&&uHQ>.5&&uMode==0){","if(sk>.5&&swt>.25&&uHQ>.5&&uFar<.5&&uMode==0){")
s=s[:i]+P+s[j:]
r('"uN3","uGl"].forEach','"uN3","uGl","uFar"].forEach')
r("one(m3,HPL.b.length,o2+n2);}","if(m3.length){gl.uniform1f(u.uFar,1);one(m3,HPL.b.length,o2+n2);gl.uniform1f(u.uFar,0);}}")

# ---------- a switch for the floor in the pause menu
r('{t:"Player response",v:RSP[rspLvl()].n,','{t:"Floor shine",v:kmWant()?"On":"Off",s:kmWant()?"The players and boards show in the floor":"A flatter floor. A little faster on an older computer",lr:()=>{UI.km9=!kmWant();lsSet("hdShine",UI.km9?"1":"0");}},{t:"Player response",v:RSP[rspLvl()].n,')

r("clamp(g.dimv*1.05+.10+g.ex*.18,.45,1.15)","clamp(g.dimv*1.05+.10+g.ex*.18,.45,1.15)*1.16")

r("if(uMode==3)z=c*li*uDim*","if(uMode==3)z=c*li*.50*uDim*")
