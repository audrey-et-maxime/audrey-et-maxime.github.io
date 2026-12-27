"""Couvertures des chapitres : recadre en carré une photo de l'album vers f/c-CHAPITRE.webp.

Refaire toutes les couvertures :   python3 outils/couvertures.py
En changer une :                   modifier COUV, puis relancer.
"""
import json
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parent.parent
# chapitre : (numéro du fichier IMG_n, centre du carré entre 0 et 1, sur la largeur ou la hauteur)
COUV = {
    'coiffure': (437, 0.75),
    'maquillage': (589, 0.66),
    'habillage': (9004, 0.46),
    'decouverte': (9129, 0.5),
    'mairie': (9521, 0.48),
    'ceremonie': (840, 0.48),
    'vin': (2752, 0.5),
    'rubans': (2623, 0.4),
    'discours': (3063, 0.48),
    'entree': (3438, 0.55),
    'diner': (965, 0.42),
    'bal': (3772, 0.4),
    'fete': (1448, 0.42),
    'gateau': (2010, 0.5),
    'parc': (6473, 0.48),
}

photos = json.loads((RACINE / 'data.json').read_text())
for chap, (n, centre) in COUV.items():
    p = next(p for p in photos if p['c'] == chap and p['n'] == n)
    pl, x, y, w, h = p['f'][:5]
    img = Image.open(RACINE / f'p/{pl:03d}.webp').convert('RGB').crop((x, y, x + w, y + h))
    c = min(w, h)
    dx, dy = (max(0, min(d - c, round(d * centre - c / 2))) for d in (w, h))
    img.crop((dx, dy, dx + c, dy + c)).resize((640, 640), Image.LANCZOS).save(RACINE / f'f/c-{chap}.webp', quality=80, method=6)
