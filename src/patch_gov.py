import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
i=s.index("if(dt>0){g.ft.push(g.raw||16);");j=s.index("g.ft=[];}}",i)+len("g.ft=[];}}")
print(s[i:j][-120:])
s=s[:i]+"if(dt>0)gvTick(g);"+s[j:]
k=s.index("function fnCut(){")
s=s[:k]+r'''/* ============ keeping it smooth without changing the picture ============
   Only the sharpness moves, a little at a time, and it comes back. Players, shadows, crowd and mascots always stay.
   If less sharpness doesn't make it faster (a battery saver holding the screen to 30, say) it goes straight back to full. */
const GVL=[[1,0,0],[.86,0,0],[.74,0,0],[.66,1,0],[.58,1,1],[.50,1,1]];
function gvOn(){if(UI.gvOff===undefined)UI.gvOff=lsGet("hdSmooth")==="0";return !UI.gvOff;}
function gvSet(g,n){const G=g.gv;G.n=n=clamp(n,0,GVL.length-1);[g.sc,g.lv,g.lo]=GVL[n];G.skip=12;G.bad=0;G.good=0;g.ft=[];lsSet("hdLvl",String(n));}
function gvTick(g){let G=g.gv;if(!G){G=g.gv={n:0,bad:0,good:0,skip:30,cap:UI.gvCap||0,hold:0};const v=gvOn()?+(lsGet("hdLvl")||0):0;if(v>0)gvSet(g,Math.min(v,3));}if(!gvOn()){if(G.n)gvSet(g,0);g.ft=[];return;}
 const x=g.raw||16;G.big=x>250?(G.big||0)+1:0;if(G.big&&G.big<4){g.ft=[];G.skip=12;return;}if(G.skip>0){G.skip--;return;}g.ft.push(x);if(g.ft.length<60)return;const m=g.ft.slice().sort((a,b)=>a-b)[30];g.ft=[];G.hold=Math.max(0,G.hold-1);const slow=Math.max(22,G.cap*1.3);
 if(m>slow){G.good=0;if(++G.bad<(G.t0?1:2))return;if(!G.t0)G.t0={m,n:G.n};/* well down and no faster: sharpness was never the problem */if(G.n-G.t0.n>=Math.min(4,GVL.length-1-G.t0.n)&&G.n>G.t0.n&&m>G.t0.m*.92){G.cap=UI.gvCap=m;const b=G.t0.n;G.t0=null;gvSet(g,b);G.hold=20;return;}
  if(G.up){G.up=0;G.hold=40;}if(G.n<GVL.length-1)gvSet(g,G.n+1);else{G.cap=m;G.t0=null;if(m>45&&!G.said){G.said=1;arcSay("Running slow? Pause and set Graphics to Standard.");}}return;}
 G.bad=0;G.t0=null;if(m<Math.max(18.5,G.cap*1.06)&&G.n>0&&G.hold<=0){if(++G.good>=8){gvSet(g,G.n-1);G.up=1;}}else if(G.up&&++G.good>4)G.up=0;}
'''+s[k:]
r('{t:"Mascots and cheerleaders",','{t:"Auto sharpness",v:gvOn()?"On":"Off",s:gvOn()?"Eases sharpness when the computer falls behind":"Always full sharpness",off:!G,lr:()=>{UI.gvOff=gvOn();lsSet("hdSmooth",UI.gvOff?"0":"1");if(ARC&&ARC.gl)ARC.gl.gv=null;}},{t:"Mascots and cheerleaders",')
r("A.gl.hq=hi;A.gl.lo=0;A.gl.lv=0;A.gl.sc=1;","A.gl.hq=hi;A.gl.lo=0;A.gl.lv=0;A.gl.sc=1;A.gl.gv=null;lsSet('hdLvl','0');")
r("w=Math.round(cw*dpr*g.sc*px9),h=Math.round(chh*dpr*g.sc*px9);","s9=Math.max(g.sc,Math.min(1,Math.sqrt(5.4e5/(cw*chh*dpr*dpr*px9*px9)))),w=Math.round(cw*dpr*s9*px9),h=Math.round(chh*dpr*s9*px9);")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok gov")
