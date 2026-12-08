/* Les contrôles de la vérification de l'isolation (cahier/2, section « ## Contrôle de la nuit » du fichier de chaque table), rejoués sur le moteur d'une page.

   La vérification nocturne de PILIQI (php artisan app:verifier-isolation) lance chaque requête de cette section de
   chaque fichier de table de cahier/2 sur PostgreSQL ; une requête qui rend une ligne signale une faute d'isolation que la base n'a pas refusée
   (une clé simple vers users, par exemple). La maquette n'a pas de PostgreSQL : ce fichier lit les mêmes requêtes dans
   le fichier de chaque table de cahier/2, pour les tables du module 1, et les exécute sur les lignes du moteur, avec un interprète de la seule forme
   qu'elles ont :

     select <colonnes ou 1> from <table> <alias> [join <table> <alias> on <condition>]… where <condition>

   où une condition combine par or, and et not exists (<requête de la même forme>) des comparaisons = et <> entre
   colonnes (alias.colonne) et littéraux ('texte' ou entier), et alias.colonne is [not] null ; avec la logique à trois
   valeurs de SQL (une comparaison avec NULL est inconnue, et seule une condition vraie garde une ligne). Une requête
   d'une autre forme est une erreur : ce fichier se complète avant qu'un contrôle ne soit écarté sans être rejoué.
   « Clé de sa portée » interroge pg_constraint (le schéma lui-même) : la vérification C1 de outils/verifier.py et
   sql.test.js tiennent ce point ; elle n'est pas rejouée ici. */
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const { CAHIER_2, TABLES_DU_MODULE_1 } = require('./charger.js');

const TITRE_DE_LA_SECTION = '## Contrôle de la nuit';
/* Les sections du fichier commun (0-controle-verifier-isolation.md) dont une requête qui ne vise qu'une table est recopiée à
   la fin du bloc SQL de cette table, sous un commentaire qui nomme la section. Ces requêtes ne sont pas de la forme que
   l'interprète lit (jointure à gauche, cross join lateral, not (…), union all) : elles ne se rejouent que sur PostgreSQL,
   et la lecture s'arrête au premier de ces commentaires. */
const SECTIONS_D_ORIGINE = Object.freeze([
  'Tables dérivées et racine', 'Références polymorphes', 'Ventes et encaissements', 'Chaînes', 'Lien et pont',
]);
const TITRE_DE_LA_PORTEE = 'Clé de sa portée';
const MOTS = Object.freeze(['select', 'from', 'join', 'on', 'where', 'and', 'or', 'not', 'exists', 'is', 'null']);

/** Les contrôles des tables du module 1 : [{ table, titre, requete }], dans l'ordre des tables du module (celui de cahier/2). */
function controlesDuCahier() {
  const controles = [];
  TABLES_DU_MODULE_1.forEach((table) => {
    const fichier = path.join(CAHIER_2, `${table}.md`);
    if (!fs.existsSync(fichier)) {
      return;
    }
    const texte = fs.readFileSync(fichier, 'utf8');
    const debut = texte.indexOf(`\n${TITRE_DE_LA_SECTION}\n`);
    if (debut === -1) {
      return;
    }
    const fin = texte.indexOf('\n## ', debut + 1);
    const section = texte.slice(debut, fin === -1 ? texte.length : fin).split('\n');
    const arret = section.findIndex((ligne) => SECTIONS_D_ORIGINE.some((origine) => ligne === `-- ${origine}`));
    const lignes = arret === -1 ? section : section.slice(0, arret);
    lignes.forEach((ligne, rang) => {
      if (!ligne.startsWith('-- ')) {
        return;
      }
      const titre = ligne.slice(3);
      if (titre === TITRE_DE_LA_PORTEE) {
        return;
      }
      const requete = lignes[rang + 1];
      if (requete === undefined || !requete.startsWith('select ')) {
        throw new Error(`${table} : le contrôle « ${titre} » n'est pas suivi de sa requête`);
      }
      controles.push(Object.freeze({ table, titre, requete }));
    });
  });
  return Object.freeze(controles);
}

