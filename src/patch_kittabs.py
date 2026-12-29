# One team's uniforms at a time, with a tab for each team up top. L1 and R1 switch. What's picked has a check on it, so it can't be confused with the cursor
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
i=s.index("function kitPanel(g,o){");j=s.index("\n",i)
s=s[:i]+"""function kitPanel(g,o){const u=T(S.user),hm=g.h===S.user;if(UI.kitG!==g.id){UI.kitG=g.id;if(UI.kit!=="c"&&UI.kit!=="x")UI.kit=null;UI.kit2=null;UI.kitT="kit";}
 const K=kitPair(u,o,hm),tb=UI.kitT==="kit2"?1:0,au=!UI.kit2,t=tb?o:u,on=tb?"kit2":"kit",w0=K[tb].w,
 tab=(t,i)=>`<button class="ktb${i===tb?" on":""}" data-act="arcset" data-k="kitt" data-v="${i?"kit2":"kit"}" aria-pressed="${i===tb}">${kitPic(t,K[i].w,46)}<span><b>${esc(t.name)}</b><small>${i?"Computer":"You"}: ${KNM[K[i].w].toLowerCase()}${i&&au?" (auto)":""}</small></span></button>`,
 card=w=>{const p=w===w0&&!(tb&&au);return `<button class="ktc${p?" on":""}${tb&&au&&w===w0?" au":""}" data-act="arcset" data-k="${on}" data-v="${w}" aria-label="${esc(t.name)} ${KNM[w]}" aria-pressed="${w===w0}">${kitPic(t,w,96)}<span>${KNM[w]}</span></button>`;};
 return `<div class="ktt"><div class="sm muted">Uniforms</div>${GP.use?`<div class="sm muted">L1 / R1 to switch teams</div>`:""}</div><div class="ktbs">${tab(u,0)}${tab(o,1)}</div><div class="ktcs" style="grid-template-columns:repeat(${kAll(t).length+tb},1fr)">${tb?`<button class="ktc${au?" on":""}" data-act="arcset" data-k="kit2" data-v="auto" aria-pressed="${au}"><i>Auto</i><span>Won't clash</span></button>`:""}${kAll(t).map(card).join("")}</div>${kitNear(K[0],K[1])?`<p class="sm" style="color:var(--amber,#f2a900);margin:6px 0">These two are close in color, so it will be harder to tell the teams apart.</p>`:""}`;}
/* the shoulder buttons flip between the two teams */
function kitSwap(d){if(!document.querySelector('.modal [data-k="kitt"]'))return false;const b=document.querySelector(`.modal [data-k="kitt"][data-v="${d>0?"kit2":"kit"}"]`);if(b&&!b.classList.contains("on")){b.click();const e=document.querySelector('.modal .ktc[aria-pressed="true"]');if(e)gpFocus({e});}return true;}"""+s[j:]
r('else if(el.dataset.k==="kit2")UI.kit2=v==="auto"?null:v;','else if(el.dataset.k==="kitt")UI.kitT=v;else if(el.dataset.k==="kit2")UI.kit2=v==="auto"?null:v;')
r(" if(S&&!ARC&&!UI.modal&&!S.qm){if(hit(4)||hit(5)){"," if(UI.modal&&(hit(4)||hit(5))&&kitSwap(hit(5)?1:-1))return;\n if(S&&!ARC&&!UI.modal&&!S.qm){if(hit(4)||hit(5)){")
r(".arc-dm{position:absolute;inset:0;",""".ktt{display:flex;justify-content:space-between;margin-top:6px}.ktbs{display:grid;grid-template-columns:1fr 1fr;gap:0;margin-top:6px}
.ktb{display:flex;align-items:center;gap:10px;text-align:left;padding:7px 12px;background:rgba(255,255,255,.04);border:0;border-bottom:3px solid rgba(255,255,255,.14);color:inherit;opacity:.72;cursor:pointer;min-width:0}.ktb.on{background:rgba(255,255,255,.12);border-bottom-color:var(--amber,#f2a900);opacity:1}.ktb canvas{margin:0!important;flex:none}.ktb span{min-width:0}.ktb b{display:block;font-size:1.05rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ktb small{opacity:.8;font-size:.8rem}
.ktcs{display:grid;gap:8px;background:rgba(255,255,255,.06);padding:10px;margin-bottom:10px}
.ktc{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:5px;padding:9px 2px 7px;background:rgba(0,0,0,.22);border:0;border-radius:4px;color:inherit;cursor:pointer;min-width:0;font-weight:600;font-size:.88rem}.ktc canvas{max-width:100%}.ktc i{flex:1;display:grid;place-items:center;font-style:normal;font-size:1.15rem;font-weight:700}
.ktc.on{background:rgba(255,255,255,.2)}.ktc.on::after{content:"✓";position:absolute;top:6px;right:6px;width:1.5em;height:1.5em;display:grid;place-items:center;border-radius:50%;background:#2fae62;color:#fff;font-weight:800;font-size:.95rem}.ktc.au{background:rgba(255,255,255,.12)}
.arc-dm{position:absolute;inset:0;""")
open("index_fo.html","w").write(s)
print("ok kittabs")
