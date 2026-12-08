/* Les déclencheurs de la base de la maquette (plan, 1.5) : les familles, reconnues à leur nom et codées une seule fois,
   et le registre des déclencheurs nommés, que remplissent base/declencheurs/p01.js à p16.js.

   Un déclencheur est un déclencheur « avant » de PostgreSQL : il voit la ligne d'avant (ancienne, nulle à l'insertion)
   et la ligne écrite (nouvelle, nulle à la suppression), lit par tx.lire et tx.un, et n'écrit jamais. Il refuse en
   levant RefusBase (base/moteur.js) avec son propre nom pour règle et `parametres.motif` pour la branche de sa phrase.

   Moments : insertion, modification, suppression, vidage (TRUNCATE, une fois pour toute la table, sans ligne).

   Un déclencheur nommé peut être différé (differe: true), comme un CONSTRAINT TRIGGER … DEFERRABLE INITIALLY DEFERRED
   de PostgreSQL : chaque écriture réussie de sa table l'inscrit avec ses deux lignes, et le moteur le fait passer à la
   fin de la transaction, avant de la valider, dans l'ordre des écritures ; il lit alors l'état final de la transaction.
   Il ne vise que des lignes : jamais le vidage.

   Les familles gardeDocumentsEmis, gardeVente et gardeRegimeTva n'ont pas encore leur phrase dans cahier/2 (module 6) :
   resoudre() refuse de les servir, et le moteur refuse de démarrer avec une table en service qui en porte une. */
