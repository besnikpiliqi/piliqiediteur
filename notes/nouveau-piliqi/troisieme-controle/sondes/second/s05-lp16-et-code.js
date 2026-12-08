/* F2 (LP-16) et F3 (code d'établissement) : mêmes réponses pour une donnée hors de la portée, absente ou d'une autre
   société ; le code ne se change qu'avec l'accès à tous les établissements. */
'use strict';
const { ouvrirUnePage, montrer, verifier, bilan, simple, contexte } = require('./commun.js');
function essai(fonction) {
  try {
    return { ok: true, valeur: JSON.parse(JSON.stringify(fonction())) };
  } catch (erreur) {
    return { ok: false, erreur: erreur.constructor.name, message: erreur.message, cle: erreur.cle_message || null };
  }
}
(async () => {
  const p = await ouvrirUnePage({ session: 'V@A1' });
  const lp = (etablissement) => essai(() => p.page.LP.destinatairesNotifications({ evenement: 'premiere_connexion', etablissement }));
  const reponses = {
    A1: lp(p.uuids.A1),
    A2: lp(p.uuids.A2),
    B1: lp(p.uuids.B1),
    absent: lp(contexte.uuidFictif(77777)),
    nombre: lp(3002),
    vide: lp(''),
  };
  Object.entries(reponses).forEach(([nom, r]) => montrer(`LP-16 vu de V@A1, établissement ${nom}`, r));
  const refus = ['A2', 'B1', 'absent', 'nombre', 'vide'].map((nom) => JSON.stringify(reponses[nom]));
  verifier('LP-16 : A2 (hors portée), B1 (autre société), absent, nombre et vide répondent pareil', new Set(refus).size === 1, refus);
  montrer('LP-16 : sans établissement, vu de V@A1', lp(undefined));
  verifier('LP-16 : le vendeur reçoit l\'uuid du propriétaire, qu\'il ne lit pas par Lire',
    reponses.A1.ok && p.page.Lire.parUuid('users', reponses.A1.valeur[0].compte) === null, reponses.A1);

  /* F3 : AS@societe (sélection {A1}) avec « gérer les établissements » change le code de A1 */
  p.connecter('P@societe');
  const cocher = await p.appeler('autorisations.cocher', {
    compte: p.uuids.adminSelA, etablissement: p.uuids.A1, autorisations: ['client.view'], autorisations_societe: ['societe.etablissements.gerer'],
  });
  verifier('P coche « gérer les établissements » à AS', cocher.ok, cocher);
  p.connecter('AS@societe');
  const photo = p.photo();
  const pris = await p.appeler('etablissement.modifier', { etablissement: p.uuids.A1, code: 'A2' });
  const libre = await p.appeler('etablissement.modifier', { etablissement: p.uuids.A1, code: 'ZZ9' });
  const invalide = await p.appeler('etablissement.modifier', { etablissement: p.uuids.A1, code: '!' });
  montrer('AS : code pris « A2 »', pris);
  montrer('AS : code libre « ZZ9 »', libre);
  montrer('AS : code invalide « ! »', invalide);
  verifier('AS : même refus, que le code soit pris, libre ou invalide', JSON.stringify(pris) === JSON.stringify(libre) && JSON.stringify(libre) === JSON.stringify(invalide));
  verifier('AS : rien n\'est écrit', p.photo() === photo);
  montrer('AS : texte du refus', pris.ok ? null : p.texte(pris.refus));
  const nom = await p.appeler('etablissement.modifier', { etablissement: p.uuids.A1, nom: 'Boutique A2' });
  montrer('AS : renommer A1 du nom de A2 (« Boutique A2 » ?)', nom);
  const nomsA = simple(p.moteur().lire('etablissements', { societe_id: p.ids.A })).map((e) => e.nom);
  montrer('noms des établissements de A (moteur)', nomsA);
  const unicitesNom = p.page.SCHEMA.tables.etablissements.unicites.filter((u) => JSON.stringify(u.colonnes).includes('"nom"'));
  montrer('unicités de etablissements qui portent sur nom', unicitesNom);
  /* Avec l'accès à tous (AT) : le code pris est refusé, le libre passe */
  p.connecter('P@societe');
  await p.appeler('autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: ['societe.etablissements.gerer'] });
  p.connecter('AT@societe');
  montrer('AT : code pris « A2 »', await p.appeler('etablissement.modifier', { etablissement: p.uuids.A1, code: 'A2' }));
  bilan();
})();
