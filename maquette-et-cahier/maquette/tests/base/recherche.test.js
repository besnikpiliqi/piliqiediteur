/* La recherche sans casse ni accents de la maquette : l'unique pliage de toutes ses recherches (pnorm de app-ui.js,
   base/recherche.js) reproduit la fonction SQL sans_casse_ni_accents de PILIQI (cahier/2-base-de-donnees/
   0-reglages-et-fonctions-de-la-base.md) : décomposition NFD, retrait des cinq blocs de diacritiques, minuscules,
   puis remplacement de æ œ ß ø đ ð ħ ı ł ŀ ŧ þ et des apostrophes typographiques. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chargerLaPage, DOSSIER_DE_LA_MAQUETTE } = require('./charger.js');

const { Recherche } = chargerLaPage();
const plier = (texte) => Recherche.sansCasseNiAccents(texte);
/** « colonne like %terme% » : la colonne et le terme passent tous deux par le pliage, comme à la fonction SQL. */
const trouve = (colonne, terme) => plier(colonne).includes(plier(terme));

test('recherche : « oeuf » trouve « Œuf », « creme » trouve « Crème », « ECRAN » trouve « écran », « l\'ile » trouve « L’Île »', () => {
  assert.equal(trouve('Œuf', 'oeuf'), true);
  assert.equal(trouve('Crème', 'creme'), true);
  assert.equal(trouve('écran', 'ECRAN'), true);
  assert.equal(trouve('L’Île', 'l\'ile'), true);
  assert.equal(trouve('Œuf', 'ŒUF'), true);
  assert.equal(trouve('oeuf', 'Œuf'), true);
});

test('recherche : un terme qui n\'est pas dans la colonne ne la trouve pas, accents ou non', () => {
  assert.equal(trouve('Crème', 'cremeux'), false);
  assert.equal(trouve('écran', 'ecrans'), false);
  assert.equal(trouve('Œuf', 'oeufs'), false);
});

test('recherche : chaque lettre que la décomposition ne sépare d\'aucun accent, et chaque apostrophe, se remplace comme le fait la fonction SQL', () => {
  const attendus = {
    'æ': 'ae', 'Æ': 'ae', 'œ': 'oe', 'Œ': 'oe', 'ß': 'ss', 'ẞ': 'ss', 'ø': 'o', 'Ø': 'o', 'đ': 'd', 'Đ': 'd', 'ð': 'd', 'Ð': 'd', 'ħ': 'h', 'Ħ': 'h',
    'ı': 'i', 'ł': 'l', 'Ł': 'l', 'ŀ': 'l', 'Ŀ': 'l', 'ŧ': 't', 'Ŧ': 't', 'þ': 'th', 'Þ': 'th', '’': '\'', '‘': '\'', 'ʼ': '\'',
  };
  Object.entries(attendus).forEach(([lettre, plie]) => assert.equal(plier(lettre), plie, lettre));
  assert.equal(plier('Straße Œuvre Ærø Þórr'), 'strasse oeuvre aero thorr');
});

test('recherche : les diacritiques des cinq blocs sont retirés après la décomposition, le reste du texte reste', () => {
  /* Un combinant de chaque bloc : U+0300, U+1AB0, U+1DC0, U+20D0 et U+FE20. */
  ['̀', '᪰', '᷀', '⃐', '︠'].forEach((combinant) => assert.equal(plier(`a${combinant}b`), 'ab', combinant.codePointAt(0).toString(16)));
  assert.equal(plier('éèêëàâäîïôöùûüÿçñÉÈÊËÀÂÄÎÏÔÖÙÛÜŸÇÑ'), 'eeeeaaaiioouuuycneeeeaaaiioouuuycn');
  assert.equal(plier('İ'), 'i');
  assert.equal(plier('é'), 'e');
});

test('recherche : un texte sans accents ni majuscules reste tel quel, les chiffres, espaces et symboles aussi, et une valeur absente donne le texte vide', () => {
  assert.equal(plier('abc 123 - x/y_z'), 'abc 123 - x/y_z');
  assert.equal(plier(''), '');
  assert.equal(plier(null), '');
  assert.equal(plier(undefined), '');
  assert.equal(plier(42), '42');
});

test('recherche : le pliage est idempotent, et plier colonne puis terme revient à plier ensemble', () => {
  ['Œuf', 'L’Île d\'Ÿ', 'Straße', 'Ærø', 'ÀÉÎÕÜ', 'ŀŧþ'].forEach((texte) => assert.equal(plier(plier(texte)), plier(texte), texte));
});

test('recherche : toutes les recherches de la maquette passent par ce pliage, aucune n\'écrit le sien', () => {
  const dossier = path.join(DOSSIER_DE_LA_MAQUETTE, 'demo');
  const fichiers = fs.readdirSync(dossier).filter((nom) => /^app-.*\.js$/u.test(nom));
  assert.ok(fichiers.length > 20);
  fichiers.forEach((nom) => {
    const texte = fs.readFileSync(path.join(dossier, nom), 'utf8');
    assert.equal(/normalize\(\s*['"]NFD['"]\s*\)/u.test(texte), false, `${nom} : un pliage écrit à la main ; appeler pnorm (base/recherche.js)`);
  });
  assert.match(fs.readFileSync(path.join(dossier, 'app-ui.js'), 'utf8'), /const pnorm = Recherche\.sansCasseNiAccents;/u);
});
