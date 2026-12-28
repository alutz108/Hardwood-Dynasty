# Names tell you who you've got. The skill symbols are back beside the name, a team's star stands on a white star instead of a circle, and the computer's ball handler gets his name (and his star) too
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function hudDot(c,g,me){","""/* a star: the best player on his team, or anybody among the best in the country */
function nmStar(q){if(!q||!q.p)return false;const A=ARC,M=A.str9||(A.str9=[A.u,A.o].map(t=>{let b=null;(t.roster||[]).forEach(p=>{if(!p.rs&&!(p.inj>0)&&(!b||p.ovr>b.ovr))b=p;});return b&&b.id;}));return q.p.id===M[q.team]||q.p.ovr>=84;}
/* name and symbols, no box, readable on any floor */
function nmTag(c,g,x,y,t,q,px,col){const L=skPlay(q),z=px*1.22,ex=L.length?L.length*(z+2)+4:0;c.font=g3Font(800,px);const w=c.measureText(t).width+ex;x=clamp(x,w/2+6,g.cw-w/2-6);c.textAlign='left';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=px*.26;c.strokeStyle='rgba(8,12,20,.82)';c.strokeText(t,x-w/2,y);c.fillStyle=col||'#fff';c.fillText(t,x-w/2,y);if(ex)skDraw(c,x+w/2-ex+5,y-z/2-1,L,z);c.textAlign='center';}
function hudDot(c,g,me){""")
r("c.font=g3Font(800,14);c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=3.5;c.strokeStyle='rgba(8,12,20,.8)';c.strokeText(q,p[0],y);c.fillStyle=arcHL(me)>1?'#ffb36b':'#fff';c.fillText(q,p[0],y);}","nmTag(c,g,p[0],y,q,me,g.cw<600?12:15,arcHL(me)>1?'#ffb36b':'#fff');}")
r("const SL=q&&!hudC()?skPlay(q):[]","const SL=q?skPlay(q):[]")
r("const h=A.ball.h;if(h&&h!==me&&h.tp&&!hudC()){","const h=A.ball.h;if(h&&h!==me&&h.team===1&&h.tp&&hudC()&&!A.ft&&(A.state==='live'||A.state==='inbound')){const p=g3Pt([h.rx,h.tp+.62,h.ry]);if(p[2]>0)nmTag(c,g,p[0],Math.max(30,p[1]-9),h.p.ln.toUpperCase(),h,g.cw<600?11:14,arcHL(h)>1?'#ffb36b':'#fff');}\n if(h&&h!==me&&h.tp&&!hudC()){")
# the floor mark
r("if(me)lkC()?flat(me.rx,me.ry,1.75,[1,1,1,.62]):","""const stMk=(q,R0,ln,fl)=>{const a0=g.eye?Math.atan2(q.ry-g.eye[2],q.rx-g.eye[0]):0,pt=(i,k)=>{const a=a0+i*Math.PI/5,r9=(i%2?.46:1)*R0*k;return [q.rx+Math.cos(a)*r9,.05,q.ry+Math.sin(a)*r9];},V9=(P,col)=>dq.push(...P,.925,.5,...col);for(let i=0;i<10;i++){const a=pt(i,1),b=pt(i+1,1),c9=pt(i,.80),d9=pt(i+1,.80);[a,b,d9,a,d9,c9].forEach(P=>V9(P,ln));if(fl[3]>0)[[q.rx,.05,q.ry],c9,d9].forEach(P=>V9(P,fl));}},hb=A.ball.h,cp=!g.rp&&!A.show&&!sqOut()&&hb&&hb.team===1&&hb!==me&&hb.rx!==undefined&&(A.state==='live'||A.state==='inbound')?hb:null;if(cp&&nmStar(cp))stMk(cp,2.15,[1,1,1,.80],[...((g.K&&g.K[1]||{}).cc||[.8,.2,.2]),.55]);if(me&&nmStar(me))stMk(me,2.35,[1,1,1,.92],[1,1,1,.42]);else if(me)lkC()?flat(me.rx,me.ry,1.75,[1,1,1,.62]):""")
r("g.dq=new Float32Array(9*6*80)","g.dq=new Float32Array(9*6*130)")
open("index_fo.html","w").write(s)
print("ok names")
