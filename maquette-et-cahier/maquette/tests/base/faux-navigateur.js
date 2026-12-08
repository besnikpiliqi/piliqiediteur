/* Un faux navigateur pour les tests Node de l'enregistrement et des onglets (plan, 1.13 et 1.14) : IndexedDB,
   IDBKeyRange, BroadcastChannel et document, réduits à ce que base/persistance.js et base/onglets.js utilisent, avec
   la sémantique du navigateur qui compte pour eux :
   - les requêtes d'une transaction se traitent une à une, chacune dans une tâche à part ; une transaction est active
     pendant le rappel de sa requête, et se valide d'elle-même quand plus aucune requête n'attend (oncomplete) ;
   - deux transactions ne se chevauchent jamais : elles s'exécutent dans l'ordre de leur création (plus strict que le
     navigateur, qui ne sérialise que les transactions d'écriture sur les mêmes compartiments ; c'est ce que D4 exige) ;
   - abort() remet les compartiments comme au début de la transaction et appelle onabort ; une écriture refusée pour
     quota abandonne la transaction avec l'erreur QuotaExceededError ;
   - les valeurs se copient (structuredClone), à l'écriture comme à la lecture ;
   - les clés se comparent comme dans IndexedDB : nombre < texte < tableau, tableaux élément par élément.
   La même fabrique sert à plusieurs pages : c'est le disque partagé de deux onglets, et d'une page rechargée.
   Ce fichier n'est pas un test. */
'use strict';

const RANG_DU_TYPE = (cle) => {
  if (typeof cle === 'number') {
    return 1;
  }
  if (typeof cle === 'string') {
    return 2;
  }
  if (Array.isArray(cle)) {
    return 3;
  }
  throw new Error(`clé IndexedDB invalide : ${String(cle)}`);
};

/** La comparaison des clés d'IndexedDB. */
function comparerLesCles(a, b) {
  const rangA = RANG_DU_TYPE(a);
  const rangB = RANG_DU_TYPE(b);
  if (rangA !== rangB) {
    return rangA - rangB;
  }
  if (rangA === 3) {
    for (let i = 0; i < Math.min(a.length, b.length); i += 1) {
      const ordre = comparerLesCles(a[i], b[i]);
      if (ordre !== 0) {
        return ordre;
      }
    }
    return a.length - b.length;
  }
  if (a === b) {
    return 0;
  }
  return a < b ? -1 : 1;
}

class FauxIDBKeyRange {
  constructor(bas, haut, basOuvert, hautOuvert) {
    this.lower = bas;
    this.upper = haut;
    this.lowerOpen = basOuvert;
    this.upperOpen = hautOuvert;
  }

  static bound(bas, haut, basOuvert = false, hautOuvert = false) {
    return new FauxIDBKeyRange(bas, haut, basOuvert, hautOuvert);
  }

  static upperBound(haut, ouvert = false) {
    return new FauxIDBKeyRange(undefined, haut, false, ouvert);
  }

  static lowerBound(bas, ouvert = false) {
    return new FauxIDBKeyRange(bas, undefined, ouvert, false);
  }

  static only(cle) {
    return new FauxIDBKeyRange(cle, cle, false, false);
  }

  includes(cle) {
    if (this.lower !== undefined) {
      const ordre = comparerLesCles(cle, this.lower);
      if (ordre < 0 || (ordre === 0 && this.lowerOpen)) {
        return false;
      }
    }
    if (this.upper !== undefined) {
      const ordre = comparerLesCles(cle, this.upper);
      if (ordre > 0 || (ordre === 0 && this.upperOpen)) {
        return false;
      }
    }
    return true;
  }
}

function estUnIntervalle(valeur) {
  return valeur !== null && typeof valeur === 'object' && typeof valeur.includes === 'function' && 'lowerOpen' in valeur;
}

/** Une erreur nommée, comme une DOMException. */
function erreurNommee(nom) {
  const erreur = new Error(nom);
  erreur.name = nom;
  return erreur;
}

/** Un compartiment : des entrées triées par clé, chacune [clé, valeur copiée]. */
class Compartiment {
  constructor() {
    this.entrees = new Map();
  }

  cles() {
    return [...this.entrees.values()].map(([cle]) => cle).sort(comparerLesCles);
  }

  copie() {
    const copie = new Compartiment();
    this.entrees.forEach((entree, texte) => copie.entrees.set(texte, entree));
    return copie;
  }
}

function texteDeCle(cle) {
  RANG_DU_TYPE(cle);
  return JSON.stringify(cle);
}

/**
 * La fabrique d'un faux IndexedDB : { indexedDB, IDBKeyRange, bases, regler }. `regler` change son comportement :
 * ouverture: 'normale' | 'leve' | 'erreur' ; quota: nombre d'écritures encore permises (null : sans limite) ;
 * lecture: 'normale' | 'leve' (une transaction en lecture seule, celle du rattrapage, lève à sa création).
 */
