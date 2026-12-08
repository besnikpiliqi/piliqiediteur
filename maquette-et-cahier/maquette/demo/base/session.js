/* La session et sa portée (plan, 1.6) : le compte connecté, l'espace, la société, l'établissement ou le dossier actifs.
   C'est la seule source de la portée, comme EtablissementScope et SocieteScope dans PILIQI : chaque lecture
   (base/lire.js), chaque lecture permise (base/lectures-permises.js), chaque autorisation (base/autorisations.js) et
   chaque geste (base/serveur.js) la recalculent depuis les tables, à chaque appel, sans rien garder entre deux.

   Une session enregistrée qui ne tient plus (compte suspendu ou retiré, sessions du compte fermées depuis la connexion,
   établissement qui n'est plus ouvert au compte, espace qui n'est pas le sien) est effacée et vaut « public » :
   tout ce qui ne se prouve pas depuis les tables se ferme.

   Fermer les sessions d'un compte (comptes-et-equipe.md, « Suspension et retrait » et « Accès perdu ») : chaque
   session porte le numéro des sessions du compte (users.numero_des_sessions) reçu à sa connexion, et ne tient que tant
   qu'il est le même. La suspension, le retrait et l'accès redonné l'augmentent de un, dans la même écriture que le
   statut ou l'accès : toutes les sessions du compte, dans tous les onglets, sont fermées aussitôt, et ne reviennent
   pas à la réactivation ni à la réintégration, qui ne le changent pas ; la personne se reconnecte.

   Elle vit dans le stockage de l'onglet (sessionStorage, clé piliqi-session), branché une seule fois par le
   démarrage de la page ; sans lui, en mémoire. Elle ne s'écrit que par la plume, que base/serveur.js prend une fois, à
   son chargement : seuls les gestes connexion.demonstration, espace.ouvrir et deconnexion la changent.

   Ce fichier tient aussi __base, le dépôt interne du dossier base/ (moteur installé, règles de structure des comptes,
   lectures dans une transaction) : aucun fichier app-*.js ne le nomme (contrôle C7). */
const __base = (() => {
  'use strict';

  const depot = {};
  let moteurInstalle = null;

  /** Ajoute une partie au dépôt, une seule fois : elle ne se remplace plus. */
  function definir(nom, valeur) {
    if (Object.prototype.hasOwnProperty.call(depot, nom)) {
      throw new ErreurTechnique(`__base.${nom} est déjà défini`, { motif: 'base' });
    }
    Object.defineProperty(depot, nom, { value: valeur, enumerable: true, writable: false, configurable: false });
  }

  /** Installe le moteur de la page (persistance.js à l'ouverture, ou un test) ; il remplace le précédent. */
  function installer(moteur) {
    if (moteur === null || typeof moteur !== 'object' || typeof moteur.transaction !== 'function'
      || typeof moteur.preparer !== 'function' || typeof moteur.lire !== 'function' || typeof moteur.un !== 'function') {
      throw new ErreurTechnique('__base.installer reçoit un moteur', { motif: 'base' });
    }
    moteurInstalle = moteur;
  }

  function moteur() {
    if (moteurInstalle === null) {
      throw new ErreurTechnique('la base n\'est pas encore ouverte', { motif: 'base' });
    }
    return moteurInstalle;
  }

  function estOuverte() {
    return moteurInstalle !== null;
  }

  definir('installer', installer);
  definir('moteur', moteur);
  definir('estOuverte', estOuverte);
  definir('definir', definir);
  return depot;
})();

/* Les règles de structure des comptes, lues dans les tables par un lecteur : le moteur (lignes validées) ou la
   transaction en cours (tx), qui ont les mêmes lire(table, filtre) et un(table, cle). Elles disent quels espaces et
   quels établissements un compte ouvre, jamais ce qu'il y peut faire (base/autorisations.js). */
