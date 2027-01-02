else if(uK==9){o=vec4(vC.rgb*.92,exp(-max(vW.y,0.)*.24));}
else if(uK==1){vec4 t=texture(uTex,vU);vec3 v=normalize(uEye-vW),rr=vec3(-v.x,v.y,-v.z);float f1=1.-max(v.y,0.),fr=f1*f1*f1*f1*f1,gn=texture(uN3,vec3(vW.x*.014,vW.z*.95,.1)).r*1.1+texture(uN3,vec3(vW.x*.05,vW.z*.27,.6)).r*.9-1.,SH=shd(vW,vec3(0,1,0),2.1);
/* what is wood and what is paint. Wood goes golden and shows its strips: long pale and dark runs, then each board a shade off the next. Paint is flat, and lets a little of the grain through */
vec3 c0=t.rgb;float mx=max(c0.r,max(c0.g,c0.b)),mn=min(c0.r,min(c0.g,c0.b)),st=(mx-mn)/max(mx,.02),wd=smoothstep(.07,.17,st)*smoothstep(.78,.64,st)*smoothstep(.015,.06,c0.r-c0.g)*smoothstep(.02,.09,c0.g-c0.b)*smoothstep(.22,.42,mx);
float fw=max(fwidth(vW.z),.5*fwidth(vW.x)*.2),rw=floor(vW.z/.1875),h1=fract(sin(rw*12.9898)*43758.5),bx=floor(vW.x/5.2+h1*9.),h2=fract(sin(rw*78.233+bx*37.719)*43758.5),bd=(h2-.5)*smoothstep(.30,.09,fw);
float s1=texture(uN3,vec3(vW.x*.0035,vW.z*.050,.33)).r-.5,s2=texture(uN3,vec3(vW.x*.0095,vW.z*.150,.71)).r-.5,gr=s1*.15*smoothstep(1.3,.3,fw)+s2*.14*smoothstep(.55,.12,fw)+bd*.13+gn*.05*smoothstep(.30,.08,fw);
float l0=dot(c0,vec3(.3,.59,.11));c0=mix(mix(c0,vec3(l0),.16*smoothstep(.3,.8,st))*vec3(1.,.985,.945)+.040*(1.-l0),c0*vec3(.965,.885,.690),wd)*(1.+gr*mix(.34,1.,wd));c0=mix(c0,c0*vec3(1.02,1.,.93),clamp(-gr*5.,0.,1.)*wd);
/* lamps over the floor seen in the varnish: wide and soft, no hot spots */
float g=0.,g2=0.;{vec2 h=vW.xz+rr.xz/max(rr.y,.12)*40.,vd=normalize(v.xz+vec2(1e-4)),q=(h-vec2(-2.,-13.))/vec2(18.,19.),f=(fract(q)-.5)*vec2(18.,19.);float a=dot(f,vd),p=dot(f,vec2(-vd.y,vd.x)),wv=.86+.30*gn,in_=smoothstep(-40.,-22.,h.y)*smoothstep(96.,78.,h.y)*smoothstep(-30.,-14.,h.x)*smoothstep(124.,108.,h.x),eg=(1.-smoothstep(5.,9.5,abs(f.y)))*(1.-smoothstep(5.,9.,abs(f.x)));g=exp(-(p*p/3.2+a*a/46.))*wv*in_*eg;g2=exp(-(p*p/16.+a*a/190.))*wv*in_*eg;}
/* the stands in the distance, the people up close */
float s=min(rr.x>0.?(112.-vW.x)/max(rr.x,1e-3):(-18.-vW.x)/min(rr.x,-1e-3),rr.z>0.?(66.-vW.z)/max(rr.z,1e-3):(-14.-vW.z)/min(rr.z,-1e-3)),hy=rr.y*s;vec3 ev=mix(vec3(dot(uH1,vec3(.333))),uH1,.35)*(.34*smoothstep(1.,6.,hy)*smoothstep(58.,20.,hy)+.05);
vec3 R=ev;float cv=0.;
if(uRs.z>.5){vec4 k9=uKM*vec4(vW.x,0.,vW.z,1.);vec2 uv=k9.xy/k9.w*.5+.5+vec2(gn*.0016,0.);float a0=textureLod(uRf,uv,1.5).a;vec4 m=textureLod(uRf,uv,mix(3.4,.6,clamp(a0*1.15,0.,1.)))*.6+textureLod(uRf,uv-vec2(0.,uRs.y*6.*(1.-a0)),mix(3.7,1.5,clamp(a0*1.15,0.,1.)))*.4;cv=clamp(m.a*2.2,0.,1.);R=ev*(1.-cv)+m.rgb;}
float vg=1.-.16*smoothstep(34.,82.,length((vW.xz-vec2(47,25))*vec2(.8,1.1))),K=.125+.60*fr;
vec3 fc=c0*(.90+.10*c0)*vg*mix(vec3(.50,.465,.45),vec3(1.),SH);
o=vec4(fc*(1.-K*.72)+R*K*1.10+vec3(.84,.92,1.06)*(g*(.016+.30*fr)+g2*(.020+.20*fr))*mix(.45,1.,SH)*(1.-.75*cv),1.);}
