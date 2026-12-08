/* Cas de la table affectations (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
const valeur = (ctx, v) => (typeof v === 'function' ? v(ctx) : v);
/** Agnès, administratrice affectée à A1, affectée en plus à A2 (sans rôle). */
const ligne = (ctx, surcharges = {}) => ({
  societe_id: ctx.ids.A, user_id: ctx.ids.adminSelA, etablissement_id: ctx.ids.A2, role: null, created_at: ctx.horloge.instant, ...surcharges,
});
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('affectations', ligne(ctx, valeur(ctx, surcharges)));
const modifier = (cle, valeurs) => (tx, ctx) => tx.modifier('affectations', ctx.ids[cle], valeur(ctx, valeurs));
const ajouterUneCase = (cle, autorisation) => (ctx) => ecrire(ctx, (tx) => tx.inserer('autorisations_affectations', { affectation_id: ctx.ids[cle], autorisation }));

/** Nadia, nouveau membre de A, dont l'identifiant est à A2 ; elle n'a pas encore d'affectation. */
function membreDeA2(ctx) {
  ecrire(ctx, (tx) => {
    const id = tx.inserer('users', ctx.compte(ctx.ids.A, 'membre', 'Nadia Membre', { cree_par: ctx.ids.pA })).id;
    tx.inserer('identifiants', { identifiant: '10000097', societe_id: ctx.ids.A, user_id: id, etablissement_id: ctx.ids.A2, created_at: ctx.horloge.instant });
  });
}
const idDeNadia = (tx) => tx.lire('users', { name: 'Nadia Membre' })[0].id;
/** Un nouveau compte de `societe` avec le rôle `role`, sans affectation. */
const compteSansAffectation = (societe, role, nom) => (ctx) => ecrire(ctx, (tx) => tx.inserer('users', ctx.compte(ctx.ids[societe], role, nom)));
const idDuCompte = (tx, nom) => tx.lire('users', { name: nom })[0].id;

