/* ============ feel and half length ============ */
const AMINS=[[2,"Quick"],[4,"Standard"],[6,"Longer"],[8,"8 minutes"],[10,"10 minutes"],[20,"Real college length"]];
const AFEEL={now:["Current","Quick first steps and fast breaks. The way it plays today."],cls:["Classic","Slower and heavier, like the college games from around 2010. Players take time to get going, bodies stop you, and the other team works for a good shot."]};
function lsGet(k){try{return localStorage.getItem(k);}catch(e){return null;}}
function lsSet(k,v){try{localStorage.setItem(k,v);}catch(e){}}
function arcFeel(){if(!UI.feel){const v=lsGet("hdFeel");UI.feel=AFEEL[v]?v:"now";}return UI.feel;}
function arcMinsPref(){if(!UI.arcMins){const v=+lsGet("hdMins");UI.arcMins=AMINS.some(m=>m[0]===v)?v:4;}return UI.arcMins;}
function arcFeelSet(v){UI.feel=v;lsSet("hdFeel",v);if(ARC)ARC.cls=v==="cls";const b=document.getElementById("arcFeelB");if(b)b.textContent="Feel: "+AFEEL[v][0];}
function arcFeelBtn(){arcFeelSet(arcFeel()==="cls"?"now":"cls");arcSay(AFEEL[UI.feel][0]+" feel.");}
/* long halves need real possessions: how long the other team is willing to work before it takes a merely decent look */
function arcPace(){const A=ARC;return Math.min(1.6,({8:.8,10:1.05,20:1.5}[A.mins]||0)+(A.cls?.3:0));}
function arcHold(){const A=ARC;if(A.shot>(A.pcL===undefined?-9:A.pcL)+2||A.pcT===undefined){const p=arcPace(),y=arcSys(1);A.pcT=p>0?Math.max(9.5,30-p*(6+R()*8)*({run:.6,slow:1.2}[y]||1)):99;}A.pcL=A.shot;
 if(A.brk>0||A.shot<=A.pcT||A.clock<16||arcPressing(0))return false;return !(A.per>=2&&A.clock<120&&A.score[1]<A.score[0]);}
/* after a made basket the clock keeps running, as in college, until the last minute */
function arcRunClock(dt){const A=ARC;if(A.state==="live"||A.state==="shot")A.mk9=0;if(!A.mk9||A.ibs||A.mins<8||A.per>=2&&A.clock<60||A.clock<1)return;A.clock-=dt;}
function arcSetup(){const g=nextUserGame();if(!g){toast("No game to play right now");return;}const o=T(g.h===S.user?g.a:g.h),m=arcMinsPref(),f=arcFeel(),bt=(k,v,on,t)=>`<button class="${on?"on":""}" aria-pressed="${on}" data-act="arcset" data-k="${k}" data-v="${v}">${t}</button>`;
 UI.modal=`<h3>🎮 Play ${esc(o.name)}</h3><p class="sm"><b>${esc(gameVenue(g).nm)}</b> · ${esc(gameVenue(g).city)}</p>
 <div class="sm muted">Minutes per half</div><div class="seg" style="flex-wrap:wrap">${AMINS.map(([n])=>bt("mins",n,n===m,n)).join("")}</div><p class="sm">${m===20?"Real college length. Plan on close to an hour. Quit any time and the rest is simmed.":m>=8?`${m*2} minutes of game clock. The other team works the shot clock more.`:m===4?"The standard game.":m===2?"A quick one.":"A little longer than standard."}</p>
 <div class="sm muted" style="margin-top:8px">Feel</div><div class="seg">${Object.keys(AFEEL).map(k=>bt("feel",k,k===f,AFEEL[k][0])).join("")}</div><p class="sm">${AFEEL[f][1]}</p>
 <button class="btn pri" data-act="arcgo" data-v="${m}" style="width:100%;margin-top:10px">Tip off</button>
 <p class="sm muted" style="margin-top:12px">@@HELP@@
