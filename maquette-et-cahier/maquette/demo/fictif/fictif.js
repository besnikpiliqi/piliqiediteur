/* Les données fictives de la maquette (plan, 1.15) : chaque module écrit demo/fictif/<module>.js, qui déclare un
   générateur par FICTIF.ajouter('m01', (jourAncre, graine, deja, outils) => ({ table: [lignes, …], … })). Les
   générateurs se jouent dans l'ordre des modules ; chacun rend les lignes de ses tables en ordre de dépendance (parent
   avant enfant) ; `deja` donne les lignes déjà produites, par table, pour que les identifiants d'un module continuent
   ceux du précédent. Tout est déterministe pour un secret donné : aucun hasard, aucune heure réelle ; les dates se
   calculent depuis le jour d'ancrage ; les identifiants viennent des compteurs du générateur ; chaque uuid vient de
   outils.uuid(), le tirage suivant du secret du jeu de données (espace « fictif »), jamais de l'id ni d'un texte
   public : chaque ligne d'une table qui a une colonne `uuid` (ou une clé primaire `id` de type uuid) donne la sienne,
   sinon FICTIF.generer refuse, et l'entrée du journal d'audit signe son uuid dans sa chaîne.

   FICTIF.generer(jourAncre, secret, graine) rend la liste [table, lignes] que le moteur charge en bloc à l'ouverture
   (Persistance.ouvrir : fictives(secret)) ; chaque SIREN, SIRET et IBAN qu'un générateur écrit passe sa clé par
   Numeros.*, à l'entrée de la ligne. Un générateur désigne chaque compte du jeu de départ par sa clé de démonstration
   (outils.designerLeCompte(cle, uuid), « cferrand », « mjoseph »…) ; FICTIF.comptesDuJeuDeDepart(secret) rend, pour le
   dernier jeu généré à ce secret, la table figée clé → uuid : la démonstration désigne une personne par son uuid,
   jamais par son nom, que deux comptes peuvent porter. Le secret de référence (SECRET_DE_REFERENCE) ne sert qu'à l'empreinte des
   données (qui dit qu'un générateur a changé) et aux outils, jamais à la page d'un visiteur. */
