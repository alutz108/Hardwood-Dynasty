# Who dunks: height counts, and so does room. Nearly everybody can throw one down with the floor to himself. It still takes real hops with a man in front
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function rrLeg(q){","""const dkJ=(k,ht)=>k+((ht||76)-76)*3.2;
/* the less there is in his way, the less it takes */
function rrFree(q){if(q.z>0||q.post)return false;const d=Math.hypot(rimOf(q.team)-q.x,25-q.y);if(d>19||rrTo(q,d)<7.5||dkPath(q,d))return false;const c=arcContest(q);return dkJ(q.r.dnk,q.p.ht)>=(c>3.2?45:c>2?54:62)+(q.team?2:0)-(q.team===0&&ARC.keys.Shift?3:0);}
/* the same thing in words, for his page */
function dkSay(p){const h=htOf(p),k=X(p).dnk,j=dkJ(k,h);return j>=62&&(k>=73||h>=76&&k>=62||h>=79&&k>=56)?"Dunks in traffic":j>=54?"Dunks on the move":j>=45?"Dunks in the open floor":"Layups only";}
function rrLeg(q){if(rrFree(q))return true;""")
# the computer takes the free ones as well
r("return R()<clamp((k-48)/36,.3,.95);}","return R()<Math.max(clamp((k-48)/36,.3,.95),rrFree(q)&&con>3.2?clamp(.45+(dkJ(k,q.p.ht)-46)/36,.45,.95):0);}")
# a real leaper can go up from a standstill a step further out
r("return d<(big?4.8:3.8)&&(big||q.i>=1&&k>=70)&&n<2","return d<(big?4.8:me&&dkJ(k,q.p.ht)>=74?4.6:3.8)&&(big||q.i>=1&&k>=70||me&&dkJ(k,q.p.ht)>=74)&&n<2")
r("||d<(me.i>=3?4.6:3.6)||A.keys.Shift&&to>11&&me.r.dnk>=62&&d<","||d<(me.i>=3||dkJ(me.r.dnk,me.p.ht)>=74?4.6:3.6)||A.keys.Shift&&to>11&&(me.r.dnk>=62||rrLeg(me))&&d<")
r("d<8.5&&to>5||rrLeg(me)&&dkPath(me,d)<2&&(","d<8.5&&to>5||d<10.8&&to>9&&rrGo(me,d)&&dkPath(me,d)<2||rrLeg(me)&&dkPath(me,d)<2&&(")
# all alone on turbo and you hit it early: he takes one more dribble and goes up
r("arcShoot(me,.76+R()*.2,false,true);return;}}A.fn9=0;A.aDown=1;","arcShoot(me,.76+R()*.2,false,true);return;}if(A.gl&&!me.post&&!A.md9&&A.keys.Shift&&to>11&&d<20&&d>4&&rrGo(me,d)&&arcAhead(me)&&!dkPath(me,d)){me.finQ=1.35;A.aDown=0;return;}}A.fn9=0;A.aDown=1;")
r("function chTick(dt){const A=ARC,h=A.ball.h;","function chTick(dt){const A=ARC,h=A.ball.h;if(h&&h.finQ>0){h.finQ-=dt;const d=Math.hypot(rimOf(h.team)-h.x,25-h.y),to=rrTo(h,d);if(h!==A.P[A.ctrl]||h.team||h.z>0||to<0||A.state!==\"live\")h.finQ=0;else if(d<(rrLeg(h)?11:8.3)){h.finQ=0;arcShoot(h,.80+R()*.18,false,true);return true;}}")
r("if(A.state==='dead')return;chTick(dt);","if(A.state==='dead')return;if(chTick(dt))return;")
r("flex-wrap:wrap\">${roleTags(p)}</div>${skCard(p)}","flex-wrap:wrap\">${roleTags(p)}<span class=\"tag\">${dkSay(p)}</span></div>${skCard(p)}")
open("index_fo.html","w").write(s)
print("ok whodunk")
