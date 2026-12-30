# v140: help defense by coach. Collapse on drives, one helper, or stay home on shooters
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("/* closing out: sprint, then chop the feet.",open("/home/claude/fo/helpd.js").read()+"/* closing out: sprint, then chop the feet.")
# ---- the brain: when help comes, who, and what the other three do
r("A.P.forEach(q=>q.hd9=null);\n if(b.pass&&b.pass!==A.hpP){A.hpP=b.pass;if(H0&&","A.P.forEach(q=>{if(q.hd9&&(q.hd9[3]===\"c\"||q.hd9[3]===\"h\"))q.hlJ=A.clk9||0;q.hd9=null;});hlSay();\n if(b.pass&&b.pass!==A.hpP){A.hpP=b.pass;if(!b.pass.lob)hlOut(1-b.pass.from.team,b.pass.to);if(H0&&")
r(" if(!h||A.state!==\"live\"||!A.crossed||A.pr||h.post||A.brk>0||arcIsZone(A.d[1-h.team].set)||arcPressing(1-h.team)||arcDb(1-h.team)){if(!(b.shot&&H0))A.hp9=null;return;}",
  " if(h&&A.state===\"live\"&&A.crossed&&!(A.brk>0)&&!arcIsZone(A.d[1-h.team].set)&&!arcPressing(1-h.team)&&!arcDb(1-h.team)&&(A.pr||h.post)){/* off a screen, or a big with his back to the basket */const rm=rimOf(h.team),L9=Math.hypot(rm-h.x,25-h.y)||1,to9=((rm-h.x)*h.vx+(25-h.y)*h.vy)/L9;if(h.post?L9<13&&hlK(1-h.team)>.6:A.pr.ph===\"roll\"&&L9<21&&(to9>6||L9<10))hlPinch(1-h.team,h,A.pr?[A.pr.dh,A.pr.ds,A.pr.tag]:[A.P.find(z=>z.team!==h.team&&A.P[z.man]===h)],h.post?.62:1);}\n if(!h||A.state!==\"live\"||!A.crossed||A.pr||h.post||A.brk>0||arcIsZone(A.d[1-h.team].set)||arcPressing(1-h.team)||arcDb(1-h.team)){if(!(b.shot&&H0))A.hp9=null;return;}")
r("fr=dx*fx+dy*fy,beat=L<24&&(fr<.4||d>3.8||on.lag>.25||on.stuck>0||on.ank>0)&&(to>6||L<11);",
  "fr=dx*fx+dy*fy,K=hlK(t),lv=hlLv(K),by9=on.lag>.25||on.stuck>0||on.ank>0,beat=lv===2?L<24&&(fr<.8||d>3.8||by9||L<17&&to>6.5)&&(to>5||L<11):lv===1?(L<24&&(fr<.4||d>3.8||by9)||L<12.5&&to>7)&&(to>6||L<11):L<15&&(fr<.3||d>4||by9)&&(to>6||L<9);")
