import sys,json
from PIL import Image,ImageOps,ImageDraw
def sheet(items,out,cols=9,s=170,lab=None):
    rows=(len(items)+cols-1)//cols
    S=Image.new("RGB",(cols*s,rows*(s+14)),"white");d=ImageDraw.Draw(S)
    for j,x in enumerate(items):
        im=ImageOps.exif_transpose(Image.open(f"img/{x['k']}/{x['id']}.jpg")).convert("RGB");im.thumbnail((s-4,s-4))
        X,Y=j%cols*s,j//cols*(s+14);S.paste(im,(X,Y));d.text((X,Y+s-3),lab(x) if lab else x['n'][4:-4],fill="black")
    S.save(out,quality=80)
