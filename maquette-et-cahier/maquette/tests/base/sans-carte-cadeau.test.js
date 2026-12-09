/* Aucune carte cadeau ni aucun bon d'achat dans la maquette (catalogue.md : « PILIQI ne vend ni carte cadeau ni bon
   d'achat, pas même comme un produit ordinaire : aucun produit, aucun mode de paiement ni aucun écran ne sert à en
   vendre ou à en encaisser, et la maquette, la démonstration et les données d'exemple n'en montrent aucun » ; règle G3,
   correction 7). Chaque fichier de demo/ (écrans, base, données fictives, catalogue des messages, styles, outils de
   construction) est lu en entier : aucun ne nomme une carte cadeau, une carte-cadeau, un chèque cadeau ou un bon
   d'achat ; le seul bon est le bon d'avoir d'un retour, que ce contrôle laisse passer. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { DOSSIER_DE_LA_MAQUETTE } = require('./charger.js');

/** Les noms d'une carte cadeau ou d'un bon d'achat, au singulier comme au pluriel, avec ou sans trait d'union. */
const MOTIF = /cartes?[\s-]+cadeaux?|ch[eè]ques?[\s-]+cadeaux?|bons?\s+d[’']\s?achats?|gift\s*cards?/giu;
const EXTENSIONS = new Set(['.js', '.json', '.css', '.py', '.html', '.txt', '.md']);

/** Chaque fichier texte de demo/, sous-dossiers compris, avec son chemin relatif à demo/. */
function fichiersDeDemo() {
  const demo = path.join(DOSSIER_DE_LA_MAQUETTE, 'demo');
  const lire = (dossier) => fs.readdirSync(dossier, { withFileTypes: true }).flatMap((entree) => {
    const chemin = path.join(dossier, entree.name);
    if (entree.isDirectory()) {
      return lire(chemin);
    }
    return EXTENSIONS.has(path.extname(entree.name)) ? [[path.relative(demo, chemin), fs.readFileSync(chemin, 'utf8')]] : [];
  });
  return lire(demo);
}

test('catalogue.md : la maquette ne montre ni carte cadeau ni bon d’achat ; aucun produit, aucun mode de paiement, aucun écran ni aucune donnée d’exemple de demo/ n’en nomme (correction 7, G3)', () => {
  const fichiers = fichiersDeDemo();
  assert.ok(fichiers.some(([nom]) => nom === 'app-etab.js'), 'le contrôle lit les écrans (app-etab.js, où étaient les catalogues d’exemple)');
  assert.ok(fichiers.some(([nom]) => nom === path.join('fictif', 'm01.js')), 'le contrôle lit les données fictives');
  assert.ok(fichiers.some(([nom]) => nom === 'messages-fr.json'), 'le contrôle lit le catalogue des messages');
  const trouves = fichiers.flatMap(([nom, texte]) => [...texte.matchAll(MOTIF)].map((trouve) => `${nom} : ${trouve[0]}`));
  assert.deepEqual(trouves, [], 'aucune carte cadeau ni aucun bon d’achat');
});

test('le contrôle des cartes cadeaux reconnaît chaque façon de les écrire, et laisse passer le bon d’avoir et l’emballage cadeau (correction 7, G3)', () => {
  const vus = (texte) => [...texte.matchAll(MOTIF)].map((trouve) => trouve[0]);
  ['Carte cadeau jeux 25 €', 'cartes cadeaux', 'carte-cadeau', 'Chèque cadeau', 'cheques-cadeaux', 'bon d’achat', 'Bons d\'achats', 'gift card', 'GiftCards']
    .forEach((texte) => assert.equal(vus(texte).length, 1, texte));
  ['bon d’avoir', 'Emballage cadeau', 'Carte microSD 128 Go', 'Carte bancaire', 'achat d’une carte', 'bon de commande']
    .forEach((texte) => assert.deepEqual(vus(texte), [], texte));
});
