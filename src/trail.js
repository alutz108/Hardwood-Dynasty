/* ============ the trail: recruiting that every school plays at ============
   Every school has the same week you do: so many points, so many scholarships, positions it needs, and a list of players it
   thinks it can get. Winning makes the phone calls easier. Nobody is safe until he signs. */
const rxLate=()=>S.phase==="off"&&S.step===3,rxSum=()=>S.phase==="off"&&S.step===5,rxLive=()=>S.phase==="season"||rxLate()||rxSum(),rxRolled=()=>S.phase==="off"&&S.rolled===S.year+1;
/* the three classes. cl: 0 seniors, 1 juniors, 2 sophomores */
const rxAll=()=>S.recruits.concat(S.jr||[],S.so||[]);
function rxR(id){id=+id;const f=r=>r.id===id;return S.recruits.find(f)||(S.jr||[]).find(f)||(S.so||[]).find(f)||null;}
const rxPool=k=>k==="jr"?S.jr||[]:k==="so"?S.so||[]:S.recruits,RXCN=["Senior","Junior","Sophomore"];
const rxCy=r=>S.year+1+(r.cl||0)+(rxRolled()?1:0);
/* whole numbers, but fair about the leftovers */
const rxRd=v=>{const f=Math.floor(v);return f+(R()<v-f?1:0);};
/* what kind of program a player ranked here usually ends up at */
const RXT=[[1,93],[25,88],[60,82],[125,75],[250,64],[400,54],[600,44],[785,36],[1170,24]];
function rxTp(k){if(k<=1)return RXT[0][1];for(let i=1;i<RXT.length;i++)if(k<=RXT[i][0]){const a=RXT[i-1],b=RXT[i];return a[1]+(b[1]-a[1])*(k-a[0])/(b[0]-a[0]);}return 24;}
/* program heat: how this season is going against what people expected, the poll, and last March while it's still fresh */
let RXH={},RXHK="";
function rxHeat(t){const k=S.slot+"|"+S.year+"|"+S.phase+"|"+S.day;if(RXHK!==k){RXH={};RXHK=k;}if(RXH[t.id]!==undefined)return RXH[t.id];const g=t.w+t.l,p=g?t.w/g:.5,rk=rankOf(t.id),off=S.phase==="off",lr=off?t.tb.rd:t.lrd,ld=({2:1.5,3:2.5,4:4,5:5,6:6.5}[lr]||0)*(off?1:clamp(1-S.day/28,0,1));
 return RXH[t.id]=clamp((g?(p-expW(t))*31*Math.min(1,g/12):0)+(rk?rk<=5?4:rk<=10?3:rk<=18?2:1:0)+ld,-13,12);}
const rxHeatTx=h=>h>=7?"On fire":h>=3?"Hot":h>-2?"Steady":h>-5?"Cooling off":"Ice cold",rxHeatCl=h=>h>=3?"W":h<=-2?"L":"mu";
/* how hard it is for a player this good to say no to a program this big. 1 or so: he's right in your range */
function rxPull(t,r){const n=hcNear(t,r),tp=rxTp(r.rk||600)-(n===2?5:n?2:0)-(r.bond&&r.bond.t===t.id?12:0);return clamp(1.28/(1+Math.exp((tp-t.pr-rxHeat(t)-7)/8.5)),.04,1.25);}
function pullOf(r){return rxPull(T(S.user),r);}
const rxPullTx=v=>v>=.88?"Strong":v>=.6?"Fair":v>=.32?"Reach":"Long shot";
/* the longer he's been listening to somebody, the less each call moves him */
const rxDim=v=>clamp(1.28-v/100,.18,1.1);
/* where a race stands before you get there. The closer he is to deciding, the further along it is */
function rxStart(t,r){const m=r.cl===2?.02:r.cl===1?.2:clamp(1-((r.dw===undefined?10:r.dw)+2)/22,.05,.95),n=hcNear(t,r);return clamp(rxPull(t,r)*(13+46*m)*(.75+R()*.5)+R()*8+(n===2?6:n?2:0)+(r.bond&&r.bond.t===t.id?r.bond.v:0),0,88);}
function hcInt(r,t){if(r.trk)return r.int;return Math.round(rxStart(t,r)*.72);}
/* the week he makes up his mind. 19 and up is the spring */
function rxDw(r){const u=R(),s=r.st>=4?[.09,.26,.80]:r.st===3?[.06,.20,.74]:[.04,.16,.64];return u<s[0]?0:u<s[1]?ri(1,3):u<s[2]?ri(4,15):ri(16,20);}
function suitors(r){if(!r.su){const tp=rxTp(r.rk||600),w9=r.st>=4?17:14;let c=S.teams.filter(t=>t.id!==S.user&&Math.abs(t.pr-tp)<w9);if(c.length<14)c=S.teams.filter(t=>t.id!==S.user&&Math.abs(t.pr-tp)<30);
 /* a good local school is always in it */S.teams.forEach(t=>{if(t.id!==S.user&&hcNear(t,r)===2&&t.pr>=tp-24&&t.pr<=tp+32&&!c.includes(t))c.push(t);});
 const n=r.st>=4?10:r.st===3?8:6,set=new Set();let g=0;if(r.bond&&r.bond.t!==S.user)set.add(r.bond.t);while(set.size<n&&g++<90)set.add(wpick(c,x=>clamp(lvRoom(x)/3,.25,1.5)*Math.pow(x.pr,r.st>=5?3.4:r.st>=3?2.3:.8)*(r.st>=4?[1,1.7,4]:[1,2.4,7])[hcNear(x,r)]*sfMul(r,x,.55)).id);r.su=[...set].map(id=>[id,rxRd(rxStart(T(id),r))]);}return r.su;}
/* ---- what he wants, and what you know about it */
const SRG=(()=>{const o={};return s=>{if(!o.n){o.n=1;Object.entries(SREG).forEach(([k,v])=>v.split(" ").filter(Boolean).forEach(x=>o[x]=k));}return o[s];};})();
function rxHome(t,r){if(!r||r.intl)return 60;const h=r.hs||(r.home&&/, [A-Z]{2}$/.test(r.home)?r.home.slice(-2):""),a=hcTeamSt(t);if(!h||!a)return 60;if(a===h)return 96;if((NB[h]||"").split(" ").includes(a))return 81;return SRG(a)===SRG(h)?65:46;}
function wants(r){if(!r.iw){const w={};CATS.forEach(c=>w[c]=0);const tilt=r.st>=4?{"NBA development":2.8,"Winning":2.4,"Coach prestige":2,"Facilities":1.4,"Tradition":1.5,"Playing time":1.9,"Close to home":1.4,"NIL":1.2}:r.st===3?{"Playing time":2.6,"Winning":1.7,"Close to home":2,"Coach prestige":1.4,"NBA development":1.2,"Tradition":1.4,"Facilities":1.2,"NIL":.9}:{"Playing time":3.4,"Close to home":2.4,"Winning":1.4,"Facilities":1.1,"Tradition":1.1,"Coach prestige":1.2,"NBA development":.6,"NIL":.7};
 let pool=CATS.slice();[3,2,2,1].forEach(lv=>{const c=wpick(pool,x=>tilt[x]);w[c]=lv;pool=pool.filter(x=>x!==c);});r.iw=w;if((r.sl||[]).some(e=>e[0]==="home")&&w["Close to home"]<2)w["Close to home"]=2;}
 else if(r.iw["Winning"]===undefined)CATS.forEach(c=>r.iw[c]=r.iw[c]||0);return r.iw;}
/* some players will not sign with a school that falls short on the one thing they care about most */
const RXG=[52,57,62,67,72,77,82];
function rxDb(r){if(r.db!==undefined)return r.db;r.db=0;const w=wants(r),c=CATS.find(k=>w[k]>=3),p=r.st>=5?.8:r.st===4?.7:r.st===3?.5:.3;if(!c||c==="NIL"||R()>p)return 0;if(c==="Close to home"){r.db=[c,R()<.5?77:62];return r.db;}
 const L=suitors(r).map(s=>gradeFor(T(s[0]),c,r)).sort((a,b)=>a-b),m=L.length?L[Math.floor(L.length*.4)]:60;r.db=[c,RXG.slice().reverse().find(x=>x<=m)||52];return r.db;}
