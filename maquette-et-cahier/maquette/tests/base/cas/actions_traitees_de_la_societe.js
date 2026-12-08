/* Cas de la table actions_traitees_de_la_societe (regles.test.js). */
'use strict';

const valeur = (ctx, v) => (typeof v === 'function' ? v(ctx) : v);
/** Une invitation de Paule dans la société A, sous un jeton neuf. */
const ligne = (ctx, surcharges = {}) => ({
  societe_id: ctx.ids.A, jeton: ctx.uuidFictif(30), action: 'equipe.inviter', user_id: ctx.ids.pA, empreinte_demande: ctx.empreinte(30), created_at: ctx.horloge.instant, ...surcharges,
});
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('actions_traitees_de_la_societe', ligne(ctx, valeur(ctx, surcharges)));

module.exports = {
  table: 'actions_traitees_de_la_societe',
  valide: (ctx) => ligne(ctx),
  regles: {
    actions_traitees_de_la_societe_pkey: {
      refusees: [{ titre: 'une action chargée avec l\'id d\'une autre', charger: (ctx) => [['actions_traitees_de_la_societe', [{ id: ctx.ids.actionSocA, ...ligne(ctx) }]]] }],
      permises: [{ titre: 'une action chargée avec un id libre', charger: (ctx) => [['actions_traitees_de_la_societe', [{ id: ctx.ids.actionSocA + 1, ...ligne(ctx) }]]] }],
    },
    actions_traitees_de_la_societe_societe_id_jeton_unique: {
      refusees: [
        { titre: 'le jeton d\'une action déjà traitée dans la société', ecrire: nouveau((c) => ({ jeton: c.uuidFictif(2) })) },
        { titre: 'le même jeton pour une autre action de la société', ecrire: nouveau((c) => ({ jeton: c.uuidFictif(2), action: 'parametres.enregistrer', empreinte_demande: c.empreinte(31) })) },
      ],
      permises: [
        { titre: 'un jeton neuf', ecrire: nouveau() },
        { titre: 'le même jeton dans une autre société', ecrire: nouveau((c) => ({ societe_id: c.ids.B, jeton: c.uuidFictif(2), user_id: c.ids.pB })) },
        { titre: 'le jeton d\'une action d\'un établissement de la société', ecrire: nouveau((c) => ({ jeton: c.uuidFictif(1) })) },
      ],
    },
    actions_traitees_de_la_societe_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.C + 100 })) }],
      permises: [{ titre: 'une société qui existe', ecrire: nouveau() }],
    },
    actions_traitees_de_la_societe_societe_id_user_id_foreign: {
      refusees: [
        { titre: 'un compte qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ user_id: c.ids.mcC + 100 })) },
        { titre: 'le compte d\'une autre société', motif: 'cible_absente', ecrire: nouveau((c) => ({ user_id: c.ids.pB })) },
        { titre: 'un membre d\'un cabinet', motif: 'cible_absente', ecrire: nouveau((c) => ({ user_id: c.ids.mcC })) },
        { titre: 'le compte d\'une autre société posé ensuite', motif: 'cible_absente', ecrire: (tx, ctx) => tx.modifier('actions_traitees_de_la_societe', ctx.ids.actionSocA, { user_id: ctx.ids.pB }) },
      ],
      permises: [
        { titre: 'un compte de la société', ecrire: nouveau() },
        { titre: 'le compte d\'une autre société dans sa société', ecrire: nouveau((c) => ({ societe_id: c.ids.B, user_id: c.ids.pB })) },
      ],
    },
  },
};
