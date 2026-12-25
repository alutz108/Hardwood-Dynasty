import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
r('${["all",...STATES.slice().sort()].map(s=>`<option value="${s}" ${(UI.rState||"all")===s?"selected":""}>${s==="all"?"All states":s}</option>`).join("")}','${stOpts()}')
r('list=list.filter(r=>r.hs===UI.rState);','list=list.filter(r=>UI.rState==="intl"?!STNM[r.hs]:r.hs===UI.rState);')
r("const st=pick(STATES);p.home=","const st=wstate();p.home=")
k=s.index("function pickCity(st){")
s=s[:k]+r'''/* more of Delaware, and one from the Bay */
"DE/Wilmington:Howard HS of Technology,Mount Pleasant HS,Concord HS,Brandywine HS,Wilmington Friends School,Tatnall School,John Dickinson HS,Thomas McKean HS,St. Mark's HS,Delcastle Technical HS,Conrad Schools of Science,The Charter School of Wilmington;DE/Claymont:Archmere Academy;DE/Newark:Glasgow HS,Hodgson Vo-Tech HS,Newark Charter School;DE/Bear:Caravel Academy;DE/New Castle:William Penn HS;DE/Middletown:Middletown HS,Appoquinimink HS,St. Andrew's School;DE/Smyrna:Smyrna HS;DE/Dover:Polytech HS;DE/Milford:Milford HS;DE/Lewes:Cape Henlopen HS;DE/Georgetown:Sussex Central HS,Sussex Technical HS;DE/Seaford:Seaford HS;DE/Laurel:Laurel HS;DE/Bridgeville:Woodbridge HS;CA/Richmond:Salesian College Preparatory,Richmond HS".split(";").forEach(s=>{const [key,v]=s.split(":"),[st,city]=key.split("/");if(!CITY[st].includes(city))CITY[st].push(city);const L=REALHS[key]||(REALHS[key]=[]);v.split(",").map(n=>n.replace(/ HS$/," High School").replace(/ HS of /," High School of ")).forEach(n=>{if(!L.includes(n))L.push(n);});});
/* every state, spelled out, with how many are in this class */
const STNM={AL:"Alabama",AK:"Alaska",AZ:"Arizona",AR:"Arkansas",CA:"California",CO:"Colorado",CT:"Connecticut",DE:"Delaware",DC:"Washington DC",FL:"Florida",GA:"Georgia",HI:"Hawaii",ID:"Idaho",IL:"Illinois",IN:"Indiana",IA:"Iowa",KS:"Kansas",KY:"Kentucky",LA:"Louisiana",ME:"Maine",MD:"Maryland",MA:"Massachusetts",MI:"Michigan",MN:"Minnesota",MS:"Mississippi",MO:"Missouri",MT:"Montana",NE:"Nebraska",NV:"Nevada",NH:"New Hampshire",NJ:"New Jersey",NM:"New Mexico",NY:"New York",NC:"North Carolina",ND:"North Dakota",OH:"Ohio",OK:"Oklahoma",OR:"Oregon",PA:"Pennsylvania",RI:"Rhode Island",SC:"South Carolina",SD:"South Dakota",TN:"Tennessee",TX:"Texas",UT:"Utah",VT:"Vermont",VA:"Virginia",WA:"Washington",WV:"West Virginia",WI:"Wisconsin",WY:"Wyoming"};
function stOpts(){const c={};(S.recruits||[]).forEach(r=>{const k=STNM[r.hs]?r.hs:"intl";c[k]=(c[k]||0)+1;});const cur=UI.rState||"all",o=(v,t)=>`<option value="${v}" ${cur===v?"selected":""}>${t}</option>`;return o("all","All states")+Object.keys(STNM).sort((a,b)=>STNM[a].localeCompare(STNM[b])).map(k=>o(k,`${STNM[k]} (${c[k]||0})`)).join("")+o("intl",`International (${c.intl||0})`);}
'''+s[k:]
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok states")
