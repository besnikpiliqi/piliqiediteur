/* N2 (s03 du second contrôle, adapté au catalogue scellé) · Une étape qui échoue après l'action (confirmation avec une
   clé interdite, confirmation qui lève, plume de la session qui refuse d'écrire) ne laisse aucune écriture validée
   derrière un refus « Rien n'a été modifié ». */
'use strict';
const { ouvrirUnePage, montrer, verifier, bilan, simple } = require('./commun.js');
(async () => {
  for (const [nom, confirmation] of [
    ['essai.confirmation_avec_id', () => ({ cle_message: 'confirmation.etablissement.modifier', parametres: { etablissement_id: 3001 } })],
    ['essai.confirmation_qui_leve', () => { throw new Error('défaut de la confirmation'); }],
  ]) {
    const p = await ouvrirUnePage({
      session: 'P@A1',
      avantLeScellement: (page) => page.GESTES.declarer(nom, {
        espace: 'etablissement',
        action(tx, donnees, ici) {
          tx.modifier('etablissements', ici.etablissement_id, { telephone: '01 02 03 04 05' });
          return { type: 'etablissements', id: ici.etablissement_id };
        },
        confirmation,
      }),
    });
    const photo = p.photo();
    const reponse = await p.appeler(nom, {});
    montrer(`${nom} : réponse`, reponse);
    verifier(`${nom} : refus et base inchangée`, reponse.ok === false && p.photo() === photo);
  }
  /* La plume : un stockage de l'onglet qui refuse d'écrire. */
  const stockage = (() => {
    const valeurs = new Map();
    return { getItem: (c) => (valeurs.has(c) ? valeurs.get(c) : null), setItem: () => { throw new Error('QuotaExceededError'); }, removeItem: (c) => valeurs.delete(c), valeurs };
  })();
  const p = await ouvrirUnePage({ stockage });
  const photo = p.photo();
  const reponse = await p.appeler('connexion.demonstration', { compte: p.uuids.vendA1 });
  montrer('connexion, stockage qui refuse d\'écrire : réponse', reponse);
  verifier('connexion : refus, base inchangée, aucune session', reponse.ok === false && p.photo() === photo && stockage.getItem('piliqi-session') === null);
  /* Une deuxième connexion, stockage revenu : elle passe et écrit (la file n'est pas bloquée). */
  const stockage2 = (() => {
    const valeurs = new Map();
    let refuser = true;
    return { getItem: (c) => (valeurs.has(c) ? valeurs.get(c) : null), setItem: (c, v) => { if (refuser) { throw new Error('QuotaExceededError'); } valeurs.set(c, v); }, removeItem: (c) => valeurs.delete(c), ouvrir() { refuser = false; } };
  })();
  const q = await ouvrirUnePage({ stockage: stockage2 });
  const r1 = await q.appeler('connexion.demonstration', { compte: q.uuids.vendA1 });
  stockage2.ouvrir();
  const r2 = await q.appeler('connexion.demonstration', { compte: q.uuids.vendA1 });
  verifier('après un refus de la plume, le geste suivant passe', r1.ok === false && r2.ok === true && stockage2.getItem('piliqi-session') !== null, [r1.ok, r2.ok]);
  bilan();
})();
