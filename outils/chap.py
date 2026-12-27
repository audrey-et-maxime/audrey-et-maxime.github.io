import json,collections
B=json.load(open("best.json"));c=json.load(open("clus.json"))
CH=["coiffure","maquillage","habillage","decouverte","mairie","ceremonie","vin","rubans","discours","entree","diner","bal","fete","gateau","parc"]
def chap(x):
    k,t=x['k'],x['dt'][8:16]
    if k=='exterieur':return 'parc'
    if k=='coiffure':return 'coiffure'
    if k=='maquillage':return 'maquillage'
    if k=='ceremonie' and t<'11 14':return 'maquillage' if t>'11 11' else 'habillage'
    if k=='preparation':return 'habillage'
    if k=='decouverte':return 'decouverte'
    if k=='mairie':return 'mairie'
    if k=='bouquet':return 'rubans'
    if k=='bal':return 'bal'
    if k=='ceremonie':return 'ceremonie'
    if t<'11 19:54':return 'vin'
    if t<'11 20:34':return 'discours'
    if t<'11 20:59':return 'entree'
    if t<'11 22:57':return 'diner'
    if t<'12 01:15':return 'fete'
    return 'gateau'
R=collections.defaultdict(list)
for i in sorted(c['keep'],key=lambda i:(B[i]['dt'],B[i]['num'])):
    x=dict(B[i],s=c['sc'][i],ch=chap(B[i]));x.pop('t');R[x['ch']].append(x)
if __name__=="__main__":
    for k in CH:print(k,len(R[k]),R[k][0]['dt'][8:16],R[k][-1]['dt'][8:16],'sombres<12',sum(x['lum']<12 for x in R[k]),'<18',sum(x['lum']<18 for x in R[k]))
    from sheet import sheet
    lab=lambda x:f"{x['ch'][:4]} {x['num']}"
    def top(k,n):
        l=R[k];o=[]
        for j in range(n):
            s=l[j*len(l)//n:(j+1)*len(l)//n]
            if s:o.append(max(s,key=lambda x:x['s']))
        return o
    sheet(sum([top(k,12) for k in CH[:7]],[]),"t1.jpg",12,128,lab)
    sheet(top('parc',24)+sum([top(k,12) for k in CH[7:14]],[]),"t2.jpg",12,128,lab)
    f=sorted([x for x in R['fete'] if x['lum']<18],key=lambda x:x['lum']);sheet(f[:36],"t3.jpg",12,128,lambda x:f"{x['num']} l{x['lum']:.0f}")
