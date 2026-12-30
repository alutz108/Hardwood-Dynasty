/* ============ help defense: who leaves his man on a drive, and who stays put ============
   One number per team, 0 to 1. Low: everybody hugs a shooter and the man on the ball is on his own.
   Middle: one man comes over. High: the whole defense drops into the lane and the kick-out is there. */
const HLP={auto:["Auto","Your coaching style decides, and it changes with how well they're shooting."],coll:["Collapse","Everybody drops into the lane on a drive. It's hard to score inside, but the kick-out will be open."],norm:["One helper","The closest man steps up and the rest split the difference."],home:["Stay home","Nobody leaves a shooter. Whoever is guarding the ball has to stop him, with only your big behind him."]};
const HLV={coll:.93,norm:.50,home:.07};
/* the coach: what he teaches, and what he'll live with */
function hlBase(T1){const z=styleOf(T1),g=agOf(T1);return ({"Pack line":.88,"2-3 zone":.72,"Man-to-man":.52,"Switch everything":.36,"Full-court press":.44}[z.def]||.5)+({"Grind it out":.12,"Post-centric":.08,"Pace and space":-.06,"Run and gun":-.03}[z.off]||0)+(g-3)*.03+(T1.coach&&(!S||T1.id!==S.user)?(ctH(T1.coach,"help")-.5)*.26:0);}
/* how scary the other four are from out there: 0 nobody can shoot, 1 everybody can */
const hlGun=v=>clamp((v-61)/23,0,1);
function hlThreat(L){const a=L.map(hlGun).sort((x,y)=>y-x).slice(0,4);return a.reduce((s,v)=>s+v,0)/Math.max(1,a.length);}
/* a pack-line coach bends a little. everybody else bends a lot */
function hlMix(T1,th){const pk=styleOf(T1).def==="Pack line";return clamp(hlBase(T1)+(.50-th)*(pk?.45:.66),.03,.97);}
function hlWant(t){const A=ARC,v=A.d[t].help;if(arcNo3(t))return .05;if(v&&HLV[v]!==undefined)return HLV[v];let k=hlMix(t?A.o:A.u,hlThreat(A.P.filter(q=>q.team!==t).map(q=>q.r.thr)));
 /* what has hurt them lately */const L=(A.lg&&A.lg[1-t]||[]).slice(-10),n=z=>L.filter(s=>s.k===z&&s.m).length;k-=Math.max(0,n("t")-2)*.13;k+=Math.max(0,n("p")-4)*.08;if(A.d[t].set==="pack")k=Math.max(k,.62);if(A.d[t].set==="deny")k=Math.min(k,.34);return clamp(k,.03,.97);}
