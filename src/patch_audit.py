# v165: arenas checked against photographs: The Wall goes around its corners, glass ends, two-deck shapes, real seat colors
import os
F=os.environ.get("HF","index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function arSide(P,yb,side){","function arSide0(P,yb,side){")
# corners
r("cor=(a,b)=>!P.cor||P.kp&&(P.kp[a]||P.kp[b])?[]:SD[a].filter(r=>SD[b].some(z=>key(z)===key(r)));","cor=(a,b)=>arCor(P,SD,a,b);")
r("cr=(a,b)=>!P.cor||P.kp&&(P.kp[a]||P.kp[b])?[]:SD[a].filter(r=>ss[b].has(key(r)));","cr=(a,b)=>arCor(P,SD,a,b);")
r("if(P.kp&&(P.kp[a]||P.kp[b]))return;const x=ST[a]||0","if(P.kp&&(P.kp[a]||P.kp[b])){if(P.kw===1)o[c]=P.bk?P.bk[0]:6;return;}const x=ST[a]||0")
r('const ks=Object.keys(ST);if(!ks.length||!P.cor)return {};','const ks=Object.keys(ST);if(!ks.length||!P.cor)return {};')
# no doorways cut into the middle of it
r("const vom=(s,r)=>s.al&&!P.box&&s.side.length===1&&(","const vom=(s,r)=>s.al&&!P.box&&s.side.length===1&&!(P.kp&&P.kp[s.side])&&(")
# seats
r('bench=k=>k==="w"||k==="a";','bench=k=>k==="w"||k==="a"||k[0]==="~";')
r('tok=(k,l)=>k==="w"?','tok=(k,l)=>k[0]==="~"?g3Hex(k.slice(1)):k==="w"?')
r("const stR=(q9,k,sp9)=>!neu&&(!!(P.kp&&P.kp[k])||!q9.l","const stR=(q9,k,sp9)=>!neu&&(P.kp&&P.kp[k]?!P.kw||q9.i<(P.bk?P.bk[0]:0):!q9.l")
r('?(wood?"w":"a"):r.l?P.su:P.se,sc=tok(sk9)','?(wood?"w":"a"):arTok(P,r,s.side),sc=tok(sk9)')
r("Q(at(A0,y0),at(B0,y0),at(B0,r.y),at(A0,r.y),cl(TR,f*.62));","Q(at(A0,y0),at(B0,y0),at(B0,r.y),at(A0,r.y),r.cw?cl([.50,.495,.47],f*.95):cl(TR,f*.62));")
a="if(hq||r.i%2===0)Q(F(m0,u0,r.y+1.05),F(m0,u1,r.y+1.05),F(m1,u1,r.y+(bn?1.75:2.95)),F(m1,u0,r.y+(bn?1.75:2.95)),[...cl(sc,f*.74),bn?6:5],[[0,0],[ln*(u1-u0)/1.9,0],[ln*(u1-u0)/1.9,1],[0,1]]);"
b="if(hq||r.i%2===0){const nm=P.mx&&hq&&!stR(r,s.side,(a.s+b.s)/2)?Math.max(1,Math.round(ln*(u1-u0)/5.7)):1;for(let m9=0;m9<nm;m9++){const v0=u0+(u1-u0)*m9/nm,v1=u0+(u1-u0)*(m9+1)/nm,c9=nm>1?tok(P.mx[Math.abs(Math.round(A0[0]*3+A0[2]*7)+r.i*13+m9*7+((m9*m9+r.i*r.i)%11))%P.mx.length]):sc;Q(F(m0,v0,r.y+1.05),F(m0,v1,r.y+1.05),F(m1,v1,r.y+(bn?1.75:2.95)),F(m1,v0,r.y+(bn?1.75:2.95)),[...cl(c9,f*.74),bn?6:5],[[0,0],[ln*(v1-v0)/1.9,0],[ln*(v1-v0)/1.9,1],[0,1]]);}}"
r(a,b)
# the extra pieces, far side and near side
r(" part(false);\n"," const ex9={P,Q,ring,PT,SD,dm,H,LT,hq,yb,far,hc};part(false);arExtra(ex9,false);\n")
r(" part(true);walls(true);"," part(true);arExtra(ex9,true);walls(true);")
# the glass end turns around with everything else; so do seat colors by side
r("P.cb=fl(P.cb);P.wn=fl(P.wn);","P.cb=fl(P.cb);P.wn=fl(P.wn);if(P.sc)P.sc=Object.fromEntries(Object.entries(P.sc).map(([k,z])=>[fl(k),z]));")
r("/* the ring: points all the way around the seats, each with the way it faces */",open("audit.js").read()+"/* the ring: points all the way around the seats, each with the way it faces */")
# a building with glass in its end wall is tall enough to have some
r("H=Math.max(P.h,topY+13,","H=Math.max(P.h,topY+(!P.box&&!P.F9&&P.wn?P.bigw?36:27:13),")
# the upper deck was going nearly black in the biggest buildings
r("return .36+.64*exp(-(length(e)+max(p.y-5.,0.)*.55)*.034);","return .47+.53*exp(-(length(e)+max(p.y-5.,0.)*.55)*.029);",2)
open(F,"w").write(s);print("audit ok",len(s))
