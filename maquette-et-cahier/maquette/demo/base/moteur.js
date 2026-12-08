/* Le moteur de la base de la maquette (plan, 1.4) : il reproduit ce que fera PostgreSQL 18, règle par règle, dans une
   transaction tout ou rien. Un seul moteur applique toutes les règles de SCHEMA (généré depuis cahier/2) :
   types, nullité, défauts, unicités (partielles et NULLS NOT DISTINCT comprises), clés étrangères simples et composées
   (MATCH SIMPLE, sans aucune cascade), contrôles et déclencheurs.

   Ordre de chaque écriture, celui de PostgreSQL : colonnes connues ; défauts et identité ; type et longueur ;
   déclencheurs « avant » de la table, par ordre alphabétique ; NOT NULL ; contrôles, par ordre alphabétique ;
   unicités, dans l'ordre de SCHEMA ; clés étrangères sortantes, puis entrantes (suppression, changement d'une valeur
   visée). Les déclencheurs différés de la table (base/declencheurs.js) s'inscrivent une fois l'écriture faite, et
   passent à la fin de la transaction, par ordre d'inscription, sur l'état final, avant qu'elle ne soit validée.

   Tout refus d'une règle est un RefusBase qui porte le nom de la règle et la clé refus.<table>.<règle> du catalogue.
   Une erreur qu'aucun geste ne doit atteindre (colonne inconnue, nullité, type, longueur, transaction mal formée) est
   une ErreurTechnique.

   Ce fichier n'utilise ni le DOM ni window, ni l'heure réelle : l'heure vient de l'option `maintenant` de
   Moteur.creer. Seuls base/serveur.js, les actions de base/gestes/ et les tests reçoivent un moteur. */

/** Une règle de la base refuse : `regle` est le nom de l'unicité, de la clé, du contrôle ou du déclencheur. */
class RefusBase extends Error {
  constructor({ regle, table, cle_message, parametres = {} }) {
    super(`${table} : ${regle}${parametres.motif === undefined ? '' : ` (${parametres.motif})`}`);
    this.name = 'RefusBase';
    this.regle = regle;
    this.table = table;
    this.cle_message = cle_message;
    this.parametres = Object.freeze({ ...parametres });
  }
}

/** Une action refuse avant d'écrire. */
class RefusMetier extends Error {
  constructor({ cle_message, parametres = {} }) {
    super(cle_message);
    this.name = 'RefusMetier';
    this.cle_message = cle_message;
    this.parametres = Object.freeze({ ...parametres });
  }
}

/** Une autorisation manque au compte connecté. */
class RefusAutorisation extends Error {
  constructor({ autorisation }) {
    super(`autorisation manquante : ${autorisation}`);
    this.name = 'RefusAutorisation';
    this.autorisation = autorisation;
  }
}

/** La donnée n'existe pas ou n'est pas dans la portée : une seule réponse pour les deux. */
class Introuvable extends Error {
  constructor() {
    super('introuvable');
    this.name = 'Introuvable';
  }
}

/** Un défaut de la maquette, jamais montré tel quel au visiteur (plan, 1.10). */
class ErreurTechnique extends Error {
  constructor(texte, detail = {}) {
    super(texte);
    this.name = 'ErreurTechnique';
    this.detail = Object.freeze({ ...detail });
  }
}

