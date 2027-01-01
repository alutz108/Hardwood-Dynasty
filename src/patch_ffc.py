import os
F=os.environ.get("HF","/home/claude/fo/index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
J=open("/home/claude/fo/ffcourt.js").read()
r('/* turn an event into a floor description */',J+'/* turn an event into a floor description */')
# the Final Four floor comes from the year the city had it
i=s.index('else if(o.ty==="ff"){const F=XFF[o.fk||o.k]||XFF.find;c=[F.b,F.c];');j=s.index('else if(o.ty==="ni"){lb="NIT";')
s=s[:i]+'else if(o.ty==="ff"){const K9=XFF[o.fk||o.k]?o.fk||o.k:"find",F=XFF[K9],R9=ffLook(K9);c=[CWOOD[R9.b]||FLW[R9.b]!==undefined?F.b:R9.b,R9.c];lb="FINAL FOUR";Z={...B,ffr:R9,b:R9.b,l:R9.l,t:"",bp:"none",cb:"none",art:"none",mk:"city",L:"",R:"",sl:"",sr:"",fs:"",a:"medium",w:"light",ed:"1"};}\n '+s[j:]
r('X0=ed?-13:-17,X1=ed?107:111,Y0=ed?-8.8:-11,Y1=ed?58.8:61;','X0=Z.ffr?-14:ed?-13:-17,X1=Z.ffr?108:ed?107:111,Y0=Z.ffr?-4.4:ed?-8.8:-11,Y1=ed?58.8:61;')
r(' /* border lettering */\n',' if(Z.ffr){ffCourt(c,Z,t,k,px,py);return cv;}\n /* border lettering */\n')
# a raised floor as long as the real ones, with the people at the ends moved back off it
r('const cut=v.raised?[-7.5,101.5,-4.4,55.6]:','const cut=v.raised?[-14,108,-4.4,58.8]:')
r('bx=Math.min(11.8,xe-2.6);','bx=v.raised?18.2:Math.min(11.8,xe-2.6);')
r('const z=56.4+R0()*2.4;','const z=(v.raised?60.1:56.4)+R0()*(v.raised?1.7:2.4);')
r('v.ev.b1,v.ev.x9])])','v.ev.b1,v.ev.x9]),v.ev&&v.ev.ty==="ff"?ffYr(v.ev.fk||v.ev.k):0])')
# Jimmy V Classic: a doubleheader at the Garden in early December. This season's games are the real ones, after that it invites four good teams
r('const EVV={','const EVV={"Jimmy V Classic":{v:"msg",c:["17181c","c8202f"],w:"natural",a:"none",m:"star",l:["JIMMY V","CLASSIC"]},')
r('const XFE={','const XFE={"Jimmy V Classic":"w:light a:medium l:k b:k t:2.6/w.3 bf:o art:none bp:slash L:JIMMY_V_CLASSIC R:JIMMY_V_CLASSIC",')
r('book(c.d,a,b,{n:c.n,ev});}));','book(c.d,a,b,{n:c.n,ev});}));\n jvPairs(id,busy,pairs).forEach(([a,b])=>{if(a>=0&&b>=0&&!busy[8].has(a)&&!busy[8].has(b))book(8,a,b,{n:1,ev:"Jimmy V Classic"});});')
r('function buildSchedule(){','function jvPairs(id,busy,pairs){if(S.year===2026)return [["Duke","Georgia"],["Houston","Alabama"]].map(p=>p.map(id));const L=keySort(S.teams,t=>t.pr+R()*26).filter(t=>!busy[8].has(t.id)).slice(0,18),o=[];while(o.length<2&&L.length>1){const a=L.shift(),i=L.findIndex(b=>b.conf!==a.conf&&!pairs.has(Math.min(a.id,b.id)+"-"+Math.max(a.id,b.id)));if(i<0)continue;o.push([a.id,L.splice(i,1)[0].id]);}return o;}\nfunction buildSchedule(){')
r('const LGER=[','const LGER=[[/ jimmy v(alvano)? | jimmyv | jim valvano /,"Jimmy V Classic"],')
r('(/Champions|CBS/.test(v)?4:8)','(/Champions|CBS|Jimmy/.test(v)?4:8)')
open(F,"w").write(s);print("ffc ok",len(s))
