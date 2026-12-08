/* Cas de la table etablissements (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.A, 'A3', ctx.SIRETS.libreA1, typeof surcharges === 'function' ? surcharges(ctx) : surcharges));
const modifier = (cle, valeurs) => (tx, ctx) => tx.modifier('etablissements', ctx.ids[cle], valeurs);

/** Retire les autorisations d'articles des affectations de A1 (le livre de police d'Agnès, produit.view de Vera). */
function sansArticlesDansA1(ctx) {
  ecrire(ctx, (tx) => {
    tx.supprimer('autorisations_affectations', { affectation_id: ctx.ids.affAdminSelA, autorisation: 'livre_police.inscrire' });
    tx.supprimer('autorisations_affectations', { affectation_id: ctx.ids.affVendA1, autorisation: 'produit.view' });
  });
}

module.exports = {
  table: 'etablissements',
  valide: (ctx) => ctx.etablissement(ctx.ids.A, 'A3', ctx.SIRETS.libreA1),
  regles: {
    etablissements_statut_connu: {
      refusees: [
        { titre: 'un statut hors de la liste', ecrire: nouveau({ statut: 'ouvert' }) },
        { titre: 'un statut connu écrit en majuscules', ecrire: modifier('A2', { statut: 'ACTIF' }) },
        { titre: 'un statut vide', ecrire: modifier('A2', { statut: '' }) },
      ],
      permises: [
        { titre: 'le statut actif', ecrire: nouveau({ statut: 'actif' }) },
        { titre: 'le statut suspendu', ecrire: modifier('A2', { statut: 'suspendu' }) },
        { titre: 'le statut fermé, avec son motif', ecrire: modifier('A2', { statut: 'ferme', motif_fermeture: 'cessation' }) },
      ],
    },
    etablissements_motif_fermeture_connu: {
      refusees: [
        { titre: 'un motif hors de la liste', ecrire: modifier('A2', { statut: 'ferme', motif_fermeture: 'faillite' }) },
        { titre: 'un motif connu écrit en majuscules', ecrire: modifier('A2', { statut: 'ferme', motif_fermeture: 'CESSION' }) },
        { titre: 'un motif vide', ecrire: modifier('A2', { statut: 'ferme', motif_fermeture: '' }) },
      ],
      permises: [
        { titre: 'sans motif', ecrire: nouveau({ motif_fermeture: null }) },
        ...['temporaire', 'cessation', 'cession'].map((motif) => ({
          titre: `le motif ${motif}`, ecrire: modifier('A2', { statut: 'ferme', motif_fermeture: motif }),
        })),
      ],
    },
    etablissements_pkey: {
      refusees: [{ titre: 'un établissement chargé avec l\'id d\'un autre', charger: (ctx) => [['etablissements', [{ id: ctx.ids.A1, ...ctx.etablissement(ctx.ids.A, 'A3', ctx.SIRETS.libreA1) }]]] }],
      permises: [{ titre: 'un établissement chargé avec un id libre', charger: (ctx) => [['etablissements', [{ id: ctx.ids.C1 + 1, ...ctx.etablissement(ctx.ids.A, 'A3', ctx.SIRETS.libreA1) }]]] }],
    },
    etablissements_uuid_unique: {
      refusees: [
        { titre: 'l\'uuid d\'un établissement d\'une autre société', ecrire: (tx, ctx) => nouveau({ uuid: tx.un('etablissements', ctx.ids.B1).uuid })(tx, ctx) },
      ],
      permises: [{ titre: 'un uuid neuf', ecrire: nouveau({ uuid: '00000000-0000-4000-8000-0000000eeeee' }) }],
    },
    etablissements_societe_id_code_unique: {
      refusees: [{ titre: 'le code d\'un autre établissement de la société', ecrire: (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.A, 'A1', ctx.SIRETS.libreA1)) }],
      permises: [
        { titre: 'le même code en minuscules', ecrire: (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.A, 'a1', ctx.SIRETS.libreA1)) },
        { titre: 'le même code dans une autre société', ecrire: (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.B, 'A1', '10000000200021')) },
      ],
    },
    etablissements_societe_id_id_unique: {
      sans_refus: 'unicite_impliquee_par_la_cle_primaire',
      permises: [{ titre: 'un nouvel établissement', ecrire: nouveau() }],
    },
    etablissements_un_principal_par_societe: {
      refusees: [{ titre: 'un second établissement principal', ecrire: nouveau({ est_etablissement_principal: true }) }],
      permises: [
        { titre: 'un établissement qui n\'est pas le principal', ecrire: nouveau({ est_etablissement_principal: false }) },
        {
          titre: 'un nouveau principal une fois l\'ancien déchargé',
          avant: (ctx) => ecrire(ctx, modifier('A1', { est_etablissement_principal: false })),
          ecrire: nouveau({ est_etablissement_principal: true }),
        },
      ],
    },
    etablissements_siret_par_societe: {
      refusees: [{ titre: 'le SIRET d\'un autre établissement de la société', ecrire: (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.A, 'A3', ctx.SIRETS.A1)) }],
      permises: [
        {
          titre: 'le SIRET d\'un établissement qui l\'a libéré',
          avant: (ctx) => ecrire(ctx, modifier('A1', { siret_libere_le: '2027-12-01T00:00:00.000Z' })),
          ecrire: (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.A, 'A3', ctx.SIRETS.A1)),
        },
        { titre: 'le même SIRET dans une autre société (la réservation est dans sirets_etablissements)', ecrire: (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.B, 'B2', ctx.SIRETS.A1)) },
      ],
    },
    etablissements_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.C + 100, 'X1', ctx.SIRETS.libreA1)) }],
      permises: [{ titre: 'une société qui existe', ecrire: nouveau() }],
    },
    etablissements_prix_du_devis_de_depannage: {
      refusees: [
        { titre: 'un prix nul', ecrire: nouveau({ prix_du_devis_de_depannage: 0 }) },
        { titre: 'un prix négatif', ecrire: nouveau({ prix_du_devis_de_depannage: -1 }) },
      ],
      permises: [
        { titre: 'un centime', ecrire: nouveau({ prix_du_devis_de_depannage: 1 }) },
        { titre: 'sans prix', ecrire: nouveau({ prix_du_devis_de_depannage: null }) },
      ],
    },
    etablissements_delai_paiement_jours_au_moins_0: {
      refusees: [{ titre: 'un délai de -1 jour', ecrire: nouveau({ delai_paiement_jours: -1 }) }],
      permises: [{ titre: 'un délai de 0 jour', ecrire: nouveau({ delai_paiement_jours: 0 }) }],
    },
    etablissements_territoire_connu: {
      refusees: [
        { titre: 'un territoire inconnu', ecrire: nouveau({ territoire: 'monaco' }) },
        { titre: 'un territoire écrit autrement', ecrire: nouveau({ territoire: 'Martinique' }) },
      ],
      permises: [
        { titre: 'la métropole', ecrire: nouveau({ territoire: 'metropole' }) },
        { titre: 'Saint-Pierre-et-Miquelon', ecrire: nouveau({ territoire: 'saint_pierre_et_miquelon' }) },
        { titre: 'pas encore de territoire', ecrire: nouveau({ territoire: null }) },
      ],
    },
    etablissements_code_activite_et_nomenclature: {
      refusees: [
        { titre: 'un code sans nomenclature', ecrire: nouveau({ code_activite: '56.10A' }) },
        { titre: 'une nomenclature sans code', ecrire: nouveau({ nomenclature_activite: 'naf_2025' }) },
        { titre: 'une nomenclature inconnue', ecrire: nouveau({ code_activite: '56.10A', nomenclature_activite: 'nace' }) },
      ],
      permises: [
        { titre: 'ni code ni nomenclature', ecrire: nouveau() },
        { titre: 'un code et sa nomenclature', ecrire: nouveau({ code_activite: '56.10A', nomenclature_activite: 'naf_rev2' }) },
      ],
    },
    etablissements_occasion_avec_articles: {
      refusees: [
        { titre: 'objets d\'occasion sans revente d\'articles', ecrire: nouveau({ objets_occasion: true, revente_articles: false }) },
        {
          titre: 'décocher la revente d\'articles en gardant les objets d\'occasion',
          avant: (ctx) => ecrire(ctx, (tx) => tx.modifier('etablissements', ctx.ids.A2, { revente_articles: true, objets_occasion: true })),
          ecrire: modifier('A2', { revente_articles: false }),
        },
      ],
      permises: [
        { titre: 'les deux cochées', ecrire: nouveau({ objets_occasion: true, revente_articles: true }) },
        { titre: 'revente d\'articles seule', ecrire: nouveau({ revente_articles: true }) },
        { titre: 'ni l\'une ni l\'autre', ecrire: nouveau() },
      ],
    },
    etablissements_numero_enregistrement_a_13_chiffres: {
      refusees: [
        { titre: '12 chiffres', ecrire: nouveau({ hebergement: true, numero_enregistrement_hebergeur: '123456789012' }) },
        { titre: '13 caractères dont une lettre', ecrire: nouveau({ hebergement: true, numero_enregistrement_hebergeur: '123456789012A' }) },
      ],
      permises: [
        { titre: '13 chiffres', ecrire: nouveau({ hebergement: true, numero_enregistrement_hebergeur: '1234567890123' }) },
        { titre: 'sans numéro', ecrire: nouveau({ numero_enregistrement_hebergeur: null }) },
      ],
    },
    etablissements_sans_suppression_delete: {
      refusees: [
        { titre: 'supprimer un établissement', motif: 'suppression', ecrire: (tx, ctx) => tx.supprimer('etablissements', ctx.ids.A2) },
        { titre: 'supprimer un établissement créé dans la transaction', motif: 'suppression', ecrire: (tx, ctx) => tx.supprimer('etablissements', nouveau()(tx, ctx).id) },
      ],
      permises: [{ titre: 'renommer un établissement', ecrire: modifier('A2', { nom: 'Atelier' }) }],
    },
    etablissements_sans_suppression_truncate: {
      sans_refus: 'vidage_d_une_table_visee',
      permises: [{ titre: 'créer un établissement', ecrire: nouveau() }],
    },
    etablissements_siret_libere_le_figee: {
      refusees: [
        {
          titre: 'changer la date de libération',
          motif: 'changement',
          avant: (ctx) => ecrire(ctx, modifier('A2', { siret_libere_le: '2027-12-01T00:00:00.000Z' })),
          ecrire: modifier('A2', { siret_libere_le: '2027-12-02T00:00:00.000Z' }),
        },
        {
          titre: 'effacer la date de libération',
          motif: 'effacement',
          avant: (ctx) => ecrire(ctx, modifier('A2', { siret_libere_le: '2027-12-01T00:00:00.000Z' })),
          ecrire: modifier('A2', { siret_libere_le: null }),
        },
      ],
      permises: [
        { titre: 'poser la date de libération', ecrire: modifier('A2', { siret_libere_le: '2027-12-01T00:00:00.000Z' }) },
        { titre: 'créer un établissement dont le SIRET est déjà libéré', ecrire: nouveau({ siret_libere_le: '2027-12-01T00:00:00.000Z' }) },
      ],
    },
    etablissements_territoire_figee: {
      refusees: [
        { titre: 'changer le territoire d\'un établissement qui a un document numéroté', motif: 'changement', ecrire: modifier('A1', { territoire: 'guadeloupe' }) },
        { titre: 'effacer le territoire', motif: 'effacement', ecrire: modifier('A2', { territoire: null }) },
      ],
      permises: [
        { titre: 'changer le territoire d\'un établissement sans document numéroté (seule une séquence de produits)', ecrire: modifier('A2', { territoire: 'martinique' }) },
        { titre: 'poser le territoire', avant: (ctx) => ecrire(ctx, nouveau({ territoire: null })), ecrire: (tx) => tx.modifier('etablissements', tx.lire('etablissements', { code: 'A3' })[0].id, { territoire: 'reunion' }) },
        { titre: 'garder le territoire d\'un établissement qui a un document numéroté', ecrire: modifier('A1', { territoire: 'metropole', nom: 'Boutique' }) },
      ],
    },
    etablissements_activite_gardee_par_ses_documents: {
      sans_refus: 'registre_vide_au_module_1',
      permises: [{ titre: 'décocher la revente d\'articles d\'un établissement sans autorisation d\'articles', ecrire: modifier('B1', { revente_articles: false }) }],
    },
    etablissements_activites_gardees_par_les_autorisations: {
      refusees: [
        { titre: 'décocher la revente d\'articles quand une affectation ici en porte une', motif: 'revente_articles_cochee_ici', ecrire: modifier('A1', { revente_articles: false, objets_occasion: false }) },
        { titre: 'décocher les objets d\'occasion quand le livre de police est coché ici', motif: 'objets_occasion_cochee_ici', ecrire: modifier('A1', { objets_occasion: false }) },
        {
          titre: 'décocher la revente d\'articles quand une affectation à tous les établissements en porte une et qu\'aucun autre établissement ne la coche',
          motif: 'revente_articles_cochee_partout',
          avant: sansArticlesDansA1,
          ecrire: modifier('A1', { revente_articles: false, objets_occasion: false }),
        },
        {
          titre: 'décocher les objets d\'occasion quand le livre de police est coché pour tous les établissements',
          motif: 'objets_occasion_cochee_partout',
          avant: (ctx) => {
            sansArticlesDansA1(ctx);
            ecrire(ctx, (tx) => tx.inserer('autorisations_affectations', { affectation_id: ctx.ids.affAdminTousA, autorisation: 'livre_police.inscrire' }));
          },
          ecrire: modifier('A1', { objets_occasion: false }),
        },
      ],
      permises: [
        {
          titre: 'décocher la revente d\'articles quand un autre établissement la coche',
          avant: (ctx) => {
            sansArticlesDansA1(ctx);
            ecrire(ctx, modifier('A2', { revente_articles: true }));
          },
          ecrire: modifier('A1', { revente_articles: false, objets_occasion: false }),
        },
        {
          titre: 'décocher les objets d\'occasion quand le livre de police n\'est coché nulle part',
          avant: sansArticlesDansA1,
          ecrire: modifier('A1', { objets_occasion: false }),
        },
        { titre: 'cocher une activité', ecrire: modifier('A2', { revente_articles: true }) },
      ],
    },
  },
};
