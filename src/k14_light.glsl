/* four banks of lamps hang over the floor: one straight above the near side that throws the shadow, one behind the camera's right, two over the far stands. Everything here is added up as real light and bent to the screen once at the end */
vec3 l1=normalize(vec3(-.34,.84,.42));const mat4x3 LM=mat4x3(vec3(-.34,.84,.42),vec3(.62,.60,.50),vec3(-.58,.56,-.59),vec3(.66,.50,-.56));
float cth=pt==2||pt==3||pt==0&&fl>2.5&&sk<.5?1.:0.,nv=max(dot(n,v),0.),up=n.y*.5+.5;
float SH=uMode==0?shd(vW+n*.14,n,1.):1.;if((pt==0||pt==1||pt==6||pt==7)&&R.y>18.3)SH=mix(SH,1.,.35);
if(sk>.5){float lu=dot(c,vec3(.33));c=mix(pow(c,vec3(.86)),c,smoothstep(.35,.85,lu));}
vec3 a=c*c;if(sk>.5){float lu=dot(a,vec3(.33)),w=smoothstep(.10,.50,lu);a=mix(a,mix(vec3(lu),a,.86)*vec3(.78,.70,.74),w);}else if(cth>.5)a=pow(c,vec3(1.78))*.80;else if(pt==1||pt==0&&sk<.5&&R.y>18.4&&fl<.5)a=pow(c,vec3(1.62))*mix(vec3(.8),vec3(.62,.66,.74),sst(.10,.35,c.r-c.b));float gd=smoothstep(8.5,.3,vW.y);
vec4 d4=n*LM,lv=v*LM,nl=max(mix(d4,d4*.80+.20,sk*.6+cth*.25),0.),sh4=vec4(mix(.10,1.,SH),mix(.72,1.,SH),mix(.80,1.,SH),mix(.80,1.,SH));
vec3 W1=vec3(1.00,.955,.88)*2.05,W2=vec3(.90,.95,1.05)*.34,W3=vec3(1.,.97,.92)*.34,W4=vec3(.94,.97,1.04)*.30;
float oc=ao*mix(1.,ao,.6);
/* skin lets red light leak past the edge of a shadow */vec3 D=W1*nl.x*sh4.x+W2*nl.y*sh4.y+W3*nl.z*sh4.z+W4*nl.w*sh4.w;if(sk>.5){float e9=max(d4.x*.70+.30,0.);D+=vec3(.30,.075,.035)*(e9-max(d4.x,0.))*mix(.35,1.,SH);}
/* the dark roof above, the lit floor below */vec3 am=mix(mix(uGl*uGl,vec3(dot(uGl*uGl,vec3(.3,.59,.11))),cth*.65)*(.22+.55*gd),vec3(.100,.112,.140),sst(.10,.90,up))*mix(.72,1.,SH);
vec3 li=(D*mix(1.,ao,.72)+am*oc);
vec4 nh=clamp((d4+nv)/sqrt(2.+2.*clamp(lv,-.96,1.)),0.,1.);float wet=sk>.5?.75+(LQ?swt:max(uHQ-1.,0.))*1.5:1.,f1=1.-nv,f5=f1*f1*f1*f1*f1;
float pw=sk>.5?mix(22.,38.,clamp(wet-.7,0.,1.)):pt==5?60.:pt==6?240.:cth>.5?(pt==3?15.:10.):14.;vec4 sl=max(d4,0.)*sh4;
vec4 s1=pow(nh,vec4(pw))*(pw+8.)*.04;float F0=sk>.5?.052*wet:pt==5?.05:pt==6?.06:cth>.5?(pt==3?.040:.026):gl*.22;
vec3 sp=(W1*s1.x*sl.x+W2*s1.y*sl.y*1.5+W3*s1.z*sl.z*1.7+W4*s1.w*sl.w*1.7)*(F0+(1.-F0)*f5*.35)*mix(.35,1.,ao)*clamp(gl*6.,.35,1.6);
if(sk>.5){/* the broad, soft sheen under the tight one */vec4 s2=nh*nh;s2=s2*s2*s2*nh*.55;sp+=(W1*s2.x*sl.x+W2*s2.y*sl.y+W3*s2.z*sl.z+W4*s2.w*sl.w)*.034*wet*mix(.5,1.,ao);}
/* rows of lamps caught in wet skin, shoes and eyes */
vec3 rf=reflect(-v,n);float rg=sst(.35,.95,rf.y)*(.55+.45*sin(rf.x*11.+1.)*sin(rf.z*9.));sp+=vec3(1.,.97,.92)*rg*(.03+.55*f5)*(sk>.5?.34*wet:pt==5?.9:pt==6?2.2:.10)*mix(.45,1.,SH);
if(sk>.5&&swt>.25&&uHQ>.5&&uMode==0){float z1=sst(17.2,18.2,R.y)+.55*sst(15.4,16.8,R.y)+.35;float q=n3(R*vec3(52.,36.,52.)),q2=n3(R*vec3(95.,70.,95.)+9.);float bd=(sst(.84,.93,q)*.6+sst(.82,.92,q2))*.42;sp+=bd*z1*(swt-.2)*(pow(nh.x,9.)*.8+pow(nh.y,9.)*.3+.02)*mix(.4,1.,SH);}
/* light from the far stands catching his edge, and the fuzz on cloth */
float ed=f1*f1*f1*(sst(.1,.9,abs(n.x))*.6+.5*up)*sst(-.55,.25,n.y);vec3 rim=vec3(.80,.88,1.)*ed*(sk>.5?.22:.20)*(.25+.75*max(a.r,max(a.g,a.b)))*mix(.6,1.,SH)+cth*a*f1*f1*.24;
vec3 z=(a*li+sp+rim)*.60;
/* film: deep darks, no burnt whites */z=z*(2.51*z+.03)/(z*(2.43*z+.59)+.14);z=sqrt(clamp(z,0.,1.));{float L9=dot(z,vec3(.30,.59,.11));z=mix(vec3(L9),z,sk>.5?.96:.97);}
if(uMode==1)z*=exp(-abs(vW.y)*.16);o=vec4(z,1);
