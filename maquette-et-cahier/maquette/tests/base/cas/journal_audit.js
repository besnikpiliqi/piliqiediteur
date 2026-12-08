/* Cas de la table journal_audit (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
const valeur = (ctx, v) => (typeof v === 'function' ? v(ctx) : v);
/** Une entrée de la société A, catégorie acces, à la suite de jSocA et jExpireA. */
const ligne = (ctx, surcharges = {}) => ({
  societe_id: ctx.ids.A, etablissement_id: null, categorie: 'acces', sequence: 3, origine: 'membre', auteur_id: ctx.ids.pA, action: 'connexion',
  cle_id: 'journal-1', empreinte: ctx.empreinte(90), created_at: ctx.horloge.instant, ...surcharges,
});
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('journal_audit', ligne(ctx, valeur(ctx, surcharges)));
const supprimer = (cle) => (tx, ctx) => tx.supprimer('journal_audit', ctx.ids[cle]);
/** Une entrée de A qui expire à `expireLe` ; sa suppression se fait par son numéro de séquence (acces, 3). */
const entreeQuiExpire = (expireLe) => (ctx) => ecrire(ctx, nouveau({ expire_le: expireLe }));
const supprimerLaTroisieme = (tx, ctx) => tx.supprimer('journal_audit', tx.lire('journal_audit', { societe_id: ctx.ids.A, categorie: 'acces', sequence: 3 })[0].id);
/** A résiliée (ou révoquée), sa vérification gardée jusqu'à `jusquAu`. */
const finDeLaRelation = (statut, jusquAu) => (ctx) => ecrire(ctx, (tx) => tx.modifier('societes', ctx.ids.A, { statut, verification_conservee_jusqu_au: jusquAu }));

