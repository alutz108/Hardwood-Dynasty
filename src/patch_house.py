import os,re
F=os.environ.get("HF","/home/claude/fo/index_fo.html");s=open(F).read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
J=open("/home/claude/fo/house.js").read()
# new code goes right after the student section names
i=s.index("const STUN=");e=s.index("\n",i);s=s[:e+1]+J+s[e+1:]
# the old board and the old banner list go
i=s.index("function g3Jumbo(g){if(siJumbo(g))return;{const A=ARC");e=s.index("\n",i);s=s[:i]+s[e+1:]
i=s.index("function arBanners(v){const t=v.t;if(!t)return {n:[],f:[],c:[],L:[]};");e=s.index("\n",i);s=s[:i]+s[e+1:]
# starting lineups on the new sheet
r('k="si"+b.k+b.n+b.t+fl;if(g.jk===k)return true;g.jk=k;const cv=g.jcv||(g.jcv=Object.assign(document.createElement("canvas"),{width:512,height:256})),c=cv.getContext("2d",{willReadFrequently:true})','k="si"+b.k+b.n+b.t+fl;if(g.jk===k)return true;g.jk=k;const cv=jbSheet(g),c=cv.getContext("2d",{willReadFrequently:true})')
r('on=ink2(T1);c.textAlign="center";c.textBaseline="middle";\n if(b.k==="sip"&&fl===4','on=ink2(T1);c.save();c.beginPath();c.rect(0,0,512,288);c.clip();c.scale(1,1.125);c.textAlign="center";c.textBaseline="middle";\n if(b.k==="sip"&&fl===4')
i=s.index(' const gl=g.gl;if(!g.jt)g.jt=g.tex(cv);else{gl.bindTexture(gl.TEXTURE_2D,g.jt);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,cv);gl.generateMipmap(gl.TEXTURE_2D);}return true;}');e=s.index("\n",i)
s=s[:i]+' c.restore();if(!g.jw){c.drawImage(cv,0,0,512,288,512,0,512,288);c.fillStyle=C1;c.fillRect(0,296,1024,44);}jbUp(g);return true;}'+s[e:]
# ---- the building
r('yb=v.raised?-2.6:0,LT=P.lt;g.yb=yb;g.arP=P;','yb=v.raised?-2.6:0,LT=P.lt;g.yb=yb;g.arP=P;arFitCap(P,v,yb);')
r('g.vs={r:P.lo+P.up,rise:P.r1,dp:P.dp,z0:Z0,xe,er:P.el,dim:LT,win:P.box?1:0,j:P.jb};g.dimv=LT;','g.vs={r:P.lo+P.up,rise:P.r1,dp:P.dp,z0:Z0,xe,er:P.el,dim:LT,win:P.box?1:0,j:P.jb};g.dimv=LT;const BD=arBd(v,P,H),VM=[];')
r('mid=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],ST=arStu(P);','mid=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],ST=arStu(P),STC=P.stc=neu?{}:arStc(P,ST),SP=P.sp9=g.lap?16:20,sN=k=>neu?0:(k.length===1?ST[k]:STC[k])||0;g.fill=arFill(g,A);{const th9=neu?null:thOf(A.g),a9=th9?th9.rgb[0]:neu?g3Hex(lum(A.u.c1)>.85?A.u.c2:A.u.c1):hc,b9=th9?th9.rgb[1]||th9.rgb[0]:neu?g3Hex(lum(A.o.c1)>.85?A.o.c2:A.o.c1):h2;g.pc1=new Float32Array(a9);g.pc2=new Float32Array(b9);g.pcT=th9?1:0;}\n const stR=(q9,k,sp9)=>!neu&&(!!(P.kp&&P.kp[k])||!q9.l&&q9.i<sN(k)&&arSx(P,k,sp9===undefined?0:sp9)),ptR=P.ptR=(q9,k)=>!(P.kp&&P.kp[k]&&!neu)&&(!!q9.l||q9.i>=Math.max(SP,sN(k))),upk9=neu?/Final|National|Elite|Sweet|Semifinal|Championship/i.test(v.ev?v.ev.t+" "+v.ev.b2:"")?.90:.50:1,rF=q9=>clamp(g.fill*1.10-(1-g.fill)*((q9.l?P.lo+q9.i:q9.i)/(P.lo+P.up+1))*1.1-(q9.l?.02:0),.08,.985)*(q9.l?upk9:1);')
r('sc=tok(r.l?P.su:P.se),bn=bench(r.l?P.su:P.se);','sk9=stR(r,s.side,(a.s+b.s)/2)?(wood?"w":"a"):r.l?P.su:P.se,sc=tok(sk9),bn=bench(sk9);')
r('[...cl(sc,f*.74),bn?6:5],[[0,0],[ln*(u1-u0)/1.9,0],[ln*(u1-u0)/1.9,1],[0,1]]);\n','[...cl(sc,f*.74),bn?6:5],[[0,0],[ln*(u1-u0)/1.9,0],[ln*(u1-u0)/1.9,1],[0,1]]);\n    /* far up, the crowd is painted on a card for each row, so a full house costs next to nothing */if(ptR(r,s.side)){const o9=Math.abs(Math.round(A0[0]*3+A0[2]*7))+r.i*37+r.l*11,q9=ln*(u1-u0)/1.85;Q(F(.42,u0,r.y+.55),F(.42,u1,r.y+.55),F(.47,u1,r.y+4.75),F(.47,u0,r.y+4.75),[Math.min(1.1,shade(r)*.25+.75)*(.62+LT*.42),rF(r),r.i%97,16],[[o9,0],[o9+q9,0],[o9+q9,1],[o9,1]]);}\n')
r('c=cl([.42,.43,.45],LT*1.4);Q(pt(-4,y),','c=cl([.42,.43,.45],LT*1.4);if(BD.vm)VM.push([pt(-4,y+8,.3),pt(4,y+8,.3),pt(4,y+9.8,.3),pt(-4,y+9.8,.3)]);Q(pt(-4,y),')
# boards
i=s.index(' const jb=P.jb>3?0:P.jb,J9=P.jb>3?P.jb:0,JY=');e=s.index(' if(J9===4)[[14,30],[64,80]]',i);s=s[:i]+' const J9=P.jb>3?P.jb:0;if(BD.P)arBdFrame(BD,Q,H,hc);\n'+s[e:]
i=s.index(' if(jb){const J=(a,b)=>Q([a[0],JY[0],a[1]]');e=s.index('g.jq=flush();g.jw=!P.jb;',i);s=s[:i]+''' let V9=[];if(J9===4)[[14,30],[64,80]].forEach(([x0,x1])=>{const W=[[x0,33],[x1,33],[x1,17],[x0,17]];W.forEach((a,i)=>{const b=W[(i+1)%4];Q([a[0],34,a[1]],[b[0],34,b[1]],[b[0],45,b[1]],[a[0],45,a[1]],[1,1,1],jbUv(i%2?"stat":"main",0,1));});});
 else if(J9===5){const N=32;[[1,-1],[1.07,1]].forEach(([k,sg])=>{for(let i=0;i<N;i++){const p=t=>{const a=t/N*6.2832;return [47+Math.cos(a)*37*k,25+Math.sin(a)*25*k];},a=p(i),b=p(i+1),u=(i%4)/4,w=u+.25,U0=sg>0?1-u:u,U1=sg>0?1-w:w;Q([a[0],41,a[1]],[b[0],41,b[1]],[b[0],50,b[1]],[a[0],50,a[1]],[1,1,1],jbUv((i>>2)%2?"stat":"main",U0,U1));}});}
 else V9=arBdScreens(BD,Q,{PT,ring,dm,SD,H,yb,topY,BX,onW,wall,endTop,hc,xe,bow,vm:VM,cBX:Math.max(8,Math.min(far(SD.N),far(SD.E)||99)*.8)});'''+s[e:]
