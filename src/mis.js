/* ============ mismatches: who is guarding whom, and what to do about it ============ */
function arcGuard(q){const A=ARC,n=arcNearest(q,1-q.team);if(arcIsZone(A.d[1-q.team].set))return n;const m=A.P.find(z=>z.team!==q.team&&A.P[z.man]===q);if(!m)return n;return n&&n!==m&&arcD2(n,q)<4.5&&arcD2(m,q)>8?n:m;}
/* g: too quick for his man. b: too big and strong for him. Both 0 to 1, about 0 in an even matchup */
function arcMM(q,D){if(!D)return {g:0,b:0};const a=q.r,r=D.r,hq=q.p.ht||78,hd=D.p.ht||78,big=hd>=81||D.i>=3&&hd>=79,sm=hq<=79||q.i<=1;return {g:clamp(((a.spd+a.drb)/2-(r.spd*.6+r.pdf*.4)-4)/38+(big&&sm&&hd-hq>=3?.22:0),0,1)*(sm||a.drb>=72?1:.35),b:hq-hd>=(q.i>=3?2:4)?clamp(((hq-hd)*3.2+clamp(a.fin-r.idf,-25,25)*.6-7)/36,0,1):0};}
function arcMQ(q){const A=ARC,D=arcGuard(q),t=A.clk9||0,c=q.mm9;if(c&&c.D===D&&t-c.t<.25&&t>=c.t)return c;const m=arcMM(q,D),z=arcIsZone(A.d[1-q.team].set)?.35:1;return q.mm9={g:m.g*z,b:m.b*z,D,t};}
/* the switch just happened: talk about it, and clear out for whoever won it */
function arcSwitched(p){const A=ARC,h=p.h,s=p.s,t=h.team,M=arcMM(h,p.ds),B=arcMM(s,p.dh);h.mm9=s.mm9=null;A.swT=A.clk9||0;if(M.g>.3||B.b>.35)A.mmK=4.5;if(t===0)arcSay(M.g>.3&&M.g>=B.b?`They switch. ${arcName(p.ds)} is too slow for you: cross him up!`:B.b>.35?`They switch. ${arcName(p.dh)} is stuck on ${arcName(s)}: throw it inside!`:"They switch the screen.");else if(M.g>.3||B.b>.35)arcSay(M.g>=B.b?`${arcName(h)} gets ${arcName(p.ds)} on a switch. Watch the drive.`:`${arcName(s)} has ${arcName(p.dh)} sealed on a switch. Help inside!`);}
/* once the ball is somewhere else, a switched pair trades back */
function arcScram(dt){const A=ARC;A.mmK=Math.max(0,(A.mmK||0)-dt);A.isoC=Math.max(0,(A.isoC||0)-dt);const me=A.P[A.ctrl],b=A.ball;A.digT=me&&me.post&&me.team===0&&Math.hypot(rimOf(0)-me.x,25-me.y)<13?(A.digT||0)+dt:0;
 if(A.state!=="live"||!b.h||A.pr||(A.clk9||0)-(A.swT||0)<3||(A.scr9=(A.scr9||0)-dt)>0)return;A.scr9=.4;const D=A.P.filter(z=>z.team!==A.off),hm=z=>z.team===0?5+z.i:z.i;for(const u of D){if(u.man===hm(u))continue;const v=D.find(z=>z!==u&&z.man===hm(u)&&u.man===hm(z));if(!v||u===me||v===me)continue;const a=A.P[u.man],c=A.P[v.man];if(b.h===a||b.h===c||arcD2(u,v)>11||arcD2(b.h,a)<9||arcD2(b.h,c)<9)continue;const m=u.man;u.man=v.man;v.man=m;return;}}
/* a big with a small man on him goes and gets position on the block */
function arcSeal(q,off,spd,dt){const A=ARC,b=A.ball,h=b.h;q.slT=Math.max(-3,(q.slT||0)-dt);if(!A.crossed||A.state!=="live"||!h||h===q||A.brk>0||A.pl||q.scr||q.cut||arcIsZone(A.d[1-off].set))return false;const rim=rimOf(off),m=arcMQ(q),hd=Math.hypot(h.x-rim,h.y-25);if(m.b<.35||q.r.fin<56||hd<15)return false;
 if(!(q.slT>0)){if(q.slT>-2.4&&q.sl9||A.P.some(z=>z!==q&&z.team===off&&z.slT>0))return false;q.slT=5;q.sl9=1;const s=h.y-25;q.slS=Math.abs(s)>5?Math.sign(s):q.y>25?1:-1;}
 const d=Math.hypot(q.x-(rim-dirOf(off)*5),q.y-(25+q.slS*7.4));arcMove(q,rim-dirOf(off)*5,25+q.slS*7.4,spd*(d>10?1.05:.8));return true;}
