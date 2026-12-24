import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
i=s.index("function arcOpen(g,opts){");s=s[:i]+open("show.js").read()+s[i:]
# run it
r("else ARC.intro=3.4;arcSndInit();","else{ARC.intro=3.4;ARC.showW=showPref()!=='off'?1:0;}arcSndInit();")
r("if(run){arcStep(dt);if(ARC!==A)return;g3Dunk(dt);}","A.loop9=1;if(run){if(A.showW){A.showT=(A.showT||0)+dt;if(A.gl&&A.gl.hp){A.showW=0;kitFonts();showStart();}else if(!A.gl||!hpOn()||A.showT>7)A.showW=0;}else if(A.show){showStep(dt);if(ARC!==A)return;}else{arcStep(dt);if(ARC!==A)return;g3Dunk(dt);}}")
r("if(A.gl&&A.gl.rp){g3RpEnd();return true;}if(A.intro>0)","if(A.gl&&A.gl.rp){g3RpEnd();return true;}if(A.showW){A.showW=0;A.intro=Math.min(A.intro,.35);return true;}if(A.show){showEnd();return true;}if(A.intro>0)")
r("A.kd=e=>{if(!ARC)return;","A.kd=e=>{if(!ARC)return;if(A.show&&!A.paused){if(!e.repeat&&!/^(Shift|Control|Alt|Meta|F\\d+)$/.test(e.key))arcSkip();e.preventDefault();return;}")
r("if(A.paused||A.intro>0)return;if(!A.dm)","if(A.paused||A.intro>0||A.show||A.showW)return;if(!A.dm)")
r("function arcClose(){if(!ARC)return;","function arcClose(){if(!ARC)return;showMusic(false);try{window.speechSynthesis&&speechSynthesis.cancel();}catch(e){}")
r("function arcSndStop(){","function arcSndStop(){showMusic(false);")
r('A.next=()=>arcOut(tm,47,3,{cut:1,fresh:1});return;}','A.next=()=>arcOut(tm,47,3,{cut:1,fresh:1});showHalf();return;}')
# picture
r("function g3Anim(dt){const A=ARC,g=A.gl,","function g3Anim(dt){if(ARC.show&&ARC.gl.hp){showAnim(dt);return;}const A=ARC,g=A.gl,")
r("else if(A.intro>0){const t=clamp(A.intro/3.4,0,1)","else if(A.show&&g.hp){g.as=as;const S1=showCam();c.splice(0,3,...S1.c);e=S1.e;fv=S1.fv;}else if(A.intro>0){const t=clamp(A.intro/3.4,0,1)")
r("const top=(g.rp||A.intro>0||g3Follow())","const top=(g.rp||A.intro>0||A.show||g3Follow())")
r("const me=g.rp?null:A.P[A.ctrl];if(me)flat","const me=g.rp||A.show?null:A.P[A.ctrl];if(me)flat")
r("if(q&&!g.rp&&g3Follow()&&","if(q&&!g.rp&&!A.show&&g3Follow()&&")
r("if(g3Follow()&&g.eye&&!g.rp){const ah=","if(g3Follow()&&g.eye&&!g.rp&&!A.show){const ah=")
r("function g3Rec(g,nP){if(!g.hq||g.rp)return;","function g3Rec(g,nP){if(!g.hq||g.rp||ARC.show)return;")
i=s.index(" const bp=g.bp,hot=g.tr.length;g3Add(");j=s.index("\n nP=g.n;",i);s=s[:i]+" [g.bp,...(A.show&&g.wb||[])].forEach(bp=>{const hot=g.tr.length;"+s[i+len(" const bp=g.bp,hot=g.tr.length;"):j]+"});"+s[j:]
r("c.clearRect(0,0,g.cw,g.chh);if(g.rp){","c.clearRect(0,0,g.cw,g.chh);if(A.show&&g.hp){showHud(c,g);if(g.fade>0){c.globalAlpha=1;c.fillStyle=`rgba(4,6,12,${Math.min(1,g.fade)})`;c.fillRect(0,0,g.cw,g.chh);}return;}if(g.rp){")
# box score
r('A.state="shot";}','A.state="shot";{const Z=bx(q);Z.fga++;if(three)Z.tpa++;}}')
r("arcBlocked(q,blocker);return;","bx(q).fga++;arcBlocked(q,blocker);return;")
r("function arcBlocked(q,b){const A=ARC;","function arcBlocked(q,b){const A=ARC;bx(b).blk++;")
r("arcLog(q,s);arcScore(q,s.pts,big,","{const Z=bx(q);Z.fgm++;if(s.pts===3)Z.tpm++;if(q.asf&&q.asf.f!==q&&A.clk9-q.asf.t<3.8)bx(q.asf.f).ast++;q.asf=null;}arcLog(q,s);arcScore(q,s.pts,big,")
r("else if(s.foul){A.tf[1-q.team]++;const r=arcFTs(q,s.pts,false);","else if(s.foul){A.tf[1-q.team]++;bx(q).fga--;if(s.pts===3)bx(q).tpa--;const r=arcFTs(q,s.pts,false);")
r("arcSay(ls?`${arcName(near)} comes up","if(!ls)bx(near).reb++;arcSay(ls?`${arcName(near)} comes up")
r("function arcTurnover(by,big,txt){const A=ARC;","function arcTurnover(by,big,txt){const A=ARC;(A.tov=A.tov||[0,0])[1-by.team]++;bx(by).stl++;")
r("to.asT=1.5;","to.asT=1.5;to.asf={f,t:A.clk9||0};")
# final card
r('${mine.filter(q=>q.pts).slice(0,3).map(q=>`${esc(arcName(q))} ${q.pts}`).join(" · ")||"No one scored. Rough night."}','${endCard(quit,won)}')
r("ov.className=\"arc-end\";","ov.className=\"arc-end ec\";kitFonts();")
# menu
r('<button class="btn pri" data-act="arcgo" ','<div class="sm muted" style="margin-top:8px">Pregame show</div><div class="seg">${Object.keys(SHOWS).map(x=>bt("show",x,x===showPref(),SHOWS[x][0])).join("")}</div><p class="sm">${SHOWS[showPref()][1]}${showPref()!=="off"?` Tonight: <b>${esc(gameKind(g).t)}</b>. Any button skips it.`:""}</p>${"speechSynthesis"in window&&showPref()!=="off"?`<div class="seg">${bt("voice","0",!voicePref(),"No announcer")}${bt("voice","1",voicePref(),"Announcer voice")}</div>`:""}\n <button class="btn pri tipoff" data-act="arcgo" ')
r('else if(el.dataset.k==="kit")UI.kit=v;','else if(el.dataset.k==="kit")UI.kit=v;else if(el.dataset.k==="show"){UI.show=v;lsSet("hdShow",v);}else if(el.dataset.k==="voice"){UI.voice=v==="1";lsSet("hdVoice",v);}')
# students
r(" g.fans=[];g.spr=null;const fan=(x,y,z,ax,fc)=>{if(R0()>fill)return;"," g.stuS=neu?0:hstr(ht.name)%2?1:-1;g.stu=neu?null:(x,y,z)=>{const X=g.stuS>0?x:94-x,i=Math.round((y-yb-2.1)/s.rise);return X>94+s.xe-.6&&i<9&&z>-8&&z<46||X>68&&X<=94+s.xe+.6&&z<=Z0&&i<7;};\n g.fans=[];g.spr=null;const fan=(x,y,z,ax,fc)=>{const SU=g.stu&&g.stu(x,y,z);if(!SU&&R0()>fill)return;")
r("wcs[Math.floor(R0()*5)]).map(k=>k*(.82+R0()*.25)+.03),sk=","wcs[Math.floor(R0()*5)]).map((k,e)=>(SU?HM[0][e]:k)*(.82+R0()*.25)+.03),sk=")
r("st=R0()<.18?.85:0,P=","st=SU||R0()<.18?.85:0,P=");r("const up=R0()<.12;","const up=R0()<(SU?.55:.12);")
r("H=CH*8,tx=gl.createTexture()","H=CH*14,tx=gl.createTexture()")
r("vU=vec2((mod(c,8.)+q.x)/8.,(floor(c/8.)+aQ.y)/8.);","vU=vec2((mod(c,8.)+q.x)/8.,(floor(c/8.)+aQ.y)/14.);")
r("if(fract(ph*13.7)>.5)q.x=1.-q.x;","if(aK.x<47.5&&fract(ph*13.7)>.5)q.x=1.-q.x;")
r("up=step(1.-clamp(uEx*(1.1+.5*sin(uT*.35+ph*21.)),0.,.96),","up=step(1.-clamp(uEx*(1.1+.5*sin(uT*.35+ph*21.))+aK.w*.38,0.,.97),")
r("*(.10+uEx*.45);","*(.10+uEx*.45)+aK.w*abs(sin(uT*3.7+ph*.9))*(.07+uEx*.42);")
r("for(let i=0;i<30;i++){const r=10+i,u=(i*.6180339)%1,col=i<13?c1:","const c1L=lum(ht.c1)>.80?c2:c1;for(let i=0;i<48;i++){const SU=i>=30,r=10+i%30,u=(i*.6180339)%1,col=SU?(i%6===5?c2:c1L):i<13?c1:")
r(",sk=LKT[(i*4+(i>>2))%10],pants",",sk=SU&&i%9===4?c1L.map(x=>x*.9+.05):LKT[(i*4+(i>>2))%10],pants")
r("[.55,.53,.5]][(i*7)%4],fat:.05+u*.45,","[.55,.53,.5]][SU?i%3:(i*7)%4].map((x,e)=>SU&&i%8===3?c1L[e]:x),fat:.05+u*(SU?.18:.45),")
r("x[0]=[11,3,15,13,1,12,6,15,2,13,15,10,8,14,0,15][i%16];","x[0]=SU&&i%8===3?4:[11,3,15,13,1,12,6,15,2,13,15,10,8,14,0,15][i%16];")
r("const st=i%4===3,q={i:r},c=k?","const st=SU||i%4===3,q={i:r},c=SU?(k?[\"cheer\",\"cheer\",\"fist\"][i%3]:[\"clap\",\"cheer\",\"clap\",\"fist\"][i%4]):k?")
r(" gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.deleteFramebuffer(f);gl.deleteRenderbuffer(d);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tx);"," gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.deleteFramebuffer(f);gl.deleteRenderbuffer(d);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tx);if(v.t)try{gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texSubImage2D(gl.TEXTURE_2D,0,0,12*CH,gl.RGBA,gl.UNSIGNED_BYTE,stuSigns(v.t,A.home?A.o:A.u,CW,CH));gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);}catch(e){gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);}")
r("const N=F.length,D=new Float32Array(N*8);F.forEach((p,i)=>{const s=Math.random(),k=Math.floor(Math.random()*30);D.set([p[0]+(s-.5)*.25,p[1],p[2]+(Math.random()-.5)*.3,.93+Math.random()*.16,k,Math.random(),(.80+Math.random()*.28)*(p[3]||1),0],i*8);});",
"const SF=g.stu?F.filter(p=>g.stu(...p)):[],sg=[];for(let i=0;i<Math.min(13,SF.length/9);i++){const p=SF[Math.floor(Math.random()*SF.length)];sg.push(p);}const NS=sg.length,N=F.length+NS,D=new Float32Array(N*8);sg.forEach((p,i)=>D.set([p[0]+(p[0]>94?-.5:p[0]<0?.5:0),p[1]+.35,p[2]+(p[2]<0?.5:0),1.0,48+i%8,Math.random(),1.05,1],i*8));F.forEach((p,i)=>{const s=Math.random(),su=g.stu&&g.stu(p[0],p[1],p[2]),k=su?30+Math.floor(Math.random()*18):Math.floor(Math.random()*30);D.set([p[0]+(s-.5)*.25,p[1],p[2]+(Math.random()-.5)*.3,.93+Math.random()*.16,k,Math.random(),(.80+Math.random()*.28)*(su?Math.max(.9,p[3]||1):p[3]||1),su?1:0],(i+NS)*8);});")
r("m:g.fansM===undefined?N:g.fansM};}","m:g.fansM===undefined?N:g.fansM+NS};}\n/* hand-made signs for the student section */\nfunction stuSigns(t,vt,CW,CH){const cv=document.createElement(\"canvas\");cv.width=CW*8;cv.height=CH*2;const c=cv.getContext(\"2d\"),nk=(NICKS[t.name]||t.name).split(\" \").pop().toUpperCase(),L=[\"GO \"+nk,\"DEFENSE!\",\"AIR BALL?\",\"LOUD\",\"OUR HOUSE\",\"BEAT \"+vt.ab,\"MISS IT!\",\"ON TV, MOM\"];L.forEach((s,j)=>{for(let k=0;k<2;k++){const n=j*2+k,x=(n%8)*CW,y=n<8?CH:0,d=j%3===1;c.save();c.translate(x+CW/2,y+CH*.20);c.rotate((j%2?-1:1)*(.05+k*.05));c.fillStyle=\"#c9a77a\";c.fillRect(-4,20,8,CH*.40);c.fillStyle=d?\"#\"+t.c1:\"#f7f5ec\";c.fillRect(-78,-40,156,76);c.fillStyle=d?ink2(t):lum(t.c1)<.62?\"#\"+t.c1:\"#14181f\";c.textAlign=\"center\";c.textBaseline=\"middle\";const W=s.length>8&&s.includes(\" \")?[s.slice(0,s.lastIndexOf(\" \")),s.slice(s.lastIndexOf(\" \")+1)]:[s];W.forEach((w,q)=>{let p=W.length>1?36:50;do{c.font=`900 ${p}px \"Arial Black\",Arial,sans-serif`;p-=2;}while(c.measureText(w).width>146&&p>12);c.fillText(w,0,-2+(q-(W.length-1)/2)*34);});c.restore();}});return cv;}")
# looks
s=s.replace("</style>",""".btn.tipoff{position:sticky;bottom:0;z-index:4;box-shadow:0 -10px 18px rgba(0,0,0,.35)}
#arcade.show .arc-top,#arcade.show .arc-call,#arcade.show .arc-bar,#arcade.show .arc-ctl,#arcade.show .arc-msg{display:none!important}
.arc-end.ec .arc-end-in{max-width:640px;width:min(94vw,640px);max-height:94vh;overflow:auto;background:#0d1424;border:1px solid #2a3a58;padding:14px 16px}.arc-end.ec .arc-end-h{font-size:clamp(26px,5vw,40px)}.arc-end.ec .arc-end-s{font-size:clamp(20px,4.4vw,32px);white-space:nowrap}.ec-pg{display:flex;gap:14px;align-items:center;text-align:left;background:var(--t);color:var(--i);padding:12px 16px;margin:10px 0 8px}.ec-n{font:900 46px/1 "HDJ b","Saira Condensed",sans-serif;min-width:62px;text-align:center}.ec-k{font-size:12px;font-weight:700;opacity:.85}.ec-nm{font:800 24px/1.1 var(--disp)}.ec-s{font-size:14px;font-weight:600}.ec-2{display:grid;grid-template-columns:1fr 1fr;gap:8px}.ec-2>div{border-top:4px solid var(--t);background:rgba(255,255,255,.06);padding:8px 10px;text-align:left}.ec-l{display:flex;flex-direction:column;padding:4px 0;font-size:13.5px}.ec-l span{opacity:.8;font-size:12.5px}.ec-t{display:grid;gap:2px;margin:10px 0 4px}.ec-t>div{display:grid;grid-template-columns:1fr 1.4fr 1fr;font-size:14px;padding:3px 0;border-bottom:1px solid rgba(255,255,255,.08)}.ec-t span{opacity:.72}
</style>""",1)
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok show")
