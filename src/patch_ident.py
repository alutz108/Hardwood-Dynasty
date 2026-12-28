# Every coach is somebody. A type that makes sense (press and run, defensive grinder), a level of aggressiveness, and recruiting for the way he plays
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
O={"M":"Motion","P":"Pace and space","R":"Run and gun","B":"Post-centric","G":"Grind it out"};D={"m":"Man-to-man","z":"2-3 zone","p":"Full-court press","k":"Pack line","s":"Switch everything"}
# name -> offense, defense, aggressiveness 1-5. Read off how these coaches' teams have played
H="""Rick Pitino Pp5|Kelvin Sampson Gm5|Matt Painter Bm1|Nate Oats Ps3|Mark Few Rm3|Bill Self Mm3|Tom Izzo Mm4|Shaka Smart Rp4|Chris Beard Mk4|Mick Cronin Gm4|Dan Hurley Mm4|John Calipari Rm3|Scott Drew Ps3|Rick Barnes Gm5|Todd Golden Ps4|Tommy Lloyd Rm3|Jon Scheyer Ps3|Ryan Odom Pm3|Greg Gard Bk1|Eric Musselman Ps3|Kevin Willard Mm4|Brad Underwood Pm2|Grant McCasland Gk4|T.J. Otzelberger Mp5|Ben McCollum Mm2|Mark Pope Pm2|Will Wade Rm5
Luke Murray Mm3|Brad Brownell Mm3|Luke Loucks Ps3|Pat Kelsey Pm4|Jai Lucas Rs4|Justin Gainey Gm4|Micah Shrewsberry Gk2|Jeff Capel Mm3|Andy Enfield Rm3|Kyle Smith Gk2|Gerry McNamara Pz2|Mike Young Mm1|Steve Forbes Pm3|Darian DeVries Pm2|Buzz Williams Gm5|Mike Boynton Rm4|Niko Medved Mm2|Fred Hoiberg Pk2|Chris Collins Mm4|Jake Diebler Pm2|Mike Rhoades Rp5|Steve Pikiell Gm4|Danny Sprinkle Bm3|Randy Bennett Gk2|Kevin Young Ps3|Jerrod Calhoun Mz3|Tad Boyle Bm3|Casey Alexander Pm2|Steve Lutz Rm4|Jamie Dixon Gm4|Johnny Dawkins Mm3|Alex Jensen Mm2|Ross Hodge Gm4|Steven Pearl Rm5|Mike White Rm4|Chris Jans Gm5|Dennis Gates Rp4|Porter Moser Mk2|Lamont Paris Mm2|Sean Miller Bk2|Bucky McMillan Pp5|Mark Byington Pm4|Alan Huss Pk1|Chris Holtmann Mm3|Ed Cooley Bm4|Bryan Hodgson Rp5|Shaheen Holloway Gm5|Richard Pitino Pm4|Leon Rice Mm3|Ali Farokhmanesh Mm3|Vance Walberg Rp5|Brian Dutcher Gm4|Ben Jacobson Mk1|Bryce Drew Mm3|Eran Ganot Mk2|Steve Alford Mm2|Eric Olen Pm4|Josh Pastner Mz3|Joe Golding Mp5|Wes Miller Rm4|Penny Hardaway Rp5|Ron Hunter Mz3|Andy Kennedy Bm4|Matt McKillop Mm1|Tony Skinn Gm4|Chris Mooney Mz1|Steve Donahue Pm1|Josh Schertz Pm2|Phil Martelli Jr. Rp4|Drew Valentine Gm3|Archie Miller Mk2|Mickey McConnell Gk2|Brian Wardle Pk2|Kyle Green Mk1|Scott Nagy Bm3|Greg Kampe Pz2|Jon Coffman Pm4|Andy Toole Mz3|Rob Senderoff Bm4|Tod Kowalczyk Pm1|Jeff Boals Pm2|Travis Steele Pm3|Frank Martin Gm5|Ritchie McKay Pk1|Cuonzo Martin Gm4|Pat Skerry Gm5|King Rice Rm3|John Becker Gk1|A.W. Hamilton Rp5|Pat Chambers Gm4|Travis DeCuire Mm3|Steve Smiley Pm2|Flynn Clayman Rm4|Russell Turner Bm3|Joe Pasternack Bm3|Jon Jaques Pp5|Tommy Amaker Mm4|Fran McCaffery Rz3|Mitch Henderson Mm1|James Jones Mm3|Joe Gallo Gz4|Bashir Mason Gm5|LeVelle Moton Gm4|Tobin Anderson Rp5|Jack Castleberry Rp4|Matt Langel Pm1|Brett Reed Pm2|Dan Earl Mm2|Brian Earl Pp5|Bob Richey Pm2|Mark Turgeon Bm3|Johnny Tauer Pm1|David Richman Mk1|Eric Peterson Rm3|Brette Tanner Mp5|Andy Newman Rp5|Mike DeGeorge Rm4|Reggie Theus Rm3|Chris Mack Mk2|Richie Riley Gz3|Matt Logie Mm3|Zach Chu Pm3"""
def en(x):
    n,c=x.rsplit(" ",1);return '"%s":"%s"'%(n,c)
