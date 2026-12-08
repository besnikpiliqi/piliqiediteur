/* Cas de la table users (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
/**
 * Un nouveau compte de la société ; un administrateur reçoit dans la même transaction son affectation à tous les
 * établissements (users_administrateur_avec_une_portee le veut à la fin de la transaction).
 */
const nouveau = (societe, role, surcharges = {}) => (tx, ctx) => {
  const compte = tx.inserer('users', ctx.compte(ctx.ids[societe], role, 'Nouveau Compte', typeof surcharges === 'function' ? surcharges(ctx) : surcharges));
  if (compte.role_societe === 'administrateur') {
    affecterATous(tx, compte);
  }
  return compte;
};
/** L'affectation sans rôle, à tous les établissements, d'un administrateur. */
const affecterATous = (tx, compte) => tx.inserer('affectations', { societe_id: compte.societe_id, user_id: compte.id, etablissement_id: null, role: null });
/** Un administrateur inséré seul, sans aucune affectation. */
const administrateurSeul = (tx, ctx) => tx.inserer('users', ctx.compte(ctx.ids.A, 'administrateur', 'Administrateur Seul'));
const modifier = (cle, valeurs) => (tx, ctx) => tx.modifier('users', ctx.ids[cle], typeof valeurs === 'function' ? valeurs(ctx) : valeurs);

/** Une nouvelle société, sans propriétaire, dont l'id se retrouve par son SIREN. */
function nouvelleSociete(ctx) {
  ecrire(ctx, (tx) => tx.inserer('societes', ctx.societe(ctx.SIRENS.libre1, 'entreprise')));
}
function idDeLaNouvelleSociete(tx, ctx) {
  return tx.lire('societes', { siren: ctx.SIRENS.libre1 })[0].id;
}
const proprietaireDeLaNouvelleSociete = (surcharges) => (tx, ctx) => tx.inserer('users', {
  ...ctx.compte(idDeLaNouvelleSociete(tx, ctx), 'proprietaire', 'Nina Neuve'), ...surcharges,
});

/**
 * adminTousA ne garde que son autorisation de société : son affectation à tous les établissements et ses cases partent,
 * dans la transaction du cas (un administrateur ne reste jamais sans affectation à la fin d'une transaction).
 */
function sansAffectationDAdminTousA(tx, ctx) {
  tx.supprimer('autorisations_affectations', { affectation_id: ctx.ids.affAdminTousA, autorisation: 'client.view' });
  tx.supprimer('autorisations_affectations', { affectation_id: ctx.ids.affAdminTousA, autorisation: 'produit.view' });
  tx.supprimer('affectations', ctx.ids.affAdminTousA);
}

