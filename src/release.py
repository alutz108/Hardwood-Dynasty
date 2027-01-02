import re,sys,json
NOTE=sys.argv[1] if len(sys.argv)>1 else ""
R="/home/claude/hardwood-dynasty/"
n=open("/home/claude/fo/index_fo.html").read();o=open(R+"index.html").read()
i=o.index('<link rel="manifest"');seg=o[i:o.index("</head>",i)]
assert '<link rel="manifest"' not in n
n=n.replace("</head>",seg+"</head>",1)
sw='<script>if("serviceWorker" in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));</script>'
assert sw in o
s=open(R+"sw.js").read();v=int(re.search(r"hd-v(\d+)",s)[1]);open(R+"sw.js","w").write(s.replace(f"hd-v{v}",f"hd-v{v+1}"))
assert n.count("const HD_VER=0,")==1;n=n.replace("const HD_VER=0,",f"const HD_VER={v+1},")
json.dump({"v":v+1,"n":NOTE},open(R+"version.json","w"),ensure_ascii=False)
k=n.rindex("</body>");open(R+"index.html","w").write(n[:k]+sw+n[k:])
print("v",v+1,NOTE)
