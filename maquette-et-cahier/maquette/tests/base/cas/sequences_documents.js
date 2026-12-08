/* Cas de la table sequences_documents (regles.test.js). */
'use strict';

const ligne = (ctx, surcharges = {}) => ({ etablissement_id: ctx.ids.A1, type_document: 'avoir', period_key: '2027', prefixe: 'AV2027-', ...surcharges });
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('sequences_documents', ligne(ctx, typeof surcharges === 'function' ? surcharges(ctx) : surcharges));

module.exports = {
  table: 'sequences_documents',
  valide: (ctx) => ligne(ctx),
  regles: {
    sequences_documents_pkey: {
      refusees: [{ titre: 'une séquence chargée avec l\'id d\'une autre', charger: (ctx) => [['sequences_documents', [{ id: ctx.ids.sequenceA1, ...ligne(ctx) }]]] }],
      permises: [{ titre: 'une séquence chargée avec un id libre', charger: (ctx) => [['sequences_documents', [{ id: ctx.ids.sequenceProduitA2 + 1, ...ligne(ctx) }]]] }],
    },
    sequences_documents_unique: {
      refusees: [
        { titre: 'la même séquence dans le même établissement', ecrire: nouveau({ type_document: 'facture', prefixe: 'FA-' }) },
        { titre: 'une séquence sans période déjà ouverte (période vide par défaut)', ecrire: (tx, ctx) => tx.inserer('sequences_documents', { etablissement_id: ctx.ids.A2, type_document: 'produit' }) },
        { titre: 'une séquence sans période déjà ouverte (période vide écrite)', ecrire: (tx, ctx) => tx.inserer('sequences_documents', { etablissement_id: ctx.ids.A2, type_document: 'produit', period_key: '' }) },
      ],
      permises: [
        { titre: 'le même type pour une autre période', ecrire: nouveau({ type_document: 'facture', period_key: '2028', prefixe: 'F2028-' }) },
        { titre: 'le même type et la même période dans un autre établissement de la société', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A2, type_document: 'facture' })) },
        { titre: 'le même type et la même période dans un établissement d\'une autre société', ecrire: nouveau((c) => ({ etablissement_id: c.ids.B1, type_document: 'facture' })) },
        { titre: 'un autre type pour la même période', ecrire: nouveau() },
      ],
    },
    sequences_documents_etablissement_id_foreign: {
      refusees: [{ titre: 'un établissement qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.C1 + 100 })) }],
      permises: [{ titre: 'un établissement qui existe', ecrire: nouveau() }],
    },
  },
};
