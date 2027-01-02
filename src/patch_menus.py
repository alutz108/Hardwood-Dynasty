# Home always goes home, an awards page that keeps each league's honors at the top, and plain shorts. Runs after patch_alts
import os,re
F=os.environ.get("HF","index_fo.html");s=open(F,encoding="utf8").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
# ---------- pages remember the last tab you had open, but only tabs of their own, and Home is always the dashboard.
# "Full calendar" on Home used to be saved as Home's own tab, so Home kept opening the calendar
r('cxGo((UI.cxL||(UI.cxL={}))[P[0]]||P[2][0][0])','cxGo(cxTab(P))',3)
r('const i=cxLoc()[0];(UI.cxL||(UI.cxL={}))[CXP[i][0]]=v;cxGo(v);','cxKeep(v);cxGo(v);')
r('(UI.cxL||(UI.cxL={}))[CXP[pi][0]]=k;cxGo(k);','cxKeep(k);cxGo(k);')
r('function cxGo(k){','''const cxTab=P=>{const v=P[0]==="home"?0:(UI.cxL||{})[P[0]];return v&&P[2].some(x=>x[0]===v)?v:P[2][0][0];};
const cxKeep=k=>{const P=CXP.find(p=>p[2].some(x=>x[0]===k));if(P)(UI.cxL||(UI.cxL={}))[P[0]]=k;};
function cxGo(k){''')
# ---------- awards
r('"rank|rank|aw":()=>cxCols(cxH3(awardsView()))','"rank|rank|aw":cxAwards')
i=s.index('function awardsView(){');j=s.index('function histView(){',i)
s=s[:i]+r'''/* which set of awards is showing, and who won in it */
function awNow(){const A=S.awards;if(!A||!A.pre)return null;const v=A.post&&UI.seg.aw!=="pre"?"post":"pre",X=A[v],cf=UI.confView||T(S.user).conf;return {v,X,cf,C:X.conf[cf],pre:v==="pre",opts:[["pre","Preseason"]].concat(A.post?[["post","Postseason"]]:[])};}
const awHon=(X,pre,mop)=>[[X.poy,"Player of the Year"]].concat(pre?[]:[[X.coy,"Coach of the Year"],[X.dpoy,"Defensive Player of the Year"],[X.foy,"Freshman of the Year"]],!pre&&mop?[[mop,"Final Four Most Outstanding Player"]]:[]).filter(x=>x[0]);
const awCf=c=>/ (League|Conference)$/.test(c)?c:/^(ACC|SEC|MAC|MAAC|CAA|MEAC|SWAC|NEC|UAC|ASUN|SoCon)$/.test(c)?"the "+c:c;
/* phones: one list for the country, one for each league */
function awardsView(){const N=awNow();if(!N)return `<p class="muted">Awards begin with the next season.</p>`;const {v,X,cf,C,pre,opts}=N,P=pre?"Preseason ":"",w=UI.seg.awc==="conf"?"conf":"nat",hon=L=>`<div class="list">${L.map(([s,l])=>awItem(s,P+l)).join("")}</div>`;
 let h=(opts.length>1?seg("aw",opts,v):"")+seg("awc",[["nat","National"],["conf","Conference"]],w);if(pre)h+=`<p class="sm muted">Postseason awards are announced after the conference tournaments.</p>`;
 if(w==="nat")return h+`<h2>National honors</h2>`+hon(awHon(X,pre,X.mop))+awList(`${P}All-America first team`,X.first)+awList("Second team",X.second)+awList("Third team",X.third);
 return h+`<h2>${esc(cf)} honors</h2>`+confSelect(cf)+(C?hon(awHon(C,pre))+awList(`${P}All-${esc(cf)} first team`,C.first)+awList("Second team",C.second):"");}
/* computers: the country's honors, the league's honors, and the teams, each in its own column */
function cxAwards(){const N=awNow();if(!N)return cxE("Awards begin with the next season.");const {v,X,cf,C,pre,opts}=N,P=pre?"Preseason ":"";
 const nums=s=>{const m=/([\d.]+) ppg, ([\d.]+) rpg, ([\d.]+) apg/.exec(s.line||"");return m?m.slice(1).map(z=>`<i>${z}</i>`).join(""):"";},me=s=>s.t===S.user?" me":"";
 const row=s=>{const t=T(s.t);return `<div class="aw-r${me(s)}">${badge(t,26)}<b>${esc(s.n)}</b><span>${[s.pos,s.yr,t.name].filter(Boolean).map(esc).join(" · ")}</span><em>${nums(s)}</em></div>`;};
 const team=(n,L)=>`<div class="aw-t"><h4>${n}<em><i>Pts</i><i>Reb</i><i>Ast</i></em></h4>${(L||[]).map(row).join("")||`<p class="cx-e">No selections.</p>`}</div>`;
 const hon=L=>L.map(([s,l])=>{const t=T(s.t);return `<div class="aw-h${me(s)}">${badge(t,36)}<div><small>${P+l}</small><p><b>${esc(s.n)}</b><span>${[s.pos,s.yr,t.name,nums(s)?"":s.line].filter(Boolean).map(esc).join(" · ")}</span></p></div><em>${nums(s)}</em></div>`;}).join("");
 return `<div class="aw"><div class="aw-b">${opts.length>1?seg("aw",opts,v):`<p class="cx-e">Postseason awards come out after the conference tournaments.</p>`}<label>Conference ${confSelect(cf)}</label></div><div class="cx-p aw-g" data-sc="a"><section>${cxH("National honors")}${hon(awHon(X,pre,X.mop))}${cxH(esc(cf)+" honors")}${C?hon(awHon(C,pre)):cxE("No selections.")}</section><section>${cxH(P+"All-America")}${team("First team",X.first)}${team("Second team",X.second)}${team("Third team",X.third)}</section><section>${cxH(`${P}All-${esc(cf)}`)}${C?team("First team",C.first)+team("Second team",C.second):cxE("No selections.")}</section></div></div>`;}
'''+s[j:]
r('const awCf=c=>/ (League|Conference)$/.test(c)?c:/^(ACC|SEC|MAC|MAAC|CAA|MEAC|SWAC|NEC|UAC|ASUN|SoCon)$/.test(c)?"the "+c:c;\n','')
k=s.index('.cx-h{display:flex;align-items:baseline');s=s[:k]+'''.aw{display:flex;flex-direction:column;height:100%;min-height:0}.aw-b{display:flex;align-items:center;justify-content:space-between;gap:1rem;margin-bottom:.7rem;flex:none}.aw-b .seg,.aw-b .cx-e{margin:0!important}.aw-b label{display:flex;align-items:center;gap:.6rem;color:var(--mu);font-size:.92rem;white-space:nowrap}.aw-b select{width:15rem!important;margin:0!important}
.aw-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.5rem;align-items:start;flex:1}.aw-h,.aw-r{display:flex;align-items:center;background:var(--pn)}.aw-h{gap:.75rem;padding:.3rem .75rem;margin-bottom:.16rem}.aw-h>div{flex:1;min-width:0}.aw-h small{display:block;color:var(--am,#f6b42c);font-size:.8rem;line-height:1.25;font-weight:600}.aw-h p{display:flex;align-items:baseline;gap:.6rem;margin:0}.aw-h b{font:600 1.08rem/1.3 var(--rg);color:#fff;white-space:nowrap}.aw-h span{flex:1;min-width:0;color:#b9c4d0;font-size:.86rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.aw-r{gap:.6rem;padding:.28rem .7rem;margin-bottom:.14rem;font-size:.95rem}.aw-r b{font-weight:600;color:#fff;white-space:nowrap}.aw-r span{flex:1;min-width:0;color:#b9c4d0;font-size:.84rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.aw em{display:flex;font-style:normal;flex:none}.aw em i{width:2.5rem;text-align:right;font-style:normal;font-variant-numeric:tabular-nums;color:#e6ecf2}
.aw-g section>.cx-h:not(:first-child){margin-top:.95rem}.aw-t{margin-bottom:.8rem}.aw-t h4{display:flex;justify-content:space-between;align-items:baseline;margin:0 0 .25rem;padding:0 .7rem 0 0;font:600 .95rem/1.3 var(--rg);color:#dfe6ee}.aw-t h4 em i{color:var(--mu);font-size:.8rem;font-weight:500}.aw .me{box-shadow:inset .22rem 0 0 var(--t);background:var(--p2)}
'''+s[k:]
# ---------- nothing printed on the shorts but the school's own stripes and panels
i=s.index('/* the word down the leg */');j=s.index('function hpJerseys(A,W){',i);s=s[:i]+s[j:]
r('kLeg(c,K,kSX(-1.80),kSY(9.3),105,0);const v=[K.trim,K.num,K.base].find(z=>cdst(z,K.sb)>.35)||(lxn(K.sb)>.5?KSK:KSW);ofMark(c,ofBrand(K.t),512+292,690,30,v);});','});')
r('ofMark(c,ofBrand(t),X(1.35),YS(7.95),U*.13,cdst(K.trim,K.sb)>.35?K.trim:K.num);','')
r('\n kLeg(c,K,X(-1.82),YS(9.5),U*.62,.15);/* jersey */','\n /* jersey */')
i=s.index('/* the left leg of the shorts */');j=s.index('function lgBoot(){',i);s=s[:i]+s[j:]
i=s.index('<button class="${LG.un?"on":""}" aria-pressed="${LG.un}" data-act="lg" data-v="un">Shorts:');j=s.index('</button>',i)+9;s=s[:i]+s[j:]
open(F,"w",encoding="utf8").write(s);print("menus ok",len(s))