const rxFail=(t,r)=>{const d=rxDb(r);return !!d&&gradeFor(t,d[0],r)<d[1];};
const rxDbTx=d=>d[0]==="Close to home"?(d[1]>70?"He won't go further than the next state over.":"He won't leave his part of the country."):`He won't sign anywhere below a ${gradeLetter(d[1])} in ${catLow(d[0])}.`;
function rxKn(r){if(!r.kn){r.kn={};const n=(r.rk<=60&&!r.cl?1:0)+(tieOf(r)?1:0)+((r.sl||[]).some(e=>e[0]==="home")?1:0);if(r.ph&&r.ph.length||r.pu){CATS.forEach(c=>r.kn[c]=1);r.kd=1;}else for(let i=0;i<n;i++)rxLearn(r);}return r.kn;}
/* he tells you one more thing, usually something that matters to him */
function rxLearn(r,cat){const k=r.kn||(r.kn={}),w=wants(r),L=CATS.filter(c=>!k[c]);if(!L.length)return null;const c=cat&&!k[cat]?cat:wpick(L,x=>[.35,1,2,2.6][w[x]]);k[c]=1;/* four real wants: once you have them, the rest is noise */if(CATS.filter(x=>w[x]>0&&k[x]).length>=4)CATS.forEach(x=>k[x]=1);if(r.db&&r.db[0]===c&&R()<.75)r.kd=1;return c;}
const rxKnown=(r,c)=>!!rxKn(r)[c],rxAllKn=r=>CATS.every(c=>rxKnown(r,c));
/* the dealbreaker, once he has told you about it */
const rxDbSeen=r=>{const d=rxDb(r);return d&&r.kd&&rxKnown(r,d[0])?d:null;};
/* ---- scouting, one skill at a time */
function rxSk(r){if(!r.sks){const L=CXDK[POSMAP[r.pos]||"W"].concat(XK),n=r.scl!==undefined?[1,4,8,99][r.scl]:(r.cl?0:r.rk<=100?4:1)+(tieOf(r)?3:0);r.sks={};rxSee(r,n);}return r.sks;}
function rxSee(r,n){const k=r.sks||(r.sks={}),O=[...new Set(CXDK[POSMAP[r.pos]||"W"].concat(XK))].filter(x=>!k[x]);const got=[];while(n-->0&&O.length){const i=Math.min(O.length-1,Math.floor(R()*R()*O.length*1.3));got.push(O[i]);k[O.splice(i,1)[0]]=1;}return got;}
function scl(r){const n=Object.keys(rxSk(r)).length;return n>=XK.length-1?3:n>=8?2:n>=4?1:0;}
/* the rankings are people's opinions. nz is how wrong they are about him right now */
const rxNz=()=>{const u=R();return u<.075?ri(5,10):u<.15?-ri(5,10):gauss()*1.8;},rkTrue=r=>r.pot*.6+r.ovr*.4,rkV=r=>rkTrue(r)+(r.nz||0);
let RXQ={},RXQK="";
function rxGem(r){const k=S.slot+"|"+S.year+"|"+S.week+"|"+(rxRolled()?1:0),c=r.cl||0;if(RXQK!==k){RXQ={};RXQK=k;}if(!RXQ[c]){const v=rxPool(["sr","jr","so"][c]).filter(x=>!x.juco).map(rkTrue).sort((a,b)=>b-a);RXQ[c]=[25,125,405,785].map(n=>v[Math.min(v.length-1,n-1)]||0);}const v=rkTrue(r),q=RXQ[c],s=v>=q[0]?5:v>=q[1]?4:v>=q[2]?3:v>=q[3]?2:1;return s-r.st;}
/* you only know if you've been in his gym, or have the whole book on him */
const rxGemSeen=r=>(r.gm||scl(r)>=3)&&!r.juco?rxGem(r):0;
const rxGemTag=r=>{const g=rxGemSeen(r);return g>=1?`<span class="tag" style="background:#12472e;color:#8ff0bd;border-color:#1f7a4f">Sleeper</span>`:g<=-1?`<span class="tag" style="background:#4c1d1d;color:#ffb3aa;border-color:#8a3530">Overrated</span>`:"";};
/* ---- promises */
const RXP={m15:["15 minutes a game","He'll be in the rotation as a freshman.",10,4,15],m25:["25 minutes a game","A big role from the first day.",20,7,25],start:["A starting spot","He starts most nights as a freshman.",24,8,0],spot:["Nobody else at his spot","You won't take another player at his position this year.",12,5,0]};
const rxPm=r=>r.pm||[],rxTr=()=>S.tr===undefined?60:S.tr,rxTrTx=v=>v>=75?"Your word is gold":v>=50?"People trust you":v>=30?"People have doubts":"Nobody believes you";
function rxPmPt(r){return rxPm(r).reduce((a,k)=>Math.max(a,RXP[k]?RXP[k][2]:0),0)*(.5+rxTr()/120);}
const rxNm=r=>`${r.fn} ${r.ln}`;
function rxPromise(id,k){const r=rxR(id)||((S.portal||[]).find(e=>e.p.id===+id)||{}).p,e=(S.portal||[]).find(x=>x.p.id===+id);if(!r||!RXP[k])return;const L=(e?e.pm:r.pm)||[],set=v=>{if(e)e.pm=v;else r.pm=v;},w=e?e.wn:wants(r),d=Math.max(1,Math.round(RXP[k][3]*(.55+.35*(w["Playing time"]||0))*(.5+rxTr()/120)*(e?1.6:1)));
 if(L.includes(k)){set(L.filter(x=>x!==k));if(e)e.int=clamp(e.int-d-5,0,100);else r.int=clamp(r.int-d-5,0,100);toast(`You took it back. ${r.fn} isn't happy.`);}
 else{if(L.length>=2){toast("Two promises is plenty");return;}if(k==="m15"&&L.includes("m25")||k==="m25"&&L.includes("m15"))set([k]);else set(L.concat(k));if(e)e.int=clamp(e.int+d,0,100);else{r.int=clamp(r.int+d,0,r.off?100:70);rxLearn(r,"Playing time");}toast(`Promised ${r.fn} ${RXP[k][0].toLowerCase()}`);}
 NEEDC=null;save();rxPmOpen(id);}
/* somebody new at his position breaks a promise */
function rxSpot(p,why){if(!S)return;S.recruits.forEach(r=>{if(r.id===p.id||r.to!==S.user&&!(r.off&&r.to===null)||r.pos!==p.pos||!rxPm(r).includes("spot"))return;r.pm=r.pm.filter(k=>k!=="spot");S.tr=clamp(rxTr()-6,0,100);r.int=clamp(r.int-24,0,100);r.pmb=1;inboxAdd("Recruiting",`${rxNm(r)} says you broke your word.`,`You told him nobody else was coming in at his position, then you took ${rxNm(p)}${why?" "+why:""}.${r.sgn?" He's signed, but he won't forget it.":" He may start listening to other schools."}`,"recruit");});}
/* ---- what each contact costs */
const RXC={ask:5,call:5,home:25,hcv:40,tape:5,watch:15,letter:3};
const rxBusy=r=>r.lc===S.week,rxOwn=r=>r.to===S.user,rxElse=r=>r.to!==null&&r.to!==S.user;
/* can you still talk to him? Yes, until he signs with somebody */
const rxOpen=r=>rxLive()&&!r.cut&&!(r.sgn&&!rxOwn(r));
const rxCap=r=>r.off||rxOwn(r)?100:70;
function rxAdd(r,d){const b=r.int;r.int=clamp(r.int+(d>=0?rxRd(d):-rxRd(-d)),0,Math.max(b,rxCap(r)));return r.int-b;}
function hitChance(r,cat,kind,real){const kn=real||rxKnown(r,cat),w=kn?wants(r)[cat]:1.2,g=gradeFor(T(S.user),cat,r),used=recentUses(r,cat),pp=pipeOf(r);return clamp(.40+(g-66)/62+w*.06-used*.12+coachLvl("Recruiter")*.03+(tieOf(r)?.06:0)+(pp.hs?.08:pp.aau?.05:0)+(kind==="home"&&(cat==="Coach prestige"||cat==="Playing time")?.06:0),.06,.86);}
function pitchEV(r,cat,kind){const w=rxKnown(r,cat)?wants(r)[cat]:1.05,h=hitChance(r,cat,kind),g=gradeFor(T(S.user),cat,r);return h*[.1,.75,1.1,1.45][Math.round(w)]*(g/80)-(1-h)*.25;}
function doPitch(r,kind,cat){const base=({call:[4,6],home:[10,15],hcv:[14,20]})[kind]||[4,6],w=wants(r)[cat],g=gradeFor(T(S.user),cat,r),used=recentUses(r,cat),h=hitChance(r,cat,kind,true),was=rxKnown(r,cat);
 r.pu=r.pu||{};r.pu[cat]=(r.pu[cat]||0)+1;r.ph=(r.ph||[]).filter(x=>S.week-x[0]<3);r.ph.push([S.week,cat]);rxLearn(r,cat);if(kind!=="call"){rxLearn(r);if(rxDb(r))r.kd=r.kd||rxKnown(r,r.db[0])?1:0;}
 const hit=R()<h,m=pullOf(r)*rxDim(r.int)*clamp(1+sfit(r,styleOf(T(S.user)))*.10,.88,1.15)*(rxElse(r)?.6:1)*(r.cl?.8:1);let d;if(w===0){d=hit?ri(0,1):-ri(0,1);r.int=clamp(r.int+d,0,rxCap(r));}else if(hit){d=rxAdd(r,Math.max(.6,ri(base[0],base[1])*[.1,.75,1.1,1.45][w]*(g/80)*Math.pow(.86,used)*m));}else d=rxAdd(r,-ri(base[0],base[1])*.22);
 r.lastP={cat,hit,d,w:S.week,k:kind};return {hit,d,w,nw:!was};}