module.exports = {
  table: 'affectations',
  valide: (ctx) => ligne(ctx),
  regles: {
    affectations_uuid_unique: {
      refusees: [
        { titre: 'l\'uuid d\'une affectation d\'une autre société', ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { uuid: tx.un('affectations', ctx.ids.affVendB1).uuid })) },
        { titre: 'le même uuid écrit en majuscules', ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { uuid: tx.un('affectations', ctx.ids.affVendB1).uuid.toUpperCase() })) },
      ],
      permises: [
        { titre: 'un uuid neuf', ecrire: nouveau({ uuid: '00000000-0000-4000-8000-0000000ddddd' }) },
        { titre: 'l\'uuid tiré par le moteur', ecrire: nouveau() },
      ],
    },
    affectations_etablissement_jamais_change: {
      refusees: [
        { titre: 'une affectation déplacée dans un autre établissement de la société', motif: 'etablissement_change', ecrire: modifier('affAdminSelA', (c) => ({ etablissement_id: c.ids.A2 })) },
        { titre: 'une affectation déplacée dans un établissement d\'une autre société', motif: 'etablissement_change', ecrire: modifier('affAdminSelA', (c) => ({ etablissement_id: c.ids.C1 })) },
        { titre: 'une affectation à une sélection passée à tous les établissements', motif: 'etablissement_change', ecrire: modifier('affAdminSelA', { etablissement_id: null }) },
        { titre: 'une affectation à tous les établissements passée à un seul', motif: 'etablissement_change', ecrire: modifier('affAdminTousA', (c) => ({ etablissement_id: c.ids.A1 })) },
      ],
      permises: [
        { titre: 'le même établissement écrit de nouveau', ecrire: modifier('affAdminSelA', (c) => ({ etablissement_id: c.ids.A1 })) },
        { titre: 'tous les établissements écrits de nouveau', ecrire: modifier('affAdminTousA', { etablissement_id: null }) },
        { titre: 'le rôle change, l\'établissement reste', ecrire: modifier('affRespA1', { role: 'vendeur' }) },
      ],
    },
    affectations_pkey: {
      refusees: [{ titre: 'une affectation chargée avec l\'id d\'une autre', charger: (ctx) => [['affectations', [{ id: ctx.ids.affAdminTousA, ...ligne(ctx) }]]] }],
      permises: [{ titre: 'une affectation chargée avec un id libre', charger: (ctx) => [['affectations', [{ id: ctx.ids.affMcC1 + 1, ...ligne(ctx) }]]] }],
    },
    affectations_user_id_etablissement_id_unique: {
      refusees: [{ titre: 'le même compte affecté deux fois au même établissement', ecrire: nouveau((c) => ({ etablissement_id: c.ids.A1 })) }],
      permises: [
        { titre: 'le même compte affecté à un autre établissement', ecrire: nouveau() },
        { titre: 'un autre compte affecté au même établissement', avant: compteSansAffectation('A', 'administrateur', 'Arthur Admin'), ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDuCompte(tx, 'Arthur Admin'), etablissement_id: ctx.ids.A1 })) },
      ],
    },
    affectations_une_globale: {
      refusees: [{ titre: 'une seconde affectation à tous les établissements pour le même compte', ecrire: nouveau((c) => ({ user_id: c.ids.adminTousA, etablissement_id: null })) }],
      permises: [{
        titre: 'une affectation à tous les établissements pour un autre administrateur',
        avant: compteSansAffectation('A', 'administrateur', 'Arthur Admin'),
        ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDuCompte(tx, 'Arthur Admin'), etablissement_id: null })),
      }],
    },
    affectations_un_etablissement_par_membre: {
      refusees: [{
        titre: 'un membre avec un rôle dans un second établissement (chargé sans déclencheurs : le déclencheur le refuse avant)',
        sans_declencheurs: true,
        charger: (ctx) => [['affectations', [{ id: ctx.ids.affMcC1 + 1, ...ligne(ctx, { user_id: ctx.ids.respA1, etablissement_id: ctx.ids.A2, role: 'vendeur' }) }]]],
      }],
      permises: [
        { titre: 'le premier rôle d\'un membre', avant: membreDeA2, ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDeNadia(tx), role: 'vendeur', nomme_par: ctx.ids.pA })) },
        {
          titre: 'une seconde affectation sans rôle pour un membre (chargée sans déclencheurs)',
          sans_declencheurs: true,
          charger: (ctx) => [['affectations', [{ id: ctx.ids.affMcC1 + 1, ...ligne(ctx, { user_id: ctx.ids.respA1, etablissement_id: ctx.ids.A2, role: null }) }]]],
        },
      ],
    },
    affectations_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.C + 100 })) }],
      permises: [{ titre: 'la société du compte', ecrire: nouveau() }],
    },
    affectations_societe_id_nomme_par_foreign: {
      refusees: [
        { titre: 'nommé par le propriétaire d\'une autre société', motif: 'cible_absente', ecrire: modifier('affRespA1', (c) => ({ nomme_par: c.ids.pB })) },
        { titre: 'nommé par un compte qui n\'existe pas', motif: 'cible_absente', ecrire: modifier('affRespA1', (c) => ({ nomme_par: c.ids.mcC + 100 })) },
      ],
      permises: [
        { titre: 'nommé par un administrateur de la société', ecrire: modifier('affRespA1', (c) => ({ nomme_par: c.ids.adminTousA })) },
        { titre: 'sans auteur de la nomination', ecrire: modifier('affRespA1', { nomme_par: null }) },
      ],
    },
    affectations_societe_id_user_id_foreign: {
      refusees: [{
        titre: 'le compte d\'une autre société',
        motif: 'cible_absente',
        avant: compteSansAffectation('B', 'administrateur', 'Bérénice Admin'),
        ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDuCompte(tx, 'Bérénice Admin') })),
      }],
      permises: [{ titre: 'un compte de la société', ecrire: nouveau() }],
    },
    affectations_societe_id_etablissement_id_foreign: {
      refusees: [
        { titre: 'l\'établissement d\'une autre société', motif: 'cible_absente', ecrire: nouveau((c) => ({ etablissement_id: c.ids.B1 })) },
        {
          titre: 'une affectation chargée sans déclencheurs vers l\'établissement d\'une autre société (déplacer une affectation est refusé avant, par affectations_etablissement_jamais_change)',
          motif: 'cible_absente',
          sans_declencheurs: true,
          charger: (ctx) => [['affectations', [{ id: ctx.ids.affMcC1 + 1, ...ligne(ctx, { etablissement_id: ctx.ids.C1 }) }]]],
        },
      ],
      permises: [
        { titre: 'un établissement de la société', ecrire: nouveau() },
        { titre: 'tous les établissements', avant: compteSansAffectation('A', 'administrateur', 'Arthur Admin'), ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDuCompte(tx, 'Arthur Admin'), etablissement_id: null })) },
      ],
    },
    affectations_coherentes_avec_le_role: {
      refusees: [
        { titre: 'un rôle hors de la liste', motif: 'role_inconnu', avant: membreDeA2, ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDeNadia(tx), role: 'gerant' })) },
        { titre: 'une affectation du propriétaire', motif: 'compte_sans_affectation', ecrire: nouveau((c) => ({ user_id: c.ids.pA })) },
        { titre: 'une affectation de l\'expert-comptable', motif: 'compte_sans_affectation', ecrire: nouveau((c) => ({ user_id: c.ids.ecA })) },
        { titre: 'une affectation sans rôle pour un membre', motif: 'sans_role_hors_administrateur', avant: membreDeA2, ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDeNadia(tx) })) },
        { titre: 'un rôle pour un administrateur', motif: 'role_pour_un_administrateur', ecrire: nouveau({ role: 'vendeur' }) },
        { titre: 'un rôle pour un membre du cabinet', motif: 'role_pour_un_administrateur', ecrire: modifier('affMcC1', { role: 'observateur' }) },
        { titre: 'un membre du cabinet affecté à tous les établissements', motif: 'tous_les_etablissements_hors_administrateur', ecrire: nouveau((c) => ({ societe_id: c.ids.C, user_id: c.ids.mcC, etablissement_id: null })) },
        { titre: 'un membre affecté à tous les établissements', motif: 'tous_les_etablissements_hors_administrateur', avant: membreDeA2, ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDeNadia(tx), etablissement_id: null, role: 'vendeur' })) },
        { titre: 'un administrateur de tous les établissements affecté aussi à une sélection', motif: 'tous_et_une_selection', ecrire: nouveau((c) => ({ user_id: c.ids.adminTousA, etablissement_id: c.ids.A1 })) },
        { titre: 'un administrateur d\'une sélection affecté aussi à tous les établissements', motif: 'tous_et_une_selection', ecrire: nouveau({ etablissement_id: null }) },
        { titre: 'un responsable déplacé hors de l\'établissement de son identifiant', motif: 'hors_de_l_etablissement_de_l_identifiant', ecrire: modifier('affRespA1', (c) => ({ etablissement_id: c.ids.A2 })) },
        {
          titre: 'un membre dont l\'identifiant n\'a pas encore d\'établissement',
          motif: 'hors_de_l_etablissement_de_l_identifiant',
          avant: (ctx) => ecrire(ctx, (tx) => {
            const id = tx.inserer('users', ctx.compte(ctx.ids.A, 'membre', 'Nadia Membre')).id;
            tx.inserer('identifiants', { identifiant: '10000097', societe_id: ctx.ids.A, user_id: id, etablissement_id: null, created_at: ctx.horloge.instant });
          }),
          ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDeNadia(tx), role: 'vendeur' })),
        },
        { titre: 'un vendeur qui devient responsable avec client.view et produit.view', motif: 'cases_d_un_responsable', ecrire: modifier('affVendA1', { role: 'responsable' }) },
        { titre: 'un observateur qui devient responsable avec client.view', motif: 'cases_d_un_responsable', ecrire: modifier('affObsA1', { role: 'responsable' }) },
        { titre: 'un responsable avec les graphiques qui devient vendeur', motif: 'cases_refusees_au_vendeur', avant: ajouterUneCase('affRespA1', 'tableau_de_bord.graphiques'), ecrire: modifier('affRespA1', { role: 'vendeur' }) },
        { titre: 'un responsable qui ajoute des charges et devient observateur', motif: 'cases_refusees_au_vendeur', avant: ajouterUneCase('affRespA1', 'charges.ajouter'), ecrire: modifier('affRespA1', { role: 'observateur' }) },
        { titre: 'un vendeur avec les notes de frais qui devient observateur', motif: 'notes_de_frais_de_l_observateur', avant: ajouterUneCase('affVendA1', 'charges.notes_de_frais'), ecrire: modifier('affVendA1', { role: 'observateur' }) },
      ],
      permises: [
        { titre: 'un administrateur affecté à une sélection, sans rôle', ecrire: nouveau() },
        {
          titre: 'un membre du cabinet affecté sans rôle à un établissement du cabinet',
          avant: compteSansAffectation('C', 'membre_cabinet', 'Mila Cabinet'),
          ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { societe_id: ctx.ids.C, user_id: idDuCompte(tx, 'Mila Cabinet'), etablissement_id: ctx.ids.C1 })),
        },
        { titre: 'un vendeur dans l\'établissement de son identifiant', avant: membreDeA2, ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDeNadia(tx), role: 'vendeur' })) },
        { titre: 'un responsable qui devient vendeur avec documents.telecharger seul', ecrire: modifier('affRespA1', { role: 'vendeur' }) },
        { titre: 'un vendeur qui devient observateur avec client.view et produit.view', ecrire: modifier('affVendA1', { role: 'observateur' }) },
        {
          titre: 'un responsable avec ses trois cases',
          avant: (ctx) => { ajouterUneCase('affRespA1', 'tableau_de_bord.graphiques')(ctx); ajouterUneCase('affRespA1', 'charges.ajouter')(ctx); },
          ecrire: modifier('affRespA1', (c) => ({ nomme_par: c.ids.adminTousA })),
        },
        { titre: 'un vendeur avec les notes de frais', avant: ajouterUneCase('affVendA1', 'charges.notes_de_frais'), ecrire: modifier('affVendA1', (c) => ({ nomme_par: c.ids.adminTousA })) },
      ],
    },
  },
};
