import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("function hpUpload(g){");s=s[:i]+open("cloth.js").read()+s[i:]
# --- two more settings per player: how each leg of the shorts is hanging
r("par:new Float32Array(HP_ROWS*22*4)","par:new Float32Array(HP_ROWS*24*4)")
r("h.tk=ft(22,HP_ROWS)","h.tk=ft(24,HP_ROWS)")
r("gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,22,HP_ROWS","gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,24,HP_ROWS",2)
r("const d=h.par,i=r*88;d.fill(0,i,i+88);","const d=h.par,i=r*96;d.fill(0,i,i+96);")
r("function hpUpload(g){const gl=g.gl,h=g.hp;","function hpUpload(g){const gl=g.gl,h=g.hp;clTick(g);")
# --- shape: a jersey that hangs and blouses over the waistband, shorts with room in them
r("p+=n*k3.w*lm*smoothstep(18.4,17.4,p.y);","""p+=n*k3.w*lm*smoothstep(18.4,17.4,p.y);float hem=0.;
if(pt==2){float y=p0.y,t=smoothstep(16.8,13.4,y),tuck=smoothstep(12.40,13.0,y),bl=exp(-(y-13.30)*(y-13.30)*2.4),th=atan(p0.x,p0.z-.3),sd=abs(sin(th));
 p+=n*tuck*(.035+.13*t+.17*bl*(.8+.2*sin(th*5.+1.)));p.xz+=n.xz*tuck*t*.05*sin(th*9.+y*.8+sin(y*1.3)*1.2)*(.4+.6*sd);p.y-=.13*bl*tuck;}
if((pt==2||pt==3)&&p0.z<0.)p.z-=(pt==2?.26:.20)*exp(-p0.x*p0.x*7.)*smoothstep(14.8,13.6,p0.y)*smoothstep(10.2,11.2,p0.y);
if(pt==3){float t=clamp((12.0-p0.y)/5.2,0.,1.),sg=p0.x<0.?-1.:1.;vec2 d=vec2(p0.x-sg*1.42,p0.z-.30);float L=length(d),inr=mix(.10,1.,smoothstep(-.75,.35,d.x*sg/max(L,.01))),a=atan(d.x*sg,d.y);vec2 u=d/max(L,.01);
 p.xz+=u*inr*(.10*t+.44*t*t+.075*t*sin(a*7.+sg*1.3+sin(p0.y*.9)*.7)*smoothstep(.25,.8,t));p.y-=.42*t*t;hem=t*t*inr;n=normalize(n+vec3(u.x,.0,u.y)*.10*t+vec3(0.,-.10*t,0.));}""")
r("vW=q;if(uMode==1)","if(pt==3)q+=texelFetch(uK,ivec2(p0.x>0.?22:23,r),0).xyz*(hem*1.35);vW=q;if(uMode==1)")
# --- folds: hanging pleats, pull lines from the shoulder, bunching at the waist. They catch light and hold shade
r("else if(pt==2||pt==3){float F=uHQ>.5?n3(vec3(R.x*1.3+R.z*1.1,R.y*.42,R.z*1.3))*.34+n3(vec3(R.x*2.6,R.y*.9+R.x*.6,R.z*2.4))*.13:0.;gl=.07;",
"""else if(pt==2||pt==3){float F=0.,cv=1.;gl=.07;if(uHQ>.5){float w=n3(R*.55)*2.2;
 if(pt==2){float t=sst(16.8,13.2,R.y),wb=exp(-(R.y-12.95)*(R.y-12.95)*1.7),sd=sst(.6,1.7,abs(R.x));float dg=n3(vec3(abs(R.x)*1.5-R.y*.75+w,R.y*.35+R.z*.4,R.z*1.1)),vt=n3(vec3(R.x*1.9+w*.6,R.y*.30,R.z*1.9+7.)),hz=n3(vec3(R.x*.8+w,R.y*3.0+abs(R.x)*.7,R.z*.8));
  F=dg*mix(.16,.42,t)*mix(.65,1.15,sd)+vt*.26*t+hz*.30*wb;cv=mix(1.,.70+.42*(dg*.55+vt*.45),mix(.35,.85,t))*mix(1.,.74+.44*hz,wb);}
 else{float t=clamp((12.-R.y)/5.2,0.,1.),sg=R.x<0.?-1.:1.,a=atan((R.x-sg*1.42)*sg,R.z-.30),pl=.5+.5*sin(a*7.+sg*1.3+sin(R.y*.9)*.7+w*.5),dg=n3(vec3(R.x*1.2+R.y*.65*sg+w,R.y*.55,R.z*1.3)),fn=n3(vec3(R.x*2.8+w,R.y*.7,R.z*2.8)),wb=exp(-(R.y-11.7)*(R.y-11.7)*5.);
  F=dg*.62+pl*.20*sst(.2,.8,t)+fn*.22;cv=mix(1.,.70+.50*(dg*.60+pl*.18*t+fn*.24),.85);cv*=mix(1.,.80,sst(.55,.0,(R.x-sg*1.0)*sg)*sst(.2,.9,t));}}""")
