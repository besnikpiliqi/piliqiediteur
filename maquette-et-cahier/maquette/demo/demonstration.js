/* Ce qui n'existe que pour la démonstration (plan, 1.2 ; demonstration.md) : le démarrage de la base dans le navigateur,
   le bandeau d'état, la liste des comptes de « Qui regarde » et, en mode test, l'accès des tests (window.__piliqi).

   Démarrage (Demonstration.demarrer, appelé à la fin de ce fichier) :
   1. l'instant d'ancrage de la démonstration (Horloge) : « 2027-12-03T08:12:00.000Z », ou, en mode test
      (adresse avec ?test=1, jamais dans la page publique, que build.py --publique construit avec PUBLIQUE vrai),
      celui de ?horloge= ;
   2. le stockage de la session de l'onglet (sessionStorage), quand le navigateur le permet ;
   3. l'empreinte des données fictives : celle des lignes de tous les modules (FICTIF.generer) sur le jour d'ancrage,
      générées pour le secret de référence (FICTIF.SECRET_DE_REFERENCE), qui change quand un générateur change ;
   4. l'ouverture de la base (Persistance.ouvrir) : IndexedDB, ou la mémoire seule quand il manque ou échoue ; le
      secret du jeu de données, graine des uuid et des identifiants de connexion, est celui qu'IndexedDB garde, sinon
      un secret neuf tiré par crypto.getRandomValues (en mode test, le secret fixe des tests) ; les lignes fictives
      se génèrent pour ce secret ;
   5. le branchement des onglets (Onglets.brancher).
   Le démarrage ne montre rien et n'écrit rien à la console : ce qu'il y a à dire (mémoire seule, remise à zéro après
   un changement de schéma ou de données) s'affiche dans un bandeau d'état, créé seulement quand il y a quelque chose
   à dire. Un échec du démarrage se garde dans Demonstration.etat().erreur ; l'écran d'aujourd'hui, qui ne lit pas
   encore la base, continue de marcher.

   Ce fichier lit les tables par la base (__base) à deux endroits seulement, que verifier.py (C7) nomme dans sa liste
   blanche : Demonstration.comptes() et window.__piliqi.lire. */
