# the courts page: every event floor and home floor with the logos on them
import os
F=os.environ.get("HF","index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
i=s.rindex("\nlgBoot();");s=s[:i]+"\n"+open("courts.js").read()+s[i:]
r('function lgShow(){UI.modal=lgView();render();}','function lgShow(){if(!FG.out&&document.querySelector(".fg"))return fgShow();UI.modal=lgView();render();}')
r('data-v="csv">Download the report</button>','data-v="csv">Download the report</button><button class="btn" data-act="fg" data-v="open">See the courts</button>')
r('<button class="btn" data-act="lg" data-v="open">Logos</button>','<button class="btn" data-act="lg" data-v="open">Logos</button><button class="btn" data-act="fg" data-v="open">Courts</button>')
r('<button class="btn" data-act="lg" data-v="open">Open logos</button>','<button class="btn" data-act="lg" data-v="open">Open logos</button><button class="btn" data-act="fg" data-v="open">See the courts</button>')
i=s.index("</style>");s=s[:i]+""".sheet:has(.fg){max-width:min(78rem,96vw)!important}.fg-l{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(300px,100%),1fr));gap:12px}.fg-b{display:flex;flex-direction:column;align-items:stretch;gap:1px;padding:0 0 9px;background:rgba(127,127,127,.12);border:0;border-radius:4px;overflow:hidden;color:inherit;font:inherit;text-align:left;cursor:pointer}.fg-b:hover{background:rgba(127,127,127,.24)}.fg-c{display:block;width:100%;height:auto;aspect-ratio:16/9;background:#1a2029}.fg-b b{margin:8px 10px 0;font-size:15px;line-height:1.25}.fg-b i{margin:0 10px;font-style:normal;font-size:13px;opacity:.75;line-height:1.3}.fg-b em{margin:2px 10px 0;font-style:normal;font-size:13px;color:var(--amber)}.fg-x{border-radius:4px;max-height:66vh;width:auto;max-width:100%;margin:0 auto}.fg-p{margin:6px 0 10px}.fg select{min-height:40px}
"""+s[i:]
open(F,"w").write(s);print("courts ok",len(s))
