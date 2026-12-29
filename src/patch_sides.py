# Symbols match what he's doing right now: offense when his team has the ball, defense when it doesn't
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("function skillsOf(p){if(!p)return [];","const SKSD=[[\"thr\",\"mid\",\"fin\",\"dnk\",\"drb\",\"pas\",\"spd\"],[\"pdf\",\"idf\",\"stl\",\"blk\",\"reb\",\"spd\"]];\nfunction skillsOf(p,side){if(!p)return [];")
r("return o.sort((a,b)=>b.w-a.w).slice(0,5);}","o.sort((a,b)=>b.w-a.w);return side===undefined?o.slice(0,5):o.filter(z=>SKSD[side].includes(z.k)).slice(0,3);}")
r("function skPlay(q){return UI.noSk?[]:(q.skb||(q.skb=skillsOf(q.p).slice(0,3)));}","function skPlay(q){if(UI.noSk)return [];const A=ARC,d=A&&A.off!==undefined&&A.off!==q.team?1:0,B=q.skb&&q.skb.p===q.p?q.skb:(q.skb={p:q.p});return B[d]||(B[d]=skillsOf(q.p,d));}")
r("A name shows his best three; his card shows up to five.","A name shows his best three; his card shows up to five. During games you see his offensive ones when his team has the ball and his defensive ones when it doesn't.")
open("index_fo.html","w").write(s)
print("ok sides")
