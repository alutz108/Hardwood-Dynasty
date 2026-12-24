/* ============ tempo: a half court game, not a track meet ============ */
const GSPD={s:["Slower",.90],n:["Normal",1],f:["Faster",1.13]};
function arcGsp(){if(!UI.gsp){const v=lsGet("hdGsp");UI.gsp=GSPD[v]?v:"n";}return UI.gsp;}
function arcGspSet(v){UI.gsp=v;lsSet("hdGsp",v);}
/* everyone's legs. Sprinting is something you choose, not the way the game always moves */
const arcTempo=q=>(q.team===ARC.off?.755:.805)*GSPD[arcGsp()][1];
/* away from the ball men walk and jog to their spots, and only cut hard when it's a real cut */
function arcRelax(q){const A=ARC;if(!A.cls||A.prOn||A.brk>0||A.fb)return 1;if(!A.crossed)return .80;return q.cut?1:.80;}
/* most rebounds are not a fast break. Running teams still run */
function arcNoBreak(t,k){const A=ARC;if(!A.cls||k==="steal"||t===0&&(UI.orun||"auto")!=="auto"||arcLate(t)<0)return false;return R()>arcRunR(t)*.78;}