r('g.jq=flush();g.jw=!P.jb;','g.jq=flush();g.jw=!!BD.gw;g.jk=null;g.jv1=g.jv2=null;if(V9.length){arBdLive(V9,Q,0);g.jv1=flush();arBdLive(V9,Q,1);g.jv2=flush();}')
# the pro banners read right from both ends, and hang higher
r('[x+W[0]*w/2,y+h,z+W[1]*w/2],[x-W[0]*w/2,y+h,z-W[1]*w/2],[1,1,1],T);},BN=','[x+W[0]*w/2,y+h,z+W[1]*w/2],[x-W[0]*w/2,y+h,z-W[1]*w/2],[1,1,1],T);const nx=W[1]*.1,nz=-W[0]*.1;Q([x+W[0]*w/2+nx,y,z+W[1]*w/2+nz],[x-W[0]*w/2+nx,y,z-W[1]*w/2+nz],[x-W[0]*w/2+nx,y+h,z-W[1]*w/2+nz],[x+W[0]*w/2+nx,y+h,z+W[1]*w/2+nz],[1,1,1],T);},BN=')
r('P.gn&&sd==="N"?36:40','P.gn&&sd==="N"?34:Math.min(H-20,56)')
r('GP.use?`, ${gpName("o")} to finish`:""}`:"Any button to skip"','GP.use?`, ${gpName("o")} to finish`:""}`:S0.tour?"Any button to finish":"Any button to skip"')
# ribbons on the decks
r('if(!BX&&hq&&LT<.8){let u=0;ring.forEach(s=>{if(s.side[0]==="S")return;','if(hq&&BD.fr){let u=0;ring.forEach(s=>{if(s.side[0]==="S"||BD.frs&&!BD.frs.includes(s.side))return;')
r('h9=Math.min(2,P.gh*.35+.6);Q([a[0],y+h9','h9=Math.min(BD.fr,Math.min(4,P.gh*.55+.9)+.4);Q([a[0],y+h9')
# rafters
i=s.index("  if(v.t){const gd=lum(ht.c1)<.6?\"#f3c64a\":\"#14181f\";let nt=BN.n.map(");e=s.index("  /* words: the building's name on the far wall",i)
s=s[:i]+'  const hg={P,K,v,ht,H,BX,SD,X0,X1,Z0,Q,lk,im,x1,x2,in1,wall,endTop,hq,far};if(v.t)arHang(hg);g.dims={LS:SD.S,LC:SD.SW,LE:SD.E,LW:SD.W,kW:!!(P.kp&&P.kp.W),WL,xe,Z0,dm,H,topY,L:SD.S.length?SD.S:SD.N,box:BX,B:BD,cb:P.cb||"E",cbY:hg.cbY||H*.6,cbD:hg.cbD||5,topR:Math.min(H-8,68)};\n'+s[e:]
r('BN=arBanners(v),lk=Math.max(0,.34-LT*.34)','lk=Math.max(0,.34-LT*.34)')
r('BX?y:long?Math.min(H-5,yB+10.5):','BX?y:long?Math.min(H-5,endTop(sd)+15):')
r('  if(g.arT)try{g.gl.deleteTexture(g.arT);}catch(e){}','''  /* a cloth on the rail with the name of the student section on it */if(v.t&&hq&&Object.keys(ST).length){const nm=(STUN[v.t.name]||v.t.name+" students").toUpperCase(),w=Math.min(40,nm.length*1.75+4),hc9=1.95,uv=K.put(Math.round(w*26),Math.round(hc9*26),(c,W,H9)=>{c.fillStyle=x1;c.fillRect(0,0,W,H9);c.strokeStyle=x2;c.lineWidth=3;c.strokeRect(4,4,W-8,H9-8);arFit(c,nm,W/2,H9*.54,W-26,H9*.72,in1);arDim(c,W,H9,lk*.5);}),y=yb+2.12;Object.entries(ST).forEach(([k,n])=>{if(n<5)return;if(k==="E")hang(X1-.14,y,25,w,hc9,"E",uv);else if(k==="W")hang(X0+.14,y,25,w,hc9,"W",uv);else (P.sx&&P.sx[k]?[-.78]:[-1,1]).forEach(e=>hang(47+e*36,y,k==="N"?Z0+.14:63.86,w*.8,hc9,k,uv));});}
  /* what the ring on top of the board says */if(v.t&&BD.P&&BD.tr){const S1=[v.t.name.toUpperCase(),(NICKS[v.t.name]||v.t.name).toUpperCase()].map(t=>K.put(620,84,(c,W,H9)=>{c.fillStyle=x1;c.fillRect(0,0,W,H9);arFit(c,t,W/2,H9*.55,W-30,H9*.8,in1);})),pl=K.put(16,16,(c,W,H9)=>{c.fillStyle=x1;c.fillRect(0,0,W,H9);}),y=BD.y1+.8;BD.P.forEach(s=>{const C=p=>[47+(p[0]-47)*.96,25+(p[1]-25)*.96],a=C(s.a),b=C(s.b),t=s.k==="W"?pl:S1[s.k==="L"?0:1];if(!t)return;const u=q=>t[0]+(t[2]-t[0])*q;Q([a[0],y,a[1]],[b[0],y,b[1]],[b[0],y+BD.tr,b[1]],[a[0],y+BD.tr,a[1]],[1,1,1],[[u(s.u0),t[3]],[u(s.u1),t[3]],[u(s.u1),t[1]],[u(s.u0),t[1]]]);});}
  /* and underneath, for the people on the floor */if(BD.P&&!BD.ub){const uv=K.put(150,150,(c,W,H9)=>{const t9v=v.t;c.fillStyle=t9v?x1:"#14203a";c.fillRect(0,0,W,H9);c.strokeStyle=t9v?x2:"#fff";c.lineWidth=6;c.strokeRect(6,6,W-12,H9-12);if(im&&im.complete&&im.naturalWidth)try{c.drawImage(im,W/2-50,H9/2-50,100,100);}catch(e){}else arFit(c,t9v?t9v.ab:"HD",W/2,H9/2,W-30,64,t9v?in1:"#fff");}),z9=Math.min(BD.ra,BD.rb)*.52,y9=(BD.lr?BD.y0-.9-BD.lr-.2:BD.y0-.45)-.12;if(uv)Q([47-z9,y9,25+z9],[47+z9,y9,25+z9],[47+z9,y9,25-z9],[47-z9,y9,25-z9],[1,1,1],[[uv[0],uv[1]],[uv[2],uv[1]],[uv[2],uv[3]],[uv[0],uv[3]]]);}
  if(g.arT)try{g.gl.deleteTexture(g.arT);}catch(e){}''')
