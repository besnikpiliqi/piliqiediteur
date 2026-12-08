/* Chargement de la base de la maquette pour les tests Node (plan, 1.17) : les fichiers de demo/base/, dans l'ordre de
   build.py, dans un contexte vm à part ; les lignes des référentiels, lues dans cahier/2 par generer_schema.py.
   Ce fichier n'est pas un test : node --test ne lance que les fichiers *.test.js. */
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { execFileSync } = require('node:child_process');

const DOSSIER_DE_LA_MAQUETTE = path.join(__dirname, '..', '..');
const DOSSIER_DE_LA_BASE = path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', 'base');
const CAHIER_2 = path.join(DOSSIER_DE_LA_MAQUETTE, '..', 'cahier', '2-base-de-donnees.md');
const PARTIES = Array.from({ length: 16 }, (_, rang) => `declencheurs/p${String(rang + 1).padStart(2, '0')}.js`);

/** Les 19 tables que le module 1 met en service, dans l'ordre de cahier/2. */
const TABLES_DU_MODULE_1 = Object.freeze([
  'societes', 'regimes_tva_societe', 'etablissements', 'users', 'identifiants', 'sirets_etablissements',
  'periodes_activite', 'affectations', 'autorisations_affectations', 'autorisations_societe',
  'referentiel_autorisations_etablissement', 'referentiel_autorisations_societe', 'sequences_documents',
  'journal_audit', 'tetes_journal_audit', 'traces_audit', 'actions_traitees', 'actions_traitees_de_la_societe',
  'notifications',
]);

const sources = new Map();
function source(fichier) {
  if (!sources.has(fichier)) {
    sources.set(fichier, fs.readFileSync(path.join(DOSSIER_DE_LA_BASE, fichier), 'utf8'));
  }
  return sources.get(fichier);
}

/**
 * Un contexte neuf avec la base de la maquette : SCHEMA, SqlPredicat, DECLENCHEURS (avec les déclencheurs des parties,
 * sauf { parties: false }, pour un schéma fait par le test), Moteur et les classes d'erreur.
 */
function chargerLaBase({ parties = true } = {}) {
  const contexte = vm.createContext({});
  const fichiers = ['schema.js', 'sql.js', 'declencheurs.js', ...(parties ? PARTIES : []), 'moteur.js'];
  fichiers.forEach((fichier) => vm.runInContext(source(fichier), contexte, { filename: fichier }));
  return vm.runInContext(`({ SCHEMA, SqlPredicat, DECLENCHEURS, Moteur, RefusBase, RefusMetier, RefusAutorisation,
    Introuvable, ErreurTechnique })`, contexte);
}

const referentiels = new Map();
/** Les lignes de la liste « - Lignes : » d'un référentiel de cahier/2, lues par generer_schema.py (sans __pycache__). */
function lignesDuReferentiel(table) {
  if (!referentiels.has(table)) {
    const programme = [
      'import json, sys',
      `sys.path.insert(0, ${JSON.stringify(path.join(DOSSIER_DE_LA_MAQUETTE, 'outils'))})`,
      'import generer_schema',
      `texte = open(${JSON.stringify(CAHIER_2)}, encoding='utf-8').read()`,
      `print(json.dumps(generer_schema.lignes_du_referentiel(texte, ${JSON.stringify(table)}), ensure_ascii=False))`,
    ].join('\n');
    const env = { ...process.env, PYTHONDONTWRITEBYTECODE: '1', PATH: path.dirname(process.execPath) + path.delimiter + (process.env.PATH || '') };
    const sortie = execFileSync('python3', ['-B', '-c', programme], { encoding: 'utf8', env });
    referentiels.set(table, Object.freeze(JSON.parse(sortie)));
  }
  return referentiels.get(table);
}

module.exports = { chargerLaBase, lignesDuReferentiel, TABLES_DU_MODULE_1, DOSSIER_DE_LA_BASE, CAHIER_2 };
