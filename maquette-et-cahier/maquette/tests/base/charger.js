/* Chargement de la base de la maquette pour les tests Node (plan, 1.17) : les fichiers de demo/base/, dans l'ordre de
   build.py, dans un contexte vm à part (le moteur seul, ou toute la page avec son catalogue des messages) ; les lignes
   des référentiels, lues dans le dossier cahier/2-base-de-donnees/ par generer_schema.py.
   Ce fichier n'est pas un test : node --test ne lance que les fichiers *.test.js. */
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { execFileSync } = require('node:child_process');

const DOSSIER_DE_LA_MAQUETTE = path.join(__dirname, '..', '..');
const DOSSIER_DE_LA_BASE = path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', 'base');
const CAHIER_2 = path.join(DOSSIER_DE_LA_MAQUETTE, '..', 'cahier', '2-base-de-donnees');
/** Le fichier des contrôles de la nuit qui ne sont propres à aucune table ; ceux d'une table sont dans « ## Contrôle de la nuit » de son fichier. */
const FICHIER_DU_CONTROLE = path.join(CAHIER_2, '0-controle-verifier-isolation.md');
const PARTIES = Array.from({ length: 16 }, (_, rang) => `declencheurs/p${String(rang + 1).padStart(2, '0')}.js`);

/** Les 19 tables que le module 1 met en service, dans l'ordre de leurs fichiers de cahier/2 (parties, puis tableau de la partie). */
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
 * Un contexte neuf avec la base de la maquette : Empreinte (les tirages du moteur), SCHEMA, SqlPredicat, DECLENCHEURS
 * (avec les déclencheurs des parties, sauf { parties: false }, pour un schéma fait par le test), Moteur et les classes
 * d'erreur.
 */
function chargerLaBase({ parties = true } = {}) {
  const contexte = vm.createContext({});
  const fichiers = ['empreinte.js', 'schema.js', 'sql.js', 'declencheurs.js', ...(parties ? PARTIES : []), 'moteur.js'];
  fichiers.forEach((fichier) => vm.runInContext(source(fichier), contexte, { filename: fichier }));
  return vm.runInContext(`({ Empreinte, SCHEMA, SqlPredicat, DECLENCHEURS, Moteur, RefusBase, RefusMetier, RefusAutorisation,
    Introuvable, ErreurTechnique })`, contexte);
}

