/* Déclencheurs de la partie 1 de cahier/2 (socle) : les douze déclencheurs nommés du module 1 et les options des
   colonnes figées dont la phrase change la règle. Chacun suit sa phrase de cahier/2, citée au-dessus de son code ;
   chaque branche de la phrase a son motif (parametres.motif du refus). */
(() => {
  'use strict';

  const ROLES_DE_SOCIETE = ['proprietaire', 'administrateur', 'membre', 'membre_cabinet', 'expert_comptable'];
  const ROLES_D_ETABLISSEMENT = ['responsable', 'vendeur', 'observateur'];
  const TYPES_D_ACTIVITE = ['entreprise', 'cabinet'];
  const CASES_DU_RESPONSABLE = ['documents.telecharger', 'tableau_de_bord.graphiques', 'charges.ajouter'];
  const CASES_REFUSEES_AU_VENDEUR = ['tableau_de_bord.graphiques', 'charges.ajouter'];
  const CASE_DES_NOTES_DE_FRAIS = 'charges.notes_de_frais';
  const CASE_DU_LIVRE_DE_POLICE = 'livre_police.inscrire';
  const FAMILLE_ARTICLES = 'articles';
  const STATUTS_DE_FIN_DE_RELATION = ['revoquee', 'resiliee'];
  const STATUTS_QUI_FERMENT_LES_SESSIONS = ['suspendu', 'retire'];

  /** Le rôle de société du compte `id`, ou '' s'il n'existe pas (la clé étrangère refuse alors l'écriture). */
  function roleDuCompte(tx, id) {
    const compte = tx.un('users', id);
    return compte === null ? '' : compte.role_societe;
  }

  /** Les clés du référentiel des autorisations d'établissement de la famille articles, lues dans la base. */
  function clesDesArticles(tx) {
    return new Set(tx.lire('referentiel_autorisations_etablissement', { famille: FAMILLE_ARTICLES }).map((ligne) => ligne.cle));
  }

  function casesDeLAffectation(tx, affectationId) {
    return tx.lire('autorisations_affectations', { affectation_id: affectationId }).map((ligne) => ligne.autorisation);
  }

  /* societes_verification_conservee_jusqu_au_figee : « la date ne se pose que sur une société révoquée ou résiliée
     (statut revoquee ou resiliee), puis ne change ni ne s'efface plus. » La pose se contrôle aussi à l'insertion. */
  DECLENCHEURS.option('societes_verification_conservee_jusqu_au_figee', {
    table: 'societes',
    poseeSeulementSi(nouvelle) {
      return STATUTS_DE_FIN_DE_RELATION.includes(nouvelle.statut);
    },
  });

  /* societes_type_d_activite_connu_et_fixe : « refuse un type hors de cette liste (entreprise, cabinet) et tout
     changement du type, d'aucun type vers aucun autre. » */
  DECLENCHEURS.ajouter('societes_type_d_activite_connu_et_fixe', {
    table: 'societes',
    moments: ['insertion', 'modification'],
    verifier(ancienne, nouvelle) {
      if (!TYPES_D_ACTIVITE.includes(nouvelle.type_activite)) {
        throw DECLENCHEURS.refus('societes', 'societes_type_d_activite_connu_et_fixe', 'type_inconnu');
      }
      if (ancienne !== null && ancienne.type_activite !== nouvelle.type_activite) {
        throw DECLENCHEURS.refus('societes', 'societes_type_d_activite_connu_et_fixe', 'type_change');
      }
    },
  });

  /* etablissements_territoire_figee : « une fois posé, le territoire se remplace par un autre, jamais par vide, tant
     que l'établissement n'a aucune ligne de sequences_documents d'un autre type que produit (aucun document numéroté :
     procédure de l'éditeur), puis ne change plus. » */
  DECLENCHEURS.option('etablissements_territoire_figee', {
    table: 'etablissements',
    remplacableTantQue(ancienne, nouvelle, tx) {
      return tx.lire('sequences_documents', (ligne) => ligne.etablissement_id === ancienne.id && ligne.type_document !== 'produit').length === 0;
    },
  });

  /* etablissements_activite_gardee_par_ses_documents : « refuse de décocher une activité dont dépend un document de
     l'établissement ; il ne lit encore aucune table, chaque module lui ajoutant celles qu'il met en service
     (« Revente d'articles » au module 5, « Restauration » au module 6, « Hébergement », « Chantiers » et « Location »
     au module 8, « Objets d'occasion » au module 12). » Les tables qu'il lit s'inscrivent par
     DECLENCHEURS.ajouterDocumentsDUneActivite. */
  DECLENCHEURS.ajouter('etablissements_activite_gardee_par_ses_documents', {
    table: 'etablissements',
    moments: ['modification'],
    verifier(ancienne, nouvelle, tx) {
      DECLENCHEURS.ACTIVITES.forEach((activite) => {
        if (ancienne[activite] === true && nouvelle[activite] !== true) {
          DECLENCHEURS.documentsDUneActivite(activite).forEach((lecture) => {
            if (lecture.aDesDocuments(tx, ancienne)) {
              throw DECLENCHEURS.refus('etablissements', 'etablissements_activite_gardee_par_ses_documents', activite, { table: lecture.table });
            }
          });
        }
      });
    },
  });

  /* etablissements_activites_gardees_par_les_autorisations : « refuse de décocher « Revente d'articles » tant qu'une
     affectation à cet établissement porte une autorisation de la famille articles, ou qu'une affectation à tous les
     établissements en porte une sans qu'un autre établissement de la société coche « Revente d'articles », et refuse
     de même de décocher « Objets d'occasion » tant que livre_police.inscrire est ainsi cochée. » */
  DECLENCHEURS.ajouter('etablissements_activites_gardees_par_les_autorisations', {
    table: 'etablissements',
    moments: ['modification'],
    verifier(ancienne, nouvelle, tx) {
      const gardes = [];
      if (ancienne.revente_articles === true && nouvelle.revente_articles !== true) {
        const articles = clesDesArticles(tx);
        gardes.push({ activite: 'revente_articles', retenue: (cle) => articles.has(cle) });
      }
      if (ancienne.objets_occasion === true && nouvelle.objets_occasion !== true) {
        gardes.push({ activite: 'objets_occasion', retenue: (cle) => cle === CASE_DU_LIVRE_DE_POLICE });
      }
      gardes.forEach(({ activite, retenue }) => {
        const affectationsIci = tx.lire('affectations', { societe_id: ancienne.societe_id, etablissement_id: ancienne.id });
        if (affectationsIci.some((affectation) => casesDeLAffectation(tx, affectation.id).some(retenue))) {
          throw DECLENCHEURS.refus('etablissements', 'etablissements_activites_gardees_par_les_autorisations', `${activite}_cochee_ici`);
        }
        const unAutreLaCoche = tx.lire('etablissements', (ligne) => ligne.societe_id === ancienne.societe_id
          && ligne.id !== ancienne.id && ligne[activite] === true).length > 0;
        if (!unAutreLaCoche) {
          const affectationsGlobales = tx.lire('affectations', { societe_id: ancienne.societe_id, etablissement_id: null });
          if (affectationsGlobales.some((affectation) => casesDeLAffectation(tx, affectation.id).some(retenue))) {
            throw DECLENCHEURS.refus('etablissements', 'etablissements_activites_gardees_par_les_autorisations', `${activite}_cochee_partout`);
          }
        }
      });
    },
  });

  /* users_expert_comptable_de_sa_declaration : « refuse un compte expert_comptable non retiré dont la déclaration
     (comptes_expert_comptable, puis liens_cabinet) n'est plus en attente, ou qui n'a pas d'adresse, et tout compte qui
     prend ou quitte le rôle expert_comptable ; un compte encore sans ligne de comptes_expert_comptable passe, cette
     ligne s'écrivant dans la même transaction (module 14). » En attente : liens_cabinet.etat = 'declare'. */
  DECLENCHEURS.ajouter('users_expert_comptable_de_sa_declaration', {
    table: 'users',
    moments: ['insertion', 'modification'],
    verifier(ancienne, nouvelle, tx) {
      if (nouvelle.role_societe === 'expert_comptable' && nouvelle.statut !== 'retire') {
        const comptes = tx.lire('comptes_expert_comptable', { user_id: nouvelle.id });
        if (comptes.length > 0) {
          const lien = tx.un('liens_cabinet', comptes[0].lien_id);
          if (lien !== null && lien.etat !== 'declare') {
            throw DECLENCHEURS.refus('users', 'users_expert_comptable_de_sa_declaration', 'declaration_plus_en_attente');
          }
        }
        if (nouvelle.email === null) {
          throw DECLENCHEURS.refus('users', 'users_expert_comptable_de_sa_declaration', 'sans_adresse');
        }
      }
      if (ancienne !== null && (ancienne.role_societe === 'expert_comptable') !== (nouvelle.role_societe === 'expert_comptable')) {
        throw DECLENCHEURS.refus('users', 'users_expert_comptable_de_sa_declaration', 'role_pris_ou_quitte');
      }
    },
  });

  /* users_role_coherent_avec_les_droits : « refuse un rôle hors de la liste ; un compte qui devient proprietaire ou
     expert_comptable avec une affectation ou une autorisation de société ; un membre_cabinet hors d'une société de type
     cabinet, et un administrateur, un membre ou un expert_comptable dans une société de type cabinet ; un
     membre_cabinet qui a une autorisation de société, ou une affectation avec un rôle ou à tous les établissements ; un
     compte qui devient administrateur avec une affectation avec un rôle, ou membre avec une affectation sans rôle ou
     une autorisation de société ; un propriétaire dont l'adresse est posée sans date de confirmation ;
     mot_de_passe_est_l_identifiant vrai pour un proprietaire, un expert_comptable ou un membre_cabinet. » */
  DECLENCHEURS.ajouter('users_role_coherent_avec_les_droits', {
    table: 'users',
    moments: ['insertion', 'modification'],
    verifier(ancienne, nouvelle, tx) {
      const regle = 'users_role_coherent_avec_les_droits';
      const role = nouvelle.role_societe;
      if (!ROLES_DE_SOCIETE.includes(role)) {
        throw DECLENCHEURS.refus('users', regle, 'role_inconnu');
      }
      const affectations = tx.lire('affectations', { user_id: nouvelle.id });
      const aUneAutorisationDeSociete = tx.lire('autorisations_societe', { user_id: nouvelle.id }).length > 0;
      if ((role === 'proprietaire' || role === 'expert_comptable') && (affectations.length > 0 || aUneAutorisationDeSociete)) {
        throw DECLENCHEURS.refus('users', regle, 'droits_d_un_compte_sans_droits');
      }
      const societe = tx.un('societes', nouvelle.societe_id);
      const typeDeLaSociete = societe === null ? '' : societe.type_activite;
      if (role === 'membre_cabinet' && typeDeLaSociete !== 'cabinet') {
        throw DECLENCHEURS.refus('users', regle, 'membre_cabinet_hors_d_un_cabinet');
      }
      if (['administrateur', 'membre', 'expert_comptable'].includes(role) && typeDeLaSociete === 'cabinet') {
        throw DECLENCHEURS.refus('users', regle, 'role_d_entreprise_dans_un_cabinet');
      }
      if (role === 'membre_cabinet' && (aUneAutorisationDeSociete
        || affectations.some((affectation) => affectation.role !== null || affectation.etablissement_id === null))) {
        throw DECLENCHEURS.refus('users', regle, 'droits_refuses_au_membre_cabinet');
      }
      if (role === 'administrateur' && affectations.some((affectation) => affectation.role !== null)) {
        throw DECLENCHEURS.refus('users', regle, 'administrateur_avec_une_affectation_de_membre');
      }
      if (role === 'membre' && (aUneAutorisationDeSociete || affectations.some((affectation) => affectation.role === null))) {
        throw DECLENCHEURS.refus('users', regle, 'membre_avec_des_droits_d_administrateur');
      }
      if (role === 'proprietaire' && nouvelle.email !== null && nouvelle.email_verified_at === null) {
        throw DECLENCHEURS.refus('users', regle, 'adresse_du_proprietaire_non_confirmee');
      }
      if (nouvelle.mot_de_passe_est_l_identifiant === true && ['proprietaire', 'expert_comptable', 'membre_cabinet'].includes(role)) {
        throw DECLENCHEURS.refus('users', regle, 'mot_de_passe_identifiant_interdit');
      }
    },
  });

  /* users_sessions_fermees_sans_retour : « refuse toute baisse de numero_des_sessions, et toute modification qui passe
     le statut à suspendu ou retire, ou qui donne à acces_redonne_le une nouvelle valeur non nulle, sans augmenter
     numero_des_sessions ; l'effacement de acces_redonne_le, la réactivation et la réintégration ne le demandent pas. » */
  DECLENCHEURS.ajouter('users_sessions_fermees_sans_retour', {
    table: 'users',
    moments: ['modification'],
    verifier(ancienne, nouvelle) {
      const regle = 'users_sessions_fermees_sans_retour';
      if (nouvelle.numero_des_sessions < ancienne.numero_des_sessions) {
        throw DECLENCHEURS.refus('users', regle, 'numero_qui_baisse');
      }
      const augmente = nouvelle.numero_des_sessions > ancienne.numero_des_sessions;
      if (!augmente && nouvelle.statut !== ancienne.statut && STATUTS_QUI_FERMENT_LES_SESSIONS.includes(nouvelle.statut)) {
        throw DECLENCHEURS.refus('users', regle, 'statut_sans_fermeture');
      }
      if (!augmente && nouvelle.acces_redonne_le !== null && !DECLENCHEURS.memeValeur(nouvelle.acces_redonne_le, ancienne.acces_redonne_le)) {
        throw DECLENCHEURS.refus('users', regle, 'acces_redonne_sans_fermeture');
      }
    },
  });

  /* garde_identifiants : « refuse toute suppression, et toute modification autre que la pose de etablissement_id, de
     vide à un établissement, une seule fois ; id, identifiant, societe_id, user_id, jeton_de_creation,
     empreinte_de_creation et created_at ne changent jamais. » */
  DECLENCHEURS.ajouter('garde_identifiants', {
    table: 'identifiants',
    moments: ['modification', 'suppression'],
    verifier(ancienne, nouvelle) {
      if (nouvelle === null) {
        throw DECLENCHEURS.refus('identifiants', 'garde_identifiants', 'suppression');
      }
      Object.keys(ancienne).forEach((colonne) => {
        if (colonne !== 'etablissement_id' && !DECLENCHEURS.memeValeur(ancienne[colonne], nouvelle[colonne])) {
          throw DECLENCHEURS.refus('identifiants', 'garde_identifiants', 'colonne_figee', { colonne });
        }
      });
      if (ancienne.etablissement_id !== null && !DECLENCHEURS.memeValeur(ancienne.etablissement_id, nouvelle.etablissement_id)) {
        throw DECLENCHEURS.refus('identifiants', 'garde_identifiants', 'etablissement_deja_pose');
      }
    },
  });

  /* garde_identifiants_vidage : « refuse le vidage de la table (TRUNCATE). » */
  DECLENCHEURS.ajouter('garde_identifiants_vidage', {
    table: 'identifiants',
    moments: ['vidage'],
    verifier() {
      throw DECLENCHEURS.refus('identifiants', 'garde_identifiants_vidage', 'vidage');
    },
  });

  /* affectations_coherentes_avec_le_role : « refuse un rôle autre que vide, responsable, vendeur ou observateur ; une
     affectation du propriétaire ou d'un expert_comptable ; une affectation sans rôle hors d'un administrateur ou d'un
     membre_cabinet, ou avec un rôle pour l'un d'eux ; une affectation à tous les établissements hors d'un
     administrateur ; un administrateur affecté à la fois à tous les établissements et à une sélection ; une
     affectation de membre hors de l'établissement de son identifiant ; une affectation qui devient celle d'un
     responsable avec d'autres cases que documents.telecharger, tableau_de_bord.graphiques et charges.ajouter, celle
     d'un vendeur ou d'un observateur avec tableau_de_bord.graphiques ou charges.ajouter, ou celle d'un observateur
     avec charges.notes_de_frais. » */
  DECLENCHEURS.ajouter('affectations_coherentes_avec_le_role', {
    table: 'affectations',
    moments: ['insertion', 'modification'],
    verifier(ancienne, nouvelle, tx) {
      const regle = 'affectations_coherentes_avec_le_role';
      if (nouvelle.role !== null && !ROLES_D_ETABLISSEMENT.includes(nouvelle.role)) {
        throw DECLENCHEURS.refus('affectations', regle, 'role_inconnu');
      }
      const roleDeSociete = roleDuCompte(tx, nouvelle.user_id);
      if (roleDeSociete === 'proprietaire' || roleDeSociete === 'expert_comptable') {
        throw DECLENCHEURS.refus('affectations', regle, 'compte_sans_affectation');
      }
      const administrateurOuMembreCabinet = roleDeSociete === 'administrateur' || roleDeSociete === 'membre_cabinet';
      if (nouvelle.role === null && !administrateurOuMembreCabinet) {
        throw DECLENCHEURS.refus('affectations', regle, 'sans_role_hors_administrateur');
      }
      if (nouvelle.role !== null && administrateurOuMembreCabinet) {
        throw DECLENCHEURS.refus('affectations', regle, 'role_pour_un_administrateur');
      }
      if (nouvelle.etablissement_id === null && roleDeSociete !== 'administrateur') {
        throw DECLENCHEURS.refus('affectations', regle, 'tous_les_etablissements_hors_administrateur');
      }
      const autres = tx.lire('affectations', (ligne) => ligne.user_id === nouvelle.user_id && ligne.id !== nouvelle.id);
      if ((nouvelle.etablissement_id === null && autres.some((ligne) => ligne.etablissement_id !== null))
        || (nouvelle.etablissement_id !== null && autres.some((ligne) => ligne.etablissement_id === null))) {
        throw DECLENCHEURS.refus('affectations', regle, 'tous_et_une_selection');
      }
      if (nouvelle.role !== null) {
        const identifiants = tx.lire('identifiants', { user_id: nouvelle.user_id });
        const etablissementDeLIdentifiant = identifiants.length === 0 ? null : identifiants[0].etablissement_id;
        if (etablissementDeLIdentifiant === null || etablissementDeLIdentifiant !== nouvelle.etablissement_id) {
          throw DECLENCHEURS.refus('affectations', regle, 'hors_de_l_etablissement_de_l_identifiant');
        }
      }
      const cases = casesDeLAffectation(tx, nouvelle.id);
      if (nouvelle.role === 'responsable' && cases.some((cle) => !CASES_DU_RESPONSABLE.includes(cle))) {
        throw DECLENCHEURS.refus('affectations', regle, 'cases_d_un_responsable');
      }
      if ((nouvelle.role === 'vendeur' || nouvelle.role === 'observateur') && cases.some((cle) => CASES_REFUSEES_AU_VENDEUR.includes(cle))) {
        throw DECLENCHEURS.refus('affectations', regle, 'cases_refusees_au_vendeur');
      }
      if (nouvelle.role === 'observateur' && cases.includes(CASE_DES_NOTES_DE_FRAIS)) {
        throw DECLENCHEURS.refus('affectations', regle, 'notes_de_frais_de_l_observateur');
      }
    },
  });

  /* affectations_etablissement_jamais_change : « refuse toute modification de etablissement_id, de vide à un
     établissement, d'un établissement à un autre ou d'un établissement à vide. » */
  DECLENCHEURS.ajouter('affectations_etablissement_jamais_change', {
    table: 'affectations',
    moments: ['modification'],
    verifier(ancienne, nouvelle) {
      if (!DECLENCHEURS.memeValeur(ancienne.etablissement_id, nouvelle.etablissement_id)) {
        throw DECLENCHEURS.refus('affectations', 'affectations_etablissement_jamais_change', 'etablissement_change');
      }
    },
  });

  /* autorisations_affectations_sans_responsable : « refuse sur l'affectation d'un responsable toute case autre que
     documents.telecharger, tableau_de_bord.graphiques et charges.ajouter, que le propriétaire coche seul ;
     tableau_de_bord.graphiques et charges.ajouter sur l'affectation d'un vendeur ou d'un observateur ;
     charges.notes_de_frais sur celle d'un observateur. » */
  DECLENCHEURS.ajouter('autorisations_affectations_sans_responsable', {
    table: 'autorisations_affectations',
    moments: ['insertion', 'modification'],
    verifier(ancienne, nouvelle, tx) {
      const regle = 'autorisations_affectations_sans_responsable';
      const affectation = tx.un('affectations', nouvelle.affectation_id);
      const role = affectation === null ? '' : affectation.role;
      if (role === 'responsable' && !CASES_DU_RESPONSABLE.includes(nouvelle.autorisation)) {
        throw DECLENCHEURS.refus('autorisations_affectations', regle, 'case_d_un_responsable');
      }
      if ((role === 'vendeur' || role === 'observateur') && CASES_REFUSEES_AU_VENDEUR.includes(nouvelle.autorisation)) {
        throw DECLENCHEURS.refus('autorisations_affectations', regle, 'case_refusee_au_vendeur');
      }
      if (role === 'observateur' && nouvelle.autorisation === CASE_DES_NOTES_DE_FRAIS) {
        throw DECLENCHEURS.refus('autorisations_affectations', regle, 'notes_de_frais_de_l_observateur');
      }
    },
  });

  /* autorisations_d_articles_seulement_avec_des_articles : « une autorisation de la famille articles n'existe que dans
     un établissement qui coche « Revente d'articles » : refusée sur l'affectation d'un établissement qui ne la coche
     pas, et sur une affectation à tous les établissements quand aucun établissement de la société ne la coche ;
     livre_police.inscrire de même avec « Objets d'occasion ». » La famille se lit dans le référentiel. */
  DECLENCHEURS.ajouter('autorisations_d_articles_seulement_avec_des_articles', {
    table: 'autorisations_affectations',
    moments: ['insertion', 'modification'],
    verifier(ancienne, nouvelle, tx) {
      const regle = 'autorisations_d_articles_seulement_avec_des_articles';
      const affectation = tx.un('affectations', nouvelle.affectation_id);
      const referentiel = tx.un('referentiel_autorisations_etablissement', nouvelle.autorisation);
      if (affectation === null || referentiel === null) {
        return;
      }
      const exigences = [];
      if (referentiel.famille === FAMILLE_ARTICLES) {
        exigences.push('revente_articles');
      }
      if (nouvelle.autorisation === CASE_DU_LIVRE_DE_POLICE) {
        exigences.push('objets_occasion');
      }
      exigences.forEach((activite) => {
        if (affectation.etablissement_id !== null) {
          const etablissement = tx.un('etablissements', affectation.etablissement_id);
          if (etablissement === null || etablissement[activite] !== true) {
            throw DECLENCHEURS.refus('autorisations_affectations', regle, `${activite}_absente_de_l_etablissement`);
          }
        } else if (tx.lire('etablissements', (ligne) => ligne.societe_id === affectation.societe_id && ligne[activite] === true).length === 0) {
          throw DECLENCHEURS.refus('autorisations_affectations', regle, `${activite}_absente_de_la_societe`);
        }
      });
    },
  });

  /* autorisations_societe_administrateur_seul : « refuse une autorisation de société pour un compte qui n'est pas
     administrateur. » */
  DECLENCHEURS.ajouter('autorisations_societe_administrateur_seul', {
    table: 'autorisations_societe',
    moments: ['insertion', 'modification'],
    verifier(ancienne, nouvelle, tx) {
      if (roleDuCompte(tx, nouvelle.user_id) !== 'administrateur') {
        throw DECLENCHEURS.refus('autorisations_societe', 'autorisations_societe_administrateur_seul', 'compte_non_administrateur');
      }
    },
  });
})();