HJ="{"+",".join(en(x) for x in H.replace("\n","|").split("|"))+"}"
i=s.index("const CSTYLE={");j=s.index("};",i)+2
s=s[:i]+"""const CSC=%s,CSO={M:"Motion",P:"Pace and space",R:"Run and gun",B:"Post-centric",G:"Grind it out"},CSD={m:"Man-to-man",z:"2-3 zone",p:"Full-court press",k:"Pack line",s:"Switch everything"};
const CSTYLE=Object.fromEntries(Object.entries(CSC).map(([n,c])=>[n,[CSO[c[0]],CSD[c[1]],+c[2]]]));
/* what you call a coach like that, and how common he is */
const CTY={"Motion":{"Man-to-man":["Motion purist",10],"2-3 zone":["Motion and zone",4],"Full-court press":["Pressing motion",2.5],"Pack line":["By the book",6],"Switch everything":["Modern motion",3]},
"Pace and space":{"Man-to-man":["Bombs away",8],"2-3 zone":["Shoot and zone",4],"Full-court press":["Press and bomb",4],"Pack line":["Space and protect",4],"Switch everything":["Switch and space",5]},
"Run and gun":{"Man-to-man":["Run and gun",7],"2-3 zone":["Zone and run",2],"Full-court press":["Press and run",8],"Pack line":["Board and run",.5],"Switch everything":["Small-ball sprint",3]},
"Post-centric":{"Man-to-man":["Bully ball",8],"2-3 zone":["Twin towers",5],"Full-court press":["Power and pressure",0],"Pack line":["Big and sturdy",6],"Switch everything":["Power and switch",0]},
"Grind it out":{"Man-to-man":["Defensive grinder",10],"2-3 zone":["Zone grinder",5],"Full-court press":["Pressure grinder",.4],"Pack line":["Pack-line grinder",6],"Switch everything":["Switching grinder",1]}};
const AGN=["","Careful","Patient","Balanced","Aggressive","All-out"],AGD=["","Never gambles. Few steals, few fouls, everybody back on defense.","Picks its spots. Stays home more than it reaches.","Takes the steal when it's there.","Jumps passing lanes and crashes the glass. More steals, more fouls.","Hands everywhere and bodies on every rebound. It forces turnovers, and it pays in fouls and open looks."];
/* the same coach is the same coach every time you load the game */
function ctH(c,k){let h=2166136261;const x=(c.fn||"")+" "+(c.ln||"")+k;for(let i=0;i<x.length;i++){h^=x.charCodeAt(i);h=Math.imul(h,16777619);}h^=h>>>13;h=Math.imul(h,1540483477);h^=h>>>15;return (h>>>0)/4294967296;}
function ctPick(u){const L=[];Object.keys(CTY).forEach(o=>Object.keys(CTY[o]).forEach(d=>L.push([o,d,CTY[o][d][1]])));let x=u*L.reduce((a,z)=>a+z[2],0);for(const z of L){x-=z[2];if(x<=0)return z;}return L[0];}
function ctAg(c){const b={"Full-court press":4.3,"Man-to-man":3.1,"Switch everything":3,"2-3 zone":2.6,"Pack line":1.9}[c.def]||3,o={"Run and gun":.5,"Grind it out":.2,"Pace and space":-.2,"Motion":-.3}[c.off]||0,g=(ctH(c,"a")+ctH(c,"b")+ctH(c,"c")-1.5)*1.75;return clamp(Math.round(b+o+g),1,5);}
/* gives a coach his identity once: known coaches as known, everybody else something that hangs together */
function ctFix(c){if(!c||c.ty===1)return c;const k=CSTYLE[((c.fn||"")+" "+(c.ln||"")).trim()];if(k){[c.off,c.def,c.ag]=k;}else{const w=c.off&&CTY[c.off]&&CTY[c.off][c.def];if(!w){const z=ctPick(ctH(c,"s"));c.off=z[0];c.def=z[1];}else if(w[1]<1){const D9=Object.keys(CTY[c.off]).filter(d=>CTY[c.off][d][1]>=2);c.def=D9[Math.floor(ctH(c,"d")*D9.length)];}c.ag=ctAg(c);}c.ty=1;return c;}
function agOf(t){if(!t)return 3;if(t.id===S.user)return clamp(+S.coach.ag||3,1,5);return t.coach?ctFix(t.coach).ag||3:3;}
function ctOf(t){const z=styleOf(t),k=CTY[z.off]&&CTY[z.off][z.def];return k?k[0]:z.off;}
/* what you're in for */
function ctWhat(t){const z=styleOf(t),a=agOf(t);return `${{"Motion":"The ball and the bodies keep moving until somebody is open.","Pace and space":"They spread the floor and let threes fly.","Run and gun":"They push every rebound and shoot before you're set.","Post-centric":"It goes inside first, and the threes come off the kick-out.","Grind it out":"Long possessions, one good shot, low scores."}[z.off]} ${{"Man-to-man":"They guard you straight up.","2-3 zone":"They sit in a zone and dare you to shoot over it.","Full-court press":"They press after makes, so have a ball handler ready.","Pack line":"They pack the lane and give you jumpers.","Switch everything":"They switch every screen, so hunt the mismatch."}[z.def]} ${["","They hardly ever foul or gamble.","They don't gamble much.","","They reach, jump passing lanes and crash the glass.","They gamble on everything. Fake them and they'll foul or fly by."][a]}`.trim();}
function ctTags(t){return `<span class="tag" style="font-weight:700">${esc(ctOf(t))}</span><span class="tag amb">${esc(AGN[agOf(t)])}</span>`;}
/* ---- fit: does this player's game match how a coach plays? 0 is ordinary for his position, 1 is a clear fit */
const SFO={"Motion":{pas:1,mid:.5,thr:.35,drb:.25},"Pace and space":{thr:1.5,drb:.25,pas:.25},"Run and gun":{spd:1.1,fin:.5,dnk:.4,drb:.2},"Post-centric":{fin:.8,reb:.6,dnk:.25,idf:.25},"Grind it out":{pdf:.6,idf:.5,reb:.6,mid:.2}},SFD={"Man-to-man":{pdf:.8,idf:.3},"2-3 zone":{blk:.6,reb:.4,idf:.4},"Full-court press":{spd:.6,stl:.9,pdf:.2},"Pack line":{idf:.5,reb:.6,pdf:.3},"Switch everything":{pdf:.5,spd:.3,idf:.3}};
let SFN=null;
function sfNorm(){const k=S.year+"|"+S.teams.length;if(SFN&&SFN.k===k)return SFN;const o={k};["G","W","B"].forEach(p=>o[p]={});const acc={};S.teams.forEach((t,i)=>{if(i%%3)return;t.roster.forEach(p=>{const x=X(p),K=XK.filter(z=>z!=="ft"),m=K.reduce((a,z)=>a+x[z],0)/K.length;K.forEach(z=>{const a=acc[p.pos+z]||(acc[p.pos+z]=[0,0,0]),v=x[z]-m;a[0]++;a[1]+=v;a[2]+=v*v;});});});Object.keys(acc).forEach(q=>{const a=acc[q],m=a[1]/a[0];(o[q[0]]||(o[q[0]]={}))[q.slice(1)]=[m,Math.max(3,Math.sqrt(Math.max(0,a[2]/a[0]-m*m)))];});return SFN=o;}
function sfitZ(p){const x=X(p),N=sfNorm()[p.pos]||{},K=Object.keys(N),m=K.reduce((a,z)=>a+x[z],0)/(K.length||1),o={};K.forEach(z=>o[z]=clamp((x[z]-m-N[z][0])/N[z][1],-2.5,2.5));return o;}
function sfDot(z,W){let a=0,b=0;for(const k in W){a+=(z[k]||0)*W[k];b+=W[k]*W[k];}return a/Math.sqrt(b||1);}
function sfit(p,st){try{const z=sfitZ(p);return clamp(sfDot(z,SFO[st.off]||SFO.Motion)*.68+sfDot(z,SFD[st.def]||SFD["Man-to-man"])*.32,-2,2);}catch(e){return 0;}}
function sfMul(p,t,k){return clamp(Math.exp(sfit(p,styleOf(t))*k),.45,2.2);}
/* a tag for your own board */
function fitTag(p){const f=sfit(p,styleOf(T(S.user)));return f>=.62?`<span class="tag" style="background:#1f8f4d;color:#fff;font-weight:700">Fits your style</span>`:f<=-.75?`<span class="tag" style="opacity:.75">Not your style</span>`:"";}
/* coaches we don't know anything about play the way their roster can. Runs when a new game or a real roster comes in */
function ctRoster(){try{SFN=null;S.teams.forEach(t=>{const c=t.coach;if(!c||t.id===S.user||CSTYLE[((c.fn||"")+" "+(c.ln||"")).trim()])return;const Z=playable(t).slice(0,8).map(sfitZ);if(!Z.length)return;const avg=W=>Z.reduce((a,z)=>a+sfDot(z,W),0)/Z.length;let b=null;Object.keys(CTY).forEach(o=>{const a=avg(SFO[o]);Object.keys(CTY[o]).forEach(d=>{const w=CTY[o][d][1];if(w<1)return;const v=(a*2.6+avg(SFD[d])*1.3)+Math.log(w)*.75-Math.log(-Math.log(clamp(ctH(c,o+d),.0001,.9999)))*.62;if(!b||v>b.v)b={v,o,d};});});if(b){c.off=b.o;c.def=b.d;c.ag=ctAg(c);c.ty=1;}});}catch(e){console.warn("ctRoster",e);}}"""%HJ+s[j:]
# new coaches: something that hangs together
r(',off:pick(Object.keys(OFFS)),def:R()<.45?"Man-to-man":pick(Object.keys(DEFS))};}','};}')
r('function newCoach(pr){','function newCoach(pr){return ctFix(newCoach0(pr));}\nfunction newCoach0(pr){')
r('if(!t.coach.off){t.coach.off=pick(Object.keys(OFFS));t.coach.def=R()<.45?"Man-to-man":pick(Object.keys(DEFS));}return','if(t.coach.ty!==1)ctFix(t.coach);return')
r('if(cs){t.coach.off=cs[0];t.coach.def=cs[1];}','if(cs){t.coach.off=cs[0];t.coach.def=cs[1];t.coach.ag=cs[2];t.coach.ty=1;}')
r('S.coach.off=s.off;S.coach.def=s.def;calcStr();}','S.coach.off=s.off;S.coach.def=s.def;S.coach.ag=c?agOf({id:-1,coach:c}):3;calcStr();}')
# your own: how aggressive
r('<div class="sm muted">${DEFS[s.def]}</div>\n','<div class="sm muted">${DEFS[s.def]}</div>\n <label class="sm" style="display:block;margin-top:12px">Aggressiveness<select data-act="cstyle" data-k="ag" style="width:100%;margin:4px 0">${[1,2,3,4,5].map(k=>`<option value="${k}" ${k===agOf(T(S.user))?"selected":""}>${AGN[k]}</option>`).join("")}</select></label><div class="sm muted">${AGD[agOf(T(S.user))]}</div>\n <div style="margin-top:12px"><span class="sm muted">That makes you a</span> <b>${esc(ctOf(T(S.user)))}</b> <span class="sm muted">coach. Recruits and transfers who fit it are marked, and they listen a little more.</span></div>\n')
r('if(a==="cstyle"){S.coach[el.dataset.k]=el.value;','if(a==="cstyle"){S.coach[el.dataset.k]=el.dataset.k==="ag"?+el.value:el.value;')
# where it shows
r('<div class="row" style="gap:6px;margin-top:8px;flex-wrap:wrap"><span class="tag amb">${esc(st.off)}</span><span class="tag amb">${esc(st.def)}</span></div><div class="sm muted" style="margin-top:6px">${esc(OFFS[st.off])} ${esc(DEFS[st.def])}</div></div>','<div class="row" style="gap:6px;margin-top:8px;flex-wrap:wrap">${ctTags(t)}<span class="tag">${esc(st.off)}</span><span class="tag">${esc(st.def)}</span></div><div class="sm muted" style="margin-top:6px">${esc(ctWhat(t))}</div></div>')
r('return `${esc(s.off)} / ${esc(s.def)} · <b style=','return `${esc(ctOf(o))}, ${esc(AGN[agOf(o)].toLowerCase())} · <b style=')
r('tx(`Coach ${coachName(T1)}`,tx0,','tx(`Coach ${coachName(T1).replace(/^coach\\b\\s*/i,"")}   ·   ${ctOf(T1)}`,tx0,')
r(' away from ${f.name}.`)',' away from ${f.name}. He\'s a ${ctOf(t).toLowerCase()} coach.`)')
r('${t.name} promoted ${t.coach.fn} ${t.coach.ln} to head coach.`','${t.name} promoted ${t.coach.fn} ${t.coach.ln} to head coach. He\'s a ${ctOf(t).toLowerCase()} coach.`')
# ---- building a roster that fits
r('function aiGain(t,r){return ri(4,7)*','function aiGain(t,r){return ri(4,7)*clamp(Math.exp(sfit(r,styleOf(t))*.30),.6,1.6)*')
r('(r.st>=4?[1,1.7,4]:[1,2.4,7])[hcNear(x,r)]).id)','(r.st>=4?[1,1.7,4]:[1,2.4,7])[hcNear(x,r)]*sfMul(r,x,.55)).id)')
r('function recMult(r){return pullOf(r)*(.55+fitScore(r)/100*.9);}','function recMult(r){return pullOf(r)*(.55+fitScore(r)/100*.9)*clamp(1+sfit(r,styleOf(T(S.user)))*.10,.88,1.15);}')
r('const r=free.shift();r.to=t.id;','let b9=0,v9=-9;for(let i=0;i<Math.min(9,free.length);i++){const v=sfit(free[i],styleOf(t))-i*.16;if(v>v9){v9=v;b9=i;}}const r=free.splice(b9,1)[0];r.to=t.id;')
r('while(set.size<n&&g++<30&&c.length)set.add(pick(c).id);\n e.su','while(set.size<n&&g++<30&&c.length)set.add(wpick(c,x=>sfMul(p,x,.9)).id);\n e.su')
r('const k=S.portal.findIndex(e=>e.from!==t.id&&e.p.ovr<=t.pr*.4+52);if(k<0)return;','let k=-1,v9=-9,n9=0;const so=styleOf(t);for(let i=0;i<S.portal.length&&n9<10;i++){const e=S.portal[i];if(e.from===t.id||e.p.ovr>t.pr*.4+52)continue;const v=sfit(e.p,so)-n9*.12+((e.su||[]).some(q=>q[0]===t.id)?.8:0);n9++;if(v>v9){v9=v;k=i;}}if(k<0)return;')
r('return `<span class="tag" style="font-weight:700">${esc(archOf(p))}</span>`+','return `<span class="tag" style="font-weight:700">${esc(archOf(p))}</span>`+(S&&S.user>=0&&(p.st!==undefined&&p.to!==undefined||(S.portal||[]).some(e=>e.p===p))?fitTag(p):"")+')
r("t.coach.ag=cs[2];t.coach.ty=1;}","t.coach.ag=cs[2];t.coach.ty=1;}else{t.coach.ty=0;t.coach.off=t.coach.def=undefined;ctFix(t.coach);}")
r(" applyRealCoaches();T(S.user).coach=null;"," applyRealCoaches();ctRoster();T(S.user).coach=null;")
r(" applyRealCoaches();const w=S;S=keep;return w;}"," applyRealCoaches();ctRoster();const w=S;S=keep;return w;}")
r('p.home="";p.school="";p.sv=2;}\n   return p;});});return n;}','p.home="";p.school="";p.sv=2;}\n   return p;});});ctRoster();return n;}')
r('const n=applyRealCoaches();toast(','const n=applyRealCoaches();ctRoster();toast(')
r('Coach ${esc(coachName(o))} · ${esc(st.off)} / ${esc(st.def)}${lastN','Coach ${esc(coachName(o))} · ${esc(st.off)}, ${esc(st.def.toLowerCase())}${lastN')
r(' <div class="sm muted" style="margin:6px 0">Report accuracy:',' <div class="panel sm" style="margin-top:8px"><div class="row" style="gap:6px;flex-wrap:wrap">${ctTags(o)}</div><div style="margin-top:6px">${esc(ctWhat(o))}</div></div>\n <div class="sm muted" style="margin:6px 0">Report accuracy:')
r('<span class="tag">${esc(c.off||"Motion")}</span><span class="tag">${esc(c.def||"Man-to-man")}</span></div></div>','${ctTags(t)}<span class="tag">${esc(c.off||"Motion")}</span><span class="tag">${esc(c.def||"Man-to-man")}</span></div></div>')
# simulated games: hands everywhere means steals, turnovers and whistles
r('+(sty.off==="Run and gun"?1.5:0))),tST=Math.max(2,Math.round(6.5+gauss()*2))','+(sty.off==="Run and gun"?1.5:0)+(BXO?({"Full-court press":1.8}[styleOf(BXO).def]||0)+(agOf(BXO)-3)*.75:0))),tST=Math.max(2,Math.round(6.5+(agOf(t)-3)*.9+(sty.def==="Full-court press"?1.2:0)+gauss()*2))')
r('tPF=Math.max(10,Math.round(17+gauss()*3));','tPF=Math.max(10,Math.round(17+(agOf(t)-3)*1.2+gauss()*3));')
r("const bh=makeBox(h,hs),hp=LASTPLAYED,ba=makeBox(a,as),ap=LASTPLAYED;","BXO=a;const bh=makeBox(h,hs),hp=LASTPLAYED;BXO=h;const ba=makeBox(a,as),ap=LASTPLAYED;BXO=null;")
r("function boxDetail(t,L,d,pts){","let BXO=null;/* who the box is against */\nfunction boxDetail(t,L,d,pts){")
r('${stageTag(r)}${needInfo().need[r.pos]>0?`<span class="tag">Need</span>`:""}','${stageTag(r)}${needInfo().need[r.pos]>0?`<span class="tag">Need</span>`:""}${fitTag(r,1)}')
r('${need[p.pos]>0?` <span class="tag">Need</span>`:""} <span class="sm muted">${cls(p)} · ${esc(fromName(e))}','${need[p.pos]>0?` <span class="tag">Need</span>`:""} ${fitTag(p,1)} <span class="sm muted">${cls(p)} · ${esc(fromName(e))}')
r('function fitTag(p){const f=sfit(p,styleOf(T(S.user)));return','function fitTag(p,sm){const f=sfit(p,styleOf(T(S.user)));if(sm)return f>=.62?`<span class="tag" style="background:#1f8f4d;color:#fff;font-weight:700">Fits you</span>`:"";return')
r('else if(UI.rFilter==="need")list=list.filter(r=>needInfo().need[r.pos]>0);','else if(UI.rFilter==="need")list=list.filter(r=>needInfo().need[r.pos]>0);else if(UI.rFilter==="style"){const s9=styleOf(T(S.user));list=list.filter(r=>sfit(r,s9)>=.62);}')
r('["bat","My battles"],["need","Positions I need"]','["bat","My battles"],["need","Positions I need"],["style","Fits your style"]')
r('[["all","Everyone"],["need","Positions I need"],["afford"','[["all","Everyone"],["need","Positions I need"],["style","Fits your style"],["afford"')
r('if(fl==="need")list=list.filter(e=>need[e.p.pos]>0);else if(fl==="afford")','if(fl==="need")list=list.filter(e=>need[e.p.pos]>0);else if(fl==="style"){const s9=styleOf(T(S.user));list=list.filter(e=>sfit(e.p,s9)>=.62);}else if(fl==="afford")')
open("index_fo.html","w").write(s)
print("ok ident")
