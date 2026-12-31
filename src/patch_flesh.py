# v141: new bodies, sewn and draped uniforms, better faces and light
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r('s.src="players2.js"','s.src="players3.js"')
r("function hpInit(g,A){",open("/home/claude/fo/flesh.js").read()+"function hpInit(g,A){")
r("mesh:pcSculpt(M,b64(D.mesh))","mesh:D.v3?b64(D.mesh):pcSculpt(M,b64(D.mesh))")
r('"uHQ","uJg"].forEach(','"uHQ","uJg","uCl","uCS"].forEach(')
r("h.ink=g.tex(lkInk());","h.ink=g.tex(lkInk());h.cl9=flTex(g);")
r("if(h.sho)T(8,h.sho,u.uSho);","if(h.sho)T(8,h.sho,u.uSho);T(9,h.cl9,u.uCl);gl.uniform1f(u.uCS,window.HPA.cs||0);")
r("for(let i=0;i<k;i++){o[i*S+12]=u[lt+i];o[i*S+13]=u[lt+k+i];}","for(let i=0;i<k;i++){o[i*S+12]=u[lt+i];o[i*S+13]=u[lt+k+i];}flLit(o,S);")
# ---- shape: the cloth sits where it settled, and moves to where it sat bent over as he bends
r("uniform float uDs;out vec3 vN,vW,vR,vRN;out vec4 vU;flat out ivec2 vP;","uniform float uDs,uCS;out vec3 vN,vW,vR,vRN,vX,vY;out vec4 vU;out float vC;flat out ivec2 vP;")
r("p+=aD*uDs*k4.w+aE*uDs*k5.x;vL=fL;","bool nc=(pt==2||pt==3)&&k2.w<.5&&uCS>0.&&texelFetch(uK,ivec2(0,r),0).w>-1.5;vC=0.;if(nc){vec3 hy=normalize(vec3(texelFetch(uB,ivec2(0,r),0).y,texelFetch(uB,ivec2(1,r),0).y,texelFetch(uB,ivec2(2,r),0).y)),hz=normalize(vec3(texelFetch(uB,ivec2(0,r),0).z,texelFetch(uB,ivec2(1,r),0).z,texelFetch(uB,ivec2(2,r),0).z));int tb=p0.x>0.?6:21;vec3 ty=normalize(vec3(texelFetch(uB,ivec2(tb,r),0).y,texelFetch(uB,ivec2(tb+1,r),0).y,texelFetch(uB,ivec2(tb+2,r),0).y));float tf=atan(-dot(ty,hz),dot(ty,hy));if(pt==3)vC=smoothstep(.12,1.20,tf);else{vec3 sy=normalize(vec3(texelFetch(uB,ivec2(39,r),0).y,texelFetch(uB,ivec2(40,r),0).y,texelFetch(uB,ivec2(41,r),0).y));vC=clamp(atan(dot(sy,hz),dot(sy,hy))*1.35+.22*smoothstep(.2,1.1,tf),0.,1.);}p+=aD*uCS+aE*uCS*vC;}else if(pt!=2&&pt!=3)p+=aD*uDs*k4.w+aE*uDs*k5.x;if(pt==0&&uCS>0.){float c9=texelFetch(uK,ivec2(0,r),0).w,w9=c9<-1.5||k2.w>2.5&&k2.w<3.5?1.:k2.w>.5?.7:0.;if(w9>0.){int v9=int(floor(aU.w*32767.+.5))+16384;p+=vec3(float(v9&31)-16.,float((v9>>5)&31)-16.,float((v9>>10)&31)-16.)*.018*w9;}}vL=fL;")
r("if(pt==2&&!co){float y=p0.y,t=","if(pt==2&&!co&&!nc){float y=p0.y,t=")
r("if((pt==2||pt==3)&&p0.z<0.)p.z-=","if((pt==2||pt==3)&&!nc&&p0.z<0.)p.z-=")
r("if(pt==2&&!co)p-=n*.24*","if(pt==2&&!co&&!nc)p-=n*.24*")
r("if(pt==3)p+=n*.03*smoothstep(11.3,11.8,p0.y);","if(pt==3&&!nc)p+=n*.03*smoothstep(11.3,11.8,p0.y);")
r("if(pt==3&&!pnt){float t=","if(nc&&pt==3){float t=clamp((12.0-p0.y)/5.2,0.,1.),sg=p0.x<0.?-1.:1.;vec2 d=vec2(p0.x-sg*1.42,p0.z-.30);hem=t*t*mix(.35,1.,smoothstep(-.75,.35,d.x*sg/max(length(d),.01)));}if(pt==3&&!pnt&&!nc){float t=")
r("vec3 q=vec3(0),m=vec3(0);for(int i=0;i<4;i++){","vec3 q=vec3(0),m=vec3(0),mx=vec3(0),my=vec3(0);for(int i=0;i<4;i++){")
r("m+=w*vec3(dot(a.xyz,n),dot(c.xyz,n),dot(d.xyz,n));}\nvN=normalize(m);","m+=w*vec3(dot(a.xyz,n),dot(c.xyz,n),dot(d.xyz,n));mx+=w*vec3(a.x,c.x,d.x);my+=w*vec3(a.y,c.y,d.y);}\nvN=normalize(m);vX=normalize(mx);vY=normalize(my);")
r("*(hem*1.35);vW=q;if(uMode==1){q.y=-q.y;vN.y=-vN.y;}","*(hem*1.35);vW=q;if(uMode==1){q.y=-q.y;vN.y=-vN.y;vX.y=-vX.y;vY.y=-vY.y;}")
# ---- shade
r("in vec3 vN,vW,vR,vRN;in vec4 vU;flat in ivec2 vP;","in vec3 vN,vW,vR,vRN,vX,vY;in vec4 vU;in float vC;flat in ivec2 vP;")
r("uniform sampler2D uSkin,uJer,uInk,uSho;","uniform sampler2D uSkin,uJer,uInk,uSho,uCl;uniform float uCS;")
r("float sst(float a,float b,float v){","""vec3 cloth(int pt,vec3 R,float w,out vec3 nr){float a,y0,y1,x0,wd;if(pt==3){float sg=R.x<0.?-1.:1.;a=atan(R.x-sg*1.30,R.z-.32);x0=sg>0.?6.:262.;wd=244.;y0=12.35;y1=6.9;}else{a=atan(R.x,R.z-.35);x0=518.;wd=500.;y0=18.05;y1=11.25;}
 vec2 q=vec2((x0+(a/6.28318+.5)*wd)/1024.,(6.+clamp((y0-R.y)/(y0-y1),0.,1.)*244.)/512.);float ld=clamp(log2(max((length(dFdx(R))+length(dFdy(R)))*20.,.01)),0.,3.);vec3 t=textureLod(uCl,q,ld).rgb;if(w>.01)t=mix(t,textureLod(uCl,q+vec2(0.,.5),ld).rgb,w);
 vec2 e=t.rg*2.-1.;float nz=sqrt(max(0.02,1.-dot(e,e)));vec3 rr=vec3(sin(a),0.,cos(a)),tt=vec3(cos(a),0.,-sin(a));nr=normalize(tt*e.x+vec3(0.,1.,0.)*e.y+rr*nz);return t;}
float sst(float a,float b,float v){""")
r("float fl=k2.w,gl=.12,bm=0.,sk=0.;vec3 R=vR;","float fl=k2.w,gl=.12,bm=0.,sk=0.;vec3 R=vR,nr=vec3(0.);bool nc=(pt==2||pt==3)&&fl<.5&&uCS>0.&&k0.w>-1.5;")
r("else if(pt==2||pt==3){float F=0.,cv=1.;gl=.07;if(uHQ>.5){","else if(pt==2||pt==3){float F=0.,cv=1.;gl=.07;if(nc){vec3 q9=cloth(pt,R,vC,nr);ao=mix(1.,q9.b,.92);}else if(uHQ>.5){")
r(" if(uHQ>.5)c*=.94+.06*step(.5,fract(R.y*7.)*fract((R.x+R.z)*7.)*2.5);}"," if(uHQ>.5&&!nc)c*=.94+.06*step(.5,fract(R.y*7.)*fract((R.x+R.z)*7.)*2.5);}")
r("vec3 n=normalize(vN);if(!gl_FrontFacing","vec3 n=normalize(nc?vX*nr.x+vY*nr.y+(uMode==1?-1.:1.)*cross(vX,vY)*nr.z:vN);if(!gl_FrontFacing")
# ---- the head: smaller against the body, brows lower and heavier, lips and skin less waxy
r("hd=clamp(Math.pow(78/ht,.72),.92,1.08)","hd=clamp(Math.pow(78/ht,.72),.92,1.08)*.935")
r("y9=19.815+.040*sst(.12,.42,ax)-.070*sst(.46,.70,ax),hw=mix(.041,.015,sst(.36,.68,ax))*(1.+vb*1.2)","y9=19.785+.026*sst(.12,.42,ax)-.055*sst(.46,.70,ax),hw=mix(.047,.018,sst(.40,.70,ax))*(1.+vb*1.1)")
r("c=t*S;gl=.26;sk=1.;","c=t*S;gl=.17;sk=1.;")
r("c=mix(c,S*mix(vec3(.90,.70,.68),vec3(.90,.67,.63),lt),lp*.80);gl=mix(gl,.36,lp);","c=mix(c,S*mix(vec3(.88,.66,.64),vec3(.84,.60,.57),lt),lp*.85);gl=mix(gl,.22,lp);")
r("c=mix(c,k21.rgb,sst(.62,.58,vU.y));bm=F;c*=cv;}\n else{","c=mix(c,k21.rgb,sst(.42,.38,vU.y));bm=F;c*=cv;}\n else{")
r("c*vec3(.965,.925,.885),smoothstep(.35,.85,lu)","c*vec3(.985,.915,.845),smoothstep(.35,.85,lu)")
# ---- light: a key from the side so folds and muscle read, and color that does not glow
r("float d1=dot(n,l1),k=max(mix(d1,d1*.72+.28,sk*.7),0.)","if(nc||sk>.5&&uCS>0.)l1=normalize(vec3(-.50,.78,.46));float d1=dot(n,l1),k=max(mix(d1,d1*.72+.28,sk*.55),0.)")
r("vec3 z=c*li+sp+sq+ev*vec3(1.,.97,.92)+rim;","vec3 z=c*li+sp+sq+ev*vec3(1.,.97,.92)+rim;{float L9=dot(z,vec3(.30,.59,.11));z=mix(vec3(L9),z,sk>.5?.95:pt==5?.86:.90)*(sk>.5?vec3(1.045,.985,.925):vec3(1.01,.985,.95));z=z/(1.+max(vec3(0.),z-.50)*(sk>.5?.72:.45));}")
# the inside of the mouth was also being painted on the back of the neck
r("dp=sst(1.48,1.36,R.z)*sst(.42,.34,ax)","dp=sst(1.48,1.36,R.z)*step(.75,R.z)*sst(.42,.34,ax)")
r("ofMark(c,ofBrand(K.t),512+292,770,30,v)","ofMark(c,ofBrand(K.t),512+292,690,30,v)")
# the front and back of the print meet at the side: pick the sharpness by hand there, or a thin line shows
r("c=texture(uJer,vec2((cr.x+(q.x+bk)*.5)*uJg.x,(cr.y+1.-q.y)*uJg.y)).rgb;}else c=B;","c=textureGrad(uJer,vec2((cr.x+(q.x+bk)*.5)*uJg.x,(cr.y+1.-q.y)*uJg.y),vec2(dFdx(R.x)*.0595*uJg.x,dFdx(R.y)*.135*uJg.y),vec2(dFdy(R.x)*.0595*uJg.x,dFdy(R.y)*.135*uJg.y)).rgb;}else c=B;")
r("c=texture(uJer,vec2((k17.y+(q.x+bk)*.5)*uJg.x,(5.+1.-q.y)*uJg.y)).rgb;","c=textureGrad(uJer,vec2((k17.y+(q.x+bk)*.5)*uJg.x,(5.+1.-q.y)*uJg.y),vec2(dFdx(R.x)*.0735*uJg.x,dFdx(R.y)*.167*uJg.y),vec2(dFdy(R.x)*.0735*uJg.x,dFdy(R.y)*.167*uJg.y)).rgb;")
# the stands sit a step darker so the ten men on the floor are what you see
r("clamp(g.dimv*.42+.74+g.ex*.10,.98,1.20)","clamp(g.dimv*.42+.74+g.ex*.10,.98,1.20)*.80")
r("c=mix(c,vec3(dot(c,vec3(.3,.59,.11))),uCl*-.10)","c=mix(c,vec3(dot(c,vec3(.3,.59,.11))),uCl*.0)")
# long pants: no shorts above them, so no shade from shorts
r("vec3 n=normalize(nc?","if(pt==0&&fl>.5&&R.y<12.&&R.y>.5&&(fl<1.5||fl>2.5))ao=1.;vec3 n=normalize(nc?")
open(P,"w").write(s);print("flesh ok")
