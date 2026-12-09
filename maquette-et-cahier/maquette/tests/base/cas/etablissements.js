/* Cas de la table etablissements (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.A, 'A3', ctx.SIRETS.libreA1, typeof surcharges === 'function' ? surcharges(ctx) : surcharges));
const modifier = (cle, valeurs) => (tx, ctx) => tx.modifier('etablissements', ctx.ids[cle], typeof valeurs === 'function' ? valeurs(ctx) : valeurs);

/**
 * Passe A2 en diffusion partielle (avant le cas), avec la voie et le code postal qu'un établissement en diffusion
 * partielle a toujours (etablissements_adresse_en_diffusion_partielle) : écrits avec un autre SIRET, comme un
 * déménagement (etablissements_adresse_du_repertoire), sa commune à Lyon 1er et sa ville « Lyon 1er ».
 */
const A2EnDiffusionPartielle = (ctx) => ecrire(ctx, modifier('A2', (c) => ({
  siret: c.SIRETS.libreA3, adresse: '5 place des Terreaux', code_postal: '69001', code_commune: '69381', ville: 'Lyon 1er', diffusion_partielle: true,
})));
/** La voie et le code postal d'un nouvel établissement en diffusion partielle. */
const ADRESSE_TAPEE = Object.freeze({ adresse: '5 place des Terreaux', code_postal: '69001' });

