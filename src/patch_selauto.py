# Selection Sunday: simming into it, or the Home button, opens the studio show. The quick reveal is still there if you want it
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function maybeSel(){if(S.phase===\"season\"&&S.ncaa&&!S.selSeen){S.selSeen=true;save();if(S.day<=FF+1)openSel(0);}}",
  "let STUP=0;\nfunction maybeSel(){if(S.phase===\"season\"&&S.ncaa&&!S.selSeen){S.selSeen=true;save();if(S.day<=FF+1){stuOpen(\"sel\");return true;}}return false;}")
# news that paused the sim waits until the show is over
r("const k9=()=>{maybeSel();showAlerts();};","const k9=()=>{if(maybeSel())STUP=1;else showAlerts();};")
r("STU=null;document.body.style.overflow=\"\";if(rerender)render();}}","STU=null;document.body.style.overflow=\"\";if(rerender)render();if(rerender&&STUP){STUP=0;setTimeout(()=>{if(!STU&&!BUSY)showAlerts();},60);}}}")
r('<button class="btn pri" data-act="selshow">${S.selSeen?"Replay":"Watch"} the show</button></div>`;','<div class="btns"><button class="btn pri" data-act="selstudio">📺 ${S.selSeen?"Replay":"Watch"} the show</button><button class="btn sm" data-act="selshow">Quick reveal</button></div></div>`;')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok selauto")
