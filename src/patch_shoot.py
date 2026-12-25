import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
r("*(.72+.38*qual)*arcHX(","*shK(q,kind,qual,cn9,fty,lob)*arcHX(")
k=s.index("function arcShoot(q,qual,lob,fin){")
s=s[:k]+r'''/* ============ how forgiving your own shooting is ============
   The computer's shots are left alone. On yours, the release and the hand in your face decide it. */
const SHL={easy:{n:"Easy",d:"Shots fall, even with bad timing"},real:{n:"College",d:"Good timing and open looks matter"},hard:{n:"Tough",d:"Rushed or covered shots rarely fall"}};
function shLvl(){if(!UI.shL){const v=lsGet("hdShoot");UI.shL=SHL[v]?v:"real";}return UI.shL;}
const SHC=[[0,.16],[.25,.34],[.5,.58],[.7,.78],[.86,.93],[1,1.0]];
function shK(q,kind,qual,con,fty,lob){const old=.72+.38*qual,L=shLvl();if(q.team!==0||L==="easy")return old;const H=L==="hard";if(kind==="dunk"||lob)return old*(H?.95:.98);const u=clamp((4.2-con)/4.2,0,1);if(fty)return old*(H?.80:.88)*(1-u*(H?.16:.08));let i=1;while(i<SHC.length-1&&SHC[i][0]<qual)i++;const [a,A9]=SHC[i-1],[b,B9]=SHC[i];let k=A9+(B9-A9)*clamp((qual-a)/(b-a),0,1);if(H)k=k*k*.94;return k*(1-u*(H?.28:.17));}
'''+s[k:]
r('if(pg==="set")return [spd,','if(pg==="set")return [spd,{t:"Shooting",v:SHL[shLvl()].n,s:SHL[shLvl()].d,lr:d=>{const K=Object.keys(SHL),i=K.indexOf(shLvl());UI.shL=K[(i+(d<0?-1:1)+3)%3];lsSet("hdShoot",UI.shL);}},')
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok shoot")