r("if(z.team!==t||z===on||z===me&&t===0||z.stuck>0||z.lag>.3)return;const m=A.P[z.man],md=m?Math.hypot(m.x-rim,m.y-25):20,","if(z.team!==t||z===on||z===me&&t===0||z.stuck>0||z.lag>.3||hlStay(z))return;const m=A.P[z.man],md=m?Math.hypot(m.x-rim,m.y-25):20,")
r("(strong?3+(m.r.thr-66)*.09:m&&md>18?(m.r.thr-70)*.05:0);if(s<bs)","(strong?3+(m.r.thr-66)*.09:m&&md>18?(m.r.thr-70)*.05:0)*(1.7-1.2*K);if(s<bs)")
r('*(S==="pack"?.55:S==="deny"?1.35:1))H.by=by;}','*(lv===2?.45:lv===0?1.3:1))H.by=by;}')
r(' if(!H.by)return;const by=H.by,',' if(!H.by){if(lv===2)hlPinch(t,h,[on]);return;}const by=H.by,')
r("const rest=A.P.filter(z=>z.team===t&&z!==on&&z!==by&&!(z===me&&t===0));","const rest=A.P.filter(z=>z.team===t&&z!==on&&z!==by&&!(z===me&&t===0)&&!hlStay(z));")
r("if(H.t>.22+Math.max(0,74-c.r.pdf)*.006){if(bd<15){","if(H.t>.22+Math.max(0,74-c.r.pdf)*.006&&(lv<2||bd<15)){if(bd<15){")
r("const u=A.P[c.man];if(u&&u!==h&&u!==bm){","if(lv===2||lv===1&&K>.42){hlPinch(t,h,[on,by]);}const u=A.P[c.man];if(lv<2&&u&&u!==h&&u!==bm){")
r("z.hd9=[(m.x+(rim-m.x)*.24)*(1-w)+g[0]*w","if(!z.hd9)z.hd9=[(m.x+(rim-m.x)*.24)*(1-w)+g[0]*w")
# ---- before the drive: how far off his man he stands
r(":.3+clamp((66-G)/130,-.15,.14);{const sg=",":Math.max(.05,.3+clamp((66-G)/130,-.15,.14)+hlGap(q.team));{const sg=")
r("clamp((arcD2(h,m)-15)/70,0,.26)*(1-clamp((G-72)/40,0,.5))","clamp((arcD2(h,m)-15)/70,0,.26)*(1-clamp((G-72)/40,0,.5))*hlShade(q.team)")
r("f=hasB?.17:.46-clamp((m.r.thr-66)/110,-.10,.22);","f=hasB?.17:.46-clamp((m.r.thr-66)/110,-.10,.22)+(hlK(q.team)-.85)*.22;")
r("const hp=A.P.filter(z=>z.team===q.team&&z!==on).sort((a,b)=>Math.hypot(a.x-rim,a.y-25)","const hp=A.P.filter(z=>z.team===q.team&&z!==on&&!hlStay(z)).sort((a,b)=>Math.hypot(a.x-rim,a.y-25)")
r("const c=A.P.filter(z=>z.team===q.team&&z!==on).map(z=>{const m=A.P[z.man];return [z,Math.hypot(z.x-rim,z.y-25)+","if(hlStay(q))return false;const c=A.P.filter(z=>z.team===q.team&&z!==on&&!hlStay(z)).map(z=>{const m=A.P[z.man];return [z,Math.hypot(z.x-rim,z.y-25)+")
r("if(arcPnrD(q,dt,spd,rim))return true;if(!c&&h&&(arcTeamHelp(","if(hlFlat(q,dt))return true;if(arcPnrD(q,dt,spd,rim))return true;if(!c&&h&&(arcTeamHelp(")
r("function arcRotate(q,spd){const A=ARC,","function arcRotate(q,spd){if(q.hlR>0)return false;const A=ARC,")
# ---- your call: the menu and the D-pad
r('["set","Half court",DSETS],["press"','["set","Half court",DSETS],["help","Help on drives",HLP],["press"')
r('off=(k==="dbl"||k==="pnr")&&arcIsZone(A.d[0].set)','off=(k==="dbl"||k==="pnr"||k==="help")&&arcIsZone(A.d[0].set)')
r('return k==="late"?arcLT("d"):k==="pnr"','return k==="late"?arcLT("d"):k==="help"?A.d[0].help||"auto":k==="pnr"')
r('d:["Against screens","pnr",["auto","switch","hedge"],["drop","blitz","under"]]}','d:["Help on drives","help",["coll","norm","home"],["auto","switch","hedge"],"pnr",["drop","blitz","under"]]}')
r('d:["Against screens",""]}};','d:["Help and screens","Collapse or stay home"]}};')
r("T=C[0];k=C[1];if(!C[2])",'T=Q.pg&&C[4]?"Against screens":C[0];k=Q.pg&&C[4]||C[1];if(!C[2])')
r("K=Q.pg?C[3]:C[2];const fit=","K=Q.pg===2?C[5]:Q.pg?C[3]:C[2];const fit=")
r('k==="pnr"?A.pnr0||"auto":A.d[0][k],nm=v=>','k==="pnr"?A.pnr0||"auto":k==="help"?A.d[0].help||"auto":A.d[0][k],nm=v=>k==="help"?HLP[v][0]:')
r("sb=v=>k===\"pl\"?","sb=v=>k===\"help\"?({coll:\"Everybody in the lane\",norm:\"Closest man steps up\",home:\"Stick to the shooters\"})[v]+(now===v?\". Press again for auto\":\"\"):k===\"pl\"?")
r('if(!Q.pg&&C[3])L.push({k:"more",t:"More",s:C[3].map(nm).slice(0,2).join(", ")+(C[3].length>2?"...":""),on:C[3].includes(now)});','const mr=Q.pg===1?C[5]:!Q.pg?C[3]:null;if(mr)L.push({k:"more",t:!Q.pg&&C[4]?"Against screens":"More",s:!Q.pg&&C[4]?"Switch, hedge, drop...":mr.map(nm).slice(0,2).join(", ")+(mr.length>2?"...":""),on:!(!Q.pg&&C[4])&&mr.includes(now)});')
r('if(z.k==="more"){Q.pg=1;qkShow();return;}','if(z.k==="more"){Q.pg=(Q.pg||0)+1;qkShow();return;}')
r(' else if(z.k==="now"){if(!A.crossed',' else if(z.k==="help"){D.help=D.help===v?"auto":v;UI.dcall={...D};if(D.help==="auto")sb="Back to your coaching style";else if(arcIsZone(D.set))sb="Counts when you\'re in man";}\n else if(z.k==="now"){if(!A.crossed')
r('?z.t:z.k==="pnr"?"Screens: "','?z.t:z.k==="help"?"Help: "+HLP[D.help][0].toLowerCase():z.k==="pnr"?"Screens: "')
r("Up half court, left double team, right press, down screens","Up half court, left double team, right press, down help and screens")
r('L[v][L[v].length-1]+(ps&&ps.n?','L[v][L[v].length-1]+(k==="help"&&v==="auto"&&!off?` Right now: ${["stay home","one helper","collapse"][hlLv(hlK(0))]}.`:"")+(ps&&ps.n?')
# ---- scouting
r('<div style="margin-top:6px">${esc(ctWhat(o))}</div>','<div style="margin-top:6px">${esc(ctWhat(o)+" "+hlScout(o,T(S.user)))}</div>')
open(P,"w").write(s);print("help ok")
