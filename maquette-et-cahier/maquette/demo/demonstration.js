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
  /* Le compte d'arrivée, par sa clé de démonstration : le propriétaire de Maison Ferrand. */
  const COMPTE_D_ARRIVEE = 'cferrand';

  let etat = Object.freeze({ demarre: false, mode_test: false, ouverture: null, erreur: null });
  let prete = null;
  /* Le secret du jeu de données chargé dans la base : celui de la dernière génération des lignes fictives que
     Persistance a demandée (fictives(secret)), à l'ouverture comme à la remise à zéro. */
  let secretDuJeu = null;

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
   * chacun désigné par son uuid, jamais par son id (isolation-et-lectures.md). Le sélecteur ne lit de chaque compte que
   * ce qu'il affiche (uuid, nom, rôle, statut, société, raison sociale, type de société, codes des établissements) :
   * jamais son identifiant ni l'état de son mot de passe (demonstration.md).
   */
  function comptes() {
    if (!__base.estOuverte()) {
      return Object.freeze([]);
    }
    const moteur = __base.moteur();
    const societes = new Map(moteur.lignes('societes').map((societe) => [societe.id, societe]));
    const etablissements = new Map(moteur.lignes('etablissements').map((etablissement) => [etablissement.id, etablissement]));
    const affectations = moteur.lignes('affectations');
    return Object.freeze(moteur.lignes('users').map((compte) => {
      const societe = societes.get(compte.societe_id);
      const siennes = affectations.filter((affectation) => affectation.user_id === compte.id && affectation.etablissement_id !== null);
      const codes = siennes.map((affectation) => etablissements.get(affectation.etablissement_id).code);
      return Object.freeze({
        uuid: compte.uuid,
        nom: compte.name,
        role_societe: compte.role_societe,
        role_etablissement: siennes.length > 0 && siennes[0].role !== null ? siennes[0].role : null,
        statut: compte.statut,
        societe: societe.uuid,
        raison_sociale: societe.raison_sociale,
        type_societe: societe.type_activite,
        etablissements: Object.freeze(codes),
      });
    }));
  }

  /**
   * L'uuid du compte de ce nom, ou null ; deux comptes peuvent porter le même nom : la demande est alors ambiguë et
   * lève, au lieu de rendre l'un d'eux. Une personne se désigne par sa clé (compteDuJeuDeDepart) ou par son uuid.
   */
  function compteDe(nom) {
    const trouves = comptes().filter((candidat) => candidat.nom === nom);
    if (trouves.length > 1) {
      throw new ErreurTechnique(`Demonstration.compteDe : ${trouves.length} comptes portent ce nom ; désigner le compte par sa clé ou son uuid`, { motif: 'demonstration' });
    }
    return trouves.length === 0 ? null : trouves[0].uuid;
  }

  /** Les comptes du jeu de départ chargé : la table figée clé de démonstration → uuid, vide avant l'ouverture. */
  function comptesDuJeu() {
    const table = secretDuJeu === null ? null : FICTIF.comptesDuJeuDeDepart(secretDuJeu);
    return table === null ? Object.freeze({}) : table;
  }

  /** La clé de démonstration d'un compte du jeu de départ, par son uuid (« cferrand »), ou null pour un autre compte. */
  function cleDuJeuDeDepart(uuid) {
    const trouvee = Object.entries(comptesDuJeu()).find(([, valeur]) => valeur === uuid);
    return trouvee === undefined ? null : trouvee[0];
  }

  /** L'uuid du compte du jeu de départ qui a cette clé de démonstration, ou null. */
  function compteDuJeuDeDepart(cle) {
    const table = comptesDuJeu();
    return Object.prototype.hasOwnProperty.call(table, cle) ? table[cle] : null;
  }

  const ECHAPPEMENTS = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
  const echapper = (texte) => String(texte).replace(/[&<>"']/gu, (caractere) => ECHAPPEMENTS[caractere]);
  const ROLES_D_ETABLISSEMENT = Object.freeze({ responsable: 'Responsable', vendeur: 'Vendeur', observateur: 'Observateur' });
  const ROLES_DE_SOCIETE = Object.freeze({
    proprietaire: 'Propriétaire', administrateur: 'Administrateur', expert_comptable: 'Expert-comptable de la société', membre_cabinet: 'Membre du cabinet',
  });
  const initialesDe = (nom) => nom.split(/[\s.]+/u).filter((mot) => mot !== '').map((mot) => mot[0].toUpperCase()).join('').slice(0, 2);

  /** Ce que « Qui regarde » écrit sous le nom d'un compte : son rôle, et ses établissements s'il en a. Jamais son identifiant ni son mot de passe. */
  function libelleDuRole(compte) {
    const role = compte.role_societe === 'membre' ? (ROLES_D_ETABLISSEMENT[compte.role_etablissement] || 'Membre') : ROLES_DE_SOCIETE[compte.role_societe];
    const lieu = compte.role_societe === 'membre' || compte.role_societe === 'administrateur' ? compte.etablissements.join(', ') : '';
    return lieu === '' ? role : `${role} · ${lieu}`;
  }

  /** Le contenu de la fenêtre « Voir PILIQI comme… » : les comptes de chaque société, le compte regardé coché, les comptes suspendus ou retirés dits tels. */
  function contenuDuSelecteur() {
    const actuel = Session.courante().compte;
    const groupes = new Map();
    comptes().forEach((compte) => {
      if (!groupes.has(compte.societe)) {
        groupes.set(compte.societe, { raison: compte.raison_sociale, type: compte.type_societe, comptes: [] });
      }
      groupes.get(compte.societe).comptes.push(compte);
    });
    const ordre = [...groupes.values()].sort((a, b) => (a.type === b.type ? a.raison.localeCompare(b.raison, 'fr') : (a.type === 'cabinet' ? -1 : 1)));
    const rang = { proprietaire: 0, administrateur: 1, membre_cabinet: 2, membre: 2, expert_comptable: 3 };
    return `<div class="pop-h">${Messages.texte('demonstration.qui_regarde.titre', {})}</div>${ordre.map((groupe) => `<div class="pop-g">${echapper(groupe.raison)} · ${groupe.type === 'cabinet' ? 'Cabinet d’expertise comptable' : 'Entreprise'}</div>${
      groupe.comptes.slice().sort((a, b) => rang[a.role_societe] - rang[b.role_societe]).map((compte) => {
        const actif = compte.statut === 'actif';
        const marque = compte.uuid === actuel ? ' on' : '';
        return `<button type="button" class="pi${marque}" data-qui-compte="${compte.uuid}" data-qui-nom="${echapper(compte.nom)}" data-qui-role="${echapper(libelleDuRole(compte))}"${actif ? '' : ' disabled'}><span class="av av-${groupe.type === 'cabinet' ? 'cab' : 'soc'}" aria-hidden="true">${echapper(initialesDe(compte.nom))}</span><span><b>${echapper(compte.nom)}</b><small>${echapper(libelleDuRole(compte))}${actif ? '' : ` · ${compte.statut === 'suspendu' ? 'suspendu' : 'retiré'}`}</small></span></button>`;
      }).join('')}`).join('')}`;
  }

  /**
   * Branche « Qui regarde » : le bouton de la barre du haut et le choix d'un compte (capture, avant les écouteurs de la
   * page). La connexion réussie ouvre une nouvelle session de l'écran (nouvelleSessionDeLEcran, app-ui.js) : les
   * messages d'avant s'effacent, seule la confirmation du changement reste.
   */
  function brancherLeSelecteur(fenetre) {
    fenetre.document.addEventListener('click', (evenement) => {
      const cible = evenement.target;
      if (cible === null || typeof cible.closest !== 'function') {
        return;
      }
      const choix = cible.closest('[data-qui-compte]');
      if (choix !== null) {
        evenement.stopPropagation();
        evenement.preventDefault();
        fenetre.closePop();
        /* Comme tout geste qui écrit : la page est occupée pendant la demande (les tests et le curseur le savent), et une
           erreur du code dit la phrase générique du catalogue, le détail allant à la console. */
        fenetre.occuper(1);
        serveur('connexion.demonstration', { compte: choix.dataset.quiCompte }).then((reponse) => {
          if (reponse.ok) {
            fenetre.nouvelleSessionDeLEcran();
            fenetre.closeModal();
            fenetre.render();
            fenetre.toast(echapper(Messages.texte('demonstration.qui_regarde.maintenant', { nom: choix.dataset.quiNom }) + ' · ' + choix.dataset.quiRole), 'ok');
          } else {
            fenetre.toast(Messages.texte(reponse.refus.cle_message, reponse.refus.parametres), 'warn');
          }
        }).catch((erreur) => {
          fenetre.console.error('PILIQI (démonstration) : erreur d’un geste', erreur);
          fenetre.toast(echapper(Messages.texte('refus.base.structure', {})), 'warn');
        }).finally(() => fenetre.occuper(-1));
        return;
      }
      const ouvrir = cible.closest('[data-a="who"]');
      if (ouvrir !== null) {
        evenement.stopPropagation();
        fenetre.closePop();
        fenetre.openPop(contenuDuSelecteur(), ouvrir, 'wide');
      }
    }, true);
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

  /** L'accès des tests (mode test seulement) : connecter, aller, compteur, horloge, panne du répertoire, lire sans portée. */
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
      /** Le répertoire Sirene simulé : muet (true, une panne) ou qui répond de nouveau (false). */
      repertoire: Object.freeze({
        panne: (muet) => Services.insee.panne(muet),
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
        Services.autoriserLeModeTest();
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
      if (fenetre.document !== undefined && fenetre.document !== null) {
        brancherLeSelecteur(fenetre);
      }
      return Persistance.ouvrir({
        indexedDB: fenetre.indexedDB === undefined ? null : fenetre.indexedDB,
        IDBKeyRange: fenetre.IDBKeyRange === undefined ? null : fenetre.IDBKeyRange,
        fabrique,
        secretNeuf: () => (modeTest ? SECRET_DES_TESTS : secretDuNavigateur(fenetre)),
        fictives: (secret) => {
          const lignes = FICTIF.generer(jourAncre, secret);
          secretDuJeu = secret;
          return lignes;
        },
        versionSchema: SCHEMA.version,
        empreinteDonnees,
        jourAncre,
        ancreHorloge: ancre,
      }).then((ouverture) => {
        Onglets.brancher({ BroadcastChannel: fenetre.BroadcastChannel, document: fenetre.document });
        etat = Object.freeze({ demarre: true, mode_test: modeTest, ouverture, erreur: null });
        montrerLeBandeau(fenetre, ouverture.bandeau);
        /* Une page sans session s'ouvre sur le propriétaire de Maison Ferrand : « Qui regarde » en choisit un autre. */
        const arrivee = Session.courante().compte === null ? compteDuJeuDeDepart(COMPTE_D_ARRIVEE) : null;
        return arrivee === null ? etat : serveur('connexion.demonstration', { compte: arrivee }).then(() => etat);
      }, (erreur) => {
        etat = Object.freeze({ demarre: true, mode_test: modeTest, ouverture: null, erreur });
        return etat;
      });
    } catch (erreur) {
      etat = Object.freeze({ demarre: true, mode_test: modeTest, ouverture: null, erreur });
      return Promise.resolve(etat);
    }
  }

  /** « Réinitialiser » (plan, 1.13) : vide la base et la remet aux données fictives ; l'écran reconnecte ensuite le compte d'arrivée. */
  function reinitialiser() {
    return Persistance.reinitialiser().then(() => undefined);
  }

  return Object.freeze({
    comptes,
    compteDe,
    cleDuJeuDeDepart,
    compteDuJeuDeDepart,
    reinitialiser,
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
