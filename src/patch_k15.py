# v166: closer to the 2K14 picture. Golden hardwood with planks you can see, paint that looks like paint, cloth that hangs, men who stand like men at the line, a real basket stand
import os
F=os.environ.get("HF","index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
def sub(name,pairs):
    global s
    i=s.index("const "+name+"=`");j=s.index("}`;",i);P=s[i:j]
    for a,b in pairs:
        assert P.count(a)==1,(name,P.count(a),a[:110]);P=P.replace(a,b)
    s=s[:i]+P+s[j:]
# ---------- the floor
i=s.index("else if(uK==1){vec4 t=texture(uTex,vU);vec3 v=normalize(uEye-vW)");j=s.index("else if(uK==8){",i)
s=s[:i]+open("k15_floor.glsl").read().strip()+"\n"+s[j:]
# ---------- the finished picture: strong colors settle down, the way they do under real lamps
r("c=mix(vec3(l),c,1.0);c=mix(c,c*c*(3.-2.*c),.30);","{float hi=max(c.r,max(c.g,c.b)),lo=min(c.r,min(c.g,c.b)),st=(hi-lo)/max(hi,.02);c=mix(c,vec3(l)*vec3(1.02,1.,.97),(.10+.20*smoothstep(.45,.95,st))*smoothstep(.0,.30,c.b-c.r+.16));}c=mix(c,c*c*(3.-2.*c),.24);",2)
# ---------- cloth: white that isn't burnt out, so the folds show
sub("HP_FS",[
 ("a=mix(a,mix(vec3(lu),a,.86)*vec3(.78,.70,.74),w);}","a=mix(a,mix(vec3(lu),a,.96)*vec3(.82,.715,.66),w);}"),
 ("else if(cth>.5)a=pow(c,vec3(1.78))*.80;","else if(cth>.5){float lc=dot(c,vec3(.3,.59,.11));a=mix(vec3(lc),c,.94);a=pow(a,vec3(1.72))*mix(.86,.52,sst(.45,.92,lc));}"),
 ("vec2 e=(t.rg*2.-1.)*(pt==2?mix(1.45,.80,w):mix(1.5,1.1,w));","vec2 e=(t.rg*2.-1.)*(pt==2?mix(1.25,.80,w):mix(1.02,.95,w));e/=1.+.85*length(e);"),
 ("nr=normalize(tt*e.x+vec3(0.,1.,0.)*e.y+rr*nz);return t;}","if(pt==3){/* shorts hang from the hips as one piece of cloth, and only turn into two legs near the hem */float sg=R.x<0.?-1.:1.,a2=atan(R.x-sg*mix(.10,.86,smoothstep(10.6,7.6,R.y)),(R.z-.30)*1.25);rr=vec3(sin(a2),0.,cos(a2));tt=vec3(cos(a2),0.,-sin(a2));}nr=normalize(tt*e.x+vec3(0.,1.,0.)*e.y+rr*nz);return t;}"),
 ("ao=q9.b*mix(1.,q9.b,.55);","ao=mix(1.,q9.b*mix(1.,q9.b,.55),pt==3?.55:.62);ao=max(ao,.66);"),
])
# ---------- lettering that stays sharp across the floor
for a in("dFdx(R.x)*.0595","dFdx(R.y)*.135","dFdy(R.x)*.0595","dFdy(R.y)*.135","dFdx(R.x)*.0735","dFdx(R.y)*.167","dFdy(R.x)*.0735","dFdy(R.y)*.167"):r(a+"*uJg",a+"*.6*uJg")
# ---------- shorts that flare and hang to the knee, a jersey that spills over the waistband
sub("HP_VS",[
 ("p+=aD*uCS+aE*uCS*vC;}","p+=aD*uCS+aE*uCS*vC;"+open("k15_vs.glsl").read().strip().replace("\n","")+"}"),
])
# ---------- names and numbers a size smaller, like the real thing
r('kText(c,q.p.ln.toUpperCase(),1536,250,372,84,','kText(c,q.p.ln.toUpperCase(),1536,262,330,66,',2)
r('kText(c,n,1536,K.nb?430:480,400,330,K.n,K.num,K.ol,0);});});','kText(c,n,1536,K.nb?430:472,350,286,K.n,K.num,K.ol,0);});});')
# ---------- at the line
r("if(A.ft)return A.ft.q!==q&&!A.ball.shot&&!A.ball.free&&(A.ft.lane.indexOf(q)<0||A.ft.ph===\"set\"&&A.ft.w<.4)&&sp<2.4;","if(A.ft)return ftEasy(q)&&sp<2.4;")
r("function ddLife(q,o,dt,H,sp){",open("k15.js").read()+"function ddLife(q,o,dt,H,sp){")
r("else if(q.fy9&&q.fy9.t<q.fy9.T&&q.z<=0)mtPassPose(q,o,H,dt);","else if(ftEasy(q)&&sp<2.4){o.set=\"free\";o.rdy=0;o.look=ftLook(q);}\n   else if(q.fy9&&q.fy9.t<q.fy9.T&&q.z<=0)mtPassPose(q,o,H,dt);")
# ---------- the basket stand
r("g3Add(g,[x+d*12,.5,25],1.15,[x+d*9.4,.7,25],1.0,tc,-1,[0,0,1],.5);g3Add(g,[x+d*11,1,25],.48,[x+d*8.6,9.6,25],.40,tc,-1);g3Add(g,[x+d*8.6,9.6,25],.3,[x+d*1.9,11.5,25],.2,gr,150);g3Add(g,[x+d*10.6,4,25],.2,[x+d*1.9,10.2,25],.15,gr,150);","g3Add(g,[x+d*5.2,11.15,25],.07,[x+d*1.42,12.45,23.0],.055,gr,150);g3Add(g,[x+d*5.2,11.15,25],.07,[x+d*1.42,12.45,27.0],.055,gr,150);g3Add(g,[x+d*4.4,10.5,25],.07,[x+d*1.42,9.35,23.2],.055,gr,150);g3Add(g,[x+d*4.4,10.5,25],.07,[x+d*1.42,9.35,26.8],.055,gr,150);[22,28].forEach(z=>g3Add(g,[x+d*1.3,9.15,z],.12,[x+d*1.3,10.25,z],.12,tc,-1));")
r("i?.06:.13,b,i?.06:.13,i?c:tc,-1));","i?.085:.17,b,i?.085:.17,i?c:tc,-1));")
r(" g.stat=flush();\n"," g.stat=flush();g.sd9=[0,1].map(i=>{kStand(g,Q,hc,i);return flush();});\n")
r("DQ(g.stat);if(top){DQ(g.sth);","DQ(g.stat);if(g.sd9)[0,1].forEach(i=>{if(!(g.hd9&&g.hd9[i])&&!(A.show&&A.show.nt))DQ(g.sd9[i]);});if(top){DQ(g.sth);")
r("qp(8,g.led);DQ(g.lq);g.vp=vp;","qp(8,g.led);DQ(g.lq);if(g.sd9){qp(9);[0,1].forEach(i=>{if(!(g.hd9&&g.hd9[i]))DQ(g.sd9[i]);});}g.vp=vp;")
# ---------- the crowd: a third of them in school colors, the rest in what people wear, and lit well enough to see
r("W0=[[.93,.93,.92],[.10,.11,.14],[.45,.47,.52],[.16,.22,.40],[.35,.32,.28],[.62,.20,.18]],PT=[[.10,.12,.20],[.16,.17,.20],[.32,.29,.24],[.08,.08,.09]]","W0=[[.84,.83,.80],[.13,.135,.15],[.46,.47,.50],[.20,.25,.36],[.44,.38,.30],[.45,.19,.18],[.30,.31,.34],[.62,.60,.55],[.24,.30,.26],[.40,.50,.62],[.19,.17,.17]],PT=[[.17,.22,.33],[.16,.17,.20],[.44,.39,.31],[.11,.11,.12]]")
r("if(k===0)o.col=i<13?h1:i<20?(neu&&i>=17?g3Hex(A.o.c1):h2):W0[i%6];","if(k===0)o.col=i<9?h1:i<14?(neu&&i>=11?g3Hex(A.o.c1):h2):W0[(i*5)%11];")
r("/* theme night: nearly everybody, the students and the band */if(TH){","if(k<3&&o.col){const l8=dot3(o.col);o.col=o.col.map(x=>(x*.93+l8*.07)*(.74+.24*((i*.37)%1))+.015);}/* theme night: nearly everybody, the students and the band */if(TH){")
r("c=mix(vec3(l9),c,.86);","c=mix(vec3(l9),c,.90);")
r("clamp(g.dimv*1.05+.10+g.ex*.18,.45,1.15)*1.16","clamp(g.dimv*1.05+.10+g.ex*.18,.45,1.0)*1.42")
r("o.sit=false;o.fat=.05+u*.18;}","o.sit=false;o.fat=.05+u*.18;if(!TH&&wr!=='stripe'&&i%5===3)o.col=[[.84,.83,.80],[.46,.47,.50],[.13,.135,.15],[.62,.60,.55]][(i/5|0)%4];}")
# ---------- a thinner ring under the man you control
r("else if(uK==3){float r=length(vU*2.-1.),a=smoothstep(.70,.78,r)*(1.-smoothstep(.92,1.,r))+.18*(1.-smoothstep(.6,.8,r));o=vec4(vC.rgb,vC.a*a);}","else if(uK==3){float r=length(vU*2.-1.),a=smoothstep(.83,.87,r)*(1.-smoothstep(.95,.985,r))*1.25+.30*smoothstep(.45,.85,r)*(1.-smoothstep(.85,.90,r));o=vec4(vC.rgb,vC.a*a);}")
open(F,"w").write(s);print("k15 ok",len(s))
