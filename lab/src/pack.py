# one mesh for a whole player: every part in one buffer, two detail levels, face morphs
import json,subprocess,base64,numpy as np
import mesh as MM
from body import *
import body as Bd
out=MM.out;ix=order.index
PART=['skin','hair','jersey','shorts','socks','shoeL','shoeR','eyel','eyer']
# face morphs from the open body set: broad vs narrow features, and jaw
def delta(files):
    d=np.zeros((len(V),3))
    for p,w in files:
        for l in gzip.open(Bd.M+'targets/'+p+'.target.gz','rt'):
            t=l.split()
            if len(t)==4 and t[0][0]!='#': d[int(t[0])]+=w*np.array([float(x) for x in t[1:]])
    return d
import gzip,os,glob
D1=delta([(R+'caucasian-male-young',.9),(R+'african-male-young',-.9)]) if False else delta([('macrodetails/caucasian-male-young',.9),('macrodetails/african-male-young',-.9)])
T2=[p for p in('chin/chin-width-incr','chin/chin-jaw-drop-incr','nose/nose-scale-horiz-incr','head/head-rectangular','cheek/l-cheek-bones-incr','cheek/r-cheek-bones-incr') if os.path.exists(Bd.M+'targets/'+p+'.target.gz')];print(T2)
D2=delta([(p,.75) for p in T2]);fall=np.clip((V[:,1]-17.9)/.8,0,1)[:,None];D1=D1*fall;D2=D2*fall
from scipy.spatial import cKDTree
bodyv=gv('body');tr=cKDTree(V[bodyv])
P=[];N=[];U=[];SI=[];SW=[];PT=[];D=[];E=[];I=[]
off=0
for pi,k in enumerate(PART):
    v=out[k];p=v[0];t=v[1];w=v[2];uv=np.asarray(v[3],float);n=v[4] if len(v)>4 else MM.normals(p,t);uv=np.c_[uv,np.zeros((len(p),3))][:,:3]
    _,nn=tr.query(p,k=3);d1=D1[bodyv[nn]].mean(1);d2=D2[bodyv[nn]].mean(1)
    si=np.argsort(-w,1)[:,:4];sw=np.take_along_axis(w,si,1);sw/=sw.sum(1,keepdims=True)
    P.append(p);N.append(n);U.append(uv);SI.append(si);SW.append(sw);PT.append(np.full(len(p),{'shoeR':5,'eyel':6,'eyer':6}.get(k,pi)));D.append(np.c_[d1,d2]);I.append((k,t,off));off+=len(p)
P=np.concatenate(P);N=np.concatenate(N);U=np.concatenate(U);SI=np.concatenate(SI);SW=np.concatenate(SW);PT=np.concatenate(PT);D=np.concatenate(D)
json.dump({'P':P.round(4).ravel().tolist(),'N':N.round(3).ravel().tolist(),'U':U.round(4).ravel().tolist(),'parts':[[k,(t+o).ravel().tolist()] for k,t,o in I]},open('/tmp/mesh_in.json','w'))
open('simp.mjs','w').write('''
import {MeshoptSimplifier as S} from 'meshoptimizer';import fs from 'fs';await S.ready;const m=JSON.parse(fs.readFileSync('/tmp/mesh_in.json'));const P=new Float32Array(m.P),n=P.length/3,A=new Float32Array(n*6);for(let i=0;i<n;i++){for(let k=0;k<3;k++){A[i*6+k]=m.N[i*3+k];A[i*6+3+k]=m.U[i*3+k];}}
const R={skin:.16,hair:.30,jersey:.26,shorts:.30,socks:.4,shoeL:.30,shoeR:.30,eyel:.35,eyer:.35},o=[];for(const [k,t] of m.parts){const I=new Uint32Array(t),tg=Math.floor(I.length*R[k]/3)*3;const uw=k==='skin'?1.5:.15;const [r,e]=S.simplifyWithAttributes(I,P,3,A,6,[.25,.25,.25,uw,uw,uw],null,tg,.08,['LockBorder']);o.push([k,Array.from(r)]);console.log(k,I.length/3,'->',r.length/3,e.toFixed(4));}
fs.writeFileSync('/tmp/mesh_out.json',JSON.stringify(o));''')
print(subprocess.run(['node','simp.mjs'],capture_output=True,text=True))
lod=json.load(open('/tmp/mesh_out.json'));I0=np.concatenate([t+o for k,t,o in I]).ravel();I1=np.concatenate([np.array(t) for k,t in lod])
SWq=np.floor(SW*255+.5).astype(int);SWq[:,0]+=255-SWq.sum(1)
n=len(P);rec=np.zeros(n,dtype=[('p','<u2',3),('part','u1'),('pad','u1'),('n','i1',4),('uv','<i2',4),('si','u1',4),('sw','u1',4),('d','i1',6),('pad2','u1',2)])
lo,hi=P.min(0),P.max(0);rec['p']=((P-lo)/(hi-lo)*65535).round();rec['part']=PT;rec['n'][:,:3]=(N*127).round();ulo=U.min(0)-1e-3;uhi=U.max(0)+1e-3
rec['uv'][:,:3]=np.clip(U/np.where(PT==0,2.0,20.0)[:,None]*32767,-32767,32767).round();ds=float(np.abs(D).max());rec['d']=(D/ds*127).round();rec['si']=SI;rec['sw']=SWq
buf=rec.tobytes();b=buf+I0.astype('<u2').tobytes()+I1.astype('<u2').tobytes();assert n<65536
man={'nv':n,'st':rec.dtype.itemsize,'i0':len(I0),'i1':len(I1),'lo':lo.round(5).tolist(),'hi':hi.round(5).tolist(),'ds':ds,'bones':[{'n':b_,'p':par[i],'h':head[i].round(4).tolist()} for i,b_ in enumerate(order)]}
import motion as Mo
man['ar']={S:{k:np.asarray(v).round(5).tolist() for k,v in Mo.AR[S].items() if k!='HF'} for S in Mo.AR}
mot=json.load(open('lab/motion.json'));e=lambda x:base64.b64encode(x).decode()
js='/* Player body: MakeHuman/MPFB (CC0). Motion: data obtained from mocap.cs.cmu.edu. */\nwindow.HPA='+json.dumps({'m':man,'c':mot,'mesh':e(b),'mot':e(open('lab/motion.bin','rb').read()),'skin':e(open('lab/skin.jpg','rb').read())},separators=(',',':'))+';\n'
open('/home/claude/fo/players2.js','w').write(js);print(n,'verts',len(I0)//3,len(I1)//3,'tris; mesh KB',len(b)//1024,'file KB',len(js)//1024,'stride',man['st'])
