import json,sys
import build
from build import R,CH,thumb,load
from PIL import Image,ImageOps
B=json.load(open("built.json"))
P={"coiffure":[437],"maquillage":[589],"habillage":[8705,8853,8822],"decouverte":[9092,9129,9247],"mairie":[9521,9642,9990,50],"ceremonie":[462,691,860,1732,2053],"vin":[2201,2309,2440,2752],"rubans":[2543,2554,2623],"discours":[2997,3129],"entree":[3483],"diner":[977,1035],"bal":[3717,3789,3884],"fete":[1448,1565],"gateau":[4225,2010],"parc":[2200,2222,6445,2369,2419]}
ph=[x for k in CH for x in R[k] if x['num'] in P[k]]
print(len(ph),sum(map(len,P.values())))
pid={x['id'] for x in ph}
def ap(l,n=16):
    o=[]
    l=[x for x in l if x['id'] not in pid]
    for i in range(n):
        t=l[i*len(l)//n:(i+1)*len(l)//n]
        if t:o.append(max(t,key=lambda x:x['s']))
    return o
n=80;X={};A={}
for j in range(0,len(ph),20):
    for r in thumb((n,ph[j:j+20])):X[r[0]]=r[1:]
    n+=1
for k in CH:
    for r in thumb((n,ap(R[k]))):A[r[0]]=r[1:]
    n+=1
out=[]
for k in CH:
    for x in B[k]:
        d=dict(c=k,n=x['num'],h=x['dt'][11:16],id=x['id'],s=round(x['s'],2),t=x['t'],f=x['f'])
        if x['id'] in X:d['x']=X[x['id']]
        if x['id'] in A:d['a']=A[x['id']]
        out.append(d)
open("../data.json","w").write("[\n"+",\n".join(json.dumps(d,separators=(",",":")) for d in out)+"\n]")
print(len(out))
H=[('parc',2419,700,900),('parc',6445,700,800),('mairie',50,900,900),('rubans',2543,700,900),('ceremonie',691,900,700),('vin',2309,900,700),('bal',3884,900,700),('vin',2440,900,700)]
for j,(k,num,w,h) in enumerate(H,1):
    x=[x for x in R[k] if x['num']==num][0];q=load(x);q.thumbnail((1200,1200),Image.LANCZOS);q.save(f"../f/h{j}.webp",quality=80)
