/* Les référentiels fermés de la page (plan, 1.8 ; étape 1c) : referentiels.js écrit les lignes de la liste « - Lignes : »
   de chaque référentiel de cahier/2, dans le même ordre, champ pour champ ; le moteur d'une page ouverte les a dans
   ses tables ; aucune ligne n'y manque ni n'y est en trop. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { chargerLaPage, lignesDuReferentiel, TABLES_DU_MODULE_1 } = require('./charger.js');
const { ouvrirUnePage, simple } = require('./plateau.js');

const { REFERENTIELS, SCHEMA } = chargerLaPage();

test('referentiels.js a exactement les référentiels de cahier/2 en service', () => {
  const enService = TABLES_DU_MODULE_1.filter((table) => table.startsWith('referentiel_')).sort();
  assert.deepEqual(Object.keys(REFERENTIELS).sort(), enService);
  enService.forEach((table) => assert.ok(SCHEMA.tables[table] !== undefined, table));
});

Object.keys(REFERENTIELS).forEach((table) => {
  test(`${table} : les lignes de cahier/2, dans le même ordre`, () => {
    assert.deepEqual(simple(REFERENTIELS[table]), simple(lignesDuReferentiel(table)));
    const cles = REFERENTIELS[table].map((ligne) => ligne.cle);
    assert.equal(new Set(cles).size, cles.length, 'chaque clé une fois');
    REFERENTIELS[table].forEach((ligne) => {
      assert.ok(Object.isFrozen(ligne));
      Object.keys(ligne).forEach((colonne) => assert.ok(SCHEMA.tables[table].colonnes[colonne] !== undefined, `${table}.${colonne}`));
    });
    assert.ok(Object.isFrozen(REFERENTIELS[table]));
  });

  test(`${table} : la page ouverte l'a dans ses tables`, async () => {
    const plateau = await ouvrirUnePage();
    const dansLeMoteur = simple(plateau.moteur().lignes(table)).map((ligne) => ligne.cle).sort();
    assert.deepEqual(dansLeMoteur, simple(REFERENTIELS[table]).map((ligne) => ligne.cle).sort());
  });
});