function pitchMsg(r,cat,res){const nw=res.nw?` That one is ${["","nice to have","important","a must-have"][res.w]} for him.`:"";if(res.w===0)return `${r.fn} shrugged at your ${catLow(cat)} pitch. He doesn't care about it.`;return (res.hit?`${r.fn} liked your ${catLow(cat)} pitch (+${res.d}).`:`${r.fn} didn't buy your ${catLow(cat)} pitch (${res.d}).`)+nw;}
const rxLead=r=>{const L=topSchools(r).filter(e=>e[0]!==S.user);return L.length?L[0][1]:0;};
function canCommitUser(r){return r.to===null&&r.off&&schAvail()>0&&!rxFail(T(S.user),r)&&r.int>=96&&r.int-rxLead(r)>=12&&(r.cl?false:(r.stg||0)>=1);}
/* ---- everything you can do with one player */
function recAct(id,kind,cat){const r=rxR(id);if(!r)return;const done=m=>{if(m)toast(m);save();if(UI.recOpen===r.id&&UI.modal)openRecruit(r.id);else render();};
 if(kind==="offer"){if(r.off){if(rxOwn(r)){toast("He's committed to you");return;}r.off=0;r.int=Math.max(0,r.int-10);r.plan=0;done("Offer pulled");return;}if(r.sgn||r.cut){toast(r.cut?"He cut you from his list":"He already signed");return;}if(!r.cl&&S.recruits.filter(x=>x.off&&x.to===null).length>=schAvail()+5){toast("Too many open offers for your scholarships");return;}if(r.cl===2){toast("Too early for that. Start with a letter.");return;}r.off=1;const d=rxAdd(r,(r.cl?5:7)*pullOf(r)+1);if(!r.cl){const B=cxBB();if(!B.includes(r.id))B.push(r.id);}done(`Scholarship offered (+${d})`);return;}
 if(kind==="visit"){rxVisOpen(id);return;}
 if(!rxLive()){toast("Recruiting is closed right now");return;}
 if(kind==="tape"||kind==="scout"||kind==="watch"){const c=RXC[kind==="watch"?"watch":"tape"];if(scl(r)>=3&&(r.gm||kind!=="watch")){toast("You've seen everything he does");return;}if(r.scw===S.week){toast("One look a week");return;}if(S.pts<c){toast("Not enough recruiting points");return;}S.pts-=c;r.scw=S.week;const got=rxSee(r,kind==="watch"?5:3);let m=`Saw ${got.length} skill${got.length===1?"":"s"}: ${got.slice(0,3).map(k=>`${XN[k].toLowerCase()} ${sc(X(r)[k])}`).join(", ")}`;if(kind==="watch"){r.gm=1;const g=rxGem(r);rxAdd(r,2.2*Math.min(1,pullOf(r)+.3));m=(g>=1?"He's better than his ranking. ":g<=-1?"He isn't as good as his ranking. ":"About what everybody says he is. ")+m;}done(m);return;}
 if(!rxOpen(r)){toast(r.cut?"He cut you from his list":"He already signed");return;}
 if(rxBusy(r)){toast("Already contacted this week");return;}
 if(r.cl===2&&kind!=="letter"){toast("You can only write to sophomores");return;}
 if(r.cl===1&&kind==="home"&&!rxSum()){toast("No home visits until the summer before his senior year");return;}
 if(deadPeriod()&&!/call|ask|letter/.test(kind)){toast("Dead period: phone calls only during Championship Week");return;}
 if(kind==="hcv"&&(r.hcv||(r.stg||0)<3&&!rxElse(r))){toast(r.hcv?"You already went to see him":"Save that for when he's down to three schools");return;}
 const cost=RXC[kind];if(S.pts<cost){toast("Not enough recruiting points");return;}S.pts-=cost;r.lc=S.week;let msg;
 if(kind==="ask"){const a=rxLearn(r),b=rxLearn(r);if(rxDb(r)&&rxKnown(r,r.db[0]))r.kd=1;const d=rxAdd(r,1.6*pullOf(r)+.4),w=wants(r),say=c=>c&&`${catLow(c)}: ${IMPN[w[c]].toLowerCase()}`;msg=[a,b].filter(Boolean).length?`${r.fn} opened up. ${[a,b].filter(Boolean).map(say).join(", ")}${d>0?` (+${d})`:""}`:`Good talk with ${r.fn} (+${d})`;}
 else if(kind==="letter"){const d=rxAdd(r,1.6);if(R()<.3)rxLearn(r);msg=`Your letter went out${d?` (+${d})`:""}`;}
 else{if(kind==="hcv")r.hcv=1;if(!CATS.includes(cat))cat=bestPitch(r,kind);const res=doPitch(r,kind,cat);msg=pitchMsg(r,cat,res);}
 if(canCommitUser(r)){commitTo(r,S.user);msg=`${rxNm(r)} committed!`;}
 done(msg);}
function scoutAct(id){recAct(id,"tape");}
/* ---- campus visits. Pick a home game, fill the seats behind the bench, then go win it */
const rxVs=()=>S.vs||(S.vs={});
const rxVisOf=id=>{const V=rxVs(),k=Object.keys(V).find(g=>V[g].includes(+id));return k===undefined?null:G(+k);};
function rxVisGames(){if(S.phase!=="season")return [];return userGames().filter(g=>g.h===S.user&&!g.n&&!g.done&&g.d>=S.day&&g.d<=CONFN);}
/* he's off the board, so his visit is too, and you get the official visit back */
function rxVsTidy(){const V=S.vs;if(!V)return;Object.keys(V).forEach(k=>{V[k]=V[k].filter(id=>{const r=rxR(id);if(!r)return false;const gone=r.cut||r.to!==null&&r.to!==S.user&&(r.sgn||!r.off);if(!gone)return true;if(!r.cl)S.cv++;news(`✂️ ${r.st}★ ${rxNm(r)} called off his visit.`);return false;});const g=G(+k);if(!V[k].length||!g||g.done)delete V[k];});}
/* how good a night it should be, before anybody plays */
function rxNight(g){const o=T(g.a),rk=rankOf(o.id);let v=52+(rk?rk<=10?18:11:clamp((o.pr-50)*.25,-9,9))+(thOf(g)?9:0)+(rivInfo(T(S.user),o)?10:0)+(winProb(S.user,o.id,3.5)-.5)*22;return clamp(Math.round(v),20,99);}
const rxNightTx=v=>v>=82?"Huge night":v>=68?"Great night":v>=52?"Good night":"Quiet night";
function rxVisSet(gid,id){const r=rxR(id),g=G(gid);if(!r||!g)return;const V=rxVs(),L=V[gid]||[],was=rxVisOf(id);if(was&&was.id===gid){V[gid]=L.filter(x=>x!==r.id);if(!V[gid].length)delete V[gid];if(!r.cl)S.cv++;toast(`${r.fn} isn't coming anymore`);save();return true;}
 if(r.vd){toast("He's already been on campus");return;}if(!rxOpen(r)||r.cl===2){toast(r.cl===2?"Too young for a visit":"He isn't open to a visit");return;}if(r.int<(r.cl?14:20)){toast(`${r.fn} won't give up a weekend for you yet`);return;}if(!r.cl&&!r.off){toast("Offer him a scholarship first");return;}if(L.length>=4){toast("Four visitors is the most you can host");return;}if(!r.cl&&S.cv<=0&&!was){toast("No official visits left this season");return;}
 if(was){V[was.id]=V[was.id].filter(x=>x!==r.id);if(!V[was.id].length)delete V[was.id];}else if(!r.cl)S.cv--;(V[gid]=V[gid]||[]).push(r.id);toast(`${r.fn} is coming for ${T(g.a).name}`);save();return true;}
