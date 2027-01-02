/* ============ where each league's mark goes on a home floor ============
 From the leagues' own brand guides and the schools' own floor announcements.
 key  = both lanes, just under the foul line, reads the right way up for the shooter
 kcam = both lanes, reads the right way up for the TV camera
 arc  = beside the lane, between it and the three-point line, for the TV camera
 side = by each sideline between midcourt and the three-point line, on opposite halves, facing the nearer seats
 ftc  = the free throw circle, above the line
 [spot, widest in feet, deepest in feet, gap under the foul line in feet] */
const LGSP={"ACC":["key",10.6,4.6,1.5],"SEC":["key",8.4,4.6,1.6],"Big Ten":["key",9,4.4,1.5],"Big 12":["key",8,4.8,2],"Big East":["key",9.2,4.3,1.5],"Atlantic 10":["key",8.8,4.6,1.5],"American":["arc",9,5.5],"Missouri Valley":["key",8.1,4.1,2],"Sun Belt":["key",8,4.8,2],"Metro":["key",8,4.8,1.5],"Big South":["key",10.2,4,1.5],"Horizon":["key",8.4,4.6,1.6],"Big West":["kcam",8.5,6,.5],"SoCon":["key",8.6,4.4,1.5],"CAA":["key",10.6,4.6,1.5],"Summit League":["key",7.4,4.2,1.5],"NEC":["key",8,4.8,1.7],"Mountain West":["key",8.4,4.8,1.6],"West Coast":["key",8.4,4.6,1.6],"ASUN":["key",8.4,4.6,1.6],"Patriot League":["side",7.3,4.6]};
/* schools that don't follow the rest of their league */
const LGSX={"Binghamton":["America East","arc"],"Buffalo":["MAC","key+arc"]};
const LGSN={key:"both lanes, facing the shooter",kcam:"both lanes, facing the cameras",arc:"beside each lane, inside the arc",side:"by the sidelines, near half court",ftc:"in the free throw circles","key+arc":"both lanes and beside them",none:"not on this floor"};
function lgSpot(t,cb){if(cb&&cb!=="lane"&&cb!=="auto")return cb;const x=LGSX[t.name];return x&&x[0]===t.conf?x[1]:(LGSP[t.conf]||["key"])[0];}
/* every mark on this floor: where its middle is, which way it turns, how big it is */
function lgPlaces(t,Z){const R=LGSP[t.conf]||["key",8.4,4.6,1.6],own=R[0],two=/ /.test(t.conf||"")&&String(t.conf).length>6,O=[],n=lgCf(t.conf),m=LG.ct&&lgHas(n);if(!t.conf||Z.cb==="none")return O;
 lgSpot(t,Z.cb).split("+").forEach(sp=>{if(!LGSN[sp]||sp==="none")return;const same=sp===own,w=same?R[1]:sp==="side"?7.3:sp==="ftc"?7.4:sp==="arc"?9:8.4,h=same?R[2]:sp==="arc"?5.5:sp==="ftc"?4:4.6,gp=sp==="kcam"?.5:same&&R[3]||1.6,ln=sp==="key"||sp==="kcam";
  const q=m?lgFit(m,w,h):(()=>{const r=two?.74:.52,W=Math.min(w,h*(ln?1:.94)/r);return [W,W*r];})();
  [0,1].forEach(s=>{const turn=s?Math.PI/2:-Math.PI/2;let x,y=25,a=0;if(sp==="key"){x=19-gp-q[1]/2;a=turn;}else if(sp==="kcam")x=19-gp-q[0]/2;else if(sp==="ftc"){x=19.5+q[1]/2;a=turn;}else if(sp==="arc"){x=11.3;y=s?11.2:38.8;}else{x=36.6;y=s?4.9:45.1;a=s?Math.PI:0;if(s&&Z.wm)y=12;}
   O.push({sp,s,ln,x:s?94-x:x,y,a,w:q[0],h:q[1],n:m?n:null});});});return O;}
function lgFloor(c,Z,t,k,px,py,o){lgPlaces(t,Z).forEach(p=>{const on=p.ln?o.on:p.sp==="ftc"&&Z.fc?flC(t,Z.fc):o.wp;c.save();c.translate(px(p.x),py(p.y));c.rotate(p.a);if(p.n)lgPut2(c,{name:p.n},0,0,p.w*k,p.h*k,on||null);else ctBadge(c,t.conf,0,0,p.w*k,p.ln?o.ink:on&&lum(on)<.40?"ffffff":o.dkc,p.ln&&Z.lp?o.pl:null);c.restore();});}
/* the dashed half circle in the lane stops where a mark sits on it */
function lgGap(c,Z,t,k,px,py,s){const L=lgPlaces(t,Z).filter(p=>p.ln&&p.s===s);c.beginPath();c.rect(px(s?75:0),py(19),19*k,12*k);L.forEach(p=>{const v=p.sp==="key",w=(v?p.h:p.w)+.7,h=(v?p.w:p.h)+.7;c.rect(px(p.x-w/2),py(p.y-h/2),w*k,h*k);});c.clip("evenodd");}
