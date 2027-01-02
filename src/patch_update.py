# A new version announces itself with a button. Runs after patch_schools
import os
F=os.environ.get("HF","index_fo.html");s=open(F,encoding="utf8").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function lgBoot(){",open("update.js",encoding="utf8").read()+"function lgBoot(){")
r("\nlgBoot();","\nlgBoot();updBoot();")
# the top bar on a computer, where the controller can reach it, and the quick menu
r('<button class="cx-ic" data-act="cxq" aria-label="Quick menu">Menu</button></header>','${UPD.ok?`<button class="cx-ic upn" data-act="upd" aria-label="Update the game">Update</button>`:""}<button class="cx-ic" data-act="cxq" aria-label="Quick menu">Menu</button></header>')
r('<div class="cx-qm"><h3>Quick menu</h3><div class="cx-qg">','<div class="cx-qm"><h3>Quick menu</h3><div class="cx-qg">${UPD.ok?b("upd","Update the game","Your dynasty is saved first","","pri"):""}')
# settings and options show the version
r('<button class="btn" data-act="gpfull">Full screen</button></div><div class="sm muted" style="margin-top:8px">Menus on a computer</div>','<button class="btn" data-act="gpfull">Full screen</button></div>${updRow()}<div class="sm muted" style="margin-top:8px">Menus on a computer</div>')
i=s.index("UI.modal=`<h3>Options</h3>");s=s[:i]+"UI.modal=`<h3>Options</h3>${updRow()}"+s[i+len("UI.modal=`<h3>Options</h3>"):]
k=s.index('.rlp{position:fixed');s=s[:k]+'.upb{position:fixed;left:50%;transform:translateX(-50%);bottom:64px;z-index:70;display:flex;align-items:center;gap:12px;max-width:min(680px,94vw);background:#10161f;color:#eef2f6;border:1px solid #f5b52e;border-radius:8px;padding:11px 14px;box-shadow:0 8px 26px rgba(0,0,0,.5);font:400 15px/1.35 var(--text,sans-serif)}.upb b{display:block;font-weight:700}.upb span{display:block;color:#b9c4d0;font-size:13.5px}.upb .btn{flex:none;white-space:nowrap}.cx .cx-ic.upn{color:#12161d!important;background:#f5b52e!important;font-weight:700!important}'+s[k:]
open(F,"w",encoding="utf8").write(s);print("update ok",len(s))
