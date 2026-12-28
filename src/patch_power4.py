# The rest of the Power 4 uniforms: a few more kinds of side art and a word down the leg. The designs themselves are in kits_major.txt
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("st first word over the number and second under it,","st first word over the number and second under it, lg a word down one leg,")
r("wc:C(o.wc)||num,","lg:o.lg||\"\",wc:C(o.wc)||num,")
r(" else if(sd===24){",""" else if(sd===25){/* spikes */const n=s0?8:9,Z=(q,v)=>{const L=[],R9=[];for(let i=0;i<=n;i++){const Y=i/n;L.push([.34-q,Y],[.20-q,Y+.55/n]);R9.push([.66+q,Y],[.80+q,Y+.55/n]);}P(L.concat(R9.reverse()),v);};Z(.09,B);Z(0,A);}
 else if(sd===26){/* wide at the top, twisting down to nothing */const w=Y=>s0?.27-.21*Y:.46-.19*Y,n=s0?6:8;for(let i=0;i<n;i++){const Y=i/n,d=1/n,a=w(Y),b=w(Math.min(1,Y+d*.8));P([[.5-a,Y+d*.34],[.5+a,Y-d*.06],[.5+b,Y+d*.52],[.5-b,Y+d*.92]],i%3===2?B:A);}}
 else if(sd===27){/* palm fronds */F(A);R(.08,.92,0,1);const n=s0?3:4;for(let i=0;i<n;i++){const Y=(i+.5)/n,g=i%2?1:-1;for(let j=0;j<7;j++){const a=(-1.25+j*.42),x9=.5-g*.30,L=.62,e=[x9+g*Math.cos(a)*L,Y+Math.sin(a)*L*w/h],m=[x9+g*Math.cos(a+.14)*L*.5,Y+Math.sin(a+.14)*L*.5*w/h],q=[x9+g*Math.cos(a-.14)*L*.5,Y+Math.sin(a-.14)*L*.5*w/h];P([[x9,Y],m,e,q],B);}}}
 else if(sd===28){/* sunset */const G=c.createLinearGradient(0,s0?y-h:y,0,s0?y+h:y+h*2);G.addColorStop(0,"#"+A);G.addColorStop(.35,"#"+A);G.addColorStop(.75,"#"+B);G.addColorStop(1,"#"+B);c.fillStyle=G;c.fillRect(x+w*.12,y,w*.76,h);}
 else if(sd===29){/* blocks */const n=s0?6:7;for(let i=0;i<n;i++){const Y=i/n,d=1/n;F(A);R(i%2?.46:.10,i%2?.90:.54,Y+d*.08,Y+d*.92);F(B);R(i%2?.10:.62,i%2?.38:.90,Y+d*.08,Y+d*.92);}}
 else if(sd===24){""")
r(".46,.50,.50,.44];",".46,.50,.50,.44,.44,.50,.50,.46,.46];")
r("function hpJerseys(A,W){","""/* the word down the leg */
function kLeg(c,K,x,y,px,an){if(!K.lg)return;c.save();c.translate(x,y);c.rotate(Math.PI/2+an);kText(c,K.lg,0,0,px*5,px,K.lg===K.lg.toUpperCase()?"b":"y",cdst(K.trim,K.sb)>.3?K.trim:K.num,null,0);c.restore();}
function hpJerseys(A,W){""")
r("kHem(c,K,0);kHem(c,K,1024);","kHem(c,K,0);kHem(c,K,1024);kLeg(c,K,kSX(-1.80),kSY(9.3),105,0);")
r("/* jersey */c.save();jy();","kLeg(c,K,X(-1.82),YS(9.5),U*.62,.15);/* jersey */c.save();jy();")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok power4")
