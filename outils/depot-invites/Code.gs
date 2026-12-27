/**
 * Relais entre l'album de mariage et Google Drive (Google Apps Script).
 * - Le site lui envoie les photos des invités : il les range dans le dossier DOSSIER.
 * - Le site lui demande la liste des photos : il renvoie celles du dossier.
 * Il ne sait rien faire d'autre : ni modifier, ni supprimer, ni lire un autre dossier.
 *
 * Installation : voir LISEZMOI.md, à côté de ce fichier.
 */
const DOSSIER = '1QHco3guUXfJ4YZDgJxPyyBPECWokyKKw';   // « A vos photos/vidéos »
const VALIDATION = false;                 // true : les photos attendent dans un sous-dossier « À valider »
const TAILLE_MAX = 22 * 1024 * 1024;      // par photo, en octets
const PAR_JOUR = 1500;                    // photos acceptées par jour, contre les abus
const RESERVE = 1024 * 1024 * 1024;       // place à toujours garder libre dans le Drive (1 Go)
const CACHE = 300;                        // secondes : délai avant qu'une photo supprimée du Drive quitte le site

function doGet() {
  try { return repondre({ ok: true, photos: lister() }); }
  catch (e) { console.error(e); return repondre({ ok: false, erreur: 'interne' }); }
}

function doPost(e) {
  try { return repondre(recevoir(JSON.parse(e.postData.contents))); }
  catch (err) { console.error(err); return repondre({ ok: false, erreur: 'interne' }); }
}

function recevoir(d) {
  const cache = CacheService.getScriptCache();
  const cle = 'envoi-' + String(d.cle || '').replace(/[^\w-]/g, '').slice(0, 60);
  const deja = cache.get(cle);            // même envoi reçu deux fois (réseau instable) : ne pas créer de doublon
  if (deja) return { ok: true, id: deja, attente: VALIDATION };

  if (typeof d.data !== 'string' || d.data.length > TAILLE_MAX * 4 / 3 + 4) return { ok: false, erreur: 'taille' };
  const octets = Utilities.base64Decode(d.data);
  if (octets.length < 1000 || (octets[0] & 255) !== 0xFF || (octets[1] & 255) !== 0xD8 || (octets[2] & 255) !== 0xFF) return { ok: false, erreur: 'format' };
  if (DriveApp.getStorageLimit() - DriveApp.getStorageUsed() < RESERVE + octets.length) return { ok: false, erreur: 'plein' };
  if (!compter()) return { ok: false, erreur: 'jour' };

  const prenom = propre(d.prenom, 30), nom = propre(d.nom, 60).replace(/\.\w{2,5}$/, '') || 'photo';
  const l = entier(d.l), h = entier(d.h), date = Date.now();
  const f = destination().createFile(Utilities.newBlob(octets, 'image/jpeg', (prenom || 'Invité') + ' - ' + nom + '.jpg'));
  f.setDescription(JSON.stringify({ prenom: prenom, l: l, h: h }));
  cache.put(cle, f.getId(), 21600);
  if (!VALIDATION) ajouterAuCache([f.getId(), l, h, prenom, date]);
  return { ok: true, id: f.getId(), attente: VALIDATION };
}

// Liste des photos, la plus récente d'abord : [identifiant, largeur, hauteur, prénom, date]
function lister() {
  const cache = CacheService.getScriptCache(), garde = cache.get('liste');
  if (garde) return JSON.parse(garde);
  const liste = [], fichiers = DriveApp.getFolderById(DOSSIER).getFiles();
  while (fichiers.hasNext()) {
    const f = fichiers.next();
    if (f.getMimeType().indexOf('image/') !== 0) continue;
    let d = {};
    try { d = JSON.parse(f.getDescription() || '{}') || {}; } catch (e) {}   // photo déposée à la main dans le Drive
    liste.push([f.getId(), entier(d.l), entier(d.h), propre(d.prenom, 30), f.getDateCreated().getTime()]);
  }
  liste.sort((a, b) => b[4] - a[4]);
  garder(liste);
  return liste;
}

function ajouterAuCache(photo) {
  const verrou = LockService.getScriptLock();
  if (!verrou.tryLock(10000)) { CacheService.getScriptCache().remove('liste'); return; }
  try { const c = CacheService.getScriptCache().get('liste'); if (c) garder([photo].concat(JSON.parse(c))); }
  finally { verrou.releaseLock(); }
}
function garder(liste) {
  const t = JSON.stringify(liste), cache = CacheService.getScriptCache();
  // Une entrée de cache est limitée à 100 Ko : au-delà, la liste est relue à chaque visite
  if (Utilities.newBlob(t).getBytes().length < 100000) cache.put('liste', t, CACHE); else cache.remove('liste');
}

// Compteur du jour : refuse au-delà de PAR_JOUR
function compter() {
  const verrou = LockService.getScriptLock(); verrou.waitLock(20000);
  try {
    const p = PropertiesService.getScriptProperties(), jour = Utilities.formatDate(new Date(), 'Europe/Paris', 'yyyy-MM-dd');
    const [j, n] = (p.getProperty('compteur') || '').split('|'), total = j === jour ? Number(n) : 0;
    if (total >= PAR_JOUR) return false;
    p.setProperty('compteur', jour + '|' + (total + 1)); return true;
  } finally { verrou.releaseLock(); }
}

function destination() {
  const dossier = DriveApp.getFolderById(DOSSIER);
  if (!VALIDATION) return dossier;
  const s = dossier.getFoldersByName('À valider');
  return s.hasNext() ? s.next() : dossier.createFolder('À valider');
}
function propre(t, max) { return String(t || '').replace(/[\u0000-\u001f\u007f<>"\\\/|:*?]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max); }
function entier(n) { n = Math.round(Number(n)); return n > 0 && n < 50000 ? n : 0; }
function repondre(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
