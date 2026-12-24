import re,shutil,os
if not os.path.exists("index_prepad.html"): shutil.copy("index_fo.html","index_prepad.html")
s=open("index_prepad.html").read();m=open("pad.js").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.rindex("\ninit();");s=s[:i]+"\n"+m+s[i:]
r('<button class="btn sm" id="arcQuit">','<button class="btn sm arc-fs" id="arcFull">Full screen</button><button class="btn sm" id="arcQuit">')
r('document.getElementById("arcCamB").onclick=arcCam;','document.getElementById("arcCamB").onclick=arcCam;document.getElementById("arcFull").onclick=gpFull;setTimeout(gpHints,0);')
r('if(k==="c"&&!e.repeat)arcCam();','if(k==="c"&&!e.repeat)arcCam();if(k==="p"&&!e.repeat)document.getElementById("arcPause").click();if(k==="f"&&!e.repeat)gpFull();')
r('Shift turbo · C camera</span>','Shift turbo · C camera · P pause · F full screen</span>')
r('"PRESS PASS TO INBOUND","#ffbd1a"','`PRESS ${GP.use?gpName("x"):"PASS"} TO INBOUND`,"#ffbd1a"')
r('c.fillText("PAUSED",g.cw/2,g.chh/2);','c.fillText("PAUSED",g.cw/2,g.chh/2);if(GP.use){c.font=g3Font(700,16);c.fillText(`${gpName("opt")} to resume · ${gpName("o")} to quit`,g.cw/2,g.chh/2+38);}')
r('if(sh.kind==="dunk")g.shk=.45;','if(sh.kind==="dunk")g.shk=.45;if(sh.kind==="dunk")gpBuzz(320,1);else if(t===0)gpBuzz(110,.35);')
r('"SWAT!");}','"SWAT!");gpBuzz(220,.8);}')
r('function arcFoul(defTeam,fouled,kind){const A=ARC;','function arcFoul(defTeam,fouled,kind){const A=ARC;gpBuzz(180,.5);')
r('arcLabels();arcSay(txt,big);}','arcLabels();arcSay(txt,big);gpBuzz(150,.6);}')
r('function foSettings(){UI.modal=`<h3>Settings</h3>','function foSettings(){UI.modal=`<h3>Settings</h3><div class="btns"><button class="btn" data-act="gphelp">Controller and computer play</button><button class="btn" data-act="gpfull">Full screen</button></div>')
r('On a computer: arrows or WASD, J shoot/block, K pass/steal, L screen/switch, Shift turbo.</p>','On a computer: arrows or WASD, J shoot/block, K pass/steal, L screen/switch, Shift turbo.</p><button class="btn" data-act="gphelp" style="width:100%;margin-top:8px">🎮 Use a PS5 controller</button>')
r('.arc-end{position','.gpf{outline:3px solid #ffbd1a!important;outline-offset:2px;box-shadow:0 0 0 6px rgba(255,189,26,.28)!important;position:relative;z-index:3}.padon #arcade .arc-ctl{display:none}.padon #arcade .arc-keys{display:inline!important}.arc-fs{display:none}@media (hover:hover) and (pointer:fine){.arc-fs{display:inline-flex;align-items:center}}.arc-end{position')
open("index_fo.html","w").write(s)
open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok")
