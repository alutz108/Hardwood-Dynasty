/* ============ where each league's mark goes on a home floor ============
 From the leagues' own brand guides, the schools' own floor announcements, and drawings of about 340 real floors.
 key  = both lanes, just under the foul line, reads the right way up for the shooter
 kcam = both lanes, reads the right way up for the TV camera
 arc  = beside the lane, between it and the three-point line, for the TV camera
 wing = on the open wood between the three-point line and midcourt, by each sideline, on opposite halves
 side = the same but tight to midcourt, facing the nearer seats
 ftc  = the free throw circle, above the line
 A mark in the lane always fits between the foul line and the dashed half circle. Leagues not listed are key.
 The last row was moved out of the paint at the user's request: leagues whose rules or whose own schools already allow it. */
const LGSP={"American":"arc","Big West":"kcam","Mountain West":"kcam","West Coast":"arc","Pac-12":"arc","America East":"wing","Big Sky":"wing","Patriot League":"side",
 "Ivy League":"side","MEAC":"side","Ohio Valley":"side","SoCon":"side","SWAC":"side"};
/* schools that don't follow the rest of their league: [league, spot, b = top left and bottom right instead of bottom left and top right, u = the top one faces the far seats] */
const LGSX={"Binghamton":["America East","arc","b"],"UMBC":["America East","key"],"Maine":["America East","wing","b"],"New Hampshire":["America East","wing","b"],
 "Eastern Washington":["Big Sky","key"],"Portland State":["Big Sky","arc"],"Northern Arizona":["Big Sky","wing","b"],"Idaho State":["Big Sky","wing","u"],
 "San Diego":["West Coast","arc","b"],"Pepperdine":["West Coast","key"],"Air Force":["Mountain West","wing"],"Memphis":["American","arc","b"],"Kent State":["MAC","arc"],
 "Brown":["Ivy League","wing","b"],"Cornell":["Ivy League","wing","bu"],"Dartmouth":["Ivy League","wing","u"],"Yale":["Ivy League","arc","b"],
 "Coppin State":["MEAC","wing","b"],"Howard":["MEAC","wing"],"Morgan State":["MEAC","wing","u"],"North Carolina Central":["MEAC","wing"],
 "Eastern Illinois":["Ohio Valley","wing"],"Morehead State":["Ohio Valley","wing","b"],"Tennessee State":["Ohio Valley","arc"],
 "Arkansas-Pine Bluff":["SWAC","wing","u"],"Grambling State":["SWAC","wing","u"],"Alabama State":["SWAC","wing","u"],"Florida A&M":["SWAC","wing","u"],"Jackson State":["SWAC","wing","bu"],
 "Cal Poly":["Big West","wing"],"Long Beach State":["Big West","arc","b"],"Furman":["SoCon","wing","bu"],"North Florida":["ASUN","arc"],"Stetson":["ASUN","arc"],"Colgate":["Patriot League","side","b"],"Loyola Maryland":["Patriot League","side","b"]};
const LGSN={key:"both lanes, facing the shooter",kcam:"both lanes, facing the cameras",arc:"beside each lane, inside the arc",wing:"by the sidelines, past the arc",side:"by the sidelines, near half court",ftc:"in the free throw circles",none:"not on this floor"};
/* how big a mark is in its spot, in feet: [about how big overall, widest, deepest] */
const LGSZ={key:[4.1,6.5,4.1],kcam:[4.1,4.8,4.1],arc:[5,7.6,5.4],wing:[5.3,8.4,5.2],side:[5,7.3,4.6],ftc:[4.4,7.2,3.8]};
function lgSpot(t,cb){if(cb&&cb!=="lane"&&cb!=="auto")return cb;const x=LGSX[t.name];return x&&x[0]===t.conf?x[1]:LGSP[t.conf]||"key";}
/* shrink a lane mark until its corners clear the dashed half circle (6 feet out from the foul line), then sit it in the middle of the room it has: [how much of its size is left, gap under the foul line] */
function lgHalf(u,v){const g=.8,r=5.5,A=v*v+u*u/4,B=2*g*v,z=Math.min(1,(-B+Math.sqrt(B*B-4*A*(g*g-r*r)))/(2*A));return [z,(g+Math.sqrt(r*r-u*u*z*z/4)-v*z)/2];}
/* every mark on this floor: where its middle is, which way it turns, how big it is */
function lgPlaces(t,Z){const two=/ /.test(t.conf||"")&&String(t.conf).length>6,O=[],n=lgCf(t.conf),m=LG.ct&&lgHas(n),x0=LGSX[t.name],sp=lgSpot(t,Z.cb);if(!t.conf||Z.cb==="none"||!LGSZ[sp])return O;
 const fl=x0&&x0[0]===t.conf&&x0[1]===sp&&x0[2]||"",b=/b/.test(fl)&&!(Z.cn&&(sp==="wing"||sp==="side")),up=sp==="side"||/u/.test(fl),z=LGSZ[sp],ln=sp==="key"||sp==="kcam",q=m?lgSize(m,...z):(()=>{const r=two?.9:.6,W=Math.min(z[1],z[0]*1.22/Math.sqrt(r),z[2]*(ln?1:.94)/r);return [W,W*r];})(),v=sp==="key",F=ln?lgHalf(v?q[0]:q[1],v?q[1]:q[0]):[1,0];q[0]*=F[0];q[1]*=F[0];
 [0,1].forEach(s=>{const turn=s?Math.PI/2:-Math.PI/2,top=s!==(b?1:0);let x,y=25,a=0;if(ln){x=19-F[1]-(v?q[1]:q[0])/2;if(v)a=turn;}else if(sp==="ftc"){x=19.5+q[1]/2;a=turn;}else{x=sp==="arc"?11.3:sp==="wing"?32.4:36.6;y=sp==="arc"?11.2:sp==="wing"?6.9:4.9;if(top&&Z.wm&&sp!=="arc")y=12.4;if(!top)y=50-y;else if(up)a=Math.PI;}
  O.push({sp,s,ln,x:s?94-x:x,y,a,w:q[0],h:q[1],n:m?n:null});});return O;}
function lgFloor(c,Z,t,k,px,py,o){lgPlaces(t,Z).forEach(p=>{const on=p.ln?o.on:p.sp==="ftc"&&Z.fc?flC(t,Z.fc):o.wp;c.save();c.translate(px(p.x),py(p.y));c.rotate(p.a);if(p.n)lgPut2(c,{name:p.n},0,0,p.w*k,p.h*k,on||null);else ctBadge(c,t.conf,0,0,p.w*k,p.ln?o.ink:on&&lum(on)<.40?"ffffff":o.dkc,p.ln&&Z.lp?o.pl:null);c.restore();});}
