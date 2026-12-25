import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("function arcHold(){");s=s[:i]+open("crowd.js").read()+s[i:]
# sound
r("function arcSndMix(ex,mute){if(!SFX.crowd||!SFX.c)return;try{if(SFX.c.state===\"suspended\"&&SFX.on)SFX.c.resume();","function arcSndMix(ex,mute){if(!SFX.crowd||!SFX.c)return;try{if(SFX.c.state===\"suspended\"&&SFX.on)SFX.c.resume();if(crMix(ex,mute)){SFX.crowd.g.gain.setTargetAtTime(mute?0:(.010+ex*.035)*CRV[crVol()][1],SFX.c.currentTime,.2);return;}")
r("function arcSndStop(){showMusic(false);","function arcSndStop(){showMusic(false);crClose();")
# mood
r("g.exT=(g.exT||.1)+((.10+(A.clock<60&&A.per>=2?.18:0))-(g.exT||.1))*(1-Math.exp(-dt*.55));g.ex+=((g.exT)-g.ex)*(1-Math.exp(-dt*5));","g.exT=(g.exT||.1)+((.10+(A.clock<60&&A.per>=2?.18:0))-(g.exT||.1))*(1-Math.exp(-dt*.55));crTick(dt,g);g.ex+=((g.exT)*(g.crx===undefined?1:g.crx)-g.ex)*(1-Math.exp(-dt*5));")
r("rcFlow(q,pts);if(A.clock<=.05)big='AT THE BUZZER!';","rcFlow(q,pts);crScore(q,pts);if(A.clock<=.05)big='AT THE BUZZER!';")
r("q.pts++;rcFlow(q,1);","q.pts++;rcFlow(q,1);crScore(q,1,true);")
r("if(!s.ft){arcHeatShot(q,s);rcShot(q,s);}","if(!s.made)crMiss(q,s);if(!s.ft){arcHeatShot(q,s);rcShot(q,s);}")
r("arcHeat(by,.10);","arcHeat(by,.10);crPlayBy(by.team,.055,.34);")
r("arcHeat(b,.12);rcMark(","arcHeat(b,.12);crPlayBy(b.team,.08,.5);rcMark(")
r("function arcPF(q){const A=ARC;if(!q||!q.e)return;","function arcPF(q){const A=ARC;if(!q||!q.e)return;crFoul(q);")
r("function arcSettle(){const A=ARC;","function arcSettle(){const A=ARC;if(!A.crE){A.crE=1;crFinal();}")
r("function arcLateTOSay(){const A=ARC;","function arcLateTOSay(){const A=ARC;crTO(1);")
r("function arcCpuTO(){const A=ARC;","function arcCpuTO(){const A=ARC;crTO(1);")
r("A.tos[1]--;const n=A.rn[0];A.rn=[0,0];","crTO(1);A.tos[1]--;const n=A.rn[0];A.rn=[0,0];")
r("A.tos[0]--;A.rn=[0,0];","crTO(0);A.tos[0]--;A.rn=[0,0];")
r('else{arcSfx("rim");b.x=s.rim+(s.rx||0)','else{arcSfx("rim");crMiss(q,s);b.x=s.rim+(s.rx||0)')
# free throws, shots, loose balls
r("-arcTired(q)*.06,.4,.92)","-arcTired(q)*.06-crFtX(q.team),.4,.92)")
r("const p=(1-.13*arcTired(q))*","const p=crShot(q.team)*(1-.13*arcTired(q))*")
r("R()<dt*(h.team?.085:.07)*(A.cls?.72:1)*trap","R()<dt*(h.team?.085:.07)*(A.cls?.72:1)*crTOx(h.team)*trap")
r("(arcPressing(q.team)?.35:0))*","(arcPressing(q.team)?.35:0))*(A.cr&&q.team===A.cr.h?1-.10*crB():1)*")
# seats: visitors have their own mood, students wave and jump to the chant, and people leave
r("uniform float uT,uEx;out vec2 vU;out float vL;flat out float vC;\nvoid main(){vec3 e=uEye-aP.xyz;e.y=0.;e=normalize(e);vec3 r=vec3(e.z,0.,-e.x);float ph=aK.y,up=step(1.-clamp(uEx*(1.1+.5*sin(uT*.35+ph*21.))+aK.w*.38,0.,.97)","uniform float uT,uEx;uniform vec4 uCr;uniform float uGo;out vec2 vU;out float vL;flat out float vC;\nvoid main(){vec3 e=uEye-aP.xyz;e.y=0.;e=normalize(e);vec3 r=vec3(e.z,0.,-e.x);float ph=aK.y,vis=step(17.5,aK.x)*step(aK.x,19.5),X=mix(uEx,uCr.x,vis),up=step(1.-clamp(X*(1.1+.5*sin(uT*.35+ph*21.))+aK.w*(.38*uCr.y+uCr.z*.55),0.,.97)")
r("*(.10+uEx*.45)+aK.w*abs(sin(uT*3.7+ph*.9))*(.07+uEx*.42);","*(.10+X*.45)+aK.w*abs(sin(uT*3.7+ph*.9))*(.07+uEx*.42)*uCr.y+aK.w*uCr.w*.42;")
r("vec3 p=aP.xyz+r*(aQ.x-.5)*5.2*aP.w+","float gone=step(fract(ph*97.31),uGo)*(1.-step(.01,aK.w));vec3 p=aP.xyz+r*((aQ.x-.5)*5.2*aP.w*(1.-gone)+aK.w*uCr.z*sin(uT*6.5+ph*5.)*.42)+")
r('["uVP","uEye","uT","uEx","uTex","uDim"].forEach(n=>u[n]=gl.getUniformLocation(p,n));g.spr=','["uVP","uEye","uT","uEx","uTex","uDim","uCr","uGo"].forEach(n=>u[n]=gl.getUniformLocation(p,n));g.spr=')
r("gl.uniform1f(s.u.uEx,clamp(g.ex*.85,0,1));gl.uniform1f(s.u.uDim,","gl.uniform1f(s.u.uEx,clamp(g.ex*.85,0,1));{const C=ARC&&ARC.cr;gl.uniform4f(s.u.uCr,C&&C.h>=0?(C.st>0||C.end===-1?.95:C.dis||C.hush?.1:.12+.1*(1-C.e)):g.ex*.85,C&&C.st>0?.12:C&&C.hush?.3:C&&C.end===-1?.1:1,C?C.wv:0,C?C.bt:0);gl.uniform1f(s.u.uGo,C?C.lvv:0);}gl.uniform1f(s.u.uDim,")
# meter and settings
r('<div class="arc-sub" id="arcSub">1ST HALF</div>','<div class="arc-sub" id="arcSub">1ST HALF</div><div class="arc-cr" id="arcCr"></div>')
r('{t:"Graphics",v:g3HQ()','{t:"Crowd sound",v:CRV[crVol()][0],off:!SFX.on,lr:d=>{UI.crv=cyc(Object.keys(CRV),crVol(),d);lsSet("hdCrv",UI.crv);}},{t:"Home court edge",v:crFx()?"On":"Off",s:"A loud building gives the home team a little help",lr:()=>{UI.crfx=!crFx();lsSet("hdCrfx",UI.crfx?"1":"0");}},{t:"Graphics",v:g3HQ()')
s=s.replace("</style>",""".arc-cr{display:inline-flex;align-items:center;gap:7px;margin-top:3px;padding:2px 9px;background:rgba(10,15,26,.82);color:#dfe7f4;font:700 11px/1.5 Arial,sans-serif;letter-spacing:.03em}.arc-cr:empty{display:none}.arc-cr i{display:inline-flex;gap:2px;align-items:flex-end;height:12px}.arc-cr b{width:5px;background:rgba(255,255,255,.22)}.arc-cr b:nth-child(1){height:4px}.arc-cr b:nth-child(2){height:6px}.arc-cr b:nth-child(3){height:8px}.arc-cr b:nth-child(4){height:10px}.arc-cr b:nth-child(5){height:12px}.arc-cr b.on{background:#ffbd1a}.arc-cr b.on.hi{background:#ff5a36}.arc-cr em{font-style:normal;min-width:66px;text-align:left}
</style>""",1)
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok crowd")