function rxVisit(g,W){const V=S.vs&&S.vs[g.id];if(!V||g.h!==S.user)return;delete S.vs[g.id];const u=T(S.user),o=T(g.a),won=W.id===S.user,mg=Math.abs(g.hs-g.as),rk=g.ar||rankOf(o.id),th=thOf(g),riv=!!rivInfo(u,o),fill=(g.att||0)/Math.max(1,arenaCap(u)),loud=(g.cp||0)>=.78;
 const res=won?6+(rk?rk<=10?4:2.5:0)+(mg>=15?1.5:0)+(riv?1.5:0):mg<=5?-1:mg>=15?-6:-3,crowd=(fill>=.92?2.2:fill<.55?-2:0)+(th?1.8:0)+(loud?2:0),camp=((teamGrade(u,"Facilities")+teamGrade(u,"Tradition"))/2-68)/9,P=V.map(rxR).filter(Boolean),out=[];
 P.forEach(r=>{const w=wants(r),same=P.filter(x=>x!==r&&x.pos===r.pos&&x.id!==r.sib).length,pal=P.some(x=>x!==r&&(x.id===r.sib||aauOf(x)[0]===aauOf(r)[0]&&aauOf(r)[1]!=="Independent")),host=P.some(x=>x!==r&&rxOwn(x));let v=7+res*(w["Winning"]>=2?1.4:1)+crowd+camp*(1+w["Facilities"]*.3)-same*2.6+(pal?3:0)+(host?2:0);
  const d=rxAdd(r,v*Math.pow(pullOf(r),.55)*(r.int>60?.85:1)*(r.cl?.6:1)*(rxElse(r)?.75:1));r.vd=1;r.lc=S.week;CATS.forEach(c=>{r.kn=r.kn||{};r.kn[c]=1;});if(rxDb(r))r.kd=1;const y=same?`didn't love seeing another ${POSNAME[r.pos].toLowerCase()} on the same visit`:pal?"had a blast with his AAU teammate":host?"spent the night with your commit":loud&&won?"couldn't hear himself think, and loved it":won&&rk?`watched you beat No. ${rk}`:won?"liked what he saw":mg>=15?"left at halftime":"saw a tough loss";out.push([r.id,d,y]);if(canCommitUser(r)&&r.dw-S.week<=6)commitTo(r,S.user);});
 S.vlog=S.vlog||[];S.vlog.unshift({y:S.year,d:g.d,o:o.id,w:won?1:0,s:[g.hs,g.as],L:out.map(e=>[e[0],rxNm(rxR(e[0])),e[1],e[2]])});if(S.vlog.length>12)S.vlog.length=12;
 if(out.length)inboxAdd("Recruiting",`Visit report: ${out.length} recruit${out.length>1?"s":""} saw you ${won?"beat":"lose to"} ${o.name}, ${Math.max(g.hs,g.as)}-${Math.min(g.hs,g.as)}`,out.map(([id,d,y])=>{const r=rxR(id);return `${rxNm(r)} (${r.st}★ ${r.pos}) ${y}. ${d>=0?"+":""}${d}, now ${r.int}.`;}).join("\n"),"recruit");}
function homeCrowd(g,W){if(g.h!==S.user||W.id!==S.user||!(g.ar||rankOf(g.a)))return;const V=rxVs()[g.id]||[],L=S.recruits.filter(r=>r.to===null&&!r.cut&&r.int>=22&&!V.includes(r.id)).sort((a,b)=>b.int-a.int).slice(0,8);L.forEach(r=>rxAdd(r,1+R()*1.6));if(L.length)news(`🎟️ ${T(S.user).name}'s win over ranked ${T(g.a).name} got the attention of ${L.length} recruits.`);}
/* the last time out: tell him who's in the building */
function rxTip(){const A=ARC;if(!A||!A.g||S.qm||A.rxS||!A.home)return;A.rxS=1;const L=((S.vs||{})[A.g.id]||[]).map(rxR).filter(Boolean).sort((a,b)=>a.rk-b.rk);if(!L.length)return;setTimeout(()=>{if(ARC===A&&!A.result)arcSay(`${L.length>1?L.length+" recruits are":"A recruit is"} in the building${L.length>1?", led by":":"} ${L[0].st}-star ${rxNm(L[0])}`);},2600);}
/* ---- who's on him: assistants */
const RXS=["Recruiting","Development","Tactics","GA"],RXSN={Recruiting:5,Development:3,Tactics:3,GA:2},rxStaff=k=>k==="GA"?ga():(S.staff||{})[k];
function rxTies(s,k){if(!s)return [];if(!s.ties){const a=wstate(),nb=(NB[a]||"").split(" ").filter(Boolean);s.ties=[a].concat(shuffle(nb).slice(0,k==="Recruiting"?2:1));}return s.ties;}
function staffTies(){return rxTies(S.staff&&S.staff.Recruiting,"Recruiting");}
const rxOn=k=>rxAll().filter(r=>r.as===k&&!r.cut&&!(r.sgn)&&!rxElse(r));
const rxEff=(k,r)=>{const s=rxStaff(k);if(!s)return 0;return (.45+(s.r-40)/42)*({Recruiting:1,Development:.8,Tactics:.8,GA:.6})[k]*(rxTies(s,k).includes(r.hs)?1.5:1);};
function rxAssign(id,k){const r=rxR(id);if(!r)return;if(!k){r.as=null;}else{if(!rxStaff(k)){toast("Nobody has that job right now");return;}if(rxOn(k).filter(x=>x!==r).length>=RXSN[k]){toast(`${rxStaff(k).ln} already has ${RXSN[k]} recruits`);return;}r.as=k;if(!r.rw||r.rw[0]!==rxStaff(k).ln)r.rw=[rxStaff(k).ln,0];toast(`${rxStaff(k).fn} ${rxStaff(k).ln} is on ${r.fn}`);}save();}
/* a man leaves, and the players he brought in have to think about it */
function rxGone(s,k,to){if(!s||!S.recruits)return;const L=rxAll().filter(r=>r.as===k&&r.rw&&r.rw[0]===s.ln&&!r.sgn),lost=[],foll=[];L.forEach(r=>{const w=r.rw[1]||0;r.as=null;r.rw=null;if(!w)return;r.int=clamp(r.int-Math.min(16,3+w*1.5),0,100);if(to&&rxPull(to,r)>=.42&&w>=2){const e=suitors(r).find(x=>x[0]===to.id),v=clamp(Math.round(r.int+w*2.5),20,88);if(e)e[1]=Math.max(e[1],v);else r.su.push([to.id,v]);if(rxOwn(r)&&R()<.4&&lvRoom(to)>0){rxFlip(r,to.id,1);foll.push(r);return;}}lost.push(r);});
 if(foll.length)inboxAdd("Recruiting",`${foll.map(rxNm).join(" and ")} followed ${s.fn} ${s.ln} to ${to.name}.`,"He was the one who recruited them.","recruit");if(lost.length)inboxAdd("Recruiting",`${s.fn} ${s.ln} is gone, and ${lost.length} recruit${lost.length>1?"s":""} noticed.`,`He was the one calling ${lost.slice(0,5).map(rxNm).join(", ")}. Put somebody else on ${lost.length>1?"them":"him"}.`);}
/* a new man brings his phone */
function rxHired(s,k){if(!s||!S.recruits)return;const t=rxTies(s,k),L=S.recruits.concat(S.jr||[]).filter(r=>!r.sgn&&!r.cut&&r.to===null&&t.includes(r.hs)&&pullOf(r)>=.4).sort((a,b)=>a.rk-b.rk).slice(0,14),P=shuffle(L).slice(0,s.r>=65?3:2);if(!P.length)return;P.forEach(r=>{rxAdd(r,8+R()*6);rxLearn(r);rxSee(r,2);r.as=rxOn(k).length<RXSN[k]?k:r.as;r.rw=[s.ln,2];});inboxAdd("Recruiting",`${s.fn} ${s.ln} brought some phone numbers with him.`,`He already knows ${P.map(r=>`${rxNm(r)} (${r.cl?"junior, ":""}${r.st}★ ${r.pos}, ${r.hs})`).join(", ")}.`);}
/* ---- the plan you set once: it runs itself every week */
const RXL=[["Off","Nothing happens unless you do it.",0],["Keep in touch","A call every week.",5],["Steady","Calls, and a home visit every third week.",12],["All in","A home visit every other week, calls in between.",15]];
function rxPlanCost(){return rxAll().filter(r=>r.plan&&rxOpen(r)&&!rxBusy(r)).reduce((a,r)=>a+RXL[r.plan][2],0);}
function rxPlans(){if(!rxLive())return;const B=new Map((S.bb||[]).map((id,i)=>[id,i])),L=rxAll().filter(r=>r.plan&&rxOpen(r)&&!rxBusy(r)).sort((a,b)=>(B.has(a.id)?B.get(a.id):99)-(B.has(b.id)?B.get(b.id):99));
 L.forEach(r=>{const w=Math.abs(S.week)+(r.id%3),un=CATS.filter(c=>!rxKnown(r,c)).length;let k="call";if(un>=5)k="ask";else if(!deadPeriod()&&(r.cl===0||!r.cl||rxSum())&&(r.plan===3&&w%2===0||r.plan===2&&w%3===0)&&S.pts>=25)k="home";if(r.cl===2)k="letter";/* in portal weeks the plans leave most of your points alone */if(S.pts-RXC[k]<(rxLate()?ptsPerWeek()*.62:0))return;const sv=UI.modal,ro=UI.recOpen;S.pts-=RXC[k];r.lc=S.week;if(k==="ask"){rxLearn(r);rxLearn(r);if(rxDb(r)&&rxKnown(r,r.db[0]))r.kd=1;rxAdd(r,1.6*pullOf(r)+.4);}else if(k==="letter")rxAdd(r,1.6);else doPitch(r,k,bestPitch(r,k));if(canCommitUser(r))commitTo(r,S.user);UI.modal=sv;UI.recOpen=ro;});}
