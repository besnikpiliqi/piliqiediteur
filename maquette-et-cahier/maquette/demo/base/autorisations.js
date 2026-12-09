/* Ce que le compte connecté peut faire (plan, 1.8). Rien ne se déduit du nom d'un rôle d'écran : tout se lit dans les
   tables, users.role_societe, affectations, autorisations_affectations (cases d'un compte dans un établissement),
   autorisations_societe (cases d'un administrateur), etablissements.proprietaire_vend et les activités cochées, et les
   deux référentiels.

   Dans un établissement (comptes-et-equipe.md) :
   - le propriétaire a toutes les autorisations, sans case, sauf celles de vente (créer et émettre une facture ou un
     ticket, enregistrer un encaissement, vendre sans stock), qu'il n'a que là où « Je vends moi-même ici » est
     cochée ;
   - un responsable a toutes les autorisations de son établissement, sauf le téléchargement des documents par période,
     les graphiques du tableau de bord et l'ajout des charges, qu'il n'a que si le propriétaire les lui a cochées ;
   - un administrateur, un vendeur, un observateur ou un membre du cabinet a les cases de son affectation qui vaut pour
     cet établissement ;
   - l'expert-comptable de la société n'ouvre aucun établissement ;
   - une autorisation de la famille articles ne vaut que dans un établissement qui coche « Revente d'articles », et
     livre_police.inscrire que dans un établissement qui coche « Objets d'occasion ».
   Dans la société : le propriétaire a toutes les autorisations de société ; un administrateur, ses cases.

   Un refus nomme l'autorisation qui manque (ecrans.md) : une clé d'un référentiel, ou l'une des autorisations qui ne
   sont pas des cases (AUTORISATIONS_HORS_DES_CASES), dont le libellé est au catalogue (autorisation.<clé>). */
