/* Outils communs des sondes du troisième contrôle : ouvre une page de la copie de travail (argument 1 : dossier
   maquette-et-cahier/maquette de la copie), comme le font les tests de la base. */
'use strict';
const path = require('node:path');
const racine = process.env.MAQUETTE || process.argv[2];
if (!racine) {
  throw new Error('usage : node <sonde> <dossier maquette-et-cahier/maquette>');
}
const plateau = require(path.join(racine, 'tests/base/plateau.js'));
const contexte = require(path.join(racine, 'tests/base/contexte.js'));
const charger = require(path.join(racine, 'tests/base/charger.js'));
let compteur = 900;
function jetonNeuf() {
  compteur += 1;
  return contexte.uuidFictif(compteur);
}
function montrer(nom, valeur) {
  console.log(`${nom} : ${JSON.stringify(valeur)}`);
}
let echecs = 0;
function verifier(nom, condition, detail) {
  console.log(`${condition ? 'OK   ' : 'ÉCART'} ${nom}${detail === undefined ? '' : ` — ${typeof detail === 'string' ? detail : JSON.stringify(detail)}`}`);
  if (!condition) {
    echecs += 1;
  }
}
function bilan() {
  console.log(`--- ${echecs} écart(s)`);
}
module.exports = { racine, ...plateau, contexte, charger, jetonNeuf, montrer, verifier, bilan };
