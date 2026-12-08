/* F8 · Les traces des demandes à jeton (actions_traitees_de_la_societe et actions_traitees) gardent-elles dans
   resultat_type les noms de NomsPolymorphes (« utilisateur », « etablissement ») ?
   F1 · Les variantes atteignables du rejeu de administrateur.creer (cible : le propriétaire seul, espace société). */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, simple } = require('./commun.js');
/* resultat_type est nullable dans cahier/2 (lignes 3205 et 4736) : les traces fictives sans résultat ont null (s14c). */
const NOMS = ['utilisateur', 'etablissement', null];
function sansCompte(reponse, identifiant) {
  return !JSON.stringify(reponse).includes(identifiant);
}
(async () => {
  /* F8, trace de société */
  const p = await ouvrirUnePage({ session: 'P@societe' });
  await p.appeler('compte.creer', { role: 'vendeur', etablissement: p.uuids.A1, nom: 'Trace Societe' }, { jeton: jetonNeuf() });
  await p.appeler('administrateur.creer', { nom: 'Trace Admin', tous: true }, { jeton: jetonNeuf() });
  const typesSociete = [...new Set(simple(p.moteur().lire('actions_traitees_de_la_societe')).map((l) => l.resultat_type))];
  montrer('actions_traitees_de_la_societe.resultat_type', typesSociete);
  verifier('F8 : trace de société, noms de NomsPolymorphes', typesSociete.some((t) => t !== null) && typesSociete.every((t) => NOMS.includes(t)), typesSociete);
  /* F8, trace d'établissement : le geste d'essai de jetons.test.js:315 */
  const q = await ouvrirUnePage({ session: 'V@A1' });
  q.page.GESTES.declarer('essai.jeton_d_etablissement', {
    espace: 'etablissement',
    jeton: 'etablissement',
    cible: () => null,
    action(tx, donnees, ici) {
      tx.modifier('etablissements', ici.etablissement_id, { ville: donnees.ville });
      return { type: 'etablissements', id: ici.etablissement_id };
    },
    rejouer: (tx, trace) => ({ type: 'etablissements', id: trace.resultat_id }),
  });
  const r = await q.appeler('essai.jeton_d_etablissement', { ville: 'Lyon' }, { jeton: jetonNeuf() });
  const typesEtab = [...new Set(simple(q.moteur().lire('actions_traitees')).map((l) => l.resultat_type))];
  montrer('essai.jeton_d_etablissement : réponse', r.ok);
  montrer('actions_traitees.resultat_type', typesEtab);
  verifier('F8 : trace d\'établissement, noms de NomsPolymorphes', typesEtab.some((t) => t !== null) && typesEtab.every((t) => NOMS.includes(t)), typesEtab);

  /* F1 · administrateur.creer */
  const donnees = { nom: 'Ada Rejeu', tous: false, etablissements: [] };
  for (const [cas, preparer, session, attendu] of [
    ['a. AT rejoue le jeton du propriétaire', null, 'AT@societe', 'neuve'],
    ['b. AS rejoue le jeton du propriétaire', null, 'AS@societe', 'neuve'],
    ['c. le propriétaire rejoue depuis le panneau de A1', null, 'P@A1', 'neuve'],
    ['d. le vendeur rejoue le jeton du propriétaire', null, 'V@A1', 'neuve'],
    ['e. le propriétaire rejoue après la suspension de l\'administrateur créé', 'compte.suspendre', 'P@societe', 'resultat'],
    ['f. le propriétaire rejoue après le retrait de l\'administrateur créé', 'compte.retirer', 'P@societe', 'resultat'],
  ]) {
    const s = await ouvrirUnePage({ session: 'P@societe' });
    const d = { ...donnees, etablissements: [s.uuids.A1] };
    const J = jetonNeuf();
    const premiere = await s.appeler('administrateur.creer', d, { jeton: J });
    if (preparer !== null) {
      const prep = await s.appeler(preparer, { compte: premiere.resultat.uuid });
      montrer(`${cas} · ${preparer}`, prep.ok ? 'ok' : prep.refus.cle_message);
    }
    s.connecter(session);
    const photo = s.photo();
    const rejeu = await s.appeler('administrateur.creer', d, { jeton: J });
    const photoApresRejeu = s.photo();
    let neuve = null;
    if (attendu === 'neuve') {
      neuve = await s.appeler('administrateur.creer', d, { jeton: jetonNeuf() });
    }
    montrer(`${cas} · rejeu`, rejeu.ok ? { ok: true, rejoue: rejeu.rejoue, resultat: rejeu.resultat } : rejeu.refus);
    if (attendu === 'neuve') {
      montrer(`${cas} · neuve`, neuve.ok ? { ok: true } : neuve.refus);
      verifier(`${cas} : le rejeu rend exactement la réponse de la demande neuve`, JSON.stringify(rejeu) === JSON.stringify(neuve));
      verifier(`${cas} : l'identifiant ne sort pas`, sansCompte(rejeu, premiere.resultat.identifiant));
    } else {
      verifier(`${cas} : le résultat enregistré (le propriétaire lit tous les identifiants)`, rejeu.ok && rejeu.rejoue === true && rejeu.resultat.uuid === premiere.resultat.uuid);
    }
    verifier(`${cas} : rien n'est écrit par le rejeu`, photo === photoApresRejeu);
  }
  bilan();
})();
