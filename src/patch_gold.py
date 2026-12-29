# Gold and yellow cloth leans warm in the shade like the real fabric, instead of going olive
s=open("index_fo.html").read()
a="li=mix(li,li*vec3(.80,.84,.90),sk);"
assert s.count(a)==1
s=s.replace(a,a+"if(cth>.5){float yy=sst(.15,.42,min(c.r,c.g)-c.b)*sst(.58,.74,c.g/max(c.r,.01))*sst(1.25,1.10,c.g/max(c.r,.01));li*=mix(vec3(1.),vec3(1.34,1.17,1.05),yy*sst(1.45,.55,dot(li,vec3(.333))));}")
open("index_fo.html","w").write(s)
