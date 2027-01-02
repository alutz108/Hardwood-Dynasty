# The game reads a logos folder from the GitHub repository it's served from, and loads the owner's own pictures. Runs after patch_hist
import os
F=os.environ.get("HF","index_fo.html");s=open(F,encoding="utf8").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("/* ---- picking files. A real click opens the window",open("repo.js",encoding="utf8").read()+"/* ---- picking files. A real click opens the window")
# the same loader, run quietly: no screen, no switching logos on for somebody who turned them off, a breath between pictures
r('async function lgImport(files){if(LG.busy)return;LG.busy=1;const say=s=>{const e=document.getElementById("lgSay");if(e)e.textContent=s;},','async function lgImport(files,o9={}){if(LG.busy)return;LG.busy=1;const q9=o9.q,say=s=>{const e=document.getElementById("lgSay");if(e)e.textContent=s;},')
r('if(M9[f]!=="-")H9[M9[f]]=f;lgShow();try{','if(M9[f]!=="-")H9[M9[f]]=f;if(!q9)lgShow();try{')
r('let i=0;for(const n of K){say(`Working on ${++i} of ${K.length}: ${lgNm(n)}`);try{await lgPut(n,B[n]);rep.add.push(n);}catch(e){rep.err.push([B[n].fn,e.message,n]);}if(i%4===0)await new Promise(r=>setTimeout(r,0));}',
  '''let i=0;if(o9.g)K.sort((a,b)=>rlRank(a)-rlRank(b));const one9=async n=>{i++;if(o9.g){await rlIdle();rlPill(`Loading logos, ${i} of ${K.length}`);}say(`Working on ${i} of ${K.length}: ${lgNm(n)}`);try{await lgPut(n,B[n],o9.g);rep.add.push(n);}catch(e){rep.err.push([B[n].fn,e.message,n]);}if(o9.g&&q9&&i===24&&!ARC&&!UI.modal){shBadge.m={};render();}if(i%4===0)await new Promise(r=>setTimeout(r,0));};
  if(o9.g)for(let k=0;k<K.length;k+=8){/* fetch a few ahead, tidy them one at a time */const G=K.slice(k,k+8);G.forEach(n=>{if(B[n].blob.g9)B[n].blob.g9().catch(()=>{});});for(const n of G)await one9(n);}else for(const n of K)await one9(n);
  /* a picture that came from the folder and isn't in it anymore comes down */if(o9.g&&Object.keys(B).length){const in8=new Set(L.map(x=>x.fn));for(const n of Object.keys(LG.m))if(LG.m[n].g&&!B[n]&&!in8.has(LG.m[n].f)){await lgDel(n);rep.gone=(rep.gone||0)+1;}}''')
r('LG.busy=0;LG.rep=rep;if(rep.add.length&&!LG.on)lgOn(1);lgShow();}','LG.busy=0;if(!q9||rep.add.length||rep.un.length)LG.rep=rep;if(rep.add.length&&!LG.on&&(!q9||lsGet("hdLg")!=="0"))lgOn(1);if(!q9)lgShow();return rep;}')
r('async function lgPut(n,x){const r=await lgClean(x.blob,x.fn||x.path),o={n,v:2,','async function lgPut(n,x,g){const r=await lgClean(x.blob.g9?await x.blob.g9():x.blob,x.fn||x.path),o={n,v:2,g:g||x.blob.g9?1:0,')
r('LG.m[r.n]={f:r.f,z:r.z,v:r.v,','LG.m[r.n]={f:r.f,z:r.z,v:r.v,g:r.g||0,')
# look in the folder once the saved ones are in
r("if(Object.keys(LG.m).length&&LG.on&&!ARC)render();}).catch(()=>{LG.ok=false;});}","if(Object.keys(LG.m).length&&LG.on&&!ARC)render();setTimeout(()=>rlGo(0),1500);}).catch(()=>{LG.ok=false;});}")
# the logo screen
r('<button class="btn" data-act="lg" data-v="files">Choose files or a zip</button></div></div>\n','<button class="btn" data-act="lg" data-v="files">Choose files or a zip</button></div></div>${rlView()}\n')
r("Your logos are read on this computer and kept in this browser. They never go online, and they aren't part of your saved dynasties.","Logos you pick here stay in this browser and never go online. Logos in your GitHub folder can be seen by anyone who finds the repository. Neither kind is part of your saved dynasties.")
# taking them all down means they stay down until you ask for them again
r('else if(v==="wipe"){','else if(v==="wipe"){RL9.on=false;lsSet("hdLgG","0");lsSet("hdLgK","");')
i=s.index(".lg-d{") if ".lg-d{" in s else s.index(".lg-r{")
s=s[:i]+".lg-g{border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin:0 0 12px}.lg-g p{margin:4px 0 8px;font-size:14px}.lg-g a.btn{text-decoration:none;display:inline-flex;align-items:center}.rlp{position:fixed;right:14px;bottom:56px;z-index:60;background:#10161f;color:#eef2f6;border:1px solid rgba(255,255,255,.16);border-radius:6px;padding:7px 12px;font:600 13px/1.2 var(--text,sans-serif);pointer-events:none}"+s[i:]
open(F,"w",encoding="utf8").write(s);print("repo ok",len(s))
