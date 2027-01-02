if(pt==3){float t9=clamp((12.0-p0.y)/5.1,0.,1.),sg=p0.x<0.?-1.:1.;vec2 d9=vec2(p0.x-sg*1.42,p0.z-.30);
float L9=max(length(d9),.01),o9=mix(.16,1.,smoothstep(-.75,.35,d9.x*sg/L9));p.xz+=d9/L9*o9*(.06*t9+.19*t9*t9);p.y-=.46*t9*t9*(1.-.6*vC);
p.z-=.20*exp(-p0.x*p0.x*5.)*smoothstep(.2,-.3,p0.z)*smoothstep(8.2,9.4,p0.y)*smoothstep(12.2,11.4,p0.y);}
else{float b9=exp(-(p0.y-13.05)*(p0.y-13.05)*2.2)*smoothstep(12.2,12.7,p0.y);vec2 o9=normalize(p0.xz-vec2(0.,.3)+vec2(1e-3));p.xz+=o9*(.13*b9+.05*smoothstep(16.5,13.5,p0.y));p.y-=.20*b9;}
