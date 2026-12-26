# Laptop mode, second pass: stop paying for things nobody can see. And a speed readout
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function csDraw(g,mode,sx,sy,al){const C=g.cs;if(!C||!C.L.length||g!==ARC.gl)return;","function csDraw(g,mode,sx,sy,al){const C=g.cs;if(!C||!C.L.length||g!==ARC.gl)return;const cut9=ARC.cc&&ARC.cc.k==='sq';if(g.lap&&mode!==0&&!cut9)return;if(mode===0&&!C.L.some(f=>hpSeen(g,f.x,f.y)))return;")
r(" for(const f of C.L){const h=f.h;if(mode===1&&f.c2)continue;"," for(const f of C.L){const h=f.h;if(mode===1&&f.c2||mode===0&&!hpSeen(g,f.x,f.y))continue;")
r("melt(F,cell,m){const","melt(F,cell,m){if(this.q)cell*=this.q;const")
r("const B=new CsB(),fam=CSH[m.kind]||m.kind,","const B=new CsB(),fam=CSH[m.kind]||m.kind,q9=B.q=g.lap?1.7:0,")
r("else go(all?nr.concat(fa):nr.concat(fa).filter(r=>r<10),M.i1,M.i0);","else go(all&&!(g.lap&&mode===5&&!(ARC&&(ARC.show||ARC.cc))&&!g.rp)?nr.concat(fa):nr.concat(fa).filter(r=>r<(all?12:10)),M.i1,M.i0);")
r("d<(g.hq&&!g.lv&&!g.lap?46:g.hq?28:15)","d<(g.hq&&!g.lv&&!g.lap?46:g.hq&&!g.lap?28:16)")
# how fast is it really
r("function lgDraw(g,dt){","""function fpOn(){if(UI.fps9===undefined)UI.fps9=lsGet("hdFps")==="1";return UI.fps9;}
function fpShow(g,now){const F=g.fp9||(g.fp9={n:0,t:now,w:0});F.n++;if(g.raw<400&&g.raw>F.w)F.w=g.raw;if(now-F.t<1000)return;const v=F.n*1000/(now-F.t);let e=document.getElementById("fps9");if(!fpOn()){if(e)e.remove();}else{if(!e){e=document.createElement("div");e.id="fps9";e.style.cssText="position:absolute;right:10px;bottom:10px;z-index:6;font:700 13px system-ui,sans-serif;color:#fff;background:rgba(8,12,20,.7);padding:4px 8px;border-radius:6px;pointer-events:none";g.cv.parentNode.appendChild(e);}e.textContent=`${Math.round(v)} a second · slowest ${Math.round(1000/Math.max(F.w,1))} · sharpness ${Math.round(g.sc*100)}%${g.lap?" · Laptop":""}`;}F.n=0;F.t=now;F.w=0;}
function lgDraw(g,dt){""")
r("const d=Math.min(.1,g.da9);g.da9=0;g3Draw(d);","const d=Math.min(.1,g.da9);g.da9=0;g3Draw(d);fpShow(g,now);")
r('{t:"Laptop mode",','{t:"Speed readout",v:fpOn()?"On":"Off",s:"Shows how many pictures a second you\'re getting",off:!G,lr:()=>{UI.fps9=!fpOn();lsSet("hdFps",UI.fps9?"1":"0");}},{t:"Laptop mode",')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok mac")
