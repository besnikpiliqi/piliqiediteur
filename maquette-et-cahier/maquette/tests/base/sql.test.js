/* Tests de base/sql.js (plan, 1.17) : chaque élément de la grammaire ; chaque prédicat de cahier/2 se compile ;
   logique à trois valeurs ; tout mot hors de la grammaire est refusé. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { chargerLaBase } = require('./charger.js');

const { SqlPredicat, SCHEMA } = chargerLaBase();

const COLONNES = Object.freeze({
  n: { type: 'integer', nul: true, defaut: null },
  m: { type: 'bigint', nul: true, defaut: null },
  p: { type: 'smallint', nul: true, defaut: null },
  t: { type: 'varchar', longueur: 20, nul: true, defaut: null },
  c: { type: 'char', longueur: 4, nul: true, defaut: null },
  x: { type: 'text', nul: true, defaut: null },
  b: { type: 'boolean', nul: true, defaut: null },
  d: { type: 'boolean', nul: true, defaut: null },
  jour: { type: 'date', nul: true, defaut: null },
  instant: { type: 'timestamptz', nul: true, defaut: null },
  u: { type: 'uuid', nul: true, defaut: null },
  liste: { type: 'jsonb', nul: true, defaut: null },
  donnees: { type: 'json', nul: true, defaut: null },
});

const VIDE = Object.freeze(Object.fromEntries(Object.keys(COLONNES).map((colonne) => [colonne, null])));

function evaluer(texte, valeurs = {}) {
  return SqlPredicat.evaluer(SqlPredicat.compiler(texte, COLONNES), { ...VIDE, ...valeurs });
}

function refuse(texte, raison) {
  assert.throws(() => SqlPredicat.compiler(texte, COLONNES), (erreur) => {
    assert.equal(erreur.name, 'ErreurDePredicat', `${texte} : ${erreur.message}`);
    if (raison !== undefined) {
      assert.match(erreur.message, raison, texte);
    }
    return true;
  }, texte);
}

test('chaque prédicat de cahier/2 (contrôles et unicités partielles) se compile pour sa table', () => {
  let nombre = 0;
  Object.entries(SCHEMA.tables).forEach(([table, definition]) => {
    definition.controles.forEach((controle) => {
      assert.doesNotThrow(() => SqlPredicat.compiler(controle.sql, definition.colonnes), `${table}.${controle.nom}`);
      nombre += 1;
    });
    definition.unicites.filter((unicite) => unicite.ou !== null).forEach((unicite) => {
      assert.doesNotThrow(() => SqlPredicat.compiler(unicite.ou, definition.colonnes), `${table}.${unicite.nom}`);
      nombre += 1;
    });
  });
  assert.ok(nombre >= 176, `au moins les 176 prédicats du plan, ${nombre} trouvés`);
});

test('un arbre compilé est gelé', () => {
  const arbre = SqlPredicat.compiler('n > 0', COLONNES);
  assert.ok(Object.isFrozen(arbre));
});

test('littéraux : entiers, chaînes (apostrophe doublée), TRUE, FALSE, NULL', () => {
  assert.equal(evaluer('n = 42', { n: 42 }), true);
  assert.equal(evaluer('n = 0', { n: 0 }), true);
  assert.equal(evaluer('t = \'l\'\'été\'', { t: 'l\'été' }), true);
  assert.equal(evaluer('t = \'\'', { t: '' }), true);
  assert.equal(evaluer('b = TRUE', { b: true }), true);
  assert.equal(evaluer('b = FALSE', { b: true }), false);
  assert.equal(evaluer('n = NULL', { n: 1 }), null);
  assert.equal(evaluer('TRUE'), true);
  assert.equal(evaluer('FALSE'), false);
});

test('noms de colonnes et parenthèses', () => {
  assert.equal(evaluer('(n = 1 OR n = 2) AND m = 3', { n: 2, m: 3 }), true);
  assert.equal(evaluer('n = 1 OR (n = 2 AND m = 3)', { n: 2, m: 4 }), false);
  assert.equal(evaluer('n = m', { n: 5, m: 5 }), true);
});

test('les six comparaisons, sur les entiers, les textes, les dates et les instants', () => {
  assert.equal(evaluer('n = 1', { n: 1 }), true);
  assert.equal(evaluer('n <> 1', { n: 1 }), false);
  assert.equal(evaluer('n < 1', { n: 0 }), true);
  assert.equal(evaluer('n < 1', { n: 1 }), false);
  assert.equal(evaluer('n > 1', { n: 2 }), true);
  assert.equal(evaluer('n > 1', { n: 1 }), false);
  assert.equal(evaluer('n <= 1', { n: 1 }), true);
  assert.equal(evaluer('n <= 1', { n: 2 }), false);
  assert.equal(evaluer('n >= 1', { n: 1 }), true);
  assert.equal(evaluer('n >= 1', { n: 0 }), false);
  assert.equal(evaluer('t < \'b\'', { t: 'a' }), true);
  assert.equal(evaluer('t < \'B\'', { t: 'a' }), false, 'ordre des points de code : B (66) avant a (97)');
  assert.equal(evaluer('jour >= \'2027-01-01\'', { jour: '2027-01-01' }), true);
  assert.equal(evaluer('jour > \'2027-01-01\'', { jour: '2026-12-31' }), false);
  assert.equal(evaluer('instant < \'2027-12-03T08:12:00Z\'', { instant: '2027-12-03T08:11:59.999Z' }), true);
  assert.equal(evaluer('instant = \'2027-12-03T08:12:00Z\'', { instant: '2027-12-03T08:12:00.000Z' }), true, 'le littéral prend la forme canonique');
});

test('un booléen se compare et sert de condition à lui seul', () => {
  assert.equal(evaluer('b', { b: true }), true);
  assert.equal(evaluer('NOT b', { b: true }), false);
  assert.equal(evaluer('b', { b: null }), null);
  assert.equal(evaluer('b <> d', { b: true, d: false }), true);
});

test('logique à trois valeurs : AND, OR, NOT', () => {
  const valeurs = [true, false, null];
  const et = (a, b) => (a === false || b === false ? false : (a === null || b === null ? null : true));
  const ou = (a, b) => (a === true || b === true ? true : (a === null || b === null ? null : false));
  valeurs.forEach((a) => {
    valeurs.forEach((b) => {
      assert.equal(evaluer('b AND d', { b: a, d: b }), et(a, b), `${a} AND ${b}`);
      assert.equal(evaluer('b OR d', { b: a, d: b }), ou(a, b), `${a} OR ${b}`);
    });
    assert.equal(evaluer('NOT b', { b: a }), a === null ? null : !a, `NOT ${a}`);
  });
});

test('précédence : NOT plus serré que AND, AND plus serré que OR', () => {
  assert.equal(evaluer('b OR d AND FALSE', { b: true, d: true }), true);
  assert.equal(evaluer('NOT b AND d', { b: false, d: false }), false);
  assert.equal(evaluer('NOT (b AND d)', { b: false, d: false }), true);
});

test('IS NULL, IS NOT NULL', () => {
  assert.equal(evaluer('n IS NULL'), true);
  assert.equal(evaluer('n IS NULL', { n: 0 }), false);
  assert.equal(evaluer('n IS NOT NULL', { n: 0 }), true);
  assert.equal(evaluer('n IS NOT NULL'), false);
  assert.equal(evaluer('t IS NULL', { t: '' }), false, 'la chaîne vide n\'est pas NULL');
});

test('IS DISTINCT FROM et IS NOT DISTINCT FROM traitent NULL comme une valeur', () => {
  assert.equal(evaluer('n IS DISTINCT FROM m', { n: null, m: null }), false);
  assert.equal(evaluer('n IS DISTINCT FROM m', { n: 1, m: null }), true);
  assert.equal(evaluer('n IS DISTINCT FROM m', { n: 1, m: 1 }), false);
  assert.equal(evaluer('n IS NOT DISTINCT FROM m', { n: null, m: null }), true);
  assert.equal(evaluer('n IS NOT DISTINCT FROM m', { n: null, m: 2 }), false);
  assert.equal(evaluer('n IS NOT DISTINCT FROM 3', { n: 3 }), true);
});

test('IN et NOT IN, avec NULL dans la valeur ou dans la liste', () => {
  assert.equal(evaluer('n IN (1, 2)', { n: 2 }), true);
  assert.equal(evaluer('n IN (1, 2)', { n: 3 }), false);
  assert.equal(evaluer('n IN (1, 2)'), null);
  assert.equal(evaluer('n IN (1, NULL)', { n: 1 }), true);
  assert.equal(evaluer('n IN (1, NULL)', { n: 2 }), null);
  assert.equal(evaluer('n NOT IN (1, 2)', { n: 3 }), true);
  assert.equal(evaluer('n NOT IN (1, 2)', { n: 1 }), false);
  assert.equal(evaluer('n NOT IN (1, NULL)', { n: 2 }), null);
  assert.equal(evaluer('t IN (\'a\', \'b\')', { t: 'b' }), true);
});

test('BETWEEN … AND …, bornes comprises, NULL inconnu', () => {
  assert.equal(evaluer('n BETWEEN 1 AND 3', { n: 1 }), true);
  assert.equal(evaluer('n BETWEEN 1 AND 3', { n: 3 }), true);
  assert.equal(evaluer('n BETWEEN 1 AND 3', { n: 0 }), false);
  assert.equal(evaluer('n BETWEEN 1 AND 3', { n: 4 }), false);
  assert.equal(evaluer('n BETWEEN 1 AND 3'), null);
  assert.equal(evaluer('n BETWEEN m AND 3', { n: 2, m: null }), null);
  assert.equal(evaluer('n BETWEEN m AND 3', { n: 5, m: null }), false);
  assert.equal(evaluer('n BETWEEN 1 AND 3 AND b', { n: 2, b: true }), true, 'le AND de BETWEEN ne se confond pas avec la conjonction');
});

test('~ cherche l\'expression régulière telle qu\'écrite, ancres comprises', () => {
  assert.equal(evaluer('t ~ \'b\'', { t: 'abc' }), true, 'une recherche, pas une correspondance entière');
  assert.equal(evaluer('t ~ \'^b\'', { t: 'abc' }), false);
  assert.equal(evaluer('t ~ \'^[0-9]{3}$\'', { t: '123' }), true);
  assert.equal(evaluer('t ~ \'^[0-9]{3}$\'', { t: '1234' }), false);
  assert.equal(evaluer('t ~ \'^[0-9]{3}$\'', { t: '12a' }), false);
  assert.equal(evaluer('t ~ \'^(a|b)+$\''), null);
  assert.equal(evaluer('c ~ \'^[0-9]{4}$\'', { c: '12' }), false);
});

test('~ et \\S : un caractère qui n\'est pas un espace ; seule séquence d\'échappement, jamais entre crochets', () => {
  assert.equal(evaluer('t ~ \'\\S\'', { t: 'a' }), true);
  assert.equal(evaluer('t ~ \'\\S\'', { t: ' a ' }), true, 'un texte entouré d\'espaces a un caractère');
  assert.equal(evaluer('t ~ \'\\S\'', { t: '' }), false, 'un texte vide');
  assert.equal(evaluer('t ~ \'\\S\'', { t: '   ' }), false, 'des espaces seuls');
  assert.equal(evaluer('t ~ \'\\S\'', { t: '\t\n' }), false, 'une tabulation et un saut de ligne');
  assert.equal(evaluer('t ~ \'\\S\''), null, 'NULL reste inconnu');
  assert.equal(evaluer('t ~ \'^\\S+$\'', { t: 'abc' }), true);
  refuse('t ~ \'\\s\'', /sort des caractères permis/);
  refuse('t ~ \'\\d\'', /sort des caractères permis/);
  refuse('t ~ \'\\.\'', /sort des caractères permis/);
  refuse('t ~ \'[\\S]\'', /sort des caractères permis/);
  refuse('t ~ \'^[a\\S]+$\'', /sort des caractères permis/);
  refuse('t ~ \'a\\\'', /sort des caractères permis/);
});

test('+ et - sur des entiers, dans la largeur de leurs types', () => {
  assert.equal(evaluer('n + 1 = 3', { n: 2 }), true);
  assert.equal(evaluer('n - m = 1', { n: 5, m: 4 }), true);
  assert.equal(evaluer('n + 1 = 3'), null);
  assert.equal(evaluer('n - 1 - 1 = 0', { n: 2 }), true, '- associe à gauche');
  assert.throws(() => evaluer('p + p > 0', { p: 32767 }), (erreur) => erreur.name === 'ErreurDePredicat' && /dépassement du type smallint/.test(erreur.message));
  assert.throws(() => evaluer('n + n > 0', { n: 2147483647 }), (erreur) => erreur.name === 'ErreurDePredicat' && /dépassement du type integer/.test(erreur.message));
  assert.equal(evaluer('p + 1 > 0', { p: 32767 }), true, 'un littéral entier est un integer : smallint + integer se calcule en integer');
  assert.equal(evaluer('p + n > 0', { p: 32767, n: 1 }), true, 'smallint + integer se calcule en integer');
});

test('num_nonnulls compte les arguments non nuls', () => {
  assert.equal(evaluer('num_nonnulls(n, t) = 0'), true);
  assert.equal(evaluer('num_nonnulls(n, t) = 1', { n: 1 }), true);
  assert.equal(evaluer('num_nonnulls(n, t, b) = 3', { n: 1, t: '', b: false }), true);
});

test('jsonb_typeof donne le type d\'une valeur jsonb, NULL pour NULL', () => {
  assert.equal(evaluer('jsonb_typeof(liste) = \'array\'', { liste: [] }), true);
  assert.equal(evaluer('jsonb_typeof(liste) = \'array\'', { liste: {} }), false);
  assert.equal(evaluer('jsonb_typeof(liste) = \'object\'', { liste: { a: 1 } }), true);
  assert.equal(evaluer('jsonb_typeof(liste) = \'string\'', { liste: 'texte' }), true);
  assert.equal(evaluer('jsonb_typeof(liste) = \'number\'', { liste: 3 }), true);
  assert.equal(evaluer('jsonb_typeof(liste) = \'boolean\'', { liste: false }), true);
  assert.equal(evaluer('jsonb_typeof(liste) = \'array\''), null);
});

test('substr(texte, début, longueur) suit PostgreSQL, en caractères', () => {
  assert.equal(evaluer('substr(t, 1, 2) = \'ab\'', { t: 'abc' }), true);
  assert.equal(evaluer('substr(t, 0, 2) = \'a\'', { t: 'abc' }), true, 'un début avant 1 compte dans la longueur');
  assert.equal(evaluer('substr(t, 3, 5) = \'c\'', { t: 'abc' }), true);
  assert.equal(evaluer('substr(t, 2, 1) = \'é\'', { t: 'aéb' }), true);
  assert.equal(evaluer('substr(t, 1, 2) = \'ab\''), null);
  assert.throws(() => evaluer('substr(t, 1, n) = \'\'', { t: 'abc', n: -1 }), /longueur négative/);
});

test('char : les espaces de fin ne comptent pas dans une comparaison', () => {
  assert.equal(evaluer('c = \'ab  \'', { c: 'ab' }), true);
  assert.equal(evaluer('c = \'ab\'', { c: 'ab' }), true);
  assert.equal(evaluer('t = \'ab  \'', { t: 'ab' }), false, 'varchar : les espaces comptent');
});

test('un littéral prend le type de la colonne en face, ou est refusé', () => {
  assert.equal(evaluer('u = \'00000000-0000-4000-8000-00000000000A\'', { u: '00000000-0000-4000-8000-00000000000a' }), true);
  refuse('jour = \'2027-02-30\'', /n'est pas une date/);
  refuse('instant = \'2027-12-03 08:12:00\'', /n'est pas un instant/);
  refuse('u = \'pas-un-uuid\'', /n'est pas un uuid/);
  refuse('n = \'douze\'', /ne se compare pas/);
});

test('mots, opérateurs et fonctions hors de la grammaire : refusés', () => {
  refuse('t LIKE \'a%\'', /n'est pas un mot de la grammaire/);
  refuse('lower(t) = \'a\'', /n'est pas dans la grammaire/);
  refuse('t || x = \'a\'', /n'est pas un opérateur de la grammaire/);
  refuse('CASE WHEN b THEN TRUE END', /n'est pas un mot de la grammaire/);
  refuse('n > 0 and m > 0', /« and », à la position 7 est en trop/);
  refuse('n > 0 OR and', /ni un mot de la grammaire ni une colonne/);
  refuse('n > 0 And m > 0', /« And » n'est pas un mot de la grammaire/);
  refuse('nB > 0', /mêle minuscules et majuscules/);
  refuse('n > 0; DROP TABLE x', /n'est pas un opérateur de la grammaire/);
  refuse('"n" > 0', /n'est pas un opérateur de la grammaire/);
  refuse('n * 2 > 0', /n'est pas un opérateur de la grammaire/);
  refuse('n::text = \'1\'', /n'est pas un opérateur de la grammaire|n'est pas à sa place/);
  refuse('inconnue > 0', /ni un mot de la grammaire ni une colonne/);
  refuse('n > 1.5', /« \. » n'est pas un opérateur de la grammaire/);
  refuse('n > 1a', /n'est ni un entier ni un nom/);
});

test('formes mal écrites : refusées', () => {
  refuse('', /prédicat vide/);
  refuse('n = 1 = 1', /deux comparaisons à la suite/);
  refuse('n IN (m, 1)', /ne contient que des littéraux/);
  refuse('t ~ x', /attend une expression régulière écrite entre apostrophes/);
  refuse('t ~ \'a.b\'', /sort des caractères permis/);
  refuse('t ~ \'[a-\'', /est illisible/);
  refuse('n ~ \'1\'', /s'applique à un texte/);
  refuse('t ~ \'a\' ~ \'b\'', /deux « ~ » à la suite/);
  refuse('t = \'non fermée', /chaîne non fermée/);
  refuse('n > 0 m', /est en trop/);
  refuse('n +', /s'arrête au milieu/);
  refuse('n + 1', /doit être une condition/);
  refuse('n AND b', /attend une condition/);
  refuse('t + 1 = 2', /attend un entier/);
  refuse('n IS TRUE', /« IS » est suivi de/);
  refuse('n = 99999999999999999999', /hors des bornes/);
  refuse('donnees = donnees', /une valeur JSON ne se compare pas/);
  refuse('n = t', /entre un/);
  refuse('num_nonnulls() = 0', /au moins un argument/);
  refuse('jsonb_typeof(donnees) = \'array\'', /attend une colonne jsonb/);
  refuse('jsonb_typeof(liste, liste) = \'array\'', /un seul argument/);
  refuse('substr(t, 1) = \'a\'', /trois arguments/);
  refuse('substr(n, 1, 1) = \'a\'', /attend un texte/);
});

test('le compilateur exige un texte et les colonnes de la table', () => {
  assert.throws(() => SqlPredicat.compiler(42, COLONNES), (erreur) => erreur.name === 'ErreurDePredicat');
  assert.throws(() => SqlPredicat.compiler('n > 0'), (erreur) => erreur.name === 'ErreurDePredicat');
});

test('une valeur de colonne du mauvais type est une erreur, jamais une réponse', () => {
  assert.throws(() => evaluer('n > 0', { n: '1' }), /type inattendu/);
  assert.throws(() => SqlPredicat.evaluer(SqlPredicat.compiler('n > 0', COLONNES), {}), /n'a pas de colonne/);
});

test('dateValide : une vraie date AAAA-MM-JJ', () => {
  assert.equal(SqlPredicat.dateValide('2027-02-28'), true);
  assert.equal(SqlPredicat.dateValide('2028-02-29'), true);
  assert.equal(SqlPredicat.dateValide('2027-02-29'), false);
  assert.equal(SqlPredicat.dateValide('2027-13-01'), false);
  assert.equal(SqlPredicat.dateValide('0000-01-01'), false);
  assert.equal(SqlPredicat.dateValide('0001-01-01'), true);
  assert.equal(SqlPredicat.dateValide('0099-12-31'), true);
  assert.equal(SqlPredicat.dateValide('2027-1-01'), false);
  assert.equal(SqlPredicat.dateValide(20270101), false);
});

test('instantCanonique : une seule forme par instant, en UTC', () => {
  assert.equal(SqlPredicat.instantCanonique('2027-12-03T08:12Z'), '2027-12-03T08:12:00.000Z');
  assert.equal(SqlPredicat.instantCanonique('2027-12-03T08:12:05Z'), '2027-12-03T08:12:05.000Z');
  assert.equal(SqlPredicat.instantCanonique('2027-12-03T08:12:05.1Z'), '2027-12-03T08:12:05.100Z');
  assert.equal(SqlPredicat.instantCanonique('2027-12-03T08:12:05.123Z'), '2027-12-03T08:12:05.123Z');
  assert.equal(SqlPredicat.instantCanonique('2027-12-03T08:12:05.1234Z'), null);
  assert.equal(SqlPredicat.instantCanonique('2027-12-03T08:12:05+01:00'), null);
  assert.equal(SqlPredicat.instantCanonique('2027-12-03T24:00:00Z'), null);
  assert.equal(SqlPredicat.instantCanonique('2027-02-29T00:00:00Z'), null);
  assert.equal(SqlPredicat.instantCanonique('2027-12-03'), null);
});
