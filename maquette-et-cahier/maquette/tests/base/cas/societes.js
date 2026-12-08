/* Cas de la table societes (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));

module.exports = {
  table: 'societes',
  valide: (ctx) => ctx.societe(ctx.SIRENS.libre1, 'entreprise'),
  regles: {
    societes_statut_connu: {
      refusees: [
        { titre: 'un statut hors de la liste', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), statut: 'fermee' }) },
        { titre: 'un statut connu écrit en majuscules', ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.B, { statut: 'ACTIVE' }) },
        { titre: 'un statut vide', ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.B, { statut: '' }) },
      ],
      permises: ['active', 'suspendue', 'resiliee', 'revoquee'].map((statut) => ({
        titre: `le statut ${statut}`, ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.B, { statut }),
      })),
    },
    societes_pkey: {
      refusees: [
        { titre: 'une société chargée avec l\'id d\'une autre', charger: (ctx) => [['societes', [{ id: ctx.ids.A, ...ctx.societe(ctx.SIRENS.libre1, 'entreprise') }]]] },
      ],
      permises: [
        { titre: 'une société chargée avec un id libre', charger: (ctx) => [['societes', [{ id: ctx.ids.C + 1, ...ctx.societe(ctx.SIRENS.libre1, 'entreprise') }]]] },
      ],
    },
    societes_uuid_unique: {
      refusees: [
        { titre: 'l\'uuid d\'une autre société', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), uuid: tx.un('societes', ctx.ids.B).uuid }) },
        { titre: 'le même uuid écrit en majuscules', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), uuid: tx.un('societes', ctx.ids.B).uuid.toUpperCase() }) },
      ],
      permises: [
        { titre: 'un uuid neuf', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), uuid: '00000000-0000-4000-8000-0000000fffff' }) },
      ],
    },
    societes_siren_unique: {
      refusees: [
        { titre: 'le SIREN d\'une société active', ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.A, 'entreprise')) },
        { titre: 'le SIREN d\'un cabinet actif', ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.C, 'cabinet')) },
        {
          titre: 'le SIREN d\'une société résiliée mais pas close',
          avant: (ctx) => ecrire(ctx, (tx) => tx.modifier('societes', ctx.ids.A, { statut: 'resiliee' })),
          ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.A, 'entreprise')),
        },
      ],
      permises: [
        { titre: 'un SIREN libre', ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.libre2, 'entreprise')) },
        {
          titre: 'le SIREN d\'une inscription close',
          avant: (ctx) => ecrire(ctx, (tx) => tx.modifier('societes', ctx.ids.A, { close_le: tx.maintenant(), motif_cloture: 'abandon' })),
          ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.A, 'entreprise')),
        },
        {
          titre: 'le SIREN d\'une société révoquée',
          avant: (ctx) => ecrire(ctx, (tx) => tx.modifier('societes', ctx.ids.A, { statut: 'revoquee' })),
          ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.A, 'entreprise')),
        },
      ],
    },
    societes_types_de_charge_habituels_liste: {
      refusees: [
        { titre: 'un objet JSON', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), types_de_charge_habituels: { loyer: true } }) },
        { titre: 'une chaîne JSON', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), types_de_charge_habituels: 'loyer' }) },
      ],
      permises: [
        { titre: 'une liste vide', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), types_de_charge_habituels: [] }) },
        { titre: 'une liste d\'un type', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), types_de_charge_habituels: ['loyer'] }) },
      ],
    },
    societes_code_activite_et_nomenclature: {
      refusees: [
        { titre: 'un code sans nomenclature', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), code_activite: '47.11D' }) },
        { titre: 'une nomenclature sans code', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), nomenclature_activite: 'naf_rev2' }) },
        { titre: 'une nomenclature inconnue', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), code_activite: '47.11D', nomenclature_activite: 'naf_2008' }) },
      ],
      permises: [
        { titre: 'ni code ni nomenclature', ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.libre1, 'entreprise')) },
        { titre: 'un code de la NAF rév. 2', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), code_activite: '47.11D', nomenclature_activite: 'naf_rev2' }) },
        { titre: 'un code de la NAF 2025', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), code_activite: '47.11Y', nomenclature_activite: 'naf_2025' }) },
      ],
    },
    societes_sans_suppression_delete: {
      refusees: [
        { titre: 'supprimer une société', motif: 'suppression', ecrire: (tx, ctx) => tx.supprimer('societes', ctx.ids.A) },
        { titre: 'supprimer une société créée dans la même transaction', motif: 'suppression', ecrire: (tx, ctx) => tx.supprimer('societes', tx.inserer('societes', ctx.societe(ctx.SIRENS.libre1, 'entreprise')).id) },
      ],
      permises: [
        { titre: 'modifier une société', ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.A, { raison_sociale: 'Ardent et fils' }) },
      ],
    },
    societes_sans_suppression_truncate: {
      sans_refus: 'vidage_d_une_table_visee',
      permises: [
        { titre: 'créer une société', ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.libre1, 'entreprise')) },
      ],
    },
    societes_type_d_activite_connu_et_fixe: {
      refusees: [
        { titre: 'un type inconnu', motif: 'type_inconnu', ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.libre1, 'association')) },
        { titre: 'un type écrit en majuscules', motif: 'type_inconnu', ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.libre1, 'Entreprise')) },
        { titre: 'une entreprise qui devient cabinet', motif: 'type_change', ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.A, { type_activite: 'cabinet' }) },
        { titre: 'un cabinet qui devient entreprise', motif: 'type_change', ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.C, { type_activite: 'entreprise' }) },
      ],
      permises: [
        { titre: 'une entreprise', ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.libre1, 'entreprise')) },
        { titre: 'un cabinet', ecrire: (tx, ctx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.libre1, 'cabinet')) },
        { titre: 'une modification qui garde le type', ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.C, { type_activite: 'cabinet', raison_sociale: 'Cabinet Claire' }) },
      ],
    },
    societes_verification_conservee_jusqu_au_figee: {
      refusees: [
        { titre: 'la date posée sur une société active', motif: 'pose', parametres: { colonne: 'verification_conservee_jusqu_au' }, ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.A, { verification_conservee_jusqu_au: '2032-12-03T00:00:00.000Z' }) },
        { titre: 'une société active créée avec la date', motif: 'pose', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), verification_conservee_jusqu_au: '2032-12-03T00:00:00.000Z' }) },
        {
          titre: 'la date changée une fois posée',
          motif: 'changement',
          avant: (ctx) => ecrire(ctx, (tx) => tx.modifier('societes', ctx.ids.A, { statut: 'revoquee', verification_conservee_jusqu_au: '2032-12-03T00:00:00.000Z' })),
          ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.A, { verification_conservee_jusqu_au: '2032-12-03T00:00:00.001Z' }),
        },
        {
          titre: 'la date effacée une fois posée',
          motif: 'effacement',
          avant: (ctx) => ecrire(ctx, (tx) => tx.modifier('societes', ctx.ids.A, { statut: 'resiliee', verification_conservee_jusqu_au: '2032-12-03T00:00:00.000Z' })),
          ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.A, { verification_conservee_jusqu_au: null }),
        },
      ],
      permises: [
        { titre: 'la date posée sur une société résiliée', ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.A, { statut: 'resiliee', verification_conservee_jusqu_au: '2032-12-03T00:00:00.000Z' }) },
        { titre: 'une société révoquée créée avec la date', ecrire: (tx, ctx) => tx.inserer('societes', { ...ctx.societe(ctx.SIRENS.libre1, 'entreprise'), statut: 'revoquee', verification_conservee_jusqu_au: '2032-12-03T00:00:00.000Z' }) },
        {
          titre: 'la même date réécrite',
          avant: (ctx) => ecrire(ctx, (tx) => tx.modifier('societes', ctx.ids.A, { statut: 'resiliee', verification_conservee_jusqu_au: '2032-12-03T00:00:00.000Z' })),
          ecrire: (tx, ctx) => tx.modifier('societes', ctx.ids.A, { verification_conservee_jusqu_au: '2032-12-03T00:00Z', raison_sociale: 'Ardent (résiliée)' }),
        },
      ],
    },
  },
};