__base.definir('droits', (() => {
  'use strict';

  const CASES_DE_VENTE = Object.freeze(['facture.create', 'facture.emettre', 'paiement.creer', 'stock.vendre_sans_stock']);
  const CASES_DU_PROPRIETAIRE = Object.freeze(['documents.telecharger', 'tableau_de_bord.graphiques', 'charges.ajouter']);
  const CASES_JAMAIS_AU_VENDEUR = Object.freeze(['tableau_de_bord.graphiques', 'charges.ajouter']);
  const CASE_DES_NOTES_DE_FRAIS = 'charges.notes_de_frais';
  const CASE_DU_LIVRE_DE_POLICE = 'livre_police.inscrire';
  const CASE_DES_ARTICLES_FABRIQUES = 'articles_fabriques.gerer';
  const CASE_DES_PARAMETRES = 'parametres.gerer';
  const FAMILLE_ARTICLES = 'articles';
  const AUTORISATIONS_HORS_DES_CASES = Object.freeze([
    'proprietaire', 'equipe.vendeurs_observateurs', 'acces_a_tous_les_etablissements',
  ]);

  function referentielEtablissement(lecteur) {
    return lecteur.lire('referentiel_autorisations_etablissement');
  }

  function referentielSociete(lecteur) {
    return lecteur.lire('referentiel_autorisations_societe');
  }

  /** Vrai quand la case vaut dans cet établissement, d'après ses activités. */
  function caseValableDans(ligneDuReferentiel, etablissement) {
    if (ligneDuReferentiel.famille === FAMILLE_ARTICLES && etablissement.revente_articles !== true) {
      return false;
    }
    return ligneDuReferentiel.cle !== CASE_DU_LIVRE_DE_POLICE || etablissement.objets_occasion === true;
  }

  /** Les cases du référentiel qui valent dans cet établissement. */
  function casesValables(lecteur, etablissement) {
    return referentielEtablissement(lecteur).filter((ligne) => caseValableDans(ligne, etablissement)).map((ligne) => ligne.cle);
  }

  /** Les cases d'une affectation, telles qu'elles sont cochées. */
  function casesDe(lecteur, affectationId) {
    return lecteur.lire('autorisations_affectations', (ligne) => ligne.affectation_id === affectationId).map((ligne) => ligne.autorisation).sort();
  }

  /** Les autorisations du compte dans l'établissement, triées ; aucune quand il ne l'ouvre pas. */
  function dans(lecteur, compte, etablissementId) {
    const role = __base.comptes.roleDans(lecteur, compte, etablissementId);
    if (role === null) {
      return [];
    }
    const etablissement = lecteur.un('etablissements', etablissementId);
    const valables = casesValables(lecteur, etablissement);
    if (role === 'proprietaire') {
      return valables.filter((cle) => etablissement.proprietaire_vend === true || !CASES_DE_VENTE.includes(cle)).sort();
    }
    const affectation = __base.comptes.affectationDans(lecteur, compte, etablissementId);
    const cochees = affectation === null ? [] : casesDe(lecteur, affectation.id);
    if (role === 'responsable') {
      return valables.filter((cle) => !CASES_DU_PROPRIETAIRE.includes(cle) || cochees.includes(cle)).sort();
    }
    return cochees.filter((cle) => valables.includes(cle)).sort();
  }

  /** Les autorisations de société du compte, triées : toutes au propriétaire, les cases d'un administrateur. */
  function deLaSociete(lecteur, compte) {
    const societe = lecteur.un('societes', compte.societe_id);
    if (societe === null || societe.type_activite !== 'entreprise') {
      return [];
    }
    if (compte.role_societe === 'proprietaire') {
      return referentielSociete(lecteur).map((ligne) => ligne.cle).sort();
    }
    if (compte.role_societe === 'administrateur') {
      return lecteur.lire('autorisations_societe', (ligne) => ligne.user_id === compte.id && ligne.societe_id === compte.societe_id)
        .map((ligne) => ligne.autorisation).sort();
    }
    return [];
  }

  /** Vrai quand la clé est une autorisation de société. */
  function estDeSociete(lecteur, cle) {
    return lecteur.un('referentiel_autorisations_societe', cle) !== null;
  }

  /**
   * Vrai quand le compte a l'autorisation `cle` : une autorisation de société (dans un établissement de sa portée
   * quand la cible en nomme un), ou une autorisation d'établissement dans l'établissement visé.
   */
  function peut(lecteur, compte, cle, etablissementId) {
    if (estDeSociete(lecteur, cle)) {
      if (!deLaSociete(lecteur, compte).includes(cle)) {
        return false;
      }
      return etablissementId === null || __base.comptes.porteeAdministration(lecteur, compte).includes(etablissementId);
    }
    if (etablissementId === null) {
      return false;
    }
    return dans(lecteur, compte, etablissementId).includes(cle);
  }

  /** Le libellé d'une autorisation, pour le message du refus : celui du référentiel, ou celui du catalogue. */
  function libelle(lecteur, cle) {
    const etablissement = lecteur.un('referentiel_autorisations_etablissement', cle);
    if (etablissement !== null) {
      return etablissement.libelle;
    }
    const societe = lecteur.un('referentiel_autorisations_societe', cle);
    if (societe !== null) {
      return societe.libelle;
    }
    if (AUTORISATIONS_HORS_DES_CASES.includes(cle)) {
      return Messages.texte(`autorisation.${cle}`);
    }
    throw new ErreurTechnique(`autorisation inconnue : ${cle}`, { motif: 'autorisation' });
  }

  /** Les cases que le modèle d'un rôle précoche dans un établissement (vendeur, observateur, administrateur). */
  function modele(lecteur, role, etablissement) {
    const lignes = referentielEtablissement(lecteur).filter((ligne) => caseValableDans(ligne, etablissement));
    switch (role) {
      case 'vendeur':
        return lignes.filter((ligne) => ligne.modele_vendeur === true).map((ligne) => ligne.cle).sort();
      case 'observateur':
        return lignes.filter((ligne) => ligne.modele_observateur === true).map((ligne) => ligne.cle).sort();
      case 'administrateur':
        return lignes.map((ligne) => ligne.cle).filter((cle) => cle !== CASE_DES_PARAMETRES && !CASES_DE_VENTE.includes(cle)
          && !CASES_DU_PROPRIETAIRE.includes(cle) && cle !== CASE_DU_LIVRE_DE_POLICE && cle !== CASE_DES_ARTICLES_FABRIQUES).sort();
      default:
        return [];
    }
  }

  return Object.freeze({
    CASES_DE_VENTE, CASES_DU_PROPRIETAIRE, CASES_JAMAIS_AU_VENDEUR, CASE_DES_NOTES_DE_FRAIS, CASE_DU_LIVRE_DE_POLICE,
    CASE_DES_ARTICLES_FABRIQUES, CASE_DES_PARAMETRES, FAMILLE_ARTICLES, AUTORISATIONS_HORS_DES_CASES,
    caseValableDans, casesValables, casesDe, dans, deLaSociete, estDeSociete, peut, libelle, modele,
  });
})());

/*
 * Le lecteur que reçoivent les gardes appelées pour les écrans (Autorisations) : les lectures du moteur (lire, un,
 * lignes), sur les lignes validées ; chaque écriture, du moteur (transaction, preparer, charger, appliquer,
 * fixerCompteurs) comme d'une transaction (inserer, modifier, supprimer, vider, verrouiller, numeroSuivant, tirer, uuid),
 * lève une ErreurTechnique (motif lecture_seule) avant d'agir : une garde ne fait que lire, et afficher un écran ne
 * change jamais la base.
 */