/** Les éléments d'une requête : mots, alias.colonne, littéraux, opérateurs, parenthèses, virgules. */
function elements(requete) {
  const motif = /\s*(?:(<>|=|\(|\)|,|;)|'((?:[^']|'')*)'|([0-9]+)|([a-z_][a-z0-9_]*)(?:\.([a-z_][a-z0-9_]*))?)/gyu;
  const sortie = [];
  let position = 0;
  while (position < requete.length) {
    if (/^\s*$/u.test(requete.slice(position))) {
      break;
    }
    motif.lastIndex = position;
    const trouve = motif.exec(requete);
    if (trouve === null) {
      throw new Error(`élément illisible à la position ${position} : ${requete}`);
    }
    position = motif.lastIndex;
    if (trouve[1] !== undefined) {
      sortie.push({ sorte: 'signe', valeur: trouve[1] });
    } else if (trouve[2] !== undefined) {
      sortie.push({ sorte: 'litteral', valeur: trouve[2].replace(/''/gu, '\'') });
    } else if (trouve[3] !== undefined) {
      sortie.push({ sorte: 'litteral', valeur: Number(trouve[3]) });
    } else if (trouve[5] !== undefined) {
      sortie.push({ sorte: 'colonne', alias: trouve[4], colonne: trouve[5] });
    } else if (MOTS.includes(trouve[4])) {
      sortie.push({ sorte: 'mot', valeur: trouve[4] });
    } else {
      sortie.push({ sorte: 'nom', valeur: trouve[4] });
    }
  }
  return sortie;
}

/** L'arbre d'une requête : { colonnes, table, alias, jointures: [{ table, alias, condition }], condition }. */
function analyser(requete) {
  const suite = elements(requete);
  let rang = 0;

  const voir = () => suite[rang];
  const estMot = (mot) => voir() !== undefined && voir().sorte === 'mot' && voir().valeur === mot;
  const estSigne = (signe) => voir() !== undefined && voir().sorte === 'signe' && voir().valeur === signe;

  function attendreMot(mot) {
    if (!estMot(mot)) {
      throw new Error(`« ${mot} » attendu au rang ${rang} : ${requete}`);
    }
    rang += 1;
  }

  function attendreSigne(signe) {
    if (!estSigne(signe)) {
      throw new Error(`« ${signe} » attendu au rang ${rang} : ${requete}`);
    }
    rang += 1;
  }

  function nom() {
    const element = voir();
    if (element === undefined || element.sorte !== 'nom') {
      throw new Error(`nom attendu au rang ${rang} : ${requete}`);
    }
    rang += 1;
    return element.valeur;
  }

  function operande() {
    const element = voir();
    if (element === undefined || (element.sorte !== 'colonne' && element.sorte !== 'litteral')) {
      throw new Error(`colonne ou littéral attendu au rang ${rang} : ${requete}`);
    }
    rang += 1;
    return element;
  }

  function primaire() {
    if (estMot('not')) {
      rang += 1;
      attendreMot('exists');
      attendreSigne('(');
      const sousRequete = requeteEntiere();
      attendreSigne(')');
      return { sorte: 'pas_de_ligne', requete: sousRequete };
    }
    if (estSigne('(')) {
      rang += 1;
      const interieure = disjonction();
      attendreSigne(')');
      return interieure;
    }
    const gauche = operande();
    if (estMot('is')) {
      rang += 1;
      const negation = estMot('not');
      if (negation) {
        rang += 1;
      }
      attendreMot('null');
      return { sorte: negation ? 'non_nul' : 'nul', operande: gauche };
    }
    const signe = voir();
    if (signe === undefined || signe.sorte !== 'signe' || (signe.valeur !== '=' && signe.valeur !== '<>')) {
      throw new Error(`= ou <> attendu au rang ${rang} : ${requete}`);
    }
    rang += 1;
    return { sorte: signe.valeur === '=' ? 'egal' : 'different', gauche, droite: operande() };
  }

  function conjonction() {
    const termes = [primaire()];
    while (estMot('and')) {
      rang += 1;
      termes.push(primaire());
    }
    return termes.length === 1 ? termes[0] : { sorte: 'et', termes };
  }

  function disjonction() {
    const termes = [conjonction()];
    while (estMot('or')) {
      rang += 1;
      termes.push(conjonction());
    }
    return termes.length === 1 ? termes[0] : { sorte: 'ou', termes };
  }

  function requeteEntiere() {
    attendreMot('select');
    const colonnes = [];
    do {
      if (colonnes.length > 0) {
        attendreSigne(',');
      }
      colonnes.push(operande());
    } while (estSigne(','));
    attendreMot('from');
    const table = nom();
    const alias = nom();
    const jointures = [];
    while (estMot('join')) {
      rang += 1;
      const jointe = nom();
      const aliasJoint = nom();
      attendreMot('on');
      jointures.push({ table: jointe, alias: aliasJoint, condition: disjonction() });
    }
    attendreMot('where');
    return { colonnes, table, alias, jointures, condition: disjonction() };
  }

  const arbre = requeteEntiere();
  if (estSigne(';')) {
    rang += 1;
  }
  if (rang !== suite.length) {
    throw new Error(`fin de requête attendue au rang ${rang} : ${requete}`);
  }
  return arbre;
}

