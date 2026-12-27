# Album de mariage d'Audrey & Maxime

Site statique en français, sans dépendance ni compilation. Les personnes qui demandent des changements ne sont pas forcément développeuses : répondre simplement, en français.

## Structure

- `index.html` : HTML, `<style>` et `<script>` dans un seul fichier. Pas d'autre fichier de code.
- `data.json` : tableau JSON, un enregistrement par ligne, dans l'ordre d'affichage (chapitres dans l'ordre de `CHAP`, puis heure).
  - `c` chapitre, `n` numéro du fichier (IMG_n), `h` heure, `id` identifiant Google Drive, `s` note de qualité du tri
  - `t` vignette du chapitre (`t/NN.webp`), `f` photo en grand (`p/NNN.webp`)
  - `x` vignette des incontournables (facultatif, dans `t/`) ; `a` ancienne vignette d'aperçu, que la page n'affiche plus
  - `t`, `f`, `x` et `a` décrivent un morceau de planche : `[planche, x, y, largeur, hauteur, largeur planche, hauteur planche]`
- `f/` : photos de l'accueil (`h1` à `h8`), couvertures des chapitres (`c-CHAPITRE.webp`), prairie de fleurs (`pre.webp`), grain du papier (`papier.webp`).
- Les images sont des planches de plusieurs photos, affichées par `background-position`. Ne pas renommer, recadrer ni recompresser une planche sans mettre à jour toutes ses coordonnées.

## Demandes courantes

Un lien `https://drive.google.com/file/d/ID/view` désigne la photo dont `id` vaut `ID`.

- **Retirer une photo** : ajouter son `id` à `RETIREES` dans `index.html`. Elle reste dans les fichiers. Pour l'effacer vraiment (demande d'un invité, par exemple), il faut aussi masquer sa zone dans les planches citées par `t`, `f`, `x` et `a`, supprimer sa ligne de `data.json`, vérifier les photos de `f/`, et prévenir qu'elle reste dans l'historique git.
- **La mettre dans les incontournables** : ajouter son `id` à `EN_AVANT`. L'en sortir : supprimer son champ `x`.
- **Proposer une autre prise du même moment** : `outils/rafales.json` associe chaque photo gardée aux autres prises de sa rafale. Donner les liens Drive, puis ajouter celle choisie et mettre l'ancienne dans `RETIREES`.
- **Ajouter une photo** : `pip install pillow`, puis `python3 outils/ajouter_photo.py ID CHAPITRE [NUMERO]`. Il faut un accès réseau à `lh3.googleusercontent.com`, à autoriser dans l'environnement Claude s'il est bloqué. Elle apparaît dans son chapitre ; pour l'accueil, utiliser `EN_AVANT`.
- **Titres et ordre des chapitres** : `CHAP` (identifiant, titre). Si l'ordre change, réordonner aussi `data.json`, qui commande les favoris et les incontournables. Le menu range les chapitres par moment dans `MOMENTS`. L'identifiant sert d'adresse (`#mairie`) : ne pas le changer.
- **Couverture d'un chapitre** : changer son numéro de photo dans `COUV` de `outils/couvertures.py`, puis lancer ce script (`pip install pillow`). À faire aussi si une photo retirée servait de couverture.
- **Vidéos** : `FILMS` (nom du fichier dans `v/`, durée).
- **Photos des invités** : pages `#invites` et `#deposer`. Elles sont dans le dossier Drive « A vos photos/vidéos » (pas « photo invité », qui contient des photos du photographe), pas dans ce dépôt ni dans `data.json`. Le relais `outils/depot-invites/Code.gs` tourne chez Google : modifier ce fichier ne change rien tant que la personne ne l'a pas redéployé (voir `LISEZMOI.md`). `DEPOT` vide masque tout. Pour retirer une photo : la supprimer du Drive, ou ajouter son `id` à `RETIREES`. Envoyer le corps en texte simple, sans en-tête ni suivi de progression : sinon le navigateur fait une demande préalable, que Google refuse.
- **Film du mariage** : le bouton « Voir le film » de l'accueil ouvre `v/film.mp4` (version 2, 7 min 13, avec les extraits vidéo de l'ouverture de bal ; image d'attente `v/film.jpg`, durée écrite dans `<dialog id="film">`). GitHub refuse un fichier de plus de 100 Mo : le film a été compressé pour tenir dessous. Des plaques d'immatriculation y sont floutées, contrairement aux fichiers « v2 » livrés avant : ne pas le remplacer par ceux-là. Garder le crédit du piano sur la dernière image (licence CC BY).
- **Premier film** (4 min 16) : dans `film/`, à télécharger, absent de la page. Sa version Full HD (275 Mo, Git LFS) est restée dans le dépôt d'origine.
- **Photos de l'écran d'accueil** : `f/h1.webp` à `f/h8.webp`, avec leurs textes `alt` : `h5`, `h4`, `h3`, `h1` et `h7` en haut de page (trois sur téléphone), `h2`, `h8` et `h6` au-dessus de « Merci ! ».
- **Bouton « Télécharger »** : lien direct vers l'original sur Google Drive, qui doit donc rester partagé. Ne pas le remplacer par un `fetch` : Google le refuse dans les navigateurs, même si `curl` l'accepte.