const Demonstration = (() => {
  'use strict';

  const JOUR_D_ANCRAGE = '2027-12-03';
  const ANCRE_DE_L_HORLOGE = '2027-12-03T08:12:00.000Z';
  const INSTANT = /^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{3})?Z$/u;
  /* Le secret fixe du mode test : les tests en navigateur retrouvent les mêmes uuid d'une ouverture à l'autre. */
  const SECRET_DES_TESTS = Empreinte.sha256('piliqi-demonstration:tests');

  let etat = Object.freeze({ demarre: false, mode_test: false, ouverture: null, erreur: null });
  let prete = null;

  /** Les paramètres de l'adresse de la page ; une adresse illisible n'en a aucun. */
  function parametresDeLAdresse(fenetre) {
    try {
      return new URLSearchParams(fenetre.location.search);
    } catch (erreur) {
      return new URLSearchParams('');
    }
  }

  /** L'instant d'ancrage : celui de ?horloge= en mode test, quand il est lisible ; sinon l'ancre de la démonstration. */
  function ancreDemandee(parametres, modeTest) {
    const demande = parametres.get('horloge');
    if (!modeTest || demande === null || !INSTANT.test(demande)) {
      return ANCRE_DE_L_HORLOGE;
    }
    const instant = new Date(demande);
    return Number.isNaN(instant.getTime()) ? ANCRE_DE_L_HORLOGE : instant.toISOString();
  }

  function stockageDeLOnglet(fenetre) {
    try {
      const stockage = fenetre.sessionStorage;
      return stockage === null || stockage === undefined ? null : stockage;
    } catch (erreur) {
      return null;
    }
  }

  /** Vrai dans la page publique (build.py --publique), qui n'a ni mode test ni accès des tests. */
  function pagePublique() {
    return typeof PUBLIQUE !== 'undefined' && PUBLIQUE === true;
  }

  /** Un secret neuf de 64 chiffres hexadécimaux, tiré par le navigateur. */
  function secretDuNavigateur(fenetre) {
    const octets = new Uint8Array(32);
    fenetre.crypto.getRandomValues(octets);
    return Array.from(octets, (octet) => octet.toString(16).padStart(2, '0')).join('');
  }

  /**
   * Les comptes que « Qui regarde » propose : tous les comptes fictifs, avec leur société et leurs établissements,
   * chacun désigné par son uuid, jamais par son id (isolation-et-lectures.md).
   */
  function comptes() {
    if (!__base.estOuverte()) {
      return Object.freeze([]);
    }
    const moteur = __base.moteur();
    const societes = new Map(moteur.lignes('societes').map((societe) => [societe.id, societe]));
    const etablissements = new Map(moteur.lignes('etablissements').map((etablissement) => [etablissement.id, etablissement]));
    const identifiants = new Map(moteur.lignes('identifiants').map((identifiant) => [identifiant.user_id, identifiant]));
    const affectations = moteur.lignes('affectations');
    return Object.freeze(moteur.lignes('users').map((compte) => {
      const societe = societes.get(compte.societe_id);
      const codes = affectations
        .filter((affectation) => affectation.user_id === compte.id && affectation.etablissement_id !== null)
        .map((affectation) => etablissements.get(affectation.etablissement_id).code);
      return Object.freeze({
        uuid: compte.uuid,
        nom: compte.name,
        role_societe: compte.role_societe,
        statut: compte.statut,
        societe: societe.uuid,
        raison_sociale: societe.raison_sociale,
        type_societe: societe.type_activite,
        identifiant: identifiants.has(compte.id) ? identifiants.get(compte.id).identifiant : null,
        etablissements: Object.freeze(codes),
        mot_de_passe_est_l_identifiant: compte.mot_de_passe_est_l_identifiant,
      });
    }));
  }

  /** Le bandeau d'état : créé seulement quand l'ouverture a quelque chose à dire. */
  function montrerLeBandeau(fenetre, cle) {
    const document = fenetre.document;
    if (cle === null || document === undefined || document === null || document.body === null) {
      return null;
    }
    let bandeau = document.getElementById('bandeau-demonstration');
    if (bandeau === null) {
      bandeau = document.createElement('div');
      bandeau.id = 'bandeau-demonstration';
      bandeau.className = 'bandeau-demonstration';
      bandeau.setAttribute('role', 'status');
      document.body.appendChild(bandeau);
    }
    bandeau.textContent = Messages.texte(cle, {});
    return bandeau;
  }

  /** L'accès des tests (mode test seulement) : connecter, aller, compteur, horloge, lire sans portée. */
  function brancherLAccesDesTests(fenetre) {
    fenetre.__piliqi = Object.freeze({
      /** Connecte un compte, désigné par son uuid, par le geste de « Qui regarde ». */
      connecter: (uuid) => serveur('connexion.demonstration', { compte: uuid }),
      /** Affiche un écran : un geste d'affichage, aucun appel au serveur. */
      aller: (route) => fenetre.go(route),
      compteur: Object.freeze({
        lire: () => serveur.appels().map((appel) => ({ geste: appel.geste, origine: appel.origine })),
        remettre: () => serveur.remettreLeCompteur(),
      }),
      horloge: Object.freeze({
        maintenant: () => Horloge.maintenant(),
        avancer: (minutes) => Horloge.avancer(minutes),
      }),
      /** Une lecture sans portée, pour les assertions des tests : les lignes de la table dont chaque colonne du filtre vaut la valeur donnée. */
      lire: (table, filtre = {}) => __base.moteur().lignes(table).filter((ligne) => Object.entries(filtre).every(([colonne, valeur]) => ligne[colonne] === valeur)),
      comptes,
    });
  }

  /** Démarre la base de la page ; rend la promesse de l'état une fois la base ouverte. */
  function demarrer(fenetre) {
    const parametres = parametresDeLAdresse(fenetre);
    const modeTest = !pagePublique() && parametres.get('test') === '1';
    const ancre = ancreDemandee(parametres, modeTest);
    const jourAncre = ancre.slice(0, 10);
    etat = Object.freeze({ demarre: true, mode_test: modeTest, ouverture: null, erreur: null });
    try {
      Horloge.ancrer(ancre);
      if (modeTest) {
        Horloge.autoriserLeModeTest();
      }
      const stockage = stockageDeLOnglet(fenetre);
      if (stockage !== null) {
        Session.brancherStockage(stockage);
      }
      const empreinteDonnees = Empreinte.sha256(Empreinte.json(FICTIF.generer(jourAncre, FICTIF.SECRET_DE_REFERENCE)));
      const fabrique = (secret) => Moteur.creer(SCHEMA, [...TABLES_EN_SERVICE], {
        maintenant: Horloge.maintenant,
        tirage: (n) => Empreinte.tirage(secret, 'moteur', n),
      });
      if (modeTest) {
        brancherLAccesDesTests(fenetre);
      }
      return Persistance.ouvrir({
        indexedDB: fenetre.indexedDB === undefined ? null : fenetre.indexedDB,
        IDBKeyRange: fenetre.IDBKeyRange === undefined ? null : fenetre.IDBKeyRange,
        fabrique,
        secretNeuf: () => (modeTest ? SECRET_DES_TESTS : secretDuNavigateur(fenetre)),
        fictives: (secret) => FICTIF.generer(jourAncre, secret),
        versionSchema: SCHEMA.version,
        empreinteDonnees,
        jourAncre,
        ancreHorloge: ancre,
      }).then((ouverture) => {
        Onglets.brancher({ BroadcastChannel: fenetre.BroadcastChannel, document: fenetre.document });
        etat = Object.freeze({ demarre: true, mode_test: modeTest, ouverture, erreur: null });
        montrerLeBandeau(fenetre, ouverture.bandeau);
        return etat;
      }, (erreur) => {
        etat = Object.freeze({ demarre: true, mode_test: modeTest, ouverture: null, erreur });
        return etat;
      });
    } catch (erreur) {
      etat = Object.freeze({ demarre: true, mode_test: modeTest, ouverture: null, erreur });
      return Promise.resolve(etat);
    }
  }

  return Object.freeze({
    comptes,
    demarrer: (fenetre) => {
      if (prete === null) {
        prete = demarrer(fenetre);
      }
      return prete;
    },
    /** La promesse du démarrage : { demarre, mode_test, ouverture, erreur }. */
    prete: () => (prete === null ? Promise.resolve(etat) : prete),
    /** L'état du démarrage : { demarre, mode_test, ouverture, erreur }. */
    etat: () => etat,
    /** Le texte du bandeau d'état, ou null quand il n'y a rien à dire. */
    bandeau: () => (etat.ouverture === null || etat.ouverture.bandeau === null ? null : Messages.texte(etat.ouverture.bandeau, {})),
  });
})();

if (typeof window !== 'undefined') {
  Demonstration.demarrer(window);
}
