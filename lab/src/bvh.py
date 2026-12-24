import numpy as np
def load(fn):
    L=open(fn).read().split('\n');names=[];par=[];off=[];st=[];i=0;ch=[];cur=-1
    while not L[i].startswith('MOTION'):
        t=L[i].split()
        if t:
            if t[0] in('ROOT','JOINT'): names.append(t[1]);par.append(cur);off.append(None);ch.append(None);st.append(cur);cur=len(names)-1
            elif t[0]=='End': names.append(names[cur]+'_end');par.append(cur);off.append(None);ch.append([]);st.append(cur);cur=len(names)-1
            elif t[0]=='OFFSET': off[cur]=[float(x) for x in t[1:4]]
            elif t[0]=='CHANNELS': ch[cur]=t[2:]
            elif t[0]=='}': cur=st.pop()
        i+=1
    n=int(L[i+1].split()[1]);ft=float(L[i+2].split()[2]);D=np.array([[float(x) for x in l.split()] for l in L[i+3:i+3+n] if l.strip()])
    return names,np.array(par),np.array(off),ch,ft,D
def ax(a,d):
    a=np.radians(a);c,s=np.cos(a),np.sin(a);o=np.ones_like(a);z=np.zeros_like(a)
    M={'X':[[o,z,z],[z,c,-s],[z,s,c]],'Y':[[c,z,s],[z,o,z],[-s,z,c]],'Z':[[c,-s,z],[s,c,z],[z,z,o]]}[d]
    return np.moveaxis(np.array(M),2,0)
def fk(fn):
    names,par,off,ch,ft,D=load(fn);F=len(D);R=np.zeros((F,len(names),3,3));P=np.zeros((F,len(names),3));k=0
    for j in range(len(names)):
        l=np.tile(np.eye(3),(F,1,1));p=np.tile(off[j],(F,1))
        for c in ch[j]:
            v=D[:,k];k+=1
            if c.endswith('position'): p=p.copy();p[:,'XYZ'.index(c[0])]=v
            else: l=l@ax(v,c[0])
        if par[j]<0: R[:,j]=l;P[:,j]=p
        else: R[:,j]=R[:,par[j]]@l;P[:,j]=P[:,par[j]]+np.einsum('fij,fj->fi',R[:,par[j]],p)
    return names,par,off,R,P,1/ft