/** Ferme A2 avec le motif donné (avant le cas). */
const fermerA2 = (motif) => (ctx) => ecrire(ctx, modifier('A2', { statut: 'ferme', motif_fermeture: motif }));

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
    etablissements_adresse_en_diffusion_partielle: {
      refusees: [
        { titre: 'un établissement en diffusion partielle sans voie', ecrire: nouveau({ diffusion_partielle: true, code_commune: '69381', ville: 'Lyon', code_postal: '69001' }) },
        { titre: 'un établissement en diffusion partielle à la voie faite d\'espaces', ecrire: nouveau({ diffusion_partielle: true, code_commune: '69381', ville: 'Lyon', adresse: '   ', code_postal: '69001' }) },
        { titre: 'un établissement en diffusion partielle à la voie vide', ecrire: nouveau({ diffusion_partielle: true, code_commune: '69381', ville: 'Lyon', adresse: '', code_postal: '69001' }) },
        { titre: 'un établissement en diffusion partielle sans code postal', ecrire: nouveau({ diffusion_partielle: true, code_commune: '69381', ville: 'Lyon', adresse: '5 place des Terreaux' }) },
        { titre: 'un établissement en diffusion partielle sans voie ni code postal', ecrire: nouveau({ diffusion_partielle: true, code_commune: '69381', ville: 'Lyon' }) },
        { titre: 'effacer la voie d\'un établissement en diffusion partielle', avant: A2EnDiffusionPartielle, ecrire: modifier('A2', { adresse: null }) },
        { titre: 'effacer le code postal d\'un établissement en diffusion partielle', avant: A2EnDiffusionPartielle, ecrire: modifier('A2', { code_postal: null }) },
        { titre: 'passer en diffusion partielle sans voie ni code postal', ecrire: modifier('A2', { diffusion_partielle: true }) },
      ],
      permises: [
        { titre: 'un établissement en diffusion partielle avec sa voie et son code postal, sans complément', ecrire: nouveau({ diffusion_partielle: true, code_commune: '69381', ville: 'Lyon', ...ADRESSE_TAPEE }) },
        { titre: 'un établissement en diffusion partielle avec sa voie, son complément et son code postal', ecrire: nouveau({ diffusion_partielle: true, code_commune: '69381', ville: 'Lyon', complement_adresse: 'Bâtiment B', ...ADRESSE_TAPEE }) },
        { titre: 'effacer le complément d\'un établissement en diffusion partielle', avant: A2EnDiffusionPartielle, ecrire: modifier('A2', { complement_adresse: null }) },
        { titre: 'un établissement hors de la diffusion partielle sans voie ni code postal', ecrire: nouveau() },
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
        {
          titre: 'le code qu\'un autre établissement de la société vient de quitter',
          avant: (ctx) => ecrire(ctx, modifier('A1', { code: 'A9' })),
          ecrire: (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.A, 'A1', ctx.SIRETS.libreA1)),
        },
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
        {
          titre: 'le même SIRET dans une nouvelle société du même SIREN, l\'ancienne révoquée (la réservation est dans sirets_etablissements)',
          avant: (ctx) => ecrire(ctx, (tx) => tx.modifier('societes', ctx.ids.A, { statut: 'revoquee' })),
          ecrire: (tx, ctx) => {
            const reprise = tx.inserer('societes', ctx.societe(ctx.SIRENS.A, 'entreprise'));
            return tx.inserer('etablissements', ctx.etablissement(reprise.id, 'A1', ctx.SIRETS.A1));
          },
        },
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
    etablissements_delai_paiement_jours_de_0_a_60: {
      refusees: [
        { titre: 'un délai de -1 jour', ecrire: nouveau({ delai_paiement_jours: -1 }) },
        { titre: 'un délai de 61 jours', ecrire: nouveau({ delai_paiement_jours: 61 }) },
        { titre: 'un délai de 61 jours posé ensuite', ecrire: modifier('A2', { delai_paiement_jours: 61 }) },
      ],
      permises: [
        { titre: 'un délai de 0 jour', ecrire: nouveau({ delai_paiement_jours: 0 }) },
        { titre: 'un délai de 60 jours', ecrire: nouveau({ delai_paiement_jours: 60 }) },
        { titre: 'le délai par défaut (30 jours)', ecrire: nouveau() },
      ],
    },
    etablissements_nom_non_vide: {
      refusees: [
        { titre: 'un nom vide', ecrire: nouveau({ nom: '' }) },
        { titre: 'un nom fait d\'espaces', ecrire: nouveau({ nom: '   ' }) },
        { titre: 'un nom vidé ensuite', ecrire: modifier('A2', { nom: ' ' }) },
      ],
      permises: [
        { titre: 'un nom d\'une lettre', ecrire: nouveau({ nom: 'X' }) },
        { titre: 'un nom de 150 caractères', ecrire: nouveau({ nom: 'N'.repeat(150) }) },
      ],
    },
    etablissements_code_forme: {
      refusees: [
        { titre: 'un code d\'un caractère', ecrire: nouveau({ code: 'A' }) },
        { titre: 'un code en minuscules', ecrire: nouveau({ code: 'a3' }) },
        { titre: 'un code avec un tiret', ecrire: nouveau({ code: 'A-3' }) },
        { titre: 'un code avec un espace', ecrire: nouveau({ code: 'A 3' }) },
        { titre: 'un code vide', ecrire: nouveau({ code: '' }) },
        { titre: 'un code passé en minuscules ensuite', ecrire: modifier('A2', { code: 'a2' }) },
      ],
      permises: [
        { titre: 'deux caractères', ecrire: nouveau({ code: 'A3' }) },
        { titre: 'dix caractères', ecrire: nouveau({ code: 'A123456789' }) },
        { titre: 'des chiffres seuls', ecrire: nouveau({ code: '42' }) },
      ],
    },
    etablissements_siret_forme: {
      refusees: [
        { titre: 'treize chiffres', ecrire: nouveau({ siret: '1000000010003' }) },
        { titre: 'quatorze caractères dont une lettre', ecrire: nouveau({ siret: '1000000010003A' }) },
        { titre: 'le SIREN avec des espaces', ecrire: nouveau({ siret: '100000001 0003' }) },
      ],
      permises: [{ titre: 'quatorze chiffres', ecrire: nouveau() }],
    },
    etablissements_code_postal_forme: {
      refusees: [
        { titre: 'quatre chiffres', ecrire: nouveau({ code_postal: '7500' }) },
        { titre: 'six chiffres', ecrire: nouveau({ code_postal: '750011' }) },
        { titre: 'une lettre', ecrire: nouveau({ code_postal: '7500A' }) },
        { titre: 'avec un espace', ecrire: nouveau({ code_postal: '75 001' }) },
      ],
      permises: [
        { titre: 'cinq chiffres', ecrire: nouveau({ code_postal: '75001' }) },
        { titre: 'un code postal d\'outre-mer', ecrire: nouveau({ code_postal: '97200', territoire: 'martinique' }) },
        { titre: 'sans code postal (hors de la diffusion partielle, une entrée du répertoire sans code postal)', ecrire: nouveau({ code_postal: null }) },
      ],
    },
    etablissements_code_commune_forme: {
      refusees: [
        { titre: 'quatre chiffres', ecrire: nouveau({ code_commune: '7510' }) },
        { titre: 'une Corse inconnue (2C)', ecrire: nouveau({ code_commune: '2C004' }) },
        { titre: 'la Corse en minuscules', ecrire: nouveau({ code_commune: '2a004' }) },
        { titre: 'des lettres', ecrire: nouveau({ code_commune: 'PARIS' }) },
      ],
      permises: [
        { titre: 'cinq chiffres', ecrire: nouveau({ code_commune: '75101' }) },
        { titre: 'la Corse-du-Sud', ecrire: nouveau({ code_commune: '2A004', territoire: 'corse' }) },
        { titre: 'la Haute-Corse', ecrire: nouveau({ code_commune: '2B033', territoire: 'corse' }) },
        { titre: 'sans code commune', ecrire: nouveau({ code_commune: null }) },
      ],
    },
    etablissements_ville_non_vide: {
      refusees: [
        { titre: 'une ville vide', ecrire: nouveau({ ville: '' }) },
        { titre: 'une ville faite d\'espaces', ecrire: nouveau({ ville: '  ' }) },
      ],
      permises: [
        { titre: 'une ville', ecrire: nouveau({ ville: 'Paris' }) },
        { titre: 'sans ville (diffusion partielle)', ecrire: nouveau({ ville: null, diffusion_partielle: true, ...ADRESSE_TAPEE }) },
      ],
    },
    etablissements_mentions_non_vides: {
      refusees: [
        { titre: 'la mention des pénalités de retard vide', ecrire: nouveau({ mention_penalites_retard: '' }) },
        { titre: 'la mention de l\'indemnité de recouvrement faite d\'espaces', ecrire: nouveau({ mention_indemnite_recouvrement: '   ' }) },
        { titre: 'la mention de l\'escompte vide', ecrire: nouveau({ mention_escompte: '' }) },
        { titre: 'une mention vidée ensuite', ecrire: modifier('A2', { mention_escompte: ' ' }) },
      ],
      permises: [
        { titre: 'les trois mentions écrites', ecrire: nouveau() },
        { titre: 'une mention changée', ecrire: modifier('A2', { mention_escompte: 'Escompte de 1 % pour paiement à 8 jours.' }) },
      ],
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
    etablissements_siret_du_siren: {
      refusees: [
        { titre: 'le SIRET d\'un autre SIREN, à la création', motif: 'hors_du_siren', ecrire: nouveau({ siret: '10000000200031' }) },
        { titre: 'le SIRET d\'un autre SIREN, posé ensuite', motif: 'hors_du_siren', ecrire: modifier('A2', { siret: '10000000200041' }) },
        { titre: 'le SIREN de la société ailleurs que devant', motif: 'hors_du_siren', ecrire: nouveau({ siret: '00100000001003' }) },
      ],
      permises: [
        { titre: 'un SIRET du SIREN de la société', ecrire: nouveau() },
        { titre: 'un nouveau SIRET du SIREN (déménagement)', ecrire: modifier('A2', (ctx) => ({ siret: ctx.SIRETS.libreA2 })) },
        { titre: 'un SIRET d\'un établissement de B dans B', ecrire: (tx, ctx) => tx.inserer('etablissements', ctx.etablissement(ctx.ids.B, 'B2', '10000000200021')) },
      ],
    },
    etablissements_delais_relance_forme: {
      refusees: [
        { titre: 'une liste vide', motif: 'hors_forme', ecrire: nouveau({ delais_relance: [] }) },
        { titre: 'six délais', motif: 'hors_forme', ecrire: nouveau({ delais_relance: [5, 10, 15, 20, 25, 30] }) },
        { titre: 'un délai de 0 jour', motif: 'hors_forme', ecrire: nouveau({ delais_relance: [0, 15] }) },
        { titre: 'un délai de 366 jours', motif: 'hors_forme', ecrire: nouveau({ delais_relance: [15, 366] }) },
        { titre: 'deux délais égaux', motif: 'hors_forme', ecrire: nouveau({ delais_relance: [15, 15] }) },
        { titre: 'des délais qui reculent', motif: 'hors_forme', ecrire: nouveau({ delais_relance: [30, 15] }) },
        { titre: 'un demi-jour', motif: 'hors_forme', ecrire: nouveau({ delais_relance: [15.5] }) },
        { titre: 'un délai écrit en texte', motif: 'hors_forme', ecrire: nouveau({ delais_relance: ['15'] }) },
        { titre: 'un objet au lieu d\'une liste', motif: 'hors_forme', ecrire: nouveau({ delais_relance: { premier: 15 } }) },
        { titre: 'une liste vidée ensuite', motif: 'hors_forme', ecrire: modifier('A2', { delais_relance: [] }) },
      ],
      permises: [
        { titre: 'un seul délai d\'un jour', ecrire: nouveau({ delais_relance: [1] }) },
        { titre: 'cinq délais jusqu\'à 365 jours', ecrire: nouveau({ delais_relance: [1, 30, 60, 90, 365] }) },
        { titre: 'les délais par défaut', ecrire: nouveau() },
        { titre: 'des délais changés ensuite', ecrire: modifier('A2', { delais_relance: [10, 20] }) },
      ],
    },
    etablissements_ferme_en_lecture_seule: {
      refusees: [
        { titre: 'renommer un établissement fermé', motif: 'colonne_figee', parametres: { colonne: 'nom' }, avant: fermerA2('temporaire'), ecrire: modifier('A2', { nom: 'Atelier' }) },
        { titre: 'cocher une activité d\'un établissement fermé', motif: 'colonne_figee', parametres: { colonne: 'revente_articles' }, avant: fermerA2('cessation'), ecrire: modifier('A2', { revente_articles: true }) },
        { titre: 'suspendre un établissement fermé', motif: 'colonne_figee', parametres: { colonne: 'statut' }, avant: fermerA2('temporaire'), ecrire: modifier('A2', { statut: 'suspendu', motif_fermeture: null }) },
        { titre: 'renommer un établissement à sa réouverture', motif: 'colonne_figee', parametres: { colonne: 'nom' }, avant: fermerA2('temporaire'), ecrire: modifier('A2', { statut: 'actif', motif_fermeture: null, nom: 'Atelier' }) },
        { titre: 'passer d\'une fermeture temporaire à une cessation', motif: 'motif_autre_que_cession', avant: fermerA2('temporaire'), ecrire: modifier('A2', { motif_fermeture: 'cessation' }) },
        { titre: 'effacer le motif sans rouvrir', motif: 'motif_autre_que_cession', avant: fermerA2('cessation'), ecrire: modifier('A2', { motif_fermeture: null }) },
        { titre: 'cocher « Je vends moi-même ici » dans un établissement fermé', motif: 'vente_du_proprietaire_cochee', avant: fermerA2('temporaire'), ecrire: modifier('A2', { proprietaire_vend: true }) },
        {
          titre: 'poser l\'instant de la vérification au répertoire d\'un établissement qui reste fermé', motif: 'colonne_figee', parametres: { colonne: 'etablissement_verifie_le' },
          avant: fermerA2('temporaire'), ecrire: modifier('A2', { etablissement_verifie_le: '2027-12-03T09:00:00.000Z' }),
        },
      ],
      permises: [
        { titre: 'rouvrir un établissement fermé temporairement', avant: fermerA2('temporaire'), ecrire: modifier('A2', { statut: 'actif', motif_fermeture: null }) },
        {
          titre: 'rouvrir un établissement en posant l\'instant de sa vérification au répertoire Sirene', avant: fermerA2('cessation'),
          ecrire: modifier('A2', { statut: 'actif', motif_fermeture: null, etablissement_verifie_le: '2027-12-03T09:00:00.000Z', updated_at: '2027-12-03T09:00:00.000Z' }),
        },
        { titre: 'rouvrir un établissement fermé pour cessation', avant: fermerA2('cessation'), ecrire: modifier('A2', { statut: 'actif', motif_fermeture: null }) },
        { titre: 'passer une fermeture à une cession', avant: fermerA2('temporaire'), ecrire: modifier('A2', { motif_fermeture: 'cession' }) },
        { titre: 'libérer le SIRET d\'un établissement fermé', avant: fermerA2('cessation'), ecrire: modifier('A2', { siret_libere_le: '2027-12-03T09:00:00.000Z' }) },
        {
          titre: 'décocher « Je vends moi-même ici » dans un établissement fermé',
          avant: (ctx) => {
            ecrire(ctx, modifier('A2', { proprietaire_vend: true }));
            fermerA2('temporaire')(ctx);
          },
          ecrire: modifier('A2', { proprietaire_vend: false, updated_at: '2027-12-03T09:00:00.000Z' }),
        },
        { titre: 'renommer un établissement suspendu', avant: (ctx) => ecrire(ctx, modifier('A2', { statut: 'suspendu' })), ecrire: modifier('A2', { nom: 'Atelier' }) },
        { titre: 'renommer un établissement ouvert', ecrire: modifier('A2', { nom: 'Atelier' }) },
      ],
    },
    etablissements_cede_ne_se_rouvre_pas: {
      refusees: [
        { titre: 'rouvrir un établissement cédé', motif: 'cede', avant: fermerA2('cession'), ecrire: modifier('A2', { statut: 'actif', motif_fermeture: null }) },
        { titre: 'rouvrir un établissement cédé en gardant le motif', motif: 'cede', avant: fermerA2('cession'), ecrire: modifier('A2', { statut: 'actif' }) },
        { titre: 'changer le motif d\'un établissement cédé', motif: 'cede', avant: fermerA2('cession'), ecrire: modifier('A2', { motif_fermeture: 'temporaire' }) },
      ],
      permises: [
        { titre: 'libérer le SIRET d\'un établissement cédé', avant: fermerA2('cession'), ecrire: modifier('A2', { siret_libere_le: '2027-12-03T09:00:00.000Z' }) },
        { titre: 'fermer un établissement pour une cession', ecrire: modifier('A2', { statut: 'ferme', motif_fermeture: 'cession' }) },
        { titre: 'rouvrir un établissement fermé temporairement', avant: fermerA2('temporaire'), ecrire: modifier('A2', { statut: 'actif', motif_fermeture: null }) },
      ],
    },
    etablissements_adresse_du_repertoire: {
      refusees: [
        ...[['adresse', '3 rue de la Paix'], ['complement_adresse', 'Bâtiment B'], ['code_postal', '69001'], ['code_commune', '69381'], ['ville', 'Lyon']].map(([colonne, valeur]) => ({
          titre: `changer la colonne ${colonne} sans changer de SIRET`, motif: 'hors_diffusion_partielle', parametres: { colonne }, ecrire: modifier('A2', { [colonne]: valeur }),
        })),
        {
          titre: 'effacer la ville d\'un établissement qui n\'est pas en diffusion partielle',
          motif: 'hors_diffusion_partielle',
          parametres: { colonne: 'ville' },
          ecrire: (tx, ctx) => {
            const ligne = tx.inserer('etablissements', ctx.etablissement(ctx.ids.A, 'A3', ctx.SIRETS.libreA1, { adresse: '1 rue du Port', code_postal: '75001', ville: 'Paris' }));
            return tx.modifier('etablissements', ligne.id, { ville: null });
          },
        },
        {
          titre: 'changer l\'adresse en passant en diffusion partielle dans la même écriture',
          motif: 'hors_diffusion_partielle',
          parametres: { colonne: 'ville' },
          ecrire: modifier('A2', { diffusion_partielle: true, ville: 'Lyon' }),
        },
        ...[['code_commune', '69382'], ['ville', 'Lyon 2e']].map(([colonne, valeur]) => ({
          titre: `changer la colonne ${colonne} d'un établissement en diffusion partielle sans changer de SIRET`,
          motif: 'commune_du_repertoire',
          parametres: { colonne },
          avant: A2EnDiffusionPartielle,
          ecrire: modifier('A2', { [colonne]: valeur }),
        })),
        {
          titre: 'changer la ville en sortant de la diffusion partielle (l\'ancienne ligne y était)',
          motif: 'commune_du_repertoire',
          parametres: { colonne: 'ville' },
          avant: A2EnDiffusionPartielle,
          ecrire: modifier('A2', { diffusion_partielle: false, adresse: '3 rue de la Paix', ville: 'Lyon' }),
        },
        {
          titre: 'effacer la commune d\'un établissement en diffusion partielle',
          motif: 'commune_du_repertoire',
          parametres: { colonne: 'code_commune' },
          ecrire: (tx, ctx) => {
            const ligne = tx.inserer('etablissements', ctx.etablissement(ctx.ids.A, 'A3', ctx.SIRETS.libreA1, { diffusion_partielle: true, code_commune: '69381', ville: 'Lyon', ...ADRESSE_TAPEE }));
            return tx.modifier('etablissements', ligne.id, { code_commune: null });
          },
        },
      ],
      permises: [
        { titre: 'changer l\'adresse avec le SIRET (déménagement)', ecrire: modifier('A2', (ctx) => ({ siret: ctx.SIRETS.libreA2, adresse: '3 rue de la Paix', code_postal: '69001', code_commune: '69381', ville: 'Lyon' })) },
        {
          titre: 'changer l\'adresse d\'un établissement en diffusion partielle',
          avant: A2EnDiffusionPartielle,
          ecrire: modifier('A2', { adresse: '3 rue de la Paix', complement_adresse: 'Bâtiment B', code_postal: '69001' }),
        },
        {
          titre: 'changer l\'adresse en sortant de la diffusion partielle (l\'ancienne ligne y était)',
          avant: A2EnDiffusionPartielle,
          ecrire: modifier('A2', { diffusion_partielle: false, adresse: '3 rue de la Paix', code_postal: '69001' }),
        },
        {
          titre: 'changer la commune et la ville d\'un établissement en diffusion partielle avec le SIRET (déménagement)',
          avant: A2EnDiffusionPartielle,
          ecrire: modifier('A2', (ctx) => ({ siret: ctx.SIRETS.libreA2, adresse: '2 quai du Port', code_postal: '13001', code_commune: '13201', ville: 'Marseille' })),
        },
        {
          titre: 'écrire la même commune et la même ville d\'un établissement en diffusion partielle',
          ecrire: (tx, ctx) => {
            const ligne = tx.inserer('etablissements', ctx.etablissement(ctx.ids.A, 'A3', ctx.SIRETS.libreA1, { diffusion_partielle: true, code_commune: '69381', ville: 'Lyon', ...ADRESSE_TAPEE }));
            return tx.modifier('etablissements', ligne.id, { code_commune: '69381', ville: 'Lyon', adresse: '3 rue de la Paix' });
          },
        },
        { titre: 'écrire la même adresse', ecrire: modifier('A2', { adresse: null, ville: null }) },
        { titre: 'créer un établissement avec son adresse', ecrire: nouveau({ adresse: '1 rue du Port', code_postal: '75001', code_commune: '75101', ville: 'Paris' }) },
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