/* ---- the week */
function rxWeekGames(){const m={};S.games.forEach(g=>{if(!g.done||g.d<S.day-1||g.d>S.day)return;const wn=g.hs>g.as?g.h:g.a,mg=Math.abs(g.hs-g.as);[[g.h,g.a,g.ar],[g.a,g.h,g.hr]].forEach(([t,o,ork])=>{const e=m[t]||(m[t]={d:0,hm:0}),w=wn===t;e.d+=w?.5+(ork?1.1+(ork<=10?.7:0):0):-.65-(T(o).pr<T(t).pr-12?.9:0)-(mg>=20?.4:0)+(ork&&ork<=10?.35:0);if(t===g.h&&!g.n)e.hm=w?(ork?9:6):mg<=5?-1:-4;});});return m;}
/* every other school works its list */
function rxCpu(L,k,Gm){const plan={},cls={},rm={};S.teams.forEach(t=>rm[t.id]=lvRoom(t));S.recruits.forEach(r=>{if(r.to!==null)cls[r.to]=(cls[r.to]||0)+1;});
 L.forEach(r=>{if(r.sgn)return;const su=suitors(r),top=su.reduce((a,s)=>Math.max(a,s[1]),r.off?r.int:0),vb=r.to!==null;(vb?su.slice().sort((a,b)=>b[1]-a[1]).slice(0,3).concat(su.filter(s=>s[0]===r.to)):su).forEach((s,i,A)=>{if(A.indexOf(s)!==i)return;const t=T(s[0]),pl=rxPull(t,r),ch=clamp(.32+(s[1]-top)/55+(pl-.6)*.5,.03,1.1);(plan[s[0]]=plan[s[0]]||[]).push([r,s,pl,Math.pow(Math.max(.02,1-(r.rk||900)/1350),2.6)*ch*(lvPos(t,1)===r.pos?1.3:1)*(vb&&s[0]!==r.to?.8:1)]);});});
 Object.keys(plan).forEach(id=>{const t=T(+id),op=rm[id]-(cls[id]||0),P=plan[id].sort((a,b)=>b[3]-a[3]),n=Math.max(0,op)*2+4,hv=Math.round((40+t.pr*.62)/30),st=styleOf(t),gm=Gm&&Gm[id];
  P.forEach(([r,s,pl],i)=>{const mine=r.to===+id,vb=r.to!==null&&!mine;let v=s[1];if(gm)v+=gm.d*(.5+.3*(wants(r)["Winning"]||0))*(v>=12?1:.4);
   if(mine)v+=.7;else if(op<=0&&!vb)v-=.8;else if(i<n){const e=i<hv?R()<.55?6.6:2.8:R()<.82?2.8:0;v+=e*k*pl*(.5+fitFor(t,r)/100*.9)*clamp(1+sfit(r,st)*.12,.85,1.2)*(.7+R()*.6)*rxDim(v)*(vb?.8:1);
    if(gm&&gm.hm&&!s[2]&&!r.cl&&!vb&&(r.stg||0)>=1&&R()<.2){s[2]=1;const d=(7+gm.hm)*Math.pow(pl,.55)*(v>60?.85:1);v+=d;if(r.off&&r.int>=30&&r.st>=3&&(rxOwn(r)||r.plan||(S.bb||[]).includes(r.id)))news(`✈️ ${r.st}★ ${rxNm(r)} visited ${t.name} and saw ${gm.hm>0?"a win":"a loss"}.`);}}
   else v-=.3;
   if(rxFail(t,r))v=Math.min(v,58);s[1]=clamp(rxRd(v),0,100);});});}
/* the player changes his mind */
function rxFlip(r,to,q){const was=r.to,a=T(was).name,b=T(to).name;r.to=to;r.cwk2=S.week;r.fl=(r.fl||0)+1;if(was===S.user){const e=suitors(r).find(s=>s[0]===to);if(e)e[1]=Math.max(e[1],r.int+6);r.as=null;r.plan=0;}if(!q)news(was===S.user?`💔 ${r.st}★ ${rxNm(r)} decommitted from ${a} and flipped to ${b}.`:to===S.user?`🧢 ${r.st}★ ${r.pos} ${rxNm(r)} (#${r.rk}) flipped! He backed out on ${a} and picked up the ${b} hat.`:`🔄 ${r.st}★ ${rxNm(r)} flipped from ${a} to ${b}.`);if(to===S.user)rxSpot(r);
 if(r.st>=4||to===S.user||was===S.user)try{story("Recruiting",`${rxNm(r)} flips from ${a} to ${b}`,`The No. ${r.rk} player in the class was committed to ${a}, but ${b} never stopped calling. It's only a verbal until he signs.`,[to,was],26+r.st*3);}catch(e){}}
function rxReopen(r,why){const a=T(r.to).name,me=r.to===S.user;r.to=null;r.sgn=0;r.dw=S.week+ri(1,3);r.stg=Math.min(2,r.stg||2);if(me){r.int=Math.max(20,r.int-18);news(`💔 ${r.st}★ ${rxNm(r)} decommitted from ${a}${why?". "+why:""}.`);}else if(r.st>=4||r.off)news(`🔓 ${r.st}★ ${rxNm(r)} is open again after backing out on ${a}${why?". "+why:""}.`);}
function stageUp(r){const w=S.week,d=r.dw===undefined?(r.dw=rxDw(r)):r.dw,s=r.stg||0,k=w>=d-2?3:w>=d-6?2:w>=d-10?1:0;/* lists stay long the first month, so there's time to get in on him */return Math.max(s,d>w+1?Math.min(k,w<3?1:w<5?2:3):k);}
function commitTo(r,tid){const others=topSchools(r).filter(e=>e[0]!==tid).slice(0,2).map(e=>T(e[0]).name),u=T(S.user).name;r.to=tid;r.cwk2=S.week;hcPair(r,tid);if(tid===S.user){r.int=Math.min(100,r.int+9);if(!r.plan)r.plan=0;news(`🧢 ${r.st}★ ${r.pos} ${rxNm(r)} (#${r.rk}${r.cl?", a junior":""}) picked up the ${u} hat${others.length?` over ${others.join(" and ")}`:""} at his commitment ceremony!`);rxSpot(r);}else{const e=suitors(r).find(s=>s[0]===tid);if(e)e[1]=Math.min(100,e[1]+10);if(r.st>=5&&!r.cl)news(`🧢 5★ ${rxNm(r)} (No. ${r.rk}) committed to ${T(tid).name}${others.length?` over ${others.join(" and ")}`:""}.`);else if(r.off||r.int>=40)news(`${r.st}★ ${rxNm(r)} committed to ${T(tid).name} over ${u}. It's a verbal, so he can still change his mind.`);}}
function recruitDecisions(){const cls={},rm={},u=T(S.user);S.teams.forEach(t=>rm[t.id]=lvRoom(t));S.recruits.forEach(r=>{if(r.to!==null)cls[r.to]=(cls[r.to]||0)+1;});/* good programs keep a spot open for the kind of player they usually get */const room=(id,r)=>{if(id===S.user)return schAvail()>0;const a=rm[id]-(cls[id]||0),g=T(id).pr-rxTp(r.rk||900);return a>0&&(g<8||(g<16?a>=2&&S.week>=5||S.week>=15:a>=3&&S.week>=12||S.week>=19));},take=(r,id)=>{commitTo(r,id);cls[id]=(cls[id]||0)+1;};
 S.recruits.forEach(r=>{if(r.sgn)return;
  if(r.to!==null){/* a verbal: somebody can still talk him out of it */const own=r.to===S.user,e=suitors(r).find(s=>s[0]===r.to),vc=own?r.int:e?e[1]:60,L=topSchools(r).filter(s=>s[0]!==r.to&&(s[0]!==S.user||r.off)&&room(s[0],r)&&!rxFail(T(s[0]),r)),b=L[0];if(b&&b[1]>vc+5&&R()<(own?.3:.36)){cls[r.to]--;cls[b[0]]=(cls[b[0]]||0)+1;rxFlip(r,b[0]);return;}
   if(own&&b&&b[1]>vc-4&&(r.wv||-9)<S.week-3){r.wv=S.week;inboxAdd("Recruiting",`${rxNm(r)} is wavering.`,`${T(b[0]).name} is still recruiting him and has closed the gap. He isn't signed. Call him, get him on campus, or have an assistant stay on him.`,"recruit");}
   if(own&&rxFail(u,r)&&R()<.10){cls[r.to]--;rxReopen(r,r.db?rxDbTx(r.db):"");}return;}
  let ent=topSchools(r).filter(([id])=>id!==S.user||inRace(r));if(!ent.length)return;const ns=stageUp(r);
  if(ns>(r.stg||0)){r.stg=ns;cutTo(r,STGN[ns]);ent=topSchools(r).filter(([id])=>id!==S.user||inRace(r));if(ns===3){r.cd=Math.max(S.week,r.dw);if(r.cd>S.week&&r.off&&ent.some(e=>e[0]===S.user))news(`📅 ${r.st}★ ${rxNm(r)} will announce ${r.cd>18?"this spring":"in week "+r.cd}. Final three: ${ent.slice(0,3).map(e=>T(e[0]).name).join(", ")}.`);}else if(ns===2&&r.off&&ent.some(e=>e[0]===S.user)&&r.st>=3)news(`📋 ${r.st}★ ${rxNm(r)} cut his list to five, and ${u.name} made it.`);}
  if(r.stg===1&&S.week>=5&&inRace(r)&&ent.findIndex(e=>e[0]===S.user)>=10&&R()<.25)cutTo(r,10);
  let el=ent.filter(([id])=>room(id,r)&&(id!==S.user||r.off)&&!rxFail(T(id),r));if(!el.length&&S.week>=r.dw+2)el=ent.filter(([id])=>room(id,r)&&(id!==S.user||r.off));if(!el.length){if(S.week>=r.dw&&(r.wt||0)<6){r.wt=(r.wt||0)+1;rxMore(r,rm,cls);}return;}const gap=el[0][1]-(el[1]?el[1][1]:0);
  if(el[0][1]>=97&&gap>=12&&(r.stg||0)>=1){take(r,el[0][0]);return;}
  if(S.week<r.dw)return;if(gap<3&&(r.wt||0)<2&&S.week<21){r.wt=(r.wt||0)+1;r.dw=S.week+1;r.cd=r.dw;if(r.off&&el.slice(0,2).some(e=>e[0]===S.user)&&r.wt===1)news(`📅 ${r.st}★ ${rxNm(r)} pushed back his decision. It's between ${el.slice(0,2).map(e=>T(e[0]).name).join(" and ")}.`);return;}
  take(r,el[0][0]);});}
