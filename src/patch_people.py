# v142: the stands get real clothes and builds, feet planted on the floor, clean white uniforms, a closer camera
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("function lkCrowd(g,A){",open("/home/claude/fo/people.js").read()+"function lkCrowd(g,A){")
# ---- who wears what
r("for(let i=0;i<CPN;i++){const o9=LL[i],SU=o9.k===1,r=10+i%30,u=o9.u;hpPar(h,r,","const CO9=pwCol(A);for(let i=0;i<CPN;i++){const o9=LL[i],SU=o9.k===1,r=10+i%30,u=o9.u,F9=o9.k!==4&&o9.k!==5?pwFan(o9,i,r,CO9):null;hpPar(h,r,F9?F9.par:")
r("H=kd===4?5.5:5.55+u*.75,q={i:r}","H=kd===4?5.5:F9?F9.bod.ht/12:5.55+u*.75,q={i:r}")
r('mode:st?"loco":"sit",set:"free",look:null,ik,cut:true}','mode:st?"loco":"sit",set:"free",look:null,ik,bod:F9?F9.bod:undefined,cut:true}')
r("for(let i=0;i<N;i++){const o9=LL[PK[i]],r=10+i,u=o9.u;hpPar(h,r,","const CO9=pwCol(A);for(let i=0;i<N;i++){const o9=LL[PK[i]],r=10+i,u=o9.u,F9=o9.k!==4&&o9.k!==5?pwFan(o9,PK[i],r,CO9):null;hpPar(h,r,F9?F9.par:")
r('const H9=5.55+u*.7,q={i:r}','const H9=F9?F9.bod.ht/12:5.55+u*.7,q={i:r}')
r('mode:"loco",set:"free",look:null,ik,cut:true};hpAnimate(q,.02,o);if(c)q.hp.ov={c,f:(i*11)%40','mode:"loco",set:"free",look:null,ik,bod:F9?F9.bod:undefined,cut:true};hpAnimate(q,.02,o);if(c)q.hp.ov={c,f:(i*11)%40')
# ---- the clothes themselves (the coaches' wardrobe, with more on the rack)
r("else if(ot<2.5){/* quarter-zip */","""else if(ot>2.1&&ot<2.5){/* hoodie */if(y<11.80)k=B*.80*(.94+.06*step(.5,fract(R.x*9.+R.z*9.)));if(y>17.35)k*=.82;if(fz>.5){float pk=ax-.62-(13.35-y)*.34;if(y<13.35&&y>11.95){k*=1.-.42*sst(.05,.0,abs(pk))*step(12.0,y);if(pk<0.)k*=1.-.35*sst(.05,.0,abs(y-13.32));}if(abs(ax-.17-(17.4-y)*.05)<.030&&y>16.05&&y<17.4)k=vec3(.88);k=mix(k,Q,.92*pw9(R.x,y));}k*=1.-.22*sst(.03,.0,abs(y-16.95-.12*ax))*step(.9,ax);}
   else if(ot>4.5){/* the jersey, over a plain tee */k=B;float sd=1.62-.30*sst(15.,17.4,y);if(ax>sd||y>17.42-.95*sst(1.05,.0,ax)*fz)k=W;else if(ax>sd-.13||y>17.24-.95*sst(1.05,.0,ax)*fz)k=Q;if(fz>.5){float e=length(vec2((ax-.42)*1.5,(y-14.7)*.72)),e2=length(vec2((ax-.42)*1.5,(y-14.7)*.72)*1.75);if(y<15.9&&y>13.5&&ax<.95&&max(abs(ax-.42)*1.95,abs(y-14.7)*.70)<.82&&max(abs(ax-.42)*4.2,abs(y-14.7)*1.05)>.72)k=Q;}else if(max(abs(ax-.48)*1.7,abs(y-14.6)*.62)<.88&&max(abs(ax-.48)*3.6,abs(y-14.6)*.90)>.72)k=Q;}
   else if(ot>3.5){/* a tee with the school across the front */if(y>17.62)k=B*.80;if(fz>.5)k=mix(k,Q,.92*pw9(R.x,y));else k=mix(k,Q,.8*step(ax,.9)*step(abs(y-16.4),.20)*step(.30,fract(R.x*3.1)));}
   else if(ot<2.5){/* quarter-zip */""")