__base.definir('lecteurSansEcriture', (() => {
  'use strict';

  const ECRITURES = Object.freeze([
    'transaction', 'preparer', 'charger', 'appliquer', 'fixerCompteurs',
    'inserer', 'modifier', 'supprimer', 'vider', 'verrouiller', 'numeroSuivant', 'tirer', 'uuid',
  ]);

  function refuser(nom) {
    return () => {
      throw new ErreurTechnique(`${nom} : une garde appelée pour un écran ne fait que lire la base`, { motif: 'lecture_seule' });
    };
  }

  return function lecteurSansEcriture(moteur) {
    return Object.freeze({
      lire: (table, filtre) => moteur.lire(table, filtre),
      un: (table, cle) => moteur.un(table, cle),
      lignes: (table) => moteur.lignes(table),
      ...Object.fromEntries(ECRITURES.map((nom) => [nom, refuser(nom)])),
    });
  };
})());

const Autorisations = (() => {
  'use strict';

  /**
   * Le compte de la session et l'établissement visé : celui de la cible { etablissement: uuid }, cherché dans la portée
   * de la session (un établissement hors de la portée, ou absent, ne donne rien : -1), sinon celui de la session.
   */
  function situation(cible) {
    const session = __base.session.courante();
    if (session.user_id === null) {
      return null;
    }
    const lecteur = __base.lecteurSansEcriture(__base.moteur());
    const compte = lecteur.un('users', session.user_id);
    let etablissementId = session.etablissement_id;
    if (cible !== undefined && cible !== null) {
      if (typeof cible !== 'object' || Array.isArray(cible)) {
        throw new ErreurTechnique('Autorisations : la cible est un objet { etablissement }', { motif: 'autorisation' });
      }
      if (Object.prototype.hasOwnProperty.call(cible, 'etablissement')) {
        const visible = typeof cible.etablissement === 'string'
          ? __base.lectures.creer(() => ({ lecteur, portee: __base.session.portee() })).parUuid('etablissements', cible.etablissement)
          : null;
        etablissementId = visible === null ? -1 : visible.id;
      }
    }
    return { lecteur, compte, etablissementId };
  }

  /** Vrai quand le compte de la session a l'autorisation `cle` (clé d'un référentiel) pour la cible. */
  function peut(cle, cible) {
    const ici = situation(cible);
    if (ici === null || ici.etablissementId === -1) {
      return false;
    }
    return __base.droits.peut(ici.lecteur, ici.compte, cle, ici.etablissementId);
  }

  /**
   * Pourquoi le geste est refusé : null quand le compte a l'autorisation, sinon la clé du message et ses paramètres
   * (« Votre compte n'a pas l'autorisation « … ». »).
   */
  function raison(cle, cible) {
    if (peut(cle, cible)) {
      return null;
    }
    return Object.freeze({ cle_message: 'refus.autorisation', parametres: Object.freeze({ autorisation: __base.droits.libelle(__base.lecteurSansEcriture(__base.moteur()), cle) }) });
  }

  /** Les autorisations du compte de la session dans un établissement qu'il ouvre, par son uuid (celui de la session par défaut). */
  function dans(etablissement) {
    const ici = situation(etablissement === undefined ? undefined : { etablissement });
    if (ici === null || ici.etablissementId === -1 || ici.etablissementId === null) {
      return Object.freeze([]);
    }
    return Object.freeze(__base.droits.dans(ici.lecteur, ici.compte, ici.etablissementId));
  }

  /** Les autorisations de société du compte de la session. */
  function deLaSociete() {
    const ici = situation(undefined);
    return Object.freeze(ici === null ? [] : __base.droits.deLaSociete(ici.lecteur, ici.compte));
  }

  /*
   * Les gestes que les écrans proposent, décidés par les gardes des gestes eux-mêmes (__base.gardes, déclarées par
   * base/gestes/m01.js, qui se charge après ce fichier : elles se lisent à chaque appel). Chaque garde reçoit le moteur,
   * les lectures dans la portée de la session et son compte, comme l'action du geste ; un geste dont l'espace n'est pas
   * celui de la session n'est jamais proposé ; une cible hors de la portée ne donne rien. Une garde n'écrit jamais :
   * elle reçoit le lecteur sans écriture (__base.lecteurSansEcriture), où toute écriture lève une ErreurTechnique.
   */

  /** Le compte de la session, le lecteur sans écriture et les outils d'une garde (lectures dans la portée, compte) ; null sans compte. */
  function auteurDeLaSession() {
    const session = __base.session.courante();
    if (session.user_id === null) {
      return null;
    }
    const lecteur = __base.lecteurSansEcriture(__base.moteur());
    return { session, lecteur, outils: Object.freeze({ lire: __base.outils.lirePour(lecteur, session), moi: lecteur.un('users', session.user_id) }) };
  }

  /** Les clés des gestes d'une table de gardes que la garde laisse passer, dans l'espace de la session. */
  function gestesPermis(ici, gardes, appeler) {
    return Object.freeze(Object.entries(gardes)
      .filter(([, entree]) => GESTES.definition(entree.geste).espaces.includes(ici.session.espace) && __base.gardes.passe(() => appeler(entree.garde)))
      .map(([cle]) => cle));
  }

  /**
   * Les gestes que le compte de la session peut faire sur un compte, par son uuid (etablissement : l'uuid de
   * l'établissement de sa grille, ou rien) : compte.nommer_responsable, compte.redonner_acces,
   * compte.afficher_identifiant (un administrateur, pour un compte de membre dont il ne lit pas l'identifiant),
   * compte.suspendre, compte.reactiver, compte.retirer, compte.reintegrer, compte.modifier (vendeur ↔ observateur) et
   * autorisations.cocher (au moins une case qu'il peut changer).
   */
  function gestesSur(compte, etablissement) {
    const ici = auteurDeLaSession();
    const cible = ici === null ? null : ici.outils.lire.parUuid('users', compte);
    if (cible === null) {
      return Object.freeze([]);
    }
    return gestesPermis(ici, __base.gardes.compte, (garde) => garde(ici.lecteur, ici.outils, cible, etablissement));
  }

  /**
   * Les gestes que le compte de la session peut faire sur la nomination en attente d'un compte, par son uuid (la carte
   * de l'« À faire » de la société) : compte.annuler_nomination et compte.garder_nomination, chacun par sa garde.
   */
  function gestesSurLaNomination(compte) {
    const ici = auteurDeLaSession();
    const cible = ici === null ? null : ici.outils.lire.parUuid('users', compte);
    if (cible === null) {
      return Object.freeze([]);
    }
    return gestesPermis(ici, __base.gardes.nomination, (garde) => garde(ici.lecteur, ici.outils, cible));
  }

  /** Les cases que le compte de la session peut cocher ou décocher sur un compte, dans la grille d'un établissement. */
  function casesModifiables(compte, etablissement) {
    const ici = auteurDeLaSession();
    const cible = ici === null ? null : ici.outils.lire.parUuid('users', compte);
    if (cible === null || !GESTES.definition('autorisations.cocher').espaces.includes(ici.session.espace)) {
      return Object.freeze([]);
    }
    return Object.freeze([...__base.gardes.casesModifiables(ici.lecteur, ici.outils, cible, etablissement)]);
  }

  /**
   * Les gestes que le compte de la session peut faire sur un établissement, par son uuid : compte.creer.vendeur,
   * compte.creer.observateur, compte.creer.responsable (un compte de ce rôle dans son équipe), etablissement.fermer,
   * etablissement.rouvrir, cession.verifier (« Céder l'établissement »), changement_de_siret.verifier (« Changer de
   * SIRET »), etablissement.proprietaire_vend (la cocher quand elle ne l'est pas, sinon la décocher),
   * etablissement.activites, etablissement.modifier (nom, e-mail, téléphone), etablissement.modifier.code et
   * etablissement.modifier.adresse (la voie, le complément et le code postal d'un établissement en diffusion partielle).
   */
  function gestesSurLEtablissement(etablissement) {
    const ici = auteurDeLaSession();
    const cible = ici === null ? null : ici.outils.lire.parUuid('etablissements', etablissement);
    if (cible === null) {
      return Object.freeze([]);
    }
    return gestesPermis(ici, __base.gardes.etablissement, (garde) => garde(ici.lecteur, ici.outils, cible, ici.session));
  }

  /** Les gestes que le compte de la session peut faire dans sa société : etablissement.creer et administrateur.creer. */
  function gestesDeLaSociete() {
    const ici = auteurDeLaSession();
    if (ici === null) {
      return Object.freeze([]);
    }
    return gestesPermis(ici, __base.gardes.societe, (garde) => garde(ici.lecteur, ici.outils, ici.session));
  }

  return Object.freeze({ peut, raison, dans, deLaSociete, gestesSur, gestesSurLaNomination, casesModifiables, gestesSurLEtablissement, gestesDeLaSociete });
})();
