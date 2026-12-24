import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
i=s.index("const HP_VS=`");s=s[:i]+open("looks.js").read()+s[i:]
# ---- vertex: face shape, hair shapes, beard volume, cloth thickness
r("out vec4 vU;flat out ivec2 vP;\nvoid main(){","out vec4 vU;flat out ivec2 vP;\nfloat hs3(vec3 p){return fract(sin(dot(p,vec3(12.99,78.23,37.72)))*43758.55);}float ns3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hs3(i),hs3(i+vec3(1,0,0)),f.x),mix(hs3(i+vec3(0,1,0)),hs3(i+vec3(1,1,0)),f.x),f.y),mix(mix(hs3(i+vec3(0,0,1)),hs3(i+vec3(1,0,1)),f.x),mix(hs3(i+vec3(0,1,1)),hs3(i+vec3(1)),f.x),f.y),f.z);}\nvoid main(){")
r("vec3 p=mix(uLo,uHi,aP),n=normalize(aN.xyz),p0=p;","vec4 k6=texelFetch(uK,ivec2(6,r),0),k15=texelFetch(uK,ivec2(15,r),0),k16=texelFetch(uK,ivec2(16,r),0);vec3 p=mix(uLo,uHi,aP),n=normalize(aN.xyz),p0=p;")
r("if(pt==1){float hs=k1.w;if(hs<-.5)","""if(pt==0||pt==1||pt==6){float y=p0.y,fr=smoothstep(.5,1.2,p0.z),nk=smoothstep(17.95,18.5,y);p.x*=1.+k15.w*nk*smoothstep(19.5,18.7,y)+k16.w*exp(-(y-19.1)*(y-19.1)*12.);
if(pt==0){float w=exp(-(p0.x*p0.x*22.+(y-19.08)*(y-19.08)*20.))*smoothstep(1.5,1.8,p0.z);p.z+=k16.x*w;p.x*=1.+k16.y*w;p.y-=k16.z*smoothstep(19.3,18.4,y)*fr*nk;
float bt=k6.y,bm=smoothstep(18.72,18.45,y)*smoothstep(18.0,18.25,y)*smoothstep(.5,.9,p0.z);if(bt>5.5&&bt<6.5)p+=n*.12*bm;else if(bt>2.5&&bt<3.5)p+=n*.035*bm;}}
if(pt==1&&k6.x>.5){float st=k6.x,up=clamp((p0.y-19.6)/1.1,0.,1.),tp=smoothstep(20.15,20.75,p0.y),bk=smoothstep(.45,-.15,p0.z),lo=smoothstep(20.3,19.05,p0.y),nz=ns3(p0*7.),ed=smoothstep(.20,.62,aU.x*20.);vec3 n0=n;n*=mix(.12,1.,ed);
if(st<2.5)p+=n*.012;else if(st<3.5)p+=n*(.10+.10*up+.03*nz);else if(st<4.5)p+=n*(.22+.42*up+.08*nz);
else if(st<5.5){p+=n*.012;float q=smoothstep(20.25,20.6,p0.y);p.y=mix(p.y,21.36+.05*nz,q);p.x*=1.+.20*q*smoothstep(.75,.2,abs(p0.x));}
else if(st<6.5)p+=n*(.05+.30*pow(nz,1.6)*(.35+.65*up)+.10*up);else if(st<7.5){p+=n*(.10+.34*nz*(.4+.6*up));p.y-=.22*lo*bk;}
else if(st<8.5){p+=n*(.12+.16*nz);p.y-=1.55*lo*lo*bk;p.z-=.30*lo*bk;}
else if(st<9.5)p+=n*.03;else if(st<10.5){p+=n*(.012+tp*(.30+.24*nz));p.z+=.16*tp*smoothstep(.3,1.2,p0.z);}
else if(st<11.5)p+=n*(.02+.07*up+.05*tp*nz);else if(st<12.5){p+=n*(.03+.10*up+tp*(.05+.11*smoothstep(-.7,.6,p0.x)));p.y+=.12*tp*smoothstep(.4,1.2,p0.z);}
else if(st<13.5){p+=n*(.13+.10*up+.07*nz);p.y-=.42*lo*bk;p.z+=.10*tp*smoothstep(.5,1.2,p0.z);}
else if(st<14.5){p+=n*.05;vec3 e=p0-vec3(0.,20.35,-.55);p+=vec3(0.,.24,-.62)*exp(-dot(e,e)*9.)+n*.18*exp(-dot(e,e)*7.);}
else{p+=n*(.09+.06*up);p.y-=1.75*lo*lo*bk;p.z-=.22*lo*bk;}n=n0;}
else if(pt==1){float hs=k1.w;if(hs<-.5)""")
r("if(k5.y>.5&&pt==0)p+=n*.05*","if(pt==0&&p0.y<11.){int lg=int(texelFetch(uK,ivec2(9,r),0).w+.5),bl=p0.x>0.?1:2;if(lg==4||lg==32||(lg<4&&(lg&bl)!=0))p+=n*.03*smoothstep(3.0,3.3,p0.y);if(lg==8*bl)p+=n*.09*smoothstep(5.0,5.4,p0.y)*smoothstep(7.1,6.7,p0.y);}if(pt==5){vec2 ak=vec2(2.29*sign(p0.x),.08);p.xz=mix(p.xz,ak,.17*smoothstep(.75,1.35,p0.y));}if(pt==5&&texelFetch(uK,ivec2(14,r),0).w>.5){float t=smoothstep(.75,1.7,p0.y);p.y-=t*.42;}if(k5.y>.5&&pt==0)p+=n*.05*")
r("if(k5.y>.5&&pt==0)p+=n*.05*smoothstep(.17,.13,abs(p0.y-20.12-.10*(p0.z-.4)));","if(k5.y>.5&&(pt==0||pt==1)){float d=abs(p0.y-20.12-.10*(p0.z-.4));if(pt==0)p+=n*.09*smoothstep(.21,.15,d);else p=mix(p,p0-n*.14,smoothstep(.34,.16,d));}")
# ---- pixels
r("uniform sampler2D uSkin,uJer;uniform int uMode;","uniform sampler2D uSkin,uJer,uInk;uniform int uMode;")
r("float sst(float a,float b,float v){","""float ink(float cell,vec2 q){if(cell<.5)return 0.;float k=cell-1.;vec2 c0=vec2(mod(k,4.),floor(k/4.));q=clamp(q,.01,.99);return texture(uInk,(c0+q)/4.).r;}
vec2 cyl(vec3 p,vec3 a,vec3 b,float t0){vec3 d=b-a;float L=dot(d,d),t=dot(p-a,d)/L;vec3 e=normalize(d),x=normalize(cross(e,vec3(0,0,1))),z=cross(e,x),q=p-a-d*t;return vec2(fract(atan(dot(q,x),dot(q,z))/6.2832+t0),t);}
float sst(float a,float b,float v){""")
r("vec3 S=k0.rgb,B=k1.rgb,","vec4 k6=texelFetch(uK,ivec2(6,r),0),k7=texelFetch(uK,ivec2(7,r),0),k8=texelFetch(uK,ivec2(8,r),0),k9=texelFetch(uK,ivec2(9,r),0),k10=texelFetch(uK,ivec2(10,r),0);bool LQ=k6.x>-.5;vec3 S=k0.rgb,B=k1.rgb,")
r("if(k5.w>.5){float hd=sst(19.0,19.6,R.y)*sst(.16,.06,dot(t,vec3(.33)));t=mix(t,vec3(.86),hd);}c=t*S;gl=.26;sk=1.;float ax=abs(R.x);","""float hd=k5.w>.5?sst(18.7,19.3,R.y)*sst(mix(.62,.86,sst(.7,1.1,R.z)),.30,dot(t,vec3(.33)))*(1.-sst(.9,1.2,R.z)*sst(20.02,19.9,R.y)):0.;t=mix(t,vec3(.88),hd);c=t*S;gl=.26;sk=1.;float ax=abs(R.x);
if(LQ){float dn=n3(R*34.);if(k6.x>.5)c=mix(c,k3.rgb*(.8+.4*dn),hd*mix(.9,sst(19.5,20.15,R.y)*.85+.12,k6.w));else c=mix(c,c*.82,hd*.35);
 float bt=k6.y,fz=sst(.42,.75,R.z);if(bt>.5&&R.y<19.6&&R.y>17.9&&fz>0.){float x=ax,y=R.y,lip=sst(.36,.29,x)*sst(18.52,18.58,y)*sst(18.90,18.84,y)*sst(1.4,1.6,R.z),ms=sst(.44,.36,x)*sst(18.80,18.86,y)*sst(19.04,18.98,y)*sst(1.45,1.6,R.z),
  jl=mix(19.35,18.62,sst(.55,1.35,R.z)),fb=sst(jl+.10,jl-.08,y)*sst(18.0,18.18,y),gt=sst(.42,.32,x)*sst(18.62,18.52,y)*sst(18.05,18.2,y)*sst(1.2,1.4,R.z)+sst(.30,.36,x)*sst(.46,.40,x)*sst(18.4,18.5,y)*sst(19.0,18.9,y)*sst(1.3,1.5,R.z),m=0.;
  if(bt<1.5)m=max(fb,ms)*.42;else if(bt<2.5)m=max(gt,ms);else if(bt<3.5)m=max(fb,ms);else if(bt<4.5)m=max(fb*sst(18.5,18.32,y)*.9+fb*sst(1.05,.8,R.z)*.8,0.);else if(bt<5.5)m=ms;else if(bt<6.5)m=max(fb,ms);else m=sst(.22,.14,x)*sst(18.6,18.5,y)*sst(18.2,18.32,y)*sst(1.4,1.6,R.z);
  m=clamp(m,0.,1.)*(1.-lip)*fz;c=mix(c,k3.rgb*(.75+.5*dn),m*k6.z*(.72+.28*dn));gl*=1.-m*.7;}
 if(dot(k3.rgb,vec3(.33))>.13&&R.y>19.66&&R.y<20.02&&R.z>.9)c=mix(c,k3.rgb*.9+c*.25,sst(.40,.18,dot(t,vec3(.33)))*.8);
 vec4 k11=texelFetch(uK,ivec2(11,r),0),k12=texelFetch(uK,ivec2(12,r),0);float iv=0.;
 if(R.y>9.&&ax>1.9){float lf=step(0.,R.x);vec3 q=vec3(ax,R.y,R.z);vec2 a=cyl(q,vec3(2.05,17.1,.23),vec3(4.41,14.45,.26),.0),b=cyl(q,vec3(4.41,14.45,.26),vec3(5.95,12.95,2.5),.0);if(lf<.5){a.x=1.-a.x;b.x=1.-b.x;}vec2 cc=lf>.5?k11.xy:k11.zw;float ub=step(dot(q-vec3(4.41,14.45,.26),vec3(.6,-.6,.5)),0.);iv=ub>.5?ink(cc.x,vec2(a.x,(a.y-.06)/.86)):ink(cc.y,vec2(b.x,(b.y-.10)/.80))*step(b.y,.92);}
 else if(R.y<5.4&&R.y>2.4){vec2 a=cyl(vec3(ax,R.yz),vec3(1.72,5.4,.30),vec3(2.18,2.4,.16),.5);if(R.x<0.)a.x=1.-a.x;iv=ink(R.x>0.?k12.x:k12.y,vec2(a.x,a.y));}
 else if(R.y>17.75&&R.y<18.6&&R.z<1.25){vec2 a=vec2(atan(R.x,R.z-.45)/3.2+.5,(R.y-17.8)/.8);iv=ink(k12.z,vec2(fract(a.x*2.),1.-a.y))*step(.05,abs(R.x));}
 if(iv>0.)c=mix(c,c*vec3(.20,.25,.30)+vec3(.012,.016,.022),clamp(iv*1.1,0.,1.)*k12.w);
 int am=int(k8.w+.5),bl=R.x>0.?1:2,lg=int(k9.w+.5),wr=int(k10.w+.5);float fa=dot(vec3(ax,R.yz)-vec3(4.41,14.45,.26),vec3(1.59,-1.54,2.32))/10.28,el=length(vec3(ax,R.yz)-vec3(4.41,14.45,.26));
 if(R.y>9.&&(am&bl)!=0&&ax>3.0&&fa<.86){c=k8.rgb*(.90+.10*sst(.06,.0,abs(ax-3.06))+.05*step(.5,fract(R.y*9.)));sk=0.;gl=.10;}
 if(R.y>9.&&ax>4.5&&fa>.76&&fa<.92&&(wr&bl)!=0){c=k10.rgb;sk=0.;gl=.05;}if(R.y>9.&&el<.66&&(wr&(bl*4))!=0&&(am&bl)==0){c=k10.rgb*.95;sk=0.;gl=.06;}
 if(R.y<11.){bool on=lg==4||lg==32||lg<4&&(lg&bl)!=0;if(on&&R.y>(lg==32?1.2:3.15)){c=k9.rgb*(.92+.08*step(.5,fract(R.y*8.)));sk=0.;gl=.10;}if(lg==8*bl&&R.y>5.05&&R.y<7.05){c=k9.rgb*(.80+.20*step(.32,length(fract(vec2(R.x,R.y)*2.6)-.5)));sk=0.;gl=.08;}
  float sh=texelFetch(uK,ivec2(17,r),0).x;if(sh>.5&&sh<1.5&&R.y<3.55&&sk>.5){c=texelFetch(uK,ivec2(15,r),0).rgb;c=mix(c,T,sst(3.18,3.22,R.y)*sst(3.40,3.36,R.y));sk=0.;gl=.05;}}}
""")
r("if(k5.y>.5&&abs(R.y-20.12-.10*(R.z-.4))<.15){c=T;sk=0.;gl=.05;}","if(k5.y>.5&&abs(R.y-20.12-.10*(R.z-.4))<.15){c=LQ?k10.rgb:T;sk=0.;gl=.05;}")
r("else if(pt==1){c=k3.rgb*(.72+.55*n3(R*14.));gl=.05;if(uHQ>.5)bm=n3(R*13.)*.09+n3(R*27.)*.045;}","""else if(pt==1){float st=k6.x;vec3 H=k3.rgb;float th=atan(R.x,R.z-.35),fd=k6.w;c=H*(.72+.55*n3(R*14.));gl=.05;if(uHQ>.5)bm=n3(R*13.)*.09+n3(R*27.)*.045;
if(k5.y>.5&&abs(R.y-20.12-.10*(R.z-.4))<.16)discard;
if(st>.5){float tp=sst(20.1,20.7,R.y),lo=sst(20.3,19.05,R.y);
 if(st<1.5){c=mix(S*.55,H,.72)*(.85+.3*n3(R*30.));bm*=.2;}else if(st<2.5){float w=sin(length(R-vec3(0.,20.95,.1))*30.+n3(R*5.)*2.);c=mix(S*.45,H,.8)*(.95+.35*w);bm=w*.012;}
 else if(st>5.5&&st<6.5||st>6.5&&st<8.5){float q=st>7.5?abs(fract(th*5.5+n3(R*3.)*.4)-.5)*2.:n3(R*(st<6.5?8.5:6.5));if(st>7.5&&lo>.45&&R.z<.4&&q>.80)discard;c=H*mix(.45,1.55,st>7.5?sst(.85,.2,q):sst(.25,.75,q))*(.85+.3*n3(R*22.));bm=(st>7.5?-q:q)*.10;if(k7.w>.5)c=mix(c,vec3(.50,.33,.14)*(.7+.5*n3(R*22.)),(st>7.5?sst(.45,.9,lo):tp*sst(.25,.75,q))*.7);}
 else if(st>8.5&&st<9.5){float q=abs(fract(R.x*3.4+.5)-.5)*2.;c=mix(mix(S*.7,H,.25),H*(.9+.5*step(.5,fract(R.z*6.+R.y*3.))),sst(.86,.62,q));bm=(1.-q)*.07;}
 else if(st>9.5&&st<10.5){if(k7.w>.5)c=mix(c,vec3(.50,.33,.14)*(.6+.6*n3(R*8.)),tp*.7);c*=1.+.5*tp*n3(R*9.);bm*=1.+tp;}
 else if(st>10.5){float a=st<12.5?R.x*4.5+R.z*1.5:st>13.5&&st<14.5?th*4.:th*4.5,w=n3(vec3(a*1.6,R.y*1.3,R.z*1.2))*.65+n3(vec3(a*4.,R.y*2.,R.z*2.))*.35;c=H*(.62+.85*w);gl=.20;bm=w*.045;if(st>14.5&&lo>.8&&w<.34)discard;}
 c=mix(c,mix(S*.80,H,.18),fd*(1.-sst(19.35,20.15,R.y))*.95);if(fd>.5&&R.y<19.9)bm*=.15;}}""")
