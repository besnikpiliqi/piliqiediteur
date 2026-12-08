/* Cas de la table traces_audit (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
const valeur = (ctx, v) => (typeof v === 'function' ? v(ctx) : v);
/** La trace de l'entrée jA1, qui n'en a pas encore. */
const ligne = (ctx, surcharges = {}) => ({
  entree_audit_id: ctx.ids.jA1, societe_id: ctx.ids.A, ip: '192.0.2.11', agent_utilisateur: 'Navigateur', expire_le: '2028-12-03T08:12:00.000Z', created_at: ctx.horloge.instant, ...surcharges,
});
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('traces_audit', ligne(ctx, valeur(ctx, surcharges)));
/** La trace de jA1 qui expire à `expireLe`. */
const traceQuiExpire = (expireLe) => (ctx) => ecrire(ctx, nouveau({ expire_le: expireLe }));
const supprimerLaTraceDeA1 = (tx, ctx) => tx.supprimer('traces_audit', ctx.ids.jA1);

module.exports = {
  table: 'traces_audit',
  valide: (ctx) => ligne(ctx),
  regles: {
    traces_audit_pkey: {
      refusees: [{ titre: 'une seconde trace pour la même entrée', ecrire: nouveau((c) => ({ entree_audit_id: c.ids.jSocA })) }],
      permises: [{ titre: 'la trace d\'une entrée qui n\'en a pas', ecrire: nouveau() }],
    },
    traces_audit_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.C + 100 })) }],
      permises: [{ titre: 'la société de l\'entrée', ecrire: nouveau() }],
    },
    traces_audit_societe_id_entree_audit_id_foreign: {
      refusees: [
        { titre: 'l\'entrée d\'une autre société', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.B })) },
        { titre: 'une entrée qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ entree_audit_id: c.ids.jSocB + 100 })) },
        {
          titre: 'la suppression d\'une entrée expirée qui a encore sa trace',
          motif: 'ligne_visee',
          avant: (ctx) => ecrire(ctx, (tx) => tx.inserer('traces_audit', ligne(ctx, { entree_audit_id: ctx.ids.jExpireA, expire_le: '2027-12-01T00:00:00.000Z' }))),
          ecrire: (tx, ctx) => tx.supprimer('journal_audit', ctx.ids.jExpireA),
        },
      ],
      permises: [
        { titre: 'une entrée de la société', ecrire: nouveau() },
        {
          titre: 'la suppression d\'une entrée expirée après celle de sa trace',
          avant: (ctx) => ecrire(ctx, (tx) => tx.inserer('traces_audit', ligne(ctx, { entree_audit_id: ctx.ids.jExpireA, expire_le: '2027-12-01T00:00:00.000Z' }))),
          ecrire: (tx, ctx) => { tx.supprimer('traces_audit', ctx.ids.jExpireA); tx.supprimer('journal_audit', ctx.ids.jExpireA); },
        },
      ],
    },
    traces_audit_effacement_apres_expiration_delete: {
      refusees: [
        { titre: 'une trace qui n\'a pas expiré', motif: 'avant_expiration', ecrire: (tx, ctx) => tx.supprimer('traces_audit', ctx.ids.jSocA) },
        { titre: 'une trace qui expire une milliseconde après maintenant', motif: 'avant_expiration', avant: traceQuiExpire('2027-12-03T08:12:00.001Z'), ecrire: supprimerLaTraceDeA1 },
      ],
      permises: [
        { titre: 'une trace qui expire à cet instant', avant: traceQuiExpire('2027-12-03T08:12:00.000Z'), ecrire: supprimerLaTraceDeA1 },
        { titre: 'une trace expirée', avant: traceQuiExpire('2027-12-01T00:00:00.000Z'), ecrire: supprimerLaTraceDeA1 },
      ],
    },
    traces_audit_effacement_apres_expiration_truncate: {
      refusees: [{ titre: 'le vidage de la table', motif: 'vidage', ecrire: (tx) => tx.vider('traces_audit') }],
      permises: [{ titre: 'une insertion n\'est pas un vidage', ecrire: nouveau() }],
    },
    traces_audit_effacement_apres_expiration_update: {
      refusees: [
        { titre: 'une trace modifiée', motif: 'modification', ecrire: (tx, ctx) => tx.modifier('traces_audit', ctx.ids.jSocA, { ip: '192.0.2.99' }) },
        { titre: 'l\'expiration d\'une trace avancée', motif: 'modification', ecrire: (tx, ctx) => tx.modifier('traces_audit', ctx.ids.jSocA, { expire_le: '2027-12-01T00:00:00.000Z' }) },
      ],
      permises: [{ titre: 'une insertion n\'est pas une modification', ecrire: nouveau() }],
    },
  },
};