function fauxIndexedDB() {
  const bases = new Map();
  const reglages = { ouverture: 'normale', quota: null, lecture: 'normale' };
  const file = [];
  let enCours = null;

  function suivante() {
    if (enCours !== null || file.length === 0) {
      return;
    }
    enCours = file.shift();
    enCours.demarrer();
  }

  class Requete {
    constructor(transaction, travail) {
      this.transaction = transaction;
      this.travail = travail;
      this.result = undefined;
      this.error = null;
      this.onsuccess = null;
      this.onerror = null;
    }
  }

  class Transaction {
    constructor(base, noms, mode) {
      this.base = base;
      this.noms = noms;
      this.mode = mode;
      this.requetes = [];
      this.etat = 'en_attente';
      this.error = null;
      this.oncomplete = null;
      this.onabort = null;
      this.onerror = null;
      this.instantane = null;
    }

    objectStore(nom) {
      if (!this.noms.includes(nom)) {
        throw erreurNommee('NotFoundError');
      }
      return new FauxObjectStore(this, nom);
    }

    ajouter(travail) {
      if (this.etat === 'finie' || this.etat === 'abandonnee') {
        throw erreurNommee('TransactionInactiveError');
      }
      const requete = new Requete(this, travail);
      this.requetes.push(requete);
      return requete;
    }

    demarrer() {
      this.etat = 'active';
      this.instantane = new Map(this.noms.map((nom) => [nom, this.base.compartiments.get(nom).copie()]));
      setImmediate(() => this.traiter());
    }

    traiter() {
      if (this.etat !== 'active') {
        return;
      }
      if (this.requetes.length === 0) {
        this.etat = 'finie';
        enCours = null;
        if (typeof this.oncomplete === 'function') {
          this.oncomplete({ target: this });
        }
        suivante();
        return;
      }
      const requete = this.requetes.shift();
      try {
        requete.result = requete.travail();
      } catch (erreur) {
        requete.error = erreur;
        if (typeof requete.onerror === 'function') {
          requete.onerror({ target: requete });
        }
        this.abandonner(erreur);
        return;
      }
      if (typeof requete.onsuccess === 'function') {
        requete.onsuccess({ target: requete });
      }
      setImmediate(() => this.traiter());
    }

    abandonner(erreur) {
      if (this.etat === 'finie' || this.etat === 'abandonnee') {
        return;
      }
      const etaitActive = this.etat === 'active';
      this.etat = 'abandonnee';
      this.error = erreur;
      this.requetes = [];
      if (etaitActive) {
        this.instantane.forEach((copie, nom) => this.base.compartiments.set(nom, copie));
        enCours = null;
      } else {
        const rang = file.indexOf(this);
        if (rang >= 0) {
          file.splice(rang, 1);
        }
      }
      setImmediate(() => {
        if (typeof this.onabort === 'function') {
          this.onabort({ target: this });
        }
        suivante();
      });
    }

    abort() {
      this.abandonner(null);
    }
  }

  class FauxObjectStore {
    constructor(transaction, nom) {
      this.transaction = transaction;
      this.nom = nom;
    }

    compartiment() {
      return this.transaction.base.compartiments.get(this.nom);
    }

    ecriture() {
      if (this.transaction.mode !== 'readwrite') {
        throw erreurNommee('ReadOnlyError');
      }
    }

    get(cle) {
      return this.transaction.ajouter(() => {
        const entree = this.compartiment().entrees.get(texteDeCle(cle));
        return entree === undefined ? undefined : structuredClone(entree[1]);
      });
    }

    getAll(intervalle) {
      return this.transaction.ajouter(() => {
        const compartiment = this.compartiment();
        return compartiment.cles()
          .filter((cle) => intervalle === undefined || (estUnIntervalle(intervalle) ? intervalle.includes(cle) : comparerLesCles(cle, intervalle) === 0))
          .map((cle) => structuredClone(compartiment.entrees.get(texteDeCle(cle))[1]));
      });
    }

    put(valeur, cle) {
      this.ecriture();
      const copie = structuredClone(valeur);
      return this.transaction.ajouter(() => {
        if (reglages.quota !== null) {
          if (reglages.quota <= 0) {
            throw erreurNommee('QuotaExceededError');
          }
          reglages.quota -= 1;
        }
        this.compartiment().entrees.set(texteDeCle(cle), [structuredClone(cle), copie]);
        return cle;
      });
    }

    delete(cleOuIntervalle) {
      this.ecriture();
      return this.transaction.ajouter(() => {
        const compartiment = this.compartiment();
        compartiment.cles().filter((cle) => (estUnIntervalle(cleOuIntervalle) ? cleOuIntervalle.includes(cle) : comparerLesCles(cle, cleOuIntervalle) === 0))
          .forEach((cle) => compartiment.entrees.delete(texteDeCle(cle)));
        return undefined;
      });
    }

    clear() {
      this.ecriture();
      return this.transaction.ajouter(() => {
        this.compartiment().entrees.clear();
        return undefined;
      });
    }
  }

  class FauxIDBDatabase {
    constructor(base) {
      this.base = base;
      this.onversionchange = null;
      this.objectStoreNames = { contains: (nom) => base.compartiments.has(nom) };
    }

    createObjectStore(nom) {
      this.base.compartiments.set(nom, new Compartiment());
    }

    transaction(noms, mode = 'readonly') {
      if (mode === 'readonly' && reglages.lecture === 'leve') {
        throw erreurNommee('InvalidStateError');
      }
      const liste = Array.isArray(noms) ? [...noms] : [noms];
      liste.forEach((nom) => {
        if (!this.base.compartiments.has(nom)) {
          throw erreurNommee('NotFoundError');
        }
      });
      const transaction = new Transaction(this.base, liste, mode);
      file.push(transaction);
      setImmediate(suivante);
      return transaction;
    }

    close() {
      this.base.fermetures += 1;
    }
  }

  const indexedDB = {
    open(nom, version) {
      if (reglages.ouverture === 'leve') {
        throw erreurNommee('SecurityError');
      }
      const requete = { result: undefined, error: null, onsuccess: null, onerror: null, onupgradeneeded: null, onblocked: null };
      setImmediate(() => {
        if (reglages.ouverture === 'erreur') {
          requete.error = erreurNommee('UnknownError');
          if (typeof requete.onerror === 'function') {
            requete.onerror({ target: requete });
          }
          return;
        }
        if (!bases.has(nom)) {
          bases.set(nom, { version: 0, compartiments: new Map(), fermetures: 0 });
        }
        const base = bases.get(nom);
        const db = new FauxIDBDatabase(base);
        requete.result = db;
        if (base.version < version) {
          base.version = version;
          if (typeof requete.onupgradeneeded === 'function') {
            requete.onupgradeneeded({ target: requete });
          }
        }
        if (typeof requete.onsuccess === 'function') {
          requete.onsuccess({ target: requete });
        }
      });
      return requete;
    },
  };

  /** Le contenu d'un compartiment, en [clé, valeur], trié par clé (pour les tests). */
  function contenu(nomDeLaBase, compartiment) {
    const base = bases.get(nomDeLaBase);
    if (base === undefined || !base.compartiments.has(compartiment)) {
      return [];
    }
    const lu = base.compartiments.get(compartiment);
    return lu.cles().map((cle) => structuredClone(lu.entrees.get(texteDeCle(cle))));
  }

  /** Écrit une valeur directement sur le disque, hors de toute transaction (pour fabriquer un disque abîmé). */
  function ecrireDirectement(nomDeLaBase, compartiment, cle, valeur) {
    bases.get(nomDeLaBase).compartiments.get(compartiment).entrees.set(texteDeCle(cle), [structuredClone(cle), structuredClone(valeur)]);
  }

  /** Efface une entrée directement du disque, hors de toute transaction (pour fabriquer un trou dans le journal). */
  function effacerDirectement(nomDeLaBase, compartiment, cle) {
    if (!bases.get(nomDeLaBase).compartiments.get(compartiment).entrees.delete(texteDeCle(cle))) {
      throw new Error(`aucune entrée ${JSON.stringify(cle)} dans ${compartiment}`);
    }
  }

  return {
    indexedDB,
    IDBKeyRange: FauxIDBKeyRange,
    bases,
    regler(nouveaux) {
      Object.assign(reglages, nouveaux);
    },
    contenu,
    ecrireDirectement,
    effacerDirectement,
  };
}

