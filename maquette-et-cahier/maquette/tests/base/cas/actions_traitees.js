/* Cas de la table actions_traitees (regles.test.js). */
'use strict';

const valeur = (ctx, v) => (typeof v === 'function' ? v(ctx) : v);
/** Une vente de Vera à A1, sous un jeton neuf. */
const ligne = (ctx, surcharges = {}) => ({
  societe_id: ctx.ids.A, etablissement_id: ctx.ids.A1, jeton: ctx.uuidFictif(20), action: 'vente', user_id: ctx.ids.vendA1, empreinte_demande: ctx.empreinte(20), created_at: ctx.horloge.instant, ...surcharges,
});
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('actions_traitees', ligne(ctx, valeur(ctx, surcharges)));

module.exports = {
  table: 'actions_traitees',
  valide: (ctx) => ligne(ctx),
  regles: {
    actions_traitees_pkey: {
      refusees: [{ titre: 'une action chargée avec l\'id d\'une autre', charger: (ctx) => [['actions_traitees', [{ id: ctx.ids.actionA1, ...ligne(ctx) }]]] }],
      permises: [{ titre: 'une action chargée avec un id libre', charger: (ctx) => [['actions_traitees', [{ id: ctx.ids.actionA1 + 1, ...ligne(ctx) }]]] }],
    },
    actions_traitees_etablissement_id_jeton_unique: {
      refusees: [
        { titre: 'le jeton d\'une action déjà traitée dans l\'établissement', ecrire: nouveau((c) => ({ jeton: c.uuidFictif(1) })) },
        { titre: 'le même jeton pour une autre action dans l\'établissement', ecrire: nouveau((c) => ({ jeton: c.uuidFictif(1), action: 'paiement', empreinte_demande: c.empreinte(21) })) },
      ],
      permises: [
        { titre: 'un jeton neuf', ecrire: nouveau() },
        { titre: 'le même jeton dans un autre établissement de la société', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A2, jeton: c.uuidFictif(1) })) },
        { titre: 'le même jeton dans un établissement d\'une autre société', ecrire: nouveau((c) => ({ societe_id: c.ids.B, etablissement_id: c.ids.B1, jeton: c.uuidFictif(1), user_id: c.ids.vendB1 })) },
      ],
    },
    actions_traitees_societe_id_etablissement_id_foreign: {
      refusees: [
        { titre: 'l\'établissement d\'une autre société', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.B1 })) },
        { titre: 'un établissement qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.C1 + 100 })) },
        { titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.C + 100 })) },
      ],
      permises: [
        { titre: 'un établissement de la société', ecrire: nouveau() },
        { titre: 'un autre établissement de la société', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A2 })) },
      ],
    },
    actions_traitees_societe_id_user_id_foreign: {
      refusees: [
        { titre: 'un compte qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ user_id: c.ids.mcC + 100 })) },
        { titre: 'le compte d\'une autre société', motif: 'cible_absente', ecrire: nouveau((c) => ({ user_id: c.ids.vendB1 })) },
        { titre: 'un membre d\'un cabinet', motif: 'cible_absente', ecrire: nouveau((c) => ({ user_id: c.ids.mcC })) },
      ],
      permises: [
        { titre: 'un compte de la société', ecrire: nouveau() },
        { titre: 'le compte d\'une autre société dans son établissement', ecrire: nouveau((c) => ({ societe_id: c.ids.B, etablissement_id: c.ids.B1, user_id: c.ids.vendB1 })) },
      ],
    },
  },
};
