# A clean screen: his name, one dot over the open man, a meter that answers in color. "Full help" brings the rest back
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function arcPlHud(c,g,me){if(ARC&&ARC.ft){return;}","""function hudC(){if(!["clean","full"].includes(UI.hudL))UI.hudL=lsGet("hdHelp")==="full"?"full":"clean";return UI.hudL==="clean";}
/* clean look: a dot over the best pass and nothing else. Green: open shot. Gold: the lob is there */
function hudDot(c,g,me){const A=ARC;if(A.off!==0||A.state!=="live"||A.dm||A.ball.h!==me||A.aDown||!(A.crossed||A.brk>0||arcPressing(1))||GP.icon>performance.now())return;let B=null;const roll=A.pr&&A.pr.s,ro=roll&&arcOpenRoll();
 A.P.forEach(q=>{if(q.team||q===me||q.rx===undefined)return;const o=arcOop(me,q),lob=o&&o.open,r=arcRead(me,q),pr=!A.crossed&&!(A.brk>0),ok=lob||q===roll&&ro||(pr?r.con>5.5&&r.r<.22:r.v>(q.op9>.5?.95:1.03)&&(r.d<12?r.con>2.8:r.ce>(q.op9>.5?2.1:2.8))&&r.r<.36&&r.d<26);q.op9=clamp((q.op9||0)+(ok?.09:-.07),0,1);if(q.op9<.5)return;const v=(lob?.5:0)+r.v+(q===A.dot9?.15:0);if(!B||v>B.v)B={q,v,lob};});
 A.dot9=B&&B.q;if(!B)return;const p=g3Pt([B.q.rx,(B.q.tp||7)+.55,B.q.ry]);if(!(p[2]>0))return;const x=clamp(p[0],14,g.cw-14),y=Math.max(40,p[1]-8),z=g.cw<600?5:6.5;c.globalAlpha=clamp((B.q.op9-.4)*2.5,0,1);c.beginPath();c.arc(x,y,z,0,7);c.fillStyle=B.lob?"#ffbd1a":"#3df08a";c.fill();c.lineWidth=2.5;c.strokeStyle="rgba(6,10,18,.85)";c.stroke();c.globalAlpha=1;}
/* the meter answers for itself: it holds a moment in the color of the release */
function hudMeter(c,g){const M=ARC.mtr;if(!M||!(M.t>0))return;M.t-=g.dt||.016;const q=M.q,mid=g3Pt([q.rx,(q.rz||0)+4.6,q.ry]);if(!(mid[2]>0)||q.rx===undefined)return;const R=clamp(g.cw*.045,26,44),X=mid[0]-R*.2,Y=mid[1],a0=Math.PI*.72,k=Math.PI*.56;c.globalAlpha=clamp(M.t*4,0,1);c.lineCap="round";const arc=(a,b,col,w)=>{c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.arc(X,Y,R,a0+a*k,a0+b*k);c.stroke();};arc(0,1,"rgba(6,10,18,.8)",11);arc(0,clamp(M.f,.02,1),M.c,M.p?9:7);if(M.p){c.globalAlpha*=.35;arc(0,1,M.c,17);}c.globalAlpha=1;}
function arcPlHud(c,g,me){if(ARC&&ARC.ft){return;}if(hudC()){hudMeter(c,g);hudDot(c,g,me);const p=ARC.pl;if(ARC.off!==0||ARC.state!=="live"||ARC.dm||!p||p.t!==0)return;if(p.k9===undefined)p.k9=g.t;const e=g.t-p.k9;if(e<2.4){const t=PLAYS[p.k].n,sm=g.cw<600;c.globalAlpha=clamp(Math.min(e*6,(2.4-e)*3),0,1);c.font=g3Font(800,sm?12:15);const w=c.measureText(t).width+20;c.fillStyle="rgba(8,12,20,.72)";c.fillRect(g.cw/2-w/2,10,w,sm?21:25);c.fillStyle="#fff";c.textAlign="center";c.textBaseline="middle";c.fillText(t,g.cw/2,10+(sm?11:13));c.globalAlpha=1;}
  /* one line for the man the play is for, early on */
  if(e<2&&p.ph===0){const P=PLAYS[p.k].ph[0],ch=(P.rd||[]).find(z=>z!=="h"&&p.T[z]),q=ch&&p.R[ch];if(q&&q.rx!==undefined&&q!==ARC.ball.h){const T=p.T[ch],W=Array.isArray(T[0])?T.slice(p.w[ch]||0):[T],S=[[q.rx,q.ry],...W.map(m=>[mir(0,m[0]),25+p.sg*m[1]])].map(v=>g3Pt([v[0],.05,v[1]]));if(!S.some(v=>v[2]<=1)){c.globalAlpha=clamp((2-e)*1.5,0,.6);c.strokeStyle="#ffbd1a";c.lineWidth=3;c.lineJoin="round";c.beginPath();S.forEach((v,i)=>i?c.lineTo(v[0],v[1]):c.moveTo(v[0],v[1]));c.stroke();c.globalAlpha=1;}}}return;}""")
# words after a shot
r("if(A.fbk&&A.fbk.t>0){A.fbk.t-=g.dt;const q=A.fbk.q;if(q.tp){","if(A.fbk&&A.fbk.t>0){A.fbk.t-=g.dt;const q=A.fbk.q;if(q.tp&&!hudC()){")
r("if(A.fbk&&A.fbk.t>0&&A.fbk.q===q)y-=26;","if(A.fbk&&A.fbk.t>0&&A.fbk.q===q&&!hudC())y-=26;")
r('{const off=t-rt;const con=arcContest(me);A.fbk=','{const off=t-rt;const con=arcContest(me);A.mtr={q:me,t:.55,f:clamp(t/(rt*2),0,1),p:q>=.86,c:q>=.86?"#3df08a":q>.6?"#ffd45a":"#ff7a6b"};A.fbk=')
# his name
r('const SL=q?skPlay(q):[],sz=px*1.28','const SL=q&&!hudC()?skPlay(q):[],sz=px*1.28')
r('const p=g3Pt([me.rx,me.tp+.55,me.ry]),t=`${jnum(me.p)} ${me.p.ln.toUpperCase()}`;','const HC=hudC(),p=g3Pt([me.rx,me.tp+.55,me.ry]),t=HC?me.p.ln.toUpperCase():`${jnum(me.p)} ${me.p.ln.toUpperCase()}`;')
r('arcHL(me)>1?"#e2571b":"rgba(8,12,20,.78)","#fff",13,me)','arcHL(me)>1?"#e2571b":HC?"rgba(8,12,20,.55)":"rgba(8,12,20,.78)","#fff",HC?11:13,me)')
r('arcHL(me)>1?"#e2571b":"rgba(8,12,20,.82)","#fff",13,me)','arcHL(me)>1?"#e2571b":HC?"rgba(8,12,20,.55)":"rgba(8,12,20,.82)","#fff",HC?11:13,me)')
r('c.fillStyle="rgba(0,0,0,.55)";c.fillRect(x-1,y-1,bw+2,6);c.fillStyle="#ffbd1a";c.fillRect(x,y,bw*A.turbo[0],4);if(me.e){const en=me.e.en;','if(!HC||A.turbo[0]<.97){c.fillStyle="rgba(0,0,0,.55)";c.fillRect(x-1,y-1,bw+2,6);c.fillStyle="#ffbd1a";c.fillRect(x,y,bw*A.turbo[0],4);}if(me.e&&(!HC||me.e.en<.45)){const en=me.e.en;')
r('const h=A.ball.h;if(h&&h!==me&&h.tp){const p=g3Pt([h.rx,h.tp+.5,h.ry]);','const h=A.ball.h;if(h&&h!==me&&h.tp&&!hudC()){const p=g3Pt([h.rx,h.tp+.5,h.ry]);')
r('if(ic||A.off===0&&h===me&&A.state==="live")A.P.forEach','if(ic||!hudC()&&A.off===0&&h===me&&A.state==="live")A.P.forEach')
r('const SL=skPlay(q).slice(0,2),z=g.cw<600?15:17','const SL=hudC()?[]:skPlay(q).slice(0,2),z=g.cw<600?15:17')
# presses and matchup tags
r('if(arcPrWin()){const on=arcWill(0),b=','const HC=hudC();if(arcPrWin()&&(!HC||(A.prT9=(A.prT9||0)+(g.dt||.016))<14)){const on=arcWill(0),b=')
r('if(!k||A.state!=="live"&&A.state!=="inbound")return;if(A.off===0){if(A.state==="live"){pill(DPRESS','if(!k||HC||A.state!=="live"&&A.state!=="inbound")return;if(A.off===0){if(A.state==="live"){pill(DPRESS')
# the line of words along the bottom: there when something happens, then gone
r('if(c&&t)c.textContent=t;if(big)','if(c&&t){c.textContent=t;if(hudC()){c.style.transition="none";c.style.opacity=1;clearTimeout(A.cT9);A.cT9=setTimeout(()=>{c.style.transition="opacity .5s";c.style.opacity=0;},2600);}else{c.style.opacity=1;}}if(big)')
r('{t:"Player response",v:','{t:"On-screen help",v:hudC()?"Clean":"Full",s:hudC()?"A name, a dot over the open man, the shot meter":"Tags, badges, routes and shot grades",lr:()=>{UI.hudL=hudC()?"full":"clean";lsSet("hdHelp",UI.hudL);const e=document.getElementById("arcCall");if(e)e.style.opacity=1;}},{t:"Player response",v:')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok clean")
