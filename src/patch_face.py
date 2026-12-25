import re,json
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]); s=s.replace(a,b)
F=json.load(open("faces.json"))
i=s.index("function hpUpload(g){");s=s[:i]+"const FCD="+json.dumps(F,separators=(",",":"))+";\n"+open("faces.js").read()+s[i:]
# two more settings per man: lids, mouth, effort, sweat / eyes, brows, flush
r("par:new Float32Array(HP_ROWS*24*4)","par:new Float32Array(HP_ROWS*26*4)");r("h.tk=ft(24,HP_ROWS)","h.tk=ft(26,HP_ROWS)");r("0,0,0,24,HP_ROWS","0,0,0,26,HP_ROWS",2)
r("i=r*96;d.fill(0,i,i+96);","i=r*104;d.fill(0,i,i+104);");r("r*96+88+s*4","r*104+88+s*4")
r("const gl=g.gl,h=g.hp;clTick(g);","const gl=g.gl,h=g.hp;clTick(g);try{fcTick(g);}catch(e){if(!h.fcE){h.fcE=1;console.warn(e);}}")
r('h.ib=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,h.ib)','fcBuf(g);h.ib=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,h.ib)')
S=F["s"]
# --- the moving parts
r("layout(location=8) in float aR;","layout(location=8) in float aR;layout(location=9) in vec3 f0;layout(location=10) in vec3 f1;layout(location=11) in vec3 f2;layout(location=12) in vec2 f3;layout(location=13) in vec2 fL;out vec2 vL;")
r("p+=aD*uDs*k4.w+aE*uDs*k5.x;",f"""p+=aD*uDs*k4.w+aE*uDs*k5.x;vL=fL;if(pt==0||pt==7){{vec4 a=texelFetch(uK,ivec2(24,r),0),b=texelFetch(uK,ivec2(25,r),0);p+=f0*{S[0]*1.12:.5f}*a.x+f1*{S[1]:.5f}*a.y+f2*{S[2]:.5f}*a.z+vec3(f3*{S[3]:.5f}*b.z,0.);}}""")
# --- the waistband: shorts stay under the jersey
r("if(pt==3){float t=clamp((12.0-p0.y)/5.2,0.,1.),sg=","if(pt==2)p-=n*.24*smoothstep(12.55,12.15,p0.y);if(pt==3)p+=n*.03*smoothstep(11.3,11.8,p0.y);if(pt==3){float t=clamp((12.0-p0.y)/5.2,0.,1.),sg=")
r("gl.bufferData(gl.ARRAY_BUFFER,D.mesh.subarray(0,M.nv*M.st),gl.STATIC_DRAW)","gl.bufferData(gl.ARRAY_BUFFER,fcCat(D.mesh.subarray(0,M.nv*M.st),FCD.tv),gl.STATIC_DRAW)")
r("gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,D.mesh.subarray(M.nv*M.st),gl.STATIC_DRAW)","gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,fcCat(D.mesh.subarray(M.nv*M.st),new Uint16Array(FCD.ti)),gl.STATIC_DRAW)")
r('if(mode===0){go(nr,M.i0,0);','if(mode===0){go(nr,M.i0,0);if(g.hq)go(nr,FCD.ti.length,M.i0+M.i1);')
r("A.next=()=>arcFtBegin(e,t,n,o);}","A.next=()=>arcFtBegin(e,t,n,o);if(cuStart(q))A.timer=Math.max(A.timer,o.and?2.7:2.45);}")
r("A.ftk=Math.max(0,A.ftk-dt*1.7);}g.eye=e;","A.ftk=Math.max(0,A.ftk-dt*1.7);if(A.cu){const U=cuCam(e,c);if(U){e=U.e;c.splice(0,3,...U.c);fv=U.fv;}}}g.eye=e;")
r('c.clearRect(0,0,g.cw,g.chh);if(A.show&&g.hp)','c.clearRect(0,0,g.cw,g.chh);if(A.cu&&A.cu.on&&A.state==="dead"&&!g.rp&&!(g.fade>0))return;if(A.show&&g.hp)')
r('p=mix(p,p0-n*.14,smoothstep(.34,.16,d));','p=mix(p,p0-n*.14,smoothstep(.34,.16,d));if(pt==1&&k6.x>.5)p=mix(p,p0+n*.05,.62*smoothstep(1.0,.25,d));')
# --- skin
r("flat in ivec2 vP;uniform highp sampler2D uK;uniform sampler2D uSkin,uJer,uInk;","flat in ivec2 vP;in vec2 vL;uniform highp sampler2D uK;uniform sampler2D uSkin,uJer,uInk;")
r("bool LQ=k6.x>-.5;","bool LQ=k6.x>-.5;vec4 fa_=texelFetch(uK,ivec2(24,r),0),fb_=texelFetch(uK,ivec2(25,r),0);float ao=1.,cav=0.,swt=0.;")
r("c=t*S;gl=.26;sk=1.;float ax=abs(R.x);","""c=t*S;gl=.26;sk=1.;float ax=abs(R.x);ao=mix(1.,vL.x,.80);cav=(vL.y-.502)*2.;swt=fa_.w;
if(uHQ>.5&&hd<.4){float lu=dot(S,vec3(.33)),lt=sst(.18,.62,lu),fz=sst(.55,1.1,R.z)*sst(18.1,18.5,R.y);
 /* lips, warmer cheeks, nose and ears, a cooler jaw */float lp=sst(.045,.13,t.r-t.g)*sst(18.66,18.76,R.y)*sst(19.12,19.04,R.y)*sst(1.3,1.5,R.z);c=mix(c,S*mix(vec3(.98,.66,.62),vec3(.86,.56,.53),lt)*.98,lp*.85);gl=mix(gl,.36,lp);
 float ck=exp(-(((ax-.52)*(ax-.52))*16.+((R.y-19.22)*(R.y-19.22))*18.))*fz+.9*exp(-(R.x*R.x*50.+((R.y-19.28)*(R.y-19.28))*30.))*sst(1.6,1.85,R.z)+.8*sst(.78,.92,ax)*sst(19.0,19.2,R.y)*sst(19.95,19.7,R.y)*step(18.,R.y);
 float jt=exp(-((R.y-5.45)*(R.y-5.45))*3.)*sst(.2,.6,R.z)*.7;c*=mix(vec3(1.),mix(vec3(1.10,.96,.94),vec3(1.12,.86,.83),lt),clamp(ck*(.26+.30*fb_.w)+jt*.45,0.,1.));c*=mix(vec3(1.),vec3(.95,.985,1.0),sst(18.75,18.45,R.y)*fz*.6*lt);
 /* tone that changes across the body, pores and freckles up close */float n1=n3(R*1.7),n2=n3(R*9.),n4=n3(R*46.);c*=(.93+.11*n1+.05*n2)*(.965+.07*n4);c=mix(c,c*vec3(1.0,.975,.95),n1*.3);
 /* cuts between muscles, veins of shade in the hollows */c*=mix(vec3(1.),mix(vec3(.80,.74,.70),vec3(.86,.70,.64),lt),clamp(-cav*1.5,0.,1.)*.75);c*=1.+clamp(cav,0.,1.)*.10;
 /* inside of the mouth, and teeth when he grits */float gr=sst(.18,.55,fa_.z),dp=sst(1.48,1.36,R.z)*sst(.42,.34,ax)*sst(18.25,18.40,R.y)*sst(19.14,19.04,R.y),sl=sst(1.38,1.48,R.z)*sst(.36,.30,ax)*sst(18.72,18.78,R.y)*sst(19.00,18.95,R.y)*sst(.30,.62,abs(vRN.y))*sst(.10,.04,t.r-t.g),in_=dp;c=mix(c,S*mix(vec3(.62,.36,.34),vec3(.66,.36,.34),lt),sl);gl=mix(gl,.16,sl);if(in_>.01){c=mix(c,vec3(.085,.020,.018),in_);gl*=1.-in_*.92;ao*=1.-dp*.5*(1.-gr);}
 bm=(n4*.0011+n3(R*88.)*.0008)*(1.+swt*.6);}""")
