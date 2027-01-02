/* ============ the rest of the closet: alternates for everybody ============
 x and y are alternates. Real ones where a school's own announcement or a uniform writer described it, the school's second color or a plain black or gray one everywhere else */
const KX=__KX__;
for(const n in KX)if(KX[n].r)(KTX[n]=KTX[n]||{}).r=KX[n].r;
const kReal=c=>{const [,s,v]=kHsv(c);return s>.22&&v>.28&&lxn(c)<.9;};
/* the color of a plain alternate: the second school color if it's a real one, or else black or gray */
function kAlt(t){const c1=t.c1,c2=t.c2,sd="A:1 B:w tr:1",dark=lxn(c1)<.66;
 if(!dark)return lxn(c2)<.5?"b:1 nc:2 ol:w wd:N A:2 B:w tr:2":"nm:Gray b:A7ADB0 nc:k ol:w wd:N A:1 B:w tr:k";
 if(kReal(c2)&&cdst(c1,c2)>.28){const lt=yl(c2)-yl(c1)>.18;return `b:2 nc:${lt?"1":"w"} ol:${lt?"w":"1"} wd:N ${sd}`;}
 if(lxn(c2)<.08&&cdst(c1,c2)>.25)return `b:k nc:${yl(c1)>.24?"1":"w"} ol:${yl(c1)>.24?"w":"1"} wd:N ${sd}`;
 if(lxn(c2)<.9&&lxn(c2)>.1&&kHsv(c2)[1]<=.22)return `nm:Gray b:2 nc:1 ol:w wd:N ${sd}`;
 return hstr(t.name+"alt")%5<3?`b:k nc:${yl(c1)>.24?"1":"w"} ol:${yl(c1)>.24?"w":"1"} wd:N ${sd}`:`nm:Gray b:A7ADB0 nc:1 ol:w wd:N ${sd}`;}
/* the piece of the description for one uniform */
function kSeg(t,w,D){const X=KX[t.name],q=X&&X[w];if(w==="x"||w==="y")return q?(q==="auto"?kAlt(t):q):w==="x"?(D[4]||"").trim()?D[4]:kAlt(t):"";return q||D[{h:1,a:2,c:3}[w]]||"";}
/* once in a while the other team's building gets the alternates too */
function kCpuAlt(g,o){if(!g||g.n)return null;const h=hstr(o.name+"|"+g.id+"|"+(S?S.year:0));return h%5===0?(kHas(o,"y")&&h%10===0?"y":"x"):null;}