__base.definir('comptes', (() => {
  'use strict';

  const ROLES_D_ETABLISSEMENT = Object.freeze(['responsable', 'vendeur', 'observateur']);

  function affectationsDe(lecteur, compte) {
    return lecteur.lire('affectations', (ligne) => ligne.user_id === compte.id && ligne.societe_id === compte.societe_id);
  }

  /** Vrai pour le propriétaire et pour un administrateur affecté à tous les établissements. */
  function accesATous(lecteur, compte) {
    if (compte.role_societe === 'proprietaire') {
      return true;
    }
    return compte.role_societe === 'administrateur' && affectationsDe(lecteur, compte).some((affectation) => affectation.etablissement_id === null);
  }

  /** Les établissements de la société, par identifiant croissant. */
  function etablissementsDeLaSociete(lecteur, societeId) {
    return lecteur.lire('etablissements', (ligne) => ligne.societe_id === societeId).map((ligne) => ligne.id).sort((a, b) => a - b);
  }

  /**
   * Les établissements dont le compte ouvre le panneau : le propriétaire, tous ceux de sa société ; un administrateur,
   * tous ou sa sélection ; un compte de membre, celui de son affectation ; un membre du cabinet, ceux de ses
   * affectations (les établissements de son cabinet) ; l'expert-comptable de la société, aucun.
   */
  function etablissementsOuvrables(lecteur, compte) {
    switch (compte.role_societe) {
      case 'proprietaire':
        return etablissementsDeLaSociete(lecteur, compte.societe_id);
      case 'administrateur': {
        if (accesATous(lecteur, compte)) {
          return etablissementsDeLaSociete(lecteur, compte.societe_id);
        }
        const tous = new Set(etablissementsDeLaSociete(lecteur, compte.societe_id));
        return affectationsDe(lecteur, compte).map((affectation) => affectation.etablissement_id)
          .filter((id) => tous.has(id)).sort((a, b) => a - b);
      }
      case 'membre':
        return affectationsDe(lecteur, compte).filter((affectation) => ROLES_D_ETABLISSEMENT.includes(affectation.role))
          .map((affectation) => affectation.etablissement_id).sort((a, b) => a - b);
      case 'membre_cabinet': {
        const tous = new Set(etablissementsDeLaSociete(lecteur, compte.societe_id));
        return affectationsDe(lecteur, compte).map((affectation) => affectation.etablissement_id)
          .filter((id) => id !== null && tous.has(id)).sort((a, b) => a - b);
      }
      default:
        return [];
    }
  }

  /** Les établissements que le compte administre depuis l'espace de la société : propriétaire et administrateurs seuls. */
  function porteeAdministration(lecteur, compte) {
    return compte.role_societe === 'proprietaire' || compte.role_societe === 'administrateur' ? etablissementsOuvrables(lecteur, compte) : [];
  }

  /** Les espaces que le compte ouvre, selon le type de sa société et son rôle. */
  function espacesDuCompte(compte, societe) {
    if (societe.type_activite === 'cabinet') {
      return compte.role_societe === 'proprietaire' || compte.role_societe === 'membre_cabinet' ? ['cabinet', 'etablissement'] : [];
    }
    switch (compte.role_societe) {
      case 'proprietaire':
      case 'administrateur':
        return ['societe', 'etablissement'];
      case 'membre':
        return ['etablissement'];
      case 'expert_comptable':
        return ['societe'];
      default:
        return [];
    }
  }

  /** L'espace où arrive le compte à sa connexion. */
  function espaceDArrivee(compte, societe) {
    const espaces = espacesDuCompte(compte, societe);
    return espaces.length === 0 ? null : espaces[0];
  }

  /**
   * L'affectation qui vaut pour le compte dans l'établissement : pour un administrateur, celle de l'établissement ou, à
   * défaut, celle de tous les établissements ; pour un membre ou un membre du cabinet, celle de l'établissement.
   */
  function affectationDans(lecteur, compte, etablissementId) {
    const affectations = affectationsDe(lecteur, compte);
    const ici = affectations.find((affectation) => affectation.etablissement_id === etablissementId);
    if (compte.role_societe === 'administrateur') {
      return ici || affectations.find((affectation) => affectation.etablissement_id === null) || null;
    }
    if (compte.role_societe === 'membre') {
      return ici !== undefined && ROLES_D_ETABLISSEMENT.includes(ici.role) ? ici : null;
    }
    if (compte.role_societe === 'membre_cabinet') {
      return ici || null;
    }
    return null;
  }

  /**
   * Le rôle du compte dans un établissement qu'il ouvre : proprietaire, administrateur, responsable, vendeur,
   * observateur ou membre_cabinet ; null quand il ne l'ouvre pas.
   */
  function roleDans(lecteur, compte, etablissementId) {
    if (!etablissementsOuvrables(lecteur, compte).includes(etablissementId)) {
      return null;
    }
    if (compte.role_societe === 'membre') {
      const affectation = affectationDans(lecteur, compte, etablissementId);
      return affectation === null ? null : affectation.role;
    }
    return compte.role_societe;
  }

  return Object.freeze({
    ROLES_D_ETABLISSEMENT, affectationsDe, accesATous, etablissementsDeLaSociete, etablissementsOuvrables,
    porteeAdministration, espacesDuCompte, espaceDArrivee, affectationDans, roleDans,
  });
})());

