# Garde une seule version couleur par cliché (même numéro et même heure de prise de vue).
# Entrée : an.json. Sortie : best.json.
import json,re,collections
g=collections.defaultdict(list)
for x in json.load(open("an.json")):
    if x['spread']<=.5: continue          # noir et blanc
    m=re.match(r'IMG_(\d+)(?:-(\d+))?',x['n']);x['num']=int(m[1]);x['suf']=int(m[2] or 1)
    g[(x['num'],x['dt'])].append(x)
best=[min(v,key=lambda y:(y['k']=='soiree_brut',y['suf'])) for v in g.values()]
best.sort(key=lambda x:(x['dt'] or '',x['num']))
json.dump(best,open("best.json","w"));print(len(best))
