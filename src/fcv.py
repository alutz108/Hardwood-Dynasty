# python3 fcv.py FILE OUT TEAM : close-ups of several faces
import sys
F,OUT=sys.argv[1],sys.argv[2];TEAM=sys.argv[3]
src=open('gfxc.py').read()
src=src.replace('shots=[("face"','shots=[("a",6,[0,.35,3.4,5.75,5.9,.50]),("b",0,[2,-.35,3.4,5.9,6.0,.50]),("c",0,[4,.3,3.4,6.2,6.3,.50]),("c2",0,[4,.3,4.6,6.0,6.1,.40]),("c3",0,[4,-.5,4.2,6.0,6.1,.42]),("d",0,[6,.4,3.4,5.8,5.9,.50]),("e",0,[8,-.4,3.4,6.0,6.1,.50]),("f",0,[7,.5,6,4.6,5.2,.62]),("face"')
src=src.replace('for n,f,c in shots:','for n,f,c in shots+[(k,0,[7,.35,2.9,5.72,5.85,.44]) for k in ("e0","e1","e2","e3","e4","e5")]:\n                if n[0]=="e" and len(n)==2: await pg.evaluate("(v)=>{window.fcTick=g=>{for(let i=0;i<10;i++)fcSet(g.hp,i,v);};}",{"e0":[0,.03,0,0,0,0,0,0],"e1":[1,.03,0,.3,0,0,0,.2],"e2":[0,.55,0,.6,.07,0,0,.5],"e3":[.05,.15,1,.8,0,.04,1,.8],"e4":[0,.85,.3,1,-.07,0,-.4,1],"e5":[0,.1,.2,1,.08,-.03,.5,1]}[n])')
exec(compile(src,'f','exec'))
