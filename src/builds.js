/* ============ builds: every player gets a frame, a weight and a wingspan that fit who he is ============ */
/* b: body mass index, w: wingspan over height in inches, then shape: sh shoulders, be belly, lg legs, th thighs, ar arms */
const BLD={
 tank:{n:"Stocky guard",b:27.7,w:2,sh:1.07,be:1.03,lg:-.035,th:1.07,ar:1.08,d:"Low to the ground and hard to move."},
 bug:{n:"Small quick guard",b:22.7,w:2,sh:.97,be:.97,lg:0,th:.98,ar:.95,d:"Slight and shifty."},
 und2:{n:"Undersized shooting guard",b:24.6,w:3,sh:1.01,be:1,lg:-.01,th:1.02,ar:1.02,d:"A scorer in a point guard's body."},
 long1:{n:"Long athletic guard",b:22.5,w:7,sh:1.02,be:.93,lg:.03,th:.98,ar:.97,d:"All arms and legs. Bothers shots and passing lanes."},
 bigg:{n:"Big strong guard",b:26,w:4,sh:1.06,be:.99,lg:0,th:1.03,ar:1.06,d:"Can bully smaller guards."},
 comb:{n:"Balanced guard",b:24.2,w:3,sh:1.01,be:.98,lg:0,th:1,ar:1,d:"Good size for the spot."},
 lank:{n:"Long, lanky wing",b:21.7,w:8,sh:1.01,be:.91,lg:.036,th:.95,ar:.92,d:"Thin frame, huge reach."},
 strw:{n:"Strong wing",b:26,w:4,sh:1.07,be:.98,lg:0,th:1.04,ar:1.08,d:"Broad shoulders. Plays through contact."},
 wing:{n:"Athletic wing",b:23.7,w:5,sh:1.04,be:.94,lg:.015,th:1,ar:1.01,d:"Built to run and jump."},
 thick:{n:"Thick center",b:28.4,w:4,sh:1.06,be:1.16,lg:-.02,th:1.08,ar:1.05,d:"Takes up the whole paint."},
 skin:{n:"Long, skinny big",b:21.5,w:8,sh:.99,be:.90,lg:.036,th:.93,ar:.90,d:"Reaches everything, gets pushed around."},
 mob:{n:"Athletic big",b:24.6,w:6,sh:1.06,be:.95,lg:.018,th:1.01,ar:1.03,d:"Runs the floor and plays above the rim."},
 undb:{n:"Undersized power big",b:28,w:6,sh:1.09,be:1.05,lg:-.03,th:1.08,ar:1.1,d:"Short for the job, strong enough for it."},
 strb:{n:"Stretch big",b:24.2,w:4,sh:1.02,be:1,lg:.005,th:1,ar:.98,d:"Tall shooter's frame."}};
const BLA={"Floor general":"tank bug","Scoring guard":"und2 comb","Combo guard":"comb bigg","Shooting specialist":"und2 comb","Defensive pest":"bug long1","Jet":"bug long1","Microwave scorer":"und2","Pick-and-roll maestro":"tank comb","Two-way wing":"strw wing","Slashing wing":"wing long1","Point forward":"strw lank","Movement shooter":"lank wing","Athletic freak":"wing lank","Glue guy":"strw","Three-level scorer":"wing strw","Wing stopper":"lank","Rim runner":"mob skin","Post technician":"thick","Stretch five":"strb skin","Defensive anchor":"thick skin","Playmaking big":"strb thick","Bruiser":"thick undb","Energy big":"mob undb","Face-up four":"strb mob"};
function bldOf(p){if(p.bt&&BLD[p.bt])return p.bt;const x=X(p),ht=p.ht||78,a=XK.reduce((s,k)=>s+x[k],0)/12,v=k=>x[k]-a,rn=n=>(((p.id||1)*2654435761+n*40503>>>0)%1000)/1000,pos=POSMAP[p.pos]||p.pos,g=pos==="G"&&ht<=77||ht<=74?"G":ht>=81||pos==="B"?"B":"W",str=(v("fin")+v("idf")+v("reb"))/3,ath=(v("spd")+v("dnk"))/2,sh=(v("thr")+v("mid"))/2;
 const C=g==="G"?{tank:(74.5-ht)*3+str*.7-v("spd")*.35+12,bug:ht>74?-99:(74-ht)*3+v("spd")*.5+v("drb")*.2-str*.4-8,und2:ht>74?-99:(74-ht)*2+sh*.8+2,long1:(ht-74.5)*5+ath*.6+(v("pdf")+v("stl")+v("blk"))*.12,bigg:(ht-75)*3+str*.6+8,comb:ht<73?-9:7}:g==="W"?{lank:(v("pdf")+v("stl")+v("blk"))*.2+(ht-78)*2-str*.6+3,strw:str*.9-(ht-78)+1,wing:ath*.6+2}:{thick:ht<81?-6:str*.7-ath*.7+(ht-82)*1.2-3,skin:(v("blk")*.5+v("thr")*.25)-v("reb")*.35-v("fin")*.2+(ht-82)*2+8,mob:ath*.7+3,undb:ht>80?-99:str*.7+7,strb:sh*.8+9};
 const A=(BLA[archOf(p)]||"").split(" ");let best="comb",bs=-1e9,i=0;for(const k in C){const s=C[k]+(A[0]===k?8:A[1]===k?5:0)+rn(++i)*13;if(s>bs){bs=s;best=k;}}return p.bt=best;}
