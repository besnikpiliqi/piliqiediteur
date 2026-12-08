/* Cas de la table periodes_activite (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
const valeur = (ctx, v) => (typeof v === 'function' ? v(ctx) : v);
/** La première période d'activité de A2. */
const ligne = (ctx, surcharges = {}) => ({
  societe_id: ctx.ids.A, etablissement_id: ctx.ids.A2, debut: '2027-12-01T00:00:00.000Z', ouverte_par: ctx.ids.pA, ouverte_par_nom: 'Paule Ardent', ...surcharges,
});
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('periodes_activite', ligne(ctx, valeur(ctx, surcharges)));
const fermerLaPeriodeDeA1 = (ctx) => ecrire(ctx, (tx) => tx.modifier('periodes_activite', ctx.ids.periodeA1, {
  fin: '2027-12-02T23:00:00.000Z', motif_fin: 'fermeture', fermee_par: ctx.ids.pA, fermee_par_nom: 'Paule Ardent',
}));

module.exports = {
  table: 'periodes_activite',
  valide: (ctx) => ligne(ctx),
  regles: {
    periodes_activite_pkey: {
      refusees: [{ titre: 'une période chargée avec l\'id d\'une autre', charger: (ctx) => [['periodes_activite', [{ id: ctx.ids.periodeA1, ...ligne(ctx) }]]] }],
      permises: [{ titre: 'une période chargée avec un id libre', charger: (ctx) => [['periodes_activite', [{ id: ctx.ids.periodeA1 + 1, ...ligne(ctx) }]]] }],
    },
    periodes_activite_une_ouverte: {
      refusees: [{ titre: 'une seconde période ouverte dans le même établissement', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1 })) }],
      permises: [
        { titre: 'une période ouverte dans un autre établissement', ecrire: nouveau() },
        { titre: 'une période déjà fermée dans le même établissement', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, debut: '2026-01-01T00:00:00.000Z', fin: '2026-12-31T23:00:00.000Z' })) },
        { titre: 'une nouvelle période une fois la précédente fermée', avant: fermerLaPeriodeDeA1, ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, debut: '2027-12-03T00:00:00.000Z' })) },
      ],
    },
    periodes_activite_societe_id_etablissement_id_foreign: {
      refusees: [
        { titre: 'l\'établissement d\'une autre société', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.B1 })) },
        { titre: 'un établissement qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.C1 + 100 })) },
        { titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.C + 100, ouverte_par: null, ouverte_par_nom: null })) },
        { titre: 'la société changée après coup', motif: 'cible_absente', ecrire: (tx, ctx) => tx.modifier('periodes_activite', ctx.ids.periodeA1, { societe_id: ctx.ids.B, ouverte_par: null }) },
      ],
      permises: [
        { titre: 'un établissement de la société', ecrire: nouveau() },
        { titre: 'un établissement d\'une autre société, avec sa société et son compte', ecrire: nouveau((c) => ({ societe_id: c.ids.B, etablissement_id: c.ids.B1, ouverte_par: c.ids.pB, ouverte_par_nom: 'Bruno Bel' })) },
      ],
    },
    periodes_activite_societe_id_ouverte_par_foreign: {
      refusees: [
        { titre: 'ouverte par le propriétaire d\'une autre société', motif: 'cible_absente', ecrire: nouveau((c) => ({ ouverte_par: c.ids.pB })) },
        { titre: 'ouverte par un membre d\'un cabinet', motif: 'cible_absente', ecrire: nouveau((c) => ({ ouverte_par: c.ids.mcC })) },
        { titre: 'ouverte par un compte qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ ouverte_par: c.ids.mcC + 100 })) },
      ],
      permises: [
        { titre: 'ouverte par le propriétaire', ecrire: nouveau() },
        { titre: 'ouverte sans compte (une ouverture automatique)', ecrire: nouveau({ ouverte_par: null, ouverte_par_nom: null }) },
      ],
    },
    periodes_activite_societe_id_fermee_par_foreign: {
      refusees: [
        { titre: 'fermée par un compte qui n\'existe pas', motif: 'cible_absente', ecrire: (tx, ctx) => tx.modifier('periodes_activite', ctx.ids.periodeA1, { fin: '2027-12-02T23:00:00.000Z', fermee_par: ctx.ids.mcC + 100 }) },
        { titre: 'fermée par le propriétaire d\'une autre société', motif: 'cible_absente', ecrire: (tx, ctx) => tx.modifier('periodes_activite', ctx.ids.periodeA1, { fin: '2027-12-02T23:00:00.000Z', fermee_par: ctx.ids.pB }) },
      ],
      permises: [{ titre: 'fermée par le propriétaire', ecrire: (tx, ctx) => tx.modifier('periodes_activite', ctx.ids.periodeA1, { fin: '2027-12-02T23:00:00.000Z', fermee_par: ctx.ids.pA }) }],
    },
    periodes_activite_sans_suppression_delete: {
      refusees: [
        { titre: 'la suppression de la période ouverte', motif: 'suppression', ecrire: (tx, ctx) => tx.supprimer('periodes_activite', ctx.ids.periodeA1) },
        { titre: 'la suppression d\'une période fermée', motif: 'suppression', avant: fermerLaPeriodeDeA1, ecrire: (tx, ctx) => tx.supprimer('periodes_activite', ctx.ids.periodeA1) },
      ],
      permises: [{ titre: 'la fermeture, qui garde la ligne', ecrire: (tx, ctx) => tx.modifier('periodes_activite', ctx.ids.periodeA1, { fin: '2027-12-02T23:00:00.000Z' }) }],
    },
    periodes_activite_sans_suppression_truncate: {
      refusees: [{ titre: 'le vidage de la table', motif: 'vidage', ecrire: (tx) => tx.vider('periodes_activite') }],
      permises: [{ titre: 'une insertion n\'est pas un vidage', ecrire: nouveau() }],
    },
  },
};
