/* Cas de la table autorisations_affectations (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
const coche = (cle, autorisation) => (tx, ctx) => tx.inserer('autorisations_affectations', { affectation_id: ctx.ids[cle], autorisation });

/** Une affectation sans rôle de l'administrateur `nom` (nouveau compte de `societe`), à `etablissement` ou à tous. */
const administrateurAffecte = (societe, nom, etablissement) => (ctx) => ecrire(ctx, (tx) => {
  const id = tx.inserer('users', ctx.compte(ctx.ids[societe], 'administrateur', nom)).id;
  tx.inserer('affectations', { societe_id: ctx.ids[societe], user_id: id, etablissement_id: etablissement === null ? null : ctx.ids[etablissement], role: null });
});
const cocheDe = (nom, autorisation) => (tx) => {
  const compte = tx.lire('users', { name: nom })[0];
  const affectation = tx.lire('affectations', { user_id: compte.id })[0];
  return tx.inserer('autorisations_affectations', { affectation_id: affectation.id, autorisation });
};
/** B1 ne coche plus « Revente d'articles » : plus aucun établissement de B ne la coche. */
const b1SansArticles = (ctx) => ecrire(ctx, (tx) => tx.modifier('etablissements', ctx.ids.B1, { revente_articles: false }));

module.exports = {
  table: 'autorisations_affectations',
  valide: (ctx) => ({ affectation_id: ctx.ids.affVendA1, autorisation: 'client.create' }),
  regles: {
    autorisations_affectations_pkey: {
      refusees: [{ titre: 'la même case cochée deux fois', ecrire: coche('affVendA1', 'client.view') }],
      permises: [
        { titre: 'une autre case pour la même affectation', ecrire: coche('affVendA1', 'client.create') },
        { titre: 'la même case pour une autre affectation', ecrire: coche('affAdminSelA', 'client.view') },
      ],
    },
    autorisations_affectations_affectation_id_foreign: {
      refusees: [
        { titre: 'une affectation qui n\'existe pas', motif: 'cible_absente', ecrire: (tx, ctx) => tx.inserer('autorisations_affectations', { affectation_id: ctx.ids.affMcC1 + 100, autorisation: 'client.view' }) },
        { titre: 'la suppression d\'une affectation qui a encore des cases', motif: 'ligne_visee', ecrire: (tx, ctx) => tx.supprimer('affectations', ctx.ids.affVendA1) },
      ],
      permises: [
        { titre: 'une affectation qui existe', ecrire: coche('affVendA1', 'client.create') },
        {
          titre: 'la suppression d\'une affectation dont les cases sont parties avant',
          ecrire: (tx, ctx) => {
            tx.supprimer('autorisations_affectations', { affectation_id: ctx.ids.affObsA1, autorisation: 'client.view' });
            tx.supprimer('affectations', ctx.ids.affObsA1);
          },
        },
      ],
    },
    autorisations_affectations_autorisation_foreign: {
      refusees: [
        { titre: 'une case absente du référentiel', motif: 'cible_absente', ecrire: coche('affVendA1', 'client.voir') },
        { titre: 'une case de société', motif: 'cible_absente', ecrire: coche('affAdminTousA', 'societe.paie') },
        { titre: 'la suppression d\'une case du référentiel encore cochée', motif: 'ligne_visee', ecrire: (tx) => tx.supprimer('referentiel_autorisations_etablissement', 'client.view') },
      ],
      permises: [
        { titre: 'une case du référentiel', ecrire: coche('affVendA1', 'client.create') },
        { titre: 'la suppression d\'une case du référentiel que personne n\'a cochée', ecrire: (tx) => tx.supprimer('referentiel_autorisations_etablissement', 'articles_fabriques.gerer') },
      ],
    },
    autorisations_affectations_sans_responsable: {
      refusees: [
        { titre: 'client.view sur l\'affectation d\'un responsable', motif: 'case_d_un_responsable', ecrire: coche('affRespA1', 'client.view') },
        { titre: 'les graphiques sur l\'affectation d\'un vendeur', motif: 'case_refusee_au_vendeur', ecrire: coche('affVendA1', 'tableau_de_bord.graphiques') },
        { titre: 'l\'ajout de charges sur l\'affectation d\'un observateur', motif: 'case_refusee_au_vendeur', ecrire: coche('affObsA1', 'charges.ajouter') },
        { titre: 'les notes de frais sur l\'affectation d\'un observateur', motif: 'notes_de_frais_de_l_observateur', ecrire: coche('affObsA1', 'charges.notes_de_frais') },
      ],
      permises: [
        { titre: 'les graphiques sur l\'affectation d\'un responsable', ecrire: coche('affRespA1', 'tableau_de_bord.graphiques') },
        { titre: 'l\'ajout de charges sur l\'affectation d\'un responsable', ecrire: coche('affRespA1', 'charges.ajouter') },
        { titre: 'les notes de frais sur l\'affectation d\'un vendeur', ecrire: coche('affVendA1', 'charges.notes_de_frais') },
        { titre: 'les graphiques sur l\'affectation d\'un administrateur', ecrire: coche('affAdminSelA', 'tableau_de_bord.graphiques') },
        { titre: 'une case pour un membre du cabinet', ecrire: coche('affMcC1', 'client.view') },
      ],
    },
    autorisations_d_articles_seulement_avec_des_articles: {
      refusees: [
        {
          titre: 'produit.view sur une affectation à un établissement sans « Revente d\'articles »',
          motif: 'revente_articles_absente_de_l_etablissement',
          avant: administrateurAffecte('A', 'Arthur Admin', 'A2'),
          ecrire: cocheDe('Arthur Admin', 'produit.view'),
        },
        { titre: 'le livre de police dans un établissement sans « Objets d\'occasion »', motif: 'objets_occasion_absente_de_l_etablissement', ecrire: coche('affVendB1', 'livre_police.inscrire') },
        {
          titre: 'produit.view pour tous les établissements d\'une société dont aucun ne fait de la revente',
          motif: 'revente_articles_absente_de_la_societe',
          avant: (ctx) => { b1SansArticles(ctx); administrateurAffecte('B', 'Bérénice Admin', null)(ctx); },
          ecrire: cocheDe('Bérénice Admin', 'produit.view'),
        },
        {
          titre: 'le livre de police pour tous les établissements d\'une société sans objets d\'occasion',
          motif: 'objets_occasion_absente_de_la_societe',
          avant: administrateurAffecte('B', 'Bérénice Admin', null),
          ecrire: cocheDe('Bérénice Admin', 'livre_police.inscrire'),
        },
      ],
      permises: [
        { titre: 'produit.create dans un établissement qui fait de la revente', ecrire: coche('affVendA1', 'produit.create') },
        { titre: 'le livre de police dans un établissement qui a des objets d\'occasion', avant: administrateurAffecte('A', 'Arthur Admin', 'A1'), ecrire: cocheDe('Arthur Admin', 'livre_police.inscrire') },
        { titre: 'le livre de police pour tous les établissements d\'une société dont un a des objets d\'occasion', ecrire: coche('affAdminTousA', 'livre_police.inscrire') },
        { titre: 'produit.view pour tous les établissements d\'une société dont un fait de la revente', avant: administrateurAffecte('B', 'Bérénice Admin', null), ecrire: cocheDe('Bérénice Admin', 'produit.view') },
        { titre: 'une case commune dans un établissement sans articles', avant: administrateurAffecte('A', 'Arthur Admin', 'A2'), ecrire: cocheDe('Arthur Admin', 'client.view') },
      ],
    },
  },
};
