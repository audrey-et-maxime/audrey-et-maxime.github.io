# Album de mariage d'Audrey & Maxime

Le site complet : 1 537 photos en 15 chapitres, 7 vidéos, diaporama, favoris et téléchargement des photos en qualité d'origine. Les invités peuvent y déposer leurs photos, rangées dans Google Drive. Rien à installer ni à compiler.

## Reprendre le site avec son compte Claude

1. **Avoir un compte GitHub et l'accès au dépôt.** Accepter l'invitation de collaborateur reçue par e-mail. Sans invitation, cliquer sur **Fork** en haut de cette page : on obtient sa propre copie, à modifier librement.
2. **Relier GitHub à Claude** sur https://claude.ai/connect-github, avec son propre compte Claude. Si Claude ne peut pas enregistrer les changements, l'application GitHub de Claude doit aussi être installée sur le dépôt, par son propriétaire, depuis cette même page.
3. **Ouvrir https://claude.ai/code**, choisir ce dépôt et démarrer une session.
4. **Demander ce qu'on veut**, en français, par exemple :

> Lis CLAUDE.md, puis retire ces photos de l'album : (coller les liens)

> Mets cette photo dans les incontournables : (coller le lien)

> Pour cette photo, montre-moi les autres prises du même moment.

> Change le titre « Le bouquet aux rubans » en « Le jeu des rubans ».

**Pour désigner des photos :** sur le site, touchez le cœur des photos voulues, ouvrez Favoris, puis « Copier les liens des originaux ». Collez le tout dans Claude.

Sur son ordinateur, avec Claude Code installé :

    git clone https://github.com/audrey-et-maxime/audrey-et-maxime.github.io.git
    cd audrey-et-maxime.github.io
    claude

## Récupérer le film du mariage

Le film affiché sur l'accueil (« Voir le film », 7 min 13) est `v/film.mp4`. La première version, de 4 min 16, est à télécharger et à garder. Un clic sur le lien lance le téléchargement :

- [Version téléphone](https://github.com/audrey-et-maxime/audrey-et-maxime.github.io/raw/main/film/Audrey_et_Maxime_version_telephone.mp4) (59 Mo)
- [Version Full HD](https://github.com/BenoitDUHAMEL/mariage-audrey-maxime/raw/main/film/Audrey_et_Maxime_le_film.mp4) (275 Mo), pour la télévision ou l'ordinateur. Elle est restée dans le dépôt d'origine

Cette première version n'est pas affichée dans l'album.

## Voir le site

- **En ligne : https://audrey-et-maxime.github.io/**. Cette adresse suit ce dépôt : chaque changement enregistré sur la branche `main` y apparaît après quelques minutes.
- Première version : https://claude.ai/artifact/4zCdGJrqHiv3uv76gyZri5. C'est une copie, qui **ne suit pas** les changements faits ici.
- Chez soi : `python3 -m http.server 8000` dans le dossier, puis http://localhost:8000. Un double-clic sur `index.html` ne suffit pas.

## Mise en ligne

Le site est publié par GitHub Pages depuis la branche `main`, dossier `/ (root)`. Si Claude travaille sur une autre branche ou ouvre une « pull request », il faut la fusionner dans `main` pour que le site change : on peut le demander à Claude.

Avec un **Fork**, activer GitHub Pages sur sa copie : **Settings**, **Pages**, « Deploy from a branch », `main`, `/ (root)`. Elle aura sa propre adresse.

## Vie privée

Ce dépôt est public : tout le monde peut voir et copier les photos, où figurent des invités et des enfants. Pour le fermer : **Settings**, **General**, **Change visibility**. Retirer une photo de l'album ne l'efface pas du dépôt ni de son historique.

## Ce qu'il y a dans le dépôt

| Élément | Contenu |
| --- | --- |
| `index.html` | Toute la page : textes, style et fonctionnement |
| `data.json` | La liste des photos, une par ligne |
| `f/` | Photos de la page d'accueil, couvertures des chapitres, fleurs et papier |
| `t/`, `p/` | Planches de vignettes et planches de photos en grand |
| `v/` | Vidéos de la fête et film du mariage (`film.mp4`) |
| `film/` | Première version du film, 4 min 16, pour téléphone (59 Mo) |
| `outils/` | Ajout d'une photo, couvertures des chapitres, autres prises de chaque rafale, scripts d'origine, relais des photos des invités (`depot-invites/`) |
| `CLAUDE.md` | Consignes techniques, lues automatiquement par Claude |

Les photos originales en pleine qualité restent sur [Google Drive](https://drive.google.com/drive/folders/1YDJSVKNfwG4lyBwSxPTp5qMC6IXhxlrY).
