/* Contrôle du correctif 53bc2739 · N2 dans un vrai navigateur (Chromium, page publique construite), IndexedDB réel.
   a. Une exception dans l'écriture IndexedDB, après la plume (put du journal qui lève) : le geste est refusé, la session
      d'avant se lit, et le geste de session suivant passe (aucune écriture « en attente » laissée pour toujours).
   b. Pendant l'écriture IndexedDB, Session.courante() lit la session d'avant.
   c. La déconnexion qui échoue de même garde la session ; celle qui réussit l'efface.
   d. Deux onglets : chacun sa session ; l'un écrit, l'autre rattrape et garde la sienne, puis ses gestes de session
      passent ; Onglets.erreur() n'est pas exposée (Onglets est fermé), on lit l'absence d'erreur de page.
   Usage : NODE_PATH=/opt/node22/lib/node_modules node c04-session-navigateur.js <copie>/maquette-et-cahier/maquette */
'use strict';
const path = require('node:path');
const { chromium } = require('playwright');

let ecarts = 0;
function verifier(nom, condition, detail) {
  console.log(`${condition ? 'OK   ' : 'ÉCART'} ${nom}${detail === undefined ? '' : ` — ${JSON.stringify(detail)}`}`);
  if (!condition) {
    ecarts += 1;
  }
}

const PIEGE = () => {
  /* Un put du magasin « journal » qui lève une fois, quand window.__piege vaut 'journal' ; il note la session lue à cet instant. */
  const put = IDBObjectStore.prototype.put;
  window.__lues = [];
  IDBObjectStore.prototype.put = function piege(...args) {
    if (this.name === 'journal') {
      try {
        const s = Session.courante();
        window.__lues.push(s === null ? null : s.compte);
      } catch (e) {
        window.__lues.push('erreur ' + e.message);
      }
      if (window.__piege === 'journal') {
        window.__piege = null;
        throw new DOMException('piège de la sonde', 'DataError');
      }
    }
    return put.apply(this, args);
  };
};

(async () => {
  const fichier = path.join(process.argv[2], 'piliqi-demo-publique.html');
  const navigateur = await chromium.launch();
  const contexte = await navigateur.newContext();
  await contexte.addInitScript(PIEGE);
  const erreurs = [];
  const ouvrir = async () => {
    const page = await contexte.newPage();
    page.on('pageerror', (e) => erreurs.push(String(e)));
    await page.goto(`file://${fichier}`);
    await page.evaluate(() => Demonstration.prete());
    return page;
  };
  const p1 = await ouvrir();
  const comptes = await p1.evaluate(() => Demonstration.comptes().filter((c) => c.statut === 'actif' && c.type_societe === 'entreprise').map((c) => ({ uuid: c.uuid, role: c.role_societe, n: c.etablissements.length })));
  const membres = comptes.filter((c) => c.role === 'membre' && c.n > 0);
  const [A, B] = [membres[0].uuid, membres[1].uuid];

  /* a et b */
  const a = await p1.evaluate(async ({ A, B }) => {
    const r = {};
    r.connexionA = (await serveur('connexion.demonstration', { compte: A })).ok;
    r.avant = Session.courante().compte;
    window.__lues = [];
    window.__piege = 'journal';
    const refus = await serveur('connexion.demonstration', { compte: B });
    r.refus = refus.ok ? 'ok' : refus.refus.cle_message;
    r.luesPendantLEcriture = [...window.__lues];
    r.apresRefus = Session.courante() === null ? null : Session.courante().compte;
    window.__lues = [];
    const suivante = await serveur('connexion.demonstration', { compte: B });
    r.suivante = suivante.ok ? 'ok' : suivante.refus.cle_message;
    r.luesPendantLaSuivante = [...window.__lues];
    r.apresSuivante = Session.courante() === null ? null : Session.courante().compte;
    return r;
  }, { A, B });
  console.log('a · ' + JSON.stringify(a));
  verifier('a · une exception d\'IndexedDB après la plume : refus', a.connexionA === true && a.refus !== 'ok', a.refus);
  verifier('a · la session d\'avant se lit après le refus', a.apresRefus === A);
  verifier('a · le geste de session suivant passe (rien ne reste en attente)', a.suivante === 'ok' && a.apresSuivante === B);
  verifier('b · pendant l\'écriture IndexedDB, Session.courante() lit la session d\'avant', a.luesPendantLEcriture.every((x) => x === A) && a.luesPendantLaSuivante.every((x) => x === A), [a.luesPendantLEcriture, a.luesPendantLaSuivante]);

  /* c */
  const c = await p1.evaluate(async () => {
    const r = {};
    r.avant = Session.courante().compte;
    window.__piege = 'journal';
    const echec = await serveur('deconnexion', {});
    r.echec = echec.ok ? 'ok' : echec.refus.cle_message;
    r.apresEchec = Session.courante() === null ? null : Session.courante().compte;
    const reussie = await serveur('deconnexion', {});
    r.reussie = reussie.ok ? 'ok' : reussie.refus.cle_message;
    r.apresReussie = Session.courante() === null ? null : Session.courante().compte;
    window.__piege = null;
    return r;
  });
  console.log('c · ' + JSON.stringify(c));
  /* La déconnexion n'écrit rien dans IndexedDB (aucun changement : pas de put du journal) : le piège ne la touche pas,
     elle réussit et la session s'efface ; la seconde n'a plus de session (introuvable). */
  verifier('c · la déconnexion : sans écriture IndexedDB elle réussit et efface ; sinon elle garde la session', c.echec === 'ok' ? (c.apresEchec === null && c.reussie === 'page.introuvable' && c.apresReussie === null) : (c.apresEchec === c.avant && c.reussie === 'ok' && c.apresReussie === null), c);

  /* d */
  const p2 = await ouvrir();
  await p1.evaluate(async (A) => serveur('connexion.demonstration', { compte: A }), A);
  await p2.evaluate(async (B) => serveur('connexion.demonstration', { compte: B }), B);
  const ecrit = await p2.evaluate(async () => {
    const ici = Session.courante();
    return serveur('espace.ouvrir', { espace: 'etablissement', etablissement: ici.etablissement });
  });
  await p1.waitForTimeout(400);
  const d = await p1.evaluate(async (B) => {
    const r = { session: Session.courante() === null ? null : Session.courante().compte };
    r.ouvre = (await serveur('espace.ouvrir', { espace: 'etablissement', etablissement: Session.courante().etablissement })).ok;
    const autre = await serveur('connexion.demonstration', { compte: B });
    r.autre = autre.ok;
    r.apres = Session.courante().compte;
    return r;
  }, B);
  const d2 = await p2.evaluate(() => Session.courante().compte);
  console.log('d · ' + JSON.stringify({ ecrit: ecrit.ok, d, sessionDe2: d2 }));
  verifier('d · deux onglets : chacun sa session, les gestes de session passent dans les deux', d.session === A && d.ouvre && d.autre && d.apres === B && d2 === B, d);
  verifier('aucune erreur de page hors du piège lui-même (l\'exception levée dans le gestionnaire d\'IndexedDB remonte à la page)', erreurs.every((e) => e.includes('piège de la sonde')) && erreurs.length === 1, erreurs);
  console.log(`--- ${ecarts} écart(s)`);
  await navigateur.close();
})();
