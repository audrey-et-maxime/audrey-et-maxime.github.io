import json,numpy as np,sys
from datetime import datetime
B=json.load(open("best.json"));F=json.load(open("face2.json"));E=np.load("emb.npy")
E=E-E.mean(0);E/=np.linalg.norm(E,axis=1,keepdims=True)
ts=np.array([datetime.strptime(x['dt'],"%Y:%m:%d %H:%M:%S").timestamp() for x in B])
T=np.array([x['t'] for x in B],float).reshape(-1,32,32)
def nc(a,b):
    a=a-a.mean();b=b-b.mean();return (a*b).mean()/(a.std()*b.std()+1e-6)
def shift(i,j):
    if (B[i]['w']>B[i]['h'])!=(B[j]['w']>B[j]['h']):return -1
    m=-1
    for dy in(-4,-2,0,2,4):
        for dx in(-4,-2,0,2,4):
            a=T[i][max(0,dy):32+min(0,dy),max(0,dx):32+min(0,dx)];b=T[j][max(0,-dy):32+min(0,-dy),max(0,-dx):32+min(0,-dx)]
            m=max(m,nc(a,b))
    return m
def dup(i,j):
    d=abs(ts[i]-ts[j])
    if d>240:return False
    e=float(E[i]@E[j]);s=shift(i,j)
    v=.5*e+.5*s
    lim=.53 if d<=2 else .59 if d<=6 else .65 if d<=20 else .72 if d<=90 else .78
    if B[i]['k'] in('exterieur',):lim-=.02
    return v>lim
def score(i):
    x=B[i];f=[q for q in F[x['id']] if (q[2]-q[0])*(q[3]-q[1])>.0012]
    s=np.log1p(x['sharp'])*.6
    if f:
        w=np.array([(q[2]-q[0])*(q[3]-q[1]) for q in f])**.5;w/=w.sum()
        bl=np.array([q[4] for q in f]);sm=np.array([q[5] for q in f])
        s+=-1.6*(w*np.clip((bl-.35)/.3,0,1)).sum()+.6*(w*sm).sum()+.15*min(len(f),4)
    if x['lum']<30:s-=1
    return float(s)
sc=[score(i) for i in range(len(B))]
if __name__=="__main__":
    C=[]
    for i in range(len(B)):
        for c in reversed(C[-10:]):
            # compare to last and to first/median members
            ref={c[0],c[len(c)//2]}
            if all(dup(i,r) for r in ref):c.append(i);break
        else:C.append([i])
    keep=[max(c,key=lambda q:sc[q]) for c in C]
    json.dump(dict(C=C,keep=keep,sc=sc),open("clus.json","w"))
    import collections
    print(len(C));n=collections.Counter(B[i]['k'] for i in keep);o=collections.Counter(b['k'] for b in B)
    print({k:(o[k],n[k]) for k in o})
