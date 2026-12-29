# v133: a big library of player builds, and one transfer per career
import re
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
r("function genX(p){const [s,i,pa,d,rb]=p.r,",open("/home/claude/fo/lib_data.js").read()+open("/home/claude/fo/library.js").read()+"function genX(p){return p.real||p.arch?genX0(p):lbBuild(p);}\nfunction genX0(p){const [s,i,pa,d,rb]=p.r,")
r("statsAdjust(p,r[8]);\n","statsAdjust(p,r[8]);lbNear(p);\n")
# the frame comes from the build. College players are a few pounds lighter
r("b=B.b+rn(1)*1.5+((p.yr||2)-2.5)*.28;return {k,B,ht,bmi:b,wt:Math.round(b*ht*ht/703),ws:ht+B.w+Math.round(rn(2)*3)","L9=lbOf(p),b=(L9?L9.bmi*.965+rn(1)*1.1:B.b+rn(1)*1.5)+((p.yr||2)-2.5)*.28;return {k,B,ht,bmi:b,wt:Math.round(b*ht*ht/703),ws:ht+(L9?L9.ws:B.w)+Math.round(rn(2)*(L9?2:3))")
r("rc:b.ws-b.ht-4,m:b.bmi-24.3}","rc:b.ws-b.ht-4,m:clamp(b.bmi-24.3,-4,4.8)}")
r('shuffle(S.recruits.filter(r=>r.pos==="B"&&r.st<=4&&r.st>=2)).slice(0,ri(7,11)).forEach(r=>{r.ht=ri(84,87);});','shuffle(S.recruits.filter(r=>r.pos==="B"&&r.st<=4&&r.st>=2)).slice(0,ri(7,11)).forEach(r=>{r.ht=ri(84,87);delete r.x;delete r.arch;lbBuild(r);});')
r(" S.teams.forEach(realignTeam);S.earlySigned=0;"," S.teams.forEach(realignTeam);if(first)S.teams.forEach(lbUniq);S.earlySigned=0;")
# passers rack up assists, and one man no longer gets every rebound
r("Math.pow(Math.max(5,p.r[4]-30),1.5)*(.6+R()*.8)","Math.pow(Math.max(5,p.r[4]-30),1.2)*(.6+R()*.8)")
r("Math.pow(Math.max(5,p.r[2]-30),1.5)*(.6+R()*.8)","Math.pow(Math.max(5,p.r[2]-30),2.4)*(.6+R()*.8)")
# a signee keeps his build when he gets to campus
r("st:r.st,x:r.x,ht:r.ht,we:r.we,","st:r.st,x:r.x,ht:r.ht,lb:r.lb,arch:r.arch,bt:r.bt,we:r.we,")
# shot form
r(',rt:.62,lead:.24,jump:-1.2,dip:.44,dipF:.45,dipR:.75,',',rt:.62,lead:.24,jump:-1.2,dip:.44,dipF:.45,dipR:.75,')
r("arc:-.05,el:[.95,-.25,.6]}};",'arc:-.05,el:[.95,-.25,.6]},\n high:{n:"High release",d:"Straight up, lets it go way over his head",rt:.59,lead:.28,jump:1.5,dip:.56,dipF:.84,set:[.15,1.10,.28],fin:[.10,1.185,1.06],lean:-.08,hold:.70,crouch:.85,w:.26,kf:.16,kb:-.12,toe:.46,arc:.09,el:[.10,-.34,1]}};')
r('side:"shot_side"};','side:"shot_side",high:"shot"};')
r("if(t&&m)return x.thr>=x.mid?\"pure\":\"rise\";","const L9=lbOf(p);if(L9&&(!(t||m)||[\"pure\",\"rise\",\"quick\",\"high\"].includes(L9.fm)))return L9.fm;if(t&&m)return x.thr>=x.mid?\"pure\":\"rise\";")
# dunks, dribble moves, jumpers
r(" if(q.team===0&&!q.md9x&&A.gl)return big?(d<5||con<3","{const l9=q.md9x?null:lbDunk(q,d,con,big,open,sp);if(l9)return l9;}\n if(q.team===0&&!q.md9x&&A.gl)return big?(d<5||con<3")
r(',k=force||(fwd<(DL9?-.86:-.62)?"step"',',k=force||!human&&lbMove(q,cross,chain,L)||(fwd<(DL9?-.86:-.62)?"step"')
r('if(post&&!fd&&d<11.5)ty="hook";','const l9=lbQ(q),jp=l9&&l9.jp;if(post&&!fd&&d>5&&d<16&&(jp==="t"||jp==="f")&&q.r.mid>=62&&R()<.62)ty="turn";else if(post&&!fd&&d>6&&d<17&&jp==="l"&&q.r.mid>=70&&R()<.6)ty="leg";else if(post&&!fd&&d<11.5)ty="hook";')
r("con<3.3&&q.r.mid>=70&&R()<.22+(q.r.mid-70)*.012)ty=big&&q.r.mid>=68||q.r.mid>=84&&R()<.35?\"leg\":\"fade\";","con<3.3&&q.r.mid>=70&&R()<(jp===\"f\"||jp===\"l\"?.40:.18)+(q.r.mid-70)*.012)ty=jp===\"l\"||jp!==\"f\"&&(big&&q.r.mid>=68||q.r.mid>=84&&R()<.35)?\"leg\":\"fade\";")
r("(h.r.thr-68)*.006+idT3(sy,h,con)*(con>4?1:.45)","lbShot(h,d,con)+(h.r.thr-68)*.006+idT3(sy,h,con)*(con>4?1:.45)")
r(":(h.r.mid-74)*.006-.08-(sy===",":lbShot(h,d,con)+(h.r.mid-74)*.006-.08-(sy===")
# cards show size and playing style only
r('<div class="sm"><b>${esc(BLD[bldOf(p)].n)}</b> · ${bodyTxt(p)}</div>','<div class="sm"><b>${bodyTxt(p)}</b></div>')
r(" lbs · ${esc(BLD[bldOf(p)].n)} · ${esc([archOf(p)]"," lbs · ${esc([archOf(p)]")
r("${esc(BLD[bldOf(r)].n)} · ${fmtHt(bodyOf(r).ws)} wingspan","${fmtHt(bodyOf(r).ws)} wingspan")
r("tx(L[1]?L[1]:BLD[bldOf(p)].n,","tx(L[1]?L[1]:`${fmtHt(p.ht)}, ${bodyOf(p).wt} LBS`,")
# famous names stay off made-up players, wherever they come from
r('const HCX=new Set("','const HCX=new Set("Kenny Anderson|Devin Harris|David Thompson|Jason Williams|Trey Burke|Avery Bradley|Davion Mitchell|Kenny Walker|Evan Turner|Tobias Harris|Josh Howard|Wesley Johnson|Justin Jackson|Harrison Barnes|Michael Cooper|David Lee|Tim Duncan|Zach Randolph|Jalen Smith|Antoine Walker|Myles Turner|Shawn Bradley|Derrick Coleman|Rodney Rogers|David West|David Robinson|Thomas Robinson|Tyson Chandler|Andre Miller|Emeka Okafor|')
r("r:makeRatings(pos,t),s:z()};p.ovr=calcOvr(p);p.pot=clamp(p.ovr+Math.round((4-yr)*(2+R()*4)+gauss()*2),p.ovr,99);return p;}","r:makeRatings(pos,t),s:z()};for(let i=0;i<6&&HCX.has(p.fn+\" \"+p.ln);i++)p.ln=pick(LASTN);p.ovr=calcOvr(p);p.pot=clamp(p.ovr+Math.round((4-yr)*(2+R()*4)+gauss()*2),p.ovr,99);return p;}")
# ---- one transfer, and he plays right away
r("function lvRisk(p,t,i){const d=depth(t);","const lvUsed=p=>!!(p.prev&&p.prev.length);\nfunction lvRisk(p,t,i){if(lvUsed(p))return {r:0,key:\"used\",ah:0,same:0,a:{}};const d=depth(t);")
r("if(L.r>=.1)return","if(L.key===\"used\")return \"He already used his one transfer, so he's here until he graduates or turns pro.\"+pl;if(L.r>=.1)return")
r("Most players stay four years, so it's a short list:","A player gets one transfer in his career and can play right away at his new school. Most stay four years, so it's a short list:")
r("They decide before the portal opens.</p>","They decide before the portal opens.</p>")
r('<p class="cx-nt">${esc(e.why||"")}</p>','<p class="cx-nt">${esc(e.why||"")}. He can play right away, and he can\'t transfer again.</p>')
r('<p class="muted">Make offers in the Recruit tab under Transfer portal.','<p class="muted">Everyone in here can play right away, and this is the only transfer they get. Make offers in the Recruit tab under Transfer portal.')
# the auto lineup used to put a star guard at center when he outrated everybody
r("best.ovr-pool[fi].ovr<=6?fi:0;out[k]=pool.splice(pickI,1)[0];});return out.filter(Boolean).concat(pool);}","best.ovr-pool[fi].ovr<=8?fi:0;out[k]=pool.splice(pickI,1)[0];});return lbSlots(out.filter(Boolean)).concat(pool);}\n/* the same five, each in the spot that fits him */\nfunction lbSlots(F){if(F.length<5)return F;const I=[74,76,78.5,81,83.5],c=F.map(p=>SLOTS5.map((s,k)=>Math.abs((p.ht||78)-I[k])*.5+(SLOTFIT[s][0]===p.pos?0:SLOTFIT[s].includes(p.pos)?1.5:9)-(k===0?(X(p).pas+X(p).drb)/40:0)));let b=null,bs=1e9;const go=(k,u,o,s)=>{if(s>=bs+9)return;if(k===5){if(s<bs){bs=s;b=o.slice();}return;}for(let i=0;i<5;i++)if(!u[i]){u[i]=1;o.push(i);go(k+1,u,o,s+c[i][k]);o.pop();u[i]=0;}};go(0,[],[],0);return b?b.map(i=>F[i]):F;}")
open(P,"w").write(s);print("library ok")