r("m=clamp(m,0.,1.)*(1.-lip)*fz;c=mix(c,k3.rgb*(.75+.5*dn),m*k6.z*(.72+.28*dn));gl*=1.-m*.7;","m=clamp(m,0.,1.)*(1.-lip)*fz;float fo=n3(R*vec3(74.,52.,74.))*.62+n3(R*31.)*.38,cv=sst(1.02-m,1.30-m*.98,fo+.30);c=mix(c,mix(c*.55,k3.rgb*(.65+.6*fo),.75),clamp(mix(m*.62,cv,.55)*k6.z,0.,1.));gl*=1.-m*.6;")
r("if(uHQ>.5&&sk>.5)bm=n3(R*20.)*.0025;}","if(uHQ>.5&&sk<.5)bm=0.;}")
r("ms=sst(.44,.36,x)*sst(18.80,18.86,y)*sst(19.04,18.98,y)*sst(1.45,1.6,R.z)","ms=sst(1.,.35,abs(y-(18.955-.55*x*x))/(.085*(1.-.9*x)))*sst(.40,.28,x)*mix(1.,.55,sst(.05,.0,x))*sst(1.30,1.55,R.z)")
# --- eyes
r("else{float a=length(vU.xy);c=vec3(.86,.84,.81);c=mix(c,LQ?k7.rgb:vec3(.16,.085,.05),sst(.082,.072,a));c=mix(c,vec3(.01),sst(.036,.030,a));gl=1.2;}",
"else if(pt==7){float tx=abs(R.x),tg=abs(fract(tx*7.2)-.5);c=vec3(.60,.555,.475)*(.66+.34*sst(.02,.10,tg))*mix(.35,1.,sst(1.05,1.40,R.z))*mix(1.,.72,sst(.10,.26,tx));gl=.30;}else{vec2 e=vU.xy-fb_.xy;float a=length(e);c=vec3(.80,.77,.74);c=mix(c,vec3(.74,.50,.46),sst(.10,.17,abs(vU.x))*.45);vec3 I=LQ?k7.rgb:vec3(.16,.085,.05);c=mix(c,I*.28,sst(.084,.078,a));c=mix(c,I*(.7+.9*n3(vec3(atan(e.y,e.x)*5.,a*40.,1.)))*(1.+.8*sst(.0,-.06,e.y)),sst(.074,.066,a));c=mix(c,vec3(.006),sst(.036,.030,a));c*=mix(.42,1.,sst(.085,.0,vU.y))*mix(.75,1.,sst(-.13,-.05,vU.y));gl=1.2;}")
# --- light on skin
r("float gd=smoothstep(7.5,.3,vW.y);","k*=mix(1.,ao,.45);kk*=ao;float gd=smoothstep(7.5,.3,vW.y);")
r("mix(vec3(.36,.39,.47)" if False else "*mix(.84,1.,SH);\nvec3 li=am+vec3(.98,.93,.84)*k+","*mix(.84,1.,SH)*ao;\nvec3 k3_=vec3(k);if(sk>.5){float w1=max(d1*.60+.40,0.),w2=max(d1*.80+.20,0.);k3_=mix(vec3(k),vec3(w1,w2,max(d1*.88+.12,0.))*mix(vec3(.46,.34,.32),vec3(1.),SH)*mix(1.,ao,.45),.30);}\nvec3 li=am+vec3(.98,.93,.84)*k3_+")
r("wet=1.+max(uHQ-1.,0.)*1.6;","wet=1.+(LQ?swt:max(uHQ-1.,0.))*1.25;")
r("vec3 rim=vec3(.80,.90,1.05)*ed","""/* beads of sweat on the forehead, neck, chest and shoulders */if(sk>.5&&swt>.25&&uHQ>.5&&uMode==0){float z1=sst(17.2,18.2,R.y)+.55*sst(15.4,16.8,R.y)+.35;float q=n3(R*vec3(52.,36.,52.)),q2=n3(R*vec3(95.,70.,95.)+9.);float bd=(sst(.84,.93,q)*.6+sst(.82,.92,q2))*.42;sp+=bd*z1*(swt-.2)*(pow(max(dot(n,hv),0.),9.)*.55+pow(max(dot(n,h2),0.),9.)*.30+.02)*mix(.4,1.,SH);}
vec3 rim=vec3(.80,.90,1.05)*ed""")
# --- shirts get damp at the chest and back
r("bm=F;c*=cv;}\n else if(LQ&&fl<.5)","bm=F;c*=cv;if(LQ&&uHQ>.5&&fa_.w>.35){float dm=(fa_.w-.35)*1.4*sst(.62,.30,length(vec2(R.x*.36,(R.y-15.1-.5*n3(R*2.))*.30))+n3(R*3.)*.22);c*=1.-.24*clamp(dm,0.,1.);}}\n else if(LQ&&fl<.5)")
# --- hair: strands instead of streaks
r("w=n3(vec3(a*1.6,R.y*1.3,R.z*1.2))*.65+n3(vec3(a*4.,R.y*2.,R.z*2.))*.35;c=H*(.62+.85*w);gl=.20;bm=w*.045;","w=n3(vec3(a*1.6,R.y*1.3,R.z*1.2))*.40+n3(vec3(a*5.,R.y*2.,R.z*2.))*.25+n3(vec3(a*17.,R.y*2.6,R.z*2.6))*.35;c=H*(.38+1.15*w);gl=.16;bm=w*.055;")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok face")