/* everybody he liked is full, so new schools get in on him */
function rxMore(r,rm,cls){const tp=rxTp(r.rk||900),has=new Set(r.su.map(s=>s[0])),c=S.teams.filter(t=>t.id!==S.user&&!has.has(t.id)&&rm[t.id]-(cls[t.id]||0)>0&&Math.abs(t.pr-tp)<15),lv=Math.max(30,rxLead(r)-6);for(let i=0;i<3&&c.length;i++){const t=wpick(c,x=>Math.pow(x.pr,2.2)*[1,1.8,4][hcNear(x,r)]);if(r.su.some(s=>s[0]===t.id))continue;r.su.push([t.id,Math.round(clamp(lv*(.75+R()*.35),12,85))]);}if(r.su.length>12)r.su=r.su.sort((a,b)=>b[1]-a[1]).slice(0,12);}
/* your own players on the list: what the week did to them */
function rxMine(Gm){const me=Gm&&Gm[S.user],mv=(r,k)=>{if(r.sgn&&rxOwn(r))return;let d=0;if(me&&(r.off||r.int>=20))d+=me.d*(.5+.3*(wants(r)["Winning"]||0))*k;if(r.as&&rxStaff(r.as)&&!rxElse(r)){if(!r.rw||r.rw[0]!==rxStaff(r.as).ln)r.rw=[rxStaff(r.as).ln,0];r.rw[1]++;d+=rxEff(r.as,r)*pullOf(r)*rxDim(r.int)*k*1.15;if(R()<.4)rxLearn(r);}
  else if(r.int>10&&r.lc!==S.week-1&&r.lc!==S.week)d-=rxOwn(r)?1.15:.9*k;if(rxFail(T(S.user),r)&&r.int>58&&!rxOwn(r))d-=2.2;if(r.nilOff&&r.to===null)d+=clamp(r.nilOff/RVAL[r.st],0,1.4)*.9*pullOf(r);if(d)rxAdd(r,d);if(!r.off&&r.int>70)r.int=70;};
 S.recruits.forEach(r=>mv(r,1));(S.jr||[]).forEach(r=>mv(r,.5));(S.so||[]).forEach(r=>{if(r.int>8&&R()<.25)r.int--;});}
