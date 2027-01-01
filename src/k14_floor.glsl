else if(uK==1){vec4 t=texture(uTex,vU);vec3 v=normalize(uEye-vW),rr=vec3(-v.x,v.y,-v.z);float f1=1.-max(v.y,0.),fr=f1*f1*f1*f1*f1,gn=texture(uN3,vec3(vW.x*.014,vW.z*.95,.1)).r*1.1+texture(uN3,vec3(vW.x*.05,vW.z*.27,.6)).r*.9-1.,SH=shd(vW,vec3(0,1,0),2.1);
/* lamps over the floor seen in the varnish: a hot core and a long soft streak toward you */
float g=0.,g2=0.;{vec2 h=vW.xz+rr.xz/max(rr.y,.12)*40.,vd=normalize(v.xz+vec2(1e-4)),q=(h-vec2(-2.,-13.))/vec2(18.,19.),f=(fract(q)-.5)*vec2(18.,19.);float a=dot(f,vd),p=dot(f,vec2(-vd.y,vd.x)),wv=.80+.34*gn,in_=smoothstep(-40.,-22.,h.y)*smoothstep(96.,78.,h.y)*smoothstep(-30.,-14.,h.x)*smoothstep(124.,108.,h.x),eg=(1.-smoothstep(6.,9.5,abs(f.y)))*(1.-smoothstep(6.,9.,abs(f.x)));g=exp(-(p*p/1.5+a*a/34.))*wv*in_*eg;g2=exp(-(p*p/9.+a*a/150.))*wv*in_*eg;}
/* the stands in the distance, the people up close */
float s=min(rr.x>0.?(112.-vW.x)/max(rr.x,1e-3):(-18.-vW.x)/min(rr.x,-1e-3),rr.z>0.?(66.-vW.z)/max(rr.z,1e-3):(-14.-vW.z)/min(rr.z,-1e-3)),hy=rr.y*s;vec3 ev=mix(vec3(dot(uH1,vec3(.333))),uH1,.45)*(.34*smoothstep(1.,6.,hy)*smoothstep(58.,20.,hy)+.05);
vec3 R=ev;float cv=0.;
if(uRs.z>.5){vec4 k9=uKM*vec4(vW.x,0.,vW.z,1.);vec2 uv=k9.xy/k9.w*.5+.5+vec2(gn*.0016,0.);float a0=textureLod(uRf,uv,1.5).a;vec4 m=textureLod(uRf,uv,mix(3.3,.35,clamp(a0*1.15,0.,1.)))*.6+textureLod(uRf,uv-vec2(0.,uRs.y*6.*(1.-a0)),mix(3.6,1.2,clamp(a0*1.15,0.,1.)))*.4;cv=clamp(m.a*2.2,0.,1.);R=ev*(1.-cv)+m.rgb;}
float vg=1.-.24*smoothstep(30.,78.,length((vW.xz-vec2(47,25))*vec2(.8,1.1))),K=.17+.62*fr;K*=.92+.08*gn;
vec3 fc=t.rgb*(.865+.125*t.rgb)*vg*(.975+.05*gn)*mix(vec3(.40,.39,.45),vec3(1.),SH);
o=vec4(fc*(1.-K*.78)+R*K*1.15+vec3(1.,.96,.88)*(g*(.25+.5*fr)+g2*(.085+.25*fr))*mix(.45,1.,SH)*(1.-.75*cv),1.);}
