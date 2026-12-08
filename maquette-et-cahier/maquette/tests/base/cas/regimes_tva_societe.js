/* Cas de la table regimes_tva_societe (regles.test.js). */
'use strict';

function regime(ctx, surcharges = {}) {
  return {
    societe_id: ctx.ids.A, regime: 'franchise_en_base', date_effet: '2028-01-01', saisi_par: ctx.ids.pA,
    saisi_par_nom: 'Paule Ardent', created_at: ctx.horloge.instant, ...surcharges,
  };
}

const inserer = (surcharges) => (tx, ctx) => tx.inserer('regimes_tva_societe', regime(ctx, typeof surcharges === 'function' ? surcharges(ctx) : surcharges));

module.exports = {
  table: 'regimes_tva_societe',
  valide: (ctx) => regime(ctx),
  regles: {
    regimes_tva_societe_pkey: {
      refusees: [{ titre: 'un régime chargé avec l\'id d\'un autre', charger: (ctx) => [['regimes_tva_societe', [{ id: ctx.ids.regimeA, ...regime(ctx) }]]] }],
      permises: [{ titre: 'un régime chargé avec un id libre', charger: (ctx) => [['regimes_tva_societe', [{ id: ctx.ids.regimeA + 1, ...regime(ctx) }]]] }],
    },
    regimes_tva_societe_societe_id_id_unique: {
      sans_refus: 'unicite_impliquee_par_la_cle_primaire',
      permises: [{ titre: 'un nouveau régime', ecrire: inserer({}) }],
    },
    regimes_tva_societe_societe_id_date_effet_unique: {
      refusees: [{ titre: 'deux régimes de la société au même jour', ecrire: inserer({ date_effet: '2027-01-01' }) }],
      permises: [
        { titre: 'le lendemain', ecrire: inserer({ date_effet: '2027-01-02' }) },
        { titre: 'le même jour dans une autre société', ecrire: inserer((ctx) => ({ societe_id: ctx.ids.B, saisi_par: ctx.ids.pB, saisi_par_nom: 'Bruno Bel', date_effet: '2027-01-01' })) },
      ],
    },
    regimes_tva_societe_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: inserer((ctx) => ({ societe_id: ctx.ids.C + 100 })) }],
      permises: [{ titre: 'une autre société, saisi par son propriétaire', ecrire: inserer((ctx) => ({ societe_id: ctx.ids.B, saisi_par: ctx.ids.pB })) }],
    },
    regimes_tva_societe_societe_id_saisi_par_foreign: {
      refusees: [
        { titre: 'saisi par le compte d\'une autre société', motif: 'cible_absente', ecrire: inserer((ctx) => ({ saisi_par: ctx.ids.pB })) },
        { titre: 'saisi par un compte du cabinet', motif: 'cible_absente', ecrire: inserer((ctx) => ({ saisi_par: ctx.ids.pC })) },
        { titre: 'saisi par un compte qui n\'existe pas', motif: 'cible_absente', ecrire: inserer((ctx) => ({ saisi_par: ctx.ids.mcC + 100 })) },
      ],
      permises: [{ titre: 'saisi par un administrateur de la société', ecrire: inserer((ctx) => ({ saisi_par: ctx.ids.adminTousA })) }],
    },
    regimes_tva_societe_regime_connu: {
      refusees: [
        { titre: 'un régime inconnu', ecrire: inserer({ regime: 'reel_simplifie' }) },
        { titre: 'un régime écrit en majuscules', ecrire: inserer({ regime: 'FRANCHISE_EN_BASE' }) },
      ],
      permises: [
        { titre: 'la franchise en base', ecrire: inserer({ regime: 'franchise_en_base' }) },
        { titre: 'le régime simplifié agricole', ecrire: inserer({ regime: 'simplifie_agricole' }) },
        { titre: 'le remboursement forfaitaire agricole', ecrire: inserer({ regime: 'remboursement_forfaitaire_agricole' }) },
        { titre: 'l\'activité exonérée', ecrire: inserer({ regime: 'activite_exoneree' }) },
        { titre: 'le réel normal, trimestriel', ecrire: inserer({ regime: 'reel_normal', rythme_ca3: 'trimestriel' }) },
      ],
    },
    regimes_tva_societe_rythme_du_reel: {
      refusees: [
        { titre: 'le réel normal sans rythme', ecrire: inserer({ regime: 'reel_normal', rythme_ca3: null }) },
        { titre: 'le réel normal annuel', ecrire: inserer({ regime: 'reel_normal', rythme_ca3: 'annuel' }) },
        { titre: 'un rythme hors du réel normal', ecrire: inserer({ regime: 'franchise_en_base', rythme_ca3: 'mensuel' }) },
      ],
      permises: [
        { titre: 'le réel normal mensuel', ecrire: inserer({ regime: 'reel_normal', rythme_ca3: 'mensuel' }) },
        { titre: 'la franchise sans rythme', ecrire: inserer({ regime: 'franchise_en_base', rythme_ca3: null }) },
      ],
    },
    regimes_tva_societe_debits_au_reel: {
      refusees: [
        { titre: 'l\'option sur les débits en franchise', ecrire: inserer({ regime: 'franchise_en_base', option_debits: true }) },
        { titre: 'l\'option sur les débits en activité exonérée', ecrire: inserer({ regime: 'activite_exoneree', option_debits: true }) },
      ],
      permises: [
        { titre: 'l\'option au réel normal', ecrire: inserer({ regime: 'reel_normal', rythme_ca3: 'mensuel', option_debits: true }) },
        { titre: 'l\'option au simplifié agricole', ecrire: inserer({ regime: 'simplifie_agricole', option_debits: true }) },
        { titre: 'sans l\'option en franchise', ecrire: inserer({ regime: 'franchise_en_base', option_debits: false }) },
      ],
    },
    regimes_tva_societe_ajout_seul_delete: {
      refusees: [{ titre: 'supprimer un régime', motif: 'suppression', ecrire: (tx, ctx) => tx.supprimer('regimes_tva_societe', ctx.ids.regimeA) }],
      permises: [{ titre: 'ajouter un régime daté', ecrire: inserer({}) }],
    },
    regimes_tva_societe_ajout_seul_update: {
      refusees: [
        { titre: 'changer le régime', motif: 'modification', ecrire: (tx, ctx) => tx.modifier('regimes_tva_societe', ctx.ids.regimeA, { regime: 'franchise_en_base', rythme_ca3: null }) },
        { titre: 'réécrire le motif', motif: 'modification', ecrire: (tx, ctx) => tx.modifier('regimes_tva_societe', ctx.ids.regimeA, { motif: 'correction' }) },
      ],
      permises: [{ titre: 'ajouter un régime daté', ecrire: inserer({}) }],
    },
    regimes_tva_societe_ajout_seul_truncate: {
      refusees: [{ titre: 'vider la table', motif: 'vidage', ecrire: (tx) => tx.vider('regimes_tva_societe') }],
      permises: [{ titre: 'ajouter un régime daté', ecrire: inserer({}) }],
    },
  },
};