/* the younger classes move slower */
function rxYoung(Gm,k){(S.jr||[]).forEach(r=>{if(r.to!==null)return;suitors(r).forEach(s=>{const t=T(s[0]);let v=s[1]+rxPull(t,r)*(.4+R()*1.1)*rxDim(s[1])*k;if(Gm&&Gm[s[0]])v+=Gm[s[0]].d*.3;s[1]=clamp(rxRd(v),0,86);});});}
function rxTick(k,Gm){try{rxMine(Gm);}catch(e){console.warn("mine",e);}rxCpu(S.recruits,k,Gm);rxYoung(Gm,k);recruitDecisions();}
function ptsPerWeek(){return Math.round((40+T(S.user).pr*.6+staffFx("Recruiting")+(hasTrait("Ace recruiter")?6:0))*(S.phase==="off"?1.35:1));}
function recruitWeek(){
 cxSnap();S.week++;S.pts=ptsPerWeek();weeklyMorale();nilRequests();const Gm=rxWeekGames();rxTick(1,Gm);recruitCalendar();recruitEvents();suspensionCheck();practiceWeek();autoRecruit();rxPlans();rxPmWeek();rxVsTidy();try{scoutWeek();boardMid();if(S.week%4===0)devReport();if(hasTrait("Players' coach"))T(S.user).roster.forEach(p=>p.mor=clamp(moodOf(p)+1,0,100));}catch(e){}
 try{S.recruits.filter(r=>r.to===null&&!r.cut&&inRace(r)&&r.off&&r.stg===3&&r.dw===S.week+1).forEach(r=>inboxAdd("Recruiting",`${r.st}★ ${rxNm(r)} announces next week. You're in his final three.`,"Last chance: go see him yourself, make him a promise, or make one more strong pitch.","recruit"));}catch(e){}
}
/* early signing: most sign, and the ones who don't are worth worrying about */
function rxSignEarly(){let n=0;const wait=[];S.recruits.forEach(r=>{if(r.to===null||r.sgn)return;const own=r.to===S.user,e=suitors(r).find(s=>s[0]===r.to),vc=own?r.int:e?e[1]:60,b=topSchools(r).filter(s=>s[0]!==r.to)[0],gap=vc-(b?b[1]:0);if(R()<(gap>=8?.93:gap>=0?.6:.3)){r.sgn=1;if(own)n++;}else if(own)wait.push(r);});return {n,wait};}
/* one round in the spring or the summer */
function rxRound(){S.week++;S.pts=ptsPerWeek();cxSnap();rxTick(rxSum()?1.5:1.7,null);if(rxSum()){(S.jr||[]).concat(S.so||[]).forEach(r=>{if(r.as&&rxStaff(r.as))rxAdd(r,rxEff(r.as,r)*.6);});rxRise();}autoRecruit();rxPlans();}
/* the summer circuit: players get better, and rankings catch up to the ones people had wrong */
function rxRise(){[S.recruits,S.jr||[]].forEach((L,i)=>{L.forEach(r=>{if(r.juco)return;traits(r);if(r.nz)r.nz*=.8;if(R()<.3){const d=Math.round(gauss()*1.4+(r.arc==="late"?.8:0)+(r.we-3)*.3);r.ovr=clamp(r.ovr+d,30,95);r.pot=Math.max(r.ovr+1,r.pot+Math.round(d*.6));}});rxRank(L,!i);});}
function rxRank(L,nw){const H=L.filter(r=>!r.juco).sort((a,b)=>rkV(b)-rkV(a));H.forEach((r,i)=>{r.prk=r.rk;r.rk=i+1;const ns=starsFor(r.rk);if(nw&&ns!==r.st&&r.rk<=130&&(r.off||ns>=5||r.int>=35))news(`${ns>r.st?"📈":"📉"} ${rxNm(r)} moved ${ns>r.st?"up":"down"} to ${ns}★ in the new rankings (No. ${r.rk}).`);r.st=ns;});}
function rerank(news1){const L=S.recruits.filter(r=>!r.juco);L.forEach(r=>{if(r.nz)r.nz*=.88;});rxRank(L,news1);if(S.jr)rxRank(S.jr);}
/* ---- promises, and whether you keep them */
const rxPmMin=k=>RXP[k]?RXP[k][4]:0;
/* how it's going for one of your players: [on track, what you promised, what he's getting] */
function rxPmStat(p){if(!p.pm||!p.pm.k||!p.pm.k.length||p.pm.y!==S.year)return null;const u=T(S.user),g=Math.max(1,u.w+u.l),mpg=(p.s.min||0)/g,out=[];p.pm.k.forEach(k=>{if(k==="start"){const n=p.pm.n||0,s=p.pm.s||0;out.push([k,!n||s/n>=.6,n?`${s} of ${n} weeks`:"not yet",n?s/n:1]);}else if(k==="m15"||k==="m25"){const m=rxPmMin(k);out.push([k,mpg>=m*.88||g<3,`${mpg.toFixed(0)} a night`,mpg/m]);}});return out.length?out:null;}
function rxPmWeek(){const u=T(S.user),pl=playable(u).slice(0,5);u.roster.forEach(p=>{if(!p.pm||p.pm.y!==S.year)return;if(!(p.inj>0)){p.pm.n=(p.pm.n||0)+1;if(pl.includes(p))p.pm.s=(p.pm.s||0)+1;}const s=rxPmStat(p);if(!s||p.inj>0)return;const bad=s.filter(x=>!x[1]);if(bad.length&&(S.week===4||S.week===8||S.week===12)){p.mor=clamp(moodOf(p)-7,0,100);inboxAdd("Team",`${rxNm(p)} is asking about your promise.`,bad.map(([k,,t])=>`You told him ${RXP[k][0].toLowerCase()}. He's at ${t}.`).join("\n")+"\nFix it on the Rotation screen. If you don't, he'll probably leave, and recruits will hear about it.","staff");}});}
function rxPmEnd(){const u=T(S.user),kept=[],brk=[];u.roster.forEach(p=>{if(!p.pm||p.pm.y!==S.year)return;const s=rxPmStat(p),g=u.w+u.l;if(s&&(p.s.g||0)>=g*.55||s&&!p.injr&&!p.rs){if(s.some(x=>!x[1]||x[3]<.8)){p.pmb=S.year;p.mor=clamp(moodOf(p)-32,0,100);brk.push(p);}else{p.pmk=S.year;p.mor=clamp(moodOf(p)+14,0,100);kept.push(p);}}else if(s&&p.rs){p.pmb=S.year;brk.push(p);}});if(!kept.length&&!brk.length)return;S.tr=clamp(rxTr()+kept.length*5-brk.length*13,0,100);
 inboxAdd("Recruiting",brk.length?`You broke your word to ${brk.map(p=>p.ln).join(" and ")}.`:`You kept your word to ${kept.map(p=>p.ln).join(" and ")}.`,`${kept.length?`Kept: ${kept.map(rxNm).join(", ")}. They're happier, and more likely to stay.\n`:""}${brk.length?`Broken: ${brk.map(rxNm).join(", ")}. Expect them to look around.\n`:""}What recruits say about you: ${rxTrTx(S.tr).toLowerCase()}.`);}
/* when the staff sets the lineup, it keeps your word for you */
const rxPmY=p=>p.pm&&p.pm.y===(S.phase==="off"?S.year+1:S.year)?p.pm.k:null;
function rxPmSt(d){if(!d.some(p=>rxPmY(p)))return d;const o=d.slice();for(let i=5;i<o.length;i++){const k=rxPmY(o[i]);if(!k||!k.includes("start"))continue;let j=-1,v=1e9;for(let n=0;n<5;n++){const q=o[n];if((rxPmY(q)||[]).includes("start"))continue;const w=q.ovr+(q.pos===o[i].pos?-14:SLOTFIT[SLOTS5[n]].includes(o[i].pos)?-6:0);if(w<v){v=w;j=n;}}if(j>=0)[o[i],o[j]]=[o[j],o[i]];}return o;}
function rxPmM(m,d){if(!d.some(p=>rxPmY(p)))return m;m=m.slice();d.forEach((p,i)=>{const k=rxPmY(p);if(!k)return;const w=Math.max(k.includes("start")?20:0,...k.map(rxPmMin));if(!w||m[i]>=w+1)return;let n=w+1-m[i];const O=d.map((q,j)=>j).filter(j=>j!==i&&!rxPmY(d[j])&&m[j]>6).sort((a,b)=>(d[a].pos===p.pos?-20:0)-(d[b].pos===p.pos?-20:0)+d[a].ovr-d[b].ovr);for(const j of O){const t=Math.min(n,Math.max(0,Math.round(m[j]*.35)));m[j]-=t;m[i]+=t;n-=t;if(n<=0)break;}});return m;}
/* give him the minutes you told him he'd get */
function rxPmFix(id){const u=T(S.user),p=u.roster.find(x=>x.id===+id);if(!p||!p.pm)return;const d=lnTake(),m=Math.max(0,...p.pm.k.map(rxPmMin),p.pm.k.includes("start")?20:0);if(p.pm.k.includes("start")){const O=playable(u).map(x=>x.id),i=O.indexOf(p.id);if(i>=5){const c=O.slice(0,5).map(q=>u.roster.find(x=>x.id===q)),same=c.filter(q=>q.pos===p.pos&&!(q.pm&&q.pm.k.includes("start")&&q.pm.y===S.year)).sort((a,b)=>a.ovr-b.ovr)[0]||c.sort((a,b)=>a.ovr-b.ovr)[0],j=O.indexOf(same.id);O[i]=same.id;O[j]=p.id;S.order=O;S.autoLineup=false;}}
 let need=m-(S.mins[p.id]||0);if(need>0){const O=playable(u).filter(q=>q!==p).sort((a,b)=>{const ka=a.pm&&a.pm.y===S.year?1:0,kb=b.pm&&b.pm.y===S.year?1:0;return ka-kb||((S.mins[b.id]||0)-(b.ovr-60)*.8)-((S.mins[a.id]||0)-(a.ovr-60)*.8);});let left=200-lnSum(playable(u));for(let n=0;n<60&&need>left;n++){const q=O.filter(x=>(S.mins[x.id]||0)>4)[n%Math.max(1,Math.min(5,O.length))];if(!q)break;const t=Math.min(1,S.mins[q.id]);S.mins[q.id]-=t;left+=t;}S.mins[p.id]=(S.mins[p.id]||0)+Math.min(need,left);}DCACHE=null;toast(`${p.ln} gets his minutes`);save();render();}
/* ---- next year's class, and the ones behind it */
function hcUsed(){if(!HCU||HCU.y!==S.year||HCU.s!==S){HCU={y:S.year,s:S,n:new Set()};S.teams.forEach(t=>t.roster.forEach(p=>HCU.n.add(p.fn+" "+p.ln)));rxAll().concat(S.signed||[]).forEach(p=>HCU.n.add(p.fn+" "+p.ln));}return HCU.n;}
const rxTheme=not=>wpick(["guard","big","wing","deep","thin","norm"],k=>k==="norm"?2.4:k===not?0:1);
/* a year older: what he does grows a little, and what you know about him carries over */
function rxAge(r){const d=ri(1,3)+(r.st>=4&&R()<.7?1:0);r.ovr=clamp(r.ovr+d,30,92);r.pot=clamp(Math.round(r.pot+gauss()*1.4+(r.st>=4?1.1:.2)),r.ovr+2,99);if(r.x)XK.forEach(k=>{if(k!=="ft")r.x[k]=clamp(r.x[k]+d,20,99);});r.cl=Math.max(0,(r.cl||0)-1);r.trk=1;r.lc=undefined;r.scw=undefined;r.lastP=undefined;r.ph=[];r.stg=0;r.vd=0;r.cut=0;r.yr=1;if(r.nz)r.nz*=.7;return r;}
function rxUp(){/* juniors and sophomores: only the names people already know */const ks=S.clsK,u=T(S.user),mk=(L,C,cl,dn)=>{const n={};L.forEach(r=>n[r.st]=(n[r.st]||0)+1);Object.entries(C).forEach(([s,c])=>{for(let i=n[s]||0;i<c;i++){const b=STARB[s],r=hcRec(+s,{t:ri(b[0],b[1])-dn});r.cl=cl;r.nz=rxNz()*1.25;r.su=undefined;L.push(r);}});L.sort((a,b)=>rkV(b)-rkV(a)).forEach((r,i)=>{r.rk=i+1;r.st=starsFor(i+1);if(!r.trk){r.int=Math.round(rxStart(u,r)*.6);}});return L;};
 S.clsK=S.clsN||(S.clsN=rxTheme(ks));const up=(S.so||[]).map(rxAge),gen=R()<(S.clsN==="deep"?.4:S.clsN==="thin"?.04:.2);S.so=[];
 if(!up.some(r=>r.gen)){const t=hcRec(5,{t:gen?83:80,p:gen?99:97});t.gen=gen?1:0;t.cl=1;t.nz=3;t.su=undefined;up.push(t);}S.jr=mk(up,{5:24,4:96,3:100},1,3);S.clsK=rxTheme(S.clsN);S.so=mk([],{5:18,4:52},2,6);S.clsK=ks;}
/* a new senior class: last year's juniors, and everybody nobody had heard of yet */
function genRecruits(){
 const K=(S.jr||[]).map(rxAge);S.recruits=[];S.jr=[];HCU=null;S.clsK=S.clsN||rxTheme(S.clsK);S.clsN=rxTheme(S.clsK);S.recruits=K.slice();const counts={5:25,4:100,3:280,2:380,1:300},have={};K.forEach(r=>have[r.st]=(have[r.st]||0)+1);
 let top=null;if(!K.length){const gen=R()<(S.clsK==="deep"?.4:S.clsK==="thin"?.04:.2);top=hcRec(5,{t:gen?86:83,p:gen?99:98});top.gen=gen?1:0;S.recruits.push(top);have[5]=1;}
 Object.entries(counts).forEach(([st,c])=>{st=+st;for(let i=have[st]||0;i<c;i++){const r=hcRec(st);r.nz=rxNz();S.recruits.push(r);}});while(S.recruits.length>1085)S.recruits.pop();
 /* seven footers do not grow on trees, but every class has a handful */
 shuffle(S.recruits.filter(r=>r.pos==="B"&&r.st<=4&&r.st>=2&&!r.trk)).slice(0,ri(7,11)).forEach(r=>{r.ht=ri(84,87);delete r.x;delete r.arch;lbBuild(r);});
 const srt=(a,b)=>(b===top)-(a===top)||rkV(b)-rkV(a);S.recruits.sort(srt).forEach((r,i)=>{r.st=starsFor(i+1);r.rk=i+1;});if(!top)top=S.recruits[0];
 for(let j=0;j<40;j++){const st=wpick([2,3,4],x=>[4,4,1][x-2]),r=makeRecruit(st);r.juco=1;r.ovr=clamp(r.ovr+ri(8,14),45,85);r.pot=Math.max(r.ovr+2,r.pot);if(r.intl){delete r.intl;r.hs=wstate();r.city=pickCity(r.hs);}r.school=pick(JUCOS);r.sv=2;S.recruits.push(r);}
 S.recruits.sort(srt);const u=T(S.user);S.recruits.forEach((r,i)=>{r.rk=i+1;r.cl=0;if(r.dw===undefined||r.trk){const sm=r.trk&&R()<(r.st>=4?.12:.05);r.dw=sm?-ri(1,3):rxDw(r);}if(!r.trk){r.su=undefined;r.int=hcInt(r,u);}});S.cv=10;S.vs={};S.no1=top.id;recProfiles();S.recruits.forEach(r=>{if(r.intl)r.school="";});try{hcTell(top);}catch(e){console.warn("class stories",e);}
 S.recruits.forEach(r=>{if(r.bond&&r.su&&r.bond.t!==S.user&&!r.su.some(s=>s[0]===r.bond.t))r.su.push([r.bond.t,rxRd(rxStart(T(r.bond.t),r))]);});rxUp();S.rxv=1;}
/* everybody signs, and the new class starts its summer */
function rxRoll(){S.rolled=S.year+1;rxAll().forEach(r=>{if(r.as&&r.cl===0)r.as=null;});genRecruits();S.week=-4;S.sm=1;S.bb=(S.bb||[]).filter(id=>S.recruits.some(r=>r.id===id)||(S.jr||[]).some(r=>r.id===id));S.pts=0;rxRound();}
const RXM=[["June camps","Rising seniors and juniors are on campuses all month. Call, watch, and get your offers out."],["July live period, first weekend","Every coach in the country is in the same gyms. Go see the players you want."],["July live period, last weekend","One more look before school starts. Some of them will commit any day now."]];
/* who will still be here when this class shows up */
let RXN={},RXNK="";
function rxRet(t){return rxRolled()?t.roster.filter(p=>(p.rs?p.yr:p.yr+1)<4).concat((S.signed||[]).filter(r=>r.to===t.id)):t.roster.filter(lvStay);}
function lvRoom(t){let n;if(rxRolled()){const k=S.slot+"|"+S.year;if(RXNK!==k){RXN={};(S.signed||[]).forEach(r=>RXN[r.to]=(RXN[r.to]||0)+1);RXNK=k;}n=t.roster.filter(p=>(p.rs?p.yr:p.yr+1)<4).length+(RXN[t.id]||0);}else n=t.roster.filter(lvStay).length;return n>=15?0:Math.max(1,13-n);}
function schAvail(){return 15-rxRet(T(S.user)).length-myCommits().length;}
/* a coach leaves: his recruits get to think again */
function rxCarousel(){const n=[];S.recruits.forEach(r=>{if(r.to===null||r.to===S.user)return;const t=T(r.to);if(!t.fired)return;if(R()<(r.sgn?.3:.5)){const w=t.went!==undefined&&t.went!==null?T(t.went):null;if(w&&R()<.4&&lvRoom(w)>0&&rxPull(w,r)>=.45){rxFlip(r,w.id,1);return;}const e=suitors(r).find(s=>s[0]===r.to);if(e)e[1]=Math.max(0,e[1]-30);r.to=null;r.sgn=0;r.dw=19+ri(0,1);r.stg=2;r.rl9=1;if(r.cut&&r.int>=25)r.cut=0;n.push(r);}});n.sort((a,b)=>a.rk-b.rk);if(n.length)inboxAdd("Recruiting",`${n.length} recruits are open again after coaching changes.`,`The best of them: ${n.slice(0,6).map(r=>`${rxNm(r)} (${r.st}★ ${r.pos}, No. ${r.rk})`).join(", ")}. You can call them during the transfer portal weeks.`);}
/* you took another job. Some of your guys come too */
function rxMove(old,id){const t=T(id);rxAll().forEach(r=>{r.as=null;r.plan=0;if(r.to===old&&(!r.sgn||R()<.35)&&!r.cl){if(rxPull(t,r)>=.45&&R()<.45&&lvRoom(t)>0){r.to=id;r.off=1;r.sgn=0;news(`🧢 ${r.st}★ ${rxNm(r)} is following ${S.coach.name} to ${t.name}.`);return;}if(!r.sgn||R()<.5){r.to=null;r.sgn=0;r.dw=19;}}if(r.to===null){r.off=0;const b=r.int;r.trk=0;r.int=Math.round(rxStart(t,r)*.72+b*.35);}});S.bb=[];S.vs={};}
/* ---- an old dynasty, caught up */
function rxFix(){if(!S||!S.recruits||S.qm)return;if(S.rxv===1)return;S.rxv=1;S.cv=(S.cv||0)+5;S.vs={};S.recruits.forEach(r=>{wants(r);if(r.nz===undefined)r.nz=0;r.cl=0;if(r.to===null){r.dw=r.stg===3&&r.cd!==undefined?r.cd:Math.max(S.week+1,S.week+ri(1,Math.max(2,20-S.week)));(r.su||[]).forEach(s=>s[1]=Math.round(s[1]));}else if(r.sgn===undefined)r.sgn=S.earlySigned?1:0;});
 if(!S.clsN)S.clsN=rxTheme(S.clsK);if(!S.jr||!S.jr.length)rxUp();if(S.phase==="off"){if(S.step===5)S.step=6;if(S.step===3)rxPortOpen();}}
/* ---- letting the staff do it */
function autoRecruit(){if(!S.autoRec||!rxLive())return;const nd=schAvail();S.recruits.forEach(r=>{if(r.au&&!r.off)r.au=0;});if(nd<=0)return;const need=needInfo().need,ch=r=>{const b=rxLead(r);return clamp(.35+(r.int-b)/60+(pullOf(r)-.6)*.6,.02,1)*(rxDbSeen(r)&&rxFail(T(S.user),r)?.1:1);},L=keySort(S.recruits.filter(r=>r.to===null&&!r.cut&&(r.off||pullOf(r)>=.42)),r=>Math.pow(Math.max(.05,1-r.rk/1300),2.4)*ch(r)*(need[r.pos]>0?1.35:.9)*(r.au?1.25:1)).slice(0,nd+3);
 S.recruits.forEach(r=>{if(r.au&&r.to===null&&!L.includes(r)){r.off=0;r.au=0;r.plan=0;r.as=null;}});const V=rxVisGames().map(g=>[g,rxNight(g)]).sort((a,b)=>b[1]-a[1]).slice(0,5);
 L.forEach((r,i)=>{if(!r.off){r.off=1;r.au=1;rxAdd(r,7*pullOf(r)+1);}r.plan=i<Math.ceil(S.pts/20)?3:2;if(!r.as){const k=RXS.find(k=>rxStaff(k)&&rxOn(k).length<RXSN[k]);if(k){r.as=k;r.rw=[rxStaff(k).ln,0];}}if(!r.vd&&S.cv>0&&r.int>=24&&!rxVisOf(r.id)){const v=V.find(([g])=>g.d>S.day&&((S.vs||{})[g.id]||[]).length<4&&g.d<=S.day+2*Math.max(2,r.dw-S.week)&&!((S.vs||{})[g.id]||[]).some(id=>(rxR(id)||{}).pos===r.pos));if(v){(rxVs()[v[0].id]=rxVs()[v[0].id]||[]).push(r.id);S.cv--;}}
  if(!rxPm(r).length&&(r.stg||0)>=2&&(wants(r)["Playing time"]||0)>=2&&aheadOf(r)<=1&&S.recruits.filter(x=>rxPm(x).length&&(x.to===S.user||x.to===null&&x.off)).length<3){r.pm=["m15"];rxAdd(r,4);}if((r.stg||0)===3&&!r.hcv&&S.pts>=40&&r.st>=4&&!rxBusy(r)){S.pts-=40;r.hcv=1;r.lc=S.week;doPitch(r,"hcv",bestPitch(r,"home"));}});}