# deep single decks flatten out a little as they climb
r('(i>9?(i-9)*(i-9)*.012*P.r1:0)','(i>9?(i-9)*(i-9)*.012*Math.min(1,18/P.lo)*P.r1:0)');r('(l>9?(l-9)*(l-9)*.012*P.r1:0)','(l>9?(l-9)*(l-9)*.012*Math.min(1,18/P.lo)*P.r1:0)')
# open corners get a drape in school colors instead of a black hole
r(' part(false);\n',''' if(!P.box&&hq)ring.forEach(s=>{const k=s.side;if(k.length!==2||SD[k].length||k[0]==="S")return;const a=PT(s.a,24,0),b=PT(s.b,24,0),l=Math.hypot(a[0]-b[0],a[2]-b[2]),y=Math.min(H-6,yb+Math.max(18,topY*.42));Q([a[0],yb,a[2]],[b[0],yb,b[2]],[b[0],y,b[2]],[a[0],y,a[2]],[...(neu?[.05,.06,.085]:hc.map(x=>x*.30+.02)).map(x=>x*(.55+LT*.6)),4],[[0,0],[l,0],[l,1],[0,1]]);});
 part(false);
''')
# ---- the people
i=s.index('let fill=.86;try{fill=neu?clamp(.55+(A.u.pr+A.o.pr)/500');e=s.index('g.fill=fill;',i)+len('g.fill=fill;');s=s[:i]+'const fill=g.fill;'+s[e:]
r('if(sd&&ST[sd]&&(P.kp&&P.kp[sd]||r.l===0&&r.i<ST[sd]))return 1;','if(sd&&ST[sd]&&(P.kp&&P.kp[sd]||r.l===0&&r.i<ST[sd]&&arSx(P,sd,sp)))return 1;if(!sd&&r.l===0&&r.i<(P.stc[k]||0))return 1;')
r('(r.l===0&&r.i>=Math.max(ST.N||0,P.lo-9)||r.l===1&&r.i<3)','r.l===0&&r.i>=Math.max(ST.N||0,Math.min(P.lo,P.sp9)-9)')
r('L.forEach((r,ri)=>{const d=r.d+r.p*.50','L.forEach((r,ri)=>{if(P.ptR(r,s.side))return;const d=r.d+r.p*.50')
r('&&g.eye[1]<46;qp(0)','&&(g.eye[1]<46||!!A.show);qp(0)')
r('H=Math.max(P.h,topY+13)','H=Math.max(P.h,topY+13,arBdH(v,P,SD))')
r('P.su9&&hq?[.92,.80,.58,12]:cl([.10,.105,.12],LT*1.5)','P.su9&&hq?[.92,.80,.58,12]:P.box?cl(P.wl==="white"?[.40,.39,.365]:P.wl==="brick"?[.25,.13,.09]:[.20,.19,.18],LT*1.1):cl([.10,.105,.12],LT*1.5)')
r('Math.min(H-h-.5,endTop(sd)+(long?12.5:4))','Math.min(H-h-.5,endTop(sd)+(long?15:4))')
r('const S=main.filter(p=>p[4]===1&&(home==="N"?p[2]<Z0:home==="S"?false:','const S=(home==="S"?near:main).filter(p=>p[4]===1&&(home==="N"?p[2]<Z0:home==="S"?p[2]>63:')
r('if(p9&&(k9==="N"||k9==="E"||k9==="W")){const n9=k9==="N"?[0,1]:','if(p9&&k9){const n9=k9==="N"?[0,1]:k9==="S"?[0,-1]:')
# ---- drawing it
r('"uK","uSh","uSA","uCl"].f','"uK","uSh","uSA","uCl","uH1","uH2"].f')
r('uniform int uK;uniform sampler2D uTex;uniform float uT,uCl;uniform vec3 uEye;out vec4 o;','uniform int uK;uniform sampler2D uTex;uniform float uT,uCl;uniform vec3 uEye,uH1,uH2;out vec4 o;')
r('else if(m>13.5){vec2 b=vU*vec2(.42,.62);','''else if(m>15.5){/* a row of people: shirts, faces, hair, an empty seat here and there */
 float id=floor(vU.x),rw=vC.b*3.7,h1=fract(sin(id*12.9898+rw)*43758.5453),h2=fract(sin(id*78.233+rw*1.7)*24634.6345),h3=fract(sin(id*39.425+rw*2.3)*56445.2345),px=fwidth(vU.x),u=(fract(vU.x)-.5)*1.85+(h2-.5)*.34,y=vU.y*4.2+(h3-.5)*.45;
 vec3 nt=h3<.20?vec3(.72,.72,.71):h3<.48?vec3(.10,.11,.14):h3<.64?vec3(.42,.44,.49):h3<.80?vec3(.16,.21,.38):h3<.9?vec3(.33,.30,.26):vec3(.52,.18,.17),sh=h1<.46?uH1:h1<.66?uH2:nt;sh*=.56+.34*h2;
 vec3 sk=h2<.34?vec3(.86,.66,.52):h2<.58?vec3(.72,.50,.35):h2<.80?vec3(.46,.29,.19):vec3(.30,.19,.13),hr=h1<.4?vec3(.07,.05,.04):h1<.7?vec3(.20,.12,.07):h1<.88?vec3(.40,.28,.15):vec3(.50,.49,.46);
 float fa=clamp(px*1.25-.22,0.,1.),bd=step(abs(u),.70-.20*smoothstep(1.7,2.3,y))*step(y,2.35),hd=step(length(vec2(u*1.12,y-2.86)),.47),hh=step(length(vec2(u*1.08,y-3.00)),.50)*step(2.90+.25*step(.5,h3),y);
 if(fa<.55){if(h1*.37+h3*.63>vC.g||bd+hd+hh<.5)discard;}else if(y>3.1)discard;
 vec3 c=mix(sh*(.62+.40*smoothstep(.2,2.2,y)),sk*.80,hd*step(2.25,y));float hn=step(length(vec2(abs(u)-.34,y-1.15)),.17);c=mix(c,sk*.72,hn*step(.35,h2));c=mix(c,hr,hh);c=mix(c,vec3(.09,.10,.14),step(y,.55)*.7);
 vec3 av=mix(vec3(.11,.115,.13),(uH1*.46+uH2*.2+vec3(.34,.32,.33)*.34)*.50+vec3(.46,.32,.24)*.16,vC.g)*(.88+.24*h3);
 o.rgb=mix(c,av,fa)*vC.r;}
else if(m>13.5){vec2 b=vU*vec2(.42,.62);''')
r('qp(0);DQ(g.stat);if(top)','qp(0);if(g.pc1){gl.uniform3fv(V.uH1,g.pc1);gl.uniform3fv(V.uH2,g.pc2);}DQ(g.stat);if(top)')
r('{qp(5,g.jt);DQ(g.jq);}','{qp(5,g.jt);DQ(g.jq);if(g.jv1&&HP&&g.tg&&g.tg.rs&&!(A.show&&siOn(A.show.b))){DQ(g.jv1);qp(5,g.tg.rs.t);DQ(g.jv2);}}')
r('const float F=320.;','const float F=520.;');r('uN*320./(320.-texture(uD,v).r*(320.-uN))','uN*520./(520.-texture(uD,v).r*(520.-uN))',2);r('g3Persp(fv,as,g.nr,320)','g3Persp(fv,as,g.nr,520)')
# ---- the tour, and two more shots before the tip
r('function showStart(){const A=ARC;if(!A||!A.gl)return false;','function showStart(){const A=ARC;if(!A||!A.gl)return false;if(A.tour)return arTourStart();')
r('if(m==="full"){add("open",4.2);','if(m==="full"){add("open",4.2);add("bld",3.8,{v:"brd"});{const N9=arBanners(A.vn);if(N9.n.length||N9.f.length)add("bld",3.6,{v:"raf"});}')
r('else{add("match",3.6,{open:1});','else{add("bld",3.4,{v:"wide"});add("match",3.6,{open:1});')
r('function showEnd(){const A=ARC,S0=A&&A.show;if(!S0)return;','function showEnd(){const A=ARC,S0=A&&A.show;if(!S0)return;if(A.tour){arcClose();render();return;}')
r('A.showW=0;if(A.nt){ntFail();return;}','A.showW=0;if(A.nt){ntFail();return;}if(A.tour){arcClose();render();toast("The tour needs the new 3D players turned on");return;}')
r(' if(b.k==="open"){const a=1.05-u*1.0;',' if(b.k==="bld"&&b.v!=="stu"&&g.dims){const q=arTourCam(b,u,g,as);S0.eye=q.e;return q;}if(b.k==="bld")g.exT=Math.max(g.exT||0,.9);if(b.k==="open"){const a=1.05-u*1.0;')
r('else if(b.k==="stu"){const sd=A.gl.stuS||1','else if(b.k==="stu"||b.k==="bld"){const sd=A.gl.stuS||1')
r(' if(b.k==="open"){const a=shE(t,.35,.55)',' if(b.k==="bld")arTourHud(c,{t,b,A,VW,VH,P,box,tx,al,hd,tc,S0,wipe});else if(b.k==="open"){const a=shE(t,.35,.55)')
r('tx(S0.rc?"GAME RECAP":"GAMEDAY"','tx(S0.rc?"GAME RECAP":S0.tour?"ARENA TOUR":"GAMEDAY"')
r('${gpName("o")} skip to the tip`','${gpName("o")} ${S0.tour?"leave":"skip to the tip"}`');r('const s="Skip to the tip";','const s=S0.tour?"Leave the tour":"Skip to the tip";')
r('tx((STUN[h.name]||(NICKS[h.name]||h.name)+" students").toUpperCase()','tx((STUN[h.name]||h.name+" students").toUpperCase()')
# the ball that isn't there stays out of the mirror, and fewer painted students
r('g.bp=[47,-30,25]','g.bp=[47,-600,25]',s.count('g.bp=[47,-30,25]'))
r('if(i%9===4){o.skin=c1.map(x=>x*.9+.05);}','if(i===40&&lum(ht.c1)>.10&&lum(ht.c1)<.8){o.skin=o.skin.map((x,e)=>x*.35+c1[e]*.65);}')
r('if(i%9!==4)o.skin=','if(i!==40)o.skin=')
r('g.rp?14:34,g.rp?.95:.5','g.rp?14:34,g.rp?.95:sh9&&sh9.b&&sh9.b.k==="bld"?0:.5')
# ---- the arenas page
r('</div></div></div><canvas id="cdC"','</div></div></div>${(()=>{const F=arFacts(v,null);return `<div class="ar-f">${[["Scoreboard",F.board],["Students",F.stu?`${esc(F.stu)}. ${F.stw}`:""],["In the rafters",F.raf]].filter(q=>q[1]).map(q=>`<div><span class="muted">${q[0]}</span><b>${q[1]}</b></div>`).join("")}</div><div class="btns"><button class="btn pri" data-act="artour">Tour the building</button></div>`;})()}<canvas id="cdC"')
r('Arena names, cities, seats and opening years are real.','Arena names, cities, seats and opening years are real, and every building is built to hold about that many people. Scoreboards, banners and student sections follow published descriptions where I could find them, and a sensible guess everywhere else.')
i=s.index("</style>");s=s[:i]+".ar-f{display:grid;gap:6px;margin:10px 0 2px;font-size:14px}.ar-f div{display:grid;grid-template-columns:112px 1fr;gap:10px;align-items:baseline}.ar-f b{font-weight:600}\n"+s[i:]
open(F,"w").write(s);print("house ok",len(s))
