# Team ratings on the same scale as player ratings, not graded on a curve. Empty spots count against you
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
a=s.index("function tmRaw(t){");b=s.index("const tmBox=(v,z)=>")
s=s[:a]+"""/* the average rating of the men who play, by minutes, with a little extra for the best three. Minutes nobody is there to play go to a walk-on.
   Same scale as the players, so a team can never be rated above its best man */
const TMW=50;
function tmRaw(t){const d=playable(t),m=minutesFor(t,d);let w=0,o=0,a=0,b=0;d.forEach((p,i)=>{const k=m[i]||0;if(!(k>0))return;const x=X(p);w+=k;o+=p.ovr*k;a+=((x.thr+x.mid)*.28+x.fin*.22+x.pas*.12+x.drb*.10)*k;b+=(x.pdf*.34+x.idf*.30+x.reb*.16+x.blk*.10+x.stl*.10)*k;});const e=Math.max(0,200-w),W=w+e,L=d.map(p=>p.ovr).sort((x,y)=>y-x),q=[0,1,2].reduce((s,i)=>s+(L[i]===undefined?TMW:L[i]),0)/3;return [(o+TMW*e)/W*.75+q*.25,(a+TMW*e)/W,(b+TMW*e)/W];}
function tmAll(){const k=S.year+"|"+S.phase+"|"+S.day+"|"+S.step+(S.phase==="season"?"":"|"+S.teams.reduce((a,t)=>a+t.roster.length,0));if(TMO&&TMO.s===S&&TMO.T===S.teams&&TMO.k===k)return TMO;const R=S.teams.map(tmRaw),N=[0,1,2].map(j=>{const m=R.reduce((a,x)=>a+x[j],0)/R.length;return [m,Math.sqrt(R.reduce((a,x)=>a+(x[j]-m)**2,0)/R.length)||1];}),
 /* offense and defense: where a team leans, up or down from its overall */sc=x=>{const z=x.map((v,j)=>(v-N[j][0])/N[j][1]);return [x[0],x[0]+clamp((z[1]-z[0])*N[0][1],-9,9),x[0]+clamp((z[2]-z[0])*N[0][1],-9,9)].map(v=>clamp(Math.round(v),25,99));},M=S.teams.map((t,i)=>({id:t.id,raw:R[i][0],v:sc(R[i])}));M.slice().sort((a,b)=>b.raw-a.raw).forEach((x,i)=>x.rk=i+1);TMO={s:S,T:S.teams,k,N,sc,M};return TMO;}
function teamOvr(t){const Q=tmAll();if(t.id===S.user){const x=tmRaw(t),v=Q.sc(x);return {o:v[0],a:v[1],d:v[2],rk:1+Q.M.filter(m=>m.id!==t.id&&m.raw>x[0]).length};}const m=Q.M[S.teams.indexOf(t)]||Q.M.find(m=>m.id===t.id);return m?{o:m.v[0],a:m.v[1],d:m.v[2],rk:m.rk}:{o:65,a:65,d:65,rk:0};}
"""+s[b:]
r('v>=90?"#0f8a4b":v>=82?"#2b7a3f":v>=74?"#2a5f9e":v>=66?"#a86a12":"#9a3030"','v>=80?"#0f8a4b":v>=74?"#2b7a3f":v>=67?"#2a5f9e":v>=59?"#a86a12":"#9a3030"')
r("Built from every roster. Players count by how much they play, so injuries and lineup changes move it.</p>","Same scale as player ratings: the average of the guys who play, by minutes, with a little extra for the best three. Injuries and lineup changes move it.${S.phase===\"season\"?\"\":\" <b>It's the offseason, so rosters aren't full yet and numbers run low.</b>\"}</p>")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok trate")