/* La validation d'une session enregistrée, par un lecteur (moteur ou transaction). */
__base.definir('sessions', (() => {
  'use strict';

  const ESPACES_CONNECTES = Object.freeze(['etablissement', 'societe', 'cabinet']);
  const PUBLIQUE = Object.freeze({
    user_id: null, espace: 'public', societe_id: null, etablissement_id: null, dossier_id: null, deux_facteurs_le: null, connecte_le: null,
  });
  const CHAMPS = Object.freeze(['user_id', 'espace', 'societe_id', 'etablissement_id', 'dossier_id', 'deux_facteurs_le', 'connecte_le', 'numero_des_sessions']);

  function entierPositif(valeur) {
    return Number.isSafeInteger(valeur) && valeur > 0;
  }

  function entierNaturel(valeur) {
    return Number.isSafeInteger(valeur) && valeur >= 0;
  }

  function instantOuNul(valeur) {
    return valeur === null || (typeof valeur === 'string' && SqlPredicat.instantCanonique(valeur) === valeur);
  }

  /** Vrai quand l'objet a la forme d'une session enregistrée (champs, types), sans rien lire dans les tables. */
  function bienFormee(brute) {
    if (brute === null || typeof brute !== 'object' || Array.isArray(brute)) {
      return false;
    }
    const cles = Object.keys(brute).sort();
    if (cles.length !== CHAMPS.length || !CHAMPS.every((champ) => cles.includes(champ))) {
      return false;
    }
    return entierPositif(brute.user_id) && ESPACES_CONNECTES.includes(brute.espace) && entierPositif(brute.societe_id)
      && (brute.etablissement_id === null || entierPositif(brute.etablissement_id)) && brute.dossier_id === null
      && instantOuNul(brute.deux_facteurs_le) && instantOuNul(brute.connecte_le) && entierNaturel(brute.numero_des_sessions);
  }

  /**
   * La session, si elle tient encore d'après les tables du lecteur : compte actif de cette société, sessions du compte
   * pas fermées depuis la connexion (même numéro des sessions), espace du compte, établissement qu'il ouvre (dans
   * l'espace d'un établissement seulement). Sinon null.
   */
  function valider(lecteur, brute) {
    if (!bienFormee(brute)) {
      return null;
    }
    const compte = lecteur.un('users', brute.user_id);
    if (compte === null || compte.statut !== 'actif' || compte.societe_id !== brute.societe_id || compte.numero_des_sessions !== brute.numero_des_sessions) {
      return null;
    }
    const societe = lecteur.un('societes', compte.societe_id);
    if (societe === null || !__base.comptes.espacesDuCompte(compte, societe).includes(brute.espace)) {
      return null;
    }
    if (brute.espace === 'etablissement') {
      if (brute.etablissement_id === null || !__base.comptes.etablissementsOuvrables(lecteur, compte).includes(brute.etablissement_id)) {
        return null;
      }
    } else if (brute.etablissement_id !== null) {
      return null;
    }
    return Object.freeze({
      user_id: brute.user_id,
      espace: brute.espace,
      societe_id: brute.societe_id,
      etablissement_id: brute.etablissement_id,
      dossier_id: null,
      deux_facteurs_le: brute.deux_facteurs_le,
      connecte_le: brute.connecte_le,
    });
  }

  /**
   * La portée d'une session validée, depuis les tables : l'espace, le compte et son rôle de société, la société et son
   * type, l'établissement ou le dossier actifs. Une session publique n'a rien dans sa portée.
   */
  function porteeDe(lecteur, session) {
    if (session.user_id === null) {
      return Object.freeze({
        espace: session.espace, user_id: null, role_societe: null, societe_id: null, type_societe: null, etablissement_id: null, dossier_id: null,
      });
    }
    const compte = lecteur.un('users', session.user_id);
    const societe = lecteur.un('societes', session.societe_id);
    return Object.freeze({
      espace: session.espace,
      user_id: session.user_id,
      role_societe: compte.role_societe,
      societe_id: session.societe_id,
      type_societe: societe.type_activite,
      etablissement_id: session.etablissement_id,
      dossier_id: session.dossier_id,
    });
  }

  /** La session à enregistrer pour un compte, telle que la plume l'écrit, avec le numéro des sessions du compte. */
  function nouvelle(compte, { espace, etablissementId, deuxFacteursLe, connecteLe }) {
    return Object.freeze({
      user_id: compte.id,
      espace,
      societe_id: compte.societe_id,
      etablissement_id: etablissementId,
      dossier_id: null,
      deux_facteurs_le: deuxFacteursLe,
      connecte_le: connecteLe,
      numero_des_sessions: compte.numero_des_sessions,
    });
  }

  return Object.freeze({ ESPACES_CONNECTES, PUBLIQUE, bienFormee, valider, porteeDe, nouvelle });
})());