module.exports = {
  table: 'users',
  valide: (ctx) => ctx.compte(ctx.ids.A, 'membre', 'Nouveau Membre', { cree_par: ctx.ids.pA }),
  regles: {
    users_statut_connu: {
      refusees: [
        { titre: 'un statut hors de la liste', ecrire: modifier('vendA1', { statut: 'bloque', numero_des_sessions: 1 }) },
        { titre: 'un statut connu écrit en majuscules', ecrire: modifier('vendA1', { statut: 'SUSPENDU', numero_des_sessions: 1 }) },
        { titre: 'un statut vide', ecrire: modifier('vendA1', { statut: '', numero_des_sessions: 1 }) },
      ],
      permises: [
        { titre: 'le statut actif', ecrire: nouveau('A', 'administrateur', { statut: 'actif' }) },
        { titre: 'le statut suspendu', ecrire: modifier('vendA1', { statut: 'suspendu', numero_des_sessions: 1 }) },
        { titre: 'le statut retiré', ecrire: modifier('vendA1', { statut: 'retire', numero_des_sessions: 1 }) },
      ],
    },
    users_pkey: {
      refusees: [{ titre: 'un compte chargé avec l\'id d\'un autre', charger: (ctx) => [['users', [{ id: ctx.ids.adminTousA, ...ctx.compte(ctx.ids.A, 'administrateur', 'Double') }]]] }],
      permises: [{ titre: 'un compte chargé avec un id libre', charger: (ctx) => [['users', [{ id: ctx.ids.mcC + 1, ...ctx.compte(ctx.ids.A, 'membre', 'Libre') }]]] }],
    },
    users_uuid_unique: {
      refusees: [{ titre: 'l\'uuid d\'un compte d\'une autre société', ecrire: (tx, ctx) => nouveau('A', 'administrateur', { uuid: tx.un('users', ctx.ids.pB).uuid })(tx, ctx) }],
      permises: [{ titre: 'un uuid neuf', ecrire: nouveau('A', 'administrateur', { uuid: '00000000-0000-4000-8000-0000000ddddd' }) }],
    },
    users_nouvelle_adresse_jeton_hache_unique: {
      refusees: [{
        titre: 'le jeton haché d\'un changement d\'adresse d\'un autre compte, dans une autre société',
        avant: (ctx) => ecrire(ctx, modifier('pB', (c) => ({ nouvelle_adresse: 'bruno@exemple.fr', nouvelle_adresse_jeton_hache: c.empreinte(77) }))),
        ecrire: nouveau('A', 'administrateur', (c) => ({ nouvelle_adresse: 'autre@exemple.fr', nouvelle_adresse_jeton_hache: c.empreinte(77) })),
      }],
      permises: [
        { titre: 'un jeton différent', ecrire: nouveau('A', 'administrateur', (c) => ({ nouvelle_adresse_jeton_hache: c.empreinte(78) })) },
        { titre: 'deux comptes sans jeton (NULL distincts)', ecrire: (tx, ctx) => [nouveau('A', 'administrateur')(tx, ctx), nouveau('A', 'administrateur')(tx, ctx)] },
      ],
    },
    users_societe_id_id_unique: {
      sans_refus: 'unicite_impliquee_par_la_cle_primaire',
      permises: [{ titre: 'un nouveau compte', ecrire: nouveau('A', 'administrateur') }],
    },
    users_un_proprietaire_par_societe: {
      refusees: [{ titre: 'un second propriétaire', ecrire: nouveau('A', 'proprietaire', { email: 'second@exemple.fr', email_verified_at: '2027-11-02T09:00:00.000Z' }) }],
      permises: [
        { titre: 'le propriétaire d\'une nouvelle société', avant: nouvelleSociete, ecrire: proprietaireDeLaNouvelleSociete({}) },
        {
          titre: 'un nouveau propriétaire après que l\'ancien a quitté ce rôle',
          avant: (ctx) => ecrire(ctx, (tx) => affecterATous(tx, tx.modifier('users', ctx.ids.pA, { role_societe: 'administrateur', email: null, email_verified_at: null }))),
          ecrire: nouveau('A', 'proprietaire', { email: 'paule.ardent@exemple.fr', email_verified_at: '2027-12-03T08:00:00.000Z' }),
        },
      ],
    },
    users_adresse_de_connexion: {
      refusees: [{
        titre: 'l\'adresse de connexion du propriétaire d\'une autre société',
        avant: nouvelleSociete,
        ecrire: proprietaireDeLaNouvelleSociete({ email: 'paule.ardent@exemple.fr', email_verified_at: '2027-12-03T08:00:00.000Z' }),
      }],
      permises: [
        { titre: 'la même adresse pour un compte qui n\'est pas propriétaire', ecrire: nouveau('A', 'administrateur', { email: 'paule.ardent@exemple.fr' }) },
        { titre: 'une autre adresse', avant: nouvelleSociete, ecrire: proprietaireDeLaNouvelleSociete({ email: 'nina.neuve@exemple.fr', email_verified_at: '2027-12-03T08:00:00.000Z' }) },
      ],
    },
    users_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: (tx, ctx) => tx.inserer('users', ctx.compte(ctx.ids.C + 100, 'administrateur', 'Sans Société')) }],
      permises: [{ titre: 'une société qui existe', ecrire: nouveau('B', 'administrateur') }],
    },
    users_societe_id_cree_par_foreign: {
      refusees: [
        { titre: 'créé par le compte d\'une autre société', motif: 'cible_absente', ecrire: nouveau('A', 'administrateur', (c) => ({ cree_par: c.ids.pB })) },
        { titre: 'créé par un compte qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau('A', 'administrateur', (c) => ({ cree_par: c.ids.mcC + 100 })) },
      ],
      permises: [{ titre: 'créé par le propriétaire de la société', ecrire: nouveau('A', 'administrateur', (c) => ({ cree_par: c.ids.pA })) }],
    },
    users_societe_id_acces_redonne_par_foreign: {
      refusees: [{
        titre: 'accès redonné par le compte d\'une autre société',
        motif: 'cible_absente',
        ecrire: modifier('vendA1', (c) => ({ acces_redonne_par: c.ids.pC, acces_redonne_le: c.horloge.instant, numero_des_sessions: 1 })),
      }],
      permises: [{ titre: 'accès redonné par le propriétaire', ecrire: modifier('vendA1', (c) => ({ acces_redonne_par: c.ids.pA, acces_redonne_le: c.horloge.instant, numero_des_sessions: 1 })) }],
    },
    users_societe_id_statut_change_par_foreign: {
      refusees: [{ titre: 'statut changé par le compte d\'une autre société', motif: 'cible_absente', ecrire: modifier('vendA1', (c) => ({ statut: 'suspendu', statut_change_par: c.ids.vendB1, numero_des_sessions: 1 })) }],
      permises: [{ titre: 'statut changé par un administrateur de la société', ecrire: modifier('vendA1', (c) => ({ statut: 'suspendu', statut_change_par: c.ids.adminTousA, numero_des_sessions: 1 })) }],
    },
    users_expert_comptable_de_sa_declaration: {
      refusees: [
        { titre: 'un expert-comptable sans adresse', motif: 'sans_adresse', ecrire: nouveau('A', 'expert_comptable') },
        { titre: 'un compte qui quitte le rôle d\'expert-comptable', motif: 'role_pris_ou_quitte', ecrire: modifier('ecA', { role_societe: 'administrateur' }) },
        { titre: 'un compte qui prend le rôle d\'expert-comptable', motif: 'role_pris_ou_quitte', ecrire: modifier('adminSelA', { role_societe: 'expert_comptable', email: 'agnes@exemple.fr' }) },
      ],
      permises: [
        { titre: 'un expert-comptable avec son adresse, encore sans ligne de comptes_expert_comptable', ecrire: nouveau('A', 'expert_comptable', { email: 'nouvel.expert@exemple.fr' }) },
        { titre: 'un expert-comptable retiré, sans adresse', ecrire: modifier('ecA', { statut: 'retire', email: null, numero_des_sessions: 1 }) },
        { titre: 'l\'expert-comptable qui garde son rôle', ecrire: modifier('ecA', { name: 'Élise Comptable-Martin' }) },
      ],
    },
    users_role_coherent_avec_les_droits: {
      refusees: [
        { titre: 'un rôle hors de la liste', motif: 'role_inconnu', ecrire: nouveau('A', 'collaborateur') },
        { titre: 'un administrateur affecté, sans autorisation de société, qui devient propriétaire', motif: 'droits_d_un_compte_sans_droits', ecrire: modifier('adminSelA', { role_societe: 'proprietaire' }) },
        {
          titre: 'un administrateur qui n\'a qu\'une autorisation de société et devient propriétaire',
          motif: 'droits_d_un_compte_sans_droits',
          ecrire: (tx, ctx) => {
            sansAffectationDAdminTousA(tx, ctx);
            return tx.modifier('users', ctx.ids.adminTousA, { role_societe: 'proprietaire' });
          },
        },
        { titre: 'un membre du cabinet dans une entreprise', motif: 'membre_cabinet_hors_d_un_cabinet', ecrire: nouveau('A', 'membre_cabinet') },
        { titre: 'un administrateur dans un cabinet', motif: 'role_d_entreprise_dans_un_cabinet', ecrire: nouveau('C', 'administrateur') },
        { titre: 'un membre dans un cabinet', motif: 'role_d_entreprise_dans_un_cabinet', ecrire: nouveau('C', 'membre') },
        { titre: 'un expert-comptable dans un cabinet', motif: 'role_d_entreprise_dans_un_cabinet', ecrire: nouveau('C', 'expert_comptable', { email: 'expert@exemple.fr' }) },
        {
          titre: 'un membre du cabinet qui a une autorisation de société',
          motif: 'droits_refuses_au_membre_cabinet',
          avant: (ctx) => ctx.moteur.charger([['autorisations_societe', [{ societe_id: ctx.ids.C, user_id: ctx.ids.mcC, autorisation: 'societe.paie' }]]]),
          ecrire: modifier('mcC', { name: 'Marc Collaborateur-Durand' }),
        },
        {
          titre: 'un membre du cabinet affecté à tous les établissements',
          motif: 'droits_refuses_au_membre_cabinet',
          avant: (ctx) => ctx.moteur.charger([['affectations', [{ id: ctx.ids.affMcC1 + 100, societe_id: ctx.ids.C, user_id: ctx.ids.mcC, etablissement_id: null, role: null }]]]),
          ecrire: modifier('mcC', { name: 'Marc Collaborateur-Durand' }),
        },
        { titre: 'un membre avec un rôle d\'établissement qui devient administrateur', motif: 'administrateur_avec_une_affectation_de_membre', ecrire: modifier('respA1', { role_societe: 'administrateur' }) },
        { titre: 'un administrateur affecté sans rôle qui devient membre', motif: 'membre_avec_des_droits_d_administrateur', ecrire: modifier('adminSelA', { role_societe: 'membre' }) },
        {
          titre: 'un administrateur qui n\'a qu\'une autorisation de société et devient membre',
          motif: 'membre_avec_des_droits_d_administrateur',
          ecrire: (tx, ctx) => {
            sansAffectationDAdminTousA(tx, ctx);
            return tx.modifier('users', ctx.ids.adminTousA, { role_societe: 'membre' });
          },
        },
        { titre: 'le propriétaire d\'une nouvelle société, adresse non confirmée', motif: 'adresse_du_proprietaire_non_confirmee', avant: nouvelleSociete, ecrire: proprietaireDeLaNouvelleSociete({ email: 'nina@exemple.fr' }) },
        { titre: 'un propriétaire dont le mot de passe est l\'identifiant', motif: 'mot_de_passe_identifiant_interdit', ecrire: modifier('pA', { mot_de_passe_est_l_identifiant: true }) },
        { titre: 'un membre du cabinet dont le mot de passe est l\'identifiant', motif: 'mot_de_passe_identifiant_interdit', ecrire: nouveau('C', 'membre_cabinet', { mot_de_passe_est_l_identifiant: true }) },
        { titre: 'un expert-comptable dont le mot de passe est l\'identifiant', motif: 'mot_de_passe_identifiant_interdit', ecrire: modifier('ecA', { mot_de_passe_est_l_identifiant: true }) },
      ],
      permises: [
        { titre: 'un administrateur affecté à tous les établissements, sans autorisation de société', ecrire: nouveau('A', 'administrateur') },
        { titre: 'un membre du cabinet dans le cabinet', ecrire: nouveau('C', 'membre_cabinet') },
        { titre: 'un propriétaire sans adresse', avant: nouvelleSociete, ecrire: proprietaireDeLaNouvelleSociete({}) },
        { titre: 'un propriétaire à l\'adresse confirmée', avant: nouvelleSociete, ecrire: proprietaireDeLaNouvelleSociete({ email: 'nina@exemple.fr', email_verified_at: '2027-12-03T08:00:00.000Z' }) },
        { titre: 'un membre dont le mot de passe est l\'identifiant', ecrire: modifier('obsA1', { mot_de_passe_est_l_identifiant: true }) },
        {
          titre: 'un administrateur sans affectation ni autorisation qui devient propriétaire, la place libre (l\'ancien propriétaire devient administrateur affecté)',
          ecrire: (tx, ctx) => {
            sansAffectationDAdminTousA(tx, ctx);
            tx.supprimer('autorisations_societe', { user_id: ctx.ids.adminTousA, autorisation: 'societe.etablissements.gerer' });
            affecterATous(tx, tx.modifier('users', ctx.ids.pA, { role_societe: 'administrateur' }));
            return tx.modifier('users', ctx.ids.adminTousA, { role_societe: 'proprietaire' });
          },
        },
        {
          titre: 'un membre sans affectation qui devient administrateur avec son affectation',
          avant: (ctx) => ecrire(ctx, nouveau('A', 'membre')),
          ecrire: (tx) => affecterATous(tx, tx.modifier('users', tx.lire('users', { name: 'Nouveau Compte' })[0].id, { role_societe: 'administrateur' })),
        },
      ],
    },
    users_nom_non_vide: {
      refusees: [
        { titre: 'un nom vide', ecrire: nouveau('A', 'membre', { name: '' }) },
        { titre: 'un nom fait d\'espaces', ecrire: nouveau('A', 'membre', { name: '   ' }) },
        { titre: 'un nom vidé ensuite', ecrire: modifier('vendA1', { name: ' ' }) },
      ],
      permises: [
        { titre: 'un nom d\'une lettre', ecrire: nouveau('A', 'membre', { name: 'V' }) },
        { titre: 'un nom changé', ecrire: modifier('vendA1', { name: 'Vera Vendeuse-Martin' }) },
      ],
    },
    users_administrateur_avec_une_portee: {
      refusees: [
        { titre: 'un administrateur créé sans affectation', motif: 'sans_affectation', ecrire: administrateurSeul },
        {
          titre: 'un administrateur créé avec son affectation, retirée dans la même transaction',
          motif: 'sans_affectation',
          ecrire: (tx, ctx) => {
            const compte = administrateurSeul(tx, ctx);
            tx.supprimer('affectations', affecterATous(tx, compte).id);
            return compte;
          },
        },
        {
          titre: 'un membre sans affectation qui devient administrateur sans affectation',
          motif: 'sans_affectation',
          avant: (ctx) => ecrire(ctx, nouveau('A', 'membre')),
          ecrire: (tx) => tx.modifier('users', tx.lire('users', { name: 'Nouveau Compte' })[0].id, { role_societe: 'administrateur' }),
        },
        { titre: 'le propriétaire qui devient administrateur sans affectation', motif: 'sans_affectation', ecrire: modifier('pA', { role_societe: 'administrateur', email: null, email_verified_at: null }) },
      ],
      permises: [
        { titre: 'un administrateur créé avec son affectation à tous les établissements', ecrire: nouveau('A', 'administrateur') },
        {
          titre: 'un administrateur créé avec une affectation à une sélection, écrite après lui',
          ecrire: (tx, ctx) => {
            const compte = administrateurSeul(tx, ctx);
            tx.inserer('affectations', { societe_id: ctx.ids.A, user_id: compte.id, etablissement_id: ctx.ids.A2, role: null });
            return compte;
          },
        },
        {
          titre: 'un administrateur créé sans affectation qui devient membre avant la fin de la transaction',
          ecrire: (tx, ctx) => tx.modifier('users', administrateurSeul(tx, ctx).id, { role_societe: 'membre' }),
        },
        { titre: 'un administrateur affecté renommé', ecrire: modifier('adminSelA', { name: 'Agnès Sélection-Martin' }) },
        { titre: 'un administrateur affecté suspendu', ecrire: modifier('adminTousA', { statut: 'suspendu', numero_des_sessions: 1 }) },
      ],
    },
    users_sessions_fermees_sans_retour: {
      refusees: [
        { titre: 'le numéro des sessions qui baisse de un', motif: 'numero_qui_baisse', avant: (ctx) => ecrire(ctx, modifier('vendA1', { numero_des_sessions: 2 })), ecrire: modifier('vendA1', { numero_des_sessions: 1 }) },
        { titre: 'le numéro des sessions qui revient à zéro', motif: 'numero_qui_baisse', avant: (ctx) => ecrire(ctx, modifier('vendA1', { numero_des_sessions: 1 })), ecrire: modifier('vendA1', { numero_des_sessions: 0 }) },
        { titre: 'une suspension qui fait baisser le numéro', motif: 'numero_qui_baisse', avant: (ctx) => ecrire(ctx, modifier('vendA1', { numero_des_sessions: 1 })), ecrire: modifier('vendA1', { statut: 'suspendu', numero_des_sessions: 0 }) },
        { titre: 'une suspension sans fermeture', motif: 'statut_sans_fermeture', ecrire: modifier('vendA1', { statut: 'suspendu' }) },
        { titre: 'un retrait sans fermeture', motif: 'statut_sans_fermeture', ecrire: modifier('vendA1', { statut: 'retire' }) },
        {
          titre: 'le retrait d\'un compte suspendu, sans nouvelle fermeture',
          motif: 'statut_sans_fermeture',
          avant: (ctx) => ecrire(ctx, modifier('vendA1', { statut: 'suspendu', numero_des_sessions: 1 })),
          ecrire: modifier('vendA1', { statut: 'retire' }),
        },
        {
          titre: 'un accès redonné sans fermeture',
          motif: 'acces_redonne_sans_fermeture',
          ecrire: modifier('vendA1', (c) => ({ acces_redonne_le: c.horloge.instant, acces_redonne_par: c.ids.pA, acces_redonne_mode: 'absent' })),
        },
        {
          titre: 'un second accès redonné, une milliseconde plus tard, sans fermeture',
          motif: 'acces_redonne_sans_fermeture',
          avant: (ctx) => ecrire(ctx, modifier('vendA1', { acces_redonne_le: '2027-12-03T09:00:00.000Z', acces_redonne_par: ctx.ids.pA, numero_des_sessions: 1 })),
          ecrire: modifier('vendA1', { acces_redonne_le: '2027-12-03T09:00:00.001Z' }),
        },
      ],
      permises: [
        { titre: 'une modification sans statut ni accès, le numéro inchangé', ecrire: modifier('vendA1', { name: 'Vera Vendeuse-Martin' }) },
        { titre: 'le numéro des sessions qui augmente de un, sans autre changement', ecrire: modifier('vendA1', { numero_des_sessions: 1 }) },
        { titre: 'une suspension qui augmente le numéro de un', ecrire: modifier('vendA1', { statut: 'suspendu', numero_des_sessions: 1 }) },
        { titre: 'un retrait qui l\'augmente de deux', ecrire: modifier('vendA1', { statut: 'retire', numero_des_sessions: 2 }) },
        {
          titre: 'le retrait d\'un compte suspendu, qui augmente de nouveau le numéro',
          avant: (ctx) => ecrire(ctx, modifier('vendA1', { statut: 'suspendu', numero_des_sessions: 1 })),
          ecrire: modifier('vendA1', { statut: 'retire', numero_des_sessions: 2 }),
        },
        {
          titre: 'la réactivation, le numéro inchangé',
          avant: (ctx) => ecrire(ctx, modifier('vendA1', { statut: 'suspendu', numero_des_sessions: 1 })),
          ecrire: modifier('vendA1', { statut: 'actif' }),
        },
        {
          titre: 'la réintégration, le numéro inchangé',
          avant: (ctx) => ecrire(ctx, modifier('vendA1', { statut: 'retire', numero_des_sessions: 1 })),
          ecrire: modifier('vendA1', { statut: 'actif' }),
        },
        {
          titre: 'un compte suspendu réécrit sans changer de statut, le numéro inchangé',
          avant: (ctx) => ecrire(ctx, modifier('vendA1', { statut: 'suspendu', numero_des_sessions: 1 })),
          ecrire: modifier('vendA1', { statut: 'suspendu', name: 'Vera Vendeuse-Martin' }),
        },
        { titre: 'un accès redonné qui augmente le numéro de un', ecrire: modifier('vendA1', (c) => ({ acces_redonne_le: c.horloge.instant, acces_redonne_par: c.ids.pA, numero_des_sessions: 1 })) },
        {
          titre: 'le même instant d\'accès redonné réécrit, le numéro inchangé',
          avant: (ctx) => ecrire(ctx, modifier('vendA1', { acces_redonne_le: '2027-12-03T09:00:00.000Z', acces_redonne_par: ctx.ids.pA, numero_des_sessions: 1 })),
          ecrire: modifier('vendA1', { acces_redonne_le: '2027-12-03T09:00:00.000Z', name: 'Vera Vendeuse-Martin' }),
        },
        {
          titre: 'l\'effacement de l\'accès redonné, le numéro inchangé',
          avant: (ctx) => ecrire(ctx, modifier('vendA1', { acces_redonne_le: '2027-12-03T09:00:00.000Z', acces_redonne_par: ctx.ids.pA, numero_des_sessions: 1 })),
          ecrire: modifier('vendA1', { acces_redonne_le: null, acces_redonne_par: null }),
        },
        { titre: 'un nouveau compte créé suspendu (l\'insertion n\'a aucune session à fermer)', ecrire: nouveau('A', 'administrateur', { statut: 'suspendu' }) },
      ],
    },
  },
};
