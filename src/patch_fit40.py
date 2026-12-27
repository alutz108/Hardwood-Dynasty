# Short games: the rotation plan is squeezed to fit the game you're playing (both teams), and rebounds, assists, steals and blocks stretch to believable full game numbers
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- rotations ----------
r("""while(o.length<5){const f=L.find(e=>!o.includes(e));if(!f)break;o.push(f);}return o;});}catch(e){console.warn("rot",e);}}""",
"""while(o.length<5){const f=L.find(e=>!o.includes(e));if(!f)break;o.push(f);}return o;});}catch(e){console.warn("rot",e);}
 /* the other staff has a plan too */
 A.rotC=null;try{const d=playable(A.o),L=A.ros[1];A.rotC=rotGen(d,minutesFor(A.o,d)).map(c=>c.map(i=>L.find(e=>e.p.id===i)).filter(Boolean));if(A.rotC.some(c=>c.length<5))A.rotC=null;}catch(e){console.warn("rot",e);}}
/* the plan is written for 40 minutes. Whatever length you play, this is the slice of the game he's still owed right now. Below zero means he has played ahead of it */
function arcOwe(e){const A=ARC,P=e.team?A.rotC:A.rot;if(!P)return 0;const x=arcElap(),y=Math.min(1,x+.045)*10,L=A.ros[e.team],k=L.reduce((a,z)=>a+z.sec,0)/5;let t=0;for(let i=0;i<10&&i<y;i++)if(P[i].includes(e))t+=Math.min(1,y-i)/10;return t-(k>1?e.sec/k*x:0);}""")
r("const arcPlanned=e=>e.team===0&&ARC.rot&&ARC.rot[arcRotC()].includes(e);","const arcPlanned=e=>{const P=e.team?ARC.rotC:ARC.rot;return !!P&&P[arcRotC()].includes(e);};")
r("if(A.rot&&e.team===0)return e.p.ovr*.8+(arcPlanned(e)?30:0)-Math.max(0,.62-e.en)*95-(arcTrouble(e)?48:0)+(e.ht||0)*6+(on?4.5+(e.hl>0?16+e.hl*7:0):0);",
  "const own=clamp(arcOwe(e),-.2,.2),end9=(x>.9||A.per>=3)&&Math.abs(A.score[0]-A.score[1])<=16;if(A.rot&&e.team===0)return e.p.ovr*.8+(end9?own*110+(arcPlanned(e)?32:0):own*430+(arcPlanned(e)?7:0))-Math.max(0,.55-e.en)*70-(arcTrouble(e)?48:0)+(e.ht||0)*6+(on?4.5+(e.hl>0?10+e.hl*6:0):0);")
r("return e.p.ovr*.8+(e.tg-(x<.03?e.tg:Math.min(1,e.sec/el)))*36-Math.max(0,.62-e.en)*95-(arcTrouble(e)?28:0)+(e.ht||0)*7+(on?4.5:0);}",
  "if(A.rotC)return e.p.ovr*.8+own*430+(arcPlanned(e)?7:0)-Math.max(0,.55-e.en)*70-(arcTrouble(e)?36:0)+(e.ht||0)*7+(on?4.5+(e.hl>0?8:0):0);return e.p.ovr*.8+(e.tg-(x<.03?e.tg:Math.min(1,e.sec/el)))*36-Math.max(0,.62-e.en)*95-(arcTrouble(e)?28:0)+(e.ht||0)*7+(on?4.5:0);}")
