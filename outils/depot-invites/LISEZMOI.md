# Photos des invités

Le site est une simple page : il ne peut pas écrire lui-même dans Google Drive. `Code.gs` est un petit relais, hébergé gratuitement par Google (Apps Script), qui range les photos reçues dans le dossier « A vos photos/vidéos » et en donne la liste au site.

## Installer le relais (une seule fois, environ 5 minutes)

À faire sur un ordinateur, avec le compte Google **propriétaire du dossier**.

1. Ouvrir https://script.google.com, puis **Nouveau projet**.
2. Effacer ce qui s'y trouve, coller tout le contenu de `Code.gs`, puis enregistrer (icône disquette).
3. **Déployer** > **Nouveau déploiement**. Roue dentée > **Application Web**.
   - Exécuter en tant que : **Moi**
   - Qui a accès : **Tout le monde** (et non « Tout utilisateur disposant d'un compte Google »)
4. **Déployer**, puis **Autoriser l'accès**. Google affiche « Google n'a pas validé cette application » : c'est normal, c'est votre propre script. **Paramètres avancés** > **Accéder à… (non sécurisé)** > **Autoriser**.
5. Copier l'**URL de l'application Web** (elle finit par `/exec`) et la mettre dans `DEPOT`, dans `index.html`.

Tant que `DEPOT` est vide, le bouton et la galerie restent masqués.

## Au quotidien

- **Délai d'affichage** : Google met une à trois minutes à préparer chaque nouvelle photo. En attendant, le site affiche « La photo se prépare… » et réessaie tout seul.
- **Retirer une photo** : la supprimer du dossier Drive. Elle quitte le site dans les 5 minutes.
- **En ajouter soi-même** : la glisser dans le dossier. Son GPS n'est alors pas effacé.
- **Valider avant publication** : mettre `VALIDATION` à `true`. Les photos arrivent dans un sous-dossier « À valider » ; glisser les bonnes dans le dossier principal.
- **Tout arrêter** : dans Apps Script, **Déployer** > **Gérer les déploiements** > **Archiver**, puis vider `DEPOT`.

Après une modification de `Code.gs` : **Gérer les déploiements** > crayon > Version : **Nouvelle version** > **Déployer**. L'adresse ne change pas.

## Limites

Photos seulement, 20 Mo chacune (au-delà, le site les réduit), 1 500 par jour. Le relais refuse les envois quand il reste moins de 1 Go dans le Drive. Les vidéos sont trop lourdes pour ce relais.
