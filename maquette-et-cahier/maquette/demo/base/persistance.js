/* L'enregistrement dans IndexedDB (plan, 1.13 et 1.14 ; D4, D5).

   Base IndexedDB piliqi-demonstration, version 1, trois compartiments :
   - meta, une seule entrée de clé « etat » : version_schema, empreinte_donnees, jour_ancre, ancre_horloge, n (nombre de
     transactions validées), compteurs (dernier id de chaque table, et le compteur des tirages), generation (numéro
     de la remise à zéro, qui dit à un autre onglet qu'il doit tout relire) et secret (64 chiffres hexadécimaux, tiré
     une fois par le navigateur et gardé, même par « Réinitialiser » : la graine des uuid et des identifiants de
     connexion ; les tests le fixent) ;
   - lignes, clé [table, clé primaire de la ligne en JSON canonique] (une clé primaire peut être composée) : la
     surcouche, c'est-à-dire les seules lignes écrites depuis la remise à zéro, { table, cleTexte, n, rang, ligne }, ou
     { …, supprimee: true }, ou, pour une table vidée, { …, videe: true } sous la clé [table, marque du vidage] ;
   - journal, clé n : les changements de la transaction n ; seules les mille dernières se gardent.

   Les lignes fictives se génèrent pour le secret (fictives(secret)) : leurs uuid en sont tirés (espace de tirages
   « fictif », FICTIF.generer), jamais de leur id ; les lignes écrites ensuite reçoivent les leurs du moteur (espace
   « moteur », compteur des tirages). À l'ouverture, le moteur reçoit les lignes fictives, puis la surcouche par-dessus, dans l'ordre de ses transactions,
   en un seul chargement sans déclencheurs, puis les compteurs (jamais en arrière). Une version du schéma ou une
   empreinte des données qui diffère remet tout à zéro, et le dit (remise_a_zero : 'version') ; une surcouche qui ne se
   charge plus aussi ('illisible').

   Chaque geste écrit dans une transaction IndexedDB d'écriture sur les trois compartiments, qui sert de verrou entre
   les onglets (D4) : dans son premier rappel, elle lit meta, rattrape les transactions des autres onglets (journal, ou
   relecture complète après une remise à zéro, un trou ou un retard de plus de mille), prépare la transaction du moteur
   sans la valider, écrit ses changements, n + 1 et les compteurs ; le moteur ne la valide qu'à la fin de la transaction
   IndexedDB (oncomplete), et la jette si elle échoue : mémoire et disque ne divergent jamais. Quota dépassé :
   refus.base.quota, rien n'a changé. Sans IndexedDB (navigation privée, données bloquées, cadre sans origine), la
   maquette marche en mémoire seule et le dit (mode 'memoire' : le bandeau affiche demonstration.memoire_seule).

   Ce fichier ne touche ni au DOM ni à window : IndexedDB et IDBKeyRange lui sont donnés par le démarrage de la page
   (ou par un test). */