r("bm=F;}\n else if(LQ&&fl<.5)","bm=F;c*=cv;}\n else if(LQ&&fl<.5)")
r("c=mix(c,k21.rgb,sst(.62,.58,vU.y));bm=F*1.5;}","c=mix(c,k21.rgb,sst(.62,.58,vU.y));bm=F;c*=cv;}")
r("c=mix(c,T,sst(.62,.58,vU.y));}bm=F*1.5;}","c=mix(c,T,sst(.62,.58,vU.y));}bm=F;c*=cv;}")
# --- light: bright rig overhead, warm bounce off the wood, edge lights from both ends of the building
a=s.index("vec3 l1=normalize(vec3(-.25,.9,.5)),l2=normalize(vec3(.6,.5,.35));float d1=dot(n,l1),k=max(mix(d1,d1*.75+.25,sk*.6),0.)");b=s.index("if(uMode==1)z*=exp(-abs(vW.y)*.16);o=vec4(z,1);}`;\nconst HP_ROWS",a)
s=s[:a]+"""vec3 l1=normalize(vec3(-.25,.9,.5)),l2=normalize(vec3(.6,.5,.35));float d1=dot(n,l1),k=max(mix(d1,d1*.72+.28,sk*.7),0.),kk=max(dot(n,l2)*.85+.15,0.),nv=max(dot(n,v),0.),up=n.y*.5+.5,cth=pt==2||pt==3?1.:0.;
float SH=uMode==0?shd(vW,n,1.):1.;k*=mix(.34,1.,SH);kk*=mix(.78,1.,SH);
/* darker skin keeps its detail: lift the low end, leave the light end alone */
if(sk>.5){float lu=dot(c,vec3(.33));c=mix(pow(c,vec3(.84))*1.03,c*vec3(.97,.90,.84),smoothstep(.35,.85,lu));}
float gd=smoothstep(7.5,.3,vW.y);vec3 am=mix(mix(vec3(.40,.30,.21),vec3(.37,.335,.30),cth)*(.82+.45*gd),vec3(.36,.39,.47),sst(.12,.85,up))*mix(.84,1.,SH);
vec3 li=am+vec3(.98,.93,.84)*k+vec3(.25,.27,.33)*kk;li=mix(li,li*vec3(.80,.84,.90),sk);li+=sk*vec3(.13,.042,.02)*(1.-abs(d1))*mix(.6,1.,SH);
vec3 hv=normalize(l1+v),h2=normalize(l2+v),rf=reflect(-v,n);float fr=pow(1.-nv,4.),wet=1.+max(uHQ-1.,0.)*1.6;
float sp=pow(max(dot(n,hv),0.),sk>.5?24.:pt==5?48.:pt==6?220.:12.)*gl*mix(.35,1.,SH)*(sk>.5?.95*wet:1.);
float sq=sk*(pow(max(dot(n,h2),0.),34.)*.13*wet+pow(max(dot(n,hv),0.),7.)*.055);
/* the light rig reflected in skin, shoes and eyes: rows of lamps, not one dot */
float rg=sst(.30,.92,rf.y)*(.62+.38*sin(rf.x*9.+1.)*sin(rf.z*7.));float ev=rg*(.045+.42*fr)*(sk>.5?.62*wet:pt==5?1.3:pt==6?2.:.28)*mix(.6,1.,SH);
/* edge light on whichever side faces the ends of the floor */
float ed=pow(1.-nv,2.7)*(sst(.15,.85,abs(n.x))*.75+.35*up)*sst(-.55,.25,n.y);vec3 rim=vec3(.80,.90,1.05)*ed*(sk>.5?.34:.40)*(.30+.70*max(c.r,max(c.g,c.b)))*mix(.7,1.,SH);
/* soft fuzz along the cloth */rim+=cth*c*pow(1.-nv,2.)*.20;
vec3 z=c*li+sp+sq+ev*vec3(1.,.97,.92)+rim;z=mix(z,1.-exp(-z*1.50),smoothstep(.60,1.15,max(z.r,max(z.g,z.b)))*.80);"""+s[b:]
# --- laptops: High never draws more dots than it needs to, and the text layer stays sharp
r("const w=Math.round(cw*dpr*g.sc),h=Math.round(chh*dpr*g.sc);","const px9=Math.min(1,Math.sqrt((g.hq?2.9e6:2.1e6)/(cw*chh*dpr*dpr))),w=Math.round(cw*dpr*g.sc*px9),h=Math.round(chh*dpr*g.sc*px9);")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok gfx")