const Moteur = (() => {
  'use strict';

  const BORNES = {
    smallint: [-32768, 32767],
    integer: [-2147483648, 2147483647],
    bigint: [-Number.MAX_SAFE_INTEGER, Number.MAX_SAFE_INTEGER],
    identite: [-Number.MAX_SAFE_INTEGER, Number.MAX_SAFE_INTEGER],
  };
  const UUID = /^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$/;
  const SORTES_DE_CHANGEMENT = ['insertion', 'modification', 'suppression', 'vidage'];
  /* La clé du compteur des tirages parmi les compteurs : jamais un nom de table (un nom de table commence par une lettre). */
  const TIRAGES = '@tirages';

  function technique(texte, detail) {
    return new ErreurTechnique(texte, detail);
  }

  function canon(valeurs) {
    return JSON.stringify(valeurs);
  }

  /** Un objet littéral (ou sans prototype), d'où qu'il vienne : un test Node le passe depuis un autre contexte vm. */
  function estObjetSimple(valeur) {
    if (valeur === null || typeof valeur !== 'object' || Array.isArray(valeur)) {
      return false;
    }
    const prototype = Object.getPrototypeOf(valeur);
    return prototype === null || (Object.getPrototypeOf(prototype) === null && Object.prototype.toString.call(valeur) === '[object Object]');
  }

  /* ---------- Valeurs ---------- */

  /** Copie gelée d'une valeur JSON ; refuse ce que PostgreSQL refuserait (\u0000, nombre non fini) ou ce qui n'est pas du JSON. */
  function copierJson(valeur, ou) {
    if (valeur === null || typeof valeur === 'boolean') {
      return valeur;
    }
    if (typeof valeur === 'string') {
      if (valeur.includes('\u0000')) {
        throw technique(`${ou} : le caractère nul est refusé dans un JSON`, { motif: 'type' });
      }
      return valeur;
    }
    if (typeof valeur === 'number') {
      if (!Number.isFinite(valeur)) {
        throw technique(`${ou} : nombre non fini dans un JSON`, { motif: 'type' });
      }
      return valeur;
    }
    if (Array.isArray(valeur)) {
      return Object.freeze(valeur.map((element) => copierJson(element, ou)));
    }
    if (estObjetSimple(valeur)) {
      const copie = {};
      Object.keys(valeur).forEach((cle) => {
        if (cle.includes('\u0000')) {
          throw technique(`${ou} : le caractère nul est refusé dans un JSON`, { motif: 'type' });
        }
        copie[cle] = copierJson(valeur[cle], ou);
      });
      return Object.freeze(copie);
    }
    throw technique(`${ou} : valeur qui n'est pas du JSON`, { motif: 'type' });
  }

  /** Normalise une valeur selon le type de sa colonne, comme PostgreSQL la stockerait ; null reste null. */
  function normaliser(table, nom, colonne, valeur) {
    const ou = `${table}.${nom}`;
    const detail = (motif) => ({ table, colonne: nom, motif });
    if (valeur === undefined) {
      throw technique(`${ou} : valeur indéfinie`, detail('indefinie'));
    }
    if (valeur === null) {
      return null;
    }
    switch (colonne.type) {
      case 'identite':
      case 'bigint':
      case 'integer':
      case 'smallint': {
        const [minimum, maximum] = BORNES[colonne.type];
        if (!Number.isSafeInteger(valeur) || valeur < minimum || valeur > maximum) {
          throw technique(`${ou} : un entier ${colonne.type} est attendu`, detail('type'));
        }
        return valeur;
      }
      case 'boolean':
        if (typeof valeur !== 'boolean') {
          throw technique(`${ou} : un booléen est attendu`, detail('type'));
        }
        return valeur;
      case 'date':
        if (!SqlPredicat.dateValide(valeur)) {
          throw technique(`${ou} : une date AAAA-MM-JJ est attendue`, detail('type'));
        }
        return valeur;
      case 'timestamptz': {
        const instant = SqlPredicat.instantCanonique(valeur);
        if (instant === null) {
          throw technique(`${ou} : un instant ISO 8601 en UTC, finissant par Z, est attendu`, detail('type'));
        }
        return instant;
      }
      case 'uuid':
        if (typeof valeur !== 'string' || !UUID.test(valeur)) {
          throw technique(`${ou} : un uuid est attendu`, detail('type'));
        }
        return valeur.toLowerCase();
      case 'json':
      case 'jsonb':
        return copierJson(valeur, ou);
      case 'text':
      case 'varchar':
      case 'char': {
        if (typeof valeur !== 'string') {
          throw technique(`${ou} : un texte est attendu`, detail('type'));
        }
        if (valeur.includes('\u0000')) {
          throw technique(`${ou} : le caractère nul est refusé`, detail('type'));
        }
        let texte = colonne.type === 'char' ? valeur.replace(/ +$/u, '') : valeur;
        if (colonne.longueur !== undefined) {
          const caracteres = Array.from(texte);
          if (caracteres.length > colonne.longueur) {
            if (caracteres.slice(colonne.longueur).every((caractere) => caractere === ' ')) {
              texte = caracteres.slice(0, colonne.longueur).join('');
            } else {
              throw technique(`${ou} : plus de ${colonne.longueur} caractères`, detail('longueur'));
            }
          }
        }
        return texte;
      }
      default:
        throw technique(`${ou} : type de colonne inconnu ${colonne.type}`, detail('type'));
    }
  }

  /* ---------- Schéma compilé ---------- */

  function compilerTable(schema, nom, definition) {
    const colonnes = Object.keys(definition.colonnes);
    const pkey = definition.unicites[0];
    if (pkey === undefined || pkey.nom !== `${nom}_pkey` || pkey.ou !== null || pkey.colonnes.some((c) => typeof c !== 'string')) {
      throw technique(`${nom} : la première unicité de SCHEMA est sa clé primaire`);
    }
    const identites = colonnes.filter((colonne) => definition.colonnes[colonne].type === 'identite');
    const compiler = (sql, quoi) => {
      try {
        return SqlPredicat.compiler(sql, definition.colonnes);
      } catch (erreur) {
        throw technique(`${nom}, ${quoi} : ${erreur.message}`);
      }
    };
    const unicites = definition.unicites.map((unicite) => Object.freeze({
      nom: unicite.nom,
      colonnes: unicite.colonnes.map((c) => (typeof c === 'string' ? c : c.colonne)),
      arbre: unicite.ou === null ? null : compiler(unicite.ou, unicite.nom),
      nulsDistincts: unicite.nuls_distincts !== false,
    }));
    const controles = definition.controles
      .map((controle) => Object.freeze({ nom: controle.nom, arbre: compiler(controle.sql, controle.nom) }))
      .sort((a, b) => (a.nom < b.nom ? -1 : 1));
    const cles = definition.cles.map((cle) => {
      if (cle.suppression === 'cascade') {
        throw technique(`${nom} : la clé ${cle.nom} est en cascade ; le moteur n'en code aucune (RG-BD-07)`);
      }
      const cible = schema.tables[cle.table];
      if (cible === undefined) {
        throw technique(`${cle.nom} vise une table absente de SCHEMA : ${cle.table}`);
      }
      const uniciteCible = cible.unicites.find((unicite) => unicite.ou === null && unicite.colonnes.length === cle.vers.length
        && unicite.colonnes.every((c) => typeof c === 'string' && cle.vers.includes(c)));
      if (uniciteCible === undefined) {
        throw technique(`${cle.nom} ne vise ni la clé primaire ni une unicité de ${cle.table}`);
      }
      return Object.freeze({
        nom: cle.nom,
        source: nom,
        colonnes: Object.freeze([...cle.colonnes]),
        table: cle.table,
        vers: Object.freeze([...cle.vers]),
        uniciteCible: uniciteCible.nom,
        colonnesCibles: Object.freeze([...uniciteCible.colonnes]),
        positions: Object.freeze(uniciteCible.colonnes.map((colonne) => cle.vers.indexOf(colonne))),
      });
    });
    const declencheurs = { insertion: [], modification: [], suppression: [], vidage: [] };
    const differes = { insertion: [], modification: [], suppression: [], vidage: [] };
    definition.declencheurs.forEach((nomDuDeclencheur) => {
      let resolu;
      try {
        resolu = DECLENCHEURS.resoudre(nom, nomDuDeclencheur, definition);
      } catch (erreur) {
        throw technique(erreur.message);
      }
      resolu.moments.forEach((moment) => (resolu.differe ? differes : declencheurs)[moment].push(resolu));
    });
    [...Object.values(declencheurs), ...Object.values(differes)].forEach((liste) => liste.sort((a, b) => (a.nom < b.nom ? -1 : 1)));
    const figer = (parMoment) => Object.freeze(Object.fromEntries(Object.entries(parMoment).map(([moment, liste]) => [moment, Object.freeze(liste)])));
    return Object.freeze({
      nom,
      definition,
      colonnes: Object.freeze(colonnes),
      cle: Object.freeze([...pkey.colonnes]),
      identite: identites.length === 1 ? identites[0] : null,
      unicites: Object.freeze(unicites),
      controles: Object.freeze(controles),
      cles: Object.freeze(cles),
      entrantes: [],
      referencee: false,
      declencheurs: figer(declencheurs),
      differes: figer(differes),
    });
  }

  /* ---------- États des tables ---------- */

  function etatVide(compilee) {
    return {
      lignes: new Map(),
      uniques: new Map(compilee.unicites.map((unicite) => [unicite.nom, new Map()])),
      sortantes: new Map(compilee.cles.map((cle) => [cle.nom, new Map()])),
    };
  }

  function clonerEtat(etat) {
    return {
      lignes: new Map(etat.lignes),
      uniques: new Map([...etat.uniques].map(([nom, index]) => [nom, new Map(index)])),
      sortantes: new Map([...etat.sortantes].map(([nom, index]) => [nom, new Map(index)])),
    };
  }

  function clePrimaire(compilee, ligne) {
    return canon(compilee.cle.map((colonne) => ligne[colonne]));
  }

  function clePublique(compilee, ligne) {
    if (compilee.cle.length === 1) {
      return ligne[compilee.cle[0]];
    }
    return Object.freeze(Object.fromEntries(compilee.cle.map((colonne) => [colonne, ligne[colonne]])));
  }

  /** La clé d'une ligne d'unicité, ou null quand l'unicité ne la couvre pas (prédicat pas vrai, ou un NULL distinct). */
  function cleUnique(compilee, unicite, ligne) {
    if (unicite.arbre !== null) {
      let couverte;
      try {
        couverte = SqlPredicat.evaluer(unicite.arbre, ligne);
      } catch (erreur) {
        throw technique(`${compilee.nom}, ${unicite.nom} : ${erreur.message}`);
      }
      if (couverte !== true) {
        return null;
      }
    }
    const valeurs = unicite.colonnes.map((colonne) => ligne[colonne]);
    if (unicite.nulsDistincts && valeurs.some((valeur) => valeur === null)) {
      return null;
    }
    return canon(valeurs);
  }

  /** La valeur visée par une clé étrangère depuis sa ligne source, dans l'ordre de l'unicité visée ; null si une colonne est nulle (MATCH SIMPLE). */
  function cleSortante(cle, ligne) {
    const valeurs = cle.colonnes.map((colonne) => ligne[colonne]);
    if (valeurs.some((valeur) => valeur === null)) {
      return null;
    }
    return canon(cle.positions.map((position) => valeurs[position]));
  }

  /** La valeur qu'une ligne de la table visée offre à une clé étrangère ; null si une colonne visée est nulle. */
  function cleOfferte(cle, ligne) {
    const valeurs = cle.colonnesCibles.map((colonne) => ligne[colonne]);
    return valeurs.some((valeur) => valeur === null) ? null : canon(valeurs);
  }

  function compter(index, cle, pas) {
    const nombre = (index.get(cle) || 0) + pas;
    if (nombre === 0) {
      index.delete(cle);
    } else {
      index.set(cle, nombre);
    }
  }

  function indexerLigne(compilee, etat, ligne, pas) {
    compilee.cles.forEach((cle) => {
      const valeur = cleSortante(cle, ligne);
      if (valeur !== null) {
        compter(etat.sortantes.get(cle.nom), valeur, pas);
      }
    });
  }

  /* ---------- Création ---------- */

  /**
   * Crée un moteur vide pour `schema` (SCHEMA), dont seules les tables `enService` s'écrivent.
   * options.maintenant() rend l'instant courant (ISO, UTC) ; options.tirage(n), facultatif, rend le tirage numéro n
   * (64 chiffres hexadécimaux), tiré d'une graine secrète du jeu de données, jamais de l'id ni de la demande : le
   * moteur en remplit la colonne `uuid` d'une ligne qui n'en donne pas, et les gestes en tirent par tx.tirer() et
   * tx.uuid(). Le compteur des tirages (TIRAGES) avance comme les compteurs d'identité, même après une annulation, et
   * se garde avec eux (IndexedDB). Refuse de démarrer (ErreurTechnique) sur une cascade, un déclencheur sans
   * code, une famille pas encore codée ou un registre qui ne colle pas au schéma.
   */
  function creer(schema, enService, options = {}) {
    if (schema === null || typeof schema !== 'object' || schema.tables === null || typeof schema.tables !== 'object') {
      throw technique('le moteur reçoit SCHEMA');
    }
    if (!Array.isArray(enService) || new Set(enService).size !== enService.length) {
      throw technique('les tables en service sont une liste sans doublon');
    }
    enService.forEach((table) => {
      if (schema.tables[table] === undefined) {
        throw technique(`table en service absente de SCHEMA : ${table}`);
      }
    });
    if (typeof options.maintenant !== 'function') {
      throw technique('le moteur reçoit son horloge : options.maintenant()');
    }
    if (options.tirage !== undefined && typeof options.tirage !== 'function') {
      throw technique('options.tirage est une fonction');
    }
    const ecarts = DECLENCHEURS.ecartsAuSchema(schema);
    if (ecarts.length > 0) {
      throw technique(`registre des déclencheurs : ${ecarts.join(' ; ')}`);
    }

    const compilees = new Map(enService.map((table) => [table, compilerTable(schema, table, schema.tables[table])]));
    compilees.forEach((compilee) => {
      compilee.cles.forEach((cle) => {
        if (compilees.has(cle.table)) {
          compilees.get(cle.table).entrantes.push(cle);
        }
      });
    });
    const referenceesPar = new Map();
    Object.entries(schema.tables).forEach(([source, definition]) => {
      definition.cles.forEach((cle) => {
        if (cle.table !== source) {
          if (!referenceesPar.has(cle.table)) {
            referenceesPar.set(cle.table, []);
          }
          referenceesPar.get(cle.table).push({ nom: cle.nom, source });
        }
      });
    });
    referenceesPar.forEach((liste) => liste.sort((a, b) => (a.nom < b.nom ? -1 : 1)));

    const etats = new Map([...compilees].map(([table, compilee]) => [table, etatVide(compilee)]));
    const compteurs = new Map([...compilees].filter(([, compilee]) => compilee.identite !== null).map(([table]) => [table, 0]));
    if (options.tirage !== undefined) {
      compteurs.set(TIRAGES, 0);
    }
    const caches = new Map();
    let transactionOuverte = false;
    let enAttente = null;

    function compileeDe(table, pourEcrire) {
      if (typeof table !== 'string' || schema.tables[table] === undefined) {
        throw technique(`table inconnue : ${String(table)}`);
      }
      const compilee = compilees.get(table);
      if (compilee === undefined && pourEcrire) {
        throw technique(`table pas encore en service : ${table}`, { table, motif: 'hors_service' });
      }
      return compilee === undefined ? null : compilee;
    }

    /** Le tirage suivant (64 chiffres hexadécimaux) ; sans options.tirage, le moteur ne tire rien. */
    function tirer() {
      if (options.tirage === undefined) {
        throw technique('ce moteur ne tire rien : options.tirage manque', { motif: 'tirage' });
      }
      const numero = compteurs.get(TIRAGES) + 1;
      compteurs.set(TIRAGES, numero);
      const hex = options.tirage(numero);
      if (typeof hex !== 'string' || !/^[0-9a-f]{64}$/u.test(hex)) {
        throw technique('options.tirage(n) rend 64 chiffres hexadécimaux', { motif: 'tirage' });
      }
      return hex;
    }

    /** Un uuid (version 4) tiré par tirer(). */
    function tirerUnUuid() {
      return Empreinte.uuidDuTirage(tirer());
    }

    function horloge() {
      const instant = SqlPredicat.instantCanonique(options.maintenant());
      if (instant === null) {
        throw technique('options.maintenant() ne rend pas un instant ISO 8601 en UTC');
      }
      return instant;
    }

    /** La clé primaire canonique désignée par `cle` : la valeur seule, ou un objet colonne → valeur pour une clé composée. */
    function cleCanonique(compilee, cle) {
      if (compilee.cle.length === 1) {
        const colonne = compilee.cle[0];
        return canon([normaliser(compilee.nom, colonne, compilee.definition.colonnes[colonne], cle)]);
      }
      if (!estObjetSimple(cle) || Object.keys(cle).length !== compilee.cle.length || compilee.cle.some((colonne) => !Object.prototype.hasOwnProperty.call(cle, colonne))) {
        throw technique(`${compilee.nom} : la clé est un objet { ${compilee.cle.join(', ')} }`);
      }
      return canon(compilee.cle.map((colonne) => normaliser(compilee.nom, colonne, compilee.definition.colonnes[colonne], cle[colonne])));
    }

    function filtrer(compilee, etat, filtre) {
      const lignes = [...etat.lignes.values()];
      if (filtre === undefined) {
        return lignes;
      }
      if (typeof filtre === 'function') {
        return lignes.filter((ligne) => filtre(ligne) === true);
      }
      if (!estObjetSimple(filtre)) {
        throw technique(`${compilee.nom} : le filtre est un objet colonne → valeur ou une fonction`);
      }
      const conditions = Object.keys(filtre).map((colonne) => {
        const definition = compilee.definition.colonnes[colonne];
        if (definition === undefined) {
          throw technique(`${compilee.nom} : colonne inconnue dans le filtre : ${colonne}`, { table: compilee.nom, colonne, motif: 'colonne_inconnue' });
        }
        return [colonne, normaliser(compilee.nom, colonne, definition, filtre[colonne])];
      });
      return lignes.filter((ligne) => conditions.every(([colonne, valeur]) => DECLENCHEURS.memeValeur(ligne[colonne], valeur)));
    }

    /* ---------- Transaction ---------- */

    function ouvrir() {
      if (transactionOuverte) {
        throw technique('une transaction est déjà ouverte : pas de transaction imbriquée');
      }
      if (enAttente !== null) {
        throw technique('une transaction préparée attend encore d\'être validée ou jetée');
      }
      transactionOuverte = true;
      return {
        clones: new Map(),
        changements: [],
        differees: [],
        declencheursDifferes: [],
        maintenant: horloge(),
        enEchec: null,
        fermee: false,
        lectureSeule: false,
      };
    }

    function etatDe(etatTx, table) {
      return etatTx.clones.has(table) ? etatTx.clones.get(table) : etats.get(table);
    }

    function etatEcrit(etatTx, table) {
      if (!etatTx.clones.has(table)) {
        etatTx.clones.set(table, clonerEtat(etats.get(table)));
      }
      return etatTx.clones.get(table);
    }

    function lireDans(etatTx, table, filtre) {
      const compilee = compileeDe(table, false);
      if (compilee === null) {
        return [];
      }
      return filtrer(compilee, etatDe(etatTx, table), filtre);
    }

    function unDans(etatTx, table, cle) {
      const compilee = compileeDe(table, false);
      if (compilee === null) {
        return null;
      }
      return etatDe(etatTx, table).lignes.get(cleCanonique(compilee, cle)) || null;
    }

    function vueDesDeclencheurs(etatTx) {
      return Object.freeze({
        lire: (table, filtre) => lireDans(etatTx, table, filtre),
        un: (table, cle) => unDans(etatTx, table, cle),
        maintenant: () => etatTx.maintenant,
      });
    }

    /** Fait passer un déclencheur : seul le refus de sa propre règle, ou une erreur technique, en sort tel quel. */
    function verifierUnDeclencheur(etatTx, compilee, declencheur, ancienne, nouvelle) {
      try {
        declencheur.verifier(ancienne, nouvelle, vueDesDeclencheurs(etatTx));
      } catch (erreur) {
        if (erreur instanceof RefusBase) {
          if (erreur.regle !== declencheur.nom || erreur.table !== compilee.nom) {
            throw technique(`le déclencheur ${declencheur.nom} a levé le refus d'une autre règle : ${erreur.table}.${erreur.regle}`);
          }
          throw erreur;
        }
        if (erreur instanceof ErreurTechnique) {
          throw erreur;
        }
        throw technique(`déclencheur ${declencheur.nom} : ${erreur && erreur.message ? erreur.message : String(erreur)}`);
      }
    }

    function declencher(etatTx, compilee, moment, ancienne, nouvelle) {
      compilee.declencheurs[moment].forEach((declencheur) => verifierUnDeclencheur(etatTx, compilee, declencheur, ancienne, nouvelle));
    }

    /** Inscrit les déclencheurs différés de l'écriture faite, qui passeront à la fin de la transaction. */
    function differer(etatTx, compilee, moment, ancienne, nouvelle) {
      compilee.differes[moment].forEach((declencheur) => etatTx.declencheursDifferes.push(Object.freeze({ compilee, declencheur, ancienne, nouvelle })));
    }

    function controler(compilee, ligne) {
      compilee.controles.forEach((controle) => {
        let resultat;
        try {
          resultat = SqlPredicat.evaluer(controle.arbre, ligne);
        } catch (erreur) {
          throw technique(`${compilee.nom}, ${controle.nom} : ${erreur.message}`);
        }
        if (resultat === false) {
          throw new RefusBase({ regle: controle.nom, table: compilee.nom, cle_message: `refus.${compilee.nom}.${controle.nom}` });
        }
      });
    }

    function refusDeCle(cle, motif) {
      return new RefusBase({ regle: cle.nom, table: cle.source, cle_message: `refus.${cle.source}.${cle.nom}`, parametres: { motif } });
    }

    function verifierSortante(etatTx, cle, ligne) {
      const valeur = cleSortante(cle, ligne);
      if (valeur === null) {
        return;
      }
      const compileeCible = compilees.get(cle.table);
      if (compileeCible === undefined || !etatDe(etatTx, cle.table).uniques.get(cle.uniciteCible).has(valeur)) {
        throw refusDeCle(cle, 'cible_absente');
      }
    }

    function verifierEntrantes(etatTx, compilee, ancienne, nouvelle) {
      compilee.entrantes.forEach((cle) => {
        const offerte = cleOfferte(cle, ancienne);
        if (offerte === null || (nouvelle !== null && cleOfferte(cle, nouvelle) === offerte)) {
          return;
        }
        if (etatDe(etatTx, cle.source).sortantes.get(cle.nom).has(offerte)) {
          throw refusDeCle(cle, 'ligne_visee');
        }
      });
    }

    function preparerLigne(compilee, valeurs, idExplicite) {
      if (!estObjetSimple(valeurs)) {
        throw technique(`${compilee.nom} : les valeurs sont un objet colonne → valeur`);
      }
      Object.keys(valeurs).forEach((colonne) => {
        if (compilee.definition.colonnes[colonne] === undefined) {
          throw technique(`${compilee.nom} : colonne inconnue ${colonne}`, { table: compilee.nom, colonne, motif: 'colonne_inconnue' });
        }
        if (valeurs[colonne] === undefined) {
          throw technique(`${compilee.nom}.${colonne} : valeur indéfinie`, { table: compilee.nom, colonne, motif: 'indefinie' });
        }
      });
      if (compilee.identite !== null && Object.prototype.hasOwnProperty.call(valeurs, compilee.identite) && !idExplicite) {
        throw technique(`${compilee.nom}.${compilee.identite} : la colonne identité se tire du compteur, jamais donnée`, { table: compilee.nom, colonne: compilee.identite, motif: 'identite' });
      }
      const brute = {};
      if (compilee.identite !== null) {
        if (Object.prototype.hasOwnProperty.call(valeurs, compilee.identite)) {
          brute[compilee.identite] = normaliser(compilee.nom, compilee.identite, compilee.definition.colonnes[compilee.identite], valeurs[compilee.identite]);
          if (brute[compilee.identite] === null) {
            throw technique(`${compilee.nom}.${compilee.identite} : jamais nulle`, { table: compilee.nom, colonne: compilee.identite, motif: 'non_nul' });
          }
          if (brute[compilee.identite] > compteurs.get(compilee.nom)) {
            compteurs.set(compilee.nom, brute[compilee.identite]);
          }
        } else {
          const suivant = compteurs.get(compilee.nom) + 1;
          compteurs.set(compilee.nom, suivant);
          brute[compilee.identite] = suivant;
        }
      }
      const ligne = {};
      compilee.colonnes.forEach((colonne) => {
        const definition = compilee.definition.colonnes[colonne];
        let valeur;
        if (colonne === compilee.identite) {
          valeur = brute[colonne];
        } else if (Object.prototype.hasOwnProperty.call(valeurs, colonne)) {
          valeur = valeurs[colonne];
        } else if (colonne === 'uuid' && definition.type === 'uuid' && options.tirage !== undefined) {
          valeur = tirerUnUuid();
        } else {
          valeur = definition.defaut;
        }
        ligne[colonne] = normaliser(compilee.nom, colonne, definition, valeur);
      });
      return Object.freeze(ligne);
    }

    /** NOT NULL, vérifié comme PostgreSQL après les déclencheurs « avant » et avant les contrôles. */
    function verifierNonNul(compilee, ligne) {
      compilee.colonnes.forEach((colonne) => {
        if (ligne[colonne] === null && !compilee.definition.colonnes[colonne].nul) {
          throw technique(`${compilee.nom}.${colonne} : NOT NULL`, { table: compilee.nom, colonne, motif: 'non_nul' });
        }
      });
    }

    function inserer(etatTx, table, valeurs, { idExplicite = false, declencheurs = true, clesImmediates = true } = {}) {
      const compilee = compileeDe(table, true);
      const ligne = preparerLigne(compilee, valeurs, idExplicite);
      if (declencheurs) {
        declencher(etatTx, compilee, 'insertion', null, ligne);
      }
      verifierNonNul(compilee, ligne);
      controler(compilee, ligne);
      const etat = etatEcrit(etatTx, table);
      const cleDeLaLigne = clePrimaire(compilee, ligne);
      const nouvellesCles = compilee.unicites.map((unicite) => {
        const cle = cleUnique(compilee, unicite, ligne);
        if (cle !== null && etat.uniques.get(unicite.nom).has(cle)) {
          throw new RefusBase({ regle: unicite.nom, table, cle_message: `refus.${table}.${unicite.nom}` });
        }
        return cle;
      });
      etat.lignes.set(cleDeLaLigne, ligne);
      compilee.unicites.forEach((unicite, rang) => {
        if (nouvellesCles[rang] !== null) {
          etat.uniques.get(unicite.nom).set(nouvellesCles[rang], cleDeLaLigne);
        }
      });
      indexerLigne(compilee, etat, ligne, 1);
      compilee.cles.forEach((cle) => {
        if (clesImmediates) {
          verifierSortante(etatTx, cle, ligne);
        } else {
          etatTx.differees.push({ cle, table, cleDeLaLigne });
        }
      });
      if (declencheurs) {
        differer(etatTx, compilee, 'insertion', null, ligne);
      }
      etatTx.changements.push(Object.freeze({ type: 'insertion', table, cle: clePublique(compilee, ligne), ligne }));
      return ligne;
    }

    function modifier(etatTx, table, cle, valeurs) {
      const compilee = compileeDe(table, true);
      const cleDeLaLigne = cleCanonique(compilee, cle);
      const etatLu = etatDe(etatTx, table);
      const ancienne = etatLu.lignes.get(cleDeLaLigne);
      if (ancienne === undefined) {
        throw technique(`${table} : ligne introuvable ${cleDeLaLigne}`, { table, motif: 'ligne_introuvable' });
      }
      if (!estObjetSimple(valeurs)) {
        throw technique(`${table} : les valeurs sont un objet colonne → valeur`);
      }
      const brouillon = { ...ancienne };
      Object.keys(valeurs).forEach((colonne) => {
        const definition = compilee.definition.colonnes[colonne];
        if (definition === undefined) {
          throw technique(`${table} : colonne inconnue ${colonne}`, { table, colonne, motif: 'colonne_inconnue' });
        }
        brouillon[colonne] = normaliser(table, colonne, definition, valeurs[colonne]);
      });
      compilee.cle.forEach((colonne) => {
        if (!DECLENCHEURS.memeValeur(brouillon[colonne], ancienne[colonne])) {
          throw technique(`${table} : la clé primaire d'une ligne ne change pas`, { table, colonne, motif: 'cle_primaire' });
        }
      });
      const nouvelle = Object.freeze(brouillon);
      declencher(etatTx, compilee, 'modification', ancienne, nouvelle);
      verifierNonNul(compilee, nouvelle);
      controler(compilee, nouvelle);
      const etat = etatEcrit(etatTx, table);
      const changementsDIndex = compilee.unicites.map((unicite) => {
        const avant = cleUnique(compilee, unicite, ancienne);
        const apres = cleUnique(compilee, unicite, nouvelle);
        if (apres !== null && apres !== avant && etat.uniques.get(unicite.nom).has(apres)) {
          throw new RefusBase({ regle: unicite.nom, table, cle_message: `refus.${table}.${unicite.nom}` });
        }
        return [avant, apres];
      });
      compilee.unicites.forEach((unicite, rang) => {
        const [avant, apres] = changementsDIndex[rang];
        const index = etat.uniques.get(unicite.nom);
        if (avant !== null) {
          index.delete(avant);
        }
        if (apres !== null) {
          index.set(apres, cleDeLaLigne);
        }
      });
      indexerLigne(compilee, etat, ancienne, -1);
      etat.lignes.set(cleDeLaLigne, nouvelle);
      indexerLigne(compilee, etat, nouvelle, 1);
      compilee.cles.forEach((cleEtrangere) => {
        if (cleSortante(cleEtrangere, nouvelle) !== cleSortante(cleEtrangere, ancienne)) {
          verifierSortante(etatTx, cleEtrangere, nouvelle);
        }
      });
      verifierEntrantes(etatTx, compilee, ancienne, nouvelle);
      differer(etatTx, compilee, 'modification', ancienne, nouvelle);
      etatTx.changements.push(Object.freeze({ type: 'modification', table, cle: clePublique(compilee, nouvelle), ligne: nouvelle }));
      return nouvelle;
    }

    function supprimer(etatTx, table, cle) {
      const compilee = compileeDe(table, true);
      const cleDeLaLigne = cleCanonique(compilee, cle);
      const ancienne = etatDe(etatTx, table).lignes.get(cleDeLaLigne);
      if (ancienne === undefined) {
        throw technique(`${table} : ligne introuvable ${cleDeLaLigne}`, { table, motif: 'ligne_introuvable' });
      }
      declencher(etatTx, compilee, 'suppression', ancienne, null);
      const etat = etatEcrit(etatTx, table);
      compilee.unicites.forEach((unicite) => {
        const cleDIndex = cleUnique(compilee, unicite, ancienne);
        if (cleDIndex !== null) {
          etat.uniques.get(unicite.nom).delete(cleDIndex);
        }
      });
      indexerLigne(compilee, etat, ancienne, -1);
      etat.lignes.delete(cleDeLaLigne);
      verifierEntrantes(etatTx, compilee, ancienne, null);
      differer(etatTx, compilee, 'suppression', ancienne, null);
      etatTx.changements.push(Object.freeze({ type: 'suppression', table, cle: clePublique(compilee, ancienne), ligne: ancienne }));
    }

    function vider(etatTx, table) {
      const compilee = compileeDe(table, true);
      const visee = referenceesPar.get(table);
      if (visee !== undefined && visee.length > 0) {
        const premiere = visee[0];
        throw new RefusBase({ regle: premiere.nom, table: premiere.source, cle_message: `refus.${premiere.source}.${premiere.nom}`, parametres: { motif: 'vidage' } });
      }
      declencher(etatTx, compilee, 'vidage', null, null);
      etatTx.clones.set(table, etatVide(compilee));
      etatTx.changements.push(Object.freeze({ type: 'vidage', table, cle: null, ligne: null }));
    }

    function numeroSuivant(etatTx, etablissementId, typeDocument, cleDePeriode) {
      if (typeof typeDocument !== 'string' || typeof cleDePeriode !== 'string') {
        throw technique('numeroSuivant(etablissement_id, type_document, cle_de_periode) : deux textes après l\'établissement');
      }
      const existantes = lireDans(etatTx, 'sequences_documents', { etablissement_id: etablissementId, type_document: typeDocument, period_key: cleDePeriode });
      const sequence = existantes.length > 0 ? existantes[0] : inserer(etatTx, 'sequences_documents', {
        etablissement_id: etablissementId,
        type_document: typeDocument,
        period_key: cleDePeriode,
        created_at: etatTx.maintenant,
        updated_at: etatTx.maintenant,
      });
      const numero = sequence.prochain_numero;
      modifier(etatTx, 'sequences_documents', sequence.id, { prochain_numero: numero + 1, updated_at: etatTx.maintenant });
      return numero;
    }

    /**
     * L'interface d'une transaction ; chaque appel qui échoue met la transaction en échec, comme PostgreSQL. Pendant
     * enLectureSeule(fn), comme dans une transaction READ ONLY de PostgreSQL, toute écriture (insertion, modification,
     * suppression, vidage, verrou, numéro suivant) et tout tirage (tirer, uuid) lève avant d'agir, sans qu'aucun
     * compteur n'avance, et met la transaction en échec : le serveur y fait ses contrôles, la cible d'un geste et le
     * rejeu d'une demande déjà traitée (base/serveur.js).
     */
    function interfaceDe(etatTx) {
      const garder = (operation) => (...argumentsDeLOperation) => {
        if (etatTx.fermee) {
          throw technique('cette transaction est terminée');
        }
        if (etatTx.enEchec !== null) {
          throw technique(`la transaction a échoué (${etatTx.enEchec.message}) : plus rien ne s'y fait`);
        }
        try {
          return operation(...argumentsDeLOperation);
        } catch (erreur) {
          etatTx.enEchec = erreur;
          throw erreur;
        }
      };
      const ecrire = (nom, operation) => garder((...argumentsDeLOperation) => {
        if (etatTx.lectureSeule) {
          throw technique(`${nom} : la transaction est en lecture seule (contrôles, cible et rejeu d'un geste)`, { motif: 'lecture_seule' });
        }
        return operation(...argumentsDeLOperation);
      });
      return Object.freeze({
        inserer: ecrire('inserer', (table, valeurs) => inserer(etatTx, table, valeurs)),
        modifier: ecrire('modifier', (table, cle, valeurs) => modifier(etatTx, table, cle, valeurs)),
        supprimer: ecrire('supprimer', (table, cle) => supprimer(etatTx, table, cle)),
        vider: ecrire('vider', (table) => vider(etatTx, table)),
        verrouiller: ecrire('verrouiller', (table, cle) => {
          compileeDe(table, true);
          if (unDans(etatTx, table, cle) === null) {
            throw technique(`${table} : ligne introuvable à verrouiller`, { table, motif: 'ligne_introuvable' });
          }
        }),
        lire: garder((table, filtre) => lireDans(etatTx, table, filtre)),
        un: garder((table, cle) => unDans(etatTx, table, cle)),
        numeroSuivant: ecrire('numeroSuivant', (etablissementId, typeDocument, cleDePeriode) => numeroSuivant(etatTx, etablissementId, typeDocument, cleDePeriode)),
        maintenant: () => etatTx.maintenant,
        tirer: ecrire('tirer', () => tirer()),
        uuid: ecrire('uuid', () => tirerUnUuid()),
        enLectureSeule: garder((fn) => {
          if (typeof fn !== 'function') {
            throw technique('enLectureSeule(fn) : fn est une fonction');
          }
          const avant = etatTx.lectureSeule;
          etatTx.lectureSeule = true;
          try {
            return fn();
          } finally {
            etatTx.lectureSeule = avant;
          }
        }),
      });
    }

    function executer(corps) {
      const etatTx = ouvrir();
      try {
        const resultat = corps(etatTx, interfaceDe(etatTx));
        if (resultat !== null && (typeof resultat === 'object' || typeof resultat === 'function') && typeof resultat.then === 'function') {
          throw technique('une transaction est synchrone : sa fonction ne rend pas de promesse');
        }
        if (etatTx.enEchec !== null) {
          throw etatTx.enEchec;
        }
        etatTx.declencheursDifferes.forEach(({ compilee, declencheur, ancienne, nouvelle }) => {
          verifierUnDeclencheur(etatTx, compilee, declencheur, ancienne, nouvelle);
        });
        etatTx.differees.forEach(({ cle, table, cleDeLaLigne }) => {
          const ligne = etatDe(etatTx, table).lignes.get(cleDeLaLigne);
          if (ligne !== undefined) {
            verifierSortante(etatTx, cle, ligne);
          }
        });
        return { etatTx, resultat };
      } finally {
        etatTx.fermee = true;
        transactionOuverte = false;
      }
    }

    function valider(etatTx) {
      etatTx.clones.forEach((etat, table) => {
        etats.set(table, etat);
        caches.delete(table);
      });
    }

    /**
     * Fait `fn(tx)` dans une transaction et la valide : rend { resultat, changements }. Si `fn` lève une erreur, ou si
     * une écriture a échoué, rien n'a changé (les compteurs d'identité avancent, comme en PostgreSQL) et l'erreur
     * remonte.
     */
    function transaction(fn) {
      if (typeof fn !== 'function') {
        throw technique('transaction(fn) : fn est une fonction');
      }
      const { etatTx, resultat } = executer((etat, tx) => fn(tx));
      valider(etatTx);
      return { resultat, changements: Object.freeze([...etatTx.changements]) };
    }

    /**
     * Comme transaction(fn), sans valider : rend { resultat, changements, valider(), jeter() }. Tant qu'elle n'est ni
     * validée ni jetée, aucune autre transaction ne s'ouvre (l'écriture dans IndexedDB se fait entre les deux, 1.13).
     */
    function preparer(fn) {
      if (typeof fn !== 'function') {
        throw technique('preparer(fn) : fn est une fonction');
      }
      const { etatTx, resultat } = executer((etat, tx) => fn(tx));
      enAttente = etatTx;
      let finie = false;
      const finir = () => {
        if (finie || enAttente !== etatTx) {
          throw technique('cette transaction préparée est déjà validée ou jetée');
        }
        finie = true;
        enAttente = null;
      };
      return Object.freeze({
        resultat,
        changements: Object.freeze([...etatTx.changements]),
        valider() {
          finir();
          valider(etatTx);
        },
        jeter() {
          finir();
        },
      });
    }

    /**
     * Charge des lignes déjà écrites (données fictives, tests) : `lignesParTable` est une liste de [table, lignes], dans
     * l'ordre où les charger ; une colonne identité peut y être donnée. Sans déclencheurs (par défaut), les clés
     * étrangères se vérifient à la fin du chargement ; avec { declencheurs: true }, tout se vérifie ligne par ligne,
     * comme une transaction ordinaire. Tout ou rien.
     */
    function charger(lignesParTable, { declencheurs = false } = {}) {
      if (!Array.isArray(lignesParTable)) {
        throw technique('charger([[table, lignes], …])');
      }
      const { etatTx } = executer((etat) => {
        lignesParTable.forEach((paire) => {
          if (!Array.isArray(paire) || paire.length !== 2 || !Array.isArray(paire[1])) {
            throw technique('charger([[table, lignes], …]) : chaque élément est une paire [table, lignes]');
          }
          paire[1].forEach((valeurs) => {
            try {
              inserer(etat, paire[0], valeurs, { idExplicite: true, declencheurs, clesImmediates: declencheurs });
            } catch (erreur) {
              etat.enEchec = erreur;
              throw erreur;
            }
          });
        });
      });
      valider(etatTx);
      return { changements: Object.freeze([...etatTx.changements]) };
    }

    /**
     * Rejoue des changements déjà validés par un moteur (journal d'IndexedDB, autre onglet) : sans déclencheurs, contrôles
     * ni clés, mais avec les types et les unicités, qui doivent tenir. Avance les compteurs d'identité. Tout ou rien.
     */
    function appliquer(changements) {
      if (!Array.isArray(changements)) {
        throw technique('appliquer(changements) : une liste');
      }
      const { etatTx } = executer((etat) => {
        changements.forEach((changement) => {
          if (!estObjetSimple(changement) || !SORTES_DE_CHANGEMENT.includes(changement.type)) {
            throw technique('appliquer : changement illisible');
          }
          const compilee = compileeDe(changement.table, true);
          const ecrit = etatEcrit(etat, changement.table);
          if (changement.type === 'vidage') {
            etat.clones.set(changement.table, etatVide(compilee));
            etat.changements.push(Object.freeze({ type: 'vidage', table: changement.table, cle: null, ligne: null }));
            return;
          }
          if (changement.type === 'suppression' || changement.type === 'modification') {
            const cleDeLaLigne = cleCanonique(compilee, changement.cle);
            const ancienne = ecrit.lignes.get(cleDeLaLigne);
            if (ancienne === undefined) {
              throw technique(`appliquer : ${changement.table} n'a pas la ligne ${cleDeLaLigne}`);
            }
            compilee.unicites.forEach((unicite) => {
              const cleDIndex = cleUnique(compilee, unicite, ancienne);
              if (cleDIndex !== null) {
                ecrit.uniques.get(unicite.nom).delete(cleDIndex);
              }
            });
            indexerLigne(compilee, ecrit, ancienne, -1);
            if (changement.type === 'suppression') {
              ecrit.lignes.delete(cleDeLaLigne);
              etat.changements.push(Object.freeze({ type: 'suppression', table: changement.table, cle: clePublique(compilee, ancienne), ligne: ancienne }));
              return;
            }
          }
          if (!estObjetSimple(changement.ligne) || Object.keys(changement.ligne).length !== compilee.colonnes.length) {
            throw technique(`appliquer : la ligne de ${changement.table} donne toutes ses colonnes`);
          }
          const ligne = preparerLigne(compilee, changement.ligne, true);
          verifierNonNul(compilee, ligne);
          if (changement.type === 'modification' && clePrimaire(compilee, ligne) !== cleCanonique(compilee, changement.cle)) {
            throw technique(`appliquer : la modification de ${changement.table} change sa clé primaire`);
          }
          const cleDeLaLigne = clePrimaire(compilee, ligne);
          compilee.unicites.forEach((unicite) => {
            const cleDIndex = cleUnique(compilee, unicite, ligne);
            if (cleDIndex !== null) {
              if (ecrit.uniques.get(unicite.nom).has(cleDIndex)) {
                throw technique(`appliquer : ${unicite.nom} ne tient plus`);
              }
              ecrit.uniques.get(unicite.nom).set(cleDIndex, cleDeLaLigne);
            }
          });
          ecrit.lignes.set(cleDeLaLigne, ligne);
          indexerLigne(compilee, ecrit, ligne, 1);
          etat.changements.push(Object.freeze({ type: changement.type, table: changement.table, cle: clePublique(compilee, ligne), ligne }));
        });
      });
      valider(etatTx);
      return { changements: Object.freeze([...etatTx.changements]) };
    }

    /** Les lignes validées d'une table, dans l'ordre de leur insertion (tableau gelé, gardé jusqu'au prochain changement). */
    function lignes(table) {
      const compilee = compileeDe(table, false);
      if (compilee === null) {
        return Object.freeze([]);
      }
      if (!caches.has(table)) {
        caches.set(table, Object.freeze([...etats.get(table).lignes.values()]));
      }
      return caches.get(table);
    }

    function lire(table, filtre) {
      const compilee = compileeDe(table, false);
      return compilee === null ? [] : filtrer(compilee, etats.get(table), filtre);
    }

    function un(table, cle) {
      const compilee = compileeDe(table, false);
      return compilee === null ? null : etats.get(table).lignes.get(cleCanonique(compilee, cle)) || null;
    }

    /** Les compteurs d'identité de chaque table en service qui en a un, et celui des tirages (pour IndexedDB). */
    function lesCompteurs() {
      return Object.freeze(Object.fromEntries(compteurs));
    }

    /** Remet des compteurs enregistrés ; un compteur ne recule jamais. */
    function fixerCompteurs(valeurs) {
      if (!estObjetSimple(valeurs)) {
        throw technique('fixerCompteurs({ table: n })');
      }
      Object.entries(valeurs).forEach(([table, valeur]) => {
        if (!compteurs.has(table)) {
          throw technique(`fixerCompteurs : ${table} n'a pas de compteur d'identité en service, ni de tirages`);
        }
        if (!Number.isSafeInteger(valeur) || valeur < compteurs.get(table)) {
          throw technique(`fixerCompteurs : le compteur de ${table} ne recule jamais`);
        }
      });
      Object.entries(valeurs).forEach(([table, valeur]) => compteurs.set(table, valeur));
    }

    return Object.freeze({
      transaction,
      preparer,
      charger,
      appliquer,
      lignes,
      lire,
      un,
      compteurs: lesCompteurs,
      fixerCompteurs,
      tablesEnService: Object.freeze([...enService]),
    });
  }

  return Object.freeze({ creer, TIRAGES });
})();
