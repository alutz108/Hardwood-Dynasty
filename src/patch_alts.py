# Every school gets an alternate, and a second one where the school really has more. Runs after patch_spots
import os,json
F=os.environ.get("HF","index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
KX={}
for l in open("kits_alts.txt",encoding="utf8"):
    l=l.strip()
    if not l or l[0]=="#":continue
    a,b=l.split(" = ",1);assert a not in KX,a;assert '"'+a+'|' in s or ';'+a+'|' in s,a
    KX[a]={}
    for p in b.split(" ; "):
        k,v=p.strip().split("|",1);assert k in "hacrxy" and k not in KX[a],(a,k);KX[a][k]=v.strip()
# the names
i=s.index('const KNM={h:"Home"');j=s.index("\n",i)
s=s[:i]+'''const KNM={h:"Home",a:"Away",c:"Classic",r:"Throwback",x:"Alternate",y:"Alternate 2",o:"Color Out",w:"White Out",b:"Blackout",p:"Pink Out"},kNm=(t,w)=>w==="o"?(KTX[t.name]||{}).on||kHue(kOutC(t))+" Out":"crxy".includes(w)&&kitOf(t,w).nm||KNM[w],kNl=(t,w)=>"hacxy".includes(w)&&kNm(t,w)===KNM[w]?KNM[w].toLowerCase():kNm(t,w);
'''+open("alts.js",encoding="utf8").read().replace("__KX__",json.dumps(KX,ensure_ascii=False,separators=(",",":")))+s[j+1:]
# building one
r('x:{b:"k"}}[w];if(!own','x:{},y:{}}[w];if(!own')
r('b:pick(c2w||lxn(t.c2)<.18?["cr","cr",gray]:["2","2","cr"],3)','b:/Gray|Silver|b:(A7|B8)/.test(["x","y"].map(z=>kSeg(t,z,D)).join())?"cr":pick(!c2w&&/(^| )b:2/.test(kAlt(t))||c2w||lxn(t.c2)<.18?["cr","cr",gray]:["2","2","cr"],3)')
r("...kParse(t,D[0]),...kParse(t,D[{h:1,a:2,c:3,x:4}[w]])}","...kParse(t,D[0]),...kParse(t,kSeg(t,w,D))}")
r('if(own&&w==="a"&&!/wd:/.test(D[2]||"")','if(own&&w==="a"&&!/wd:/.test(kSeg(t,w,D))')
r("return M[ky]={w,t,base,num,","return M[ky]={w,t,nm:o.nm||\"\",base,num,")
r('const kHas=(t,w)=>w!=="x"||((KD[t.name]||"").split(";")[4]||"").trim().length>0,kAll=t=>["h","a","c","r","x","o","w","b","p"]','const kHas=(t,w)=>w!=="y"||!!(KX[t.name]||{}).y,kAll=t=>["h","a","c","r","x","y","o","w","b","p"]')
# two-word nicknames on the throwbacks were printed with an underscore
r('z=>z[0].toUpperCase()+z.slice(1).toLowerCase()).replace(/ /g,"_"),c2w','z=>z[0].toUpperCase()+z.slice(1).toLowerCase()),c2w')
# camouflage
r('c.globalAlpha=1;}else if(K.pt==="denim")','c.globalAlpha=1;}else if(K.pt==="camo"){const T=[K.pA,kMul(K.pA,.62),kMul(col,1.14)];for(let i=0;i<Math.round(w*h/5200);i++){const x=(i*7919+i*i*31)%w,y=(i*104729+i*i*17)%h,a=(i*53%180)*Math.PI/180,R=26+i%7*9;c.fillStyle="#"+T[i%3];c.beginPath();c.ellipse(x,y,R*1.5,R*.62,a,0,7);c.ellipse(x+R*.8,y+R*.4,R*.8,R*.5,a+.9,0,7);c.fill();}}else if(K.pt==="denim")')
r('c.fillStyle="#"+K.sb;c.fillRect(0,0,cv.width,cv.height);\n if(K.sp)','if(K.pt==="camo"&&K.sb===K.base){const q=document.createElement("canvas");q.width=1024;q.height=900;kBody(q.getContext("2d"),1024,900,K,K.sb);c.drawImage(q,X(-3),YS(12.4),6*U,YS(6.4)-YS(12.4));}else{c.fillStyle="#"+K.sb;c.fillRect(0,0,cv.width,cv.height);}\n if(K.sp)')
# who wears what
r('if(UI.kit!=="c"&&UI.kit!=="x"||hm&&thOf(g))UI.kit=null;','if(!["c","x","y"].includes(UI.kit)||hm&&thOf(g))UI.kit=null;')
r('th=g?thOf(g):null,hk=th&&th.kit;let w=UI.kit;','th=g?thOf(g):null,hk=th?th.kit:home?null:kCpuAlt(g,o);let w=UI.kit;')
open(F,"w").write(s);print("alts ok",len(s),len(KX))