function bodyOf(p){const k=bldOf(p),B=BLD[k],ht=p.ht||78,rn=n=>(((p.id||1)*1597334677+n*3812015801>>>0)%1000)/1000-.5,b=B.b+rn(1)*1.5+((p.yr||2)-2.5)*.28;return {k,B,ht,bmi:b,wt:Math.round(b*ht*ht/703),ws:ht+B.w+Math.round(rn(2)*3)};}
function bodyTxt(p){const b=bodyOf(p);return `${fmtHt(b.ht)}, ${b.wt} lbs, ${fmtHt(b.ws)} wingspan`;}
/* the frame, turned into bones. The base body is 20.8 dm tall with a 21.2 dm reach */
function hpShape(b){const D=HP,NB=D.NB,M=D.M.bones,ht=b.ht,B=b.B,cs=clamp(Math.pow(Math.sqrt(b.wt/(208*Math.pow(ht/78,3))),1.55),.78,1.27),hd=clamp(Math.pow(78/ht,.72),.92,1.08),lL=1+B.lg+(ht-78)*.0022,sw=clamp(cs*.45+.55,.9,1.12)*B.sh*(1-(ht-78)*.004),aL=clamp((b.ws/ht*10.4-2.32*sw)/8.05,.92,1.16),tL=(20.8-.85-10.6*lL-2.81*hd)/6.54,ft=clamp(1+(ht-78)*.004+(cs-1)*.2,.94,1.06),cl=.5+.5*cs,wa=cs*(.65+.35*B.be),fr=Math.max(0,B.be-1);
 const S=new Float32Array(NB*9),dg=(i,x,y,z)=>{S[i*9]=x;S[i*9+4]=y;S[i*9+8]=z;},ax=(i,c,L,W)=>{const u=g3V.nrm(D.off[c]);for(let r=0;r<3;r++)for(let q=0;q<3;q++)S[i*9+r*3+q]=(r===q?W:0)+(L-W)*u[r]*u[q];};
 M.forEach((m,i)=>{const n=m.n,L=n.startsWith("Left")||n[0]==="L"&&n!=="LowerBack",Sd=L?"Left":"Right";
  if(n==="Hips"||/HipJoint/.test(n))dg(i,.35+.65*wa,tL,wa*(1+fr*.5));else if(n==="LowerBack")dg(i,wa,tL,wa*(1+fr*1.1));else if(n==="Spine")dg(i,(wa+cs*B.sh)/2,tL,cs*(1+fr*.9));else if(n==="Spine1")dg(i,cs*.6+sw*.4,tL,cs*(1+fr*.3));
  else if(/Shoulder/.test(n))dg(i,sw,.5+.5*cs,.35+.65*cs);else if(n==="Neck"||n==="Neck1")dg(i,.5*hd+.5*cs,hd,.5*hd+.5*cs);else if(n==="Head")dg(i,hd,hd,hd);
  else if(/ForeArm$/.test(n))ax(i,D.BI[Sd+"Hand"],aL,(.3+.7*cs)*(.5+.5*B.ar));else if(/Arm$/.test(n))ax(i,D.BI[Sd+"ForeArm"],aL,cs*B.ar);else if(/Hand|Finger|Thumb/.test(n)){const h=clamp(.5+.5*aL+(ht-78)*.003,.95,1.1);dg(i,h,h,h);}
  else if(/UpLeg$/.test(n))ax(i,D.BI[Sd+"Leg"],lL,cs*B.th);else if(/Leg$/.test(n))ax(i,D.BI[Sd+"Foot"],lL,(.25+.75*cs)*(.5+.5*B.th));else dg(i,ft,ft,ft);});
 const off=D.off.map((o,i)=>{const p=D.par[i];if(p<0)return o;const k=p*9;return [S[k]*o[0]+S[k+1]*o[1]+S[k+2]*o[2],S[k+3]*o[0]+S[k+4]*o[1]+S[k+5]*o[2],S[k+6]*o[0]+S[k+7]*o[1]+S[k+8]*o[2]];});
 return {S,off,aL,lL,ft,cs};}
/* what a body does for you: reach and strength, small next to skill */
function arcBd(q){if(q.bod9)return q.bod9;const b=bodyOf(q.p);return q.bod9={wt:b.wt,ws:b.ws,rc:b.ws-b.ht-4,m:b.bmi-24.3};}
