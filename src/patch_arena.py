s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a); i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
rd=lambda f:open(f).read()
cut("const VS={gym:","/* ---------- court designer","".join(map(rd,["arena.js","arena2.js","arena3.js"])))
cut("function lkCrowd(g,A){","/* hand-made signs for the student section",rd("arena4.js"))
cut("/* hand-made signs for the student section","function lkCrowdDraw(","")
# seats, benches, concrete, metal deck, windows, coffers, suites, boards and stone
r("else if(m>3.5)o.rgb*=.75+.35*sin(vU.x*2.6)*sin(vU.x*.7+1.);","""else if(m>3.5&&m<4.5)o.rgb*=.75+.35*sin(vU.x*2.6)*sin(vU.x*.7+1.);
else if(m>4.5&&m<5.5){float fw=clamp(fwidth(vU.x)*1.6-.25,0.,1.),x=abs(fract(vU.x)-.5),y=vU.y,bk=step(x,.42)*step(length(max(vec2(x-.30,(y-.86)*.9),0.)),.13)*step(.34,y),lp=step(x,.42)*step(y,.30)*step(.06,y);float id=fract(sin(floor(vU.x)*12.98+floor(vW.y*3.)*4.1)*437.5);vec3 c=mix(o.rgb*.20,o.rgb*(.80+.25*y+.10*id),bk);c=mix(c,o.rgb*.60,lp);c=mix(c,o.rgb*.62,fw);o.rgb=c;}
else if(m>5.5&&m<6.5){float y=vU.y,g=fract(sin(floor(vU.x*.32)*7.13+floor(vW.y*3.)*3.7)*91.7);vec3 c=mix(o.rgb*.24,o.rgb*(.86+.22*g),smoothstep(.40,.48,y));c*=1.-.35*smoothstep(.93,1.,y);o.rgb=c;}
else if(m>6.5&&m<7.5){vec2 b=floor(vU*vec2(.16,.22));float n=fract(sin(dot(b,vec2(12.9,78.2)))*43758.5);vec2 f=fract(vU*vec2(.16,.22));o.rgb*=(.90+.14*n)*mix(.80,1.,step(.012,f.x)*step(.016,f.y));}
else if(m>7.5&&m<8.5){float w=clamp(fwidth(vU.x)*1.8,0.,1.);o.rgb*=mix(.80+.28*step(.5,fract(vU.x)),.94,w);}
else if(m>8.5&&m<9.5){vec2 f=fract(vU);float mu=step(.07,f.x)*step(.07,f.y);float n=fract(sin(dot(floor(vU),vec2(3.1,17.7)))*437.5);o.rgb=mix(vec3(.13,.13,.14),o.rgb*(.86+.22*n)*(1.02+.10*sin(vW.x*.09+vW.z*.07)),mu);}
else if(m>10.5&&m<11.5){vec2 f=abs(fract(vU)-.5)*2.;float e=max(f.x,f.y);o.rgb*=mix(.58+.18*(1.-f.y),1.12,smoothstep(.74,.80,e));}
else if(m>11.5&&m<12.5){vec2 f=fract(vec2(vU.x,vU.y));float id=fract(sin(floor(vU.x)*41.3)*937.1),in_=step(.05,f.x)*step(f.x,.95)*step(.14,f.y)*step(f.y,.92);vec3 c=o.rgb*(.34+.42*id)*(.75+.5*f.y);float hd=0.;for(int i=0;i<4;i++){float q=fract(sin(floor(vU.x)*7.7+float(i)*3.3)*51.3);hd=max(hd,step(length((f-vec2(.14+float(i)*.23+q*.06,.36))*vec2(2.6,1.)),.13)*step(.3,q));}hd=max(hd,step(f.y,.27)*step(.1,id));c=mix(c,vec3(.05,.05,.07),hd*.8);o.rgb=mix(vec3(.05,.055,.07),c,in_);}
else if(m>12.5&&m<13.5){float b=floor(vU.x*.9),n=fract(sin(b*12.9898)*43758.5);float g=sin(vU.y*1.3+n*40.+sin(vU.y*.31+n*9.)*3.)*.5+.5;o.rgb*=(.80+.26*n+.07*g)*mix(.55,1.,step(.05,fract(vU.x*.9)));}
else if(m>13.5){vec2 b=vU*vec2(.42,.62);b.x+=.5*mod(floor(b.y),2.)+.2*sin(floor(b.y)*3.);vec2 f=fract(b);float n=fract(sin(dot(floor(b),vec2(12.9,78.2)))*43758.5);o.rgb*=mix(.62,.78+n*.38,step(.05,f.x)*step(.07,f.y));}""")
r("else if(uK==5){o=vec4(texture(uTex,vU).rgb*1.15,1);}","else if(uK==5){o=vec4(texture(uTex,vU).rgb*1.15,1);}else if(uK==6){vec4 t=texture(uTex,vU);if(max(t.r,max(t.g,t.b))<.035&&abs(t.b-t.r)<.012&&t.r<.03)discard;o=vec4(t.rgb,1);}")
# fans' fingers were painted like their pants
r("if(fl>1.5&&(R.y<12.||","if(fl>1.5&&(R.y<12.&&ax<4.2||");r("c=fl>2.5&&R.y<12.?T:B;","c=fl>2.5&&R.y<12.&&ax<4.2?T:B;")
# the crowd sprites on their bigger sheet
r("vis=step(17.5,aK.x)*step(aK.x,19.5)","vis=step(47.5,aK.x)*step(aK.x,53.5)")
r("if(aK.x<47.5&&fract(ph*13.7)>.5)q.x=1.-q.x;vU=vec2((mod(c,8.)+q.x)/8.,(floor(c/8.)+aQ.y)/14.);","if(aK.x<71.5&&fract(ph*13.7)>.5)q.x=1.-q.x;vU=vec2((mod(c+.01,11.)-.01+q.x)/11.,(floor((c+.01)/11.)+aQ.y)/16.);")
r("float gone=step(fract(ph*97.31),uGo)*(1.-step(.01,aK.w));","float gone=max(step(fract(ph*97.31),uGo)*(1.-step(.01,aK.w)),1.-step(9.,distance(uEye.xz,aP.xz)));")
# draw the banners, forget the old sheet when the building changes
r("qp(2,g.led);DQ(g.lq);","qp(2,g.led);DQ(g.lq);if(g.arT){qp(6,g.arT);DQ(g.arQ);}")
r('''e=[m(80-u*5),6.5+u*1.4,34-u*8];c=[m(108),9.5,20];fv=.62;}''','''const Z9=A.gl.stuP,p9=Z9&&Z9.p,k9=Z9&&Z9.sd;if(p9&&(k9==="N"||k9==="E"||k9==="W")){const n9=k9==="N"?[0,1]:k9==="E"?[-1,0]:[1,0],t9=[-n9[1],n9[0]],D9=30-u*5,o9=9-u*15;e=[p9[0]+n9[0]*D9+t9[0]*o9,Math.max(6,p9[1]+1+u*1.4),p9[2]+n9[1]*D9+t9[1]*o9];c=[p9[0]+t9[0]*o9*.4,p9[1]+2.4,p9[2]+t9[1]*o9*.4];}else{e=[m(80-u*5),6.5+u*1.4,34-u*8];c=[m(108),9.5,20];}fv=.62;}''')
import re
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok arena")