module.exports = {
  table: 'journal_audit',
  valide: (ctx) => ligne(ctx),
  regles: {
    journal_audit_uuid_unique: {
      refusees: [
        { titre: 'l\'uuid d\'une entrée d\'une autre société', ecrire: (tx, ctx) => tx.inserer('journal_audit', ligne(ctx, { uuid: tx.un('journal_audit', ctx.ids.jSocB).uuid })) },
        { titre: 'le même uuid écrit en majuscules', ecrire: (tx, ctx) => tx.inserer('journal_audit', ligne(ctx, { uuid: tx.un('journal_audit', ctx.ids.jSocB).uuid.toUpperCase() })) },
      ],
      permises: [
        { titre: 'un uuid neuf', ecrire: nouveau({ uuid: '00000000-0000-4000-8000-0000000ccccc' }) },
        { titre: 'l\'uuid tiré par le moteur', ecrire: nouveau() },
      ],
    },
    journal_audit_pkey: {
      refusees: [{ titre: 'une entrée chargée avec l\'id d\'une autre', charger: (ctx) => [['journal_audit', [{ id: ctx.ids.jSocA, ...ligne(ctx) }]]] }],
      permises: [{ titre: 'une entrée chargée avec un id libre', charger: (ctx) => [['journal_audit', [{ id: ctx.ids.jSocB + 1, ...ligne(ctx) }]]] }],
    },
    journal_audit_societe_id_id_unique: {
      sans_refus: 'unicite_impliquee_par_la_cle_primaire',
      permises: [{ titre: 'une nouvelle entrée', ecrire: nouveau() }],
    },
    journal_audit_sequence_etablissement: {
      refusees: [{ titre: 'le même numéro dans la même catégorie du même établissement', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, categorie: 'operations', sequence: 1 })) }],
      permises: [
        { titre: 'le numéro suivant', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, categorie: 'operations', sequence: 2 })) },
        { titre: 'le même numéro dans un autre établissement', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A2, categorie: 'operations', sequence: 1 })) },
        { titre: 'le même numéro dans une autre catégorie', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, categorie: 'acces', sequence: 1 })) },
      ],
    },
    journal_audit_sequence_societe: {
      refusees: [{ titre: 'le même numéro dans la même catégorie de la société', ecrire: nouveau({ sequence: 1 }) }],
      permises: [
        { titre: 'le numéro suivant', ecrire: nouveau() },
        { titre: 'le même numéro dans une autre société', ecrire: nouveau((c) => ({ societe_id: c.ids.C, sequence: 1, auteur_id: c.ids.pC })) },
        { titre: 'le même numéro dans un établissement de la société', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A2, sequence: 1 })) },
        { titre: 'le même numéro dans une autre catégorie', ecrire: nouveau({ categorie: 'parametres', sequence: 1 }) },
      ],
    },
    journal_audit_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.C + 100, auteur_id: null })) }],
      permises: [{ titre: 'une société qui existe', ecrire: nouveau() }],
    },
    journal_audit_auteur_id_foreign: {
      refusees: [{ titre: 'un auteur qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ auteur_id: c.ids.mcC + 100 })) }],
      permises: [
        { titre: 'un auteur de la société', ecrire: nouveau() },
        {
          titre: 'un auteur d\'une autre société, chargé sans déclencheurs (la clé reste simple : un compte du cabinet lié à la société écrit dans son journal)',
          sans_declencheurs: true,
          charger: (ctx) => [['journal_audit', [{ id: ctx.ids.jSocB + 1, ...ligne(ctx, { origine: 'cabinet', auteur_id: ctx.ids.mcC }) }]]],
        },
        { titre: 'sans auteur (l\'éditeur ou le système)', ecrire: nouveau({ origine: 'editeur', auteur_id: null, auteur_libelle: 'Éditeur' }) },
      ],
    },
    journal_audit_societe_id_etablissement_id_foreign: {
      refusees: [
        { titre: 'l\'établissement d\'une autre société', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.B1, categorie: 'operations', sequence: 1 })) },
        { titre: 'un établissement qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.C1 + 100, categorie: 'operations', sequence: 1 })) },
      ],
      permises: [{ titre: 'un établissement de la société', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A2, categorie: 'operations', sequence: 1 })) }],
    },
    journal_audit_effacement_apres_expiration_delete: {
      refusees: [
        { titre: 'une entrée sans date d\'expiration', motif: 'avant_expiration', ecrire: supprimer('jA1') },
        { titre: 'une entrée qui expire une milliseconde après maintenant', motif: 'avant_expiration', avant: entreeQuiExpire('2027-12-03T08:12:00.001Z'), ecrire: supprimerLaTroisieme },
        { titre: 'une entrée de vérification d\'une société active', motif: 'avant_expiration', ecrire: supprimer('jVerifA') },
        { titre: 'une entrée de vérification d\'une société résiliée, encore gardée une milliseconde', motif: 'avant_expiration', avant: finDeLaRelation('resiliee', '2027-12-03T08:12:00.001Z'), ecrire: supprimer('jVerifA') },
        { titre: 'une entrée d\'une autre catégorie d\'une société résiliée dont la vérification n\'est plus gardée', motif: 'avant_expiration', avant: finDeLaRelation('resiliee', '2027-12-01T00:00:00.000Z'), ecrire: supprimer('jA1') },
      ],
      permises: [
        { titre: 'une entrée expirée', ecrire: supprimer('jExpireA') },
        { titre: 'une entrée qui expire à cet instant', avant: entreeQuiExpire('2027-12-03T08:12:00.000Z'), ecrire: supprimerLaTroisieme },
        { titre: 'une entrée de vérification d\'une société résiliée, gardée jusqu\'à cet instant', avant: finDeLaRelation('resiliee', '2027-12-03T08:12:00.000Z'), ecrire: supprimer('jVerifA') },
        { titre: 'une entrée de vérification d\'une société révoquée dont la vérification n\'est plus gardée', avant: finDeLaRelation('revoquee', '2027-12-01T00:00:00.000Z'), ecrire: supprimer('jVerifA') },
      ],
    },
    journal_audit_effacement_apres_expiration_truncate: {
      sans_refus: 'vidage_d_une_table_visee',
      permises: [{ titre: 'une insertion n\'est pas un vidage', ecrire: nouveau() }],
    },
    journal_audit_auteur_de_la_societe_ou_de_son_cabinet: {
      refusees: [
        { titre: 'un membre d\'un cabinet qui ne suit pas la société', motif: 'auteur_hors_de_la_societe', ecrire: nouveau((c) => ({ origine: 'cabinet', auteur_id: c.ids.mcC })) },
        { titre: 'le propriétaire d\'une autre société', motif: 'auteur_hors_de_la_societe', ecrire: nouveau((c) => ({ auteur_id: c.ids.pB })) },
        { titre: 'un membre d\'une autre société dans une entrée d\'établissement', motif: 'auteur_hors_de_la_societe', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1, categorie: 'operations', sequence: 2, auteur_id: c.ids.vendB1 })) },
      ],
      permises: [
        { titre: 'un compte de la société', ecrire: nouveau() },
        { titre: 'l\'expert-comptable déclaré de la société', ecrire: nouveau((c) => ({ auteur_id: c.ids.ecA })) },
        { titre: 'sans auteur (l\'éditeur ou un traitement)', ecrire: nouveau({ origine: 'editeur', auteur_id: null, auteur_libelle: 'Éditeur' }) },
      ],
    },
    journal_audit_effacement_apres_expiration_update: {
      refusees: [
        { titre: 'une entrée modifiée', motif: 'modification', ecrire: (tx, ctx) => tx.modifier('journal_audit', ctx.ids.jSocA, { action: 'deconnexion' }) },
        { titre: 'une entrée expirée modifiée', motif: 'modification', ecrire: (tx, ctx) => tx.modifier('journal_audit', ctx.ids.jExpireA, { expire_le: null }) },
      ],
      permises: [{ titre: 'une insertion n\'est pas une modification', ecrire: nouveau() }],
    },
  },
};
