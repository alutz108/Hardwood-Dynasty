import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
def fnspan(name):
    i=s.index("function "+name+"(");k=i+9+len(name);p=0
    while True:
        if s[k]=="(":p+=1
        elif s[k]==")":
            p-=1
            if p==0:break
        k+=1
    d=0
    for j in range(s.index("{",k),len(s)):
        if s[j]=="{":d+=1
        elif s[j]=="}":
            d-=1
            if d==0:return i,j+1
i=s.index("function arcAhead(q){");s=s[:i]+open("slam.js").read()+s[i:]
# plan it at the start, and keep the ball's clock on the same plan
r("A.ball.h=null;A.ball.shot={by:q,made:R()<clamp(foul?p*.62:p,.03,.97)","const dkp=kind===\"dunk\"&&A.gl?dkPlan(q,dty,rim,!!DUNKS[dty].air):null;A.ball.h=null;A.ball.shot={by:q,dkp,made:R()<clamp(foul?p*.62:p,.03,.97)")
r('dur:kind==="dunk"?(A.gl?DUNKS[dty].t+Math.max(0,(typeof lob==="string"?0:d-5))*.022:.35)','dur:kind==="dunk"?(dkp?dkp.T:.35)')
r("d:dirOf(q.team),made:b.shot.made};if(b.shot.kind===\"lay\"&&!q.dk)","d:dirOf(q.team),made:b.shot.made,pl:b.shot.dkp||dkPlan(q,b.shot.dty||'one',b.shot.rim)};if(b.shot.kind===\"lay\"&&!q.dk)")
i,j=fnspan("g3Dunk");c=s[i:j];k=c.index(" const H=(q.p.ht||78)/12,D=DUNKS");s=s[:i]+c[:k]+" dkStep(q,k,dt);});}"+s[j:]
# facing: straight at the rim the way he came in
r("else if(q.dk||shooting||q.fol>0)want=","else if(q.dk&&q.dk.pl)want=q.dk.pl.a1;else if(q.dk||shooting||q.fol>0)want=")
r("const ff=clamp((q.dk.t/q.dk.T-.24)/.62,0,1),uu=ff*ff*(3-2*ff),ro=DUNKS[q.dk.ty].rot;q.ang=q.dk.a0+","const ff=clamp((dkF(q.dk)-.17)/.66,0,1),uu=ff*ff*(3-2*ff),ro=DUNKS[q.dk.ty].rot;q.ang=(q.dk.pl?q.dk.pl.a1:q.dk.a0)+")
# hands
r(" else if(q.dk){const f=Math.min(1,q.dk.t/q.dk.T),ty="," else if(q.dk){const f=dkF(q.dk),ty=")
r('spin:[[.34,[.10*s,.60*H,.66*s]]','dbl:[[.34,[.02*s,.96*H,.58*s]],[.50,[0,1.10*H,.46*s]],[.68,[0,.62*H,.64*s]],[.88,[0,1.18*H,.52*s]]],long:[[.32,[.30*s,.92*H,.62*s]],[.56,[.30*s,1.17*H,.42*s]],[.86,[.20*s,1.20*H,.72*s]]],spin:[[.34,[.10*s,.60*H,.66*s]]')
r(" else{const fm=formOf(q),rel=jf?"," if(q.dk&&!q.dk.lay){const Z=dkHands(q,H,s,L,R);if(Z){L=Z.L;R=Z.R;if(Z.w){q.wr=Z.w;q.wl=Z.w;}else if(Z.w===null)q.wr=q.wl=null;if(Z.eR)q.elR=Z.eR;if(Z.eL)q.elL=Z.eL;if(Z.B)q.shB=Z.B;}}\n else if(!q.dk){const fm=formOf(q),rel=jf?")
# body
i=s.index('else if(o.mode==="dunk"){const f=o.f,a=st.A;');j=s.index('else if(o.mode==="jump"){const c=CL.contest',i)
s=s[:i]+'else if(o.mode==="dunk"){dkBody(st,q,o,P,dt);if(q.ap==="g"||q.ap==="l")ry=0;}\n else if(o.mode==="fall"){dkFloor(st,q,o,P);}\n '+s[j:]
r('o.mode="dunk";const f=q.dk.t/q.dk.T,D=DUNKS[q.dk.ty]||DUNKS.one;o.f=f;o.ap=f>=1?"hang":D.ap;o.air=!!D.air;o.rot=D.rot;o.ln=(q.ln||0)*-1*-1;','o.mode="dunk";o.rot=(DUNKS[q.dk.ty]||DUNKS.one).rot;')
r('  else if(shooting||jf){o.mode="shot";','  else if(q.kd9&&(q.kd9.t+=dt)<1.62&&!has&&!(A.state==="live"&&q.kd9.t>.5&&sp>6)){o.mode="fall";o.look=null;const c=q.kd9.t<1.05;o.ik=q.kd9.t>.14&&c?{L:[-1.25,.10*H,-1.15],R:[1.25,.10*H,-1.05],eL:[-.6,.2,-.7],eR:[.6,.2,-.7],w:.9}:{L:[-1.2,.70*H,.7],R:[1.2,.70*H,.7],w:.6};}\n  else if(shooting||jf){q.kd9=null;o.mode="shot";')
r("vic.biy=(vic.y>25?5:-5);vic.biS=0;","vic.biy=(vic.y>25?5:-5);vic.biS=0;if(A.gl&&R()<.72){vic.kd9={t:0};vic.stuck=1.7;vic.vz=-5;vic.ank=0;arcSfx('body',.8);}")
r('put:"PUTBACK!"})[s.dty]','put:"PUTBACK!",dbl:"DOUBLE CLUTCH!",long:"FROM WAY OUT!"})[s.dty]')
r('put:"Putback dunk"};let v=0','put:"Putback dunk",dbl:"Double-clutch dunk",long:"Long-distance dunk"};let v=0')
# hold or tap
r("function arcA(down){","function arcA(down){if(ARC)ARC.shH=down?1:0;")
r('if(open&&sp>11&&k>=70)return big?','if(q.team===0&&!q.md9x&&A.gl)return big?(d<5||con<3?"two":L("two","one","tom")):k>=80&&con<3.4?L("tom","one"):Math.abs(q.y-25)>8&&k>=74&&con>3?L("rev","one"):L("one","one","two");\n if(open&&sp>11&&k>=70)return big?')
r('L("wind","spin","cradle","tom","rev"):k>=78?L("wind","tom","rev","cradle")','L(...["wind","spin","cradle","tom","rev","dbl"],...(k>=90&&d>9?["long"]:[])):k>=78?L("wind","tom","rev","cradle","dbl")')
r('to sprint and to dunk near the rim.','to sprint and to dunk near the rim. Tap shoot for a strong finish, or keep holding it through the jump and he shows off.')
r('[md+" + "+n("shoot"),"Fadeaway or floater"]','[n("sprint")+" + "+n("shoot")+" at the rim","Dunk. Keep holding it to show off"],[md+" + "+n("shoot"),"Fadeaway or floater"]')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok slam")
