s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
r("function stuOpen(kind){",open("stud3d.js").read()+open("selshow.js").read()+"function stuOpenOld(kind){")
r("function stuClose(rerender){if(STU){","function stuClose(rerender){if(STU){if(STU.v3)ssClean(STU);")
r('if(s==="replay")stuOpen(STU.kind);else if(s==="bracket")','if(s==="replay")stuOpenOld(STU.kind);else if(s==="bracket")')if s.count('if(s==="replay")stuOpen(STU.kind);else if(s==="bracket")')==1 else None
i=s.rindex("</style>",0,s.index("const STU3="));s=s[:i]+open("selshow.css").read()+s[i:]
r("📺 Selection Sunday on the Hardwood Network</b>","📺 Selection Sunday, live from the Hardwood Network studio</b>")
import re
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok sel")
