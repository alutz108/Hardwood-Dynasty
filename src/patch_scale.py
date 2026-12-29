# v135: ratings read like a video game: 90s stars, 80s good, 70s average, 60s bad, 50s terrible
import re
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r('/* ----- 20-80 scouting scale ----- */\n','''/* ----- what a rating looks like on screen. Games are still played on the numbers underneath ----- */
const RMP=[[20,30],[35,50],[45,55],[50,58],[58,65],[65,71],[72,77],[76,82],[80,87],[84,91],[88,95],[92,98],[96,99],[100,99]];
function rmap(v){v=clamp(+v||0,20,100);for(let i=1;i<RMP.length;i++)if(v<=RMP[i][0]){const [a,b]=RMP[i-1],[c,d]=RMP[i];return b+(v-a)/(c-a)*(d-b);}return 99;}
const rSc=()=>!!S&&S.scl==="sc";
/* a team is its rotation, so it sits a little under its stars */
const tmv=v=>sc(v-3);
''')
r('function sc(v){if(S&&S.scale==="100")return v;return clamp(Math.round(((v-40)/58*60+20)/5)*5,20,80);}','function sc(v){return rSc()?clamp(Math.round(((v-40)/58*60+20)/5)*5,20,80):Math.round(rmap(v));}')
r('function rcl(v){const s=S&&S.scale==="100"?clamp(Math.round(((v-40)/58*60+20)/5)*5,20,80):sc(v);return s>=70?"r5":s>=60?"r4":s>=50?"r3":s>=40?"r2":"r1";}','function rcl(v){const s=Math.round(rmap(v));return s>=90?"r5":s>=80?"r4":s>=70?"r3":s>=60?"r2":"r1";}')
r('function potV(p){return S&&S.scale==="100"?grade(p):rv(p.pot);}','function potV(p){return rv(p.pot);}')
r('${S.scale==="100"?grade(p):sc(p.pot)}','${sc(p.pot)}',2)
r("· Pot ${grade(p)} ·","· Pot ${sc(p.pot)} ·")
r("Team strength ${STR[u.id]?STR[u.id].toFixed(1):strength(u).toFixed(1)}.","Team overall ${teamOvr(u).o}.")
r('${[["2080","20-80 scouting scale"],["100","1-100"]].map(([k,l])=>`<button class="${(S.scale||"2080")===k?"on":""}" data-act="foset" data-k="scale" data-v="${k}">${l}</button>`).join("")}</div>','${[["vg","Game (50-99)"],["sc","Scouting (20-80)"]].map(([k,l])=>`<button class="${(S.scl||"vg")===k?"on":""}" data-act="foset" data-k="scl" data-v="${k}">${l}</button>`).join("")}</div><p class="sm muted" style="margin:6px 0 0">Game: 90s are stars, 80s good, 70s average, 60s bad, 50s terrible.</p>')
i=s.index('On the 20-80 scale, 50 is an average');j=s.index('70</span></p>`',i)+len('70</span></p>`')
s=s[:i]+'''${rSc()?"On the scouting scale, 50 is an average Division I starter, 60 is all-conference level and 70+ is an All-American.":"All-conference players in the big leagues are high 80s and 90s. A solid Big Ten team is in the 70s."} Colors: <span class="rv r1">${rSc()?30:55}</span> <span class="rv r2">${rSc()?40:65}</span> <span class="rv r3">${rSc()?50:75}</span> <span class="rv r4">${rSc()?60:85}</span> <span class="rv r5">${rSc()?70:95}</span></p>`'''+s[j:]
# teams
r(".map(v=>clamp(Math.round(v),25,99));},M=S.teams.map",".map(tmv);},M=S.teams.map")
r('function tmAll(){const k=S.year+"|"','function tmAll(){const k=(S.scl||"")+S.year+"|"')
r('background:${v>=80?"#0f8a4b":v>=74?"#2b7a3f":v>=67?"#2a5f9e":v>=59?"#a86a12":"#9a3030"}','background:${(z=>z>=87?"#0f8a4b":z>=80?"#2b7a3f":z>=73?"#2a5f9e":z>=65?"#a86a12":"#9a3030")(rSc()?v+22:v)}')
r("Same scale as player ratings: the average of the guys who play, by minutes, with a little extra for the best three.","Same scale as player ratings: the average of the guys who play, by minutes, leaning toward the best three.")
r('.map(([n,v])=>[n,Math.round(v)]),top:d.slice(0,3)}','.map(([n,v])=>[n,sc(v)]),top:d.slice(0,3)}')
s,n=re.subn(r"\$\{Math\.round\(A\.(thr|spd|fin|pas|drb|pdf)\)\}",r"${sc(A.\1)}",s);assert n>=14,n
# every place that printed the raw number
s,n=re.subn(r"\$\{(p|q|e\.p)\.ovr\}",r"${sc(\1.ovr)}",s);assert n==11,n
r('line:pre?p.ovr+" OVR"','line:pre?sc(p.ovr)+" OVR"')
r("if(l>=3)return String(r.ovr);","if(l>=3)return String(sc(r.ovr));")
r("return `${c-w}-${c+w}`;}","return `${sc(c-w)}-${sc(c+w)}`;}")
r("perimeter D ${X(p).pdf}</option>","perimeter D ${sc(X(p).pdf)}</option>")
r("rating ${co.r}${co.yrs","rating ${sc(co.r)}${co.yrs");r("rating ${c.r}</span>","rating ${sc(c.r)}</span>")
# the better he already is, the harder the next step. Keeps the 90s special year after year
r("*WEMULT[p.we-1]*arcMult(p)+gauss()*1.1;","*WEMULT[p.we-1]*arcMult(p)*clamp(1-(p.ovr-74)*.065,.3,1)+gauss()*1.1;")
open(P,"w").write(s);print("scale ok",n)
