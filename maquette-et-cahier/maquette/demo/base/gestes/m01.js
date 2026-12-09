/* Les gestes du module 1 (plan, Module 1 · Socle) : connexion de la démonstration, espaces, comptes, autorisations,
   administrateurs, établissements et notifications. Chaque geste suit comptes-et-equipe.md,
   societe-et-etablissements.md et cabinets.md ; chaque cible se trouve d'abord dans la portée de la session (Lire sur
   la transaction) : une cible hors de la portée est introuvable, avec la même réponse qu'une cible qui n'existe pas,
   avant tout contrôle d'autorisation qui la vise.

   Écritures dans l'ordre que les déclencheurs exigent : compte, identifiant, affectation, puis ses cases ; cases
   retirées avant un changement de rôle ; affectation retirée avant de devenir administrateur.

   Deux gestes portent un jeton de la société (actions_traitees_de_la_societe) : compte.creer et administrateur.creer,
   parce qu'« une demande de création répétée après une réponse perdue ne crée jamais un second compte » ; leur jeton
   et l'empreinte de la demande s'écrivent aussi dans identifiants (jeton_de_creation, empreinte_de_creation). Tout
   contrôle qui porte sur l'auteur (portée, autorisations, cases qu'il peut donner) se fait dans `cible`, que le serveur
   appelle avant l'action comme avant le rejeu, et jamais dans l'action (plan, 1.9) : un jeton rejoué par un compte qui
   ne voit plus la cible ou n'a plus le droit reçoit la réponse d'une demande neuve. Le rejeu rend l'identifiant à qui
   pourrait encore le voir par cette création (paiements-et-avoirs.md, « Demandes répétées »), sans rien écrire.

   Aucun id ne sort ni n'entre (isolation-et-lectures.md) : chaque geste reçoit les uuid des lignes qu'il vise (compte,
   etablissement, etablissements, notification) et rend { type, id } que le serveur rend sous l'uuid de la ligne ; le
   journal d'audit ne cite une ligne que par son uuid. */
