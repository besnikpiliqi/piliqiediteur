/* Point 3 · Une étape d'après la transaction (confirmation, vérification de la réponse, plume de la session) peut
   changer une écriture déjà validée en refus « Rien n'a été modifié ». Gestes d'essai déclarés comme le font les tests
   (jetons.test.js déclare essai.jeton_d_etablissement), sur une page neuve. */
'use strict';
const { ouvrirUnePage, montrer, verifier, bilan, simple } = require('./commun.js');
(async () => {
  for (const [nom, confirmation] of [
    ['essai.confirmation_avec_id', () => ({ cle_message: 'confirmation.etablissement.modifier', parametres: { etablissement_id: 3001 } })],
    ['essai.confirmation_qui_leve', () => { throw new Error('défaut de la confirmation'); }],
  ]) {
    const p = await ouvrirUnePage({ session: 'P@A1' });
    p.page.GESTES.declarer(nom, {
      espace: 'etablissement',
      action(tx, donnees, ici) {
        tx.modifier('etablissements', ici.etablissement_id, { telephone: '01 02 03 04 05' });
        return { type: 'etablissements', id: ici.etablissement_id };
      },
      confirmation,
    });
    const avant = simple(p.moteur().un('etablissements', p.ids.A1)).telephone;
    const reponse = await p.appeler(nom, {});
    const apres = simple(p.moteur().un('etablissements', p.ids.A1)).telephone;
    montrer(`${nom} : réponse`, reponse);
    montrer(`${nom} : texte`, reponse.ok ? null : p.texte(reponse.refus));
    montrer(`${nom} : téléphone de A1 avant → après`, [avant, apres]);
    verifier(`${nom} : une réponse de refus ne laisse aucune écriture`, reponse.ok === true || avant === apres);
  }
  /* La plume : un stockage de l'onglet qui refuse d'écrire (quota, stockage bloqué) après la connexion validée. */
  const stockage = (() => {
    const valeurs = new Map();
    return { getItem: (c) => (valeurs.has(c) ? valeurs.get(c) : null), setItem: () => { throw new Error('QuotaExceededError'); }, removeItem: (c) => valeurs.delete(c), valeurs };
  })();
  const p = await ouvrirUnePage({ stockage });
  const avant = simple(p.moteur().lire('journal_audit')).length;
  const derniereAvant = simple(p.moteur().un('users', p.ids.vendA1)).derniere_connexion_le;
  const reponse = await p.appeler('connexion.demonstration', { compte: p.uuids.vendA1 });
  montrer('connexion avec un stockage qui refuse d\'écrire : réponse', reponse);
  montrer('connexion : entrées du journal d\'audit avant → après', [avant, simple(p.moteur().lire('journal_audit')).length]);
  montrer('connexion : derniere_connexion_le avant → après', [derniereAvant, simple(p.moteur().un('users', p.ids.vendA1)).derniere_connexion_le]);
  verifier('connexion : une réponse de refus ne laisse aucune écriture', reponse.ok === true || avant === simple(p.moteur().lire('journal_audit')).length);
  bilan();
})();