/** La liste des fichiers de la page (demo/fichiers-de-la-page.json), la même que celle de build.py (plan, 1.2). */
const LISTE_DES_FICHIERS = JSON.parse(fs.readFileSync(path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', 'fichiers-de-la-page.json'), 'utf8'));
/**
 * Les fichiers de la base et des données fictives, dans l'ordre de build.py, par leur chemin depuis demo/base/
 * (« moteur.js », « ../fictif/m01.js ») ; la démonstration (le DOM) ne se charge pas ici.
 */
const FICHIERS_DE_LA_PAGE = Object.freeze([
  ...LISTE_DES_FICHIERS.base.map((fichier) => fichier.replace(/^base\//u, '')),
  ...LISTE_DES_FICHIERS.fictif.map((fichier) => `../${fichier}`),
]);
/**
 * Les gestes « transition.<clé> » (gestes/transitions.js) ne servent qu'au marquage des fonctions de l'écran ; la page
 * des tests de la base ne les charge pas (son catalogue est celui des gestes réels), sauf { transitions: true }.
 */
const FICHIER_DES_TRANSITIONS = 'gestes/transitions.js';
const CATALOGUE = path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', 'messages-fr.json');

const scripts = new Map();
function script(fichier) {
  if (!scripts.has(fichier)) {
    scripts.set(fichier, new vm.Script(source(fichier), { filename: fichier }));
  }
  return scripts.get(fichier);
}

let catalogue = null;
/** Le catalogue des messages, tel que build.py l'intégrera (constante MESSAGES_FR). */
function leCatalogue() {
  if (catalogue === null) {
    catalogue = JSON.parse(fs.readFileSync(CATALOGUE, 'utf8'));
  }
  return catalogue;
}

/**
 * Aucun test ne dépend du hasard ni de l'heure réelle : dans la page, Math.random, Date.now et new Date() sans
 * argument lèvent une erreur ; new Date(instant) reste permis (calculs sur un instant donné). La page n'a ni crypto ni
 * minuterie, hors celles qu'un test lui donne (chargerLaPage, `minuteries`).
 */
const SANS_HASARD_NI_HEURE_REELLE = new vm.Script(`(() => {
  const interdit = (nom) => () => { throw new Error('la base de la maquette ne lit ni le hasard ni l\\'heure réelle : ' + nom); };
  Math.random = interdit('Math.random');
  const DateDuMoteur = Date;
  class DateSansHeureReelle extends DateDuMoteur {
    constructor(...valeurs) {
      if (valeurs.length === 0) {
        interdit('new Date()')();
      }
      super(...valeurs);
    }
  }
  DateSansHeureReelle.now = interdit('Date.now');
  globalThis.Date = DateSansHeureReelle;
})();`, { filename: 'sans-hasard-ni-heure-reelle.js' });

/** Les minuteries d'un navigateur qu'un test peut donner à la page (chargerLaPage, `minuteries`). */
const NOMS_DES_MINUTERIES = Object.freeze(['setTimeout', 'clearTimeout', 'setInterval', 'clearInterval', 'queueMicrotask', 'requestAnimationFrame', 'cancelAnimationFrame']);

/** La liste des numéros fictifs (fictif/numeros-fictifs.json), celle que build.py intègre à la page. */
function lesNumerosFictifs() {
  return JSON.parse(fs.readFileSync(path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', 'fictif', 'numeros-fictifs.json'), 'utf8'));
}

/**
 * Une page neuve, comme un onglet : tous les fichiers de base/ dans l'ordre de build.py, avec le catalogue des
 * messages, dans un contexte vm à part, sans hasard ni heure réelle ; avec { transitions: true }, aussi les gestes de
 * transition. `console` reçoit ce que la page inscrirait à la console. Comme la page construite, le catalogue des
 * gestes se scelle une fois les fichiers chargés : un test qui déclare ses propres gestes le fait dans
 * avantLeScellement(noms globaux de la page), appelé juste avant. `repertoire` ajoute, au chargement, les SIRET d'un
 * monde de test et leurs entrées au répertoire Sirene simulé (Services.insee), après ceux de numeros-fictifs.json :
 * la page n'a aucun moyen d'en ajouter une fois chargée. `minuteries` donne à la page les minuteries d'un navigateur
 * (setTimeout, clearTimeout, setInterval, clearInterval, queueMicrotask, requestAnimationFrame, cancelAnimationFrame),
 * toutes tenues par le test, qui les lance quand il veut : sans elles, la page n'en a aucune. Rend les noms globaux de
 * la page.
 */
function chargerLaPage({ console: consoleDeLaPage = { error: () => {} }, transitions = false, avantLeScellement = null, repertoire = [], minuteries = null } = {}) {
  const contexte = vm.createContext({ console: consoleDeLaPage });
  if (minuteries !== null) {
    NOMS_DES_MINUTERIES.forEach((nom) => {
      if (typeof minuteries[nom] !== 'function') {
        throw new Error(`chargerLaPage : la minuterie ${nom} manque`);
      }
      contexte[nom] = minuteries[nom];
    });
  }
  SANS_HASARD_NI_HEURE_REELLE.runInContext(contexte);
  vm.runInContext(`const MESSAGES_FR = Object.freeze(${JSON.stringify(leCatalogue())});`, contexte, { filename: 'messages-fr.json' });
  vm.runInContext(`const TABLES_EN_SERVICE = Object.freeze(${JSON.stringify(JSON.parse(fs.readFileSync(path.join(DOSSIER_DE_LA_BASE, 'tables-en-service.json'), 'utf8')))});`, contexte, { filename: 'tables-en-service.json' });
  const numeros = lesNumerosFictifs();
  vm.runInContext(`const NUMEROS_FICTIFS = Object.freeze(${JSON.stringify({ ...numeros, siret: [...numeros.siret, ...repertoire] })});`, contexte, { filename: 'numeros-fictifs.json' });
  FICHIERS_DE_LA_PAGE.filter((fichier) => transitions || fichier !== FICHIER_DES_TRANSITIONS).forEach((fichier) => script(fichier).runInContext(contexte));
  const page = vm.runInContext(`({ SCHEMA, SqlPredicat, DECLENCHEURS, Moteur, RefusBase, RefusMetier, RefusAutorisation, Introuvable,
    ErreurTechnique, Empreinte, Numeros, Recherche, REFERENTIELS, __base, Session, Lire, LP, Autorisations, Messages, GESTES, GESTES_DES_ECRANS, serveur,
    Persistance, Onglets, MESSAGES_FR, TABLES_EN_SERVICE, NUMEROS_FICTIFS, Services, SERVICES_DES_ECRANS, Horloge, FICTIF, globalThis })`, contexte);
  if (avantLeScellement !== null) {
    avantLeScellement(page);
  }
  page.GESTES.sceller();
  return page;
}

/**
 * Le début d'un programme Python qui lit le dossier de cahier/2 : `fichiers` (nom de fichier → texte) et
 * `modifie(avant, apres, fichier=None)`, une copie du dossier où `avant`, écrit une seule fois (dans `fichier`, ou dans
 * un seul fichier du dossier), devient `apres`. Un essai qui doit échouer lit la copie par generer_schema.lire.
 */
const PROGRAMME_DU_DOSSIER = [
  'import json, sys',
  `sys.path.insert(0, ${JSON.stringify(path.join(DOSSIER_DE_LA_MAQUETTE, 'outils'))})`,
  'import generer_schema',
  `fichiers = generer_schema.lire_dossier(${JSON.stringify(CAHIER_2)})`,
  'def modifie(avant, apres, fichier=None):',
  '    noms = [n for n, t in fichiers.items() if (fichier is None or n == fichier) and avant in t]',
  '    assert len(noms) == 1 and fichiers[noms[0]].count(avant) == 1, (fichier, avant, noms)',
  '    copie = dict(fichiers)',
  '    copie[noms[0]] = fichiers[noms[0]].replace(avant, apres)',
  '    return copie',
];

const referentiels = new Map();
/** Les lignes de la liste « - Lignes : » d'un référentiel de cahier/2 (le fichier de la table), lues par generer_schema.py (sans __pycache__). */
function lignesDuReferentiel(table) {
  if (!referentiels.has(table)) {
    const programme = [
      ...PROGRAMME_DU_DOSSIER,
      `print(json.dumps(generer_schema.lignes_du_referentiel(fichiers, ${JSON.stringify(table)}), ensure_ascii=False))`,
    ].join('\n');
    const env = { ...process.env, PYTHONDONTWRITEBYTECODE: '1', PATH: path.dirname(process.execPath) + path.delimiter + (process.env.PATH || '') };
    const sortie = execFileSync('python3', ['-B', '-c', programme], { encoding: 'utf8', env });
    referentiels.set(table, Object.freeze(JSON.parse(sortie)));
  }
  return referentiels.get(table);
}

module.exports = {
  chargerLaBase, chargerLaPage, leCatalogue, lignesDuReferentiel, TABLES_DU_MODULE_1, NOMS_DES_MINUTERIES, FICHIERS_DE_LA_PAGE, DOSSIER_DE_LA_MAQUETTE, DOSSIER_DE_LA_BASE, CAHIER_2, FICHIER_DU_CONTROLE, PROGRAMME_DU_DOSSIER, CATALOGUE,
};
