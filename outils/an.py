import json,re,numpy as np
from PIL import Image,ImageOps
from concurrent.futures import ProcessPoolExecutor
L=json.load(open("list.json"))
def f(j):
    k,i,n=j
    im=Image.open(f"img/{k}/{i}.jpg");w,h=im.size
    ex=im.getexif();dt=None
    try: dt=ex.get_ifd(0x8769).get(0x9003) or ex.get(306)
    except: pass
    im=ImageOps.exif_transpose(im).convert("RGB");w,h=im.size
    s=im.resize((64,64),Image.BOX)
    a=np.asarray(s).astype(float)
    # chroma analysis in Lab
    lab=np.asarray(s.convert("LAB")).astype(float)
    A=np.asarray(Image.fromarray(lab[:,:,1].astype('uint8')));
    l2=np.asarray(s.convert("LAB")).astype(np.int16)
    aa=l2[:,:,1]-128; bb=l2[:,:,2]-128
    aa=((l2[:,:,1]+128)%256)-128; bb=((l2[:,:,2]+128)%256)-128
    chroma=float(np.hypot(aa,bb).mean()); spread=float(np.hypot(aa.std(),bb.std()))
    g=im.convert("L"); gg=np.asarray(g.resize((800,int(800*h/w)))).astype(float)
    lap=gg[1:-1,1:-1]*4-gg[:-2,1:-1]-gg[2:,1:-1]-gg[1:-1,:-2]-gg[1:-1,2:]
    # tile sharpness: 90 pct of tile variances
    H,W=lap.shape;t=[lap[y:y+50,x:x+50].var() for y in range(0,H-50,50) for x in range(0,W-50,50)]
    sharp=float(np.percentile(t,90))
    th=np.asarray(g.resize((32,32),Image.BOX)).astype(np.uint8).ravel().tolist()
    return dict(k=k,id=i,n=n,w=w,h=h,dt=dt,chroma=chroma,spread=spread,sharp=sharp,lum=float(gg.mean()),t=th)
if __name__=="__main__":
    jobs=[(k,i,n) for k,v in L.items() if k!="video" for i,n in v]
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(f,jobs,chunksize=20))
    json.dump(r,open("an.json","w"));print(len(r))
