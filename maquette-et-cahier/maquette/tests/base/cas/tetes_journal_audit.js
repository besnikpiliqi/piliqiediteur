/* Cas de la table tetes_journal_audit (regles.test.js). */
'use strict';

const valeur = (ctx, v) => (typeof v === 'function' ? v(ctx) : v);
/** La tête de la catégorie parametres de la société A. */
const ligne = (ctx, surcharges = {}) => ({ societe_id: ctx.ids.A, etablissement_id: null, categorie: 'parametres', sequence: 0, ...surcharges });
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('tetes_journal_audit', ligne(ctx, valeur(ctx, surcharges)));

module.exports = {
  table: 'tetes_journal_audit',
  valide: (ctx) => ligne(ctx),
  regles: {
    tetes_journal_audit_pkey: {
      refusees: [{ titre: 'une tête chargée avec l\'id d\'une autre', charger: (ctx) => [['tetes_journal_audit', [{ id: ctx.ids.teteSocA, ...ligne(ctx) }]]] }],
      permises: [{ titre: 'une tête chargée avec un id libre', charger: (ctx) => [['tetes_journal_audit', [{ id: ctx.ids.teteA1 + 1, ...ligne(ctx) }]]] }],
    },
    tetes_journal_audit_etablissement: {
      refusees: [{ titre: 'une seconde tête pour la même catégorie du même établissement', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, categorie: 'operations' })) }],
      permises: [
        { titre: 'la même catégorie dans un autre établissement', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A2, categorie: 'operations' })) },
        { titre: 'une autre catégorie du même établissement', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, categorie: 'acces' })) },
      ],
    },
    tetes_journal_audit_societe: {
      refusees: [{ titre: 'une seconde tête pour la même catégorie de la société', ecrire: nouveau({ categorie: 'acces' }) }],
      permises: [
        { titre: 'la même catégorie dans une autre société', ecrire: nouveau((c) => ({ societe_id: c.ids.B, categorie: 'acces' })) },
        { titre: 'la même catégorie dans un établissement de la société', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A2, categorie: 'acces' })) },
        { titre: 'une autre catégorie de la société', ecrire: nouveau() },
      ],
    },
    tetes_journal_audit_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.C + 100 })) }],
      permises: [{ titre: 'une société qui existe', ecrire: nouveau() }],
    },
    tetes_journal_audit_societe_id_etablissement_id_foreign: {
      refusees: [
        { titre: 'l\'établissement d\'une autre société', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.B1, categorie: 'operations' })) },
        { titre: 'un établissement qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.C1 + 100, categorie: 'operations' })) },
      ],
      permises: [{ titre: 'un établissement de la société', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A2, categorie: 'operations' })) }],
    },
    tetes_journal_audit_sans_suppression_delete: {
      refusees: [
        { titre: 'la suppression de la tête d\'un établissement', motif: 'suppression', ecrire: (tx, ctx) => tx.supprimer('tetes_journal_audit', ctx.ids.teteA1) },
        { titre: 'la suppression de la tête de la société', motif: 'suppression', ecrire: (tx, ctx) => tx.supprimer('tetes_journal_audit', ctx.ids.teteSocA) },
      ],
      permises: [{
        titre: 'la tête avancée d\'une entrée, qui garde la ligne',
        ecrire: (tx, ctx) => tx.modifier('tetes_journal_audit', ctx.ids.teteA1, { sequence: 2, empreinte: ctx.empreinte(3) }),
      }],
    },
    tetes_journal_audit_sans_suppression_truncate: {
      refusees: [{ titre: 'le vidage de la table', motif: 'vidage', ecrire: (tx) => tx.vider('tetes_journal_audit') }],
      permises: [{ titre: 'une insertion n\'est pas un vidage', ecrire: nouveau() }],
    },
  },
};