# whistles are rare in a short game: a made basket can be a sub chance when somebody's overdue
r("function arcSubs(keep,free){const A=ARC;if(!A.ros||A.result||A.subN===1)return;const now=","function arcSubs(keep,free,mk){const A=ARC;if(!A.ros||A.result||A.subN===1)return;A.sbC=arcElap();const now=")
r("&&(x>.09||L.some(e=>arcTrouble(e))))for(let n=0;n<(free?4:3);n++)","&&(x>.075||L.some(e=>arcTrouble(e))))for(let n=0;n<(free?5:4);n++)")
r("if(g>3&&(!bst||g>bst[0]))bst=[g,a,b];}}if(!bst)break;","if(g>(mk&&!n?15:3)&&(!bst||g>bst[0]))bst=[g,a,b];}}if(!bst)break;")
r("arcMen();A.fo9=0;}}\n/* ---- graphics: the foul count","arcMen();A.fo9=0;}return did.length;}\n/* no whistle for a while in a short game */\nconst arcSubDry=()=>{const A=ARC;return A.mins<20&&A.per<3&&!(A.per===2&&A.clock<Math.min(45,A.mins*6))&&arcElap()-(A.sbC||0)>Math.max(.065,36/(A.mins*120));};\n/* ---- graphics: the foul count")
r("if(ARC.ros&&(ARC.fo9||!ARC.mk9))arcSubs();const soft=ARC.nx===team&&ARC.gl;","let cut9=0;if(ARC.ros){if(ARC.fo9||!ARC.mk9)arcSubs();else if(arcSubDry())cut9=arcSubs(null,0,1);}if(cut9)arcSfx(\"whistle\");const soft=!cut9&&ARC.nx===team&&ARC.gl;")
# the grid speaks this game's clock
r('function rotGrid(rows,P,o){const L=["20:00","16:00","12:00","8:00","4:00"];','function rotGrid(rows,P,o){const L=[5,4,3,2,1].map(i=>{const c=Math.round((o.mins||20)*12*i);return `${Math.floor(c/60)}:${String(c%60).padStart(2,"0")}`;});')
r('<th rowspan="2">Min</th>','<th rowspan="2">${o.mins?"Played":"Min"}</th>')
r('<td class="rt-m">${rotCnt(P,w.k)*4}</td>','<td class="rt-m">${o.mins?`${rotMS(w.sec||0)}<small> of ${rotMS(rotCnt(P,w.k)*o.mins*12)}</small>`:rotCnt(P,w.k)*4}</td>')
r("/* grid shared by the Rotations page","const rotMS=s=>`${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,\"0\")}`;\n/* grid shared by the Rotations page")
r("k:e,out:e.out,ic:heatSvg(e.hl,15)","k:e,sec:e.sec,out:e.out,ic:heatSvg(e.hl,15)")
r("`Each box is a tenth of the game. Pick a box, then another in the same column to trade them. Changes here are for this game only.`","`${A.mins<20?`This is your 40 minute plan cut down to fit a ${A.mins*2} minute game, so each box is ${rotMS(A.mins*12)}.`:\"Each box is four minutes.\"} Pick a box, then another in the same column to trade them. Changes here are for this game only.`")
r("${rotGrid(rows,A.rot,{sel:sp,now:k,","${rotGrid(rows,A.rot,{mins:A.mins,sel:sp,now:k,")
r("for games you play and games you sim.</p>","for games you play and games you sim.${arcMinsPref()<20?` Your games are set to ${arcMinsPref()} minute halves, so the plan shrinks to fit: a 30 minute man gets about ${Math.round(arcMinsPref()*1.5)} of the ${arcMinsPref()*2}.`:\"\"}</p>")
# ---------- full game stats ----------
r("T[k]=Z.reduce((a,z)=>a+z[k],0));\n  const F={reb:36,ast:12,stl:6,blk:3},","T[k]=Z.reduce((a,z)=>a+z[k],0));\n  const F={},")
r("K.forEach(k=>{let g=(f-1)*(.7*z[k]+.3*T[k]*sh);if(F[k]!==undefined)g=(f-1)*(.7*z[k]+.3*(w*T[k]+(1-w)*F[k]*n/68)*sh*(k===\"reb\"?clamp((X(e.p).reb-30)/40,.4,1.8):k===\"blk\"?clamp((X(e.p).blk-35)/30,.1,2.4):1));q[k]=","K.forEach(k=>{const g=STX[k]?0:(f-1)*(.7*z[k]+.3*T[k]*sh);q[k]=")
a=s.index("  const fg=Q.reduce((a,q)=>a+q.m2+q.m3,0);let as=");b=s.index("  O.sc[s]=O.e[s].reduce((a,z)=>a+z.pts,0);O.tov[s]=")
s=s[:a]+s[b:]
r("O.pp[s]=2*Math.round(S.pp[s]*O.sc[s]/Math.max(1,S.sc[s])/2);});\n return O;}","O.pp[s]=2*Math.round(S.pp[s]*O.sc[s]/Math.max(1,S.sc[s])/2);});\n stRest(S,O,f,w,n);return O;}")
r("function arcStretch(S){","""/* the rest of the box score. How many there are comes from the full game's misses and makes. Who gets them is part what he did in the game you played,
   part what a man with his ratings does in those minutes. A short game is a small sample, so eight boards in sixteen minutes doesn't turn into twenty-two */
const STX={reb:[r=>Math.pow(Math.max(6,r.reb-30),1.3),{G:.9,W:1,B:1.1},8],ast:[r=>Math.pow(Math.max(5,r.pas-32),1.4),{G:1.15,W:.95,B:.75},7],stl:[r=>Math.pow(Math.max(5,r.stl-30),1.3),{G:1,W:1,B:1},2],blk:[r=>Math.pow(Math.max(4,r.blk-35),1.7),{G:.8,W:1,B:1.1},3]};
function stHand(L,k,raw,more){const [fn,ps,top]=STX[k],m=ARC.mins*2,u=m/(m+30),o=raw.slice(),T=raw.reduce((a,b)=>a+b,0),x=L.map(e=>e.sec>1?e.sec*fn(X(e.p))*(ps[POSMAP[e.p.pos]||"W"]||1):0),W=x.reduce((a,b)=>a+b,0)||1;
 for(let j=0;j<more;j++){const v=x.map((z,i)=>z?((1-u)*z/W+(T?u*raw[i]/T:u*z/W))/(1+Math.max(0,o[i]+1-top)*.42):0);let t=v.reduce((a,b)=>a+b,0)*R(),i=0;for(;i<v.length-1&&(t-=v[i])>0;i++);while(!(v[i]>0)&&i>0)i--;o[i]++;}return o;}
function stRest(S,O,f,w,n){const A=ARC,sum=(E,s,g)=>E.e[s].reduce((a,z)=>a+g(z.bx),0),ms=b=>b.fga-b.fgm+.45*((b.fta||0)-(b.ftm||0)),mk=b=>b.fgm,rr=v=>Math.floor(v)+(R()<v%1?1:0);
 [0,1].forEach(s=>{const L=A.ros[s],a0=ms9=>[sum(S,ms9,ms),sum(O,ms9,ms)],[m0,m1]=a0(s),[d0,d1]=a0(1-s),R0=sum(S,s,b=>b.reb),A0=sum(S,s,b=>b.ast),fg0=sum(S,s,mk),fg1=sum(O,s,mk),ex=d0*.67+m0*.26,
  /* a good night on the glass carries over some */edge=Math.sqrt(clamp((R0+6)/(ex+6),.6,1.5)),jit=()=>.94+R()*.12;
  const more={reb:Math.max(0,((d1-d0)*.67+(m1-m0)*.26)*edge*jit()),ast:Math.max(0,(fg1-fg0)*clamp((A0+5)/(fg0+10),.36,.68)*jit()),stl:(f-1)*(w*.6*sum(S,s,b=>b.stl)+(1-w*.6)*6*n/68),blk:(f-1)*(w*.6*sum(S,s,b=>b.blk)+(1-w*.6)*3.3*n/68)};
  Object.keys(STX).forEach(k=>stHand(L,k,S.e[s].map(z=>z.bx[k]||0),rr(more[k])).forEach((v,i)=>O.e[s][i].bx[k]=v));});}
function arcStretch(S){""")
s=s.replace("</style>",".arc-dm-in.sb{width:min(850px,100%)}.rt-m small{color:#8fa0bd;font-weight:600;white-space:nowrap}.rt-m{white-space:nowrap}</style>",1)
# a short game with a pile of second shots shouldn't turn into a 95 shot night
r("  /* nobody shoots 90 percent for forty minutes */\n","""  {const a0=Z.reduce((a,z)=>a+z.m2+z.m3+z.x2+z.x3,0),k=n/(n+60),top=a0+(N-n)*(k*a0/n+(1-k)*.87);let c=Math.round(Q.reduce((a,q)=>a+q.m2+q.m3+q.x2+q.x3,0)-top),g=0;while(c-->0&&g++<200){const k3=R()<Q.reduce((a,q)=>a+q.x3,0)/Math.max(1,Q.reduce((a,q)=>a+q.x3+q.x2,0))?"x3":"x2";let i=pk(k3,i=>Q[i][k3]>Z[i][k3]),j=k3;if(i<0){j=k3==="x3"?"x2":"x3";i=pk(j,i=>Q[i][j]>Z[i][j]);}if(i<0)break;Q[i][j]--;}}
  /* nobody shoots 90 percent for forty minutes */\n""")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok fit40")
