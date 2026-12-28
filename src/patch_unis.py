# Pick what both teams wear, not just yours
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("w=home?\"h\":\"a\";const K0=kitOf(u,w),opts=","w=home?\"h\":\"a\";const K0=kitOf(u,w);if([\"h\",\"a\",\"c\",\"x\"].includes(UI.kit2)&&kHas(o,UI.kit2))return [K0,kitOf(o,UI.kit2)];const opts=")
i=s.index("${(()=>{const u=T(S.user),hm=g.h===S.user;if(UI.kitG!==g.id)");j=s.index("})()}",i)+5
s=s[:i]+s[j+1:]
r("""<div class="sm muted">Minutes per half</div><div class="seg" style="flex-wrap:wrap">${AMINS""","""${kitPanel(g,o)}<div class="sm muted" style="margin-top:8px">Minutes per half</div><div class="seg" style="flex-wrap:wrap">${AMINS""")
r("function kitRow(t,W){","""/* close enough in color that you'd pass to the wrong man */
function kitNear(a,b){return Math.abs(lxn(a.base)-lxn(b.base))<.20&&cdst(a.base,b.base)<.36;}
function kitPanel(g,o){const u=T(S.user),hm=g.h===S.user;if(UI.kitG!==g.id){UI.kitG=g.id;if(UI.kit!=="c"&&UI.kit!=="x")UI.kit=null;UI.kit2=null;}const [k0,k1]=kitPair(u,o,hm),au=!UI.kit2,col=(t,k,on)=>`<div><div class="row sm" style="gap:6px;margin-bottom:4px;min-height:36px"><b class="grow">${esc(t.name)}</b><span class="muted">${on==="kit"?"You":`<button class="btn sm" data-act="arcset" data-k="kit2" data-v="auto" aria-pressed="${au}" title="Picks whatever doesn't clash with yours" style="${au?"outline:2px solid var(--amber,#f2a900);outline-offset:-2px":""}">Auto</button>`}</span></div><div style="display:grid;grid-template-columns:repeat(${kAll(t).length},1fr);gap:6px">${kAll(t).map(w=>`<button class="btn" data-act="arcset" data-k="${on}" data-v="${w}" aria-label="${esc(t.name)} ${KNM[w]}" aria-pressed="${w===k.w}" style="padding:7px 2px 5px;${w===k.w?"outline:2px solid var(--amber,#f2a900);outline-offset:-2px":""}">${kitPic(t,w,74)}<span class="sm">${KNM[w]}</span></button>`).join("")}</div></div>`;return `<div class="sm muted" style="margin-top:4px">Uniforms</div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(290px,100%),1fr));gap:12px;margin:6px 0 4px">${col(u,k0,"kit")}${col(o,k1,"kit2")}</div>${kitNear(k0,k1)?`<p class="sm" style="color:var(--amber,#f2a900)">These two are close in color, so it will be harder to tell the teams apart.</p>`:""}`;}
function kitRow(t,W){""")
r('else if(el.dataset.k==="kit")UI.kit=v;','else if(el.dataset.k==="kit")UI.kit=v;else if(el.dataset.k==="kit2")UI.kit2=v==="auto"?null:v;')
open("index_fo.html","w").write(s)
print("ok unis")
