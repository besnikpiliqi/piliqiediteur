/* Compile les prédicats du dossier cahier/2 par SqlPredicat.compiler, pour generer_schema.py (plan, 1.3 et 1.4).

   Entrée (stdin, JSON en UTF-8) : [{ numero, rang, texte, colonnes }], `colonnes` ayant la forme de SCHEMA.tables.<table>.colonnes.
   Sortie (stdout, JSON en UTF-8) : [{ numero, rang, erreur }] pour chaque prédicat refusé, dans l'ordre de l'entrée ; [] si tous passent.
   Un défaut de l'outil lui-même (entrée illisible, sql.js introuvable) sort en code 2, avec sa raison sur stderr.

   sql.js se charge par vm, comme dans les tests : c'est le même fichier que la page, sans copie. */
'use strict';

const fs = require('fs');
const path = require('path');
const vm = require('vm');

function chargerSqlPredicat() {
  const chemin = path.join(__dirname, '..', 'demo', 'base', 'sql.js');
  const contexte = vm.createContext({});
  vm.runInContext(fs.readFileSync(chemin, 'utf8'), contexte, { filename: chemin });
  return vm.runInContext('SqlPredicat', contexte);
}

function lireEntree() {
  const texte = fs.readFileSync(0).toString('utf8');
  const predicats = JSON.parse(texte);
  if (!Array.isArray(predicats)) {
    throw new Error('l\'entrée est une liste de prédicats');
  }
  predicats.forEach((predicat, rang) => {
    if (predicat === null || typeof predicat !== 'object' || !Number.isInteger(predicat.numero) || !Number.isInteger(predicat.rang)
      || typeof predicat.texte !== 'string' || predicat.colonnes === null || typeof predicat.colonnes !== 'object') {
      throw new Error(`le prédicat n° ${rang + 1} de l'entrée n'a pas la forme { numero, rang, texte, colonnes }`);
    }
  });
  return predicats;
}

function main() {
  let SqlPredicat;
  let predicats;
  try {
    SqlPredicat = chargerSqlPredicat();
    predicats = lireEntree();
  } catch (erreur) {
    process.stderr.write(`compiler_predicats.js : ${erreur.message}\n`);
    process.exitCode = 2;
    return;
  }
  const refus = [];
  predicats.forEach(({ numero, rang, texte, colonnes }) => {
    try {
      SqlPredicat.compiler(texte, colonnes);
    } catch (erreur) {
      if (erreur === null || typeof erreur !== 'object' || erreur.name !== 'ErreurDePredicat') {
        throw erreur;
      }
      refus.push({ numero, rang, erreur: erreur.message });
    }
  });
  process.stdout.write(JSON.stringify(refus), 'utf8');
}

main();
