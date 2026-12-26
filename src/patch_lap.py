# Laptop mode: the same picture for a small graphics chip. Set at tip-off, never flips during a game by itself
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function gvTick(g){","""/* auto: known small chips, or a computer that had to give up a lot of sharpness last game (Safari hides the chip's name) */
function lapSet(){if(!["auto","on","off"].includes(UI.lap)){const v=lsGet("hdLap");UI.lap=["on","off"].includes(v)?v:"auto";}return UI.lap;}
function lapWant(gl){const v=lapSet();if(v!=="auto")return v==="on";if(lsGet("hdSlow")==="1")return true;try{const e=gl.getExtension("WEBGL_debug_renderer_info"),n=e?String(gl.getParameter(e.UNMASKED_RENDERER_WEBGL)):"";return /Intel|Iris|UHD Graphics/i.test(n)&&!/\\bArc\\b/i.test(n);}catch(e){return false;}}
function gvTick(g){""")
r('lsSet("hdLvl",String(n));}','lsSet("hdLvl",String(n));if(n>=3&&!g.lap)lsSet("hdSlow","1");}')
# the finished picture is already smoothed off screen: don't smooth the canvas a second time
r('gl=cv.getContext("webgl2",{antialias:true,stencil:true,alpha:false','gl=cv.getContext("webgl2",{antialias:!g3HQ(),stencil:true,alpha:false')
r(" g.hq=g3HQ();"," g.hq=g3HQ();g.lap=lapWant(gl);") if s.count(" g.hq=g3HQ();")==1 else r("g.hq=g3HQ();","g.hq=g3HQ();g.lap=lapWant(gl);")
r("Math.sqrt((g.hq?2.9e6:2.1e6)/(cw*chh*dpr*dpr))","Math.sqrt((g.lap?1.3e6:g.hq?2.9e6:2.1e6)/(cw*chh*dpr*dpr))")
r('const oc=document.getElementById("arcC"),ow=Math.round(cw*dpr),oh=Math.round(chh*dpr);','const hdp=g.lap?Math.min(dpr,1.4):dpr,oc=document.getElementById("arcC"),ow=Math.round(cw*hdp),oh=Math.round(chh*hdp);')
r("\n g3Hud(oc,dpr);}","\n g3Hud(oc,hdp);}")
r("if(!g.hq)return;const W=3072,H=2048,","if(!g.hq)return;const W=g.lap?2304:3072,H=g.lap?1536:2048,")
r("d<(g.hq&&!g.lv?46:g.hq?28:15)","d<(g.hq&&!g.lv&&!g.lap?46:g.hq?28:15)")
r("if(g.hq){[[-.42,-.10],[.40,.16]].forEach(([x,y],i)=>","if(g.hq&&!(g.lap&&g.shOn)){[[-.42,-.10],[.40,.16]].forEach(([x,y],i)=>")
r("const n=g.lv?3:(px>40","const n=g.lv||g.lap?3:(px>40")
r('{t:"Auto sharpness",','{t:"Laptop mode",v:{auto:"Auto"+(G&&G.lap?" (on)":" (off)"),on:"On",off:"Off"}[lapSet()],s:"Lighter graphics for MacBooks and small laptops",off:!G||!g3HQ(),lr:d=>{const L=["auto","on","off"];UI.lap=L[(L.indexOf(lapSet())+(d<0?2:1))%3];lsSet("hdLap",UI.lap);if(UI.lap==="off")lsSet("hdSlow","0");if(G){G.lap=lapWant(G.gl);G.gv=null;lsSet("hdLvl","0");}}},{t:"Auto sharpness",')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok lap")
