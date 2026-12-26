# No more pictures waiting in line: what you see is what you just did. The computer's real speed runs the sharpness
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function gvTick(g){","""/* Browsers let a game hand over new pictures before the old ones are finished. On a small chip they pile up and
   everything on screen is late. So: ask the chip whether it is done, and skip a picture instead of adding to the line.
   The game itself (players, ball, clock, buttons) keeps running at full speed underneath. */
function lgReady(g){const gl=g.gl,L=g.sy9||(g.sy9=[]),now=performance.now();try{while(L.length&&(gl.isContextLost()||gl.getSyncParameter(L[0],gl.SYNC_STATUS)===gl.SIGNALED))gl.deleteSync(L.shift());}catch(e){L.length=0;return true;}const av=g.iv9||16;if(L.length<(av>40?1:2))return true;if(now-(g.dn9||0)>300){L.length=0;return true;}return false;}
function lgDraw(g,dt){g.da9=(g.da9||0)+dt;if(!lgReady(g)){g.sk9=(g.sk9||0)+1;return;}const now=performance.now(),iv=g.dn9?now-g.dn9:16;g.dn9=now;g.raw=iv;if(iv<250)g.iv9=(g.iv9||16)+(iv-(g.iv9||16))*.08;const d=Math.min(.1,g.da9);g.da9=0;g3Draw(d);try{const gl=g.gl,y=gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE,0);if(y){g.sy9.push(y);gl.flush();}}catch(e){}}
function gvTick(g){""")
r('else g3Draw(run||rp||A.pmC>now&&!A.result?dt:0);','else lgDraw(A.gl,run||rp||A.pmC>now&&!A.result?dt:0);')
# the governor: average instead of the middle one (skipped pictures count), quicker, and laptop mode first
r("g.ft.push(x);if(g.ft.length<60)return;const m=g.ft.slice().sort((a,b)=>a-b)[30];g.ft=[];","g.ft.push(x);G.ms=(g.ft.length===1?0:G.ms)+x;if(g.ft.length<12||g.ft.length<60&&G.ms<1400)return;const f9=g.ft.slice().sort((a,b)=>a-b),k9=Math.ceil(f9.length*.92);let m=0;for(let i=0;i<k9;i++)m+=f9[i]/k9;g.ft=[];")
r("if(m>slow){G.good=0;if(++G.bad<(G.t0?1:2))return;","if(m>slow){G.good=0;if(++G.bad<(G.t0||m>32?1:2))return;if(!g.lap&&g.hq&&lapSet()==='auto'){g.lap=true;lsSet('hdSlow','1');G.skip=20;G.bad=0;return;}")
r("if(G.n<GVL.length-1)gvSet(g,G.n+1);else{","if(G.n<GVL.length-1)gvSet(g,G.n+(m>42?2:1));else{")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok lag")