const FICTIF = (() => {
  'use strict';

  const JOUR = /^[0-9]{4}-[0-9]{2}-[0-9]{2}$/u;
  const SECRET = /^[0-9a-f]{64}$/u;
  const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/u;
  const SECRET_DE_REFERENCE = '0'.repeat(64);
  const MOT_DE_PASSE_DE_DEMONSTRATION = 'PILIQI-demo-2027';
  const generateurs = [];
  /* Les comptes du jeu de départ de chaque secret généré : clé de démonstration → uuid. */
  const comptesParSecret = new Map();

  function erreur(texte) {
    return new ErreurTechnique(`FICTIF : ${texte}`, { motif: 'fictif' });
  }

  /** Déclare le générateur d'un module ; un module ne se déclare qu'une fois, et dans l'ordre des modules. */
  function ajouter(module, generateur) {
    if (typeof module !== 'string' || !/^m[0-9]{2}$/u.test(module)) {
      throw erreur('le module se nomme mNN');
    }
    if (typeof generateur !== 'function') {
      throw erreur(`${module} : le générateur est une fonction`);
    }
    if (generateurs.some((existant) => existant.module === module)) {
      throw erreur(`${module} est déjà déclaré`);
    }
    if (generateurs.length > 0 && generateurs[generateurs.length - 1].module > module) {
      throw erreur(`${module} se déclare avant ${generateurs[generateurs.length - 1].module}`);
    }
    generateurs.push(Object.freeze({ module, generateur }));
  }

  /** Les modules déclarés, dans l'ordre. */
  function modules() {
    return Object.freeze(generateurs.map((element) => element.module));
  }

  /** Le dernier identifiant d'une table dans `deja` (0 si elle n'a aucune ligne) : le suivant se tire de là. */
  function dernierId(deja, table) {
    return (deja[table] || []).reduce((plusGrand, ligne) => Math.max(plusGrand, ligne.id), 0);
  }

  /** L'instant, en UTC, `jours` jours avant le jour d'ancrage, à l'heure UTC `heure` (HH:MM:SS). */
  function instantAvant(jourAncre, jours, heure = '08:12:00') {
    if (typeof jourAncre !== 'string' || !JOUR.test(jourAncre)) {
      throw erreur(`jour d'ancrage illisible : ${jourAncre}`);
    }
    const [annee, mois, jour] = jourAncre.split('-').map(Number);
    return `${new Date(Date.UTC(annee, mois - 1, jour) - jours * 86400000).toISOString().slice(0, 10)}T${heure}.000Z`;
  }

  /** Le jour « AAAA-MM-JJ » `jours` jours avant le jour d'ancrage. */
  function jourAvant(jourAncre, jours) {
    return instantAvant(jourAncre, jours).slice(0, 10);
  }

  /** Les colonnes d'une table que chaque ligne fictive donne elle-même : `uuid`, et la clé primaire `id` de type uuid. */
  function colonnesUuid(table) {
    const colonnes = SCHEMA.tables[table].colonnes;
    return ['uuid', 'id'].filter((colonne) => colonnes[colonne] !== undefined && colonnes[colonne].type === 'uuid');
  }

  /**
   * Joue tous les générateurs, dans l'ordre des modules, pour un jour d'ancrage et un secret : la liste [table, lignes],
   * chaque table une seule fois, à la place où elle est apparue la première fois, ses lignes dans l'ordre produit.
   */
  function generer(jourAncre, secret, graine = 'piliqi-demonstration') {
    if (typeof jourAncre !== 'string' || !JOUR.test(jourAncre)) {
      throw erreur(`jour d'ancrage illisible : ${jourAncre}`);
    }
    if (typeof secret !== 'string' || !SECRET.test(secret)) {
      throw erreur('le secret du jeu de données a 64 chiffres hexadécimaux');
    }
    let tirages = 0;
    const comptes = {};
    const outils = Object.freeze({
      uuid: () => {
        tirages += 1;
        return Empreinte.uuidDuTirage(Empreinte.tirage(secret, 'fictif', tirages));
      },
      /** Désigne un compte du jeu de départ par sa clé de démonstration ; une clé ou un uuid ne se désigne qu'une fois. */
      designerLeCompte: (cle, uuid) => {
        if (typeof cle !== 'string' || !/^[a-z0-9]+$/u.test(cle) || typeof uuid !== 'string' || !UUID.test(uuid)) {
          throw erreur('un compte du jeu de départ se désigne par une clé en lettres minuscules et son uuid');
        }
        if (Object.prototype.hasOwnProperty.call(comptes, cle) || Object.values(comptes).includes(uuid)) {
          throw erreur(`le compte ${cle} est désigné deux fois`);
        }
        comptes[cle] = uuid;
      },
    });
    const deja = {};
    const ordre = [];
    generateurs.forEach(({ module, generateur }) => {
      const produit = generateur(jourAncre, graine, deja, outils);
      if (produit === null || typeof produit !== 'object' || Array.isArray(produit)) {
        throw erreur(`${module} : le générateur rend un objet { table: lignes }`);
      }
      Object.entries(produit).forEach(([table, lignes]) => {
        if (SCHEMA.tables[table] === undefined) {
          throw erreur(`${module} : table inconnue ${table}`);
        }
        if (!Array.isArray(lignes)) {
          throw erreur(`${module} : ${table} rend une liste de lignes`);
        }
        const colonnes = colonnesUuid(table);
        lignes.forEach((ligne) => colonnes.forEach((colonne) => {
          if (typeof ligne[colonne] !== 'string' || !UUID.test(ligne[colonne])) {
            throw erreur(`${module} : chaque ligne de ${table} donne son ${colonne}, tiré par outils.uuid()`);
          }
        }));
        if (deja[table] === undefined) {
          deja[table] = [];
          ordre.push(table);
        }
        deja[table].push(...lignes);
      });
    });
    const uuidDesComptes = new Set((deja.users || []).map((ligne) => ligne.uuid));
    Object.entries(comptes).forEach(([cle, uuid]) => {
      if (!uuidDesComptes.has(uuid)) {
        throw erreur(`le compte ${cle} est désigné sans ligne dans users`);
      }
    });
    comptesParSecret.set(secret, Object.freeze({ ...comptes }));
    return ordre.map((table) => [table, deja[table]]);
  }

  /** Les comptes du jeu de départ du dernier jeu généré à ce secret : la table figée clé → uuid, ou null s'il n'a pas été généré. */
  function comptesDuJeuDeDepart(secret) {
    return comptesParSecret.has(secret) ? comptesParSecret.get(secret) : null;
  }

  return Object.freeze({ MOT_DE_PASSE_DE_DEMONSTRATION, SECRET_DE_REFERENCE, ajouter, modules, dernierId, instantAvant, jourAvant, generer, comptesDuJeuDeDepart });
})();
