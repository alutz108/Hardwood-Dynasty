import re,shutil,os
if not os.path.exists("index_pre3d.html"): shutil.copy("index_fo.html","index_pre3d.html")
s=open("index_pre3d.html").read();m=open("arc3d.js").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("/* ============ retro arcade 5v5 ============ */",m+"\n/* ============ arcade 5v5 ============ */")
r('<canvas id="arcC" width="${AW}" height="${AH}"></canvas>','<canvas id="arcG"></canvas><canvas id="arcC" width="${AW}" height="${AH}"></canvas><div class="arc-vig"></div>')
r('<button class="btn sm" id="arcD">D: MAN</button><button','<button class="btn sm" id="arcD">D: MAN</button><button class="btn sm" id="arcCamB">Cam: ${G3_CAMS[(UI.arcCam||0)%3][0]}</button><button')
r('<span class="sm" style="opacity:.7">Keys:','<span class="sm arc-keys">Keys:')
r('L screen/switch · Shift turbo</span></div>`;','L screen/switch · Shift turbo · C camera</span></div>`;')
r('arcTipSetup();arcBind();arcLabels();ARC.raf=','arcTipSetup();arcBind();arcLabels();let g3ok=false;try{g3ok=g3Init();}catch(e){console.warn("3D view unavailable",e);}if(!g3ok){ARC.gl=null;el.classList.add("flat");}ARC.raf=')
r('cancelAnimationFrame(ARC.raf);window.','cancelAnimationFrame(ARC.raf);if(ARC.gl)try{const x=ARC.gl.gl.getExtension("WEBGL_lose_context");if(x)x.loseContext();}catch(e){}window.')
r('if(k==="l"&&!e.repeat)arcX();','if(k==="l"&&!e.repeat)arcX();if(k==="c"&&!e.repeat)arcCam();')
r('document.getElementById("arcQuit").onclick','document.getElementById("arcCamB").onclick=arcCam;document.getElementById("arcQuit").onclick')
# loop
r('if(!A.paused&&!A.result)arcStep(dt);arcDraw();','const run=!A.paused&&!A.result;if(run){arcStep(dt);if(ARC!==A)return;g3Dunk(dt);}if(A.gl){A.gl.raw=now-(A.gl.pn||now);A.gl.pn=now;g3Draw(run?dt:0);arcClkEl();}else arcDraw();')
i=s.index(' const ck=document.getElementById("arcClk");if(ck){');j=s.index("\n",i);body=s[i:j]
assert body.rstrip().endswith("}}"),body[-40:]
s=s[:i]+" arcClkEl();}"+"\nfunction arcClkEl(){const A=ARC;"+body.strip()+s[j:]
# placement: cut with a fade, except live inbounds after a make
r('q.stuck=0;});set();arcLabels();}','q.stuck=0;q.dk=null;q.fb=0;});A.ball.made=0;A.nx=null;set();if(A.gl&&!A.soft)A.gl.fade=1.15;A.soft=0;arcLabels();}')
r('function arcInbound(team){arcPlace(team,()=>{const A=ARC,d=dirOf(team),press=A.sch[1-team]==="press";','function arcInbound(team){const soft=ARC.nx===team&&ARC.gl;ARC.soft=soft;arcPlace(team,()=>{const A=ARC,d=dirOf(team),press=A.sch[1-team]==="press";if(soft){const ib=A.P.find(q=>q.team===team&&q.i===3);if(Math.hypot(ib.x-mir(team,-1.2),ib.y-30)>7){ib.x=mir(team,2);ib.y=30;}ib.oob=1;}else{')
r('q.x=mir(team,Z[0]);q.y=Z[1];}}});\n const ib','q.x=mir(team,Z[0]);q.y=Z[1];}}});}\n const ib')
r('else if(q!==b.h&&q.i===0)arcMove(q,mir(A.off,14),18,arcSpd(q)*.6);});','else if(q===b.h)arcMove(q,mir(A.off,-1.2),30,arcSpd(q));else if(q.i===0)arcMove(q,mir(A.off,14),20,arcSpd(q)*.9);else{const t=[0,[40,42],[40,8],0,[62,30]][q.i];arcMove(q,mir(A.off,t[0]),t[1],arcSpd(q)*.9);}});')
r('if(A.state==="dead"){A.timer-=dt;','if(A.state==="dead"){A.timer-=dt;if(A.gl)arcReset(dt);')
r('function arcPhys(dt){','''function arcReset(dt){const A=ARC,t=A.nx;if(t===null||t===undefined){A.P.forEach(q=>{q.vx*=.92;q.vy*=.92;});return;}
 const O=[[11,22],[34,42],[34,8],[-1.2,30],[56,30]],Z=[[66,25],[72,12],[72,38],[82,17],[82,33]];A.P.forEach(q=>{if(q.dk||q.z>0)return;q.fb=1;if(q.team===t&&q.i===3)q.oob=1;const p=q.team===t?O[q.i]:Z[q.i];arcMove(q,mir(t,p[0]),p[1],arcSpd(q)*(q.team===t?1.25:1.1));});}
function arcPhys(dt){''')
r('A.state="dead";A.timer=1.1;A.next=()=>arcInbound(1-q.team);b.x=s.rim;b.y=25;b.z=5;}','A.state="dead";A.timer=A.gl?1.5:1.1;A.nx=1-q.team;A.next=()=>arcInbound(1-q.team);b.x=s.rim;b.y=25;if(A.gl){b.z=9.9;b.vz=-4;b.vx=b.vy=0;b.made=1;}else b.z=5;}')
r('b.free=true;b.x=s.rim-dirOf(q.team)*ri(2,8);b.y=25+ri(-9,9);b.z=8;b.vz=4;','b.free=true;const lx=s.rim-dirOf(q.team)*ri(2,8),ly=25+ri(-9,9);if(A.gl){b.x=s.rim+(s.rx||0);b.y=25+(s.ry||0);b.z=10.5;b.vz=7;b.vx=(lx-b.x)/.75;b.vy=(ly-b.y)/.75;}else{b.x=lx;b.y=ly;b.z=8;b.vz=4;}')
r('A.ball.x=q.x-dirOf(q.team)*4;A.ball.y=q.y+ri(-4,4);A.ball.z=4;A.ball.vz=5;','if(A.gl){A.ball.x=q.x;A.ball.y=q.y;A.ball.z=8;A.ball.vz=6;A.ball.vx=-dirOf(q.team)*9;A.ball.vy=ri(-8,8);b.fol=.5;}else{A.ball.x=q.x-dirOf(q.team)*4;A.ball.y=q.y+ri(-4,4);A.ball.z=4;A.ball.vz=5;}')
r('const b=A.ball;if(b.free){b.z=Math.max(0,b.z+b.vz*dt);b.vz-=30*dt;if(b.z===0)b.vz=Math.abs(b.vz)*.5;}}','const b=A.ball,fl=A.gl?.41:0;if(b.free||b.made){b.z=Math.max(fl,b.z+b.vz*dt);b.vz-=30*dt;if(A.gl){b.x=clamp(b.x+(b.vx||0)*dt,1,93);b.y=clamp(b.y+(b.vy||0)*dt,1,49);}if(b.z===fl){b.vz=Math.abs(b.vz)*.6;b.vx=(b.vx||0)*.6;b.vy=(b.vy||0)*.6;}}}')
r('A.ball.z=8;A.ball.vz=3;A.P.forEach(z=>{if','A.ball.z=8;A.ball.vz=3;A.ball.vx=A.ball.vy=0;A.P.forEach(z=>{if')
r('dur:kind==="dunk"?.35:.75+d/60','dur:kind==="dunk"?(A.gl?.5:.35):kind==="lay"&&A.gl?.55:.75+d/60')
r('Retro arcade 5-on-5 with your starting five against theirs.','5-on-5 in a full 3D arena, with your starting five against theirs.')
# css
r('#arcC{image-rendering:pixelated;image-rendering:crisp-edges;width:100%;height:100%;object-fit:contain}','''#arcG,#arcC{position:absolute;inset:0;width:100%;height:100%;display:block}#arcade.flat #arcG,#arcade.flat .arc-vig{display:none}#arcade.flat #arcC{image-rendering:pixelated;object-fit:contain}.arc-vig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 55%,transparent 55%,rgba(2,4,10,.55) 100%)}.arc-keys{opacity:.7}''')
r('font-family:VT323,monospace;padding:env','font-family:"IBM Plex Sans Condensed","Saira Condensed","Arial Narrow",sans-serif;padding:env')
i=s.index('.arc-top{display:flex');j=s.index('.arc-wrap{position',i)
s=s[:i]+'''.arc-top{display:flex;flex-direction:column;align-items:center;padding:6px 6px 5px;background:#0b111c;border-bottom:1px solid #22304a}.arc-sc{display:flex;align-items:stretch;height:36px;font:800 17px "Saira Condensed","Arial Narrow",sans-serif;border-radius:4px;overflow:hidden;background:#131c2c}.arc-sc>*{display:flex;align-items:center;justify-content:center}.arc-sc b{font-size:25px;min-width:46px;background:#f4f6f9;color:#0c1220;font-variant-numeric:tabular-nums}.arc-tm{padding:0 12px;min-width:62px;letter-spacing:.03em}.arc-clk{min-width:68px;font-size:21px;color:#ffbd1a;font-variant-numeric:tabular-nums}.arc-sub{font-size:12.5px;font-weight:600;letter-spacing:.03em;color:#aebbd0;margin-top:4px;font-variant-numeric:tabular-nums}
'''+s[j:]
r('font-size:56px;color:#f2a900;text-shadow:3px 3px 0 #b91c1c;','font:italic 900 clamp(46px,9vw,92px)/1 "Saira Condensed","Arial Narrow",sans-serif;color:#fff;text-shadow:0 3px 0 #0b111c,0 6px 22px rgba(0,0,0,.6);')
r('bottom:2px;text-align:center;font-size:16px;color:#cbd5e1;','bottom:6px;text-align:center;font-size:15px;font-weight:600;color:#fff;')
r('.arc-bar .sm{display:none}','.arc-bar .arc-keys{display:none}.arc-bar .btn{padding:5px 8px;font-size:12px;min-height:30px}')
r('.arc-top{position:absolute;top:0;left:0;right:0;z-index:2;pointer-events:none}','.arc-top{position:absolute;top:4px;left:8px;z-index:2;pointer-events:none;border:0;border-radius:6px;background:rgba(11,17,28,.8);padding:4px}.arc-sc{height:28px}.arc-sub{font-size:11px;margin-top:2px}.arc-call{bottom:4px;left:26%;right:30%}')
r('.arc-end-in{','@media (pointer:coarse){.arc-keys{display:none}}.arc-end-in{')
r('width:58px;height:58px;background:#a855f7;color:#fff}','width:62px;height:62px;background:#a855f7;color:#fff;font-size:13px;padding:0}')
r('.arc-end{position','@media (hover:hover) and (pointer:fine){.arc-ctl{display:none}.arc-bar{justify-content:center;background:#0b111c;border-top:1px solid #22304a;padding:7px 10px}}.arc-end{position')
r('Cam: ${G3_CAMS[(UI.arcCam||0)%3][0]}','${G3_CAMS[(UI.arcCam||0)%3][0]}')
s=s.replace('b.textContent="Cam: "+G3','b.textContent=G3')
open("index_fo.html","w").write(s)
open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok")