# sleeves: short on a tee and a jersey, long on a hoodie. The jersey shows the tee's sleeve
r("else{k=ax>3.28?B*.80:B;if(ax>3.42)w=0.;}}","else{k=ot>4.5?(ax>3.30?W*.86:W):ax>3.28?B*.80:B;if(ax>3.42)w=0.;}}")
r("vec3 cloth(int pt,vec3 R,float w,out vec3 nr){","""/* a word across the chest, too far away to read: an arch of letters and a line under it */
float pw9(float x,float y){float ax=abs(x),a=y+.16*x*x*1.0,l=step(abs(a-15.78),.27)*step(ax,1.02),q=fract(x*3.9+.5),st=max(step(q,.30),step(.72,fract(a*3.6+x*1.7))*step(q,.82))*step(q,.82);return max(l*st,step(abs(y-15.02),.055)*step(ax,.62)*step(.25,fract(x*5.)));}
vec3 cloth(int pt,vec3 R,float w,out vec3 nr){""")
i=s.index("function lkCrowd(g,A){")
s=s[:i]+"function pwCol(A){const v=A.vn,t=v.t||A.u,a=g3Hex(t.c1),b=g3Hex(t.c2);return [a,b];}\n"+s[i:]
r("function g3Draw(dt){const A=ARC,",open("/home/claude/fo/people2.js").read()+"function g3Draw(dt){const A=ARC,")
# the shirt tail stays at the belt when he sits
r("float e=aU.x*20.;p-=n*.085","if(ot>1.5)p.y=max(p.y,11.85);float e=aU.x*20.;p-=n*.085")
# ---- shade under the shoes
r("dqv:qvao(" if s.count("dqv:qvao(") else "dqv=qvao(g.dq,true)","dqv:qvao(" if s.count("dqv:qvao(") else "mkq9=qvao;g.dqv=qvao(g.dq,true)")
r("gl.bindVertexArray(g.dqv.vao);qp(3);gl.drawArrays(gl.TRIANGLES,0,nr);","qp(3);if(!(A.show&&A.show.nt))ctShade(g);qp(3);gl.bindVertexArray(g.dqv.vao);gl.drawArrays(gl.TRIANGLES,0,nr);")
r("else if(uK==4){float r=length(vU*2.-1.);","else if(uK==7){float r=length(vU*2.-1.);o=vec4(.10,.055,.03,vC.a*pow(max(0.,1.-r*r),1.6));}\nelse if(uK==4){float r=length(vU*2.-1.);")
# ---- white cloth has light shadows, not dirty ones
r("if(pt==0&&fl>.5&&R.y<12.&&R.y>.5&&(fl<1.5||fl>2.5))ao=1.;","if(pt==0&&fl>.5&&R.y<12.&&R.y>.5&&(fl<1.5||fl>2.5))ao=1.;if(nc)ao=mix(ao,1.,.55*sst(.50,.88,dot(c,vec3(.33))));")
# ---- zoom
r("g.nr=F9&&F9.nr&&e===F9.e?F9.nr:1.5;","fv=zmCam(g,e,c,fv,as,dt);g.nr=F9&&F9.nr&&e===F9.e?F9.nr:1.5;")
r('off:!G,lr:d=>{A.gl.cam=(A.gl.cam+d+7)%8;arcCam();A.pmC=performance.now()+1500;}},spd=','off:!G,lr:d=>{A.gl.cam=(A.gl.cam+d+7)%8;arcCam();A.pmC=performance.now()+1500;}},zmr={t:"Zoom",v:ZMK[zmGet()][0],s:"Closer makes the players bigger",off:!G,lr:d=>{UI.zm9=cyc(["n","c","x"],zmGet(),d);lsSet("hdZm",UI.zm9);A.pmC=performance.now()+1500;}},spd=')
r('go:()=>arcPMPage("coach")},cam,spd,','go:()=>arcPMPage("coach")},cam,zmr,spd,')
r("{coach:3,set:6,keys:7,quit:8}","{coach:3,set:7,keys:8,quit:9}")
# ---- the bench
r("ovk:up?(i%3?'clap':'cheer'):g.clT>0&&g.clTm===s&&i%5!==2?'clap':null,","ovk:up?(i%3?'clap':'cheer'):g.clT>0&&g.clTm===s&&i%5!==2?'clap':null,...(!up&&!(g.clT>0&&g.clTm===s)&&!as9&&g.hp&&g.hq?bnSit(s,i):null),")
# a tee and a jersey stop at the bottom of the neck
r("else if(pt==0&&y>18.10)w=0.;","else if(pt==0&&y>(ot>3.5?17.70-.12*fz:18.10))w=0.;")
s=s.replace("if(y>17.62)k=B*.80;if(fz>.5)k=mix(k,Q,.92*pw9(R.x,y));","if(y>17.46-.12*fz)k=B*.80;if(fz>.5)k=mix(k,Q,.92*pw9(R.x,y));")
# folds: a jersey bunched at the belt has soft folds, not dents in metal
r("vec2 e=t.rg*2.-1.;float nz=","vec2 e=(t.rg*2.-1.)*(pt==2?mix(.92,.46,w):mix(1.,.72,w));float nz=")
# chairs you can recognize: a flat padded seat, a back and legs
r("g3Add(g,[x-.7,1.2+yb,-7.2],.35,[x+.7,1.2+yb,-7.2],.35,K.sh,120);","bnChair(g,x,yb,K);")
r("function bnSit(s,i){","""function bnChair(g,x,yb,K){if(!hpSeen(g,x,-7.3))return;const c=K.sh,d=[.13,.135,.15],lt=lum3(c)>.72?c.map(v=>v*.82):c;for(const z of[-6.80,-7.16,-7.52])g3Add(g,[x-.72,1.33+yb,z],.20,[x+.72,1.33+yb,z],.20,lt,30);for(const y of[2.40,2.74])g3Add(g,[x-.70,y+yb,-8.02-(y-2.3)*.12],.18,[x+.70,y+yb,-8.02-(y-2.3)*.12],.18,lt,30);for(const e of[-.80,.80]){g3Add(g,[x+e,0+yb,-6.55],.045,[x+e,2.95+yb,-8.10],.045,d,140);g3Add(g,[x+e,0+yb,-8.0],.045,[x+e,1.3+yb,-6.6],.045,d,140);}}
function lum3(c){return c[0]*.3+c[1]*.6+c[2]*.1;}
function bnSit(s,i){""")
# hair and brows were throwing blocky shadows across the face
r("up=n.y*.5+.5,cth=pt==2||pt==3?1.:0.;\nfloat SH=uMode==0?shd(vW,n,1.):1.;","up=n.y*.5+.5,cth=pt==2||pt==3?1.:0.;\nfloat SH=uMode==0?shd(vW,n,1.):1.;if((pt==0||pt==1||pt==6||pt==7)&&R.y>18.3)SH=mix(SH,1.,.62);")
# seen from the floor, a fan's shirt is smooth
r("if(uHQ>.5)bm=(pt==3||pt==0&&y<12.)?fo*.22:(fo*.8+f2*.30)*.34;","if(uHQ>.5)bm=((pt==3||pt==0&&y<12.)?fo*.22:(fo*.8+f2*.30)*.34)*(1.-.8*kc.w);if(kc.w>.5)c=mix(c,k,.0)/max(.5,mix(1.,(pt==0&&y<12.||pt==3&&y<11.)?.92+.10*fo:.88+.14*fo+.08*f2,.7));")
r("g.ex*.10,.98,1.20)*.80","g.ex*.10,.98,1.20)*.93")
# ---- between plays
r("function hpEvents(g,A,dt){",open("/home/claude/fo/people3.js").read()+"function hpEvents(g,A,dt){")
r('q.rc9=u<.16?"hips":u<.34&&g.clT>0&&g.clTm===q.team?"clap":null;','q.rc9=null;')
r("else want=Math.atan2(tgt.y-q.ry,tgt.x-q.rx);if(q.dk&&q.dk.ty","else want=ddWant(q,Math.atan2(tgt.y-q.ry,tgt.x-q.rx));if(q.dk&&q.dk.ty")
r("frTick(q,o,dt,H,shooting,has);","frTick(q,o,dt,H,shooting,has);if(o.mode==='loco')ddLife(q,o,dt,H,sp);")
open(P,"w").write(s);print("people ok")