## Style à garder

Il reprend les pages de titre de leur film (`film/`), elles-mêmes inspirées de leur carte de remerciement : papier ivoire `#f6f2ea`, tirages à bord blanc légèrement inclinés, prairie de fleurs des champs (`f/pre.webp`), filet fin, pétales qui tombent à l'accueil. Pinyon Script pour les titres, Cormorant Garamond pour le texte (jamais sous 17 px, car il est fin). Encre `#2e3a33`, boutons sauge `#43564a`, rose `#a84a68` pour les favoris et la page ouverte. Les photos apportent la couleur. L'album ne contient que des photos en couleur et sans doublons, à la demande de la famille.

## Vérifier avant d'enregistrer

1. `python3 -m json.tool data.json > /dev/null`
2. `python3 -m http.server 8000`, puis ouvrir la page en 390 px et en 1280 px de large : accueil, un chapitre, le menu des chapitres, une photo en grand et son téléchargement, les favoris. Aucune erreur dans la console, aucun défilement horizontal.

Les favoris des visiteurs sont dans leur navigateur (`am-favoris`) : ne pas renommer cette clé.

## À savoir

- Site en ligne : https://audrey-et-maxime.github.io/, publié par GitHub Pages depuis `main`. Un changement sur une autre branche n'est pas visible tant qu'il n'est pas fusionné : le dire à la personne et lui proposer de le faire.
- Ancienne adresse : https://benoitduhamel.github.io/mariage-audrey-maxime/ (dépôt `BenoitDUHAMEL/mariage-audrey-maxime`, avec l'historique d'avant le déménagement). Une fois sa page de renvoi en place, elle mène ici et transmet les favoris une seule fois, par `#page&favoris=ID.ID` : garder ce format. Faire les changements ici, pas là-bas.
- La page https://claude.ai/artifact/4zCdGJrqHiv3uv76gyZri5 est une copie, sans lien automatique avec ce dépôt. Seul son propriétaire peut y reporter tous les fichiers. Une version y est limitée à 256 Mo, et l'album en occupe déjà presque autant.
- Dépôt public avec des photos d'invités et d'enfants : ne rien y ajouter de privé (adresses, numéros, noms complets).
- Refaire tout le tri est rarement utile. Ordre des scripts, depuis `outils/` : `list`, `dl`, `an`, `best`, `emb`, `clus`, `build`, `home`, puis `videos.sh`. Il faut `requirements.txt`, ffmpeg, un accès à `drive.google.com`, `drive.usercontent.google.com` et `lh3.googleusercontent.com`, et les modèles MediaPipe `face_landmarker` (sous le nom `face.task`) et `mobilenet_v3_large` (sous le nom `emb.tflite`). `build` et `home` réécrivent les planches et `data.json`, ce qui efface les ajouts faits à la main.
