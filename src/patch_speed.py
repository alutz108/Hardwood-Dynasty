# v164: always start light on an Intel laptop, get out of the heavy mode fast, and a speed test
import os
F=os.environ.get("HF","index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r('return /Intel|Iris|UHD Graphics/i.test(n)&&!/\\bArc\\b/i.test(n);}catch(e){return false;}}','if(/Intel|Iris|UHD Graphics/i.test(n)&&!/\\bArc\\b/i.test(n))return true;/* Safari only says "Apple GPU". Macs with Apple\'s own chip can read one kind of picture that Intel Macs can\'t, so ask for that */return /Macintosh/.test(navigator.userAgent)&&/Apple GPU|^Apple$|^$/i.test(n)&&!gl.getExtension("WEBGL_compressed_texture_astc");}catch(e){return false;}}\n'+open("speed.js").read())
# eight slow frames in a row in the heavy mode is enough to know
r("const x=g.raw||16;G.big=x>250","const x=g.raw||16;if(!g.lap&&g.hq&&ARC&&lapSet()==='auto'){G.q9=x>32&&x<1500?(G.q9||0)+1:0;if(G.q9>=8){g.lap=true;lsSet('hdSlow','1');G.skip=20;G.bad=0;G.q9=0;g.ft=[];return;}}G.big=x>250")
# still crawling in laptop mode? see if the floor is why, and keep whichever is better
r("if(G.up){G.up=0;G.hold=g.lap?150:40;}","if(g.lap&&m>30&&kmWant()&&!G.k9){G.k9={m};UI.km9=false;G.skip=10;G.bad=0;return;}\n  if(G.up){G.up=0;G.hold=g.lap?150:40;}")
r("g.ft=[];G.hold=Math.max(0,G.hold-1);","g.ft=[];if(G.k9&&!G.k9.d){G.k9.d=1;if(m<G.k9.m*.75)lsSet('hdShine','0');else UI.km9=true;G.skip=10;return;}G.hold=Math.max(0,G.hold-1);")
# the mirror gets a buffer of its own, so the chip never has to wait to reuse one
r("g.dyl=ivao(g3Mesh(7,1),g.inst.subarray(0,16),true);gl.bindBuffer(gl.ARRAY_BUFFER,g.dyl.ib);gl.bufferData(gl.ARRAY_BUFFER,g.inst.byteLength,gl.DYNAMIC_DRAW);","g.dyl=ivao(g3Mesh(7,1),g.inst.subarray(0,16),true);gl.bindBuffer(gl.ARRAY_BUFFER,g.dyl.ib);gl.bufferData(gl.ARRAY_BUFFER,g.inst.byteLength,gl.DYNAMIC_DRAW);g.dym=ivao(g3Mesh(7,1),g.inst.subarray(0,16),true);gl.bindBuffer(gl.ARRAY_BUFFER,g.dym.ib);gl.bufferData(gl.ARRAY_BUFFER,g.inst.byteLength,gl.DYNAMIC_DRAW);")
r("const M=g.dyl;gl.bindBuffer(gl.ARRAY_BUFFER,M.ib);","const M=g.dym;gl.bindBuffer(gl.ARRAY_BUFFER,M.ib);")
r('{t:"Floor shine",','{t:"Speed test",v:"Run",s:"Times the picture on this computer. Takes ten seconds",go:()=>kBench()},{t:"Floor shine",')
r("function arcPMAct(d){const A=ARC,","function arcPMAct(d){if(UI.kbOn){if(UI.kbOff&&document.querySelector('#kbench button'))UI.kbOff();return;}const A=ARC,")
i=s.index("</style>");s=s[:i]+"#kbench{position:absolute;inset:0;z-index:60;display:flex;align-items:center;justify-content:center;background:rgba(4,8,16,.72);color:#fff}#kbench>div{background:#10161e;border-top:4px solid #f5b52e;border-radius:4px;padding:20px 24px;max-width:min(620px,92%);font-size:16px}#kbench b{font-size:24px;display:block;margin-bottom:8px}#kbench table{border-collapse:collapse;width:100%}#kbench td{padding:7px 10px 7px 0;border-bottom:1px solid rgba(255,255,255,.14);color:#fff}#kbench td+td{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}#kbench .on td{color:#f5b52e;font-weight:700}#kbench p{margin:12px 0;color:#c4cedd;line-height:1.4}#kbench button{min-height:44px;padding:0 22px;background:#f5b52e;color:#14181f;border:0;border-radius:3px;font:inherit;font-weight:700}\n"+s[i:]
open(F,"w").write(s);print("speed ok",len(s))
