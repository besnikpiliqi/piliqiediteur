// Liste les colonnes secrètes du schéma et la projection de quelques tables du module 1.
'use strict';
const path = require('node:path');
const racine = process.argv[2];
const { chargerLaPage } = require(path.join(racine, 'tests/base/charger.js'));
const page = chargerLaPage();
console.log('SECRETES', JSON.stringify(page.__base.sortie.SECRETES));
for (const table of ['users', 'identifiants', 'affectations', 'journal_audit', 'notifications', 'societes', 'etablissements', 'actions_traitees_de_la_societe', 'sirets_etablissements', 'periodes_activite', 'traces_audit', 'autorisations_societe', 'autorisations_affectations', 'regimes_tva_societe']) {
  try {
    console.log(table, JSON.stringify(page.__base.lectures.projectionDe(table).map((e) => `${e.cle}:${e.sorte}`)));
  } catch (e) { console.log(table, 'ERREUR', e.message); }
}
