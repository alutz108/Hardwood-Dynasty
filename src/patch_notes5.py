# Five things from playing: see the ball come up, a camera in between, team ratings, truer rims and nets, help in the post
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# ======== 1. watch them bring it up
r("P=ibv?[mir(tm,ibv.k==='b'?77:clamp(ibv.x+3,16,75)),25+(ibv.y-25)*(ibv.k==='b'?.25:.34)]:off?[mx+(b[0]-mx)*.12,my+(b[2]-my)*.12]:[mx+(b[0]-mx)*.5,my+(b[2]-my)*.5];",
  "bk9=!off&&!ibv&&!A.ft&&(A.state==='dead'&&A.nx===1||A.state==='inbound'||A.state==='live'&&A.off===1&&!A.crossed),kb=g.bk9=cut?+bk9:(g.bk9||0)+(bk9-(g.bk9||0))*(1-Math.exp(-dt*(bk9?4:1.8))),kd=.5+.42*kb,P=ibv?[mir(tm,ibv.k==='b'?77:clamp(ibv.x+3,16,75)),25+(ibv.y-25)*(ibv.k==='b'?.25:.34)]:off?[mx+(b[0]-mx)*.12,my+(b[2]-my)*.12]:[mx+(b[0]-mx)*kd,my+(b[2]-my)*kd];")
