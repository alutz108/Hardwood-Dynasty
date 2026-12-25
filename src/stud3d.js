/* ============ the network studio: its own little 3D stage ============ */
const STU3=(()=>{
let D=null,want=null;
const load=cb=>{if(D){cb(true);return;}if(want){want.push(cb);return;}want=[cb];const s=document.createElement("script");s.src="studio.js";const f=ok=>{const w=want;want=null;w.forEach(c=>c(ok));};s.onload=async()=>{try{const b=atob(STUA.b),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);D=new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream("deflate"))).arrayBuffer());STUA.b=null;STUA.c.forEach(c=>{const un=(k,n)=>{const [o,b,w]=k,z=D.subarray(o,o+n*w),q=new Uint8Array(n*w);for(let i=0;i<w;i++){const s=i*n;for(let j=0;j<n;j++)q[j*w+i]=z[s+j];}const T=b===1?q:b===2?new Uint16Array(q.buffer):new Uint32Array(q.buffer),m=w/b;for(let i=m;i<T.length;i++)T[i]+=T[i-m];return q;};for(const k of["p","nr","r","g","c"])c[k]=un(c[k],c.nv);c.m=c.m.map(z=>un(z,c.nv));c.i=un(c.i,c.ni/3);});f(true);}catch(e){console.warn("studio",e);f(false);}};s.onerror=()=>f(false);document.head.appendChild(s);};
const V={sub:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],crs:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nrm:a=>{const l=Math.hypot(...a)||1;return a.map(v=>v/l);},dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],mix:(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t)};
const mul=(a,b)=>{const o=new Float32Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++)o[c*4+r]=a[r]*b[c*4]+a[r+4]*b[c*4+1]+a[r+8]*b[c*4+2]+a[r+12]*b[c*4+3];return o;};
const look=(e,t)=>{const z=V.nrm(V.sub(e,t)),x=V.nrm(V.crs([0,1,0],z)),y=V.crs(z,x);return new Float32Array([x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-V.dot(x,e),-V.dot(y,e),-V.dot(z,e),1]);};
const persp=(f,a,n,r)=>{const t=1/Math.tan(f/2);return new Float32Array([t/a,0,0,0,0,t,0,0,0,0,(r+n)/(n-r),-1,0,0,2*r*n/(n-r),0]);};
const ortho=(w,h,n,f)=>new Float32Array([1/w,0,0,0,0,1/h,0,0,0,0,-2/(f-n),0,0,0,-(f+n)/(f-n),1]);
const LIN=h=>{h=h.replace("#","");return [0,2,4].map(i=>Math.pow(parseInt(h.slice(i,i+2),16)/255,2.2));};
/* where everything stands, in tenths of a metre */
const FL=-6.2,DT=2.15,WALL={z:-30,w:66,h:37.1,y:-3.2};
const SEAT=[[-11.4,-1.1,.20],[-3.9,.35,.07],[3.9,.35,-.07],[11.4,-1.1,-.20]];
const COM=`float h3(vec3 p){return fract(sin(dot(p,vec3(12.99,78.23,37.72)))*43758.55);}float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1)),f.x),f.y),f.z);}
float ss(float a,float b,float v){float t=clamp((v-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}
uniform sampler2D uW;uniform float uWm;uniform highp sampler2DShadow uS;uniform mat4 uLM;uniform vec3 uE,uAc;
const vec4 WL=vec4(${WALL.w.toFixed(1)},${WALL.h.toFixed(1)},${WALL.y.toFixed(1)},${WALL.z.toFixed(1)});
vec3 wall(vec2 p,float lod){vec2 q=vec2(p.x/WL.x+.5,1.-(p.y-WL.z)/WL.y);vec2 e=smoothstep(vec2(-.02-lod*.02),vec2(.02+lod*.02),q)*smoothstep(vec2(-.02-lod*.02),vec2(.02+lod*.02),1.-q);vec3 c;q=clamp(q,.001,.999);if(lod>1.5){vec2 h=exp2(lod)/vec2(1600.,900.)*.5;c=(textureLod(uW,q+h*vec2(.6,.2),lod).rgb+textureLod(uW,q+h*vec2(-.2,.6),lod).rgb+textureLod(uW,q+h*vec2(-.6,-.2),lod).rgb+textureLod(uW,q+h*vec2(.2,-.6),lod).rgb+textureLod(uW,q,lod).rgb+textureLod(uW,q+h*vec2(1.1,-1.),lod).rgb+textureLod(uW,q+h*vec2(-1.1,1.),lod).rgb+textureLod(uW,q+h*vec2(1.,1.1),lod).rgb+textureLod(uW,q+h*vec2(-1.,-1.1),lod).rgb)/9.;}else c=textureLod(uW,q,lod).rgb;return pow(c,vec3(2.2))*e.x*e.y;}
vec3 wal1(vec2 p,float lod){vec2 q=vec2(p.x/WL.x+.5,1.-(p.y-WL.z)/WL.y);vec2 e=smoothstep(vec2(-.02-lod*.02),vec2(.02+lod*.02),q)*smoothstep(vec2(-.02-lod*.02),vec2(.02+lod*.02),1.-q);return pow(textureLod(uW,clamp(q,.001,.999),lod).rgb,vec3(2.2))*e.x*e.y;}
vec3 refl(vec3 p,vec3 d,float r){vec3 c=mix(vec3(.010,.014,.026),vec3(.05,.065,.10),ss(-.2,.9,d.y));if(d.z<-.02){float t=(WL.w-p.z)/d.z;vec3 h=p+d*t;c+=wal1(h.xy,clamp(2.+log2(1.+t*r*3.),0.,8.))*1.1;}
 float g=ss(.55,.75,d.y)*(.5+.5*ss(.0,.4,abs(fract(d.x*2.4)-.5)*2.));if(d.z>-.4)c+=vec3(1.,.96,.9)*g*.35;return c;}
float sh(vec3 p,vec3 n){vec4 q=uLM*vec4(p+n*.07,1.);vec3 s=q.xyz*.5+.5;if(s.x<0.||s.x>1.||s.y<0.||s.y>1.)return 1.;float a=0.;for(int i=0;i<5;i++)a+=texture(uS,vec3(s.xy+(i<4?vec2(i%2,i/2)*1.7-.85:vec2(0))/1500.,s.z-.0012));return a/5.;}
const vec3 LK=vec3(-.42,.60,.68),LF=vec3(.72,.28,.62),LB=vec3(.55,.55,-.62),LC=vec3(-.70,.45,-.55);
vec3 tone(vec3 c){c*=.92;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);return pow(clamp(c,0.,1.),vec3(1./2.2));}`;
const PVS=`#version 300 es
precision highp float;precision highp int;layout(location=0) in vec4 aP;layout(location=1) in vec4 aN;layout(location=2) in vec4 aR;layout(location=3) in vec4 aG;layout(location=4) in vec4 aC;layout(location=5) in vec4 m0;layout(location=6) in vec4 m1;layout(location=7) in vec4 m2;layout(location=8) in vec4 m3;layout(location=9) in vec4 m4;
uniform mat4 uVP;uniform vec4 uCx;uniform float uGs,uGe,uSh0,uSway;uniform float uMs[5],uMo[5];uniform mat3 uH;uniform vec3 uNk,uPos;uniform float uYaw;out vec3 vW,vN,vR,vO;out vec4 vC;out float vA,vF;flat out int vP;
void main(){int pt=int(aN.w*127.+.5);vec3 p=uCx.xyz+aP.xyz*uCx.w,n=normalize(aN.xyz);vec4 C=aC;vF=0.;p+=aG.xyz*uGs*uGe;
if(pt==11){float L=C.x;vF=uSh0;vec3 c=normalize(m0.xyz+vec3(1e-4));c=c-n*dot(c,n);float t=uSh0;p+=n*L*(t*.42)+c*L*t*(.45+.95*t)+n*.008;}
else p+=m0.xyz*uMs[0]*uMo[0]+m1.xyz*uMs[1]*uMo[1]+m2.xyz*uMs[2]*uMo[2]+m3.xyz*uMs[3]*uMo[3]+m4.xyz*uMs[4]*uMo[4];
vec3 ho=uH*(p-uNk)+uNk;p=mix(p,ho,aP.w);n=normalize(mix(n,uH*n,aP.w));float br=ss_(p.y);p.z+=uSway*br;vO=p;
float c=cos(uYaw),s=sin(uYaw);p=vec3(p.x*c+p.z*s,p.y,-p.x*s+p.z*c)+uPos;n=vec3(n.x*c+n.z*s,n.y,-n.x*s+n.z*c);vW=p;vN=n;vR=vec3(0,5,0)+aR.xyz*8.;vA=aR.w;vC=C;vP=pt;gl_Position=uVP*vec4(p,1.);}`.replace("void main(){int","float ss_(float y){return clamp((y-1.)/5.,0.,1.);}void main(){int");
const PFS=`#version 300 es
precision highp float;precision highp int;precision highp sampler2DShadow;in vec3 vW,vN,vR,vO;in vec4 vC;in float vA,vF;flat in int vP;uniform vec3 uSk,uHr,uSu,uTi,uSt,uLip,uBrow;uniform vec4 uF;/* eye y, eye z, face height, beard */uniform vec4 uX;/* grey, pattern, makeup, tie pattern */uniform vec2 uGz;uniform float uDepth;out vec4 o;
${COM}
void main(){if(uDepth>.5){o=vec4(1);return;}vec3 N=normalize(vN),E=normalize(uE-vW),R=vR;bool ins=vP==12&&dot(N,E)<0.;if(dot(N,E)<0.&&vP!=11)N=-N;vec3 c=vec3(.5);float gl=.3,sp=.04,sk=0.,an=0.;float ey=(R.y-uF.x)/uF.z,ax=abs(R.x);
if(vP==0||vP==1){sk=1.;c=uSk;gl=.42;float n=n3(R*7.)*.5+n3(R*19.)*.3+n3(R*60.)*.2;c*=.93+.14*n;
 if(vP==0){float fr=ss(uF.y-.35,uF.y+.05,R.z);
  float ck=exp(-(((ax-.52)*(ax-.52))/.05+((ey+.42)*(ey+.42))/.05))+.8*exp(-(R.x*R.x/.02+((ey+.34)*(ey+.34))/.03));c=mix(c,c*vec3(1.13,.80,.76),(ck*.45*ss(.05,.35,uSk.g)+vC.y*.35)*fr+vC.y*.25);
  /* eye sockets and lids */float ed=exp(-(((ax-.315)*(ax-.315))/.030+((ey-.02)*(ey-.02))/.016));c=mix(c,c*vec3(.70,.60,.58),ed*(.40+uX.z*.45)*fr);
  /* lips */c=mix(c,uLip,vC.x*(.55+uX.z*.35));gl=mix(gl,.62,vC.x*(.5+uX.z*.4));
  /* eyebrows */float bx=clamp((ax-.12)/.52,0.,1.),by=.215+.075*sin(bx*2.35)-.05*bx,w=mix(.060,.026,bx)*(1.-.30*uX.z),bn=n3(vec3(R.x*60.+R.y*40.,R.y*26.,1.));float b=(1.-ss(w*.45,w*1.15,abs(ey-by)))*ss(.07,.16,ax)*(1.-ss(.58,.68,ax))*fr*(.62+.5*bn);c=mix(c,uBrow,clamp(b,0.,1.)*.92);
  /* hairline shadow and stubble */float bd=0.;if(uF.w>0.){float jw=ss(-.32,-.60,ey-ax*.10)+0.;float ln=ss(.30,.62,ax)*ss(.22,-.10,ey);bd=max(jw,ln*.7)*ss(uF.y-1.35,uF.y-.9,R.z);bd*=1.-.0*ax;float mu=exp(-(pow(ax/.30,4.)+pow((ey+.565)/.055,2.)));bd=max(bd,mu*.95);bd*=1.-vC.x*1.2;bd*=1.-ss(-.52,-.40,ey)*(1.-ss(.42,.60,ax));bd=clamp(bd,0.,1.)*(.55+.6*n3(R*46.));bd*=ss(uF.x-2.5,uF.x-1.9,R.y);c=mix(c,mix(uBrow,vec3(.20,.19,.18),uX.x*.62),clamp(bd*uF.w,0.,.80));gl*=1.-bd*.6*uF.w;}
  c*=1.;}
}else if(vP==2){c=vec3(.80,.77,.70);gl=.6;c*=.72+.28*vA;}
else if(vP==3){c=vec3(.42,.12,.11);gl=.5;c*=vA;}
else if(vP==4){c=vec3(.012,.010,.010);gl=.1;}
else if(vP==5){vec3 q=normalize(vR-vec3(0,5,0));vec2 g=q.xy-uGz;float a=length(g);vec3 ir=mix(uSt.rgb*0.+vec3(.12,.055,.025),vec3(.30,.16,.075),ss(.16,.40,a)*(.6+.6*n3(vec3(atan(g.y,g.x)*7.,a*6.,2.))));c=vec3(.74,.71,.69);c=mix(c,vec3(.02),ss(.47,.43,a));c=mix(c,ir,ss(.44,.40,a));c=mix(c,vec3(.004),ss(.20,.16,a));if(q.z<0.)c=vec3(.7);gl=.96;c*=.55+.45*ss(.75,.1,q.y);}
else if(vP==6||vP==8){c=uSu;float wv=n3(vec3(R.xy*42.,R.z*42.));c*=.88+.24*wv;if(uX.y>.5&&uX.y<1.5)c*=1.+.9*ss(.92,1.,sin(R.x*24.));if(uX.y>1.5){float k=max(ss(.94,1.,sin(R.x*11.)),ss(.94,1.,sin(R.y*11.)));c*=1.+.55*k;}if(vP==8){c*=1.10;c*=1.-.55*ss(.2,.9,vC.x);}gl=.16;sp=.03;if(vP==8&&uX.y>2.5){c*=.55;gl=.5;}}
else if(vP==7||vP==9){c=uSt*(.96+.06*n3(R*30.));gl=.15;}
else if(vP==10){c=uTi;if(uX.w>.5){float s=fract((R.x+R.y)*2.3);c=mix(c,uSt*.8,ss(.40,.44,s)*ss(.60,.56,s));}else{vec2 q=fract(vec2(R.x+R.y,R.x-R.y)*3.6)-.5;c=mix(c,vec3(.75),ss(.13,.09,length(q))*.6);}c*=.9+.2*n3(R*40.);gl=.42;}
else if(vP==11||vP==12){an=1.;float s=vP==11?n3(vec3(R.x*26.,R.y*26.,R.z*26.)):0.;c=uHr;if(vP==11){float cell=h3(floor(R*vec3(30.)));float d=n3(R*34.)*.65+n3(R*61.)*.5;if(vC.y<.25&&vF<.02)d+=.2;if(d<.26+vF*.62)discard;c*=.45+.85*vF+.35*(cell-.5);c=mix(c,vec3(.30,.29,.28)*(.4+.6*vF),uX.x*ss(.45,.60,cell+.12*(1.-ss(.1,.6,ey))));if(vC.y<.99&&h3(floor(R*70.))>vC.y+.15)discard;}
 else{float a=atan(R.x,R.z-uF.y+.9),st=n3(vec3(a*34.+R.y*.8,R.y*1.1,3.))*.6+n3(vec3(a*90.+R.y*1.7,R.y*1.6,7.))*.4;c*=.35+1.25*st;c=mix(c,c*vec3(1.9,1.5,1.2),ss(uF.x-.4,uF.x-2.6,R.y)*.6);}gl=.34;}
else if(vP==13){c=vec3(.015);gl=.85;}
c=max(c,vec3(0.));if(sk<.5&&vP!=5)c=c;float ao=mix(1.,vA,.92);if(vP==11)ao=.55+.45*vF;if(vP==12)ao=mix(.45,1.,vA);
/* fine surface */if(sk>.5){float n0=n3(R*38.);vec3 b=vec3(n0-n3(R*38.+vec3(.4,0,0)),n0-n3(R*38.+vec3(0,.4,0)),0.)*.10;N=normalize(N+b);}else if(vP==6||vP==8){vec3 q=vec3(R.x*1.6+R.z,R.y*.9,R.z*1.4);float e=.15,n0=n3(q);vec3 b=vec3(n0-n3(q+vec3(e,0,0)),n0-n3(q+vec3(0,e,0)),n0-n3(q+vec3(0,0,e)));N=normalize(N+b*.55);}
float k=sh(vW,N);vec3 L=normalize(LK),col=vec3(0);float wr=sk*.28+(an*.25);float d=max((dot(N,L)+wr)/(1.+wr),0.);vec3 dk=vec3(d);if(sk>.5){dk=vec3(max((dot(N,L)+.42)/1.42,0.),max((dot(N,L)+.18)/1.18,0.),max((dot(N,L)+.12)/1.12,0.));dk=mix(dk*vec3(1.,.93,.92),vec3(d),.35);}
vec3 KC=vec3(1.,.95,.88)*1.45;float ks=mix(k,1.,sk*.12);vec3 kk=sk>.5?mix(vec3(ks),pow(vec3(max(ks,.0001)),vec3(.72,1.,1.1)),.8):vec3(ks);col+=c*dk*KC*kk;
float f=max((dot(N,normalize(LF))+.35)/1.35,0.);col+=c*f*vec3(.62,.72,.95)*.50*ao;
vec3 wc=textureLod(uW,vec2(.5+vW.x/160.,.5),7.).rgb;wc=pow(wc,vec3(2.2));col+=c*(vec3(.17,.18,.21)+wc*.25*(.5-.5*N.z))*ao*(.75+.25*N.y);
/* shine */vec3 H=normalize(L+E);float nh=max(dot(N,H),0.),fr=pow(1.-max(dot(N,E),0.),5.);if(an<.5){float p=exp2(3.+gl*8.);col+=KC*k*pow(nh,p)*(p+8.)/40.*(sp+.6*fr)*(.35+gl)*(sk>.5?1.15:1.);if(sk>.5)col+=KC*k*pow(nh,14.)*.028;col+=refl(vW,reflect(-E,N),.6-.5*gl)*(sp+ (gl)*fr*.7)*ao*(vP==5?1.6:1.);}
else{vec3 T=normalize(vP==12?vec3(N.y*.0+.05*sin(R.y*3.),-1.,.05):cross(N,vec3(0,0,1))+vec3(0,.4,0));float th=dot(T,H),sn=sqrt(max(0.,1.-th*th));col+=KC*k*(pow(sn,34.)*.10*uHr*8.+pow(sn,90.)*.035)*(.4+.6*vA)*(vP==11?vF:1.);}
/* light from behind picks out the edges */float rm=pow(1.-max(dot(N,E),0.),2.6);if(ins){rm=0.;col*=.35;}col+=(c*.7+.05+(an*.03))*rm*(max(dot(N,normalize(LB)),0.)*vec3(.75,.85,1.15)+max(dot(N,normalize(LC)),0.)*(uAc*1.2+.25))*3.0*mix(ao,1.,.4);
if(vP==5)col+=vec3(1.)*pow(max(dot(N,normalize(L+E)),0.),420.)*2.2;
if(vP==3)col*=.6;o=vec4(tone(col),1.);}`;
const SVS=`#version 300 es
precision highp float;layout(location=0) in vec3 aP;layout(location=1) in vec3 aN;layout(location=2) in vec4 aC;layout(location=3) in vec2 aM;uniform mat4 uVP;out vec3 vW,vN;out vec4 vC;out vec2 vM;void main(){vW=aP;vN=aN;vC=aC;vM=aM;gl_Position=uVP*vec4(aP,1.);}`;
const SFS=`#version 300 es
precision highp float;precision highp sampler2DShadow;in vec3 vW,vN;in vec4 vC;in vec2 vM;uniform float uT,uDepth;uniform sampler2D uD;out vec4 o;
${COM}
/* vM.x: 0 plain, 1 video wall, 2 light strip, 3 floor, 4 desk top, 5 desk front panel, 6 side screens, 7 far wall */
void main(){if(uDepth>.5){o=vec4(1);return;}vec3 N=normalize(vN),E=normalize(uE-vW);int m=int(vM.x+.5);if(m==1){vec3 w=wall(vW.xy,uWm);vec2 q=fract(vW.xy*vec2(2.6));w*=uWm>1.?1.:1.;o=vec4(pow(min(w*1.06+.002,vec3(1.)),vec3(1./2.2)),1.);return;}
if(m==2){o=vec4(tone(mix(uAc,vec3(1.),.35)*vC.rgb*2.2),1.);return;}
if(m==6){float a=fract(vW.y*.09-uT*.05+vC.w*.37);float ln=ss(.96,1.,sin(vW.y*9.));vec3 c=mix(uAc*.05,uAc*.75,ss(.35,1.,a)*ss(1.,.93,a))+vec3(.004,.007,.02);c*=.8+.2*ln;o=vec4(tone(c),1.);return;}
vec3 c=vC.rgb;float g=vC.a,k=sh(vW,N);
if(m==5){vec2 q=vM;vec4 t=texture(uD,vec2(fract(vM.y),1.-clamp((vW.y-(${(FL+.9).toFixed(2)}))/${(DT-FL-2.1).toFixed(2)},0.,1.)));c=mix(c,pow(t.rgb,vec3(2.2)),t.a);}
if(m==7){float r=ss(.90,1.,sin(vW.x*1.05));c*=1.+r*.8;c+=uAc*.03*ss(20.,-4.,vW.y);}
vec3 col=c*(max(dot(N,normalize(LK)),0.)*vec3(1.,.95,.88)*1.8*k+max(dot(N,normalize(LF)),0.)*vec3(.5,.6,.85)*.6+vec3(.07,.08,.11)+uAc*.05);
float fr=pow(1.-max(dot(N,E),0.),5.);vec3 r=refl(vW,reflect(-E,N),1.2-g);if(m==7)r*=.05;if(m==5)r*=.35;if(m==3){float d=length(vW.xz*vec2(.030,.05));col*=1.-.7*ss(.4,1.7,d);vec2 q=abs(fract(vW.xz*.09)-.5);float ln=ss(.492,.499,max(q.x,q.y));col*=1.-.4*ln;/* the desk throws a soft shadow */float s=exp(-pow(max(0.,abs(vW.z-4.5-.012*vW.x*vW.x)-2.2)/2.4,2.))*ss(20.,15.,abs(vW.x));col*=1.-.75*s;r*=1.-.6*s;}
col+=r*(g*.30+(.25+g)*fr);if(m==4)col+=uAc*.02;if(m==5&&vC.w>.0)col+=c*.35;o=vec4(tone(col),1.);}`;
function setMesh(){const P=[],N=[],C=[],M=[],I=[];const quad=(a,b,c,d,n,col,g,m,m2)=>{const o=P.length/3;[a,b,c,d].forEach((v,i)=>{P.push(...v);N.push(...(Array.isArray(n[0])?n[i]:n));C.push(...col,g);M.push(m,m2?m2[i]:0);});I.push(o,o+1,o+2,o,o+2,o+3);};
 const box=(x0,x1,y0,y1,z0,z1,col,g,m)=>{m=m||0;quad([x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1],[0,0,1],col,g,m);quad([x1,y0,z0],[x0,y0,z0],[x0,y1,z0],[x1,y1,z0],[0,0,-1],col,g,m);quad([x1,y0,z1],[x1,y0,z0],[x1,y1,z0],[x1,y1,z1],[1,0,0],col,g,m);quad([x0,y0,z0],[x0,y0,z1],[x0,y1,z1],[x0,y1,z0],[-1,0,0],col,g,m);quad([x0,y1,z1],[x1,y1,z1],[x1,y1,z0],[x0,y1,z0],[0,1,0],col,g,m);quad([x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1],[0,-1,0],col,g,m);};
 quad([-95,FL,45],[95,FL,45],[95,FL,-50],[-95,FL,-50],[0,1,0],[.030,.034,.045],.72,3);
 quad([-120,FL,-44],[120,FL,-44],[120,60,-44],[-120,60,-44],[0,0,1],[.010,.013,.022],.2,7);
 const W=WALL,x=W.w/2,y0=W.y,y1=W.y+W.h,z=W.z;quad([-x,y0,z],[x,y0,z],[x,y1,z],[-x,y1,z],[0,0,1],[1,1,1],0,1);
 const fr=[.05,.055,.07];box(-x-1.1,x+1.1,y1,y1+1.1,z-1.5,z+.5,fr,.6);box(-x-1.1,x+1.1,y0-1.1,y0,z-1.5,z+.5,fr,.6);box(-x-1.1,-x,y0,y1,z-1.5,z+.5,fr,.6);box(x,x+1.1,y0,y1,z-1.5,z+.5,fr,.6);box(-x-.9,x+.9,y0-.62,y0-.40,z+.5,z+.62,[1,1,1],1,2);box(-x-.9,x+.9,y1+.40,y1+.62,z+.5,z+.62,[1,1,1],1,2);
 /* tall light towers either side */[-1,1].forEach(s=>{for(let i=0;i<3;i++){const cx=s*(x+6+i*8.5),cz=z+3+i*5.5,w=2.6,a=s*-.35*(i+1),c=Math.cos(a),sn=Math.sin(a),R=(u,v)=>[cx+u*c+v*sn,cz-u*sn+v*c],h=34-i*3;const p0=R(-w,0),p1=R(w,0);quad([p0[0],FL,p0[1]],[p1[0],FL,p1[1]],[p1[0],h,p1[1]],[p0[0],h,p0[1]],[sn,0,c],[1,1,1],i*.31+(s>0?.13:0),6);[[-w-.35,-w],[w,w+.35]].forEach(([u,v])=>{const a0=R(u,.1),a1=R(v,.1);quad([a0[0],FL,a0[1]],[a1[0],FL,a1[1]],[a1[0],h,a1[1]],[a0[0],h,a0[1]],[sn,0,c],[1,1,1],1,2);});}});
 /* stage the desk stands on */const ring=(rx,rz,cz,y,h,col,g,m,lit)=>{const n=72;for(let i=0;i<n;i++){const a=i/n*Math.PI*2,b=(i+1)/n*Math.PI*2,p=[Math.cos(a)*rx,Math.sin(a)*rz+cz],q=[Math.cos(b)*rx,Math.sin(b)*rz+cz];quad([0,y+h,cz],[q[0],y+h,q[1]],[p[0],y+h,p[1]],[0,y+h,cz],[0,1,0],col,g,m);const na=[Math.cos(a),0,Math.sin(a)],nb=[Math.cos(b),0,Math.sin(b)];quad([q[0],y,q[1]],[p[0],y,p[1]],[p[0],y+h,p[1]],[q[0],y+h,q[1]],[nb,na,na,nb],lit?[1,1,1]:col,g,lit?2:m);}};
 ring(27,15,0,FL-.02,.42,[.045,.05,.065],.75,0);ring(27.05,15.05,0,FL+.12,.12,[1,1,1],1,2,1);
 /* the desk: a wide curve, deeper in the middle */const n=64,cv=u=>{const X=-19.2+38.4*u,e=X/19.2;return [X,7.6-5.2*e*e];},dn=u=>{const a=cv(Math.max(0,u-.01)),b=cv(Math.min(1,u+.01)),d=[b[0]-a[0],b[1]-a[1]],l=Math.hypot(...d);return [-d[1]/l,0,d[0]/l];},bk=u=>{const p=cv(u),q=dn(u);return [p[0]*.90,p[1]-5.2];};
 for(let i=0;i<n;i++){const u=i/n,v=(i+1)/n,a=cv(u),b=cv(v),A=bk(u),B=bk(v),na=dn(u),nb=dn(v),T=DT,of=(p,q,d)=>[p[0]-q[0]*d,p[1]-q[2]*d];
  quad([a[0],T,a[1]],[b[0],T,b[1]],[B[0],T,B[1]],[A[0],T,A[1]],[0,1,0],[.030,.036,.052],.95,4);quad([a[0],T-.34,a[1]],[b[0],T-.34,b[1]],[b[0],T,b[1]],[a[0],T,a[1]],[na,nb,nb,na],[.55,.58,.63],.9,0);
  const c=of(a,na,.5),d=of(b,nb,.5);quad([c[0],T-.56,c[1]],[d[0],T-.56,d[1]],[d[0],T-.34,d[1]],[c[0],T-.34,c[1]],[na,nb,nb,na],[1,1,1],1,2);quad([a[0],T-.34,a[1]],[c[0],T-.34,c[1]],[d[0],T-.34,d[1]],[b[0],T-.34,b[1]],[0,-1,0],[.03,.03,.04],.3,0);
  const e=of(a,na,.9),f=of(b,nb,.9),t=[u,v,v,u].map(q=>q*4.);quad([e[0],FL+.8,e[1]],[f[0],FL+.8,f[1]],[f[0],T-.50,f[1]],[e[0],T-.50,e[1]],[na,nb,nb,na],[.028,.034,.052],.7,5,t);quad([e[0],FL+.4,e[1]],[f[0],FL+.4,f[1]],[f[0],FL+.8,f[1]],[e[0],FL+.8,e[1]],[na,nb,nb,na],[.45,.48,.53],.9,0);}
 [0,1].forEach(u=>{const a=cv(u),A=bk(u),s=u?1:-1;quad([a[0],FL+.4,a[1]],[A[0],FL+.4,A[1]],[A[0],DT,A[1]],[a[0],DT,a[1]],[s,0,.2],[.035,.04,.06],.6,0);});
 return {P:new Float32Array(P),N:new Float32Array(N),C:new Float32Array(C),M:new Float32Array(M),I:new Uint32Array(I)};}
