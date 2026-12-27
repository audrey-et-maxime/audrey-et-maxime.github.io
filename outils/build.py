import json,os,collections
from PIL import Image,ImageOps
from concurrent.futures import ProcessPoolExecutor
from chap import R,CH
S="..";[os.makedirs(f"{S}/{d}",exist_ok=True) for d in "tpvf"]
R={k:[x for x in R[k] if not(k=='fete' and x['lum']<12.5)] for k in CH}
def load(x):return ImageOps.exif_transpose(Image.open(f"img/{x['k']}/{x['id']}.jpg")).convert("RGB")
def full(a):
    n,l=a;L=l[0]['w']>=l[0]['h'];cw,ch=(1600,1067) if L else (1067,1600)
    c=2;r=2
    im=Image.new("RGB",(cw*min(2,len(l)),ch*((len(l)+1)//2)))
    out=[]
    for j,x in enumerate(l):
        q=load(x);q.thumbnail((cw,ch),Image.LANCZOS);X,Y=j%2*cw,j//2*ch;im.paste(q,(X,Y));out.append((x['id'],n,X,Y,*q.size,*im.size))
    im.save(f"{S}/p/{n:03}.webp",quality=74,method=4);return out
def thumb(a):
    n,l=a;P=[];X=Y=0;W=2160;H=360
    for x in l:
        q=load(x);q=q.resize((round(q.width*H/q.height),H),Image.LANCZOS)
        if X+q.width>W:X=0;Y+=H
        P.append((x['id'],q,X,Y));X+=q.width
    mw=max(p[2]+p[1].width for p in P);im=Image.new("RGB",(mw,Y+H))
    for i,q,x,y in P:im.paste(q,(x,y))
    im.save(f"{S}/t/{n:02}.webp",quality=70,method=4);return [(i,n,x,y,q.width,q.height,mw,Y+H) for i,q,x,y in P]
if __name__=="__main__":
    fj=[];tj=[]
    for k in CH:
        for L in(1,0):
            l=[x for x in R[k] if (x['w']>=x['h'])==bool(L)]
            for j in range(0,len(l),4):fj.append((len(fj),l[j:j+4]))
        for j in range(0,len(R[k]),24):tj.append((len(tj),R[k][j:j+24]))
    print(len(fj),len(tj),flush=True)
    with ProcessPoolExecutor(4) as ex:
        t={r[0]:r[1:] for o in ex.map(thumb,tj) for r in o};print("thumbs",flush=True)
        f={r[0]:r[1:] for o in ex.map(full,fj) for r in o}
    json.dump({k:[dict(id=x['id'],num=x['num'],dt=x['dt'],s=x['s'],f=f[x['id']],t=t[x['id']]) for x in R[k]] for k in CH},open("built.json","w"));print("FIN")
