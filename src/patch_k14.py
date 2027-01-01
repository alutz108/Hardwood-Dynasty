# v163: the 2K look
import os
F=os.environ.get("HF","index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
def cut(a,b,new,inc=True):
    """replace everything from a through b"""
    global s
    assert s.count(a)==1,(s.count(a),a[:120]);i=s.index(a);j=s.index(b,i)+(len(b) if inc else 0);s=s[:i]+new+s[j:]
# ---------- noise from a texture
i=s.index("const HP_FS=`");j=s.index("}`;",i);P=s[i:j]
a="float h3(vec3 p){return fract(sin(dot(p,vec3(12.99,78.23,37.72)))*43758.55);}float n3(vec3 p){";assert P.count(a)==1
k=P.index(a);e=P.index("f.y),f.z);}",k)+len("f.y),f.z);}")
P=P[:k]+"uniform vec3 uGl;uniform mediump sampler3D uN3;float n3(vec3 p){vec3 i=floor(p),f=p-i;return texture(uN3,(i+f*f*(3.-2.*f)+.5)*.03125).r;}"+P[e:]
assert "h3(" not in P.replace("sh3(","").replace("texture(","") or print("h3 left",P.count("h3("))
# ---------- the light
a="vec3 l1=normalize(vec3(-.25,.9,.5)),l2=normalize(vec3(.6,.5,.35));if(nc";assert P.count(a)==1
P=P[:P.index(a)]+open("k14_light.glsl").read().strip()+s[j:j+0]
s=s[:i]+P+s[j:]
r('"uCl","uCS"].forEach(n=>u[n]=gl.getUniformLocation(p,n));return {p,u};};\n const h={pr:','"uCl","uCS","uN3","uGl"].forEach(n=>u[n]=gl.getUniformLocation(p,n));return {p,u};};\n if(!g.n3t)g.n3t=kNoise(gl);const h={pr:')
r("T(9,h.cl9,u.uCl);gl.uniform1f(u.uCS,window.HPA.cs||0);","T(9,h.cl9,u.uCl);gl.activeTexture(gl.TEXTURE10);gl.bindTexture(gl.TEXTURE_3D,g.n3t);gl.uniform1i(u.uN3,10);gl.uniform3fv(u.uGl,g.fcl||[.62,.45,.28]);gl.uniform1f(u.uCS,window.HPA.cs||0);")
r("function hpInit(g,A){",open("k14.js").read()+"function hpInit(g,A){")
exec(open("k14_b.py").read())
open(F,"w").write(s);print("k14 ok",len(s))
