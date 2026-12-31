from base import *
import sys
d=np.load('d.npy');X=shape(d)[bv];U=9.52
AW=W[bv][:,[order.index(n) for n in('LeftArm','LeftForeArm','LeftHand','LeftFingerBase','LeftHandFinger1','LThumb','RightArm','RightForeArm','RightHand','RightFingerBase','RightHandFinger1','RThumb')]].sum(1)
zj=np.load('jersey.npz')['s0'];zs=np.load('shorts.npz')['s0']
print('tallest',X[:,1].max(),'shoulders with arms at 16.2-16.9 (cm)',[round((X[(abs(X[:,1]-y)<.1)&(abs(X[:,0])<3.1)][:,0].max()*2*U),1) for y in(16.2,16.5,16.8,17.1)])
for y in(17,16.5,16,15.5,15,14.5,14,13.5,13,12.5,12,11.5,11,10.5):
    t=X[(abs(X[:,1]-y)<.12)&(AW<.35)];j=zj[abs(zj[:,1]-y)<.12];s=zs[abs(zs[:,1]-y)<.12];g=lambda a:'-' if len(a)<3 else f'{a[:,0].ptp()*U:.1f}x{a[:,2].ptp()*U:.1f}' if hasattr(a,'ptp') else f'{np.ptp(a[:,0])*U:.1f}x{np.ptp(a[:,2])*U:.1f}'
    print(y,'body',g(t),'jersey',g(j),'shorts',g(s))
