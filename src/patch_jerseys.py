import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
i=s.index("function hpJerseys(A,W){");j=s.index("function hpInit(g,A){",i);s=s[:i]+open("jerseys.js").read().replace("__FONTS__",open("jfonts.json").read())+s[j:]
r("A.gk=[g3Kit(A.u,A.home),g3Kit(A.o,!A.home)];","A.gk=kitPick();")
# look sheet grows by four rows for the uniform
r("par:new Float32Array(HP_ROWS*18*4)","par:new Float32Array(HP_ROWS*22*4)");r("h.tk=ft(18,HP_ROWS);","h.tk=ft(22,HP_ROWS);");r("0,0,0,18,HP_ROWS,gl.RGBA","0,0,0,22,HP_ROWS,gl.RGBA",2)
r("i=r*72;d.fill(0,i,i+72);","i=r*88;d.fill(0,i,i+88);if(o.kx)d.set(o.kx,i+72);")
r("L.ck,L.sock,0,0,0]};}","L.ck,L.sock,...(K.j||[0,0,0])],kx:K.kx};}")
r("...lookPar(q.p,{...K,acc:lkAcc(q.team?A.o:A.u)})","...lookPar(q.p,{...K,...kitPar(K,q.team),acc:lkAcc(q.team?A.o:A.u)})")
r("...lookPar(o.bp,{...K,acc:lkAcc(t)})","...lookPar(o.bp,{...K,...kitPar(K,o.cell===11?1:0),acc:lkAcc(t)})")
r("uniform2f(u.uJg,.5,.2);","uniform2f(u.uJg,.5,1/7);")
r("h.jer=g.tex(hpJerseys(A,h.jw));","h.jer=g.tex(hpJerseys(A,h.jw));if(!kitFonts.d)kitFonts(()=>{if(ARC!==A||A.gl!==g||g.hp!==h||gl.isContextLost())return;const t=g.tex(hpJerseys(A,h.jw));gl.deleteTexture(h.jer);h.jer=t;});")
# cloth
r("if(cl>=0.){vec2 cr=","vec4 k17=texelFetch(uK,ivec2(17,r),0);bool KT=LQ&&fl<.5;if(KT&&cl<0.)c=texture(uJer,vec2((k17.y+.5+clamp(bk>.5?.03:q.x,.02,.98)*.5)*uJg.x,(6.+1.-q.y)*uJg.y)).rgb;else if(cl>=0.){vec2 cr=")
r("else{float e=vU.x;c=mix(c,T,sst(.36,.33,e));","""else if(KT){float e=vU.x,z=vRN.z,zw=k17.z;if(zw>0.&&abs(z)<zw&&R.y<15.05){vec4 sp=texture(uJer,vec2(k17.y*.5+.125*clamp(z/zw*.5+.5,.02,.98),(6.+clamp(1.-(R.y-10.4)/4.6,.01,.99))*uJg.y));c=mix(c,sp.rgb,sp.a*sst(zw,zw-.03,abs(z))*sst(15.05,14.85,R.y));}
 vec4 k18=texelFetch(uK,ivec2(18,r),0),k19=texelFetch(uK,ivec2(19,r),0);c=mix(c,k19.rgb,sst(k19.w+.03,k19.w,e));c=mix(c,k18.rgb,sst(k18.w+.03,k18.w,e));}
else{float e=vU.x;c=mix(c,T,sst(.36,.33,e));""")
r(" else{c=B;if(fl<.5){float a=abs(vRN.z)",""" else if(LQ&&fl<.5){vec4 k17=texelFetch(uK,ivec2(17,r),0),k20=texelFetch(uK,ivec2(20,r),0),k21=texelFetch(uK,ivec2(21,r),0);float bk=step(vRN.z,-.02),z=vRN.z,zw=k17.w;vec2 q=clamp(vec2((bk>.5?-R.x:R.x)/6.8+.5,(R.y-5.9)/6.),.01,.99);c=texture(uJer,vec2((k17.y+(q.x+bk)*.5)*uJg.x,(5.+1.-q.y)*uJg.y)).rgb;
  if(zw>0.&&abs(z)<zw&&abs(R.x)>1.2){vec4 sp=texture(uJer,vec2(k17.y*.5+.125+.125*clamp(z/zw*.5+.5,.02,.98),(6.+clamp(1.-(R.y-5.9)/5.7,.01,.99))*uJg.y));c=mix(c,sp.rgb,sp.a*sst(zw,zw-.03,abs(z))*sst(1.2,1.4,abs(R.x)));}
  if(k20.w>.0)c=mix(c,k20.rgb,sst(k20.w+.04,k20.w,vU.x));c=mix(c,k21.rgb,sst(.62,.58,vU.y));bm=F*1.5;}
 else{c=B;if(fl<.5){float a=abs(vRN.z)""")
r(' <h3>Roster</h3><div class="list">${d.map(p=>`<button',' <h3>Uniforms</h3>${kitRow(t)}<h3>Roster</h3><div class="list">${d.map(p=>`<button')
r("y=g.chh-(g.cw<600?92:78);","y=g.chh-(g.cw<600?92:lkDesk()?196:78);")
# choose it before the tip
r(""" <button class="btn pri" data-act="arcgo" ""","""${(()=>{const u=T(S.user),hm=g.h===S.user;if(UI.kitG!==g.id){UI.kitG=g.id;if(UI.kit!=="c")UI.kit=null;}const [k0,k1]=kitPair(u,o,hm);return `<div class="sm muted" style="margin-top:8px">Your uniform</div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:6px 0">${["h","a","c"].map(w=>`<button class="btn" data-act="arcset" data-k="kit" data-v="${w}" aria-pressed="${w===k0.w}" style="padding:8px 4px;${w===k0.w?"outline:2px solid var(--amber,#f2a900);outline-offset:-2px":""}">${kitPic(u,w,92)}<span class="sm">${KNM[w]}</span></button>`).join("")}</div><p class="sm muted">${esc(o.name)} will wear ${k1.w==="c"?"their classic uniform":KNM[k1.w].toLowerCase()+" "+(lum(k1.base)>.6?"lights":"colors")}, so the teams never match.</p>`;})()}
 <button class="btn pri" data-act="arcgo" """)
r('else arcFeelSet(v);','else if(el.dataset.k==="kit")UI.kit=v;else arcFeelSet(v);')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok jerseys")
