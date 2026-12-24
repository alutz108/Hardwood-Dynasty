import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
i=s.index("function X(p){return p.x||genX(p);}");s=s[:i]+open("builds.js").read()+s[i:]
# skeleton
r("function hpFK(P,st,from){const {NB,par,off}=HP,G=st.G,X=st.X;","function hpFK(P,st,from){const {NB,par}=HP,sp=st.sp,off=sp?sp.off:HP.off,G=st.G,X=st.X;")
r("if(p<0){G[i]=q;X[i]=P.h.slice();}","if(p<0){G[i]=q;X[i]=sp?[P.h[0]*sp.lL,.85*sp.ft+(P.h[1]-.85)*sp.lL,P.h[2]*sp.lL]:P.h.slice();}")
r("if(w<=.01)return;const {BI,AR,off}=HP,a=AR[S],","if(w<=.01)return;const {BI,AR}=HP,sp=st.sp,off=sp?sp.off:HP.off,a=sp?{...AR[S],l1:AR[S].l1*sp.aL,l2:AR[S].l2*sp.aL}:AR[S],")
r("function hpLeg(st,S,T){const {BI,off}=HP,","function hpLeg(st,S,T){const {BI}=HP,off=st.sp?st.sp.off:HP.off,")
i=s.index("function hpSkin(st,row){");j=s.index("\n/*",i);old=s[i:j]
new='''function hpSkin(st,row){const D=ARC.gl.hp.bone,NB=31,k=st.k,c=Math.cos(st.ya),s=Math.sin(st.ya),ry=st.ry||0,Z=st.sp&&st.sp.S;let o=row*NB*12;for(let i=0;i<NB;i++,o+=12){const [x,y,z,w]=st.G[i],X=st.X[i],h=HP.head[i];let a=1-2*(y*y+z*z),b=2*(x*y-z*w),e=2*(x*z+y*w),f=2*(x*y+z*w),g=1-2*(x*x+z*z),m=2*(y*z-x*w),n=2*(x*z-y*w),p=2*(y*z+x*w),r=1-2*(x*x+y*y);
 if(Z){const q=i*9,A0=Z[q],A1=Z[q+1],A2=Z[q+2],A4=Z[q+4],A5=Z[q+5],A8=Z[q+8];/* symmetric */let u=a,v=b,t=e;a=u*A0+v*A1+t*A2;b=u*A1+v*A4+t*A5;e=u*A2+v*A5+t*A8;u=f;v=g;t=m;f=u*A0+v*A1+t*A2;g=u*A1+v*A4+t*A5;m=u*A2+v*A5+t*A8;u=n;v=p;t=r;n=u*A0+v*A1+t*A2;p=u*A1+v*A4+t*A5;r=u*A2+v*A5+t*A8;}
 const tx=X[0]-(a*h[0]+b*h[1]+e*h[2]),ty=X[1]-(f*h[0]+g*h[1]+m*h[2])+ry,tz=X[2]-(n*h[0]+p*h[1]+r*h[2]);
'''+old[old.index("  D[o]=(a*c+n*s)*k;"):]
s=s[:i]+new+s[j:]
# who gets which body
r(",k=o.H/20.8,ks=k*3.2,",",k=o.H/20.8,ks=k*3.2,") if False else None
r("P=st.P;st.k=k;st.it+=dt*60;","P=st.P;st.k=k;st.it+=dt*60;if(!st.sp&&q.p)st.sp=hpShape(bodyOf(q.p));")
r("fat:lk.big>1.05?.13:lk.big<.97?-.05:.03+rn(13)*.05,","fat:clamp((bodyOf(q.p).B.be-1)*.5+.02,-.02,.10),")
r("big:q.i>=3?1.10:q.i===0?.95:1,skin:","big:clamp(1+(bodyOf(q.p).bmi-24.3)*.035,.88,1.16),skin:")
r("H:6.3+(i%4)*.15,big:1,","H:A.bn&&A.bn[s][i]?(A.bn[s][i].ht||78)/12:6.3+(i%4)*.15,bp:A.bn&&A.bn[s][i],big:1,")
r("const r=h.n++,","const r=h.n++,") if False else None
r("const q=h.ex[r]||(h.ex[r]={i:r});","const q=h.ex[r]||(h.ex[r]={i:r});if(o.bp&&q.p!==o.bp){q.p=o.bp;if(q.hp)q.hp.sp=null;}")
r("arcTipSetup();arcBind();arcLabels();lkScreen(ARC);","ARC.bn=[u,o].map(t=>{const F=P.map(q=>q.p);return playable(t).filter(p=>!F.includes(p)).slice(0,8);});arcTipSetup();arcBind();arcLabels();lkScreen(ARC);")
# what it does on the floor
r("b:hq-hd>=(q.i>=3?2:4)?clamp(((hq-hd)*3.2+clamp(a.fin-r.idf,-25,25)*.6-7)/36,0,1):0}","b:hq-hd>=(q.i>=3?2:4)||dw>=28&&hq-hd>=-1?clamp(((hq-hd)*2.9+clamp(a.fin-r.idf,-25,25)*.6+dw*.17-8)/36,0,1):0}")
r("hq=q.p.ht||78,hd=D.p.ht||78,big=","hq=q.p.ht||78,hd=D.p.ht||78,dw=arcBd(q).wt-arcBd(D).wt,big=")
r("return 1-u*clamp(.35*(1+(r-68)/85)+s*.02-o*.03,.16,.55);","return 1-u*clamp(.35*(1+(r-68)/85)+s*.02-o*.03+(D?clamp(arcBd(D).rc*.007,-.03,.035):0),.16,.55);")
r("z.team!==to.team&&Math.hypot(z.x-b.x,z.y-b.y)<1.2)","z.team!==to.team&&Math.hypot(z.x-b.x,z.y-b.y)<1.2+arcBd(z).rc*.035)")
r("R()<(blocker.r.blk/100)*","R()<(blocker.r.blk/100)*(1+arcBd(blocker).rc*.03)*")
r("q.r.reb+(q.p.ht||78)*.5+R()*26","q.r.reb+(q.p.ht||78)*.5+arcBd(q).rc*.9+arcBd(q).m*.8+R()*26")
r("(sc.r.idf-dh.r.pdf)/170,.35,1.25)","(sc.r.idf-dh.r.pdf)/170+arcBd(sc).m*.018,.35,1.25)")
r("(S0.r.idf-D.r.pdf)/150+","(S0.r.idf-D.r.pdf)/150+arcBd(S0).m*.015+")
r("mx=W*(brake?56+sq*.16:(40+sq*.21)*(1-.44*Math.min(1,sp/24)));","mx=W*(brake?56+sq*.16:(40+sq*.21)*(1-.44*Math.min(1,sp/24)))*clamp(1-arcBd(q).m*.012,.94,1.04);")
# screens
r("${cls(p)} · ${fmtHt(p.ht)} · Potential ${S.scale===\"100\"?grade(p):sc(p.pot)}</div>","${cls(p)} · Potential ${S.scale===\"100\"?grade(p):sc(p.pot)}</div><div class=\"sm\"><b>${esc(BLD[bldOf(p)].n)}</b> · ${bodyTxt(p)}</div>")
r("${cls(p)}, ${fmtHt(htOf(p))} · ${esc([archOf(p)]","${cls(p)}, ${fmtHt(htOf(p))}, ${bodyOf(p).wt} lbs · ${esc(BLD[bldOf(p)].n)} · ${esc([archOf(p)]")
r('<span class="tag">${r.pos}</span><span class="sm muted">${fmtHt(r.ht)}</span></div></div>','<span class="tag">${r.pos}</span><span class="sm muted">${fmtHt(r.ht)}, ${bodyOf(r).wt} lbs</span></div><div class="sm muted" style="margin-top:4px">${esc(BLD[bldOf(r)].n)} · ${fmtHt(bodyOf(r).ws)} wingspan</div></div>')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok builds")