r("off=A.off===0||A.nx===0,tm=A.nx!==null","off=A.nx===0||A.nx!==1&&A.off===0,tm=A.nx!==null")
r("if(ah<(A.state==='inbound'&&!A.ibs?26:9)&&Math.abs(RIMX[i]-g.eye[0])<24)return;","if(ah<(A.state==='inbound'&&!A.ibs?26:9)&&Math.abs(RIMX[i]-g.eye[0])<24||(g.bk9||0)>.03&&ah<36&&Math.abs(RIMX[i]-g.eye[0])<38&&Math.cos(g.yaw)*(RIMX[i]>47?-1:1)>.35){g.hd9[i]=1;return;}")
r("[0,1].forEach(i=>{if(g3Follow()&&g.eye&&!g.rp&&!A.show){","g.hd9=[0,0];[0,1].forEach(i=>{if(g3Follow()&&g.eye&&!g.rp&&!A.show){")
r("[0,1].forEach(sd=>{const x=RIMX[sd]+(sd?1.3:-1.3);D(","[0,1].forEach(sd=>{if(g.hd9&&g.hd9[sd])return;const x=RIMX[sd]+(sd?1.3:-1.3);D(")
# somebody actually goes and gets the ball out of the net
r("A.P.forEach(q=>{if(q.dk||q.z>0)return;q.fb=1;if(q.team===t&&q.i===3)q.oob=1;","A.P.forEach(q=>{if(q.dk||q.z>0)return;q.fb=1;if(q.team===t&&q.i===3){q.oob=1;const b=A.ball;if(A.mk9&&A.gl&&b.made&&!b.pk9&&(A.mkG=(A.mkG||0)+dt)<2.3){if(Math.hypot(q.x-b.x,q.y-b.y)<2.5&&b.z<6.2){b.pk9=q;b.nt9=0;}else{arcGo(q,b.x+(b.vx||0)*.2,b.y+(b.vy||0)*.2,arcSpd(q)*1.25);return;}}}")
# ======== 2. a camera between Classic and Behind high
r('["Classic",20,60]];','["Classic",20,60],["Classic wide",20,60]];')
r('try{v=localStorage.getItem("hdCam3");}catch(e){}UI.arcCam=v===null?(lkDesk()?2:0):(+v||0)%6;}','try{v=localStorage.getItem("hdCam3");if((v==="1"||v==="5")&&localStorage.getItem("hdCamW")!=="1"){v="6";localStorage.setItem("hdCam3","6");}localStorage.setItem("hdCamW","1");}catch(e){}UI.arcCam=v===null?(lkDesk()?2:0):(+v||0)%7;}')
r("(A.gl.cam%6<2||A.gl.cam%6===5));}","(A.gl.cam%7<2||A.gl.cam%7>4));}")
r("cm=G3_CAMS[g.cam%6]","cm=G3_CAMS[g.cam%7]")
r("A.gl.cam=UI.arcCam=(A.gl.cam+1)%6;","A.gl.cam=UI.arcCam=(A.gl.cam+1)%7;")
r("A.gl.cam=(A.gl.cam+d+5)%6;arcCam();","A.gl.cam=(A.gl.cam+d+6)%7;arcCam();")
r("const hi=g.cam%6===1,kl=g.cam%6===5,","const hi=g.cam%7===1,kw=g.cam%7===6,kl=g.cam%7===5||kw,")
r("(hi?5:kl?2:0):kl?(off?18.5+clamp(sp-12,0,12)*.1:21)+(port?6:0)","(hi?5:kw?4.5:kl?2:0):kl?(off?18.5+clamp(sp-12,0,12)*.1:21)+(kw?3.2:0)+(port?6:0)")
r("(port?17:hi?23:kl?15.5:13.5)","(port?17:hi?23:kw?19.5:kl?15.5:13.5)")
r("kl?(off?13.2:14.6)+(port?3:0)","kl?(off?13.2:14.6)+(kw?4.3:0)+(port?3:0)")
r("(port?60:hi?52:kl?45:47)","(port?60:hi?52:kw?50:kl?45:47)")
# ======== 4. rims, nets and bounces
r("const q=hpHit(v,w,n,.66,.45);","const q=hpHit(v,w,n,HPR.e||.66,.45);")
r("function hpLaunch(s,a){const rx=s.rim,sd=rx>47?1:-1,D=Math.hypot(rx-a[0],25-a[2]),","""/* a make keeps the speed and line it came in with; the net does the rest */
function hpDrop(b,s){const E=s.end,ok=E&&E.p&&E.v&&[...E.p,...E.v].every(Number.isFinite)&&Math.abs(E.p[0]-s.rim)<1&&E.v[1]<0;b.pk9=null;b.nt9=s.rim;ARC.mkG=0;if(ok){[b.x,b.z,b.y]=E.p;[b.vx,b.vz,b.vy]=E.v;}else{b.x=s.rim;b.y=25;b.z=9.9;b.vz=-9;b.vx=b.vy=0;}}
function hpNet(b,dt){const dx=b.x-b.nt9,dy=b.y-25,r=Math.hypot(dx,dy);if(b.z<8.3){b.nt9=0;b.vx*=.55;b.vy*=.55;return;}const u=clamp((10-b.z)/1.6,0,1),lim=.40-.28*u;if(r>lim){const k=(1-lim/r)*Math.min(1,dt*34);b.x-=dx*k;b.y-=dy*k;const vr=(b.vx*dx+b.vy*dy)/r;if(vr>0){b.vx-=dx/r*vr*1.25;b.vy-=dy/r*vr*1.25;}}const e=Math.exp(-dt*7);b.vx*=e;b.vy*=e;b.vz+=(-8.5-b.vz)*(1-Math.exp(-dt*13));}
function hpLaunch(s,a){const rx=s.rim,sd=rx>47?1:-1,D=Math.hypot(rx-a[0],25-a[2]),w9=s.made?0:Math.random()<.36?2:1,w8=s.made&&Math.random()<.4?2:1;HPR.e=s.made?.60:.67+clamp((D-9)/70,0,.15);const """)
r("er=s.made?R1()*g+.06:s.airb?-2.6:sg*(.55+Math.random()*.75+i*.012),la=s.made?R1()*g*.7:R1()*(.25+D*.012)","er=s.made?R1()*g+.06:s.airb?-2.6:w9===2&&i<34?sg*(.36+Math.random()*.42):sg*(.55+Math.random()*.75+i*.012),la=s.made?R1()*g*.7:w9===2&&i<34?R1()*.42:R1()*(.25+D*.012)")
r("(s.made?!rat||f.hits||i>45:f.hits))best=L;","(s.made?!rat||f.hits>=w8||f.hits&&i>30||i>45:f.hits>=w9||f.hits&&i>=34))best=L;")
r('arcSfx("rim",clamp(e[2]/16,.15,1)*(e[1]==="glass"?.6:1));','arcSfx("rim",clamp(e[2]/16,.15,1)*(e[1]==="glass"?.6:1));if(e[1]==="rim"&&e[2]>4&&ARC&&ARC.gl){const G9=ARC.gl,k9=s.rim>47?1:0;G9.rs=G9.rs||[0,0];G9.rs[k9]=Math.max(G9.rs[k9],clamp(e[2]/55,.06,.30));}')
r("}b.x=s.rim;b.y=25;if(A.gl){b.z=9.9;b.vz=-4;b.vx=b.vy=0;b.made=1;}else b.z=5;}","}b.x=s.rim;b.y=25;if(A.gl){hpDrop(b,s);b.made=1;}else b.z=5;}")
r("b.shot=null;b.made=1;b.x=s.rim;b.y=25;b.z=9.9;b.vz=-4;b.vx=b.vy=0;if(last)","b.shot=null;b.made=1;hpDrop(b,s);if(last)")
r("u=s.airb?1:Math.max(lg,(5.5+R()*R()*13)/hv);","u=s.airb?1:Math.max(1,3.4/hv);")
r("u=Math.max(1,(5+R()*5)/hv);","u=Math.max(1,3.4/hv);")
r("if(b.free||b.made){b.z=Math.max(fl,b.z+b.vz*dt);b.vz-=32.2*dt;","if(b.made&&b.pk9){const q=b.pk9,a=q.ang===undefined?0:q.ang;b.x=q.x+Math.cos(a)*1.0;b.y=q.y+Math.sin(a)*1.0;b.z+=(3.9-b.z)*(1-Math.exp(-dt*12));b.vx=b.vy=b.vz=0;}else if(b.free||b.made){if(b.made&&b.nt9)hpNet(b,dt);b.z=Math.max(fl,b.z+b.vz*dt);b.vz-=32.2*dt;")
r("b.vz=Math.abs(b.vz)*.6;b.vx=(b.vx||0)*.6;b.vy=(b.vy||0)*.6;}}","if(A.gl){const up=Math.abs(b.vz)*.74;if(up>1.4){b.vz=up;b.vx=(b.vx||0)*.80;b.vy=(b.vy||0)*.80;}else{b.vz=0;const e=Math.exp(-dt*1.7);b.vx=(b.vx||0)*e;b.vy=(b.vy||0)*e;}}else{b.vz=Math.abs(b.vz)*.6;b.vx=(b.vx||0)*.6;b.vy=(b.vy||0)*.6;}}}")
r("b.shot?dirOf(b.shot.by.team)*13:7);","b.shot?dirOf(b.shot.by.team)*13:b.pk9&&b.made?0:b.free||b.made?Math.min(14,1+Math.hypot(b.vx||0,b.vy||0)/.6):7);")
r("fl=g.net[sd];if(g.rs","n9=g.net[sd],fl=n9>0?Math.sin(Math.PI*Math.min(1,(1-n9)*1.15+.10))*1.15:0;if(g.rs")
# ======== 5. the post: tell him how, a few times
r("function arcFtHud(c,g){const A=ARC,F=A.ft;if(!F)return;","""/* a short line under the action the first several times, then it leaves you alone */
function ptHint(c,g){const A=ARC,me=A.P[A.ctrl];if(!GP.use||!arcTips()||A.paused||A.dm||A.show||A.off!==0||A.state!=="live"||!me||A.ball.h!==me||!A.crossed||A.brk>0||A.aDown){A.ptT=0;return;}if(UI.ptN===undefined)UI.ptN=(lsGet("hdPtN")||"0,0").split(",").map(Number);
 const d=Math.hypot(rimOf(0)-me.x,25-me.y),k=me.post?1:(me.i>=3||arcMQ(me).b>.4)&&d<19&&arcOnBody(me,5)?0:-1;if(k<0||UI.ptN[k]>=(k?8:10)){A.ptT=0;return;}if(A.ptK!==k){A.ptK=k;A.ptT=0;}A.ptT=(A.ptT||0)+(g.dt||.016);if(A.ptT<.25)return;const id=k+"|"+(A.poN||0)+"|"+me.i;if(A.ptI!==id){A.ptI=id;UI.ptN[k]++;lsSet("hdPtN",UI.ptN.join(","));}
 const n=gpAct,t=k?`Push in: back him down  ·  Right stick: drop step or spin  ·  ${n("shoot")} hook  ·  ${n("mod")} + ${n("shoot")} fade`:`Hold ${n("hold")} to post up`,sm=g.cw<900;c.font=g3Font(700,sm?12:15);const w=c.measureText(t).width+26,x=Math.max(w/2+8,Math.min(g.cw/2,g.cw-(sm?170:215)-w/2)),y=g.chh-(sm?28:36);c.globalAlpha=clamp((A.ptT-.25)*5,0,1);c.fillStyle="rgba(8,12,20,.80)";c.beginPath();if(c.roundRect)c.roundRect(x-w/2,y-14,w,28,7);else c.rect(x-w/2,y-14,w,28);c.fill();c.fillStyle="#fff";c.textAlign="center";c.textBaseline="middle";c.fillText(t,x,y+1);c.globalAlpha=1;}
function arcFtHud(c,g){const A=ARC,F=A.ft;if(!F){ptHint(c,g);return;}""")
# ======== 3. team ratings, straight from the roster
r("function qmRate(t){const A=teamAgg(t),d=playable(t).slice(0,8);return {o:Math.round(d.reduce((s,p)=>s+p.ovr,0)/(d.length||1)),","""/* every player counts for as many minutes as he plays. Then teams are put on one scale: an average Division I team is 74, the best are in the 90s */
let TMO=null;
function tmRaw(t){const d=playable(t),m=minutesFor(t,d);let w=0,o=0,a=0,b=0;d.forEach((p,i)=>{const k=m[i]||0;if(!(k>0))return;const x=X(p);w+=k;o+=p.ovr*k;a+=((x.thr+x.mid)*.28+x.fin*.22+x.pas*.12+x.drb*.10)*k;b+=(x.pdf*.34+x.idf*.30+x.reb*.16+x.blk*.10+x.stl*.10)*k;});w=w||1;return [o/w,a/w,b/w];}
function tmAll(){const k=S.year+"|"+S.phase+"|"+S.day+"|"+S.step;if(TMO&&TMO.s===S&&TMO.T===S.teams&&TMO.k===k)return TMO;const R=S.teams.map(tmRaw),N=[0,1,2].map(j=>{const m=R.reduce((a,x)=>a+x[j],0)/R.length;return [m,Math.sqrt(R.reduce((a,x)=>a+(x[j]-m)**2,0)/R.length)||1];}),sc=x=>x.map((v,j)=>{const q=74+(v-N[j][0])/N[j][1]*8.6;return clamp(Math.round(q>87?87+(q-87)*.62:q),45,99);}),M=S.teams.map((t,i)=>({id:t.id,raw:R[i][0],v:sc(R[i])}));M.slice().sort((a,b)=>b.raw-a.raw).forEach((x,i)=>x.rk=i+1);TMO={s:S,T:S.teams,k,N,sc,M};return TMO;}
/* {o overall, a offense, d defense, rk where that ranks in the country} */
function teamOvr(t){const Q=tmAll();if(t.id===S.user){const x=tmRaw(t),v=Q.sc(x);return {o:v[0],a:v[1],d:v[2],rk:1+Q.M.filter(m=>m.id!==t.id&&m.raw>x[0]).length};}const m=Q.M[S.teams.indexOf(t)]||Q.M.find(m=>m.id===t.id);return m?{o:m.v[0],a:m.v[1],d:m.v[2],rk:m.rk}:{o:74,a:74,d:74,rk:0};}
const tmBox=(v,z)=>`<b class="tmo" style="display:inline-block;min-width:${z?44:30}px;text-align:center;padding:${z?"3px 8px":"1px 6px"};border-radius:6px;font-size:${z||14}px;line-height:1.2;color:#fff;background:${v>=90?"#0f8a4b":v>=82?"#2b7a3f":v>=74?"#2a5f9e":v>=66?"#a86a12":"#9a3030"}">${v}</b>`;
function tmStrip(t){const v=teamOvr(t);return `<div class="panel row" data-act="team" data-v="${t.id}" role="button" tabindex="0" style="gap:14px;cursor:pointer;flex-wrap:wrap">${tmBox(v.o,26)}<div class="grow"><b>${esc(t.name)} overall</b><div class="sm muted">No. ${v.rk} of ${S.teams.length} in the country</div></div><div class="sm" style="text-align:right">Offense ${tmBox(v.a)}<div style="margin-top:4px">Defense ${tmBox(v.d)}</div></div></div>`;}
function tmTab(){const cf=UI.tmCf||"all",L=tmAll().M.map(m=>({t:T(m.id),v:teamOvr(T(m.id))})).filter(x=>cf==="all"||x.t.conf===cf).sort((a,b)=>a.v.rk-b.v.rk),n=UI.tmN||60;return `<p class="sm muted">Built from every roster. Players count by how much they play, so injuries and lineup changes move it.</p><select data-act="tmcf" aria-label="Conference" style="width:100%;margin-bottom:8px"><option value="all">All teams</option>${[...new Set(S.teams.map(t=>t.conf))].sort().map(c=>`<option ${c===cf?"selected":""}>${esc(c)}</option>`).join("")}</select><div class="tscroll"><table><thead><tr><th></th><th style="text-align:left">Team</th><th>OVR</th><th>OFF</th><th>DEF</th><th>W-L</th></tr></thead><tbody>${L.slice(0,n).map(({t,v})=>`<tr data-act="team" data-v="${t.id}" style="cursor:pointer"><td class="num muted">${v.rk}</td><td><span class="row" style="gap:7px">${badge(t,22)}<span style="${t.id===S.user?"font-weight:700":""}">${esc(t.name)}</span></span></td><td>${tmBox(v.o)}</td><td class="num">${v.a}</td><td class="num">${v.d}</td><td class="num">${rec(t)}</td></tr>`).join("")}</tbody></table></div>${L.length>n?`<button class="btn" data-act="tmmore" style="width:100%;margin-top:8px">Show more</button>`:""}`;}
function qmRate(t){const A=teamAgg(t),d=playable(t).slice(0,8),V9=teamOvr(t);return {o:V9.o,V:V9,""")
r('["Defense",A.pdf],["Speed",A.spd]].map(([n,v])=>[n,Math.round(v)]),top','["Perimeter D",A.pdf],["Speed",A.spd]].map(([n,v])=>[n,Math.round(v)]),top')
r("const qmRank=()=>keySort(S.teams,t=>STR[t.id]).map(t=>t.id);","const qmRank=()=>tmAll().M.slice().sort((a,b)=>a.rk-b.rk).map(m=>m.id);")
r('<span>Overall<br>No. ${rk.indexOf(t.id)+1} in the country</span></div>','<span>Overall<br>No. ${rk.indexOf(t.id)+1} in the country</span></div>${[["Offense",r.V.a],["Defense",r.V.d]].map(([n,v])=>`<div class="qxr"><span><b>${n}</b></span><i><u style="width:${clamp((v-35)*1.6,4,100)}%"></u></i><b>${v}</b></div>`).join("")}')
r("""const u=T(S.user),g=nextUserGame();let h="";""","""const u=T(S.user),g=nextUserGame();let h=tmStrip(u);""")
r('<div class="rec">${rec(L)}</div><div class="rec" style="font-size:12.5px">${esc(coachName(L))}</div>','<div class="rec">${rec(L)}</div><div style="margin:5px 0 3px">${tmBox(teamOvr(L).o,20)}</div><div class="rec" style="font-size:12.5px">${esc(coachName(L))}</div>')
r('<div class="rec">${rec(Rt)}</div><div class="rec" style="font-size:12.5px">${esc(coachName(Rt))}</div>','<div class="rec">${rec(Rt)}</div><div style="margin:5px 0 3px">${tmBox(teamOvr(Rt).o,20)}</div><div class="rec" style="font-size:12.5px">${esc(coachName(Rt))}</div>')
r('<div class="when"><span>Style matchup</span>','${(()=>{const a=teamOvr(L),b=teamOvr(Rt);return `<div class="when"><span>Overall</span><span>${esc(L.ab)} No. ${a.rk} · ${esc(Rt.ab)} No. ${b.rk}</span></div><div class="when"><span>Offense vs defense</span><span>${esc(L.ab)} ${a.a} vs ${b.d} · ${esc(Rt.ab)} ${b.a} vs ${a.d}</span></div>`;})()}<div class="when"><span>Style matchup</span>')
r('seg("rank",[["top","Top 25"],["net","NET"],','seg("rank",[["top","Top 25"],["tm","Ratings"],["net","NET"],')
r('if(v==="net")return h+netView();','if(v==="tm")return h+tmTab();if(v==="net")return h+netView();')
r('</div></div><span class="num">${rec(t)}</span><span class="sm" style="width:30px;text-align:right">${mv===null','</div></div>${tmBox(teamOvr(t).o)}<span class="num">${rec(t)}</span><span class="sm" style="width:30px;text-align:right">${mv===null')
r('if(a==="rfilter"){UI.rFilter=el.value;render();}','if(a==="rfilter"){UI.rFilter=el.value;render();}\n if(a==="tmcf"){UI.tmCf=el.value;UI.tmN=60;render();}')
r('if(a==="selshow"){openSel(0);return;}','if(a==="tmmore"){UI.tmN=(UI.tmN||60)+100;render();return;}\n if(a==="selshow"){openSel(0);return;}')
r(' <div class="panel sm">Top seven: 3-point',' ${tmStrip(t)}<div class="panel sm">Top seven: 3-point')
r('· NET ${S.netR[t.id]} ·','· NET ${S.netR[t.id]} ·')
r('<div class="grow"><div class="sm muted">Scouting report · ${dateOf(g.d)}</div>','${tmBox(teamOvr(o).o,24)}<div class="grow"><div class="sm muted">Scouting report · ${dateOf(g.d)}</div>')
r("${g.ev||(g.c?opp.conf:\"Non-conference\"))}</div></div><div style=\"text-align:right\">${res}</div></button>`;}","${g.ev||(g.c?opp.conf:\"Non-conference\"))}</div></div><div style=\"text-align:right\">${res}</div></button>`;}") if False else None
r("</div></div><div style=\"text-align:right\">${res}</div></button>`;}","</div></div>${g.done?\"\":tmBox(teamOvr(opp).o)}<div style=\"text-align:right\">${res}</div></button>`;}")
r("tx(`Coach ${coachName(T1)}`,tx0,y+(P?103:128),\"o\",P?16:19,\"rgba(255,255,255,.86)\",A0,W0-190);","{const V9=teamOvr(T1);tx(`${V9.o} OVERALL   ·   OFF ${V9.a}   ·   DEF ${V9.d}`,tx0,y+(P?101:124),\"h\",P?19:24,\"#fff\",A0,W0-190);tx(`Coach ${coachName(T1)}`,tx0,y+(P?122:148),\"o\",P?13:15,\"rgba(255,255,255,.75)\",A0,W0-190);}")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok notes5")
