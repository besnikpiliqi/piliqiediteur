/* Cas de la table sirets_etablissements (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
const valeur = (ctx, v) => (typeof v === 'function' ? v(ctx) : v);
/** La réservation du SIRET d'un établissement de A qui n'en a pas encore (A2). */
const ligne = (ctx, surcharges = {}) => ({
  societe_id: ctx.ids.A, etablissement_id: ctx.ids.A2, siret: ctx.SIRETS.A2, reserve_le: ctx.horloge.instant, ...surcharges,
});
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('sirets_etablissements', ligne(ctx, valeur(ctx, surcharges)));
const modifier = (cle, valeurs) => (tx, ctx) => tx.modifier('sirets_etablissements', ctx.ids[cle], valeur(ctx, valeurs));

module.exports = {
  table: 'sirets_etablissements',
  valide: (ctx) => ligne(ctx),
  regles: {
    sirets_etablissements_pkey: {
      refusees: [{ titre: 'une réservation chargée avec l\'id d\'une autre', charger: (ctx) => [['sirets_etablissements', [{ id: ctx.ids.siretA1, ...ligne(ctx) }]]] }],
      permises: [{ titre: 'une réservation chargée avec un id libre', charger: (ctx) => [['sirets_etablissements', [{ id: ctx.ids.siretB1 + 1, ...ligne(ctx) }]]] }],
    },
    sirets_etablissements_siret_reserve: {
      refusees: [
        { titre: 'le SIRET réservé par une autre société (unique dans tout le logiciel)', ecrire: (tx, ctx) => tx.inserer('sirets_etablissements', ligne(ctx, { societe_id: ctx.ids.C, etablissement_id: ctx.ids.C1, siret: ctx.SIRETS.A1 })) },
        { titre: 'le SIRET réservé par un autre établissement de la société', ecrire: nouveau((c) => ({ siret: c.SIRETS.A1 })) },
        {
          titre: 'le SIRET seulement retiré, pas libéré',
          avant: (ctx) => ecrire(ctx, modifier('siretA1', (c) => ({ retire_le: c.horloge.instant }))),
          ecrire: (tx, ctx) => tx.inserer('sirets_etablissements', ligne(ctx, { societe_id: ctx.ids.C, etablissement_id: ctx.ids.C1, siret: ctx.SIRETS.A1 })),
        },
      ],
      permises: [
        {
          titre: 'le SIRET libéré par une autre société',
          avant: (ctx) => ecrire(ctx, modifier('siretA1', (c) => ({ libere_le: c.horloge.instant, motif_liberation: 'Cessation de l\'établissement' }))),
          ecrire: (tx, ctx) => tx.inserer('sirets_etablissements', ligne(ctx, { societe_id: ctx.ids.C, etablissement_id: ctx.ids.C1, siret: ctx.SIRETS.A1 })),
        },
        { titre: 'une réservation déjà libérée du même SIRET', ecrire: nouveau((c) => ({ siret: c.SIRETS.A1, libere_le: c.horloge.instant })) },
        { titre: 'un SIRET libre', ecrire: nouveau() },
      ],
    },
    sirets_etablissements_un_actuel: {
      refusees: [{ titre: 'un second SIRET actuel pour le même établissement', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, siret: c.SIRETS.libreA1 })) }],
      permises: [
        {
          titre: 'un nouveau SIRET une fois l\'ancien retiré',
          avant: (ctx) => ecrire(ctx, modifier('siretA1', (c) => ({ retire_le: c.horloge.instant }))),
          ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, siret: c.SIRETS.libreA1 })),
        },
        { titre: 'un ancien SIRET déjà retiré du même établissement', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, siret: c.SIRETS.libreA1, retire_le: c.horloge.instant })) },
        { titre: 'le SIRET actuel d\'un autre établissement', ecrire: nouveau() },
      ],
    },
    sirets_etablissements_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.C + 100 })) }],
      permises: [{ titre: 'la société de l\'établissement', ecrire: nouveau() }],
    },
    sirets_etablissements_societe_id_etablissement_id_foreign: {
      refusees: [
        { titre: 'l\'établissement d\'une autre société (C1, encore sans SIRET réservé)', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.C1, siret: c.SIRETS.libreA1 })) },
        { titre: 'un établissement qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.C1 + 100, siret: c.SIRETS.libreA1 })) },
      ],
      permises: [{ titre: 'un établissement de la société', ecrire: nouveau() }],
    },
    sirets_etablissements_sans_suppression_delete: {
      refusees: [
        { titre: 'la suppression d\'une réservation', motif: 'suppression', ecrire: (tx, ctx) => tx.supprimer('sirets_etablissements', ctx.ids.siretA1) },
        {
          titre: 'la suppression d\'une réservation libérée',
          motif: 'suppression',
          avant: (ctx) => ecrire(ctx, modifier('siretA1', (c) => ({ libere_le: c.horloge.instant }))),
          ecrire: (tx, ctx) => tx.supprimer('sirets_etablissements', ctx.ids.siretA1),
        },
      ],
      permises: [{ titre: 'le retrait, qui garde la ligne', ecrire: modifier('siretA1', (c) => ({ retire_le: c.horloge.instant })) }],
    },
    sirets_etablissements_sans_suppression_truncate: {
      refusees: [{ titre: 'le vidage de la table', motif: 'vidage', ecrire: (tx) => tx.vider('sirets_etablissements') }],
      permises: [{ titre: 'une insertion n\'est pas un vidage', ecrire: nouveau() }],
    },
  },
};
