s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]); s=s.replace(a,b)
r("function stuOpen(kind){kind=",open("desk.js").read()+"function stuOpen(kind){kind=")
i=s.rindex("</style>",0,s.index("const STU3="));s=s[:i]+open("desk.css").read()+s[i:]
# the rundown gets the desk when the studio is ready
r('const ho=A.vn.t?(A.home?0:1):0;A.show={m:kind,rc:1,half:1,post,K,B,i:-1','const D9=!!A.dbR&&dbCan();if(D9)try{const L=dbPlan(B,kind,full);B.length=0;B.push(...L);}catch(e){console.warn("desk",e);}const ho=A.vn.t?(A.home?0:1):0;A.show={m:kind,rc:1,half:1,post,K,B,i:-1')
r('rcStop();if(!b)return;if(b.k==="hl")rcPlay(b.c);','if(b&&b.k==="hl"&&b.cont&&A.gl.rp&&A.gl.rp.hl&&A.gl.rec===b.c.F){dbBeat(b);A.gl.fade=0;A.gl.wp9=0;return;}rcStop();if(!b)return;if(b.k==="desk"||b.k==="roll"||A.db)dbBeat(b);if(A.show.b!==b)return;if(b.k==="desk")return;if(b.k==="hl"||b.k==="roll")rcPlay(b.c);')
r('function showSay(b){const A=ARC,S0=A.show;S0.sp=0;','function showSay(b){const A=ARC,S0=A.show;S0.sp=0;if(b.k==="roll"||b.k==="hl"&&b.cont)return;if(b.k==="desk"){dbSay(b);return;}')
r('A.show=null;if(S0.rc){rcStop();rcBack();}','A.show=null;if(S0.rc){dbClose();rcStop();rcBack();}')
r('A.show.m==="nope"','',0)
r('function arcClose(){if(!ARC)return;','function arcClose(){if(!ARC)return;dbClose();')
# draw the desk in place of the arena
r('A.gl.pn=now;g3Draw(','A.gl.pn=now;dbWarm();if(dbOn()&&A.show.b.k==="desk"){arcSndMix(.1,true);dbDraw(A.paused?0:dt,A.gl.raw);}else g3Draw(')
r('?dt:0);arcClkEl();}','?dt:0);if(dbOn()&&A.show&&A.show.b.k==="roll")dbDraw(A.paused?0:dt,A.gl.raw);dbPre();arcClkEl();}')
r('function dbClose(){','/* set up behind the final score, before the first cut */\nfunction dbPre(){const A=ARC,s=A&&A.show;if(!s||!s.rc||A.db||s.i!==0||s.t<1.7||!s.B.some(b=>b.k==="desk"))return;if(!dbOpen()){A.dbR=0;s.B=s.B.filter(b=>b.k!=="desk"&&b.k!=="roll").map(b=>b.cont?{...b,cont:0,d:clipD(b.c)}:b);}}\nfunction dbClose(){')
# the first clip flows out of the wall, so no wipe on it
r('(W1-h-40)*.42);c.restore();wipe(s);}','(W1-h-40)*.42);c.restore();if(!b.cont)wipe(s);}')
r('full:["Full","The whole show every game, about 45 seconds."]','full:["Full","The whole show every game. The studio crew breaks it all down at the half and after."]')
r('short:["Short","Matchup and starters, about 15 seconds."]','short:["Short","Matchup and starters, then a quick visit to the studio at the half and after."]')
r("arcSettle();return rcStart('post');" if s.count("arcSettle();return rcStart('post');") else 'arcSettle();return rcStart("post");','arcSettle();/* the story has to match the final score when a short game is stretched */if(A.mins<20&&arcFullOn()&&A.flow&&!A.flow9){const f=A.score,p=A.fg9.a.sc;A.flow9=1;A.flow=A.flow.map(z=>({...z,a:Math.round(z.a*f[0]/Math.max(1,p[0])),b:Math.round(z.b*f[1]/Math.max(1,p[1]))}));}return rcStart("post");')
import re
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok desk")
