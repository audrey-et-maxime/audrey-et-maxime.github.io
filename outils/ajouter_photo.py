#!/usr/bin/env python3
"""Ajoute à l'album une photo du Drive.

    python3 outils/ajouter_photo.py IDENTIFIANT_DRIVE CHAPITRE [NUMERO]

IDENTIFIANT_DRIVE : la partie entre /d/ et /view du lien Drive (fichier accessible par lien).
CHAPITRE : identifiant utilisé dans data.json (coiffure, mairie, ceremonie, bal, parc...).
NUMERO : numéro du fichier IMG_xxxx, facultatif.
Nécessite Pillow (pip install pillow). Crée une planche dans p/ et une dans t/, puis complète data.json.
"""
import io,json,re,sys,urllib.request
from pathlib import Path
from PIL import Image,ImageOps
R=Path(__file__).resolve().parent.parent
if len(sys.argv)<3: sys.exit(__doc__)
ident,chap=sys.argv[1:3];num=int(sys.argv[3]) if len(sys.argv)>3 else 0
if not re.fullmatch(r"[\w-]{20,}",ident): sys.exit("Identifiant Drive invalide")
D=json.loads((R/"data.json").read_text())
if any(p["id"]==ident for p in D): sys.exit("Cette photo est déjà dans l'album (vérifier aussi RETIREES dans index.html)")
if chap not in {p["c"] for p in D}: sys.exit("Chapitre inconnu. Choix : "+", ".join(dict.fromkeys(p["c"] for p in D)))
brut=urllib.request.urlopen(f"https://lh3.googleusercontent.com/d/{ident}=s1600",timeout=60).read()
src=Image.open(io.BytesIO(brut));ex=src.getexif();dt=ex.get_ifd(0x8769).get(0x9003) or ex.get(306) or ""
im=ImageOps.exif_transpose(src).convert("RGB")
h=dt[11:16] or [p["h"] for p in D if p["c"]==chap][-1]
suivant=lambda d:max(int(f.stem) for f in (R/d).glob("*.webp"))+1
np,nt=suivant("p"),suivant("t")
im.thumbnail((1600,1600),Image.LANCZOS);im.save(R/f"p/{np:03}.webp",quality=74,method=4)
v=im.resize((round(im.width*360/im.height),360),Image.LANCZOS);v.save(R/f"t/{nt:02}.webp",quality=70,method=4)
rec=dict(c=chap,n=num,h=h,id=ident,s=0,t=[nt,0,0,*v.size,*v.size],f=[np,0,0,*im.size,*im.size])
ordre=lambda t:t if t>="06:00" else "9"+t      # après minuit = fin de soirée
i=max(k for k,p in enumerate(D) if p["c"]==chap)+1
for k,p in enumerate(D):
    if p["c"]==chap and ordre(p["h"])>ordre(h): i=k;break
D.insert(i,rec)
(R/"data.json").write_text("[\n"+",\n".join(json.dumps(p,separators=(",",":")) for p in D)+"\n]")
print(f"Ajoutée au chapitre {chap} à {h} : p/{np:03}.webp, t/{nt:02}.webp")