const Persistance = (() => {
  'use strict';

  const NOM = 'piliqi-demonstration';
  const VERSION = 1;
  const COMPARTIMENTS = Object.freeze(['meta', 'lignes', 'journal']);
  const ENTREES_DU_JOURNAL = 1000;
  const MARQUE_DU_VIDAGE = '\u0000vidage';
  const BANDEAU_DE_LA_REMISE = Object.freeze({
    version: 'demonstration.remise_a_zero.version',
    illisible: 'demonstration.remise_a_zero.illisible',
  });

  let etat = null;
  let annonce = null;
  const SECRET = /^[0-9a-f]{64}$/u;

  function secretValide(secret) {
    return typeof secret === 'string' && SECRET.test(secret);
  }

  /** Le secret du jeu de données : celui de l'état, sinon un secret neuf, tiré par la page (ou fixé par un test). */
  function secretDeLEtat() {
    if (etat.secret === null) {
      const neuf = etat.secretNeuf();
      if (!secretValide(neuf)) {
        throw technique('secretNeuf() rend 64 chiffres hexadécimaux');
      }
      etat.secret = neuf;
    }
    return etat.secret;
  }

  /** Les lignes fictives du secret : générées une fois par secret (fictives(secret)), puis gardées. */
  function lignesFictivesDu(secret) {
    if (etat.fictivesDuSecret !== null && etat.fictivesDuSecret.secret === secret) {
      return etat.fictivesDuSecret.lignes;
    }
    const lignes = etat.fictives(secret);
    if (!Array.isArray(lignes)) {
      throw technique('fictives(secret) rend la liste des [table, lignes]');
    }
    etat.fictivesDuSecret = { secret, lignes };
    return lignes;
  }

  function technique(texte, detail = {}) {
    return new ErreurTechnique(`Persistance : ${texte}`, { motif: 'persistance', ...detail });
  }

  function colonnesDeLaCle(table) {
    const definition = SCHEMA.tables[table];
    if (definition === undefined) {
      throw technique(`table inconnue ${table}`);
    }
    return definition.unicites.find((unicite) => unicite.nom === `${table}_pkey`).colonnes;
  }

  /** La clé d'une ligne en texte canonique : la même pour la ligne fictive et pour son changement. */
  function cleTexte(cle) {
    return Empreinte.json(cle);
  }

  function cleDeLaLigne(table, ligne) {
    const colonnes = colonnesDeLaCle(table);
    if (colonnes.length === 1) {
      return ligne[colonnes[0]];
    }
    return Object.fromEntries(colonnes.map((colonne) => [colonne, ligne[colonne]]));
  }

  /** Les compteurs d'un moteur, avancés jusqu'aux compteurs enregistrés quand ceux-ci sont plus loin. */
  function fusionnerLesCompteurs(enregistres, actuels) {
    const fusion = {};
    Object.keys(actuels).forEach((table) => {
      const valeur = enregistres !== null && typeof enregistres === 'object' && Number.isSafeInteger(enregistres[table]) ? enregistres[table] : 0;
      fusion[table] = Math.max(actuels[table], valeur);
    });
    return fusion;
  }

  /**
   * La surcouche appliquée aux lignes fictives : la liste [table, lignes] à charger. Pure : elle ne lit qu'eux, et
   * sert aussi aux tests (rejouer un journal sur un moteur neuf).
   */
  function fusionner(lignesFictives, surcouche) {
    const parTable = new Map();
    const tableDe = (table) => {
      if (!parTable.has(table)) {
        parTable.set(table, new Map());
      }
      return parTable.get(table);
    };
    lignesFictives.forEach(([table, lignes]) => {
      const lignesDeLaTable = tableDe(table);
      lignes.forEach((ligne) => lignesDeLaTable.set(cleTexte(cleDeLaLigne(table, ligne)), ligne));
    });
    [...surcouche].sort((a, b) => a.n - b.n || a.rang - b.rang).forEach((entree) => {
      if (entree.videe === true) {
        parTable.set(entree.table, new Map());
      } else if (entree.supprimee === true) {
        tableDe(entree.table).delete(entree.cleTexte);
      } else {
        tableDe(entree.table).set(entree.cleTexte, entree.ligne);
      }
    });
    return [...parTable.entries()].map(([table, lignes]) => [table, [...lignes.values()]]);
  }

  /** Les entrées de la surcouche que les changements de la transaction n écrivent, avec leur clé IndexedDB. */
  function entreesDeLaSurcouche(changements, n) {
    return changements.map((changement, rang) => {
      if (changement.type === 'vidage') {
        return { cle: [changement.table, MARQUE_DU_VIDAGE], valeur: { table: changement.table, cleTexte: MARQUE_DU_VIDAGE, n, rang, videe: true } };
      }
      const texte = cleTexte(changement.cle);
      const valeur = changement.type === 'suppression'
        ? { table: changement.table, cleTexte: texte, n, rang, supprimee: true }
        : { table: changement.table, cleTexte: texte, n, rang, ligne: changement.ligne };
      return { cle: [changement.table, texte], valeur };
    });
  }

  /** Un moteur neuf, au secret de l'état : les lignes fictives, la surcouche par-dessus, les compteurs. */
  function construire(surcouche, compteurs) {
    const secret = secretDeLEtat();
    const moteur = etat.fabrique(secret);
    moteur.charger(fusionner(lignesFictivesDu(secret), surcouche));
    moteur.fixerCompteurs(fusionnerLesCompteurs(compteurs, moteur.compteurs()));
    return moteur;
  }

  /**
   * Les compteurs gardés par une remise à zéro : ceux qu'IndexedDB avait et ceux du moteur de l'onglet, le plus loin
   * des deux. Comme une séquence de PostgreSQL, un id n'est jamais redonné, même après « Réinitialiser » : une session
   * gardée par un autre onglet ne retombe jamais sur un autre compte.
   */
  function compteursGardes(precedente) {
    const gardes = {};
    const ajouter = (source) => {
      if (source !== null && typeof source === 'object') {
        Object.entries(source).forEach(([table, valeur]) => {
          if (Number.isSafeInteger(valeur)) {
            gardes[table] = Math.max(gardes[table] === undefined ? 0 : gardes[table], valeur);
          }
        });
      }
    };
    ajouter(precedente === null || precedente === undefined ? null : precedente.compteurs);
    if (__base.estOuverte()) {
      ajouter(__base.moteur().compteurs());
    }
    return gardes;
  }

  function metaNeuve(precedente) {
    if (precedente !== null && precedente !== undefined && secretValide(precedente.secret)) {
      etat.secret = precedente.secret;
    }
    return {
      secret: secretDeLEtat(),
      version_schema: etat.versionSchema,
      empreinte_donnees: etat.empreinteDonnees,
      jour_ancre: etat.jourAncre,
      ancre_horloge: etat.ancreHorloge,
      n: 0,
      compteurs: compteursGardes(precedente),
      generation: precedente !== null && precedente !== undefined && Number.isSafeInteger(precedente.generation) ? precedente.generation + 1 : 1,
    };
  }

  function erreurDeTransaction(transaction) {
    const erreur = transaction.error;
    if (erreur && (erreur.name === 'QuotaExceededError' || erreur.name === 'NS_ERROR_DOM_QUOTA_REACHED')) {
      return new RefusMetier({ cle_message: 'refus.base.quota' });
    }
    return technique('la transaction IndexedDB a échoué', { nom: erreur ? erreur.name : null });
  }

  function transactionSur(sorte) {
    return etat.db.transaction([...COMPARTIMENTS], sorte);
  }

  /** Repasse en mémoire seule : le moteur des lignes fictives seules, la porte en mémoire du serveur. */
  function enMemoire(motif) {
    etat.mode = 'memoire';
    etat.db = null;
    etat.n = 0;
    __base.installer(construire([], {}));
    __base.serveur.porteEnMemoire();
    return Object.freeze({
      mode: 'memoire', remise_a_zero: null, motif_du_repli: motif, bandeau: 'demonstration.memoire_seule', jour_ancre: etat.jourAncre, ancre_horloge: etat.ancreHorloge,
    });
  }

  /**
   * Rattrape, dans la transaction IndexedDB `transaction`, ce que les autres onglets ont validé depuis le n de cet
   * onglet, puis appelle `suite`. Une remise à zéro, un retard incohérent, un trou dans le journal (plus de mille
   * transactions de retard) ou un changement qui ne s'applique pas relisent toute la surcouche.
   */
  function rattraperDans(transaction, meta, suite, echec) {
    const toutRelire = () => {
      transaction.objectStore('lignes').getAll().onsuccess = (evenement) => {
        try {
          if (!secretValide(meta.secret)) {
            throw technique('meta sans secret');
          }
          etat.secret = meta.secret;
          __base.installer(construire(evenement.target.result, meta.compteurs));
          etat.n = meta.n;
          etat.generation = meta.generation;
        } catch (erreur) {
          echec(erreur);
          return;
        }
        suite();
      };
    };
    if (meta.generation !== etat.generation || meta.n < etat.n) {
      toutRelire();
      return;
    }
    if (meta.n === etat.n) {
      suite();
      return;
    }
    transaction.objectStore('journal').getAll(etat.IDBKeyRange.bound(etat.n + 1, meta.n)).onsuccess = (evenement) => {
      const entrees = evenement.target.result;
      if (entrees.length !== meta.n - etat.n || entrees.some((entree, rang) => entree.n !== etat.n + 1 + rang)) {
        toutRelire();
        return;
      }
      try {
        entrees.forEach((entree) => __base.moteur().appliquer(entree.changements));
        __base.moteur().fixerCompteurs(fusionnerLesCompteurs(meta.compteurs, __base.moteur().compteurs()));
        etat.n = meta.n;
      } catch (erreur) {
        toutRelire();
        return;
      }
      suite();
    };
  }

  /**
   * Écrit une transaction du moteur sous le verrou d'IndexedDB : `preparer(moteur)` rend la transaction préparée
   * (moteur.preparer) ; elle ne se valide qu'une fois écrite. Rend { resultat, changements, n } ; n est null quand rien
   * ne s'est écrit (jeton rejoué).
   */
  function ecrireDansIndexedDB(preparer) {
    return new Promise((resoudre, rejeter) => {
      let transaction;
      try {
        transaction = transactionSur('readwrite');
      } catch (erreur) {
        rejeter(technique('transaction impossible', { nom: erreur && erreur.name }));
        return;
      }
      let preparee = null;
      let erreurDuGeste = null;
      let n = null;
      const abandonner = (erreur) => {
        erreurDuGeste = erreur;
        transaction.abort();
      };
      transaction.objectStore('meta').get('etat').onsuccess = (evenement) => {
        const meta = evenement.target.result;
        if (meta === undefined || meta === null) {
          abandonner(technique('meta absente'));
          return;
        }
        rattraperDans(transaction, meta, () => {
          try {
            preparee = preparer(__base.moteur());
          } catch (erreur) {
            abandonner(erreur);
            return;
          }
          if (preparee.changements.length === 0) {
            return;
          }
          n = meta.n + 1;
          const journal = transaction.objectStore('journal');
          journal.put({ n, changements: preparee.changements }, n);
          if (n > ENTREES_DU_JOURNAL) {
            journal.delete(etat.IDBKeyRange.upperBound(n - ENTREES_DU_JOURNAL));
          }
          const lignes = transaction.objectStore('lignes');
          entreesDeLaSurcouche(preparee.changements, n).forEach(({ cle, valeur }) => lignes.put(valeur, cle));
          transaction.objectStore('meta').put({ ...meta, n, compteurs: fusionnerLesCompteurs(meta.compteurs, __base.moteur().compteurs()) }, 'etat');
        }, abandonner);
      };
      transaction.oncomplete = () => {
        if (preparee === null) {
          rejeter(erreurDuGeste || technique('transaction finie sans préparation'));
          return;
        }
        preparee.valider();
        if (n !== null) {
          etat.n = n;
        }
        resoudre({ resultat: preparee.resultat, changements: preparee.changements, n });
      };
      transaction.onabort = () => {
        if (preparee !== null) {
          preparee.jeter();
        }
        rejeter(erreurDuGeste || erreurDeTransaction(transaction));
      };
    });
  }

  /** Rattrape les autres onglets hors de tout geste (annonce reçue, retour sur l'onglet) ; rend le n atteint. */
  function rattraperDepuisIndexedDB() {
    return new Promise((resoudre, rejeter) => {
      let transaction;
      try {
        transaction = transactionSur('readonly');
      } catch (erreur) {
        rejeter(technique('transaction impossible', { nom: erreur && erreur.name }));
        return;
      }
      let erreurDuRattrapage = null;
      transaction.objectStore('meta').get('etat').onsuccess = (evenement) => {
        const meta = evenement.target.result;
        if (meta === undefined || meta === null) {
          erreurDuRattrapage = technique('meta absente');
          return;
        }
        rattraperDans(transaction, meta, () => {}, (erreur) => {
          erreurDuRattrapage = erreur;
        });
      };
      transaction.oncomplete = () => {
        if (erreurDuRattrapage !== null) {
          rejeter(erreurDuRattrapage);
          return;
        }
        resoudre(etat.n);
      };
      transaction.onabort = () => rejeter(erreurDeTransaction(transaction));
    });
  }

  /**
   * Remet IndexedDB à zéro dans une seule transaction d'écriture : lit meta, vide les trois compartiments, écrit une
   * meta neuve (génération suivante) ; installe ensuite le moteur des seules lignes fictives. Rend la meta neuve.
   */
  function remettreAZeroIndexedDB() {
    return new Promise((resoudre, rejeter) => {
      let transaction;
      try {
        transaction = transactionSur('readwrite');
      } catch (erreur) {
        rejeter(technique('transaction impossible', { nom: erreur && erreur.name }));
        return;
      }
      let meta = null;
      transaction.objectStore('meta').get('etat').onsuccess = (evenement) => {
        meta = metaNeuve(evenement.target.result);
        transaction.objectStore('lignes').clear();
        transaction.objectStore('journal').clear();
        transaction.objectStore('meta').put(meta, 'etat');
      };
      transaction.oncomplete = () => {
        try {
          __base.installer(construire([], meta.compteurs));
        } catch (erreur) {
          rejeter(erreur);
          return;
        }
        etat.generation = meta.generation;
        etat.n = 0;
        resoudre(meta);
      };
      transaction.onabort = () => rejeter(erreurDeTransaction(transaction));
    });
  }

  /**
   * La porte de l'enregistrement que le serveur reçoit à l'ouverture (base/serveur.js, étapes 5 à 7) : il est le seul
   * à écrire, dans sa file. Rien d'autre n'écrit : ce fichier n'expose aucune écriture.
   */
  const PORTE_INDEXEDDB = Object.freeze({
    mode: 'indexeddb',
    ecrire: ecrireDansIndexedDB,
    rattraper: rattraperDepuisIndexedDB,
  });

  /** Lit la base IndexedDB (ou la remet à zéro quand le schéma ou les données ont changé), puis installe le moteur. */
  function chargerDepuisIndexedDB(db, resoudre) {
    etat.db = db;
    let transaction;
    try {
      transaction = transactionSur('readwrite');
    } catch (erreur) {
      resoudre(enMemoire('transaction'));
      return;
    }
    let meta = null;
    let remise = null;
    let surcouche = [];
    transaction.objectStore('meta').get('etat').onsuccess = (evenement) => {
      const lue = evenement.target.result;
      if (lue === undefined || lue === null || lue.version_schema !== etat.versionSchema || lue.empreinte_donnees !== etat.empreinteDonnees || !secretValide(lue.secret)) {
        remise = lue === undefined || lue === null ? null : 'version';
        meta = metaNeuve(lue);
        transaction.objectStore('lignes').clear();
        transaction.objectStore('journal').clear();
        transaction.objectStore('meta').put(meta, 'etat');
        return;
      }
      meta = lue;
      etat.secret = lue.secret;
      transaction.objectStore('lignes').getAll().onsuccess = (lecture) => {
        surcouche = lecture.target.result;
      };
    };
    transaction.oncomplete = () => {
      etat.mode = 'indexeddb';
      etat.generation = meta.generation;
      etat.jourAncre = meta.jour_ancre;
      etat.ancreHorloge = meta.ancre_horloge;
      __base.serveur.brancherPorte(PORTE_INDEXEDDB);
      try {
        __base.installer(construire(surcouche, meta.compteurs));
        etat.n = meta.n;
      } catch (erreur) {
        etat.jourAncre = etat.jourAncreDemande;
        etat.ancreHorloge = etat.ancreHorlogeDemandee;
        remettreAZeroIndexedDB().then((neuve) => {
          resoudre(Object.freeze({
            mode: 'indexeddb', remise_a_zero: 'illisible', motif_du_repli: null, bandeau: BANDEAU_DE_LA_REMISE.illisible, jour_ancre: neuve.jour_ancre, ancre_horloge: neuve.ancre_horloge,
          }));
        }, () => resoudre(enMemoire('illisible')));
        return;
      }
      resoudre(Object.freeze({
        mode: 'indexeddb', remise_a_zero: remise, motif_du_repli: null, bandeau: remise === null ? null : BANDEAU_DE_LA_REMISE[remise], jour_ancre: meta.jour_ancre, ancre_horloge: meta.ancre_horloge,
      }));
    };
    transaction.onabort = () => resoudre(enMemoire('lecture'));
  }

  /**
   * Ouvre la base de la page : { indexedDB, IDBKeyRange, fabrique, secretNeuf, fictives, versionSchema,
   * empreinteDonnees, jourAncre, ancreHorloge }. `fabrique(secret)` rend un moteur neuf, vide, qui tire de ce secret ;
   * `secretNeuf()` tire un secret de 64 chiffres hexadécimaux quand IndexedDB n'en garde pas (demonstration.js le tire
   * du hasard du navigateur, un test le fixe) ; `fictives(secret)` rend la liste des [table, lignes] des données
   * fictives, leurs uuid tirés de ce secret. Sans indexedDB, ou s'il échoue, la base s'ouvre en mémoire seule.
   * Rend la promesse de { mode, remise_a_zero, motif_du_repli, bandeau, jour_ancre, ancre_horloge } ; bandeau est
   * la clé du message que le bandeau affiche (mémoire seule, remise à zéro), ou null.
   */
  function ouvrir(options) {
    const {
      indexedDB = null, IDBKeyRange = null, fabrique, secretNeuf, fictives, versionSchema, empreinteDonnees, jourAncre = null, ancreHorloge = null,
    } = options || {};
    if (typeof fabrique !== 'function' || typeof secretNeuf !== 'function' || typeof fictives !== 'function') {
      throw technique('ouvrir reçoit une fabrique de moteur, le tirage d\'un secret neuf et la génération des lignes fictives');
    }
    if (typeof versionSchema !== 'string' || typeof empreinteDonnees !== 'string') {
      throw technique('ouvrir reçoit la version du schéma et l\'empreinte des données');
    }
    if (etat !== null && etat.db !== null) {
      etat.db.close();
    }
    etat = {
      mode: null,
      db: null,
      IDBKeyRange,
      fabrique,
      secretNeuf,
      secret: null,
      fictivesDuSecret: null,
      fictives,
      versionSchema,
      empreinteDonnees,
      jourAncre,
      ancreHorloge,
      jourAncreDemande: jourAncre,
      ancreHorlogeDemandee: ancreHorloge,
      n: 0,
      generation: 0,
    };
    return new Promise((resoudreUneFois) => {
      let resolue = false;
      const resoudre = (valeur) => {
        if (!resolue) {
          resolue = true;
          resoudreUneFois(valeur);
        }
      };
      if (indexedDB === null || IDBKeyRange === null) {
        resoudre(enMemoire('absent'));
        return;
      }
      let requete;
      try {
        requete = indexedDB.open(NOM, VERSION);
      } catch (erreur) {
        resoudre(enMemoire('ouverture'));
        return;
      }
      requete.onupgradeneeded = () => {
        const db = requete.result;
        COMPARTIMENTS.forEach((compartiment) => {
          if (!db.objectStoreNames.contains(compartiment)) {
            db.createObjectStore(compartiment);
          }
        });
      };
      requete.onerror = () => resoudre(enMemoire('ouverture'));
      requete.onblocked = () => resoudre(enMemoire('bloquee'));
      requete.onsuccess = () => {
        if (resolue) {
          requete.result.close();
          return;
        }
        const db = requete.result;
        db.onversionchange = () => db.close();
        try {
          chargerDepuisIndexedDB(db, resoudre);
        } catch (erreur) {
          resoudre(enMemoire('lecture'));
        }
      };
    });
  }

  /**
   * « Réinitialiser » (plan, 1.13) : vide les trois compartiments, remet le moteur aux seules données fictives et
   * l'annonce aux autres onglets, qui voient la nouvelle génération et relisent tout. Passe dans la file du serveur :
   * jamais au milieu d'un geste. Rend { mode, bandeau, jour_ancre, ancre_horloge }.
   */
  function reinitialiser() {
    if (etat === null) {
      return Promise.reject(technique('la base n\'est pas ouverte'));
    }
    return __base.serveur.dansLaFile(() => {
      etat.jourAncre = etat.jourAncreDemande;
      etat.ancreHorloge = etat.ancreHorlogeDemandee;
      if (etat.mode !== 'indexeddb') {
        etat.n = 0;
        __base.installer(construire([], __base.moteur().compteurs()));
        return Object.freeze({ mode: etat.mode, bandeau: 'demonstration.reinitialisee', jour_ancre: etat.jourAncre, ancre_horloge: etat.ancreHorloge });
      }
      return remettreAZeroIndexedDB().then((meta) => {
        if (annonce !== null) {
          annonce(0);
        }
        return Object.freeze({ mode: etat.mode, bandeau: 'demonstration.reinitialisee', jour_ancre: meta.jour_ancre, ancre_horloge: meta.ancre_horloge });
      });
    });
  }

  /** Le mode de l'enregistrement : 'indexeddb', 'memoire', ou null avant l'ouverture. */
  function mode() {
    return etat === null ? null : etat.mode;
  }

  /** Le nombre de transactions validées que cet onglet a vues. */
  function numero() {
    return etat === null ? 0 : etat.n;
  }

  /** Le numéro de la remise à zéro que cet onglet a vue (0 en mémoire seule). */
  function generation() {
    return etat === null ? 0 : etat.generation;
  }

  __base.definir('persistance', Object.freeze({
    fusionner,
    entreesDeLaSurcouche,
    brancherAnnonce(fonction) {
      if (fonction !== null && typeof fonction !== 'function') {
        throw technique('l\'annonce est une fonction');
      }
      annonce = fonction;
    },
  }));

  return Object.freeze({ ouvrir, reinitialiser, mode, numero, generation });
})();