const DECLENCHEURS = (() => {
  'use strict';

  const MOMENTS = Object.freeze(['insertion', 'modification', 'suppression', 'vidage']);
  const ACTIVITES = Object.freeze(['revente_articles', 'objets_occasion', 'restauration', 'hebergement', 'chantiers', 'location']);

  /** Les mêmes motifs que FAMILLES_DE_DECLENCHEURS de maquette/outils/generer_schema.py, dans le même ordre. */
  const FAMILLES = Object.freeze([
    ['ajoutSeul', (t) => new RegExp(`^${t}_ajout_seul_(delete|update|truncate)$`)],
    ['sansSuppression', (t) => new RegExp(`^${t}_sans_suppression_(delete|truncate)$`)],
    ['figee', (t) => new RegExp(`^${t}_([a-z0-9_]+)_(figee|fige|figes|figees)$`)],
    ['effacementApresExpiration', (t) => new RegExp(`^${t}_effacement_apres_expiration_(delete|update|truncate)$`)],
    ['suppressionApresConservation', (t) => new RegExp(`^${t}_suppression_apres_conservation_(delete|truncate)$`)],
    ['gardeDocumentsEmis', (t) => new RegExp(`^garde_documents_emis_${t}$`)],
    ['gardeVente', (t) => new RegExp(`^garde_vente_${t}$`)],
    ['gardeRegimeTva', (t) => new RegExp(`^garde_regime_tva_${t}$`)],
  ]);
  const FAMILLES_SANS_PHRASE = new Set(['gardeDocumentsEmis', 'gardeVente', 'gardeRegimeTva']);
  const MOMENT_DU_SUFFIXE = { delete: 'suppression', update: 'modification', truncate: 'vidage' };
  const OPTIONS_PERMISES = {
    figee: ['remplacableTantQue', 'poseeSeulementSi'],
    effacementApresExpiration: ['suppressionAussiPermiseSi'],
  };
  const NOM = /^[a-z][a-z0-9_]*$/;

  const nommes = new Map();
  const options = new Map();
  const documentsDesActivites = new Map(ACTIVITES.map((activite) => [activite, []]));

  function erreur(message) {
    return new Error(`déclencheurs : ${message}`);
  }

  function correspondance(table, nom) {
    for (const [famille, motif] of FAMILLES) {
      const m = motif(table).exec(nom);
      if (m) {
        return { famille, m };
      }
    }
    return null;
  }

  /** Rend le nom de la famille du déclencheur `nom` de `table`, ou null pour un déclencheur nommé. */
  function famille(table, nom) {
    const trouve = correspondance(table, nom);
    return trouve === null ? null : trouve.famille;
  }

  /** Le refus d'un déclencheur, avec la clé de message du catalogue (plan, 1.10). */
  function refus(table, regle, motif, parametres = {}) {
    return new RefusBase({ regle, table, cle_message: `refus.${table}.${regle}`, parametres: { ...parametres, motif } });
  }

  /** Deux valeurs de colonne normalisées par le moteur sont-elles la même valeur (IS NOT DISTINCT FROM) ? */
  function memeValeur(a, b) {
    if (a === b) {
      return true;
    }
    if (a === null || b === null || typeof a !== 'object' || typeof b !== 'object') {
      return false;
    }
    if (Array.isArray(a) !== Array.isArray(b)) {
      return false;
    }
    if (Array.isArray(a)) {
      return a.length === b.length && a.every((valeur, rang) => memeValeur(valeur, b[rang]));
    }
    const clesA = Object.keys(a).sort();
    const clesB = Object.keys(b).sort();
    return clesA.length === clesB.length && clesA.every((cle, rang) => cle === clesB[rang] && memeValeur(a[cle], b[cle]));
  }

  /** Une date ou un instant enregistré est-il passé à `maintenant` (instant ISO en UTC) ? Une date vaut son minuit UTC. */
  function estPasse(type, valeur, maintenant) {
    if (valeur === null) {
      return false;
    }
    const instant = type === 'date' ? `${valeur}T00:00:00.000Z` : valeur;
    return instant <= maintenant;
  }

  function verifierNom(nom) {
    if (typeof nom !== 'string' || !NOM.test(nom)) {
      throw erreur(`nom illisible : ${String(nom)}`);
    }
  }

  /**
   * Inscrit un déclencheur nommé : { table, moments, verifier(ancienne, nouvelle, tx), differe }, differe facultatif
   * (false par défaut). Un nom de famille, un nom déjà inscrit, un moment inconnu ou un déclencheur différé au vidage
   * est refusé.
   */
  function ajouter(nom, definition) {
    verifierNom(nom);
    if (definition === null || typeof definition !== 'object') {
      throw erreur(`${nom} : la définition est un objet`);
    }
    verifierNom(definition.table);
    if (famille(definition.table, nom) !== null) {
      throw erreur(`${nom} est un déclencheur de la famille ${famille(definition.table, nom)} : il ne s'inscrit pas un par un`);
    }
    if (nommes.has(nom)) {
      throw erreur(`${nom} est déjà inscrit`);
    }
    if (!Array.isArray(definition.moments) || definition.moments.length === 0
      || definition.moments.some((moment) => !MOMENTS.includes(moment))
      || new Set(definition.moments).size !== definition.moments.length) {
      throw erreur(`${nom} : moments parmi ${MOMENTS.join(', ')}, sans doublon`);
    }
    if (typeof definition.verifier !== 'function') {
      throw erreur(`${nom} : verifier est une fonction`);
    }
    if (definition.differe !== undefined && typeof definition.differe !== 'boolean') {
      throw erreur(`${nom} : differe est vrai ou faux`);
    }
    const differe = definition.differe === true;
    if (differe && definition.moments.includes('vidage')) {
      throw erreur(`${nom} : un déclencheur différé ne vise que des lignes (insertion, modification, suppression), jamais le vidage`);
    }
    nommes.set(nom, Object.freeze({ table: definition.table, moments: Object.freeze([...definition.moments]), verifier: definition.verifier, differe }));
  }

  /**
   * Inscrit l'option d'un déclencheur d'une famille, quand la phrase de cahier/2 change sa règle :
   * figee : remplacableTantQue(ancienne, nouvelle, tx), poseeSeulementSi(nouvelle, tx) ;
   * effacementApresExpiration (seulement `_delete`) : suppressionAussiPermiseSi(ancienne, tx).
   */
  function option(nom, definition) {
    verifierNom(nom);
    if (definition === null || typeof definition !== 'object') {
      throw erreur(`${nom} : l'option est un objet`);
    }
    verifierNom(definition.table);
    const trouve = correspondance(definition.table, nom);
    if (trouve === null || !Object.prototype.hasOwnProperty.call(OPTIONS_PERMISES, trouve.famille)) {
      throw erreur(`${nom} n'est pas d'une famille qui prend une option`);
    }
    if (trouve.famille === 'effacementApresExpiration' && trouve.m[1] !== 'delete') {
      throw erreur(`${nom} : seule la suppression d'une famille effacementApresExpiration prend une option`);
    }
    if (options.has(nom)) {
      throw erreur(`${nom} a déjà son option`);
    }
    const cles = Object.keys(definition).filter((cle) => cle !== 'table');
    if (cles.length === 0 || cles.some((cle) => !OPTIONS_PERMISES[trouve.famille].includes(cle) || typeof definition[cle] !== 'function')) {
      throw erreur(`${nom} : options permises, chacune une fonction : ${OPTIONS_PERMISES[trouve.famille].join(', ')}`);
    }
    options.set(nom, Object.freeze({ ...definition }));
  }

  /**
   * Inscrit une lecture qui dit si un document de l'établissement dépend d'une activité :
   * aDesDocuments(tx, etablissement) rend vrai quand l'activité ne peut plus se décocher.
   * Chaque module l'appelle pour la table qu'il met en service (phrase de etablissements_activite_gardee_par_ses_documents).
   */
  function ajouterDocumentsDUneActivite(activite, table, aDesDocuments) {
    if (!ACTIVITES.includes(activite)) {
      throw erreur(`activité inconnue : ${String(activite)}`);
    }
    verifierNom(table);
    if (typeof aDesDocuments !== 'function') {
      throw erreur(`${activite} : aDesDocuments est une fonction`);
    }
    if (documentsDesActivites.get(activite).some((lecture) => lecture.table === table)) {
      throw erreur(`${activite} lit déjà ${table}`);
    }
    documentsDesActivites.get(activite).push(Object.freeze({ table, aDesDocuments }));
  }

  /** Les lectures inscrites pour une activité, dans l'ordre de leur inscription. */
  function documentsDUneActivite(activite) {
    if (!ACTIVITES.includes(activite)) {
      throw erreur(`activité inconnue : ${String(activite)}`);
    }
    return Object.freeze([...documentsDesActivites.get(activite)]);
  }

  function colonneExigee(definitionDeLaTable, table, nom, colonne) {
    const definition = definitionDeLaTable.colonnes[colonne];
    if (definition === undefined) {
      throw erreur(`${nom} : la table ${table} n'a pas de colonne ${colonne}`);
    }
    return definition;
  }

  function implementerFamille(table, nom, trouve, definitionDeLaTable) {
    const { famille: nomDeFamille, m } = trouve;
    const lOption = options.get(nom) || null;
    if (nomDeFamille === 'ajoutSeul' || nomDeFamille === 'sansSuppression') {
      const moment = MOMENT_DU_SUFFIXE[m[1]];
      return {
        moments: [moment],
        verifier() {
          throw refus(table, nom, moment);
        },
      };
    }
    if (nomDeFamille === 'figee') {
      const colonne = m[1];
      colonneExigee(definitionDeLaTable, table, nom, colonne);
      return {
        moments: ['insertion', 'modification'],
        verifier(ancienne, nouvelle, tx) {
          if (ancienne !== null && ancienne[colonne] !== null) {
            if (nouvelle[colonne] === null) {
              throw refus(table, nom, 'effacement', { colonne });
            }
            if (!memeValeur(nouvelle[colonne], ancienne[colonne])
              && !(lOption !== null && lOption.remplacableTantQue !== undefined && lOption.remplacableTantQue(ancienne, nouvelle, tx))) {
              throw refus(table, nom, 'changement', { colonne });
            }
          }
          const posee = nouvelle[colonne] !== null && (ancienne === null || ancienne[colonne] === null);
          if (posee && lOption !== null && lOption.poseeSeulementSi !== undefined && !lOption.poseeSeulementSi(nouvelle, tx)) {
            throw refus(table, nom, 'pose', { colonne });
          }
        },
      };
    }
    if (nomDeFamille === 'effacementApresExpiration' || nomDeFamille === 'suppressionApresConservation') {
      const colonne = nomDeFamille === 'effacementApresExpiration' ? 'expire_le' : 'conserver_jusqu_au';
      const type = colonneExigee(definitionDeLaTable, table, nom, colonne).type;
      const moment = MOMENT_DU_SUFFIXE[m[1]];
      if (moment !== 'suppression') {
        return {
          moments: [moment],
          verifier() {
            throw refus(table, nom, moment);
          },
        };
      }
      return {
        moments: ['suppression'],
        verifier(ancienne, nouvelle, tx) {
          if (estPasse(type, ancienne[colonne], tx.maintenant())) {
            return;
          }
          if (lOption !== null && lOption.suppressionAussiPermiseSi(ancienne, tx)) {
            return;
          }
          throw refus(table, nom, nomDeFamille === 'effacementApresExpiration' ? 'avant_expiration' : 'avant_fin_de_conservation');
        },
      };
    }
    throw erreur(`${nom} : la famille ${nomDeFamille} n'est pas encore codée (sa phrase s'écrit dans cahier/2 au module qui met sa table en service)`);
  }

  /**
   * Rend le déclencheur `nom` de `table` : { nom, famille, moments, verifier, differe }, ou lève une erreur s'il n'est ni
   * d'une famille codée ni inscrit pour cette table. `definitionDeLaTable` est SCHEMA.tables[table]. Un déclencheur
   * d'une famille n'est jamais différé.
   */
  function resoudre(table, nom, definitionDeLaTable) {
    verifierNom(table);
    verifierNom(nom);
    const trouve = correspondance(table, nom);
    if (trouve !== null) {
      if (FAMILLES_SANS_PHRASE.has(trouve.famille)) {
        throw erreur(`${nom} : la famille ${trouve.famille} n'est pas encore codée (sa phrase s'écrit dans cahier/2 au module 6)`);
      }
      const implementation = implementerFamille(table, nom, trouve, definitionDeLaTable);
      return Object.freeze({ nom, famille: trouve.famille, moments: Object.freeze(implementation.moments), verifier: implementation.verifier, differe: false });
    }
    const definition = nommes.get(nom);
    if (definition === undefined) {
      throw erreur(`${nom} (${table}) n'est inscrit dans aucun fichier base/declencheurs/pNN.js`);
    }
    if (definition.table !== table) {
      throw erreur(`${nom} est inscrit pour la table ${definition.table}, pas pour ${table}`);
    }
    return Object.freeze({ nom, famille: null, moments: definition.moments, verifier: definition.verifier, differe: definition.differe });
  }

  /**
   * Vérifie le registre contre le schéma : chaque déclencheur nommé et chaque option visent un déclencheur que
   * cahier/2 déclare sur leur table. Rend la liste des écarts (vide quand tout va).
   */
  function ecartsAuSchema(schema) {
    const ecarts = [];
    const verifierUn = (nom, table, quoi) => {
      const definition = schema.tables[table];
      if (definition === undefined) {
        ecarts.push(`${quoi} ${nom} vise la table ${table}, absente du schéma`);
      } else if (!definition.declencheurs.includes(nom)) {
        ecarts.push(`${quoi} ${nom} n'est pas un déclencheur de ${table} dans cahier/2`);
      }
    };
    nommes.forEach((definition, nom) => verifierUn(nom, definition.table, 'le déclencheur nommé'));
    options.forEach((definition, nom) => verifierUn(nom, definition.table, 'l\'option'));
    return ecarts;
  }

  return Object.freeze({
    MOMENTS,
    ACTIVITES,
    ajouter,
    option,
    ajouterDocumentsDUneActivite,
    documentsDUneActivite,
    famille,
    resoudre,
    ecartsAuSchema,
    refus,
    memeValeur,
    estPasse,
  });
})();
