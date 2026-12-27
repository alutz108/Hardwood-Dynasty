# Heads: undo the setting that crushed the jaw, relax the eyes, real brows, a hairline, a mouth that isn't a frown, softer beards, less helmet
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- shape ----------
r("function pcSculpt(M,mesh){","""/* the "features" setting also pushed the whole head down half a hand while the chin stayed put. Keep the features, drop the push */
function hxFix(M,u,n){const v=new DataView(u.buffer,u.byteOffset),st=M.st,lo=M.lo,hi=M.hi,D9=M.ds/127,SS=(a,b,x)=>{const t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t);};for(let i=0;i<n;i++){const a=i*st,pt=u[a+6];let y=lo[1]+v.getUint16(a+2,true)/65535*(hi[1]-lo[1]);if(y<17.85)continue;
  const f=clamp((y-17.9)/.8,0,1);[0,1,2].forEach(j=>{let d=v.getInt8(a+28+j)*D9;if(j===1)d+=.578*f;v.setInt8(a+28+j,Math.round(clamp(d*1.25/D9,-127,127)));});
  let x=lo[0]+v.getUint16(a,true)/65535*(hi[0]-lo[0]),z=lo[2]+v.getUint16(a+4,true)/65535*(hi[2]-lo[2]);const ax=Math.abs(x),x0=x,y0=y,z0=z;
  if(pt===7)z-=.07;if(pt===0||pt===7){/* corners of the mouth up out of a frown, a little more chin and jaw */if(z>1.1&&y>18.4&&y<19.2){const e=(ax-.31)/.13,q=(y-18.74)/.17;y+=.036*Math.exp(-e*e-q*q);}
   if(pt===0){const ch=SS(.55,1.2,z)*SS(18.75,18.3,y)*SS(17.95,18.2,y);z+=.055*ch*SS(.45,.1,ax);y-=.05*ch;/* brow bone and cheeks a touch flatter */if(z>1.2&&y>19.72&&y<20.05)z-=.022*SS(19.72,19.82,y)*SS(20.05,19.92,y)*SS(.75,.4,ax);}}
  else if(pt===1&&z>.35){/* the front of the hair comes down to the hairline */const w=SS(.42,1.12,z)*SS(20.98,20.5,y);y-=.28*w;z+=.285*w;x+=Math.sign(x)*.05*w*SS(.4,.8,ax);}
  if(x!==x0)v.setUint16(a,Math.round(clamp((x-lo[0])/(hi[0]-lo[0]),0,1)*65535),true);if(y!==y0)v.setUint16(a+2,Math.round(clamp((y-lo[1])/(hi[1]-lo[1]),0,1)*65535),true);if(z!==z0)v.setUint16(a+4,Math.round(clamp((z-lo[2])/(hi[2]-lo[2]),0,1)*65535),true);}return u;}
function pcSculpt(M,mesh){hxFix(M,mesh,M.nv);""")
r("fcCat(D.mesh.subarray(0,M.nv*M.st),FCD.tv)","fcCat(D.mesh.subarray(0,M.nv*M.st),hxFix(M,Uint8Array.from(atob(FCD.tv),c=>c.charCodeAt(0)),FCD.tn))")
# ---------- hair: closer to the head ----------
r("ed=smoothstep(.20,.62,aU.x*20.);vec3 n0=n;n*=mix(.12,1.,ed);","ed=smoothstep(.20,.62,aU.x*20.);vec3 n0=n;n*=mix(.10,1.,ed)*(st>3.5&&st<5.5?.9:st>10.5?.58:.74);")
# ---------- what the face is doing ----------
r("clamp(bk>.02?bk:-.24+f.g*.34+(f.ey<-.08?-f.ey*.6:0)-(f.ey>.05?.10:0),-.34,1)","clamp(bk>.02?bk:.05+(i%5)*.022+f.g*.16+(f.ey<-.08?-f.ey*.5:0)-(f.ey>.05?.06:0),-.05,1)")
r("clamp(f.o,0,1),clamp(f.g,0,1),f.sw","clamp(f.o*.75,0,1),clamp(f.g*.6,0,1),f.sw")
r("let gr=0,op=.03+.05*tired","let gr=0,op=.0+.04*tired");r("op+=hv*.34*(","op+=hv*.20*(")
r("Math.sin(-z.fb/.16*Math.PI):-.15,.04,0","Math.sin(-z.fb/.16*Math.PI):.08,.0,0")
# ---------- paint ----------
r("float hd=k5.w>.5?sst(18.7,19.3,R.y)*sst(mix(.62,.86,sst(.7,1.1,R.z)),.30,dot(t,vec3(.33)))*(1.-sst(.9,1.2,R.z)*sst(20.02,19.9,R.y)):0.;t=mix(t,vec3(.88),hd);",
"""float ax9=abs(R.x),hd0=k5.w>.5?sst(18.7,19.3,R.y)*sst(mix(.62,.86,sst(.7,1.1,R.z)),.30,dot(t,vec3(.33)))*(1.-sst(.9,1.2,R.z)*sst(20.02,19.9,R.y)):0.,hd=hd0;
/* a hairline: across the forehead, back at the temples, down in front of the ear */if(k5.w>.5&&R.y>19.&&R.z>.55){float yb=mix(19.50,20.215,sst(.70,1.18,R.z))+.022*sst(.26,.60,ax9)*sst(1.1,1.3,R.z)+(n3(R*24.)-.5)*.05,hf=sst(-.030,.045,R.y-yb),w=sst(.58,.74,R.z);hd=mix(hd0,hf,w);t=mix(t,vec3(.93),w*(1.-hf)*sst(19.95,20.05,R.y));}
/* the painted-on eyebrows come off */t=mix(t,vec3(.93),sst(.95,1.15,R.z)*sst(19.70,19.75,R.y)*sst(20.12,20.06,R.y)*sst(.95,.80,ax9));if(k5.w>.5&&R.z<.80&&R.y>19.05){float er=length(vec2((R.z-.47)/.31,(R.y-19.33)/.42)),sc=sst(.95,1.06,er)*sst(19.10,19.42,R.y)*(1.-sst(.66,.80,R.z)*sst(19.75,19.60,R.y));hd=max(hd,sc);}t=mix(t,vec3(.88),max(hd,hd0*step(R.z,.62)));""")
r("c=mix(c,S*mix(vec3(.98,.66,.62),vec3(.86,.56,.53),lt)*.98,lp*.85);","c=mix(c,S*mix(vec3(.90,.70,.68),vec3(.90,.67,.63),lt),lp*.80);")
r("clamp(ck*(.26+.30*fb_.w)+jt*.45,0.,1.)","clamp(ck*(.10+.20*fb_.w)+jt*.35,0.,1.)")
r("if(dot(k3.rgb,vec3(.33))>.13&&R.y>19.66&&R.y<20.02&&R.z>.9)c=mix(c,k3.rgb*.9+c*.25,sst(.40,.18,dot(t,vec3(.33)))*.8);",
"""if(R.z>.9&&R.y>19.62&&R.y<20.08&&ax<.8){/* brows: lower, thicker by the nose, hair by hair */float vb=texelFetch(uK,ivec2(16,r),0).y,y9=19.815+.040*sst(.12,.42,ax)-.070*sst(.46,.70,ax),hw=mix(.041,.015,sst(.36,.68,ax))*(1.+vb*1.2),b=sst(hw+.016,hw-.014,abs(R.y-y9))*sst(.095,.21,ax)*sst(.70,.60,ax)*(.62+.55*n3(vec3(R.x*90.+R.y*50.,R.y*34.,3.)));c=mix(c,mix(k3.rgb*.72,c*.30,.30),clamp(b,0.,1.)*.80);gl*=1.-b*.5;}""")
r("gt=sst(.42,.32,x)*sst(18.62,18.52,y)*sst(18.05,18.2,y)*sst(1.2,1.4,R.z)+sst(.30,.36,x)*sst(.46,.40,x)*sst(18.4,18.5,y)*sst(19.0,18.9,y)*sst(1.3,1.5,R.z)","gt=sst(1.12,.80,length(vec2(x/.41,(y-18.64)/.43)))*sst(18.05,18.22,y)*sst(1.12,1.38,R.z)")
r("clamp(mix(m*.62,cv,.55)*k6.z,0.,1.)","clamp(mix(m*.74,cv,.30)*k6.z*.94,0.,1.)")
r("c=vec3(.80,.77,.74);c=mix(c,vec3(.74,.50,.46),sst(.10,.17,abs(vU.x))*.45);","c=vec3(.66,.635,.61);c=mix(c,vec3(.60,.42,.39),sst(.10,.17,abs(vU.x))*.45);")
r("c=mix(c,I*.28,sst(.084,.078,a));","c=mix(c,I*.28,sst(.094,.087,a));")
r("c=mix(c,I*(.7+.9*n3(vec3(atan(e.y,e.x)*5.,a*40.,1.)))*(1.+.8*sst(.0,-.06,e.y)),sst(.074,.066,a));","c=mix(c,I*(.6+.6*n3(vec3(atan(e.y,e.x)*5.,a*40.,1.)))*(1.+.4*sst(.0,-.06,e.y)),sst(.083,.074,a));")
r("c*vec3(.97,.90,.84),smoothstep(.35,.85,lu)","c*vec3(.965,.925,.885),smoothstep(.35,.85,lu)")
# ---------- who has what ----------
r("{0:5,1:9,2:14,3:12,4:7,5:6,6:13,7:11,8:9,9:7,10:7}:f===\"b\"?{0:2,1:11,11:22,12:21,13:15,10:13,14:6,15:7}:{1:10,2:6,10:23,11:14,12:11,13:7,3:7,6:7,9:4,14:3,15:6,8:2}","{0:4,1:17,2:17,3:17,4:4,5:4,6:14,7:8,8:7,9:8,10:9}:f===\"b\"?{0:1,1:16,11:36,12:13,13:3,10:26,14:1,15:3}:{1:15,2:9,10:27,11:18,12:6,13:2,3:9,6:7,9:4,14:1,15:2,8:2}")
r("bd=+W({0:30,1:24,2:13,3:12,4:6,5:6,6:5,7:4})","bd=+W({0:46,1:22,2:9,3:9,4:5,5:4,6:2,7:3})")
r("nl:r(-.05,.11),nw:r(-.22,.25)","nl:r(-.05,.07),nw:r(-.20,.18)")
r("[[.20,.38,.55],[.25,.42,.30],[.22,.12,.06],[.30,.34,.38],[.16,.085,.05]]","[[.20,.28,.36],[.21,.24,.15],[.22,.12,.06],[.24,.27,.29],[.16,.085,.05],[.17,.10,.05]]")
r("else c=mix(c,c*.82,hd*.35);","else c=mix(c,c*.82,hd*.35);if(k6.x>.5){sk*=1.-hd*.85;gl*=1.-hd*.8;}")
r("vec3(1.12,.86,.83),lt),clamp(ck","vec3(1.07,.92,.90),lt),clamp(ck")
r("[[.95,.78,.66],[.91,.72,.58],[.86,.66,.50]","[[.90,.755,.655],[.87,.71,.585],[.83,.65,.505]")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok heads")
