import json,glob,sys
for tag in sys.argv[1:]:
    L=[json.load(open(f))['calm'] for f in sorted(glob.glob(f'/home/claude/fo/cl_{tag}_*.json'))];out={}
    for k in ('defStill','defSpd','hStill','passPerTrip','secPerTrip','cpuHold','first','ppt','poss','score'):
        v=[d[k] for d in L];out[k]=[round(sum(x[i] for x in v)/len(v),2) for i in (0,1)] if isinstance(v[0],list) else round(sum(v)/len(v),2)
    kk={}
    for d in L:
        for k,(s,st,mv) in d['kk'].items():
            z=kk.setdefault(k,[0,0,0]);z[0]+=s;z[1]+=st*s;z[2]+=mv*s
    Z={}
    for d in L:
        for k,(a,m) in d['zone'].items():
            z=Z.setdefault(k,[0,0]);z[0]+=a;z[1]+=m
    fg={t:'%d/%d'%(sum(m for k,(a,m) in Z.items() if k.startswith(t)),sum(a for k,(a,m) in Z.items() if k.startswith(t))) for t in('cpu','me')}
    print(tag,len(L),out);print('   secs, %still, movers:',{k:(z[0],round(z[1]/max(1,z[0])),round(z[2]/max(1,z[0]),1)) for k,z in sorted(kk.items())},fg,{k:'%d/%d'%(m,a) for k,(a,m) in sorted(Z.items())})
