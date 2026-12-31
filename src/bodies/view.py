import sys
from cloth import *
from rend import scene
which=sys.argv[1];out=sys.argv[2];d=np.load('d.npy')
O=[]
def add(dx,pose,yaw=0,j=True,s=True,key='s0'):
    c,si=np.cos(yaw),np.sin(yaw);Rm=np.array([[c,0,si],[0,1,0],[-si,0,c]]);f=lambda X:X@Rm.T+[dx,0,0]
    B=lbs(XB[u],W[u],pose)[0] if pose else XB[u];O.append(('b',f(B),BT_,(.30,.17,.11),None))
    if s and os.path.exists('shorts.npz'): z=np.load('shorts.npz');O.append(('s',f(z[key]),z['T'],(.75,.36,.10),None))
    if j and os.path.exists('jersey.npz'): z=np.load('jersey.npz');O.append(('j',f(z[key]),z['T'],(.80,.80,.80),None))
if which=='n': add(-9,None);add(0,None,.9);add(9,None,3.3)
if which=='f': add(-7,FLEX,0,False,True,'s1');add(4,FLEX,1.3,False,True,'s1')
if which=='b': add(-7,BENT,0.4,True,False,'s1');add(4,BENT,1.5,True,False,'s1')
scene(O,out,cam=(0,12,60),at=(0,11.2,.4),fov=28 if which=='n' else 25,res=(1500,900),spl=24)