const Session = (() => {
  'use strict';

  const CLE = 'piliqi-session';

  function stockageEnMemoire() {
    const valeurs = new Map();
    return {
      getItem: (cle) => (valeurs.has(cle) ? valeurs.get(cle) : null),
      setItem: (cle, valeur) => {
        valeurs.set(cle, String(valeur));
      },
      removeItem: (cle) => {
        valeurs.delete(cle);
      },
    };
  }

  let stockage = stockageEnMemoire();
  let stockageBranche = false;
  let plumePrise = false;
  /**
   * L'écriture de la session qui attend la validation de sa transaction (la plume) : { avant }, le texte de la session
   * d'avant (null sans session), que l'onglet lit jusqu'à la validation ; null quand aucune n'attend.
   */
  let enAttente = null;
  /**
   * Vrai quand le stockage garde une session que l'onglet ne doit plus lire (une session d'un geste annulé, ou une
   * session qui ne tient plus) et qu'il refuse de la remettre ou de l'effacer : la lecture rend alors « aucune
   * session », jusqu'à la prochaine écriture ou au prochain effacement réussi.
   */
  let annulee = false;

  /** Branche le stockage de l'onglet (sessionStorage), une seule fois, avant toute lecture. */
  function brancherStockage(nouveau) {
    if (stockageBranche) {
      throw new ErreurTechnique('le stockage de la session est déjà branché', { motif: 'session' });
    }
    if (nouveau === null || typeof nouveau !== 'object' || ['getItem', 'setItem', 'removeItem'].some((nom) => typeof nouveau[nom] !== 'function')) {
      throw new ErreurTechnique('le stockage de la session a getItem, setItem et removeItem', { motif: 'session' });
    }
    stockage = nouveau;
    stockageBranche = true;
  }

  /**
   * La session brute que l'onglet lit : la session d'avant tant qu'une écriture attend sa validation, aucune quand la
   * session est annulée, sinon celle du stockage ; null quand il n'y en a pas, ou quand le stockage refuse de la lire.
   */
  function lireBrute() {
    if (annulee) {
      return null;
    }
    let texte = null;
    if (enAttente !== null) {
      texte = enAttente.avant;
    } else {
      try {
        texte = stockage.getItem(CLE);
      } catch (erreur) {
        return null;
      }
    }
    if (typeof texte !== 'string') {
      return null;
    }
    try {
      return JSON.parse(texte);
    } catch (erreur) {
      return null;
    }
  }

  /**
   * Efface la session que lit l'onglet, qui ne tient plus. Pendant une écriture en attente, c'est la session d'avant :
   * elle ne reviendra pas si la transaction échoue (le stockage, qui tient déjà la nouvelle, n'est pas touché). Un
   * stockage qui refuse d'effacer annule la session : l'onglet n'en lit plus aucune.
   */
  function effacer() {
    if (enAttente !== null) {
      enAttente.avant = null;
      return;
    }
    try {
      stockage.removeItem(CLE);
      annulee = false;
    } catch (erreur) {
      annulee = true;
    }
  }

  /** La session de l'onglet, validée depuis les tables ; « public » sans session, ou quand elle ne tient plus (elle s'efface alors). */
  function courante() {
    const brute = lireBrute();
    if (brute === null) {
      return __base.sessions.PUBLIQUE;
    }
    if (!__base.estOuverte()) {
      return __base.sessions.PUBLIQUE;
    }
    const session = __base.sessions.valider(__base.moteur(), brute);
    if (session === null) {
      effacer();
      return __base.sessions.PUBLIQUE;
    }
    return session;
  }

  /** La portée de la session courante (plan, 1.6), recalculée depuis les tables à chaque appel. */
  function portee() {
    const session = courante();
    return __base.sessions.porteeDe(__base.estOuverte() ? __base.moteur() : null, session);
  }

  /** L'uuid d'une ligne, lu dans le moteur (la session ne cite que son compte, sa société et son établissement). */
  function uuidDe(table, id) {
    if (id === null || !__base.estOuverte()) {
      return null;
    }
    const ligne = __base.moteur().un(table, id);
    return ligne === null ? null : ligne.uuid;
  }

  /**
   * La session pour un écran : ses comptes, société et établissement désignés par leur uuid, jamais par leur id
   * (isolation-et-lectures.md) ; __base.session.courante() rend la session de la base.
   */
  function courantePourLesEcrans() {
    const session = courante();
    return Object.freeze({
      espace: session.espace,
      compte: uuidDe('users', session.user_id),
      societe: uuidDe('societes', session.societe_id),
      etablissement: uuidDe('etablissements', session.etablissement_id),
      dossier: null,
      deux_facteurs_le: session.deux_facteurs_le,
      connecte_le: session.connecte_le,
    });
  }

  /** La portée de la session pour un écran, désignée par des uuid ; __base.session.portee() rend celle de la base. */
  function porteePourLesEcrans() {
    const laPortee = portee();
    return Object.freeze({
      espace: laPortee.espace,
      compte: uuidDe('users', laPortee.user_id),
      role_societe: laPortee.role_societe,
      societe: uuidDe('societes', laPortee.societe_id),
      type_societe: laPortee.type_societe,
      etablissement: uuidDe('etablissements', laPortee.etablissement_id),
      dossier: null,
    });
  }

  /**
   * La plume de la session : base/serveur.js la prend une seule fois, à son chargement. Elle lit la session brute et la
   * remplace dans la transaction du geste, avant sa validation (plan, 1.9, étape 7) : un stockage qui refuse d'écrire
   * lève, ce qui annule toute la transaction ; la session écrite attend la validation, l'onglet lisant jusque-là la
   * session d'avant, et l'écriture qu'elle rend se valide avec la transaction ou s'annule quand la transaction échoue.
   */
  function prendreLaPlume() {
    if (plumePrise) {
      throw new ErreurTechnique('la plume de la session est déjà prise', { motif: 'session' });
    }
    plumePrise = true;
    return Object.freeze({
      /**
       * Écrit `session` (null l'efface) dans le stockage de l'onglet, en attente de la validation de la transaction :
       * jusque-là, l'onglet lit encore la session d'avant. Une session mal formée, une écriture qui attend déjà, ou un
       * stockage qui refuse de lire ou d'écrire, lève une erreur et ne change rien. Rend l'écriture : valider() la rend
       * lisible ; annuler() remet la session d'avant, ou l'efface quand le stockage refuse de la remettre, ou l'annule
       * quand il refuse aussi de l'effacer (l'onglet ne lit alors aucune session) : aucune session d'un geste annulé ne
       * reste ouverte. L'une ou l'autre ne compte qu'une fois.
       */
      remplacer(session) {
        if (session !== null && !__base.sessions.bienFormee(session)) {
          throw new ErreurTechnique('session mal formée', { motif: 'session' });
        }
        if (enAttente !== null) {
          throw new ErreurTechnique('une écriture de la session attend déjà la validation de sa transaction', { motif: 'session' });
        }
        const avant = annulee ? null : stockage.getItem(CLE);
        if (session === null) {
          stockage.removeItem(CLE);
        } else {
          stockage.setItem(CLE, JSON.stringify(session));
        }
        const attente = { avant: typeof avant === 'string' ? avant : null };
        enAttente = attente;
        return Object.freeze({
          valider() {
            if (enAttente !== attente) {
              return;
            }
            enAttente = null;
            annulee = false;
          },
          annuler() {
            if (enAttente !== attente) {
              return;
            }
            enAttente = null;
            try {
              if (attente.avant === null) {
                stockage.removeItem(CLE);
              } else {
                stockage.setItem(CLE, attente.avant);
              }
              annulee = false;
            } catch (erreur) {
              effacer();
            }
          },
        });
      },
      brute: lireBrute,
    });
  }

  __base.definir('session', Object.freeze({ courante, portee }));

  return Object.freeze({ courante: courantePourLesEcrans, portee: porteePourLesEcrans, brancherStockage, prendreLaPlume });
})();