/* one on one against a slower man: back it out, set him up, go by him */
function arcIsoGo(h){const A=ARC;if((A.isoC||0)>0)return false;A.iso9={h,t:4.2,a:0,m:0,n:1+(R()<h.r.drb/170?1:0)};A.isoC=7;return true;}
function arcIsoCpu(h,dt,rim,d,con,sp){const A=ARC,I=A.iso9;if(!I)return false;const D=arcGuard(h);if(I.h!==h||(I.t-=dt)<=0||A.shot<4||!D||h.dv9>0||A.P.filter(z=>z.team!==h.team&&arcD2(z,h)<5.5).length>1){A.iso9=null;return false;}I.a+=dt;const L=d||1,f=[(rim-h.x)/L,(25-h.y)/L];
 if(I.a<.7&&d<23.5&&!I.m){const q=arcRing(h.team,arcTh(h.team,h.x,h.y)*.8,25);arcMove(h,q[0],q[1],sp*.85);return true;}
 if(I.a>.5&&con>4.6&&(d>21.5&&d<25.8&&h.r.thr>=70||d<=20&&d>9&&h.r.mid>=70)&&R()<dt*3.2){A.iso9=null;arcJump(h);return true;}
 if(I.m>=I.n&&!(h.mvT>0)&&(D.lag>0||D.stuck>0||arcD2(D,h)>3||R()<dt*3)){A.iso9=null;h.dv9=1.8;return false;}
 if(con<6.4&&I.m<I.n&&!(h.mcd>0)&&R()<dt*(2+h.r.drb/35)){I.m++;const s=R()<.5?1:-1;arcDrib(h,f[0]*.5-f[1]*s,f[1]*.5+f[0]*s,R()<(h.r.drb-55)/200?"spin":undefined);return true;}
 arcMove(h,h.x+f[0]*3,h.y+f[1]*3,sp*(con>5?.6:.32));return true;}
/* what you see: a small tag when the matchup is in your favor */
function arcMisHud(c,g,me){const A=ARC;if(A.off!==0||A.state!=="live"||A.dm||!A.crossed||A.ball.h!==me)return;const rim=rimOf(0),tag=(q,t,up)=>{const pt=g3Pt([q.rx,(q.tp||7)+.4,q.ry]);if(pt[2]<=0)return;c.font=g3Font(900,12);const w=c.measureText(t).width+12,x=clamp(pt[0],w/2+4,g.cw-w/2-4),y=Math.max(46,pt[1]-up);c.fillStyle="#ffbd1a";c.fillRect(x-w/2,y-9,w,18);c.fillStyle="#1a1204";c.textAlign="center";c.textBaseline="middle";c.fillText(t,x,y+.5);};
 A.P.forEach(q=>{if(q.team||q.rx===undefined)return;const m=arcMQ(q),d=Math.hypot(q.x-rim,q.y-25),is=q===me,k=is?(m.g>(q.mg9?.32:.42)&&d<32?"TOO SLOW FOR YOU":m.b>(q.mg9?.35:.45)&&d<22?"TOO SMALL FOR YOU":""):m.b>(q.mg9?.35:.45)&&d<15&&!(q.op9>=.5)?"POST HIM UP":"";q.mg9=k?1:0;if(k)tag(q,k,is?62:58);});}
/* put the five in real spots: best handler at the point, then small to big */
function arcFive(t){const L=playable(t).slice(0,5),sz=p=>{const r=X(p);return (p.ht||78)+({G:-2.5,B:2.5}[p.pos]||0)+(r.idf-r.drb)*.05;},o=L.slice().sort((a,b)=>sz(a)-sz(b)),hd=p=>{const r=X(p);return r.drb*.55+r.pas*.45;};const g=o.slice(0,3).sort((a,b)=>hd(b)-hd(a))[0];return g?[g,...o.filter(p=>p!==g)]:L;}
