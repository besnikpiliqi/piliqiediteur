/* Point 3 · Le secret du jeu de données (graine des uuid et des identifiants de connexion) ne sort par aucune lecture
   (Lire, LP, Session, Autorisations, Demonstration.comptes) ni par aucune réponse du serveur, pour aucune session :
   sinon le lecteur pourrait calculer les uuid et identifiants à venir. Page ouverte avec un secret connu. */
'use strict';
const { ouvrirUnePage, SESSIONS, jetonNeuf, montrer, verifier, bilan, simple } = require('./commun.js');
const SECRET = 'ef'.repeat(32);
function essai(f) {
  try {
    return JSON.stringify(f());
  } catch (e) {
    return `${e.constructor.name}`;
  }
}
(async () => {
  const p = await ouvrirUnePage({ secret: SECRET });
  const tables = simple(p.page.__base.lectures.TABLES_AVEC_POLITIQUE);
  const textes = [essai(() => p.page.Demonstration.comptes())];
  for (const session of Object.keys(SESSIONS)) {
    p.connecter(session);
    textes.push(essai(() => p.page.Session.courante()), essai(() => p.page.Session.portee()),
      essai(() => p.page.Autorisations.dans()), essai(() => p.page.Autorisations.deLaSociete()),
      essai(() => p.page.LP.adminEtablissementsEtMembres()),
      essai(() => p.page.LP.destinatairesNotifications({ evenement: 'premiere_connexion' })));
    tables.forEach((table) => textes.push(essai(() => p.page.Lire.ici(table))));
  }
  for (const session of Object.keys(SESSIONS)) {
    const q = await ouvrirUnePage({ session, secret: SECRET });
    const u = q.uuids;
    for (const [geste, donnees, avecJeton] of [
      ['compte.creer', { role: 'vendeur', etablissement: u.A1, nom: 'Sonde Vend' }, true],
      ['administrateur.creer', { nom: 'Sonde Admin', tous: false, etablissements: [u.A1] }, true],
      ['compte.redonner_acces', { compte: u.vendA1, present: false }],
      ['espace.ouvrir', { espace: 'etablissement', etablissement: u.A1 }],
    ]) {
      q.connecter(session);
      textes.push(JSON.stringify(await q.appeler(geste, donnees, avecJeton ? { jeton: jetonNeuf() } : {})));
    }
  }
  const tout = textes.join('\n').toLowerCase();
  montrer('textes examinés', textes.length);
  verifier('le secret du jeu ne sort nulle part', !tout.includes(SECRET));
  verifier('ni sa première moitié', !tout.includes(SECRET.slice(0, 32)));
  bilan();
})();
