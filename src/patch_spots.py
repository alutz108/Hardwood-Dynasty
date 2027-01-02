# League marks go where each league and school really puts them, facing the way they really face. Runs after patch_k15
import os,re
F=os.environ.get("HF","index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
i=s.index('cb=Z.cb||"lane";if(cb==="lane")[0,1].forEach(s=>{const lt=');j=s.index(" if(Z.wm){const wc=flC(t,Z.wc",i);old=s[i:j]
assert old.count("\n")==1 and old.count("ctBadge")==2,old[:80]
s=s[:i]+'lt9=lc?lum(lc)<.40:tone(lw)[2]<45;if(t.conf&&Z.cb!=="none")lgFloor(c,Z,t,k,px,py,{on:lc||(tone(lw)[2]<45?"5a3a20":null),ink:Z.lp||lt9?"ffffff":lum(t.c2)<.3?t.c2:"141519",pl:lc||"141519",wp,dkc});\n'+s[j:]
r("function ctFloor(v,W0){",open("spots.js").read()+"function ctFloor(v,W0){")
r("c.setLineDash([k*1.1,k*1.1]);c.beginPath();c.arc(px(X(19)),py(25),6*k,-Math.PI/2,Math.PI/2,!s);c.stroke();c.setLineDash([]);","c.save();lgGap(c,Z,t,k,px,py,s);c.setLineDash([k*1.1,k*1.1]);c.beginPath();c.arc(px(X(19)),py(25),6*k,-Math.PI/2,Math.PI/2,!s);c.stroke();c.setLineDash([]);c.restore();")
# Cal's old spot was for its old league
r("cn:Pete_Newell_Court cb:wing","cn:Pete_Newell_Court")
# dark lines on a dark painted lane: the half circle under the basket is white
r("c.beginPath();c.arc(px(X(5.25)),py(25),4*k,-Math.PI/2,Math.PI/2,!!s);c.stroke();c.fillStyle=lnL;","if(lc&&lum(lc)<.4&&lum(lnL.slice(1))<.2)c.strokeStyle='#f7f6f1';c.beginPath();c.arc(px(X(5.25)),py(25),4*k,-Math.PI/2,Math.PI/2,!!s);c.stroke();c.strokeStyle=lnL;c.fillStyle=lnL;")
# the court editor can move it
r('FLM={wood:"w",','FLM={cb:"cb",wood:"w",');r("/^(tl|tr|ct|art|bord|bon)$/.test(k)","/^(tl|tr|ct|art|bord|bon|cb)$/.test(k)")
r('ctr:["Center logo",[["S","Small"],["M","Medium"],["L","Large"]]],','ctr:["Center logo",[["S","Small"],["M","Medium"],["L","Large"]]],cb:["League logo spot",[["auto","Where it really goes"],["key","Lanes, facing the shooter"],["kcam","Lanes, facing the cameras"],["arc","Beside the lanes"],["wing","Sidelines, past the arc"],["side","Sidelines, near half court"],["ftc","Free throw circles"],["none","No league logo"]]],')
r('ctr:Z.ek===.72?"S":Z.ek===1.3?"L":"M",','ctr:Z.ek===.72?"S":Z.ek===1.3?"L":"M",cb:Z.cb||"auto",')
# the courts page says where the league's logo goes, and redraws when a court is changed
r('return {k:"h:"+t.id,n:t.name,p:`${v.nm}, ${v.city}`,lk:t.name,v:()=>venueOf(t)};','return {k:"h:"+t.id,n:t.name,p:`${v.nm}, ${v.city}. ${t.conf} logo: ${LGSN[lgSpot(t,ctSpec(t).cb)]||""}`,lk:t.name,v:()=>venueOf(t)};')
r('key=[k,S?S.slot+S.year:"",LG.on','key=[k,S?S.slot+S.year:"",S&&S.courts&&k[0]==="h"?JSON.stringify(S.courts[+k.slice(2)]||0):"",LG.on')
open(F,"w").write(s);print("spots ok",len(s))