(() => {
  'use strict';

  const O = __base.outils;
  const C = __base.comptes;
  const D = __base.droits;
  const ACTIVITES = Object.freeze(['revente_articles', 'objets_occasion', 'restauration', 'hebergement', 'chantiers', 'location']);
  const ESPACES_CONNECTES = Object.freeze(['etablissement', 'societe', 'cabinet']);
  const MENTION_PENALITES = 'Pénalités de retard : trois fois le taux d\'intérêt légal, exigibles dès le lendemain de la date d\'échéance.';
  const MENTION_INDEMNITE = 'Indemnité forfaitaire pour frais de recouvrement en cas de retard de paiement : 40 €.';
  const MENTION_ESCOMPTE = 'Pas d\'escompte pour paiement anticipé.';
  const DELAIS_DE_RELANCE = Object.freeze([7, 15, 30]);
  const DELAI_DE_PAIEMENT = 30;
  const DELAI_DE_PAIEMENT_MAXIMAL = 60;
  const BAREME_PAR_DEFAUT = Object.freeze({
    paliers: [
      { jusqu_a: 200, benefice: 1000 },
      { jusqu_a: 500, benefice: 1500 },
      { jusqu_a: 1000, benefice: 3000 },
      { jusqu_a: 1500, benefice: 3500 },
      { jusqu_a: 3000, benefice: 4000 },
      { jusqu_a: 7000, benefice: 4500 },
      { jusqu_a: 9900, benefice: 5000 },
    ],
    benefice_au_dela: 6000,
    arrondi: 'aucun',
  });
  const TERRITOIRES_PAR_COMMUNE = Object.freeze([
    ['97801', 'saint_martin'], ['97701', 'saint_barthelemy'], ['975', 'saint_pierre_et_miquelon'], ['971', 'guadeloupe'],
    ['972', 'martinique'], ['973', 'guyane'], ['974', 'reunion'], ['976', 'mayotte'],
  ]);
  const TERRITOIRES_PAR_CODE_POSTAL = Object.freeze([
    ['97150', 'saint_martin'], ['97133', 'saint_barthelemy'], ['975', 'saint_pierre_et_miquelon'], ['971', 'guadeloupe'],
    ['972', 'martinique'], ['973', 'guyane'], ['974', 'reunion'], ['976', 'mayotte'],
  ]);
  const TERRITOIRES_SANS_OCTROI_DE_MER_CALCULE = Object.freeze(['guyane', 'mayotte']);

  /* ---------- Comptes ---------- */

  /** Le compte visé par son uuid (donnees.compte), dans la portée de la session ; sinon introuvable. */
  function compteVise(outils, donnees) {
    const compte = outils.lire.parUuid('users', O.uuid(donnees.compte));
    if (compte === null) {
      throw new Introuvable();
    }
    return compte;
  }

  /** L'établissement visé par son uuid, dans la portée de la session ; sinon introuvable. */
  function etablissementVise(outils, valeur) {
    const etablissement = outils.lire.parUuid('etablissements', O.uuid(valeur));
    if (etablissement === null) {
      throw new Introuvable();
    }
    return etablissement;
  }

  /**
   * L'état d'un compte : son rôle (celui de son affectation pour un compte de membre, sinon son rôle de société),
   * l'affectation et l'établissement d'un compte de membre.
   */
  function etatDu(tx, compte) {
    if (compte.role_societe === 'membre') {
      const affectation = C.affectationsDe(tx, compte).find((ligne) => C.ROLES_D_ETABLISSEMENT.includes(ligne.role)) || null;
      return { role: affectation === null ? null : affectation.role, affectation, etablissementId: affectation === null ? null : affectation.etablissement_id };
    }
    return { role: compte.role_societe, affectation: null, etablissementId: null };
  }

  /**
   * Les valeurs qui ferment toutes les sessions d'un compte (comptes-et-equipe.md, « Suspension et retrait » et « Accès
   * perdu ») : le numéro des sessions du compte augmente de un, et « Se souvenir de moi » s'efface. Elles s'écrivent
   * dans la même écriture que le statut ou l'accès qui les ferme ; rien ne les rouvre, la personne se reconnecte.
   */
  function sessionsFermees(compte) {
    return { numero_des_sessions: compte.numero_des_sessions + 1, remember_token: null };
  }

  /**
   * L'identifiant du compte créé par une demande déjà traitée (paiements-et-avoirs.md, « Demandes répétées ») : rendu à
   * qui pourrait encore le voir par cette création, le compte restant dans sa portée (le serveur l'a relu dans la
   * portée de la session avant le rejeu, outils.resultat) : au propriétaire et au responsable, pour un vendeur ou un
   * observateur de son établissement, par leur lecture des identifiants ; à l'administrateur qui l'a créé, par les
   * lignes que sa demande a écrites (outils.ecritsParLaDemande), lui qui ne lit que le sien. Sinon (un
   * vendeur que le propriétaire a nommé responsable depuis, pour le responsable qui l'avait créé) le compte est
   * introuvable au rejeu, comme une donnée absente : l'identifiant, qui est aussi le premier mot de passe, ne sort
   * jamais par le rejeu hors de cette vue.
   */
  function identifiantDuRejeu(outils, compte) {
    const ligne = outils.moi.role_societe === 'administrateur'
      ? outils.ecritsParLaDemande('identifiants').find((identifiant) => identifiant.user_id === compte.id)
      : outils.lire.ici('identifiants', { user_id: compte.id })[0];
    if (ligne === undefined) {
      throw new Introuvable();
    }
    return ligne;
  }

  /** Le rôle d'aujourd'hui du compte créé par une demande déjà traitée, lu dans la portée de la session. */
  function roleDuRejeu(outils, compte) {
    if (compte.role_societe !== 'membre') {
      return compte.role_societe;
    }
    const affectation = outils.lire.ici('affectations', { user_id: compte.id }).find((ligne) => C.ROLES_D_ETABLISSEMENT.includes(ligne.role));
    if (affectation === undefined) {
      throw new Introuvable();
    }
    return affectation.role;
  }

  function identifiantDu(tx, compte) {
    const ligne = tx.lire('identifiants', (identifiant) => identifiant.user_id === compte.id && identifiant.societe_id === compte.societe_id)[0];
    return ligne === undefined ? null : ligne;
  }

  function supprimerLesCases(tx, affectationId, filtre = () => true) {
    const retirees = D.casesDe(tx, affectationId).filter(filtre);
    retirees.forEach((cle) => tx.supprimer('autorisations_affectations', { affectation_id: affectationId, autorisation: cle }));
    return retirees;
  }

  function cocherLesCases(tx, affectationId, cles) {
    cles.forEach((cle) => tx.inserer('autorisations_affectations', { affectation_id: affectationId, autorisation: cle }));
  }

  function verifierLaSocieteEntreprise(societe, cle) {
    if (societe.type_activite !== 'entreprise') {
      throw O.refus(cle);
    }
  }

  function verifierEtablissementOuvert(etablissement, cle) {
    if (etablissement.statut !== 'actif') {
      throw O.refus(cle);
    }
  }

  /**
   * Les cases saisies pour un compte de membre (responsable, vendeur, observateur) dans un établissement, contrôlées
   * pour son rôle et pour l'établissement : elles valent dans l'établissement ; celles d'un responsable ne sont que les
   * trois que le propriétaire coche seul ; jamais les graphiques ni l'ajout des charges à un vendeur ou à un
   * observateur, jamais les notes de frais à un observateur. Ce que l'auteur peut donner se contrôle à part
   * (verifierLesCasesDeLAuteur).
   */
  function verifierLesCasesDUnMembre(tx, role, etablissement, cles) {
    const referentiel = new Set(tx.lire('referentiel_autorisations_etablissement').map((ligne) => ligne.cle));
    const valables = D.casesValables(tx, etablissement);
    cles.forEach((cle) => {
      if (!referentiel.has(cle)) {
        throw new ErreurTechnique(`case inconnue : ${cle}`, { motif: 'saisie' });
      }
      if (!valables.includes(cle)) {
        throw O.refus('refus.autorisations.sans_objet_ici');
      }
    });
    if (role === 'responsable') {
      if (cles.some((cle) => !D.CASES_DU_PROPRIETAIRE.includes(cle))) {
        throw O.refus('refus.autorisations.responsable_sans_case');
      }
      return;
    }
    if (cles.some((cle) => D.CASES_JAMAIS_AU_VENDEUR.includes(cle))) {
      throw O.refus('refus.autorisations.jamais_au_vendeur');
    }
    if (role === 'observateur' && cles.includes(D.CASE_DES_NOTES_DE_FRAIS)) {
      throw O.refus('refus.autorisations.notes_de_frais_de_l_observateur');
    }
  }

  /**
   * Les cases qu'un auteur donne à un compte de membre qu'il crée, contrôlées pour lui (dans la cible d'un geste à
   * jeton, plan, 1.9) : une case inconnue est une saisie forgée ; seul le propriétaire coche les cases d'un
   * responsable ; un responsable ne coche jamais au-delà des siennes ni le livre de police.
   */
  function verifierLesCasesDeLAuteur(tx, auteur, role, etablissement, cles) {
    const referentiel = new Set(tx.lire('referentiel_autorisations_etablissement').map((ligne) => ligne.cle));
    cles.forEach((cle) => {
      if (!referentiel.has(cle)) {
        throw new ErreurTechnique(`case inconnue : ${cle}`, { motif: 'saisie' });
      }
    });
    if (role === 'responsable' && cles.length > 0 && auteur.role_societe !== 'proprietaire') {
      throw new RefusAutorisation({ autorisation: 'proprietaire' });
    }
    if (C.roleDans(tx, auteur, etablissement.id) === 'responsable') {
      const permises = casesDuResponsable(tx, auteur, etablissement.id);
      if (cles.some((cle) => !permises.includes(cle))) {
        throw O.refus('refus.autorisations.au_dela_des_siennes');
      }
    }
  }

  /** Les cases qu'un responsable peut cocher ou décocher : les siennes dans son établissement, hors le livre de police. */
  function casesDuResponsable(tx, auteur, etablissementId) {
    return D.dans(tx, auteur, etablissementId).filter((cle) => cle !== D.CASE_DU_LIVRE_DE_POLICE);
  }

  /** Le rôle de l'auteur sur un compte de vendeur ou d'observateur : propriétaire ou responsable de son établissement. */
  function exigerProprietaireOuResponsable(tx, auteur, etablissementId) {
    if (auteur.role_societe === 'proprietaire') {
      return 'proprietaire';
    }
    if (C.roleDans(tx, auteur, etablissementId) === 'responsable') {
      return 'responsable';
    }
    throw new RefusAutorisation({ autorisation: 'equipe.vendeurs_observateurs' });
  }

  function exigerLeProprietaire(auteur) {
    if (auteur.role_societe !== 'proprietaire') {
      throw new RefusAutorisation({ autorisation: 'proprietaire' });
    }
  }

  function exigerNiSoiNiLeProprietaire(auteur, cible) {
    if (cible.id === auteur.id || cible.role_societe === 'proprietaire') {
      throw O.refus('refus.comptes.ni_soi_ni_le_proprietaire');
    }
  }

  /** La chaîne du journal d'audit d'un compte : son établissement pour un compte de membre, sinon la société. */
  function chaineDu(tx, compte) {
    return etatDu(tx, compte).etablissementId;
  }

  function acteur(compte) {
    return { user_id: compte.id, societe_id: compte.societe_id };
  }

  /* ---------- Connexion et espaces ---------- */

  GESTES.declarer('connexion.demonstration', {
    espace: ['public', 'lien', 'etablissement', 'societe', 'cabinet'],
    autorisation: null,
    jeton: null,
    session: true,
    /* « Qui regarde » connecte le compte choisi, comme la connexion de PILIQI (plan, 1.11) : un compte qui n'existe pas
       ou qui n'est pas actif reçoit la même réponse. Dernière connexion, journal d'audit, première connexion
       signalée au propriétaire, double authentification marquée faite pour la démonstration. */
    action(tx, donnees) {
      const compte = O.ligneParUuid(tx, 'users', donnees.compte);
      if (compte === null || compte.statut !== 'actif') {
        throw O.refus('refus.connexion.impossible');
      }
      const societe = tx.un('societes', compte.societe_id);
      const espace = C.espaceDArrivee(compte, societe);
      if (espace === null) {
        throw O.refus('refus.connexion.impossible');
      }
      let etablissementId = null;
      if (espace === 'etablissement') {
        const ouvrables = C.etablissementsOuvrables(tx, compte);
        if (ouvrables.length === 0) {
          throw O.refus('refus.connexion.impossible');
        }
        [etablissementId] = ouvrables;
      }
      const maintenant = tx.maintenant();
      const premiere = compte.premiere_connexion_le === null;
      const connexionPrecedente = compte.derniere_connexion_le;
      const connecte = tx.modifier('users', compte.id, {
        premiere_connexion_le: premiere ? maintenant : compte.premiere_connexion_le,
        derniere_connexion_le: maintenant,
        updated_at: maintenant,
      });
      O.auditer(tx, { societeId: compte.societe_id, categorie: 'acces', action: 'connexion_depuis_le_bandeau', auteur: compte, cibleType: 'users', cibleId: compte.id });
      if (premiere) {
        O.auditer(tx, { societeId: compte.societe_id, categorie: 'acces', action: 'premiere_connexion', auteur: compte, cibleType: 'users', cibleId: compte.id });
        O.prevenir(tx, acteur(compte), 'premiere_connexion', { parametres: { nom: compte.name } });
      }
      return {
        type: 'users',
        id: compte.id,
        connexion_precedente: connexionPrecedente,
        session: __base.sessions.nouvelle(connecte, { espace, etablissementId, deuxFacteursLe: maintenant, connecteLe: maintenant }),
      };
    },
    confirmation: (resultat) => (resultat.connexion_precedente === null
      ? { cle_message: 'confirmation.connexion.premiere', parametres: {} }
      : { cle_message: 'confirmation.connexion.precedente', parametres: { date: resultat.connexion_precedente } }),
  });

  GESTES.declarer('espace.ouvrir', {
    espace: ESPACES_CONNECTES,
    autorisation: null,
    jeton: null,
    session: true,
    /* Ouvre l'espace de la société, du cabinet, ou le panneau d'un établissement que le compte ouvre. Un établissement
       qu'il n'ouvre pas est introuvable, même s'il existe ; un espace qui n'est pas le sien n'est pas ouvert. */
    action(tx, donnees, session, outils) {
      const compte = outils.moi;
      const societe = tx.un('societes', compte.societe_id);
      const nouvelle = (espace, etablissementId) => __base.sessions.nouvelle(compte, {
        espace, etablissementId, deuxFacteursLe: session.deux_facteurs_le, connecteLe: session.connecte_le,
      });
      if (donnees.espace === 'etablissement') {
        const etablissement = O.ligneParUuid(tx, 'etablissements', donnees.etablissement);
        if (etablissement === null || !C.etablissementsOuvrables(tx, compte).includes(etablissement.id)) {
          throw new Introuvable();
        }
        return { type: 'etablissements', id: etablissement.id, session: nouvelle('etablissement', etablissement.id) };
      }
      if (donnees.espace !== 'societe' && donnees.espace !== 'cabinet') {
        throw new ErreurTechnique('espace.ouvrir : espace inconnu', { motif: 'saisie' });
      }
      if (!C.espacesDuCompte(compte, societe).includes(donnees.espace)) {
        throw new RefusAutorisation({ autorisation: 'page.pas_ouverte' });
      }
      return { type: 'societes', id: societe.id, session: nouvelle(donnees.espace, null) };
    },
  });

  GESTES.declarer('deconnexion', {
    espace: ESPACES_CONNECTES,
    autorisation: null,
    jeton: null,
    session: true,
    action(tx, donnees, session) {
      return { type: 'users', id: session.user_id, session: null };
    },
    confirmation: () => ({ cle_message: 'confirmation.deconnexion', parametres: {} }),
  });

  /* ---------- Comptes de membre ---------- */

  /**
   * La garde de la création d'un compte de membre, sur l'auteur (la cible du geste à jeton) : un rôle d'établissement ;
   * l'établissement dans la portée ; un responsable, par le propriétaire ou un administrateur autorisé à nommer les
   * responsables dans cet établissement ; un vendeur ou un observateur, par le propriétaire ou un responsable de
   * l'établissement ; les cases saisies, sinon le modèle du rôle, que l'auteur peut donner. Rend { role,
   * etablissement, cases }.
   */
  function gardeDeLaCreationDUnCompte(tx, outils, role, etablissementUuid, autorisations) {
    const auteur = outils.moi;
    if (!C.ROLES_D_ETABLISSEMENT.includes(role)) {
      throw new ErreurTechnique('compte.creer : rôle inconnu', { motif: 'saisie' });
    }
    const etablissement = etablissementVise(outils, etablissementUuid);
    if (role === 'responsable') {
      if (auteur.role_societe !== 'proprietaire' && !D.peut(tx, auteur, 'societe.responsables.nommer', etablissement.id)) {
        throw new RefusAutorisation({ autorisation: 'societe.responsables.nommer' });
      }
    } else {
      exigerProprietaireOuResponsable(tx, auteur, etablissement.id);
    }
    const cases = autorisations === undefined ? D.modele(tx, role, etablissement) : O.listeDeTextes(autorisations, 'autorisations');
    verifierLesCasesDeLAuteur(tx, auteur, role, etablissement, cases);
    return { role, etablissement, cases };
  }

  /** Le lieu d'un compte de membre créé : une société de type entreprise, un établissement ouvert. */
  function verifierLeLieuDuCompte(tx, auteur, etablissement) {
    verifierLaSocieteEntreprise(tx.un('societes', auteur.societe_id), 'refus.comptes.pas_de_membre_dans_un_cabinet');
    verifierEtablissementOuvert(etablissement, 'refus.comptes.etablissement_ferme');
  }

  GESTES.declarer('compte.creer', {
    espace: ['societe', 'etablissement'],
    autorisation: null,
    jeton: 'societe',
    /* Un vendeur ou un observateur : par le propriétaire ou un responsable de l'établissement ; un responsable : par le
       propriétaire ou un administrateur autorisé à nommer les responsables, dans un établissement de sa portée.
       Premier mot de passe : l'identifiant, remis en main propre. Cases : celles saisies, sinon le modèle du rôle. */
    cible(tx, donnees, session, outils) {
      return gardeDeLaCreationDUnCompte(tx, outils, donnees.role, donnees.etablissement, donnees.autorisations);
    },
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const { role, etablissement, cases } = outils.cible;
      verifierLeLieuDuCompte(tx, auteur, etablissement);
      const nom = O.texteObligatoire(donnees.nom, 255, 'refus.comptes.nom_obligatoire');
      verifierLesCasesDUnMembre(tx, role, etablissement, cases);
      const maintenant = tx.maintenant();
      const valeur = O.tirerIdentifiant(tx);
      const compte = tx.inserer('users', {
        societe_id: auteur.societe_id,
        role_societe: 'membre',
        name: nom,
        password: Empreinte.motDePasse(valeur),
        mot_de_passe_est_l_identifiant: true,
        cree_par: auteur.id,
        created_at: maintenant,
        updated_at: maintenant,
      });
      tx.inserer('identifiants', {
        identifiant: valeur, societe_id: auteur.societe_id, user_id: compte.id, etablissement_id: etablissement.id,
        jeton_de_creation: outils.jeton, empreinte_de_creation: outils.empreinte, created_at: maintenant,
      });
      const affectation = tx.inserer('affectations', {
        societe_id: auteur.societe_id, user_id: compte.id, etablissement_id: etablissement.id, role, nomme_par: auteur.id, created_at: maintenant, updated_at: maintenant,
      });
      cocherLesCases(tx, affectation.id, cases);
      O.auditer(tx, {
        societeId: auteur.societe_id, etablissementId: etablissement.id, categorie: 'acces', action: 'membre_cree', auteur,
        cibleType: 'users', cibleId: compte.id, nouvelles: { nom, role, autorisations: cases },
      });
      if (auteur.role_societe === 'administrateur') {
        O.prevenir(tx, acteur(auteur), 'compte_cree_par_un_administrateur', {
          etablissementId: etablissement.id, parametres: { nom, auteur: auteur.name, etablissement: etablissement.nom },
        });
      }
      return { type: 'users', id: compte.id, identifiant: valeur, role, etablissement: etablissement.uuid };
    },
    /* Une fois la cible contrôlée comme pour une demande neuve et le compte créé relu dans la portée de la session par
       le serveur (outils.resultat) : son identifiant (qui ne change jamais), à qui peut encore le voir par cette
       création, son rôle d'aujourd'hui, l'établissement de la demande ; son nom, le serveur le lit lui-même. */
    rejouer(trace, donnees, session, outils) {
      const compte = outils.resultat;
      const identifiant = identifiantDuRejeu(outils, compte);
      return { type: 'users', id: compte.id, identifiant: identifiant.identifiant, role: roleDuRejeu(outils, compte), etablissement: outils.cible.etablissement.uuid };
    },
    /* Le compte créé (type, uuid), son identifiant, son rôle, son nom d'aujourd'hui (le texte tapé, que le serveur lit
       sur la ligne du compte, relue dans la portée de la session) et l'établissement de la demande, relu dans la portée
       de la session. */
    reponse: { identifiant: 'valeur', role: 'valeur', nom: { colonne: 'name' }, etablissement: { reference: 'etablissements' } },
    resultat: 'users',
    confirmation: (reponse) => ({ cle_message: `confirmation.compte.creer.${reponse.role}`, parametres: { nom: reponse.nom, identifiant: reponse.identifiant } }),
  });

  /**
   * La garde d'un changement de rôle (comptes-et-equipe.md) : ni son propre compte ni celui du propriétaire ; un compte
   * de membre ou un administrateur, pas retiré ; un rôle connu, autre que le sien ; un responsable se nomme par son
   * geste ; vendeur ↔ observateur, par le propriétaire ou un responsable de l'établissement, responsable → vendeur ou
   * observateur par le propriétaire seul, dans un établissement ouvert ; vers ou depuis administrateur, par le
   * propriétaire seul (la portée, l'établissement choisi et son ouverture se contrôlent dans le geste). Rend l'état
   * d'avant du compte.
   */
  function gardeDuRole(tx, outils, cible, nouveau) {
    const auteur = outils.moi;
    exigerNiSoiNiLeProprietaire(auteur, cible);
    if (cible.role_societe !== 'membre' && cible.role_societe !== 'administrateur') {
      throw O.refus('refus.comptes.role_fixe');
    }
    if (cible.statut === 'retire') {
      throw O.refus('refus.comptes.deja_retire');
    }
    if (!['vendeur', 'observateur', 'responsable', 'administrateur'].includes(nouveau)) {
      throw new ErreurTechnique('compte.modifier : rôle inconnu', { motif: 'saisie' });
    }
    const avant = etatDu(tx, cible);
    if (avant.role === nouveau) {
      throw O.refus('refus.comptes.meme_role');
    }
    if (cible.role_societe === 'membre' && nouveau === 'responsable') {
      throw O.refus('refus.comptes.nommer_par_son_geste');
    }
    if (cible.role_societe === 'membre' && nouveau !== 'administrateur') {
      if (avant.role === 'responsable') {
        exigerLeProprietaire(auteur);
      } else {
        exigerProprietaireOuResponsable(tx, auteur, avant.etablissementId);
      }
      verifierEtablissementOuvert(tx.un('etablissements', avant.etablissementId), 'refus.comptes.etablissement_ferme');
      return avant;
    }
    exigerLeProprietaire(auteur);
    return avant;
  }

  GESTES.declarer('compte.modifier', {
    espace: ['societe', 'etablissement'],
    autorisation: null,
    jeton: null,
    /* Le changement de rôle (comptes-et-equipe.md) garde le compte, son identifiant et son historique :
       - vendeur ↔ observateur : par le propriétaire ou un responsable de l'établissement ;
       - responsable → vendeur ou observateur, compte de membre → administrateur, administrateur → compte de membre :
         par le propriétaire seul ; un administrateur qui devient membre l'est dans l'établissement de son identifiant,
         choisi la première fois parmi les établissements ouverts, et définitif ensuite.
       L'équipe d'un établissement qui n'est pas ouvert ne change plus : aucun de ces changements n'y touche un compte de
       membre (affectations_dans_un_etablissement_ouvert). La nomination d'un responsable a son geste
       (compte.nommer_responsable). */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const cible = compteVise(outils, donnees);
      const nouveau = donnees.role;
      const avant = gardeDuRole(tx, outils, cible, nouveau);
      const maintenant = tx.maintenant();
      const chaine = (etablissementId) => ({ societeId: cible.societe_id, etablissementId, categorie: 'acces', auteur, cibleType: 'users', cibleId: cible.id });

      if (cible.role_societe === 'membre' && nouveau !== 'administrateur') {
        const etablissement = tx.un('etablissements', avant.etablissementId);
        const interdites = nouveau === 'observateur' ? [...D.CASES_JAMAIS_AU_VENDEUR, D.CASE_DES_NOTES_DE_FRAIS] : D.CASES_JAMAIS_AU_VENDEUR;
        const retirees = supprimerLesCases(tx, avant.affectation.id, (cle) => interdites.includes(cle));
        tx.modifier('affectations', avant.affectation.id, { role: nouveau, avant_la_nomination: null, updated_at: maintenant });
        if (avant.role === 'responsable') {
          const gardees = D.casesDe(tx, avant.affectation.id);
          cocherLesCases(tx, avant.affectation.id, D.modele(tx, nouveau, etablissement).filter((cle) => !gardees.includes(cle)));
        }
        O.auditer(tx, {
          ...chaine(avant.etablissementId),
          action: avant.role === 'responsable' ? 'responsable_retire' : 'role_d_etablissement_change',
          anciennes: { role: avant.role }, nouvelles: { role: nouveau, autorisations_retirees: retirees },
        });
        return { type: 'users', id: cible.id, role: nouveau };
      }

      if (cible.role_societe === 'membre') {
        const portee = porteeSaisie(tx, outils, donnees);
        const etablissementId = avant.etablissementId;
        verifierEtablissementOuvert(tx.un('etablissements', etablissementId), 'refus.comptes.etablissement_ferme');
        supprimerLesCases(tx, avant.affectation.id);
        tx.supprimer('affectations', avant.affectation.id);
        tx.modifier('users', cible.id, { role_societe: 'administrateur', updated_at: maintenant });
        poserLaPortee(tx, auteur, cible, portee, undefined);
        poserLesCasesDeSociete(tx, cible, portee, undefined);
        O.auditer(tx, { ...chaine(null), action: 'role_de_societe_change', anciennes: { role: avant.role, etablissement: tx.un('etablissements', etablissementId).uuid }, nouvelles: { role: 'administrateur', portee: decrireLaPortee(tx, portee) } });
        return { type: 'users', id: cible.id, role: 'administrateur' };
      }

      const identifiant = identifiantDu(tx, cible);
      let etablissementId = identifiant.etablissement_id;
      if (etablissementId === null) {
        const choisi = etablissementVise(outils, donnees.etablissement);
        verifierEtablissementOuvert(choisi, 'refus.comptes.etablissement_ferme');
        etablissementId = choisi.id;
      } else if (donnees.etablissement !== undefined && donnees.etablissement !== tx.un('etablissements', etablissementId).uuid) {
        throw O.refus('refus.comptes.etablissement_de_l_identifiant');
      }
      const etablissement = tx.un('etablissements', etablissementId);
      verifierEtablissementOuvert(etablissement, 'refus.comptes.etablissement_ferme');
      const anciennesAffectations = C.affectationsDe(tx, cible);
      anciennesAffectations.forEach((affectation) => {
        supprimerLesCases(tx, affectation.id);
        tx.supprimer('affectations', affectation.id);
      });
      tx.lire('autorisations_societe', (ligne) => ligne.user_id === cible.id && ligne.societe_id === cible.societe_id)
        .forEach((ligne) => tx.supprimer('autorisations_societe', { user_id: ligne.user_id, autorisation: ligne.autorisation }));
      tx.modifier('users', cible.id, { role_societe: 'membre', updated_at: maintenant });
      if (identifiant.etablissement_id === null) {
        tx.modifier('identifiants', identifiant.id, { etablissement_id: etablissementId });
      }
      const affectation = tx.inserer('affectations', {
        societe_id: cible.societe_id, user_id: cible.id, etablissement_id: etablissementId, role: nouveau, nomme_par: auteur.id, created_at: maintenant, updated_at: maintenant,
      });
      cocherLesCases(tx, affectation.id, D.modele(tx, nouveau, etablissement));
      O.auditer(tx, { ...chaine(null), action: 'role_de_societe_change', anciennes: { role: 'administrateur' }, nouvelles: { role: nouveau, etablissement: etablissement.uuid } });
      return { type: 'users', id: cible.id, role: nouveau };
    },
    confirmation: () => ({ cle_message: 'confirmation.compte.modifier', parametres: {} }),
  });

  /** Les transitions du statut d'un compte ; la suspension et le retrait ferment toutes ses sessions. */
  const TRANSITIONS = Object.freeze({
    'compte.suspendre': { de: ['actif'], vers: 'suspendu', refus: 'refus.comptes.pas_actif', action: 'compte_suspendu', geste: 'suspendre', fermeLesSessions: true },
    'compte.reactiver': { de: ['suspendu'], vers: 'actif', refus: 'refus.comptes.pas_suspendu', action: 'compte_reactive', geste: 'reactiver', fermeLesSessions: false },
    'compte.retirer': { de: ['actif', 'suspendu'], vers: 'retire', refus: 'refus.comptes.deja_retire', action: 'compte_retire', geste: 'retirer', fermeLesSessions: true },
    'compte.reintegrer': { de: ['retire'], vers: 'actif', refus: 'refus.comptes.pas_retire', action: 'compte_reintegre', geste: 'reintegrer', fermeLesSessions: false },
  });

  /**
   * L'autorité de l'auteur pour changer le statut d'un compte : un vendeur ou un observateur, par le propriétaire ou un
   * responsable de son établissement ; un responsable, par le propriétaire, ou, pour le retirer ou le réintégrer
   * seulement, par un administrateur autorisé à nommer et retirer les responsables dans un établissement de sa portée
   * (un responsable retiré par le propriétaire ne se réintègre que par lui : refus.comptes.decision_du_proprietaire,
   * dans le geste) ; tout autre compte, par le propriétaire seul.
   */
  function exigerLAutoriteSurLeStatut(tx, auteur, cible, geste) {
    exigerNiSoiNiLeProprietaire(auteur, cible);
    if (auteur.role_societe === 'proprietaire') {
      return;
    }
    const etat = etatDu(tx, cible);
    if (etat.role === 'vendeur' || etat.role === 'observateur') {
      exigerProprietaireOuResponsable(tx, auteur, etat.etablissementId);
      return;
    }
    if (etat.role === 'responsable' && (geste === 'retirer' || geste === 'reintegrer') && auteur.role_societe === 'administrateur') {
      if (!D.peut(tx, auteur, 'societe.responsables.nommer', etat.etablissementId)) {
        throw new RefusAutorisation({ autorisation: 'societe.responsables.nommer' });
      }
      return;
    }
    throw new RefusAutorisation({ autorisation: 'proprietaire' });
  }

  /**
   * La garde d'un changement de statut : l'autorité de l'auteur, le statut de départ, la décision du propriétaire (un
   * compte qu'il a suspendu ou retiré ne se réactive, ne se réintègre ni ne se retire que par lui) et, pour réintégrer
   * un compte de membre, son établissement ouvert. Rend l'état du compte.
   */
  function gardeDuStatut(tx, outils, cible, transition) {
    const auteur = outils.moi;
    exigerLAutoriteSurLeStatut(tx, auteur, cible, transition.geste);
    if (!transition.de.includes(cible.statut)) {
      throw O.refus(transition.refus);
    }
    const decisionDuProprietaire = cible.statut_decide_par_le_proprietaire === true && cible.statut !== 'actif';
    if (decisionDuProprietaire && auteur.role_societe !== 'proprietaire') {
      throw O.refus('refus.comptes.decision_du_proprietaire');
    }
    const etat = etatDu(tx, cible);
    if (transition.geste === 'reintegrer' && etat.etablissementId !== null) {
      verifierEtablissementOuvert(tx.un('etablissements', etat.etablissementId), 'refus.comptes.etablissement_ferme');
    }
    return etat;
  }

  Object.entries(TRANSITIONS).forEach(([nom, transition]) => {
    GESTES.declarer(nom, {
      espace: ESPACES_CONNECTES,
      autorisation: null,
      jeton: null,
      /* Suspendre, réactiver, retirer, réintégrer : un compte suspendu ou retiré par le propriétaire n'est réactivé ou
         réintégré que par lui, et un compte qu'il a suspendu ne se retire que par lui ; un compte retiré garde son rôle
         et son établissement ; le réintégrer suit les règles de la création de ce rôle. La suspension et le retrait
         ferment aussitôt toutes les sessions du compte, dans la même écriture que le statut ; la réactivation et la
         réintégration ne les rouvrent pas. */
      action(tx, donnees, session, outils) {
        const auteur = outils.moi;
        const cible = compteVise(outils, donnees);
        const etat = gardeDuStatut(tx, outils, cible, transition);
        const maintenant = tx.maintenant();
        tx.modifier('users', cible.id, {
          statut: transition.vers,
          statut_change_par: auteur.id,
          statut_decide_par_le_proprietaire: auteur.role_societe === 'proprietaire',
          ...(transition.fermeLesSessions ? sessionsFermees(cible) : {}),
          updated_at: maintenant,
        });
        O.auditer(tx, {
          societeId: cible.societe_id, etablissementId: etat.etablissementId, categorie: 'acces', action: transition.action, auteur,
          cibleType: 'users', cibleId: cible.id, anciennes: { statut: cible.statut }, nouvelles: { statut: transition.vers },
        });
        return { type: 'users', id: cible.id, statut: transition.vers };
      },
      confirmation: () => ({ cle_message: `confirmation.${nom}`, parametres: {} }),
    });
  });

  /**
   * La garde de l'accès redonné : jamais au propriétaire ni à soi ; par le propriétaire pour tout compte ; par un
   * responsable pour un vendeur ou un observateur de son établissement ; par un administrateur autorisé à redonner
   * l'accès pour un vendeur ou un observateur de sa portée, ou autorisé à nommer les responsables pour un responsable
   * de sa portée ; jamais à un compte retiré. Rend l'état du compte.
   */
  function gardeDeLAcces(tx, outils, cible) {
    const auteur = outils.moi;
    if (cible.role_societe === 'proprietaire') {
      throw O.refus('refus.comptes.acces_du_proprietaire');
    }
    if (cible.id === auteur.id) {
      throw O.refus('refus.comptes.ni_soi_ni_le_proprietaire');
    }
    const etat = etatDu(tx, cible);
    if (auteur.role_societe !== 'proprietaire') {
      if (etat.role === 'vendeur' || etat.role === 'observateur') {
        if (C.roleDans(tx, auteur, etat.etablissementId) !== 'responsable') {
          if (auteur.role_societe !== 'administrateur') {
            throw new RefusAutorisation({ autorisation: 'equipe.vendeurs_observateurs' });
          }
          if (!D.peut(tx, auteur, 'societe.acces.redonner', etat.etablissementId)) {
            throw new RefusAutorisation({ autorisation: 'societe.acces.redonner' });
          }
        }
      } else if (etat.role === 'responsable' && auteur.role_societe === 'administrateur') {
        if (!D.peut(tx, auteur, 'societe.responsables.nommer', etat.etablissementId)) {
          throw new RefusAutorisation({ autorisation: 'societe.responsables.nommer' });
        }
      } else {
        throw new RefusAutorisation({ autorisation: 'proprietaire' });
      }
    }
    if (cible.statut === 'retire') {
      throw O.refus('refus.comptes.deja_retire');
    }
    return etat;
  }

  GESTES.declarer('compte.redonner_acces', {
    espace: ESPACES_CONNECTES,
    autorisation: null,
    jeton: null,
    /* Accès perdu : par le propriétaire pour tout compte ; par un responsable pour un vendeur ou un observateur de son
       établissement ; par un administrateur autorisé à redonner l'accès pour un vendeur ou un observateur de sa
       portée, ou autorisé à nommer les responsables pour un responsable de sa portée. Présente, la personne tape son
       nouveau mot de passe ; absente, il redevient son identifiant (un membre du cabinet doit être présent ; à
       l'expert-comptable de la société, le propriétaire envoie un nouveau lien, au module 14). Chaque renouvellement
       ferme les sessions du compte et prévient le propriétaire quand il ne l'a pas fait lui-même. */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const cible = compteVise(outils, donnees);
      const etat = gardeDeLAcces(tx, outils, cible);
      const present = O.booleen(donnees.present, 'present');
      const identifiant = identifiantDu(tx, cible);
      let mode = 'present';
      let valeurs;
      if (present) {
        O.exigerLaRegleDuMotDePasse(donnees.mot_de_passe, identifiant.identifiant);
        valeurs = { password: Empreinte.motDePasse(donnees.mot_de_passe), mot_de_passe_est_l_identifiant: false };
      } else {
        if (cible.role_societe === 'membre_cabinet') {
          throw O.refus('refus.comptes.present_obligatoire');
        }
        if (cible.role_societe === 'expert_comptable') {
          throw O.refus('demonstration.pas_encore');
        }
        mode = 'absent';
        valeurs = { password: Empreinte.motDePasse(identifiant.identifiant), mot_de_passe_est_l_identifiant: true };
      }
      const maintenant = tx.maintenant();
      tx.modifier('users', cible.id, {
        ...valeurs,
        acces_redonne_le: maintenant,
        acces_redonne_par: auteur.id,
        acces_redonne_mode: mode,
        signaler_le_prochain_mot_de_passe: auteur.role_societe !== 'proprietaire',
        ...sessionsFermees(cible),
        updated_at: maintenant,
      });
      O.auditer(tx, {
        societeId: cible.societe_id, etablissementId: etat.etablissementId, categorie: 'acces', action: 'acces_redonne', auteur,
        cibleType: 'users', cibleId: cible.id, nouvelles: { mode },
      });
      if (auteur.role_societe !== 'proprietaire') {
        O.prevenir(tx, acteur(auteur), 'acces_redonne', {
          etablissementId: etat.etablissementId, parametres: { nom: cible.name, auteur: auteur.name },
        });
      }
      return { type: 'users', id: cible.id, mode, identifiant: identifiant.identifiant, nom: cible.name };
    },
    confirmation: (resultat) => ({ cle_message: `confirmation.compte.redonner_acces.${resultat.mode}`, parametres: { nom: resultat.nom, identifiant: resultat.identifiant } }),
  });

  /* ---------- Identifiant de connexion ---------- */

  /**
   * La garde de la demande de voir un identifiant (comptes-et-equipe.md, « Identifiant de connexion ») : qui lit déjà
   * l'identifiant (le sien ; le propriétaire, ceux des comptes qu'il voit ; le responsable, ceux des vendeurs et des
   * observateurs de son établissement) n'a rien à demander ; un administrateur le demande pour un compte de membre de
   * sa portée, dont aucune lecture ne lui rend l'identifiant. Rend l'état du compte et la ligne de son identifiant.
   */
  function gardeDeLIdentifiant(tx, outils, cible) {
    if (outils.lire.ici('identifiants', { user_id: cible.id }).length > 0) {
      throw O.refus('refus.comptes.identifiant_deja_lu');
    }
    const identifiant = identifiantDu(tx, cible);
    if (outils.moi.role_societe !== 'administrateur' || cible.role_societe !== 'membre' || identifiant === null) {
      throw new Introuvable();
    }
    return { etat: etatDu(tx, cible), identifiant };
  }

  GESTES.declarer('compte.afficher_identifiant', {
    espace: ['societe'],
    autorisation: null,
    jeton: null,
    /* Un administrateur demande à voir l'identifiant d'un compte de membre de sa portée : la demande s'inscrit au
       journal d'audit, sans l'identifiant, et prévient le propriétaire quand le mot de passe du compte est encore son
       identifiant ; l'identifiant ne sort que dans la confirmation de cette demande. */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const cible = compteVise(outils, donnees);
      const { etat, identifiant } = gardeDeLIdentifiant(tx, outils, cible);
      O.auditer(tx, {
        societeId: cible.societe_id, etablissementId: etat.etablissementId, categorie: 'acces', action: 'identifiant_affiche', auteur,
        cibleType: 'users', cibleId: cible.id,
      });
      if (cible.mot_de_passe_est_l_identifiant === true) {
        O.prevenir(tx, acteur(auteur), 'identifiant_affiche', {
          etablissementId: etat.etablissementId, parametres: { nom: cible.name, auteur: auteur.name },
        });
      }
      return { type: 'users', id: cible.id, identifiant: identifiant.identifiant, nom: cible.name };
    },
    confirmation: (resultat) => ({ cle_message: 'confirmation.compte.afficher_identifiant', parametres: { nom: resultat.nom, identifiant: resultat.identifiant } }),
  });

  /* ---------- Responsables ---------- */

  /**
   * La garde de la nomination d'un responsable : ni soi ni le propriétaire ; un compte de membre ; par le propriétaire,
   * ou un administrateur autorisé à nommer les responsables dans l'établissement du compte ; pas déjà responsable ;
   * actif ; dans un établissement ouvert. Rend l'état du compte et son établissement.
   */
  function gardeDeLaNomination(tx, outils, cible) {
    const auteur = outils.moi;
    exigerNiSoiNiLeProprietaire(auteur, cible);
    const etat = etatDu(tx, cible);
    if (cible.role_societe !== 'membre') {
      throw O.refus('refus.comptes.pas_un_membre');
    }
    if (auteur.role_societe !== 'proprietaire') {
      if (auteur.role_societe !== 'administrateur' || !D.peut(tx, auteur, 'societe.responsables.nommer', etat.etablissementId)) {
        throw new RefusAutorisation({ autorisation: 'societe.responsables.nommer' });
      }
    }
    if (etat.role === 'responsable') {
      throw O.refus('refus.comptes.deja_responsable');
    }
    if (cible.statut !== 'actif') {
      throw O.refus('refus.comptes.pas_actif');
    }
    const etablissement = tx.un('etablissements', etat.etablissementId);
    verifierEtablissementOuvert(etablissement, 'refus.comptes.etablissement_ferme');
    return { etat, etablissement };
  }

  GESTES.declarer('compte.nommer_responsable', {
    espace: ['societe', 'etablissement'],
    autorisation: null,
    jeton: null,
    /* Un vendeur ou un observateur devient responsable de son établissement : par le propriétaire, ou par un
       administrateur autorisé à nommer les responsables dans un établissement de sa portée, dont la nomination prend
       effet aussitôt, garde l'état d'avant et prévient le propriétaire, qui l'annule ou la garde. */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const cible = compteVise(outils, donnees);
      const { etat, etablissement } = gardeDeLaNomination(tx, outils, cible);
      const avant = D.casesDe(tx, etat.affectation.id);
      supprimerLesCases(tx, etat.affectation.id, (cle) => !D.CASES_DU_PROPRIETAIRE.includes(cle));
      const parUnAdministrateur = auteur.role_societe === 'administrateur';
      tx.modifier('affectations', etat.affectation.id, {
        role: 'responsable',
        nomme_par: auteur.id,
        avant_la_nomination: parUnAdministrateur ? { role: etat.role, nomme_par: O.uuidDe(tx, 'users', etat.affectation.nomme_par), autorisations: avant } : null,
        updated_at: tx.maintenant(),
      });
      O.auditer(tx, {
        societeId: cible.societe_id, etablissementId: etat.etablissementId, categorie: 'acces', action: 'responsable_nomme', auteur,
        cibleType: 'users', cibleId: cible.id, anciennes: { role: etat.role, autorisations: avant }, nouvelles: { role: 'responsable' },
      });
      if (parUnAdministrateur) {
        O.prevenir(tx, acteur(auteur), 'nomination_par_un_administrateur', {
          etablissementId: etat.etablissementId, parametres: { nom: cible.name, auteur: auteur.name, etablissement: etablissement.nom },
        });
      }
      return { type: 'users', id: cible.id, role: 'responsable' };
    },
    confirmation: () => ({ cle_message: 'confirmation.compte.nommer_responsable', parametres: {} }),
  });

  /** La nomination en attente d'un responsable, ou le refus quand il n'y en a pas. */
  function nominationEnAttente(tx, cible) {
    const etat = etatDu(tx, cible);
    if (etat.role !== 'responsable' || etat.affectation.avant_la_nomination === null) {
      throw O.refus('refus.comptes.aucune_nomination_en_attente');
    }
    return etat;
  }

  /**
   * La garde de « Annuler la nomination » (le geste et la carte de l'« À faire » de la société) : ni soi ni le
   * propriétaire ; une nomination en attente ; le propriétaire, ou l'administrateur qui l'a faite ; un établissement
   * ouvert. Rend l'état du compte et son établissement.
   */
  function gardeDeLAnnulation(tx, outils, cible) {
    const auteur = outils.moi;
    exigerNiSoiNiLeProprietaire(auteur, cible);
    const etat = nominationEnAttente(tx, cible);
    if (auteur.role_societe !== 'proprietaire' && etat.affectation.nomme_par !== auteur.id) {
      throw new RefusAutorisation({ autorisation: 'proprietaire' });
    }
    const etablissement = tx.un('etablissements', etat.etablissementId);
    verifierEtablissementOuvert(etablissement, 'refus.comptes.etablissement_ferme');
    return { etat, etablissement };
  }

  /** La garde de « Garder » (le geste et la carte de l'« À faire ») : ni soi ni le propriétaire ; le propriétaire seul ; une nomination en attente. */
  function gardeDuMaintien(tx, outils, cible) {
    const auteur = outils.moi;
    exigerNiSoiNiLeProprietaire(auteur, cible);
    exigerLeProprietaire(auteur);
    return nominationEnAttente(tx, cible);
  }

  /** Les champs de la nomination lue par la carte de l'« À faire » (nomination_lue). */
  const CHAMPS_DE_LA_NOMINATION_LUE = Object.freeze(['nomme_par', 'role_avant', 'autorisations_avant']);

  /**
   * La nomination que la carte de l'« À faire » a lue à son affichage, quand l'écran l'envoie (nomination_lue) : l'uuid
   * de l'administrateur qui l'a faite, le rôle et les cases d'avant (ceux que la carte annonce rendre). Une autre
   * nomination depuis (annulée puis refaite par un autre administrateur, ou sur d'autres cases d'avant) :
   * refus.comptes.nomination_changee, avant toute écriture ; une saisie d'une autre forme est une erreur de structure.
   */
  function exigerLaNominationLue(tx, etat, lue) {
    if (lue === undefined) {
      return;
    }
    if (lue === null || typeof lue !== 'object' || Array.isArray(lue)) {
      throw new ErreurTechnique('saisie : nomination_lue est un objet', { motif: 'saisie' });
    }
    refuserLesChampsNonDeclares(lue, CHAMPS_DE_LA_NOMINATION_LUE);
    if (typeof lue.nomme_par !== 'string' || typeof lue.role_avant !== 'string') {
      throw new ErreurTechnique('saisie : nomination_lue.nomme_par et nomination_lue.role_avant sont des textes', { motif: 'saisie' });
    }
    const casesLues = O.listeDeTextes(lue.autorisations_avant, 'nomination_lue.autorisations_avant');
    const avant = etat.affectation.avant_la_nomination;
    const casesAvant = [...new Set(avant.autorisations)].sort();
    if (lue.nomme_par !== O.uuidDe(tx, 'users', etat.affectation.nomme_par) || lue.role_avant !== avant.role
      || casesLues.length !== casesAvant.length || casesLues.some((cle, rang) => cle !== casesAvant[rang])) {
      throw O.refus('refus.comptes.nomination_changee');
    }
  }

  GESTES.declarer('compte.annuler_nomination', {
    espace: ['societe', 'etablissement'],
    autorisation: null,
    jeton: null,
    /* Le propriétaire annule en un clic la nomination faite par un administrateur ; l'administrateur annule la sienne
       faite par erreur. Le compte retrouve son rôle et ses cases d'avant, seulement dans un établissement ouvert : l'équipe
       d'un établissement fermé ne change plus (affectations_dans_un_etablissement_ouvert). La carte de l'« À faire »
       envoie la nomination qu'elle a lue (exigerLaNominationLue). */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const cible = compteVise(outils, donnees);
      const { etat, etablissement } = gardeDeLAnnulation(tx, outils, cible);
      exigerLaNominationLue(tx, etat, donnees.nomination_lue);
      const avant = etat.affectation.avant_la_nomination;
      supprimerLesCases(tx, etat.affectation.id);
      const nommeAvant = avant.nomme_par === null ? null : O.ligneParUuid(tx, 'users', avant.nomme_par);
      tx.modifier('affectations', etat.affectation.id, { role: avant.role, nomme_par: nommeAvant === null ? null : nommeAvant.id, avant_la_nomination: null, updated_at: tx.maintenant() });
      cocherLesCases(tx, etat.affectation.id, avant.autorisations.filter((cle) => D.casesValables(tx, etablissement).includes(cle)));
      O.auditer(tx, {
        societeId: cible.societe_id, etablissementId: etat.etablissementId, categorie: 'acces', action: 'nomination_annulee', auteur,
        cibleType: 'users', cibleId: cible.id, anciennes: { role: 'responsable' }, nouvelles: { role: avant.role, autorisations: avant.autorisations },
      });
      return { type: 'users', id: cible.id, role: avant.role };
    },
    confirmation: () => ({ cle_message: 'confirmation.compte.annuler_nomination', parametres: {} }),
  });

  GESTES.declarer('compte.garder_nomination', {
    espace: ['societe', 'etablissement'],
    autorisation: null,
    jeton: null,
    /* Le propriétaire garde la nomination faite par un administrateur : elle quitte l'« À faire ». La carte de
       l'« À faire » envoie la nomination qu'elle a lue (exigerLaNominationLue). */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const cible = compteVise(outils, donnees);
      const etat = gardeDuMaintien(tx, outils, cible);
      exigerLaNominationLue(tx, etat, donnees.nomination_lue);
      tx.modifier('affectations', etat.affectation.id, { avant_la_nomination: null, updated_at: tx.maintenant() });
      O.auditer(tx, {
        societeId: cible.societe_id, etablissementId: etat.etablissementId, categorie: 'acces', action: 'nomination_gardee', auteur, cibleType: 'users', cibleId: cible.id,
      });
      return { type: 'users', id: cible.id, role: 'responsable' };
    },
    confirmation: () => ({ cle_message: 'confirmation.compte.garder_nomination', parametres: {} }),
  });

  /* ---------- Autorisations ---------- */

  /**
   * La garde des cases d'un compte : ni soi ni le propriétaire ; jamais l'expert-comptable de la société ; l'affectation
   * visée (celle d'un compte de membre, dont l'établissement est le sien ; pour un autre compte, celle de
   * l'établissement donné, ou de tous les établissements) ; l'autorité de l'auteur. Vendeur ou observateur : le
   * propriétaire, sans limite ; un responsable de l'établissement, limité aux siennes hors le livre de police ; un
   * administrateur qui a l'accès à tous les établissements, limité au livre de police. Responsable, administrateur,
   * membre du cabinet : le propriétaire seul. Rend { etat, affectation, limite } : limite, null ou { cases, refus },
   * borne les cases que la grille change.
   */
  function gardeDesCases(tx, outils, cible, etablissement) {
    const auteur = outils.moi;
    exigerNiSoiNiLeProprietaire(auteur, cible);
    if (cible.role_societe === 'expert_comptable') {
      throw O.refus('refus.autorisations.compte_sans_autorisations');
    }
    const etat = etatDu(tx, cible);
    let affectation;
    if (cible.role_societe === 'membre') {
      affectation = etat.affectation;
      if (etablissement !== undefined && etablissement !== tx.un('etablissements', etat.etablissementId).uuid) {
        throw new Introuvable();
      }
    } else {
      const etablissementId = etablissement === undefined || etablissement === null ? null : etablissementVise(outils, etablissement).id;
      affectation = C.affectationsDe(tx, cible).find((ligne) => ligne.etablissement_id === etablissementId) || null;
      if (affectation === null) {
        throw new Introuvable();
      }
    }
    if (etat.role !== 'vendeur' && etat.role !== 'observateur') {
      exigerLeProprietaire(auteur);
      return { etat, affectation, limite: null };
    }
    if (auteur.role_societe === 'proprietaire') {
      return { etat, affectation, limite: null };
    }
    if (C.roleDans(tx, auteur, etat.etablissementId) === 'responsable') {
      return { etat, affectation, limite: { cases: casesDuResponsable(tx, auteur, etat.etablissementId), refus: () => O.refus('refus.autorisations.au_dela_des_siennes') } };
    }
    if (auteur.role_societe === 'administrateur' && C.accesATous(tx, auteur)) {
      return { etat, affectation, limite: { cases: [D.CASE_DU_LIVRE_DE_POLICE], refus: () => new RefusAutorisation({ autorisation: 'equipe.vendeurs_observateurs' }) } };
    }
    throw new RefusAutorisation({ autorisation: 'equipe.vendeurs_observateurs' });
  }

  /** Le lieu des cases d'une affectation qui n'est pas celle d'un compte de membre : son établissement, ou la société. */
  function lieuDesCases(tx, cible, affectation) {
    return affectation.etablissement_id === null ? activitesDeLaSociete(tx, cible.societe_id) : tx.un('etablissements', affectation.etablissement_id);
  }

  /**
   * Les cases que l'auteur peut cocher ou décocher sur ce compte, une à une, telles que autorisations.cocher les
   * accepte : aucune quand la garde refuse ; sinon les cases qui valent dans le lieu, dans la limite de l'auteur, et,
   * pour un compte de membre, celles que son rôle peut avoir (verifierLesCasesDUnMembre, la règle du geste).
   */
  function casesModifiables(tx, outils, cible, etablissement) {
    let garde = null;
    if (!passe(() => {
      garde = gardeDesCases(tx, outils, cible, etablissement);
    })) {
      return [];
    }
    const { etat, affectation, limite } = garde;
    if (cible.role_societe !== 'membre') {
      return D.casesValables(tx, lieuDesCases(tx, cible, affectation));
    }
    const lieu = tx.un('etablissements', etat.etablissementId);
    return D.casesValables(tx, lieu).filter((cle) => (limite === null || limite.cases.includes(cle)) && passe(() => verifierLesCasesDUnMembre(tx, etat.role, lieu, [cle])));
  }

  /**
   * L'état qu'une fenêtre a lu à son ouverture, quand l'écran l'envoie (`lu`, une liste de cases) : le même, comme
   * ensemble, que l'état d'aujourd'hui, sinon le refus refus.autorisations.changees_depuis_l_ouverture, avant toute
   * écriture. Un changement fait depuis dans un autre onglet n'est jamais défait sans le dire (m9 de la revue).
   */
  function exigerLEtatLu(lu, nom, aujourdHui) {
    if (lu === undefined) {
      return;
    }
    const lues = O.listeDeTextes(lu, nom);
    const actuelles = [...new Set(aujourdHui)].sort();
    if (lues.length !== actuelles.length || lues.some((cle, rang) => cle !== actuelles[rang])) {
      throw O.refus('refus.autorisations.changees_depuis_l_ouverture');
    }
  }

  GESTES.declarer('autorisations.cocher', {
    espace: ESPACES_CONNECTES,
    autorisation: null,
    jeton: null,
    /* Une seule écriture pour toute la grille d'un compte dans un établissement (ou, pour un administrateur, dans tous
       ses établissements), et, pour un administrateur, ses cases de société. Personne ne modifie ses propres droits
       ni ceux du propriétaire. Vendeur ou observateur : le propriétaire ; un responsable de l'établissement, dans les
       siennes et jamais le livre de police ; un administrateur de tous les établissements, le livre de police seul.
       Responsable, administrateur, membre du cabinet : le propriétaire seul. Les fenêtres « Rôle et autorisations » et
       « Modifier la portée et les autorisations de société » envoient aussi l'état lu à leur ouverture
       (autorisations_lues, et autorisations_societe_lues pour les cases de société) : changé depuis, rien ne s'écrit. */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const cible = compteVise(outils, donnees);
      const { etat, affectation, limite } = gardeDesCases(tx, outils, cible, donnees.etablissement);
      const voulues = O.listeDeTextes(donnees.autorisations, 'autorisations');
      const actuelles = D.casesDe(tx, affectation.id);
      exigerLEtatLu(donnees.autorisations_lues, 'autorisations_lues', actuelles);
      exigerLEtatLu(donnees.autorisations_societe_lues, 'autorisations_societe_lues',
        tx.lire('autorisations_societe', (ligne) => ligne.user_id === cible.id && ligne.societe_id === cible.societe_id).map((ligne) => ligne.autorisation));
      const ajoutees = voulues.filter((cle) => !actuelles.includes(cle));
      const retirees = actuelles.filter((cle) => !voulues.includes(cle));
      const changees = [...ajoutees, ...retirees];

      if (etat.role === 'vendeur' || etat.role === 'observateur') {
        if (limite !== null && changees.some((cle) => !limite.cases.includes(cle))) {
          throw limite.refus();
        }
        verifierLesCasesDUnMembre(tx, etat.role, tx.un('etablissements', etat.etablissementId), ajoutees);
      } else if (etat.role === 'responsable') {
        verifierLesCasesDUnMembre(tx, 'responsable', tx.un('etablissements', etat.etablissementId), voulues);
      } else {
        const referentiel = new Set(tx.lire('referentiel_autorisations_etablissement').map((ligne) => ligne.cle));
        ajoutees.forEach((cle) => {
          if (!referentiel.has(cle)) {
            throw new ErreurTechnique(`case inconnue : ${cle}`, { motif: 'saisie' });
          }
        });
        const valables = D.casesValables(tx, lieuDesCases(tx, cible, affectation));
        if (ajoutees.some((cle) => !valables.includes(cle))) {
          throw O.refus('refus.autorisations.sans_objet_ici');
        }
      }
      let casesDeSociete = null;
      if (donnees.autorisations_societe !== undefined) {
        if (cible.role_societe !== 'administrateur') {
          throw new ErreurTechnique('autorisations.cocher : cases de société pour un compte qui n\'est pas administrateur', { motif: 'saisie' });
        }
        casesDeSociete = poserLesCasesDeSociete(tx, cible, { tous: C.accesATous(tx, cible) }, O.listeDeTextes(donnees.autorisations_societe, 'autorisations_societe'));
      }
      retirees.forEach((cle) => tx.supprimer('autorisations_affectations', { affectation_id: affectation.id, autorisation: cle }));
      cocherLesCases(tx, affectation.id, ajoutees);
      if (changees.length > 0 || casesDeSociete !== null) {
        O.auditer(tx, {
          societeId: cible.societe_id, etablissementId: affectation.etablissement_id, categorie: 'acces', action: 'droits_modifies', auteur,
          cibleType: 'users', cibleId: cible.id,
          anciennes: { autorisations: actuelles, autorisations_societe: casesDeSociete === null ? undefined : casesDeSociete.avant },
          nouvelles: { autorisations: voulues, autorisations_societe: casesDeSociete === null ? undefined : casesDeSociete.apres },
        });
      }
      return { type: 'affectations', id: affectation.id };
    },
    confirmation: () => ({ cle_message: 'confirmation.autorisations.cocher', parametres: {} }),
  });

  /* ---------- Administrateurs ---------- */

  /** La portée saisie pour un administrateur : tous les établissements, ou une sélection d'établissements visibles. */
  function porteeSaisie(tx, outils, donnees) {
    const tous = O.booleen(donnees.tous, 'tous');
    if (tous) {
      return { tous: true, etablissements: [] };
    }
    if (!Array.isArray(donnees.etablissements)) {
      throw new ErreurTechnique('portée : etablissements est une liste', { motif: 'saisie' });
    }
    const ids = [...new Set(donnees.etablissements.map((uuid) => etablissementVise(outils, uuid).id))].sort((a, b) => a - b);
    if (ids.length === 0) {
      throw O.refus('refus.administrateurs.portee_vide');
    }
    return { tous: false, etablissements: ids };
  }

  /**
   * La portée qu'une fenêtre a lue à son ouverture, quand l'écran l'envoie (tous_lu et etablissements_lus, ensemble) :
   * la même que la portée d'aujourd'hui (l'accès à tous, et les établissements comme ensemble d'uuid), sinon le refus
   * refus.autorisations.changees_depuis_l_ouverture, avant toute écriture, comme les cases lues (exigerLEtatLu).
   */
  function exigerLaPorteeLue(tx, donnees, avant) {
    if (donnees.tous_lu === undefined && donnees.etablissements_lus === undefined) {
      return;
    }
    const tousLu = O.booleen(donnees.tous_lu, 'tous_lu');
    const lus = O.listeDeTextes(donnees.etablissements_lus, 'etablissements_lus');
    const actuels = avant.etablissements.map((etablissementId) => tx.un('etablissements', etablissementId).uuid).sort();
    if (tousLu !== avant.tous || lus.length !== actuels.length || lus.some((uuid, rang) => uuid !== actuels[rang])) {
      throw O.refus('refus.autorisations.changees_depuis_l_ouverture');
    }
  }

  /** La portée telle que le journal d'audit l'écrit : « tous », ou les uuid des établissements, jamais leurs id. */
  function decrireLaPortee(tx, portee) {
    return portee.tous ? 'tous' : portee.etablissements.map((etablissementId) => tx.un('etablissements', etablissementId).uuid).sort();
  }

  /** Les établissements de la société qui cochent une activité, comme un établissement qui les réunit toutes. */
  function activitesDeLaSociete(tx, societeId) {
    const etablissements = tx.lire('etablissements', (ligne) => ligne.societe_id === societeId);
    return Object.fromEntries(ACTIVITES.map((activite) => [activite, etablissements.some((ligne) => ligne[activite] === true)]));
  }

  /**
   * Pose les affectations d'un administrateur pour sa portée, chacune avec ses cases : celles saisies, sinon le
   * modèle de l'administrateur, gardées seulement là où elles valent (activités de l'établissement, ou d'un
   * établissement de la société pour l'accès à tous).
   */
  function poserLaPortee(tx, auteur, compte, portee, cases) {
    const maintenant = tx.maintenant();
    const referentiel = new Set(tx.lire('referentiel_autorisations_etablissement').map((ligne) => ligne.cle));
    (cases || []).forEach((cle) => {
      if (!referentiel.has(cle)) {
        throw new ErreurTechnique(`case inconnue : ${cle}`, { motif: 'saisie' });
      }
    });
    const cibles = portee.tous ? [null] : portee.etablissements;
    return cibles.map((etablissementId) => {
      const activites = etablissementId === null ? activitesDeLaSociete(tx, compte.societe_id) : tx.un('etablissements', etablissementId);
      const valables = D.casesValables(tx, activites);
      const voulues = cases === undefined ? D.modele(tx, 'administrateur', activites) : cases.filter((cle) => valables.includes(cle));
      const affectation = tx.inserer('affectations', {
        societe_id: compte.societe_id, user_id: compte.id, etablissement_id: etablissementId, role: null, nomme_par: auteur.id, created_at: maintenant, updated_at: maintenant,
      });
      cocherLesCases(tx, affectation.id, voulues);
      return affectation;
    });
  }

  /**
   * Pose les cases de société d'un administrateur : celles saisies (sinon « Établissements : créer, modifier, fermer
   * et rouvrir » à la création) ; les paramètres de la société seulement avec l'accès à tous les établissements.
   * Rend les cases d'avant et d'après.
   */
  function poserLesCasesDeSociete(tx, compte, portee, cases) {
    const referentiel = new Set(tx.lire('referentiel_autorisations_societe').map((ligne) => ligne.cle));
    const actuelles = tx.lire('autorisations_societe', (ligne) => ligne.user_id === compte.id && ligne.societe_id === compte.societe_id).map((ligne) => ligne.autorisation).sort();
    let voulues = cases === undefined ? (actuelles.length === 0 ? ['societe.etablissements.gerer'] : actuelles) : cases;
    voulues.forEach((cle) => {
      if (!referentiel.has(cle)) {
        throw new ErreurTechnique(`case de société inconnue : ${cle}`, { motif: 'saisie' });
      }
    });
    if (!portee.tous) {
      if (cases !== undefined && voulues.includes('societe.parametres.gerer')) {
        throw O.refus('refus.administrateurs.parametres_avec_tous');
      }
      voulues = voulues.filter((cle) => cle !== 'societe.parametres.gerer');
    }
    voulues = [...new Set(voulues)].sort();
    actuelles.filter((cle) => !voulues.includes(cle))
      .forEach((cle) => tx.supprimer('autorisations_societe', { user_id: compte.id, autorisation: cle }));
    voulues.filter((cle) => !actuelles.includes(cle))
      .forEach((cle) => tx.inserer('autorisations_societe', { societe_id: compte.societe_id, user_id: compte.id, autorisation: cle }));
    return { avant: actuelles, apres: voulues };
  }

  /**
   * La garde de la création d'un administrateur : le propriétaire seul, dans une société de type « Entreprise » (un
   * cabinet d'expertise comptable n'a pas d'administrateur).
   */
  function gardeDeLaCreationDUnAdministrateur(tx, auteur) {
    exigerLeProprietaire(auteur);
    verifierLaSocieteEntreprise(tx.un('societes', auteur.societe_id), 'refus.administrateurs.pas_dans_un_cabinet');
  }

  GESTES.declarer('administrateur.creer', {
    espace: ['societe'],
    autorisation: null,
    jeton: 'societe',
    /* Seul le propriétaire crée un administrateur, dans une société de type « Entreprise », avec l'accès à tous les
       établissements, présents et futurs, ou à une sélection, et ses cases ; premier mot de passe : l'identifiant, que
       l'administrateur change à sa première connexion. */
    cible(tx, donnees, session, outils) {
      gardeDeLaCreationDUnAdministrateur(tx, outils.moi);
      return { portee: porteeSaisie(tx, outils, donnees) };
    },
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const nom = O.texteObligatoire(donnees.nom, 255, 'refus.comptes.nom_obligatoire');
      const { portee } = outils.cible;
      const cases = donnees.autorisations === undefined ? undefined : O.listeDeTextes(donnees.autorisations, 'autorisations');
      const casesDeSociete = donnees.autorisations_societe === undefined ? undefined : O.listeDeTextes(donnees.autorisations_societe, 'autorisations_societe');
      const maintenant = tx.maintenant();
      const valeur = O.tirerIdentifiant(tx);
      const compte = tx.inserer('users', {
        societe_id: auteur.societe_id,
        role_societe: 'administrateur',
        name: nom,
        password: Empreinte.motDePasse(valeur),
        mot_de_passe_est_l_identifiant: true,
        cree_par: auteur.id,
        created_at: maintenant,
        updated_at: maintenant,
      });
      tx.inserer('identifiants', {
        identifiant: valeur, societe_id: auteur.societe_id, user_id: compte.id, etablissement_id: null,
        jeton_de_creation: outils.jeton, empreinte_de_creation: outils.empreinte, created_at: maintenant,
      });
      poserLaPortee(tx, auteur, compte, portee, cases);
      const casesPosees = poserLesCasesDeSociete(tx, compte, portee, casesDeSociete);
      O.auditer(tx, {
        societeId: auteur.societe_id, categorie: 'acces', action: 'administrateur_cree', auteur, cibleType: 'users', cibleId: compte.id,
        nouvelles: { nom, portee: decrireLaPortee(tx, portee), autorisations_societe: casesPosees.apres },
      });
      return { type: 'users', id: compte.id, identifiant: valeur };
    },
    /* Une fois la cible contrôlée comme pour une demande neuve et l'administrateur créé relu dans la portée de la
       session par le serveur (outils.resultat) : son identifiant ; son nom, le serveur le lit lui-même. */
    rejouer(trace, donnees, session, outils) {
      const compte = outils.resultat;
      return { type: 'users', id: compte.id, identifiant: identifiantDuRejeu(outils, compte).identifiant };
    },
    /* L'administrateur créé (type, uuid), son identifiant et son nom d'aujourd'hui (le texte tapé, que le serveur lit
       sur la ligne du compte, relue dans la portée de la session). */
    reponse: { identifiant: 'valeur', nom: { colonne: 'name' } },
    resultat: 'users',
    confirmation: (reponse) => ({ cle_message: 'confirmation.administrateur.creer', parametres: { nom: reponse.nom, identifiant: reponse.identifiant } }),
  });

  GESTES.declarer('administrateur.portee', {
    espace: ['societe'],
    autorisation: null,
    jeton: null,
    /* Le propriétaire change l'accès d'un administrateur : les affectations retirées partent avec leurs cases, les
       nouvelles reçoivent le modèle de l'administrateur ; sans l'accès à tous, les paramètres de la société partent.
       La fenêtre « Modifier la portée et les autorisations de société » envoie aussi la portée lue à son ouverture
       (tous_lu, etablissements_lus : les uuid des établissements lus) : changée depuis, rien ne s'écrit (défaut 7). */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      exigerLeProprietaire(auteur);
      const cible = compteVise(outils, donnees);
      exigerNiSoiNiLeProprietaire(auteur, cible);
      if (cible.role_societe !== 'administrateur') {
        throw O.refus('refus.administrateurs.pas_un_administrateur');
      }
      const actuelles = C.affectationsDe(tx, cible);
      const avant = { tous: actuelles.some((ligne) => ligne.etablissement_id === null), etablissements: actuelles.map((ligne) => ligne.etablissement_id).filter((id) => id !== null).sort((a, b) => a - b) };
      exigerLaPorteeLue(tx, donnees, avant);
      const portee = porteeSaisie(tx, outils, donnees);
      const gardees = portee.tous === avant.tous ? actuelles.filter((ligne) => portee.tous || portee.etablissements.includes(ligne.etablissement_id)) : [];
      actuelles.filter((ligne) => !gardees.includes(ligne)).forEach((ligne) => {
        supprimerLesCases(tx, ligne.id);
        tx.supprimer('affectations', ligne.id);
      });
      const dejaLa = new Set(gardees.map((ligne) => ligne.etablissement_id));
      const nouvelles = portee.tous ? (gardees.length === 0 ? { tous: true, etablissements: [] } : null)
        : { tous: false, etablissements: portee.etablissements.filter((id) => !dejaLa.has(id)) };
      if (nouvelles !== null && (nouvelles.tous || nouvelles.etablissements.length > 0)) {
        poserLaPortee(tx, auteur, cible, nouvelles, undefined);
      }
      poserLesCasesDeSociete(tx, cible, portee, undefined);
      O.auditer(tx, {
        societeId: cible.societe_id, categorie: 'acces', action: 'administrateur_modifie', auteur, cibleType: 'users', cibleId: cible.id,
        anciennes: { portee: decrireLaPortee(tx, avant) }, nouvelles: { portee: decrireLaPortee(tx, portee) },
      });
      return { type: 'users', id: cible.id };
    },
    confirmation: () => ({ cle_message: 'confirmation.administrateur.portee', parametres: {} }),
  });

  /**
   * Les champs que « Transmettre la propriété » envoie : le compte de l'administrateur et le mot de passe redonné. Toute
   * autre saisie est refusée en erreur de structure.
   */
  const CHAMPS_DE_LA_TRANSMISSION = Object.freeze(['compte', 'mot_de_passe']);

  /** Une adresse e-mail comparée sans casse ni blancs de tête et de fin (l'unicité users_adresse_de_connexion). */
  const adresseComparee = (adresse) => (typeof adresse === 'string' ? adresse.trim().toLowerCase() : '');

  GESTES.declarer('transmission.verifier', {
    espace: ['societe'],
    autorisation: null,
    jeton: null,
    /* « Transmettre la propriété », en attendant le geste du module 2 (transmission.proposer, qui le remplace) : le
       serveur contrôle la demande dans l'ordre de la règle (comptes-et-equipe.md, « Transmettre la propriété » ne se
       montre que pour un administrateur actif), chaque refus avec sa clé du catalogue, et n'écrit rien :
       1. le propriétaire (RefusAutorisation, autorisation « proprietaire ») ; le compte visé, lu dans la portée de la
          session (Introuvable pour un compte d'une autre société ou absent, avant tout autre contrôle sur lui) ;
       2. l'inscription de la société non close (refus.transmission.inscription_close) ;
       3. un autre compte, administrateur de la société (refus.transmission.autre_administrateur), actif
          (refus.transmission.administrateur_actif) ;
       4. aucun autre champ que le compte et le mot de passe (refus.base.structure) ;
       5. le mot de passe redonné, saisi puis juste (exigerLeMotDePasse : vide ou faux, « Le mot de passe est
          incorrect. ») ;
       6. le mot de passe choisi par l'administrateur (refus.transmission.mot_de_passe_a_choisir) ;
       7. son adresse e-mail renseignée, différente de l'adresse de connexion de tout propriétaire, des autres sociétés
          comprises (l'unicité voulue dans tout le logiciel, isolation-et-lectures.md), sans rien en dire : un seul
          message pour tous ces cas (refus.transmission.adresse_e_mail).
       Le dernier contrôle de la règle, les caisses personnelles du propriétaire fermées, attend le module 6 (les
       caisses) et transmission.proposer (cahier/6, « Démonstration seule »). */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      exigerLeProprietaire(auteur);
      const cible = compteVise(outils, donnees);
      if (tx.un('societes', auteur.societe_id).close_le !== null) {
        throw O.refus('refus.transmission.inscription_close');
      }
      if (cible.id === auteur.id || cible.role_societe !== 'administrateur') {
        throw O.refus('refus.transmission.autre_administrateur');
      }
      if (cible.statut !== 'actif') {
        throw O.refus('refus.transmission.administrateur_actif');
      }
      refuserLesChampsNonDeclares(donnees, CHAMPS_DE_LA_TRANSMISSION);
      O.exigerLeMotDePasse(auteur, donnees.mot_de_passe);
      if (cible.mot_de_passe_est_l_identifiant !== false) {
        throw O.refus('refus.transmission.mot_de_passe_a_choisir');
      }
      const adresse = adresseComparee(cible.email);
      if (adresse === '' || tx.lire('users', (ligne) => ligne.role_societe === 'proprietaire' && adresseComparee(ligne.email) === adresse).length > 0) {
        throw O.refus('refus.transmission.adresse_e_mail');
      }
      return { type: 'users', id: cible.id };
    },
  });

  /* ---------- Établissements ---------- */

  /**
   * Le territoire d'un établissement, lu à sa commune (code de commune entier, à défaut code postal entier) :
   * Corse, départements d'outre-mer, collectivités de Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon,
   * sinon la métropole. Un code hors de ces territoires (Polynésie, Nouvelle-Calédonie, Wallis-et-Futuna, Monaco…)
   * est refusé.
   */
  function territoireDe(codeCommune, codePostal) {
    const commune = typeof codeCommune === 'string' ? codeCommune.trim().toUpperCase() : '';
    const postal = typeof codePostal === 'string' ? codePostal.trim() : '';
    if (commune === '') {
      return territoireDuCodePostal(postal);
    }
    const parLaCommune = territoireDeLaCommune(commune);
    if (postal !== '' && territoireDuCodePostal(postal) !== parLaCommune) {
      throw O.refus('refus.etablissements.commune_et_code_postal');
    }
    return parLaCommune;
  }

  /** Le territoire d'un code officiel de commune, comparé en entier ; refusé hors de PILIQI. */
  function territoireDeLaCommune(commune) {
    if (!/^(?:[0-9]{5}|2[AB][0-9]{3})$/u.test(commune)) {
      throw O.refus('refus.etablissements.commune_invalide');
    }
    if (/^2[AB]/u.test(commune)) {
      return 'corse';
    }
    if (/^9[78]/u.test(commune)) {
      const trouve = TERRITOIRES_PAR_COMMUNE.find(([prefixe]) => commune.startsWith(prefixe));
      if (trouve === undefined) {
        throw O.refus('refus.etablissements.territoire_hors_de_piliqi');
      }
      return trouve[1];
    }
    return 'metropole';
  }

  /** Le territoire d'un code postal, comparé en entier ; refusé hors de PILIQI. */
  function territoireDuCodePostal(postal) {
    if (!/^[0-9]{5}$/u.test(postal)) {
      throw O.refus('refus.etablissements.code_postal_invalide');
    }
    if (/^9[78]/u.test(postal)) {
      const trouve = TERRITOIRES_PAR_CODE_POSTAL.find(([prefixe]) => postal.startsWith(prefixe));
      if (trouve === undefined) {
        throw O.refus('refus.etablissements.territoire_hors_de_piliqi');
      }
      return trouve[1];
    }
    if (postal.startsWith('20')) {
      return 'corse';
    }
    if (postal.startsWith('00')) {
      throw O.refus('refus.etablissements.code_postal_invalide');
    }
    return 'metropole';
  }

  function codeDEtablissement(valeur) {
    const code = typeof valeur === 'string' ? valeur.trim().toUpperCase() : '';
    if (!/^[A-Z0-9]{2,10}$/u.test(code)) {
      throw O.refus('refus.etablissements.code_invalide');
    }
    return code;
  }

  function activitesSaisies(valeur) {
    if (valeur === undefined) {
      return Object.fromEntries(ACTIVITES.map((activite) => [activite, false]));
    }
    if (valeur === null || typeof valeur !== 'object' || Array.isArray(valeur)) {
      throw new ErreurTechnique('activites est un objet', { motif: 'saisie' });
    }
    Object.keys(valeur).forEach((cle) => {
      if (!ACTIVITES.includes(cle)) {
        throw new ErreurTechnique(`activité inconnue : ${cle}`, { motif: 'saisie' });
      }
    });
    return Object.fromEntries(ACTIVITES.map((activite) => [activite, valeur[activite] === undefined ? false : O.booleen(valeur[activite], activite)]));
  }

  /** Autorité de société sur un établissement : le propriétaire, ou un administrateur ainsi autorisé dans sa portée. */
  function exigerLaGestionDesEtablissements(tx, auteur, etablissementId, avecAccesATous) {
    if (auteur.role_societe === 'proprietaire') {
      return;
    }
    if (auteur.role_societe !== 'administrateur' || !D.peut(tx, auteur, 'societe.etablissements.gerer', etablissementId)) {
      throw new RefusAutorisation({ autorisation: 'societe.etablissements.gerer' });
    }
    if (avecAccesATous && !C.accesATous(tx, auteur)) {
      throw new RefusAutorisation({ autorisation: 'acces_a_tous_les_etablissements' });
    }
  }

  /**
   * Le SIRET d'un nouvel établissement n'est réservé par aucun établissement de la société : celui qui le porte refuse
   * comme l'unicité etablissements_siret_par_societe ; celui qui l'a porté le garde réservé à son historique, et le
   * refus le nomme (la création demande l'accès à tous les établissements : l'auteur les voit tous). Un SIRET réservé
   * par une autre société n'arrive qu'avec la clôture d'une inscription (module 2, LP-61) : le refus ne la révèle jamais.
   */
  function verifierLeSiretLibreDansLaSociete(tx, societe, siret) {
    const reserve = tx.lire('sirets_etablissements', (ligne) => ligne.societe_id === societe.id && ligne.siret === siret && ligne.libere_le === null)[0];
    if (reserve === undefined) {
      return;
    }
    const etablissement = tx.un('etablissements', reserve.etablissement_id);
    if (etablissement.siret === siret && etablissement.siret_libere_le === null) {
      throw O.refus('refus.etablissements.etablissements_siret_par_societe');
    }
    throw O.refus('refus.etablissements.siret_reserve', { etablissement: etablissement.nom });
  }

  function verifierLaSocieteActive(societe) {
    if (societe.statut !== 'active' || societe.close_le !== null) {
      throw O.refus('refus.societe.pas_active');
    }
  }

  function ouvrirUnePeriode(tx, etablissement, auteur) {
    const societe = tx.un('societes', etablissement.societe_id);
    if (societe.validee_le === null) {
      return null;
    }
    const maintenant = tx.maintenant();
    return tx.inserer('periodes_activite', {
      societe_id: etablissement.societe_id, etablissement_id: etablissement.id, debut: maintenant, ouverte_par: auteur.id, ouverte_par_nom: auteur.name, created_at: maintenant, updated_at: maintenant,
    });
  }

  /**
   * Les champs que l'écran envoie à la création. Le répertoire Sirene donne tout le reste (outils.service, lu par avant)
   * : l'adresse, le code postal, la commune et sa ville, le territoire, le code d'activité et sa nomenclature, la
   * diffusion partielle ; une saisie de l'un d'eux, ou d'une entrée du répertoire, est refusée en erreur de structure,
   * jamais gardée. La ligne d'adresse (adresse, complement_adresse) et le code postal ne se tapent que pour un
   * établissement en diffusion partielle, dont le répertoire ne diffuse que la commune et le code d'activité.
   */
  const CHAMPS_DE_LA_CREATION = Object.freeze(['nom', 'code', 'siret', 'adresse', 'complement_adresse', 'code_postal', 'email', 'activites', 'proprietaire_vend', 'mot_de_passe']);
  /**
   * Les champs que l'écran envoie à la fermeture et à la réouverture : l'établissement, le motif (à la fermeture) et le
   * mot de passe redonné. Le statut, le territoire, une entrée du répertoire ou toute autre saisie sont refusés.
   */
  const CHAMPS_DE_LA_FERMETURE = Object.freeze(['etablissement', 'motif', 'mot_de_passe']);
  const CHAMPS_DE_LA_REOUVERTURE = Object.freeze(['etablissement', 'mot_de_passe']);

  /**
   * Refuse en erreur de structure (refus.base.structure, le détail à la console) tout champ de la saisie que le geste ne
   * déclare pas : la création, la réouverture et la fermeture d'un établissement refusent un tel champ, jamais ne le
   * gardent ni ne l'ignorent.
   */
  function refuserLesChampsNonDeclares(donnees, champs) {
    Object.keys(donnees).forEach((champ) => {
      if (!champs.includes(champ)) {
        throw new ErreurTechnique(`champ inconnu : ${champ}`, { motif: 'saisie' });
      }
    });
  }
  const ADRESSE_TAPEE = Object.freeze(['adresse', 'complement_adresse', 'code_postal']);
  /** Le SIRET saisi, sans ses espaces ; une autre valeur qu'un texte est vide. */
  const siretSaisi = (valeur) => (typeof valeur === 'string' ? valeur.replace(/ /gu, '') : '');

  /** Refuse un code déjà pris par un établissement de la société, quel que soit son statut (unicité (societe_id, code)). */
  function verifierLeCodeLibreDansLaSociete(tx, societe, code) {
    if (tx.lire('etablissements', (ligne) => ligne.societe_id === societe.id && ligne.code === code).length > 0) {
      throw O.refus('refus.etablissements.etablissements_societe_id_code_unique');
    }
  }

  /**
   * La forme de la ligne d'adresse et du code postal tapés (ADRESSE_TAPEE), contrôlée avant la lecture du répertoire :
   * un champ absent ou vide n'est pas tapé. Rend les valeurs tapées, contrôlées ; l'obligation de la voie et du code
   * postal d'un établissement en diffusion partielle ne se sait qu'au répertoire : la base la tient à l'écriture
   * (etablissements_adresse_en_diffusion_partielle).
   */
  function adresseTapee(donnees) {
    return {
      adresse: valeurDuChamp('adresse', donnees.adresse),
      complement_adresse: valeurDuChamp('complement_adresse', donnees.complement_adresse),
      code_postal: donnees.code_postal === undefined ? null : valeurDuChamp('code_postal', donnees.code_postal),
    };
  }

  /**
   * Les contrôles de la création qui ne dépendent pas du répertoire Sirene, faits avant sa lecture (par avant, en
   * lecture seule) puis de nouveau dans l'action (societe-et-etablissements.md : « Les contrôles de PILIQI
   * (autorisation, forme du SIRET, SIREN de la société, SIRET déjà pris) passent avant toute lecture du répertoire ») :
   * l'autorisation, les champs saisis, la société active, le nom, le code et le code déjà pris dans la société, la forme
   * du SIRET, son SIREN, le SIRET libre dans la société, la forme de l'adresse tapée et de l'e-mail, les activités et
   * « Je vends moi-même ici » avec le mot de passe. Rend les valeurs contrôlées.
   */
  function controlerLaCreation(tx, auteur, donnees) {
    exigerLaGestionDesEtablissements(tx, auteur, null, true);
    refuserLesChampsNonDeclares(donnees, CHAMPS_DE_LA_CREATION);
    const societe = tx.un('societes', auteur.societe_id);
    verifierLaSocieteActive(societe);
    const nom = O.texteObligatoire(donnees.nom, 150, 'refus.etablissements.nom_obligatoire');
    const code = codeDEtablissement(donnees.code);
    const siret = siretSaisi(donnees.siret);
    if (!Numeros.siretValide(siret)) {
      throw O.refus('refus.etablissements.siret_invalide');
    }
    if (!siret.startsWith(societe.siren)) {
      throw O.refus('refus.etablissements.siret_hors_du_siren');
    }
    verifierLeSiretLibreDansLaSociete(tx, societe, siret);
    verifierLeCodeLibreDansLaSociete(tx, societe, code);
    const tapee = adresseTapee(donnees);
    const email = donnees.email === undefined ? null : valeurDuChamp('email', donnees.email);
    const activites = activitesSaisies(donnees.activites);
    const proprietaireVend = donnees.proprietaire_vend === undefined ? false : O.booleen(donnees.proprietaire_vend, 'proprietaire_vend');
    if (proprietaireVend) {
      exigerLeProprietaire(auteur);
      O.exigerLeMotDePasse(auteur, donnees.mot_de_passe);
    }
    return { societe, nom, code, siret, tapee, email, activites, proprietaireVend };
  }

  /**
   * L'entrée du répertoire Sirene lue pour un SIRET (outils.service) : null, il y est inconnu ; une autre entrée que
   * celle du SIRET est une erreur du code ; fermée, refusée. Rend l'entrée, active.
   */
  function entreeActiveAuRepertoire(repertoire, siret, geste) {
    if (repertoire === null) {
      throw O.refus('refus.etablissements.siret_inconnu_au_repertoire');
    }
    if (repertoire.siret !== siret) {
      throw new ErreurTechnique(`${geste} : l'entrée du répertoire n'est pas celle du SIRET`, { motif: 'services' });
    }
    if (repertoire.etat !== 'actif') {
      throw O.refus('refus.etablissements.siret_ferme_au_repertoire');
    }
    return repertoire;
  }

  /**
   * L'entrée du répertoire Sirene d'un SIRET (Services.insee), lue par avant une fois les contrôles de PILIQI passés.
   * Le répertoire muet (ErreurTechnique de motif service_muet), le geste est refusé avec un message du catalogue, sans
   * rien écrire ; toute autre erreur reste une erreur du code.
   */
  function lireLeRepertoire(siret) {
    try {
      return Services.insee.etablissement(siret);
    } catch (erreur) {
      if (erreur instanceof ErreurTechnique && erreur.detail.motif === 'service_muet') {
        throw O.refus('refus.etablissements.repertoire_muet');
      }
      throw erreur;
    }
  }

  GESTES.declarer('etablissement.creer', {
    espace: ['societe', 'cabinet'],
    autorisation: null,
    jeton: null,
    /* Le répertoire Sirene de l'INSEE (Services.insee, plan 1.11), lu avant la transaction comme PILIQI l'interroge
       avant la sienne, et seulement une fois les contrôles de PILIQI passés (controlerLaCreation, en lecture seule) :
       l'entrée du SIRET saisi, ou null s'il y est inconnu. Elle va à l'action dans outils.service, jamais dans les
       données. Le répertoire muet, la création est refusée (lireLeRepertoire). */
    avant: async (donnees, session, enLectureSeule) => lireLeRepertoire(enLectureSeule((tx, outils) => controlerLaCreation(tx, outils.moi, donnees).siret)),
    /* Le propriétaire, ou un administrateur autorisé à créer les établissements avec l'accès à tous, crée un
       établissement : SIRET à clé valide, du SIREN de la société, ni celui d'un de ses établissements ni réservé à
       l'historique de l'un d'eux, ces contrôles passés avant la lecture du répertoire ; actif au répertoire Sirene
       (inconnu ou fermé, il est refusé), réservé ; adresse, code postal, commune et ville, code d'activité et sa
       nomenclature, diffusion partielle pris au répertoire ; pour un établissement en diffusion partielle, la voie, le
       complément et le code postal tapés, le code postal dans le territoire de la commune du répertoire ; la commune et
       le code postal du même territoire, le territoire lu à la commune du répertoire (à défaut à son code postal) ;
       vérifié au répertoire à l'instant de la création ; activités cochées ; « Je vends moi-même ici » par le
       propriétaire seul, son mot de passe redonné ; mentions, délais et barème par défaut de PILIQI ; période
       d'activité ouverte si la société est validée ; le premier établissement est le principal. En Guyane et à
       Mayotte, la création dit que l'octroi de mer n'est pas calculé. */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const { societe, nom, code, siret, tapee, email, activites, proprietaireVend } = controlerLaCreation(tx, auteur, donnees);
      const repertoire = entreeActiveAuRepertoire(outils.service, siret, 'etablissement.creer');
      if (!repertoire.diffusion_partielle && ADRESSE_TAPEE.some((champ) => donnees[champ] !== undefined)) {
        throw O.refus('refus.etablissements.adresse_du_repertoire');
      }
      const ligne = repertoire.diffusion_partielle ? tapee : repertoire;
      const codePostal = ligne.code_postal === undefined || ligne.code_postal === null ? null : valeurDuChamp('code_postal', ligne.code_postal);
      const territoire = territoireDe(repertoire.code_commune, codePostal);
      const maintenant = tx.maintenant();
      const premier = tx.lire('etablissements', (ligneDeLaSociete) => ligneDeLaSociete.societe_id === societe.id).length === 0;
      const etablissement = tx.inserer('etablissements', {
        societe_id: societe.id,
        nom,
        code,
        siret,
        adresse: valeurDuChamp('adresse', ligne.adresse),
        complement_adresse: valeurDuChamp('complement_adresse', ligne.complement_adresse),
        code_postal: codePostal,
        code_commune: valeurDuChamp('code_commune', repertoire.code_commune),
        ville: valeurDuChamp('ville', repertoire.ville),
        email,
        etablissement_verifie_le: maintenant,
        code_activite: repertoire.code_activite,
        nomenclature_activite: repertoire.nomenclature_activite,
        diffusion_partielle: repertoire.diffusion_partielle,
        territoire,
        ...activites,
        proprietaire_vend: proprietaireVend,
        est_etablissement_principal: premier,
        bareme_prix_vente: BAREME_PAR_DEFAUT,
        delais_relance: [...DELAIS_DE_RELANCE],
        delai_paiement_jours: DELAI_DE_PAIEMENT,
        mention_penalites_retard: MENTION_PENALITES,
        mention_indemnite_recouvrement: MENTION_INDEMNITE,
        mention_escompte: MENTION_ESCOMPTE,
        created_at: maintenant,
        updated_at: maintenant,
      });
      tx.inserer('sirets_etablissements', { societe_id: societe.id, etablissement_id: etablissement.id, siret, reserve_le: maintenant, created_at: maintenant, updated_at: maintenant });
      ouvrirUnePeriode(tx, etablissement, auteur);
      O.auditer(tx, {
        societeId: societe.id, categorie: 'operations', action: 'etablissement_cree', auteur, cibleType: 'etablissements', cibleId: etablissement.id,
        nouvelles: { nom, code, siret, territoire, diffusion_partielle: repertoire.diffusion_partielle, ...activites, proprietaire_vend: proprietaireVend },
      });
      const avertissements = TERRITOIRES_SANS_OCTROI_DE_MER_CALCULE.includes(territoire)
        ? [{ cle_message: 'avertissement.etablissements.octroi_de_mer_non_calcule', parametres: {} }] : [];
      return { type: 'etablissements', id: etablissement.id, nom, avertissements };
    },
    confirmation: (resultat) => ({ cle_message: 'confirmation.etablissement.creer', parametres: { nom: resultat.nom } }),
  });

  /**
   * L'adresse de l'établissement, celle du répertoire Sirene : seules sa voie, son complément et son code postal
   * (ADRESSE_TAPEE) se modifient, et seulement pour un établissement en diffusion partielle ; sa commune et sa ville ne
   * changent qu'avec son SIRET, contrôlé au répertoire.
   */
  const CHAMPS_DE_L_ADRESSE = Object.freeze([...ADRESSE_TAPEE, 'code_commune', 'ville']);
  const CHAMPS_DU_PANNEAU = Object.freeze([
    ...CHAMPS_DE_L_ADRESSE, 'email', 'telephone', 'delai_paiement_jours',
    'mention_penalites_retard', 'mention_indemnite_recouvrement', 'mention_escompte', 'relances_automatiques', 'delais_relance',
    'relancer_aussi_les_particuliers',
  ]);
  const CHAMPS_DE_LA_SOCIETE = Object.freeze([...CHAMPS_DU_PANNEAU, 'nom', 'code']);

  /** La valeur d'un champ modifiable d'un établissement, contrôlée. */
  function valeurDuChamp(champ, valeur) {
    switch (champ) {
      case 'nom':
        return O.texteObligatoire(valeur, 150, 'refus.etablissements.nom_obligatoire');
      case 'code':
        return codeDEtablissement(valeur);
      case 'adresse':
      case 'complement_adresse':
        return O.texteFacultatif(valeur, 255, 'refus.etablissements.adresse_invalide');
      case 'code_postal':
        /* Vide (null, ou un texte fait d'espaces), il n'y a pas de code postal : pour un établissement en diffusion
           partielle, la base le refuse (etablissements_adresse_en_diffusion_partielle), avec son message. */
        if (valeur === null || (typeof valeur === 'string' && valeur.trim() === '')) {
          return null;
        }
        if (typeof valeur !== 'string' || !/^[0-9]{5}$/u.test(valeur.trim())) {
          throw O.refus('refus.etablissements.code_postal_invalide');
        }
        return valeur.trim();
      case 'code_commune': {
        const commune = O.texteFacultatif(valeur, 5, 'refus.etablissements.commune_invalide');
        if (commune === null) {
          return null;
        }
        if (!/^(?:[0-9]{5}|2[AB][0-9]{3})$/u.test(commune.toUpperCase())) {
          throw O.refus('refus.etablissements.commune_invalide');
        }
        return commune.toUpperCase();
      }
      case 'ville':
        return O.texteObligatoire(valeur, 100, 'refus.etablissements.ville_obligatoire');
      case 'email': {
        const adresse = O.texteFacultatif(valeur, 150, 'refus.etablissements.email_invalide');
        if (adresse !== null && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/u.test(adresse)) {
          throw O.refus('refus.etablissements.email_invalide');
        }
        return adresse === null ? null : adresse.toLowerCase();
      }
      case 'telephone': {
        const numero = O.texteFacultatif(valeur, 30, 'refus.etablissements.telephone_invalide');
        if (numero !== null && !/^[0-9+ .()-]{6,30}$/u.test(numero)) {
          throw O.refus('refus.etablissements.telephone_invalide');
        }
        return numero;
      }
      case 'delai_paiement_jours':
        if (!Number.isSafeInteger(valeur) || valeur < 0 || valeur > DELAI_DE_PAIEMENT_MAXIMAL) {
          throw O.refus('refus.etablissements.delai_de_paiement');
        }
        return valeur;
      case 'mention_penalites_retard':
      case 'mention_indemnite_recouvrement':
      case 'mention_escompte':
        return O.texteObligatoire(valeur, 500, 'refus.etablissements.mention_obligatoire');
      case 'relances_automatiques':
      case 'relancer_aussi_les_particuliers':
        return O.booleen(valeur, champ);
      case 'delais_relance':
        if (!Array.isArray(valeur) || valeur.length === 0 || valeur.length > 5
          || valeur.some((jours, rang) => !Number.isSafeInteger(jours) || jours < 1 || jours > 365 || (rang > 0 && jours <= valeur[rang - 1]))) {
          throw O.refus('refus.etablissements.delais_de_relance');
        }
        return [...valeur];
      default:
        throw new ErreurTechnique(`champ inconnu : ${champ}`, { motif: 'saisie' });
    }
  }

  /**
   * La garde de la modification d'un établissement, pour les champs donnés : dans le panneau, qui a « Paramètres de
   * l'établissement », pour ses seuls champs ; dans l'espace de la société, le propriétaire ou un administrateur
   * autorisé dans sa portée, avec l'accès à tous les établissements pour le code ; dans une société active ; dans un
   * établissement ouvert.
   */
  function gardeDeLaModification(tx, auteur, etablissement, espace, champs) {
    if (espace === 'etablissement') {
      if (!D.peut(tx, auteur, D.CASE_DES_PARAMETRES, etablissement.id)) {
        throw new RefusAutorisation({ autorisation: D.CASE_DES_PARAMETRES });
      }
      if (champs.some((champ) => !CHAMPS_DU_PANNEAU.includes(champ))) {
        throw new RefusAutorisation({ autorisation: 'societe.etablissements.gerer' });
      }
    } else {
      exigerLaGestionDesEtablissements(tx, auteur, etablissement.id, champs.includes('code'));
    }
    verifierLaSocieteActive(tx.un('societes', etablissement.societe_id));
    verifierEtablissementOuvert(etablissement, 'refus.etablissements.ferme');
  }

  GESTES.declarer('etablissement.modifier', {
    espace: ESPACES_CONNECTES,
    autorisation: null,
    jeton: null,
    /* Dans le panneau, les paramètres de l'établissement (coordonnées, échéance et mentions des factures, relances), par
       qui a « Paramètres de l'établissement » ; dans l'espace de la société, aussi son nom, par le propriétaire ou un
       administrateur autorisé dans sa portée, et son code, par le propriétaire ou un administrateur autorisé qui a
       l'accès à tous les établissements (le même refus que le code soit pris ou libre). L'adresse, le code postal, la
       commune et la ville sont ceux du répertoire Sirene : seuls la voie, le complément et le code postal d'un
       établissement en diffusion partielle se modifient, le code postal dans le territoire de la commune du répertoire ;
       la commune et la ville ne changent qu'avec le SIRET, contrôlé au répertoire. Rien ne se modifie dans une société
       qui n'est plus active. */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const etablissement = etablissementVise(outils, donnees.etablissement);
      const champs = Object.keys(donnees).filter((cle) => cle !== 'etablissement').sort();
      champs.forEach((champ) => {
        if (!CHAMPS_DE_LA_SOCIETE.includes(champ)) {
          throw new ErreurTechnique(`champ inconnu : ${champ}`, { motif: 'saisie' });
        }
      });
      gardeDeLaModification(tx, auteur, etablissement, session.espace, champs);
      if (champs.some((champ) => CHAMPS_DE_L_ADRESSE.includes(champ))) {
        if (!etablissement.diffusion_partielle) {
          throw O.refus('refus.etablissements.adresse_du_repertoire');
        }
        if (champs.some((champ) => !ADRESSE_TAPEE.includes(champ) && CHAMPS_DE_L_ADRESSE.includes(champ))) {
          throw O.refus('refus.etablissements.commune_du_repertoire');
        }
      }
      const valeurs = {};
      champs.forEach((champ) => {
        valeurs[champ] = valeurDuChamp(champ, donnees[champ]);
      });
      if (valeurs.code_postal !== undefined && territoireDe(etablissement.code_commune, valeurs.code_postal) !== etablissement.territoire) {
        throw O.refus('refus.etablissements.commune_et_code_postal');
      }
      const changes = Object.keys(valeurs).filter((champ) => !DECLENCHEURS.memeValeur(valeurs[champ], etablissement[champ]));
      if (changes.length > 0) {
        tx.modifier('etablissements', etablissement.id, { ...Object.fromEntries(changes.map((champ) => [champ, valeurs[champ]])), updated_at: tx.maintenant() });
        O.auditer(tx, {
          societeId: etablissement.societe_id, etablissementId: etablissement.id, categorie: 'operations',
          action: session.espace === 'etablissement' ? 'parametres_de_l_etablissement_modifies' : 'etablissement_modifie', auteur,
          cibleType: 'etablissements', cibleId: etablissement.id,
          anciennes: Object.fromEntries(changes.map((champ) => [champ, etablissement[champ]])),
          nouvelles: Object.fromEntries(changes.map((champ) => [champ, valeurs[champ]])),
        });
      }
      return { type: 'etablissements', id: etablissement.id, champs_changes: changes };
    },
    confirmation: () => ({ cle_message: 'confirmation.etablissement.modifier', parametres: {} }),
  });

  /**
   * La garde des activités d'un établissement : le propriétaire, ou un administrateur autorisé à gérer les
   * établissements avec l'accès à tous ; dans une société active ; dans un établissement ouvert.
   */
  function gardeDesActivites(tx, auteur, etablissement) {
    exigerLaGestionDesEtablissements(tx, auteur, etablissement.id, true);
    verifierLaSocieteActive(tx.un('societes', etablissement.societe_id));
    verifierEtablissementOuvert(etablissement, 'refus.etablissements.ferme');
  }

  GESTES.declarer('etablissement.activites', {
    espace: ['societe', 'cabinet'],
    autorisation: null,
    jeton: null,
    /* Le propriétaire, ou un administrateur autorisé à créer les établissements avec l'accès à tous, coche les
       activités, dans une société active ; un responsable jamais. Une activité décochée emporte les cases qui n'ont plus de sens (famille
       articles sans « Revente d'articles », livre de police sans « Objets d'occasion »), sur les affectations de cet
       établissement et, quand plus aucun établissement de la société ne la coche, sur celles de tous les
       établissements. */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const etablissement = etablissementVise(outils, donnees.etablissement);
      gardeDesActivites(tx, auteur, etablissement);
      const voulues = activitesSaisies(donnees.activites);
      const articles = new Set(tx.lire('referentiel_autorisations_etablissement', { famille: D.FAMILLE_ARTICLES }).map((ligne) => ligne.cle));
      const sansObjet = [];
      if (etablissement.revente_articles && !voulues.revente_articles) {
        sansObjet.push({ activite: 'revente_articles', retenue: (cle) => articles.has(cle) });
      }
      if (etablissement.objets_occasion && !voulues.objets_occasion) {
        sansObjet.push({ activite: 'objets_occasion', retenue: (cle) => cle === D.CASE_DU_LIVRE_DE_POLICE });
      }
      const retirees = [];
      sansObjet.forEach(({ activite, retenue }) => {
        const unAutreLaCoche = tx.lire('etablissements', (ligne) => ligne.societe_id === etablissement.societe_id && ligne.id !== etablissement.id && ligne[activite] === true).length > 0;
        tx.lire('affectations', (ligne) => ligne.societe_id === etablissement.societe_id
          && (ligne.etablissement_id === etablissement.id || (ligne.etablissement_id === null && !unAutreLaCoche)))
          .forEach((affectation) => {
            supprimerLesCases(tx, affectation.id, retenue).forEach((cle) => retirees.push({ user_id: affectation.user_id, autorisation: cle }));
          });
      });
      const changees = ACTIVITES.filter((activite) => etablissement[activite] !== voulues[activite]);
      if (changees.length > 0) {
        tx.modifier('etablissements', etablissement.id, { ...voulues, updated_at: tx.maintenant() });
        O.auditer(tx, {
          societeId: etablissement.societe_id, etablissementId: etablissement.id, categorie: 'operations', action: 'activites_modifiees', auteur,
          cibleType: 'etablissements', cibleId: etablissement.id,
          anciennes: Object.fromEntries(changees.map((activite) => [activite, etablissement[activite]])),
          nouvelles: { ...Object.fromEntries(changees.map((activite) => [activite, voulues[activite]])), autorisations_retirees: retirees.length },
        });
      }
      return { type: 'etablissements', id: etablissement.id, autorisations_retirees: retirees.length };
    },
    confirmation: () => ({ cle_message: 'confirmation.etablissement.activites', parametres: {} }),
  });

  /** « Je vends moi-même ici » se coche dans une société active et un établissement ouvert, se décoche dans une société active. */
  function verifierLeLieuDeLaVente(tx, etablissement, coche) {
    verifierLaSocieteActive(tx.un('societes', etablissement.societe_id));
    if (coche) {
      verifierEtablissementOuvert(etablissement, 'refus.etablissements.ferme');
    }
  }

  GESTES.declarer('etablissement.proprietaire_vend', {
    espace: ESPACES_CONNECTES,
    autorisation: null,
    jeton: null,
    /* « Je vends moi-même ici » : le propriétaire seul la coche ou la décoche, en redonnant son mot de passe, dans une
       société active ; elle ne se coche pas dans un établissement fermé. (La décocher quand sa caisse y est fermée arrive avec la caisse, au
       module 6.) */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const etablissement = etablissementVise(outils, donnees.etablissement);
      exigerLeProprietaire(auteur);
      const coche = O.booleen(donnees.coche, 'coche');
      O.exigerLeMotDePasse(auteur, donnees.mot_de_passe);
      verifierLeLieuDeLaVente(tx, etablissement, coche);
      if (etablissement.proprietaire_vend !== coche) {
        tx.modifier('etablissements', etablissement.id, { proprietaire_vend: coche, updated_at: tx.maintenant() });
        O.auditer(tx, {
          societeId: etablissement.societe_id, etablissementId: etablissement.id, categorie: 'operations',
          action: coche ? 'proprietaire_vend_coche' : 'proprietaire_vend_decoche', auteur, cibleType: 'etablissements', cibleId: etablissement.id,
          anciennes: { proprietaire_vend: etablissement.proprietaire_vend }, nouvelles: { proprietaire_vend: coche },
        });
      }
      return { type: 'etablissements', id: etablissement.id, coche };
    },
    confirmation: (resultat) => ({ cle_message: resultat.coche ? 'confirmation.etablissement.proprietaire_vend.coche' : 'confirmation.etablissement.proprietaire_vend.decoche', parametres: {} }),
  });

  /** Un établissement se ferme quand il est ouvert. */
  function verifierQuIlSeFerme(etablissement) {
    if (etablissement.statut !== 'actif') {
      throw O.refus('refus.etablissements.deja_ferme');
    }
  }

  GESTES.declarer('etablissement.fermer', {
    espace: ['societe', 'cabinet'],
    autorisation: null,
    jeton: null,
    /* La société ferme elle-même un établissement, temporairement ou pour cessation (propriétaire ou administrateur
       autorisé, mot de passe redemandé) : sa période d'activité ouverte se ferme. */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const etablissement = etablissementVise(outils, donnees.etablissement);
      exigerLaGestionDesEtablissements(tx, auteur, etablissement.id, false);
      refuserLesChampsNonDeclares(donnees, CHAMPS_DE_LA_FERMETURE);
      if (!['temporaire', 'cessation'].includes(donnees.motif)) {
        throw new ErreurTechnique('etablissement.fermer : motif inconnu', { motif: 'saisie' });
      }
      O.exigerLeMotDePasse(auteur, donnees.mot_de_passe);
      verifierQuIlSeFerme(etablissement);
      const maintenant = tx.maintenant();
      tx.modifier('etablissements', etablissement.id, { statut: 'ferme', motif_fermeture: donnees.motif, updated_at: maintenant });
      tx.lire('periodes_activite', (ligne) => ligne.etablissement_id === etablissement.id && ligne.fin === null).forEach((periode) => {
        tx.modifier('periodes_activite', periode.id, { fin: maintenant, motif_fin: donnees.motif, fermee_par: auteur.id, fermee_par_nom: auteur.name, updated_at: maintenant });
      });
      O.auditer(tx, {
        societeId: etablissement.societe_id, etablissementId: etablissement.id, categorie: 'operations', action: 'etablissement_ferme', auteur,
        cibleType: 'etablissements', cibleId: etablissement.id, anciennes: { statut: 'actif' }, nouvelles: { statut: 'ferme', motif_fermeture: donnees.motif },
      });
      return { type: 'etablissements', id: etablissement.id, nom: etablissement.nom };
    },
    confirmation: (resultat) => ({ cle_message: 'confirmation.etablissement.fermer', parametres: { nom: resultat.nom } }),
  });

  /**
   * Un établissement se rouvre dans une société active, quand il est fermé temporairement ou pour cessation, jamais
   * cédé ni fermé par la fin de la société.
   */
  function verifierQuIlSeRouvre(tx, etablissement) {
    verifierLaSocieteActive(tx.un('societes', etablissement.societe_id));
    if (etablissement.statut !== 'ferme') {
      throw O.refus('refus.etablissements.pas_ferme');
    }
    if (!['temporaire', 'cessation'].includes(etablissement.motif_fermeture)) {
      throw O.refus('refus.etablissements.ne_se_rouvre_pas');
    }
  }

  /**
   * Les contrôles de la réouverture qui ne dépendent pas du répertoire Sirene, faits avant sa lecture (par avant, en
   * lecture seule) puis de nouveau dans l'action : l'établissement visé, l'autorisation, les champs saisis, le mot de
   * passe redonné, la société active, l'établissement fermé temporairement ou pour cessation. Rend l'établissement.
   */
  function controlerLaReouverture(tx, outils, donnees) {
    const etablissement = etablissementVise(outils, donnees.etablissement);
    exigerLaGestionDesEtablissements(tx, outils.moi, etablissement.id, false);
    refuserLesChampsNonDeclares(donnees, CHAMPS_DE_LA_REOUVERTURE);
    O.exigerLeMotDePasse(outils.moi, donnees.mot_de_passe);
    verifierQuIlSeRouvre(tx, etablissement);
    return etablissement;
  }

  GESTES.declarer('etablissement.rouvrir', {
    espace: ['societe', 'cabinet'],
    autorisation: null,
    jeton: null,
    /* Le répertoire Sirene, relu au SIRET de l'établissement avant la transaction, une fois les contrôles de PILIQI
       passés (controlerLaReouverture, en lecture seule) : son entrée, ou null s'il y est inconnu, dans outils.service.
       Le répertoire muet, la réouverture est refusée (lireLeRepertoire). */
    avant: async (donnees, session, enLectureSeule) => lireLeRepertoire(enLectureSeule((tx, outils) => controlerLaReouverture(tx, outils, donnees).siret)),
    /* La société rouvre elle-même un établissement fermé temporairement ou pour cessation, jamais un établissement
       cédé ni fermé par la fin de la société, après le contrôle de son établissement au répertoire Sirene (fermé ou
       inconnu au répertoire, la réouverture est refusée ; etablissement_verifie_le garde l'instant de la lecture) ; il
       n'a de période d'activité que si la société est validée ; une réouverture ne lève jamais une suspension décidée
       par l'éditeur. */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const etablissement = controlerLaReouverture(tx, outils, donnees);
      entreeActiveAuRepertoire(outils.service, etablissement.siret, 'etablissement.rouvrir');
      const maintenant = tx.maintenant();
      tx.modifier('etablissements', etablissement.id, { statut: 'actif', motif_fermeture: null, etablissement_verifie_le: maintenant, updated_at: maintenant });
      ouvrirUnePeriode(tx, etablissement, auteur);
      O.auditer(tx, {
        societeId: etablissement.societe_id, etablissementId: etablissement.id, categorie: 'operations', action: 'etablissement_rouvert', auteur,
        cibleType: 'etablissements', cibleId: etablissement.id, anciennes: { statut: 'ferme', motif_fermeture: etablissement.motif_fermeture }, nouvelles: { statut: 'actif' },
      });
      return { type: 'etablissements', id: etablissement.id, nom: etablissement.nom };
    },
    confirmation: (resultat) => ({ cle_message: 'confirmation.etablissement.rouvrir', parametres: { nom: resultat.nom } }),
  });

  /**
   * Les champs que « Céder l'établissement » envoie : l'établissement, son nom retapé et le mot de passe redonné ; ceux
   * que « Changer de SIRET » envoie : l'établissement et le mot de passe redonné (le NIC se contrôle à l'écran, au
   * répertoire Sirene de la société, jusqu'au geste du changement de SIRET). Toute autre saisie est refusée en erreur
   * de structure.
   */
  const CHAMPS_DE_LA_CESSION = Object.freeze(['etablissement', 'nom', 'mot_de_passe']);
  const CHAMPS_DU_CHANGEMENT_DE_SIRET = Object.freeze(['etablissement', 'mot_de_passe']);

  /**
   * La garde de la cession (societe-et-etablissements.md) : seul le propriétaire cède un établissement, une fois sa
   * société validée (avant, il le ferme pour cessation), qu'il soit ouvert ou déjà fermé, jamais un établissement déjà
   * cédé.
   */
  function gardeDeLaCession(tx, auteur, etablissement) {
    exigerLeProprietaire(auteur);
    if (tx.un('societes', etablissement.societe_id).validee_le === null) {
      throw O.refus('refus.etablissements.cession_avant_validation');
    }
    if (etablissement.motif_fermeture === 'cession') {
      throw O.refus('refus.etablissements.deja_cede');
    }
  }

  /**
   * La garde du changement de SIRET (comptes-et-equipe.md, societe-et-etablissements.md) : seul un administrateur qui a
   * l'accès à tous les établissements, ainsi autorisé, ou le propriétaire, change le SIRET d'un établissement ouvert,
   * dans une société active.
   */
  function gardeDuChangementDeSiret(tx, auteur, etablissement) {
    exigerLaGestionDesEtablissements(tx, auteur, etablissement.id, true);
    verifierLaSocieteActive(tx.un('societes', etablissement.societe_id));
    verifierEtablissementOuvert(etablissement, 'refus.etablissements.ferme');
  }

  GESTES.declarer('cession.verifier', {
    espace: ['societe', 'cabinet'],
    autorisation: null,
    jeton: null,
    /* « Céder l'établissement », en attendant le geste de la cession de son module : le serveur vérifie sa garde
       (gardeDeLaCession), le nom de l'établissement retapé, puis le mot de passe redonné du propriétaire
       (exigerLeMotDePasse, comme les autres gestes du module 1 qui le redemandent) ; il n'écrit rien. Le nom retapé
       se compare au nom de l'établissement tel qu'il est écrit, majuscules et accents compris, seuls les espaces de
       tête et de fin étant ôtés, comme l'écran les ôte avant l'envoi (fval) : une requête forgée avec des espaces
       autour du bon nom passe, un nom en minuscules ou à l'espace intérieur doublé est refusé
       (societe-et-etablissements.md). La cession acceptée reste gardée dans la page (transition.etabst) jusqu'à ce
       geste (cahier/6, « Démonstration seule »). */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const etablissement = etablissementVise(outils, donnees.etablissement);
      gardeDeLaCession(tx, auteur, etablissement);
      refuserLesChampsNonDeclares(donnees, CHAMPS_DE_LA_CESSION);
      if (typeof donnees.nom !== 'string' || donnees.nom.trim() !== etablissement.nom) {
        throw O.refus('refus.etablissements.nom_retape');
      }
      O.exigerLeMotDePasse(auteur, donnees.mot_de_passe);
      return { type: 'etablissements', id: etablissement.id };
    },
  });

  GESTES.declarer('changement_de_siret.verifier', {
    espace: ['societe', 'cabinet'],
    autorisation: null,
    jeton: null,
    /* « Changer de SIRET », en attendant le geste du changement de SIRET de son module : le serveur vérifie sa garde
       (gardeDuChangementDeSiret), puis le mot de passe redonné (exigerLeMotDePasse) ; il n'écrit rien. Le NIC saisi se
       contrôle à l'écran, au répertoire Sirene de la société (cahier/6, « Démonstration seule »). */
    action(tx, donnees, session, outils) {
      const auteur = outils.moi;
      const etablissement = etablissementVise(outils, donnees.etablissement);
      gardeDuChangementDeSiret(tx, auteur, etablissement);
      refuserLesChampsNonDeclares(donnees, CHAMPS_DU_CHANGEMENT_DE_SIRET);
      O.exigerLeMotDePasse(auteur, donnees.mot_de_passe);
      return { type: 'etablissements', id: etablissement.id };
    },
  });

  /* ---------- Les gardes, lues aussi par les écrans ---------- */

  /**
   * Vrai quand la garde laisse passer : elle ne lève rien et ne rend pas false. Un refus (métier, d'autorisation,
   * introuvable) dit non ; une erreur technique lève, comme dans le geste.
   */
  function passe(garde) {
    try {
      return garde() !== false;
    } catch (erreur) {
      if (erreur instanceof RefusMetier || erreur instanceof RefusAutorisation || erreur instanceof Introuvable) {
        return false;
      }
      throw erreur;
    }
  }

  /** La garde d'un geste qui ne porte que sur l'établissement visé par la création d'un compte de ce rôle. */
  const creationDUnCompte = (role) => (tx, outils, etablissement) => {
    const { etablissement: lieu } = gardeDeLaCreationDUnCompte(tx, outils, role, etablissement.uuid, undefined);
    verifierLeLieuDuCompte(tx, outils.moi, lieu);
  };

  /*
   * Les gestes que les écrans du module 1 proposent, chacun avec sa garde (plan, 1.8 : aucun écran ne déduit un droit du
   * nom d'un rôle) : la même fonction que le geste appelle avant tout le reste de son action ou de sa cible, que
   * Autorisations.gestesSur, gestesSurLEtablissement et gestesDeLaSociete appellent, sans rien écrire, pour décider ce
   * que l'écran montre. Ce qui ne dépend que de la saisie (mot de passe, motif, nom, cases voulues) reste dans le geste.
   * Une garde rend false quand le geste n'a pas d'objet pour cette cible sur ces écrans.
   *
   * Sur un compte (outils, cible, etablissement : l'uuid de l'établissement de sa grille, ou rien) :
   * - compte.afficher_identifiant : la demande d'un administrateur de voir l'identifiant d'un compte de membre de sa
   *   portée, que sa fiche ne lui montre pas ;
   * - compte.modifier : le passage de vendeur à observateur et inversement, le seul changement de rôle que ces écrans
   *   proposent (« Rôle et autorisations ») ;
   * - autorisations.cocher : au moins une case que l'auteur peut changer (casesModifiables).
   * Sur un établissement (outils, etablissement, session) : la création d'un compte de chaque rôle dans son équipe, sa
   * fermeture, sa réouverture, sa cession (cession.verifier) et le changement de son SIRET
   * (changement_de_siret.verifier), « Je vends moi-même ici » (la cocher quand elle ne l'est pas, sinon la décocher), ses
   * activités, sa modification (etablissement.modifier : nom, e-mail, téléphone ;
   * etablissement.modifier.code : son code, qui demande l'accès à tous les établissements ;
   * etablissement.modifier.adresse : la voie, le complément et le code postal d'un établissement en diffusion
   * partielle, false pour un autre).
   * Dans la société (outils, session) : la création d'un établissement et celle d'un administrateur.
   */
  __base.definir('gardes', Object.freeze({
    passe,
    casesModifiables,
    compte: Object.freeze({
      'compte.nommer_responsable': Object.freeze({ geste: 'compte.nommer_responsable', garde: (tx, outils, cible) => gardeDeLaNomination(tx, outils, cible) }),
      'compte.redonner_acces': Object.freeze({ geste: 'compte.redonner_acces', garde: (tx, outils, cible) => gardeDeLAcces(tx, outils, cible) }),
      'compte.afficher_identifiant': Object.freeze({ geste: 'compte.afficher_identifiant', garde: (tx, outils, cible) => gardeDeLIdentifiant(tx, outils, cible) }),
      ...Object.fromEntries(Object.entries(TRANSITIONS).map(([nom, transition]) => [nom, Object.freeze({ geste: nom, garde: (tx, outils, cible) => gardeDuStatut(tx, outils, cible, transition) })])),
      'compte.modifier': Object.freeze({
        geste: 'compte.modifier',
        garde: (tx, outils, cible) => {
          const etat = etatDu(tx, cible);
          if (cible.role_societe !== 'membre' || (etat.role !== 'vendeur' && etat.role !== 'observateur')) {
            return false;
          }
          gardeDuRole(tx, outils, cible, etat.role === 'vendeur' ? 'observateur' : 'vendeur');
          return true;
        },
      }),
      'autorisations.cocher': Object.freeze({ geste: 'autorisations.cocher', garde: (tx, outils, cible, etablissement) => casesModifiables(tx, outils, cible, etablissement).length > 0 }),
    }),
    nomination: Object.freeze({
      'compte.annuler_nomination': Object.freeze({ geste: 'compte.annuler_nomination', garde: (tx, outils, cible) => { gardeDeLAnnulation(tx, outils, cible); } }),
      'compte.garder_nomination': Object.freeze({ geste: 'compte.garder_nomination', garde: (tx, outils, cible) => { gardeDuMaintien(tx, outils, cible); } }),
    }),
    etablissement: Object.freeze({
      'compte.creer.vendeur': Object.freeze({ geste: 'compte.creer', garde: creationDUnCompte('vendeur') }),
      'compte.creer.observateur': Object.freeze({ geste: 'compte.creer', garde: creationDUnCompte('observateur') }),
      'compte.creer.responsable': Object.freeze({ geste: 'compte.creer', garde: creationDUnCompte('responsable') }),
      'etablissement.fermer': Object.freeze({
        geste: 'etablissement.fermer',
        garde: (tx, outils, etablissement) => {
          exigerLaGestionDesEtablissements(tx, outils.moi, etablissement.id, false);
          verifierQuIlSeFerme(etablissement);
        },
      }),
      'etablissement.rouvrir': Object.freeze({
        geste: 'etablissement.rouvrir',
        garde: (tx, outils, etablissement) => {
          exigerLaGestionDesEtablissements(tx, outils.moi, etablissement.id, false);
          verifierQuIlSeRouvre(tx, etablissement);
        },
      }),
      'cession.verifier': Object.freeze({ geste: 'cession.verifier', garde: (tx, outils, etablissement) => { gardeDeLaCession(tx, outils.moi, etablissement); } }),
      'changement_de_siret.verifier': Object.freeze({ geste: 'changement_de_siret.verifier', garde: (tx, outils, etablissement) => { gardeDuChangementDeSiret(tx, outils.moi, etablissement); } }),
      'etablissement.proprietaire_vend': Object.freeze({
        geste: 'etablissement.proprietaire_vend',
        garde: (tx, outils, etablissement) => {
          exigerLeProprietaire(outils.moi);
          verifierLeLieuDeLaVente(tx, etablissement, etablissement.proprietaire_vend !== true);
        },
      }),
      'etablissement.activites': Object.freeze({ geste: 'etablissement.activites', garde: (tx, outils, etablissement) => gardeDesActivites(tx, outils.moi, etablissement) }),
      'etablissement.modifier': Object.freeze({ geste: 'etablissement.modifier', garde: (tx, outils, etablissement, session) => gardeDeLaModification(tx, outils.moi, etablissement, session.espace, ['nom']) }),
      'etablissement.modifier.code': Object.freeze({ geste: 'etablissement.modifier', garde: (tx, outils, etablissement, session) => gardeDeLaModification(tx, outils.moi, etablissement, session.espace, ['code']) }),
      'etablissement.modifier.adresse': Object.freeze({
        geste: 'etablissement.modifier',
        garde: (tx, outils, etablissement, session) => {
          gardeDeLaModification(tx, outils.moi, etablissement, session.espace, ADRESSE_TAPEE);
          return etablissement.diffusion_partielle === true;
        },
      }),
    }),
    societe: Object.freeze({
      'etablissement.creer': Object.freeze({
        geste: 'etablissement.creer',
        garde: (tx, outils) => {
          exigerLaGestionDesEtablissements(tx, outils.moi, null, true);
          verifierLaSocieteActive(tx.un('societes', outils.moi.societe_id));
        },
      }),
      'administrateur.creer': Object.freeze({ geste: 'administrateur.creer', garde: (tx, outils) => gardeDeLaCreationDUnAdministrateur(tx, outils.moi) }),
    }),
  }));

  /* ---------- Notifications ---------- */

  GESTES.declarer('notification.lue', {
    espace: ESPACES_CONNECTES,
    autorisation: null,
    jeton: null,
    /* Une notification se marque lue par son seul destinataire. */
    action(tx, donnees, session, outils) {
      const notification = outils.lire.un('notifications', O.uuid(donnees.notification));
      if (notification === null) {
        throw new Introuvable();
      }
      if (notification.read_at === null) {
        const maintenant = tx.maintenant();
        tx.modifier('notifications', notification.id, { read_at: maintenant, updated_at: maintenant });
      }
      return { type: 'notifications', id: notification.id };
    },
  });
})();
