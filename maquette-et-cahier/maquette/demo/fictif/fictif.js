/* Les données fictives de la maquette (plan, 1.15) : chaque module écrit demo/fictif/<module>.js, qui déclare un
   générateur par FICTIF.ajouter('m01', (jourAncre, graine, deja) => ({ table: [lignes, …], … })). Les générateurs se
   jouent dans l'ordre des modules ; chacun rend les lignes de ses tables en ordre de dépendance (parent avant enfant) ;
   `deja` donne les lignes déjà produites, par table, pour que les identifiants d'un module continuent ceux du
   précédent. Tout est déterministe : aucun hasard, aucune heure réelle ; les dates se calculent depuis le jour
   d'ancrage ; les identifiants viennent des compteurs du générateur, les uuid de Empreinte.uuid.

   FICTIF.generer(jourAncre, graine) rend la liste [table, lignes] que le moteur charge en bloc à l'ouverture
   (Persistance.ouvrir : lignesFictives) ; chaque SIREN, SIRET et IBAN qu'un générateur écrit passe sa clé par
   Numeros.*, à l'entrée de la ligne. */
const FICTIF = (() => {
  'use strict';

  const JOUR = /^[0-9]{4}-[0-9]{2}-[0-9]{2}$/u;
  const MOT_DE_PASSE_DE_DEMONSTRATION = 'PILIQI-demo-2027';
  const generateurs = [];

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

  /**
   * Joue tous les générateurs, dans l'ordre des modules, pour un jour d'ancrage : la liste [table, lignes], chaque
   * table une seule fois, à la place où elle est apparue la première fois, ses lignes dans l'ordre produit.
   */
  function generer(jourAncre, graine = 'piliqi-demonstration') {
    if (typeof jourAncre !== 'string' || !JOUR.test(jourAncre)) {
      throw erreur(`jour d'ancrage illisible : ${jourAncre}`);
    }
    const deja = {};
    const ordre = [];
    generateurs.forEach(({ module, generateur }) => {
      const produit = generateur(jourAncre, graine, deja);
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
        if (deja[table] === undefined) {
          deja[table] = [];
          ordre.push(table);
        }
        deja[table].push(...lignes);
      });
    });
    return ordre.map((table) => [table, deja[table]]);
  }

  return Object.freeze({ MOT_DE_PASSE_DE_DEMONSTRATION, ajouter, modules, dernierId, instantAvant, jourAvant, generer });
})();
