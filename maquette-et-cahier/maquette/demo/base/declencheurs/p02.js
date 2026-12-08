/* Déclencheurs de la partie 2 de cahier/2 (journal d'audit et vérification) : les options des familles dont la phrase
   change la règle. Chacune suit sa phrase de cahier/2, citée au-dessus de son code. */
(() => {
  'use strict';

  const CATEGORIE_DE_LA_VERIFICATION = 'verification';
  const STATUTS_DE_FIN_DE_RELATION = ['revoquee', 'resiliee'];

  /* journal_audit_effacement_apres_expiration_delete : « laisse effacer une entrée dont expire_le est passée et, sans
     expire_le, une entrée de la catégorie verification dont la société, révoquée ou résiliée (statut revoquee ou
     resiliee), a passé sa date verification_conservee_jusqu_au ; refuse toute autre suppression. » La famille laisse
     déjà effacer une entrée dont expire_le est passée ; l'option ajoute la seconde branche. */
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
