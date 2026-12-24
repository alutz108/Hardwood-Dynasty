import re
s=open("index_fo.html").read();m=open("skills.js").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("/* ============ game feel: momentum",m+"/* ============ game feel: momentum")
# lists
a='${esc(r.p.fn[0]+". "+r.p.ln)}</button>';n=s.count(a);assert n>=3,n;s=s.replace(a,a+'${skRow(r.p)}')
r('${esc(p.fn[0]+". "+p.ln)}${i<5?"</b>":""}','${esc(p.fn[0]+". "+p.ln)}${i<5?"</b>":""}${skRow(p)}')
r('''(RS)</span>':""}</div><div class="sm muted">${cls(p)}, ${fmtHt''','''(RS)</span>':""}${skRow(p)}</div><div class="sm muted">${cls(p)}, ${fmtHt''')
r('flex-wrap:wrap">${roleTags(p)}</div></div>','flex-wrap:wrap">${roleTags(p)}</div>${skCard(p)}</div>')
r('flex-wrap:wrap">${roleTags(r)}</div></div>','flex-wrap:wrap">${roleTags(r)}</div>${scl(r)>=2?skCard(r):""}</div>')
i=s.index('data-act="player" data-v="${p.id}" style="background:none;border:0;text-align:left');j=s.index("${esc(p.",i);k=s.index("}",j)+1;print(s[j:k]);s=s[:k]+"${skRow(p)}"+s[k:]
r('${esc(s.fn+" "+s.ln)} (${s.pos}','${esc(s.fn+" "+s.ln)}${skRow(s)} (${s.pos}')
r('${fd.length&&acc>=1?`<h3>Key findings</h3>','<h3>Players to watch</h3><div class="list">${playable(o).slice(0,8).filter(p=>skillsOf(p).length).sort((a,b)=>skillsOf(b)[0].v-skillsOf(a)[0].v).slice(0,5).map(p=>`<div class="li sm"><span class="tag">${p.pos}</span><div class="grow">${esc(p.fn+" "+p.ln)}${skRow(p,4,18)}</div><span class="muted">${SKB[skillsOf(p)[0].k][0]}</span></div>`).join("")||`<div class="li sm muted">No standout skills on this roster.</div>`}</div>${fd.length&&acc>=1?`<h3>Key findings</h3>')
r('data-act="gphelp">Controller and computer play</button>','data-act="gphelp">Controller and computer play</button><button class="btn" data-act="skguide">Skill symbols</button>')
# game HUD
r("pill=(x,y,t,bg,fg,px)=>{","pill=(x,y,t,bg,fg,px,q)=>{const SL=q?skPlay(q):[],sz=px*1.28,ex=SL.length?SL.length*(sz+2)+3:0;")
i=s.index("pill=(x,y,t,bg,fg,px,q)=>{");j=s.index("return w;};",i);b=s[i:j];print(b)
b=b.replace("const w=c.measureText(t).width+px*.9","const w=c.measureText(t).width+px*.9+ex").replace("c.fillText(t,x,y-h/2+1);","c.fillText(t,x-ex/2,y-h/2+1);if(ex)skDraw(c,x+w/2-px*.32-ex+3,y-h/2-sz/2,SL,sz);")
assert "x-ex/2" in b and "+ex" in b;s=s[:i]+b+s[j:]
r('"rgba(8,12,20,.7)","#fff",12);','"rgba(8,12,20,.78)","#fff",13,me);')
r('"rgba(8,12,20,.82)","#fff",13);','"rgba(8,12,20,.82)","#fff",13,me);')
r('"rgba(8,12,20,.55)","rgba(255,255,255,.9)",11);','"rgba(8,12,20,.7)","rgba(255,255,255,.95)",12,h);')
r("p[0],p[1]-6.5);}}});","p[0],p[1]-6.5);const SL=skPlay(q).slice(0,2),z=g.cw<600?15:17,wd=SL.length*(z+2),R0=(ic?19:11);if(SL.length)skDraw(c,p[0]+R0+wd>g.cw-4?p[0]-R0-wd+2:p[0]+R0,p[1]-7-z/2,SL,z);}}});")
r(".arc-fs{display:none}",".rv.r1,.rv.r2,.rv.r3,.rv.r4,.rv.r5{animation:none}.skr{display:inline-flex;gap:2px;vertical-align:-3px;white-space:nowrap}.skb{flex:none;display:block}.skc{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:9px}.skc span{display:inline-flex;align-items:center;gap:5px}.arc-fs{display:none}")
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok sym")
