/* Les libellés de l'heure des territoires (outillage.md, « une page qui montre des heures de plusieurs calendriers prend
   Paris pour référence et nomme toute autre heure (« 20:00 (heure de la Martinique) » ; « heure de Saint-Martin », «
   heure de Saint-Barthélemy », « heure de Saint-Pierre-et-Miquelon ») » ; correction 7, A4). Chaque libellé « heure
   de … » qu'écrit le code de la maquette (demo/, écrans et base) est l'un de ceux des dix territoires, écrit comme la
   règle l'écrit ; chaque territoire du calendrier de la maquette a le sien. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chargerLaPage, DOSSIER_DE_LA_MAQUETTE } = require('./charger.js');

/** Le libellé de l'heure de chaque territoire du calendrier : la règle (outillage.md) et les noms de ses territoires. */
const LIBELLES = Object.freeze({
  metropole: 'heure de Paris',
  corse: 'heure de Paris',
  guadeloupe: 'heure de la Guadeloupe',
  martinique: 'heure de la Martinique',
  guyane: 'heure de la Guyane',
  reunion: 'heure de La Réunion',
  mayotte: 'heure de Mayotte',
  saint_martin: 'heure de Saint-Martin',
  saint_barthelemy: 'heure de Saint-Barthélemy',
  saint_pierre_et_miquelon: 'heure de Saint-Pierre-et-Miquelon',
});
const PERMIS = new Set(Object.values(LIBELLES));

/** Un libellé « heure de … » suivi d'un nom propre (une majuscule), jusqu'à la fin du nom. */
const MOTIF = /heure d(?:e|u) ((?:la |La |l’|l')?[A-ZÉ][^\s)»"'`<>,.;:]*(?: [A-ZÉ][^\s)»"'`<>,.;:]*)*)/gu;

/** Les sources de demo/ : les écrans (app-*.js, demonstration.js) et la base (base/, sous-dossiers compris), sans fictif/. */
function sources() {
  const demo = path.join(DOSSIER_DE_LA_MAQUETTE, 'demo');
  const lire = (dossier) => fs.readdirSync(dossier, { withFileTypes: true }).flatMap((entree) => {
    const chemin = path.join(dossier, entree.name);
    if (entree.isDirectory()) {
      return lire(chemin);
    }
    return entree.name.endsWith('.js') ? [[path.relative(demo, chemin), fs.readFileSync(chemin, 'utf8')]] : [];
  });
  const ecrans = fs.readdirSync(demo).filter((nom) => nom === 'demonstration.js' || /^app-.*\.js$/u.test(nom))
    .map((nom) => [nom, fs.readFileSync(path.join(demo, nom), 'utf8')]);
  return [...ecrans, ...lire(path.join(demo, 'base'))];
}

test('libellés de l’heure : chaque « heure de … » de la maquette est le libellé d’un des dix territoires, écrit comme outillage.md l’écrit (heure de Saint-Martin, de Saint-Barthélemy, de Saint-Pierre-et-Miquelon) (correction 7, A4)', () => {
  const trouves = [];
  sources().forEach(([fichier, texte]) => {
    for (const trouve of texte.matchAll(MOTIF)) {
      trouves.push([fichier, trouve[0]]);
    }
  });
  assert.ok(trouves.some(([, libelle]) => libelle === 'heure de Paris'), 'la maquette écrit « heure de Paris » (le contrôle n’est pas vide)');
  const etrangers = trouves.filter(([, libelle]) => !PERMIS.has(libelle));
  assert.deepEqual(etrangers, [], 'chaque libellé d’heure est celui d’un territoire, écrit comme la règle');
});

test('libellés de l’heure : chaque territoire du calendrier de la maquette a son libellé, et les dix sont ceux de la règle (correction 7, A4)', () => {
  const page = chargerLaPage();
  /* Calendrier est une constante de la page (demo/base/calendrier.js), lue par une fonction de son contexte. */
  const territoires = Object.keys(new page.globalThis.Function('return Calendrier.FUSEAUX;')()).sort();
  assert.deepEqual(territoires, Object.keys(LIBELLES).sort(), 'les dix territoires du calendrier');
  assert.equal(LIBELLES.saint_martin, 'heure de Saint-Martin');
  assert.equal(LIBELLES.saint_barthelemy, 'heure de Saint-Barthélemy');
  assert.equal(LIBELLES.saint_pierre_et_miquelon, 'heure de Saint-Pierre-et-Miquelon');
});