function open(cv){let gl=null;try{gl=cv.getContext("webgl2",{antialias:true,alpha:false,powerPreference:"high-performance"});}catch(e){}if(!gl||!D)return null;
 const pr=(v,f)=>{const p=gl.createProgram();[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]].forEach(([k,s])=>{const h=gl.createShader(k);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw new Error("studio "+gl.getShaderInfoLog(h));gl.attachShader(p,h);});gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw new Error("studio "+gl.getProgramInfoLog(p));const U={},c=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<c;i++){const a=gl.getActiveUniform(p,i),n=a.name.replace("[0]","");U[n]=gl.getUniformLocation(p,a.name);}return {p,U};};
 const G={gl,cv,pp:pr(PVS,PFS),sp:pr(SVS,SFS),t:0};
 G.men=STUA.c.map(c=>{const va=gl.createVertexArray();gl.bindVertexArray(va);const bf=a=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,a,gl.STATIC_DRAW);},at=(i,o,n,t,s)=>{bf(o);gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,t,true,s,0);};at(0,c.p,4,gl.SHORT,8);at(1,c.nr,4,gl.BYTE,4);at(2,c.r,4,gl.SHORT,8);at(3,c.g,4,gl.SHORT,8);at(4,c.c,4,gl.UNSIGNED_BYTE,4);c.m.forEach((o,i)=>at(5+i,o,4,gl.BYTE,4));const ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,c.i,gl.STATIC_DRAW);gl.bindVertexArray(null);return {c,va,mo:[0,0,0,0,0],h:[0,0,0],ge:0,gz:[0,0],sw:0};});
 {const m=setMesh(),va=gl.createVertexArray();gl.bindVertexArray(va);[["P",3],["N",3],["C",4],["M",2]].forEach(([k,n],i)=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,m[k],gl.STATIC_DRAW);gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,0,0);});const ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,m.I,gl.STATIC_DRAW);gl.bindVertexArray(null);G.set={va,n:m.I.length};}
 const tx=()=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([10,20,50,255]));gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);return t;};G.tx=[tx(),tx(),tx()];const an=gl.getExtension("EXT_texture_filter_anisotropic");if(an){gl.bindTexture(gl.TEXTURE_2D,G.tx[0]);gl.texParameterf(gl.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,4);}
 G.sm=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,G.sm);gl.texImage2D(gl.TEXTURE_2D,0,gl.DEPTH_COMPONENT24,2048,2048,0,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,null);[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]].forEach(([a,b])=>gl.texParameteri(gl.TEXTURE_2D,a,b));G.fb=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,G.fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,G.sm,0);gl.drawBuffers([gl.NONE]);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
 G.put=(i,c)=>{gl.bindTexture(gl.TEXTURE_2D,G.tx[i]);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);gl.generateMipmap(gl.TEXTURE_2D);};
 G.look=[
  {sk:"#c99379",hr:"#4a3524",br:"#3a291c",su:"#1b2a4d",ti:"#a52a2a",st:"#eef2f8",lip:"#b87468",be:0,gy:.45,pt:0,mk:0,tp:1},
  {sk:"#6a4431",hr:"#1a1512",br:"#17120f",su:"#3d4048",ti:"#c98a12",st:"#f3f4f6",lip:"#6b3c33",be:.85,gy:.75,pt:2,mk:0,tp:0},
  {sk:"#a8765a",hr:"#231510",br:"#24160f",su:"#7a1f3d",ti:"#ffffff",st:"#f5f1ea",lip:"#a33d42",be:0,gy:0,pt:0,mk:1,tp:0},
  {sk:"#b98566",hr:"#15100d",br:"#17110d",su:"#23402f",ti:"#1d2f63",st:"#eef0f4",lip:"#a9655a",be:.55,gy:0,pt:0,mk:0,tp:1}].map(l=>({...l,...Object.fromEntries(["sk","hr","br","su","ti","st","lip"].map(k=>[k,LIN(l[k])]))}));
 G.ac=LIN("#2f6bff");return G;}