/** La valeur d'une colonne ou d'un littéral dans l'environnement (alias → ligne) ; null pour NULL. */
function valeurDe(operande, environnement) {
  if (operande.sorte === 'litteral') {
    return operande.valeur;
  }
  if (!Object.prototype.hasOwnProperty.call(environnement, operande.alias)) {
    throw new Error(`alias inconnu : ${operande.alias}`);
  }
  const ligne = environnement[operande.alias];
  if (!Object.prototype.hasOwnProperty.call(ligne, operande.colonne)) {
    throw new Error(`colonne inconnue : ${operande.alias}.${operande.colonne}`);
  }
  return ligne[operande.colonne] === undefined ? null : ligne[operande.colonne];
}

/** Une condition, en logique à trois valeurs : true, false ou null (inconnue). */
function evaluer(condition, environnement, lignesDe) {
  switch (condition.sorte) {
    case 'egal':
    case 'different': {
      const gauche = valeurDe(condition.gauche, environnement);
      const droite = valeurDe(condition.droite, environnement);
      if (gauche === null || droite === null) {
        return null;
      }
      return condition.sorte === 'egal' ? gauche === droite : gauche !== droite;
    }
    case 'nul':
      return valeurDe(condition.operande, environnement) === null;
    case 'non_nul':
      return valeurDe(condition.operande, environnement) !== null;
    case 'et': {
      const valeurs = condition.termes.map((terme) => evaluer(terme, environnement, lignesDe));
      if (valeurs.includes(false)) {
        return false;
      }
      return valeurs.includes(null) ? null : true;
    }
    case 'ou': {
      const valeurs = condition.termes.map((terme) => evaluer(terme, environnement, lignesDe));
      if (valeurs.includes(true)) {
        return true;
      }
      return valeurs.includes(null) ? null : false;
    }
    case 'pas_de_ligne':
      return executerLArbre(condition.requete, environnement, lignesDe).length === 0;
    default:
      throw new Error(`condition inconnue : ${condition.sorte}`);
  }
}

/** Les lignes rendues par un arbre, dans l'environnement des requêtes qui l'englobent. */
function executerLArbre(arbre, englobant, lignesDe) {
  let environnements = lignesDe(arbre.table).map((ligne) => ({ ...englobant, [arbre.alias]: ligne }));
  arbre.jointures.forEach((jointure) => {
    const jointes = lignesDe(jointure.table);
    environnements = environnements.flatMap((environnement) => jointes
      .map((ligne) => ({ ...environnement, [jointure.alias]: ligne }))
      .filter((candidat) => evaluer(jointure.condition, candidat, lignesDe) === true));
  });
  return environnements
    .filter((environnement) => evaluer(arbre.condition, environnement, lignesDe) === true)
    .map((environnement) => arbre.colonnes.map((colonne) => valeurDe(colonne, environnement)));
}

/** Les lignes qu'une requête de contrôle rend sur le moteur (chaque ligne : les valeurs de ses colonnes choisies), recopiées hors de la page. */
function executer(moteur, requete) {
  return executerLArbre(analyser(requete), {}, (table) => Array.from(moteur.lignes(table), (ligne) => ({ ...ligne })));
}

module.exports = { controlesDuCahier, analyser, executer };
