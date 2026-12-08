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
/** Un nouveau compte de `societe` avec le rôle `role`, sans affectation (un membre du cabinet, qui n'en a pas besoin). */
const compteSansAffectation = (societe, role, nom) => (ctx) => ecrire(ctx, (tx) => tx.inserer('users', ctx.compte(ctx.ids[societe], role, nom)));
const idDuCompte = (tx, nom) => tx.lire('users', { name: nom })[0].id;
/**
 * Arthur, nouvel administrateur de A, inséré dans la transaction du cas avec sa première affectation (sans rôle) à
 * `etablissement` (null : tous les établissements) : un administrateur n'est jamais sans affectation à la fin d'une
 * transaction (users_administrateur_avec_une_portee).
 */
const arthurAffecte = (etablissement) => (tx, ctx) => {
  const arthur = tx.inserer('users', ctx.compte(ctx.ids.A, 'administrateur', 'Arthur Admin'));
  return tx.inserer('affectations', ligne(ctx, { user_id: arthur.id, etablissement_id: etablissement === null ? null : ctx.ids[etablissement] }));
};
/** Bérénice, administratrice de B affectée à B1 seul (avant le cas). */
const bereniceDeB1 = (ctx) => ecrire(ctx, (tx) => {
  const berenice = tx.inserer('users', ctx.compte(ctx.ids.B, 'administrateur', 'Bérénice Admin'));
  tx.inserer('affectations', { societe_id: ctx.ids.B, user_id: berenice.id, etablissement_id: ctx.ids.B1, role: null });
});
/** Ferme ou suspend un établissement (avant le cas). */
const fermer = (cle, statut = 'ferme') => (ctx) => ecrire(ctx, (tx) => tx.modifier('etablissements', ctx.ids[cle], statut === 'ferme' ? { statut, motif_fermeture: 'temporaire' } : { statut }));
/** Retire une affectation et ses cases, dans la transaction du cas. */
const retirer = (cle) => (tx, ctx) => {
  tx.lire('autorisations_affectations', { affectation_id: ctx.ids[cle] })
    .forEach((ligneDeCase) => tx.supprimer('autorisations_affectations', { affectation_id: ligneDeCase.affectation_id, autorisation: ligneDeCase.autorisation }));
  return tx.supprimer('affectations', ctx.ids[cle]);
};
/** Agnès (adminSelA) affectée en plus à A2, avant le cas. */
const agnesAussiDansA2 = (ctx) => ecrire(ctx, (tx) => tx.inserer('affectations', ligne(ctx)));
const idAgnesDansA2 = (tx, ctx) => tx.lire('affectations', { user_id: ctx.ids.adminSelA, etablissement_id: ctx.ids.A2 })[0].id;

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
        { titre: 'un autre compte affecté au même établissement', ecrire: arthurAffecte('A1') },
      ],
    },
    affectations_une_globale: {
      refusees: [{ titre: 'une seconde affectation à tous les établissements pour le même compte', ecrire: nouveau((c) => ({ user_id: c.ids.adminTousA, etablissement_id: null })) }],
      permises: [{ titre: 'une affectation à tous les établissements pour un autre administrateur', ecrire: arthurAffecte(null) }],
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
        avant: bereniceDeB1,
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
        { titre: 'tous les établissements', ecrire: arthurAffecte(null) },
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
    affectations_dans_un_etablissement_ouvert: {
      refusees: [
        {
          titre: 'un vendeur ajouté dans un établissement fermé',
          motif: 'membre_ajoute',
          avant: (ctx) => { membreDeA2(ctx); fermer('A2')(ctx); },
          ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDeNadia(tx), role: 'vendeur', nomme_par: ctx.ids.pA })),
        },
        {
          titre: 'un vendeur ajouté dans un établissement suspendu',
          motif: 'membre_ajoute',
          avant: (ctx) => { membreDeA2(ctx); fermer('A2', 'suspendu')(ctx); },
          ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDeNadia(tx), role: 'vendeur', nomme_par: ctx.ids.pA })),
        },
        { titre: 'un vendeur retiré d\'un établissement fermé', motif: 'membre_retire', avant: fermer('A1'), ecrire: retirer('affVendA1') },
        { titre: 'un vendeur qui devient observateur dans un établissement fermé', motif: 'role_ou_compte_change', avant: fermer('A1'), ecrire: modifier('affVendA1', { role: 'observateur' }) },
        { titre: 'un responsable qui devient vendeur dans un établissement suspendu', motif: 'role_ou_compte_change', avant: fermer('A1', 'suspendu'), ecrire: modifier('affRespA1', { role: 'vendeur' }) },
        { titre: 'l\'affectation d\'un vendeur passée à un autre membre dans un établissement fermé', motif: 'role_ou_compte_change', avant: fermer('A1'), ecrire: modifier('affVendA1', (c) => ({ user_id: c.ids.obsA1 })) },
      ],
      permises: [
        { titre: 'un vendeur ajouté dans un établissement ouvert', avant: membreDeA2, ecrire: (tx, ctx) => tx.inserer('affectations', ligne(ctx, { user_id: idDeNadia(tx), role: 'vendeur', nomme_par: ctx.ids.pA })) },
        { titre: 'un vendeur retiré d\'un établissement ouvert', ecrire: retirer('affVendA1') },
        { titre: 'une affectation sans rôle d\'un administrateur ajoutée dans un établissement fermé', avant: fermer('A2'), ecrire: nouveau() },
        {
          titre: 'une affectation sans rôle d\'un administrateur retirée d\'un établissement fermé',
          avant: (ctx) => { agnesAussiDansA2(ctx); fermer('A2')(ctx); },
          ecrire: (tx, ctx) => tx.supprimer('affectations', idAgnesDansA2(tx, ctx)),
        },
        { titre: 'l\'affectation d\'un vendeur d\'un établissement fermé réécrite sans changer de rôle ni de compte', avant: fermer('A1'), ecrire: modifier('affVendA1', (c) => ({ role: 'vendeur', nomme_par: c.ids.adminTousA })) },
      ],
    },
    affectations_portee_de_l_administrateur: {
      refusees: [
        { titre: 'la seule affectation d\'un administrateur retirée', motif: 'administrateur_sans_affectation', ecrire: retirer('affAdminSelA') },
        {
          titre: 'la seule affectation d\'un administrateur passée à un autre administrateur',
          motif: 'administrateur_sans_affectation',
          avant: (ctx) => ecrire(ctx, arthurAffecte('A2')),
          ecrire: (tx, ctx) => tx.modifier('affectations', ctx.ids.affAdminSelA, { user_id: idDuCompte(tx, 'Arthur Admin') }),
        },
        {
          titre: 'l\'affectation à tous les établissements remplacée par une sélection pour un administrateur qui gère les paramètres de la société',
          motif: 'parametres_sans_acces_a_tous',
          avant: (ctx) => ecrire(ctx, (tx) => tx.inserer('autorisations_societe', { societe_id: ctx.ids.A, user_id: ctx.ids.adminTousA, autorisation: 'societe.parametres.gerer' })),
          ecrire: (tx, ctx) => {
            retirer('affAdminTousA')(tx, ctx);
            return tx.inserer('affectations', ligne(ctx, { user_id: ctx.ids.adminTousA, etablissement_id: ctx.ids.A1 }));
          },
        },
      ],
      permises: [
        {
          titre: 'une sélection remplacée par une autre dans la même transaction',
          ecrire: (tx, ctx) => {
            retirer('affAdminSelA')(tx, ctx);
            return tx.inserer('affectations', ligne(ctx));
          },
        },
        {
          titre: 'une sélection remplacée par tous les établissements dans la même transaction',
          ecrire: (tx, ctx) => {
            retirer('affAdminSelA')(tx, ctx);
            return tx.inserer('affectations', ligne(ctx, { etablissement_id: null }));
          },
        },
        { titre: 'une affectation d\'administrateur retirée, une autre restant', avant: agnesAussiDansA2, ecrire: (tx, ctx) => tx.supprimer('affectations', idAgnesDansA2(tx, ctx)) },
        {
          titre: 'l\'affectation à tous les établissements remplacée par une sélection pour un administrateur qui ne gère pas les paramètres',
          ecrire: (tx, ctx) => {
            retirer('affAdminTousA')(tx, ctx);
            return tx.inserer('affectations', ligne(ctx, { user_id: ctx.ids.adminTousA, etablissement_id: ctx.ids.A1 }));
          },
        },
        { titre: 'l\'affectation d\'un membre retirée', ecrire: retirer('affVendA1') },
        { titre: 'une affectation d\'administrateur réécrite pour le même compte', ecrire: modifier('affAdminSelA', (c) => ({ user_id: c.ids.adminSelA })) },
      ],
    },
  },
};