const hlLv=k=>k<.34?0:k<.66?1:2;
/* set once a trip, so they don't change their minds in the middle of one */
function hlK(t){const A=ARC,M=A.hl||(A.hl=[null,null]);let m=M[t];const key=(A.poN||0)+"|"+(A.d[t].help||"")+A.d[t].set+(arcNo3(t)?"n":"");if(!m||m.key!==key){const k=hlWant(t),was=m&&m.k;/* a coach moves in steps, not all at once */const auto=!A.d[t].help||A.d[t].help==="auto";m=M[t]={key,k:was===undefined||was===null||!auto||arcNo3(t)?k:was+clamp(k-was,-.16,.16),lv:0,said:m?m.said:undefined,n:(m&&m.n||0)+1,sn:m&&m.sn||-9};m.lv=hlLv(m.k);}return m.k;}
/* where he stands before anything happens: glued, or a step into the lane */
const hlGap=t=>(hlK(t)-.5)*.27;
const hlShade=t=>.30+hlK(t)*1.4;
/* this man is told not to leave */
function hlStay(z){const A=ARC,m=A.P[z.man];return !!m&&hlLv(hlK(z.team))===0&&m.r.thr>=62&&Math.hypot(m.x-rimOf(m.team),m.y-25)>17;}
/* everybody who isn't on the ball gets a spot: the low man drops to the block, the men up top dig down at the ball */
function hlPinch(t,h,skip,mul){const A=ARC,k=hlK(t),rim=rimOf(h.team),d0=dirOf(h.team),me=A.P[A.ctrl];if(k<.36)return 0;const p=clamp((k-.34)/.5,0,1);let n=0;const L=Math.hypot(rim-h.x,25-h.y);
 const best=A.P.filter(q=>q.team===h.team&&q!==h).sort((a,b)=>b.r.thr-a.r.thr)[0];
 A.P.forEach(z=>{if(z.team!==t||skip.includes(z)||z===me&&t===0||z.hd9||z.stuck>0||z.lag>.35)return;const m=A.P[z.man];if(!m||m===h)return;const u=(rim-m.x)*d0,md=Math.hypot(m.x-rim,m.y-25),s=hlGun(m.r.thr);if(md<9)return;
  const sd=m.y>=25?1:-1,low=u<15;let tx=low?rim-d0*5.2:rim-d0*Math.min(13.5,Math.max(8.5,L*.75)),ty=low?25+sd*4.2:25+sd*3.4+(h.y-25)*.25;
  /* the best shooter's man cheats, he doesn't leave */
  let w=(.24+.62*p)*(1-s*(m===best?.42:.26)*(1-p*.35))*(mul||1);let x=m.x+(tx-m.x)*w,y=m.y+(ty-m.y)*w;const e=Math.hypot(x-h.x,y-h.y);if(e<3.6){const j=e||1;x=h.x+(x-h.x)/j*3.6;y=h.y+(y-h.y)/j*3.6;}
  z.hd9=[x,y,1.06+.10*p,"c"];n++;});return n;}
/* the ball leaves the lane: a man who was all the way in needs a beat to turn around and find his shooter */
function hlOut(t,to){const A=ARC;A.P.forEach(z=>{if(z.team!==t||z===A.P[A.ctrl]&&t===0)return;const j=z.hlJ;if(!j||(A.clk9||0)-j>.25)return;z.hlR=clamp(.09+hlK(t)*.25-(z.r.pdf*.6+z.r.spd*.4-60)*.004,.05,.32);});}
/* flat-footed for a moment */
function hlFlat(q,dt){if(!(q.hlR>0))return false;q.hlR-=dt;arcSteer(q,q.vx*.2,q.vy*.2);return true;}
/* tell him what he's looking at, once, and again when it changes */
function hlSay(){const A=ARC;if(A.off!==0||!A.crossed||A.state!=="live"||A.brk>0||arcIsZone(A.d[1].set))return;hlK(1);const m=A.hl[1];if(m.said===m.lv||m.n-m.sn<4)return;const was=m.said;if(was===undefined&&m.lv===1){m.said=1;return;}m.said=m.lv;m.sn=m.n;const n=A.o.name;arcSay(m.lv===2?(was===undefined?`${n} drops everybody into the lane on drives. Drive and kick!`:`${n} is packing the lane now. Drive and kick!`):m.lv===0?(was===undefined?`${n} is staying home on your shooters. Take it to the rim!`:`${n} won't leave your shooters now. Take it to the rim!`):was===2?`${n} stops packing the lane. Your shooters are being watched.`:`${n} is starting to help on drives again.`);}
/* for the scouting page, before anybody is on the floor */
function hlScout(o,u){const thr=(u.roster||[]).filter(p=>!p.rs&&!(p.inj>0)).sort((a,b)=>b.ovr-a.ovr).slice(0,7).map(p=>X(p).thr),lv=hlLv(hlMix(o,hlThreat(thr)));if(styleOf(o).def==="2-3 zone")return "";return ["On drives they stay home on your shooters, so take it to the rim.","On drives they send one helper and stay close to your best shooters.","On drives they collapse into the lane, so look for the kick-out."][lv];}
