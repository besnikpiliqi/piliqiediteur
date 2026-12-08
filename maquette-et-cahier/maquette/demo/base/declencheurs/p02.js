/* Déclencheurs de la partie 2 de cahier/2 (journal d'audit et vérification) : le déclencheur nommé de l'auteur d'une
   entrée du journal et les options des familles dont la phrase change la règle. Chacun suit sa phrase de cahier/2,
   citée au-dessus de son code. */
(() => {
  'use strict';

  const CATEGORIE_DE_LA_VERIFICATION = 'verification';
  const STATUTS_DE_FIN_DE_RELATION = ['revoquee', 'resiliee'];

  /* journal_audit_effacement_apres_expiration_delete : « laisse effacer une entrée dont expire_le est passée et, sans
     expire_le, une entrée de la catégorie verification dont la société, révoquée ou résiliée (statut revoquee ou
     resiliee), a passé sa date verification_conservee_jusqu_au ; refuse toute autre suppression. » La famille laisse
     déjà effacer une entrée dont expire_le est passée ; l'option ajoute la seconde branche. */
  /* journal_audit_auteur_de_la_societe_ou_de_son_cabinet : « à l'insertion, refuse un auteur (auteur_id) qui n'est ni
     un compte de la société de l'entrée ni un compte d'un cabinet que liens_cabinet lie à cette société ; un auteur
     vide (l'éditeur, un traitement) passe, un compte absent est refusé par la clé auteur_id. » liens_cabinet n'est en
     service qu'au module 14 : jusque-là, tx.lire la rend vide et seul un compte de la société passe. */
  DECLENCHEURS.ajouter('journal_audit_auteur_de_la_societe_ou_de_son_cabinet', {
    table: 'journal_audit',
    moments: ['insertion'],
    verifier(ancienne, nouvelle, tx) {
      if (nouvelle.auteur_id === null) {
        return;
      }
      const auteur = tx.un('users', nouvelle.auteur_id);
      if (auteur === null || auteur.societe_id === nouvelle.societe_id) {
        return;
      }
      const lie = tx.lire('liens_cabinet', (lien) => lien.societe_id === nouvelle.societe_id && lien.cabinet_id === auteur.societe_id).length > 0;
      if (!lie) {
        throw DECLENCHEURS.refus('journal_audit', 'journal_audit_auteur_de_la_societe_ou_de_son_cabinet', 'auteur_hors_de_la_societe');
      }
    },
  });

  DECLENCHEURS.option('journal_audit_effacement_apres_expiration_delete', {
    table: 'journal_audit',
    suppressionAussiPermiseSi(ancienne, tx) {
      if (ancienne.expire_le !== null || ancienne.categorie !== CATEGORIE_DE_LA_VERIFICATION) {
        return false;
      }
      const societe = tx.un('societes', ancienne.societe_id);
      return societe !== null
        && STATUTS_DE_FIN_DE_RELATION.includes(societe.statut)
        && DECLENCHEURS.estPasse('timestamptz', societe.verification_conservee_jusqu_au, tx.maintenant());
    },
  });
})();
