# FILE MINS FEEL TEAM : tempo with a patient bot
import sys,re
s=open("soak4.py").read();fl,m,f,t=sys.argv[1:5]
s=s.replace("index_fo.html",fl).replace("mins:4","mins:"+m).replace("arcOpen(nextUserGame()","UI.feel='"+f+"';UI.show='off';arcOpen(nextUserGame()",1)
s=re.sub(r"lim=60\*60\*\d+","lim=60*60*75",s);s=re.sub(r'for tm in \([^)]*\)','for tm in ("%s",)'%t,s)
s=s.replace("const st=A.state+","if(A.state==='live'||A.state==='shot'){const Z=out.Z=out.Z||{pt:[0,0],pn:[0,0],sp:0,fast:0,n:0,brk:0};Z.pt[A.off]+=1/60;if(Z.po!==A.off){Z.po=A.off;Z.pn[A.off]++;}A.P.forEach(q=>{const v=Math.hypot(q.vx,q.vy);Z.sp+=v;Z.n++;if(v>13)Z.fast++;});if(A.brk>0)Z.brk++;}const st=A.state+",1)
# user holds it, passes around, then goes
s=s.replace("A.keys.Shift=true;","A.keys.Shift=d<18;if(A.shot>(A._w||(A._w=12+Math.random()*8))&&A.crossed&&!(A.brk>0)){A.keys.ArrowRight=A.keys.ArrowLeft=A.keys.ArrowUp=A.keys.ArrowDown=A.keys.Shift=false;if(Math.random()<.01)arcB();arcStep(1/60);if(!ARC||A.result)break;g3Dunk(1/60);g3Anim(1/60);A.gl.t+=1/60;A.gl.dt=1/60;const Z=out.Z;if(Z){Z.pt[0]+=1/60;A.P.forEach(q=>{const v=Math.hypot(q.vx,q.vy);Z.sp+=v;Z.n++;if(v>13)Z.fast++;});}continue;}if(A.shot<3)A._w=0;",1)
s=s.replace("return JSON.stringify(out)","const Z=out.Z,B=[0,1].map(bxTeam);return JSON.stringify({score:A.score,sec:Z.pt.map((v,i)=>+(v/Z.pn[i]).toFixed(1)),poss:Z.pn,avgSpeed:+(Z.sp/Z.n).toFixed(1),over13:Math.round(Z.fast/Z.n*100)+'%',brk:Math.round(Z.brk/(Z.n/10)*100)+'%',to:A.tov,fg:B.map(b=>b.fgm+'/'+b.fga+' 3:'+b.tpm+'/'+b.tpa),nan:out.nan,realMin:Math.round(out.t/3600),result:out.result})")
exec(compile(s,"t","exec"))