r("else if(pt==4){c=fl>1.5?T:","else if(pt==4&&LQ){vec4 k15=texelFetch(uK,ivec2(15,r),0);float sh=texelFetch(uK,ivec2(17,r),0).x;c=k15.rgb;if(sh<.5)c=mix(c,T,sst(2.12,2.16,R.y)*sst(2.32,2.28,R.y));if(sh>1.5&&R.y>1.75){c=S;sk=1.;gl=.2;}if(int(k9.w+.5)==32&&R.y>1.6){c=k9.rgb;sk=0.;}gl=.05;}\nelse if(pt==4){c=fl>1.5?T:")
r("else if(pt==5){float y=vU.x,s=vU.y;vec3 U=k4.rgb;c=U;","""else if(pt==5&&LQ){float y=vU.x,s=vU.y;vec4 k13=texelFetch(uK,ivec2(13,r),0),k14=texelFetch(uK,ivec2(14,r),0);vec3 U=k4.rgb,A=k13.rgb,So=k14.rgb;float sp=k13.w;c=U;gl=.30;
 if(sp<.5){c=mix(c,A,sst(.30,.26,s)*step(.4,y));c=mix(c,A,sst(.10,.07,abs(y-.55-(.75-s)*.55))*step(.34,s)*step(s,.72));}
 else if(sp<1.5){c=mix(c,A,sst(.50,.53,s));}
 else if(sp<2.5){c=mix(U,A,sst(.05,.95,s));}
 else if(sp<3.5){float z=abs(fract(s*7.+abs(fract(y*5.)-.5))-.5);c=mix(c,A,sst(.30,.18,z)*sst(.30,.36,s)*step(.4,y));}
 else if(sp<4.5){c=mix(c,A,step(.76,s));c=mix(c,A,sst(.22,.19,s));}
 else if(sp<5.5){float w=.62+.16*sin(s*7.);c=mix(c,A,step(y,w));}
 else{c=mix(c,A,step(.62,n3(R*5.))*.9);}
 c=mix(c,A,sst(1.12,1.2,y));c=mix(c,mix(So,A,step(.55,n3(R*18.))*step(5.5,sp)*.5),step(y,.36));c=mix(c,mix(So*.8,A,step(sp,2.5)),step(y,.10));{float l=abs(R.x)-(2.31+(R.z-.11)*.105),al=abs(l),tz=sst(.38,.46,R.z)*sst(1.42,1.34,R.z)*step(.45,y);vec3 lc=dot(U,vec3(.33))>.5&&sp<3.5?A:vec3(.95);if(abs(dot(lc-U,vec3(1)))<.4)lc=dot(U,vec3(.33))>.5?vec3(.12):vec3(.95);
 c*=1.-.45*tz*sst(.31,.28,al)*sst(.22,.25,al);float zz=abs(fract(R.z*5.2+l*(step(.5,fract(R.z*2.6))-.5)*1.1)-.5);c=mix(c,mix(U*.55,lc,sst(.30,.22,zz)),tz*sst(.25,.21,al));
 c*=1.-.40*sst(.030,.0,abs(y-.38))-.28*sst(.022,.0,abs(s-.33-.05*sin(y*4.)))*step(.4,y)-.25*sst(.02,.0,abs(s-.80))*step(.4,y);c*=1.-.35*step(1.44,R.z)*step(R.z,1.8)*step(.5,y)*sst(.16,.10,length(fract(vec2(l,R.z)*9.)-.5));if(y<.36)c*=1.-.18*step(.5,fract(s*26.))*step(y,.12);}}
else if(pt==5){float y=vU.x,s=vU.y;vec3 U=k4.rgb;c=U;""")
r("c=mix(c,vec3(.16,.085,.05),sst(.082,.072,a));","c=mix(c,LQ?k7.rgb:vec3(.16,.085,.05),sst(.082,.072,a));")
# ---- wider look sheet
r('"uSkin","uJer","uEye"','"uSkin","uJer","uInk","uEye"')
r("par:new Float32Array(HP_ROWS*6*4)","par:new Float32Array(HP_ROWS*18*4)");r("h.tk=ft(6,HP_ROWS);","h.tk=ft(18,HP_ROWS);h.ink=g.tex(lkInk());")
r("0,0,0,6,HP_ROWS,gl.RGBA","0,0,0,18,HP_ROWS,gl.RGBA",2)
r("T(4,h.jer,u.uJer);","T(4,h.jer,u.uJer);T(7,h.ink,u.uInk);")
r("i=r*24;d.set([...o.skin,","i=r*72;d.fill(0,i,i+72);d[i+24]=-1;if(o.x)d.set(o.x,i+24);d.set([...o.skin,")
i=s.index("function hpKits(g,A){");j=s.index("\n",i)
s=s[:i]+"""function hpKits(g,A){const h=g.hp;A.P.forEach((q,i)=>{const K=A.gk[q.team];hpPar(h,i,{cell:i,base:g3Hex(K.base),trim:g3Hex(K.trim),flag:0,fat:clamp((bodyOf(q.p).B.be-1)*.5+.02,-.02,.10),...lookPar(q.p,{...K,acc:lkAcc(q.team?A.o:A.u)})});});h.dirty=1;}
/* sleeves and tights match across a team */
function lkAcc(t){return ((t.id||0)*7+3)%4;}"""+s[j:]
r("if(o.bp&&q.p!==o.bp){q.p=o.bp;if(q.hp)q.hp.sp=null;}","if(o.bp&&q.p!==o.bp){q.p=o.bp;q.kit=1;if(q.hp)q.hp.sp=null;const t=o.cell===11?ARC.o:ARC.u,K=ARC.gk[o.cell===11?1:0];hpPar(h,r,{cell:-1,base:g3Hex(K.base),trim:g3Hex(K.trim),flag:0,fat:.02,...lookPar(o.bp,{...K,acc:lkAcc(t)})});}")
# older blocky players, avatars: same tones
r("skin:G3_SKIN[(id*7+3)%5],hair:G3_HAIR[(id*7+3)%5===0?2+id%2:id%2],hs:[0,1,2,0,3,4,1][id%7],beard:id%3===0,hb:id%5===1,slv:id%6===2,","skin:lookOf(q.p).sk,hair:lookOf(q.p).hair,hs:[4,0,0,1,2,2,1,1,1,0,1,3,3,1,3,1][lookOf(q.p).st],beard:[2,3,6].includes(lookOf(q.p).bd),hb:!!lookOf(q.p).hb,slv:lookOf(q.p).arm>0,")
# the crowd gets variety too
r("shoe:[.85,.85,.86],m1:u*1.4-.5,m2:((i*37)%10)/8-.5});","shoe:[.85,.85,.86],m1:u*1.4-.5,m2:((i*37)%10)/8-.5,lh:1,x:(()=>{const x=new Array(48).fill(0);x[0]=[11,3,15,13,1,12,6,15,2,13,15,10,8,14,0,15][i%16];x[1]=x[0]===15||x[0]===14?0:[0,1,0,3,0,0,2,0][i%8];x[2]=.8;x[4]=.16;x[5]=.09;x[6]=.05;return x;})()});")
r("sk=G3_SKIN[(i*3+(i>>2))%5],pants","sk=LKT[(i*4+(i>>2))%10],pants")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok looks")
