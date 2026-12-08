/* Cas de la table autorisations_societe (regles.test.js). */
'use strict';

const ecrire = (ctx, fn) => ctx.moteur.transaction((tx) => fn(tx, ctx));
const ligne = (ctx, surcharges = {}) => ({ societe_id: ctx.ids.A, user_id: ctx.ids.adminSelA, autorisation: 'societe.fournisseurs.gerer', ...surcharges });
const nouveau = (surcharges = {}) => (tx, ctx) => tx.inserer('autorisations_societe', ligne(ctx, typeof surcharges === 'function' ? surcharges(ctx) : surcharges));
/** Bérénice, administratrice de B, affectée à tous les établissements de B dans la même transaction. */
const administrateurDeB = (ctx) => ecrire(ctx, (tx) => {
  const berenice = tx.inserer('users', ctx.compte(ctx.ids.B, 'administrateur', 'Bérénice Admin'));
  tx.inserer('affectations', { societe_id: ctx.ids.B, user_id: berenice.id, etablissement_id: null, role: null });
});
/** Arthur, nouvel administrateur de A, inséré dans la transaction du cas, encore sans affectation. */
const arthur = (tx, ctx) => tx.inserer('users', ctx.compte(ctx.ids.A, 'administrateur', 'Arthur Admin'));
/** L'affectation sans rôle, à tous les établissements de A, d'un compte. */
const affecterATous = (tx, ctx, compte) => tx.inserer('affectations', { societe_id: ctx.ids.A, user_id: compte.id, etablissement_id: null, role: null });
const PARAMETRES = 'societe.parametres.gerer';

module.exports = {
  table: 'autorisations_societe',
  valide: (ctx) => ligne(ctx),
  regles: {
    autorisations_societe_pkey: {
      refusees: [{ titre: 'la même autorisation deux fois pour le même compte', ecrire: nouveau((c) => ({ user_id: c.ids.adminTousA, autorisation: 'societe.etablissements.gerer' })) }],
      permises: [
        { titre: 'une autre autorisation pour le même compte', ecrire: nouveau((c) => ({ user_id: c.ids.adminTousA })) },
        { titre: 'la même autorisation pour un autre compte', ecrire: nouveau({ autorisation: 'societe.etablissements.gerer' }) },
      ],
    },
    autorisations_societe_societe_id_foreign: {
      refusees: [{ titre: 'une société qui n\'existe pas', motif: 'cible_absente', ecrire: nouveau((c) => ({ societe_id: c.ids.C + 100 })) }],
      permises: [{ titre: 'la société du compte', ecrire: nouveau() }],
    },
    autorisations_societe_societe_id_user_id_foreign: {
      refusees: [{
        titre: 'l\'administrateur d\'une autre société',
        motif: 'cible_absente',
        avant: administrateurDeB,
        ecrire: (tx, ctx) => tx.inserer('autorisations_societe', ligne(ctx, { user_id: tx.lire('users', { name: 'Bérénice Admin' })[0].id })),
      }],
      permises: [{ titre: 'un administrateur de la société', ecrire: nouveau() }],
    },
    autorisations_societe_autorisation_foreign: {
      refusees: [
        { titre: 'une autorisation absente du référentiel', motif: 'cible_absente', ecrire: nouveau({ autorisation: 'societe.tout' }) },
        { titre: 'une autorisation d\'établissement', motif: 'cible_absente', ecrire: nouveau({ autorisation: 'client.view' }) },
        { titre: 'la suppression d\'une autorisation du référentiel encore donnée', motif: 'ligne_visee', ecrire: (tx) => tx.supprimer('referentiel_autorisations_societe', 'societe.etablissements.gerer') },
      ],
      permises: [
        { titre: 'une autorisation du référentiel', ecrire: nouveau({ autorisation: 'societe.paie' }) },
        { titre: 'la suppression d\'une autorisation du référentiel que personne n\'a', ecrire: (tx) => tx.supprimer('referentiel_autorisations_societe', 'societe.paie') },
      ],
    },
    autorisations_societe_administrateur_seul: {
      refusees: [
        { titre: 'pour un membre', motif: 'compte_non_administrateur', ecrire: nouveau((c) => ({ user_id: c.ids.respA1 })) },
        { titre: 'pour le propriétaire', motif: 'compte_non_administrateur', ecrire: nouveau((c) => ({ user_id: c.ids.pA })) },
        { titre: 'pour l\'expert-comptable', motif: 'compte_non_administrateur', ecrire: nouveau((c) => ({ user_id: c.ids.ecA })) },
        { titre: 'pour un membre du cabinet', motif: 'compte_non_administrateur', ecrire: nouveau((c) => ({ societe_id: c.ids.C, user_id: c.ids.mcC })) },
        { titre: 'pour un compte qui n\'existe pas', motif: 'compte_non_administrateur', ecrire: nouveau((c) => ({ user_id: c.ids.mcC + 100 })) },
      ],
      permises: [
        { titre: 'pour un administrateur affecté à une sélection', ecrire: nouveau() },
        {
          titre: 'pour un administrateur encore sans affectation, affecté plus loin dans la même transaction',
          ecrire: (tx, ctx) => {
            const compte = arthur(tx, ctx);
            const autorisation = tx.inserer('autorisations_societe', ligne(ctx, { user_id: compte.id }));
            affecterATous(tx, ctx, compte);
            return autorisation;
          },
        },
      ],
    },
    autorisations_societe_parametres_avec_tous: {
      refusees: [
        { titre: 'pour un administrateur affecté à une sélection', motif: 'sans_acces_a_tous', ecrire: nouveau({ autorisation: PARAMETRES }) },
        {
          titre: 'pour un administrateur encore sans affectation, même affecté à tous plus loin dans la transaction',
          motif: 'sans_acces_a_tous',
          ecrire: (tx, ctx) => {
            const compte = arthur(tx, ctx);
            const autorisation = tx.inserer('autorisations_societe', ligne(ctx, { user_id: compte.id, autorisation: PARAMETRES }));
            affecterATous(tx, ctx, compte);
            return autorisation;
          },
        },
      ],
      permises: [
        { titre: 'pour un administrateur affecté à tous les établissements', ecrire: nouveau((c) => ({ user_id: c.ids.adminTousA, autorisation: PARAMETRES })) },
        {
          titre: 'pour un nouvel administrateur affecté à tous les établissements plus tôt dans la transaction',
          ecrire: (tx, ctx) => {
            const compte = arthur(tx, ctx);
            affecterATous(tx, ctx, compte);
            return tx.inserer('autorisations_societe', ligne(ctx, { user_id: compte.id, autorisation: PARAMETRES }));
          },
        },
        { titre: 'une autre autorisation pour un administrateur d\'une sélection', ecrire: nouveau() },
      ],
    },
  },
};