/**
 * Un faux BroadcastChannel : les canaux du même nom, créés par la même fabrique, se parlent (deux onglets) ; un
 * message part dans une tâche à part, copié, vers tous les autres canaux de ce nom.
 */
function fauxBroadcastChannel() {
  const canaux = new Set();
  const envoyes = [];
  class FauxCanal {
    constructor(nom) {
      this.name = nom;
      this.onmessage = null;
      canaux.add(this);
    }

    postMessage(donnees) {
      const copie = structuredClone(donnees);
      envoyes.push({ nom: this.name, donnees: copie });
      [...canaux].filter((canal) => canal !== this && canal.name === this.name).forEach((canal) => {
        setImmediate(() => {
          if (typeof canal.onmessage === 'function') {
            canal.onmessage({ data: structuredClone(copie) });
          }
        });
      });
    }

    close() {
      canaux.delete(this);
    }
  }
  return { BroadcastChannel: FauxCanal, envoyes };
}

/** Un faux document : son état de visibilité et ses écouteurs de visibilitychange. */
function fauxDocument() {
  const ecouteurs = [];
  const document = {
    visibilityState: 'visible',
    addEventListener(type, ecouteur) {
      if (type === 'visibilitychange') {
        ecouteurs.push(ecouteur);
      }
    },
  };
  return {
    document,
    changerDeVisibilite(etat) {
      document.visibilityState = etat;
      ecouteurs.forEach((ecouteur) => ecouteur({ type: 'visibilitychange' }));
    },
  };
}

/** Attend que toutes les tâches en attente soient passées (les transactions et les messages en cours). */
async function laisserPasser(fois = 50) {
  for (let i = 0; i < fois; i += 1) {
    // eslint-disable-next-line no-await-in-loop
    await new Promise((resoudre) => setImmediate(resoudre));
  }
}

module.exports = { fauxIndexedDB, fauxBroadcastChannel, fauxDocument, comparerLesCles, FauxIDBKeyRange, laisserPasser };