const eul=(y,p,r)=>{const cy=Math.cos(y),sy=Math.sin(y),cp=Math.cos(p),sp=Math.sin(p),cr=Math.cos(r),sr=Math.sin(r);return new Float32Array([cy*cr+sy*sp*sr,cp*sr,-sy*cr+cy*sp*sr,-cy*sr+sy*sp*cr,cp*cr,sy*sr+cy*sp*cr,sy*cp,-sp,cy*cp]);};
function draw(G,cam){const gl=G.gl,cv=G.cv,W=cv.width,H=cv.height;const P=persp(cam.f,W/H,.6,160),vp=mul(P,look(cam.e,cam.t));
 const L=V.nrm([-.42,.60,.68]),lm=mul(ortho(23,13,1,90),look(L.map((v,i)=>v*45+[0,3,1][i]),[0,3,1]));G.lm=lm;const ids=cam.only?cam.only:G.men.map((m,i)=>i);
 const people=(u,dep)=>{gl.uniformMatrix4fv(u.uVP,false,dep?lm:vp);gl.uniform1f(u.uDepth,dep?1:0);if(!dep){gl.uniformMatrix4fv(u.uLM,false,lm);gl.uniform3fv(u.uE,cam.e);gl.uniform3fv(u.uAc,G.ac);gl.uniform1f(u.uWm,cam.blur||0);}
  ids.forEach(i=>{const m=G.men[i],c=m.c,l=G.look[i],s=SEAT[i];gl.uniform4f(u.uCx,...c.ctr,c.ex);gl.uniform1f(u.uGs,c.gs);gl.uniform1f(u.uGe,m.ge);gl.uniform1f(u.uSway,m.sw);gl.uniform1fv(u.uMs,c.ms);gl.uniform1fv(u.uMo,m.mo);gl.uniformMatrix3fv(u.uH,false,eul(...m.h));gl.uniform3fv(u.uNk,c.neck);gl.uniform3f(u.uPos,s[0],0,s[1]);gl.uniform1f(u.uYaw,s[2]+(m.yw||0));
   if(!dep){gl.uniform3fv(u.uSk,l.sk);gl.uniform3fv(u.uHr,l.hr);gl.uniform3fv(u.uBrow,l.br);gl.uniform3fv(u.uSu,l.su);gl.uniform3fv(u.uTi,l.ti);gl.uniform3fv(u.uSt,l.st);gl.uniform3fv(u.uLip,l.lip);gl.uniform4f(u.uF,c.eye[1],c.eye[2],c.hh,l.be);gl.uniform4f(u.uX,l.gy,l.pt,l.mk,l.tp);gl.uniform2f(u.uGz,...m.gz);}
   gl.bindVertexArray(m.va);const r=c.rg,ty=c.i32?gl.UNSIGNED_INT:gl.UNSIGNED_SHORT,sz=c.i32?4:2;let a=1e9,b=0;for(const k in r)if(+k!==11){a=Math.min(a,r[k][0]);}
   gl.uniform1f(u.uSh0,0);for(const k in r){if(+k===11)continue;if(dep&&(+k===4||+k===13))continue;gl.drawElements(gl.TRIANGLES,r[k][1],ty,r[k][0]*sz);}
   if(r[11]){const n=dep?1:cam.sh||18;for(let j=0;j<n;j++){gl.uniform1f(u.uSh0,dep?.6:n>1?j/(n-1):0);gl.drawElements(gl.TRIANGLES,r[11][1],ty,r[11][0]*sz);}}});};
 gl.enable(gl.DEPTH_TEST);gl.disable(gl.CULL_FACE);gl.disable(gl.BLEND);
 [[0,G.tx[cam.w?1:0]],[1,G.sm],[2,G.tx[2]]].forEach(([i,t])=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,i===1?null:t);});
 G.sf=(G.sf||0)+1;const sk=ids.join()+'|'+cam.w;if(G.sk!==sk||G.sf%2===0){G.sk=sk;gl.bindFramebuffer(gl.FRAMEBUFFER,G.fb);gl.viewport(0,0,2048,2048);gl.clear(gl.DEPTH_BUFFER_BIT);gl.useProgram(G.pp.p);gl.uniform1i(G.pp.U.uW,0);gl.uniform1i(G.pp.U.uS,1);people(G.pp.U,true);gl.bindFramebuffer(gl.FRAMEBUFFER,null);}
 gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,G.sm);gl.viewport(0,0,W,H);gl.clearColor(.01,.012,.02,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 gl.useProgram(G.pp.p);people(G.pp.U,false);
 const u=G.sp.U;gl.useProgram(G.sp.p);gl.uniformMatrix4fv(u.uVP,false,vp);gl.uniformMatrix4fv(u.uLM,false,lm);gl.uniform1i(u.uW,0);gl.uniform1i(u.uS,1);gl.uniform1i(u.uD,2);gl.uniform1f(u.uDepth,0);gl.uniform1f(u.uT,G.t);gl.uniform1f(u.uWm,cam.blur||0);gl.uniform3fv(u.uE,cam.e);gl.uniform3fv(u.uAc,G.ac);gl.bindVertexArray(G.set.va);gl.drawElements(gl.TRIANGLES,G.set.n,gl.UNSIGNED_INT,0);gl.bindVertexArray(null);}
function close(G){try{const x=G.gl.getExtension("WEBGL_lose_context");if(x)x.loseContext();}catch(e){}}
return {load,open,draw,close,SEAT,WALL,DT,FL};})();
