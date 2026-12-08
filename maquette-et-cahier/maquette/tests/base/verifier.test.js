/* Les contrôles C6, C7 et C9 de outils/verifier.py (plan, 1.16 ; I3, I4, F4 et m5 de la revue du module 1), lancés
   par python3 sur la maquette ou sur une copie à part, dans un dossier temporaire du système :
   - C6 échoue dans les deux sens : une règle sans message ni raison, une règle listée qui a son message, une règle
     listée qui n'existe pas, un précontrôle dont le message manque, une raison inconnue ; la maquette telle quelle passe ;
   - C7 refuse chaque nom interdit d'un faux app-essai.js, un échec par appel, et le moteur hors de la liste blanche
     de demonstration.js ;
   - C9 refuse un écouteur branché par addEventListener, en propriété on…, ou par ecouter avec un gestionnaire non
     marqué, et un aiguillage qui écrit dans S ; il accepte les gestionnaires marqués, nommés marqués et de registre. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { DOSSIER_DE_LA_MAQUETTE } = require('./charger.js');

const DOSSIER_DES_OUTILS = path.join(DOSSIER_DE_LA_MAQUETTE, 'outils');

/** Lance un programme Python qui importe verifier et imprime un JSON ; rend ce JSON. */
function python(programme) {
  const entete = ['import json, sys', `sys.path.insert(0, ${JSON.stringify(DOSSIER_DES_OUTILS)})`, 'import verifier'].join('\n');
  const env = { ...process.env, PYTHONDONTWRITEBYTECODE: '1', PATH: path.dirname(process.execPath) + path.delimiter + (process.env.PATH || '') };
  const sortie = execFileSync('python3', ['-B', '-c', `${entete}\n${programme}`], { encoding: 'utf8', env, maxBuffer: 64 * 1024 * 1024 });
  return JSON.parse(sortie);
}

/** Une maquette à part, dans un dossier temporaire : demo/ avec les fichiers donnés ; rend le dossier de la maquette. */
function maquetteAPart(fichiers) {
  const racine = fs.mkdtempSync(path.join(os.tmpdir(), 'piliqi-verifier-'));
  const maquette = path.join(racine, 'maquette');
  fs.mkdirSync(path.join(maquette, 'demo'), { recursive: true });
  Object.entries(fichiers).forEach(([nom, texte]) => {
    fs.mkdirSync(path.dirname(path.join(maquette, 'demo', nom)), { recursive: true });
    fs.writeFileSync(path.join(maquette, 'demo', nom), texte, 'utf8');
  });
  return { maquette, retirer: () => fs.rmSync(racine, { recursive: true, force: true }) };
}

const DEMONSTRATION = fs.readFileSync(path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', 'demonstration.js'), 'utf8');

test('C6 : la maquette passe ; chaque écart de REGLES_AU_MESSAGE_GENERIQUE, dans un sens comme dans l\'autre, échoue une fois', () => {
  const resultats = python([
    `c = verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})`,
    'origine = dict(verifier.REGLES_AU_MESSAGE_GENERIQUE)',
    'def essai(changement):',
    '    verifier.REGLES_AU_MESSAGE_GENERIQUE.clear()',
    '    verifier.REGLES_AU_MESSAGE_GENERIQUE.update(origine)',
    '    changement(verifier.REGLES_AU_MESSAGE_GENERIQUE)',
    '    return [e for e in verifier.c6_messages(c) if not e.startswith("C6 : la clé de message")]',
    'resultats = {',
    '  "telle_quelle": essai(lambda r: None),',
    '  "retiree": essai(lambda r: r.pop("users.users_statut_connu")),',
    '  "avec_son_message": essai(lambda r: r.update({"etablissements.etablissements_siret_par_societe": "valeur_du_code"})),',
    '  "inexistante": essai(lambda r: r.update({"etablissements.regle_inexistante": "valeur_du_code"})),',
    '  "precontrole_sans_message": essai(lambda r: r.update({"users.users_statut_connu": ("precontrole", "refus.comptes.message_absent")})),',
    '  "precontrole_mal_forme": essai(lambda r: r.update({"users.users_statut_connu": ("autre", "refus.comptes.pas_actif")})),',
    '  "raison_inconnue": essai(lambda r: r.update({"users.users_statut_connu": "parce_que"})),',
    '}',
    'print(json.dumps(resultats, ensure_ascii=False))',
  ].join('\n'));
  assert.deepEqual(resultats.telle_quelle, []);
  assert.equal(resultats.retiree.length, 1);
  assert.match(resultats.retiree[0], /users_statut_connu de users n'a ni message refus\.users\.users_statut_connu ni raison/u);
  assert.equal(resultats.avec_son_message.length, 1);
  assert.match(resultats.avec_son_message[0], /etablissements_siret_par_societe de etablissements a son message .* et figure dans REGLES_AU_MESSAGE_GENERIQUE/u);
  assert.equal(resultats.inexistante.length, 1);
  assert.match(resultats.inexistante[0], /etablissements\.regle_inexistante de REGLES_AU_MESSAGE_GENERIQUE n'est la règle d'aucune table en service/u);
  assert.equal(resultats.precontrole_sans_message.length, 1);
  assert.match(resultats.precontrole_sans_message[0], /refus\.comptes\.message_absent, absente du catalogue ou du code/u);
  assert.equal(resultats.precontrole_mal_forme.length, 1);
  assert.match(resultats.precontrole_mal_forme[0], /est \('precontrole', clé du message\)/u);
  assert.equal(resultats.raison_inconnue.length, 1);
  assert.match(resultats.raison_inconnue[0], /la raison « parce_que » de users\.users_statut_connu/u);
});

/** Les appels qu'un écran ne fait jamais (C7), un par ligne du faux app-essai.js, avec le nom que C7 donne. */
const APPELS_INTERDITS = Object.freeze([
  ['const tous = Demonstration.comptes();', 'Demonstration.comptes'],
  ['const tous2 = Demonstration[\'comptes\']();', 'Demonstration.comptes'],
  ['const lu = window.__piliqi.lire(\'users\');', '__piliqi'],
  ['const fictives = FICTIF.generer(\'2027-12-03\');', 'FICTIF'],
  ['Persistance.reinitialiser();', 'Persistance'],
  ['const m = Moteur.creer(null, [], {});', 'Moteur'],
  ['DECLENCHEURS.ajouter(\'x\', {});', 'DECLENCHEURS'],
  ['GESTES.declarer(\'x\', {});', 'GESTES.declarer'],
  ['const s = window.sessionStorage;', 'sessionStorage'],
  ['const b = indexedDB.open(\'x\');', 'indexedDB'],
  ['Session.brancherStockage(null);', 'Session.brancherStockage'],
  ['const g = globalThis[\'__ba\' + \'se\'];', 'globalThis['],
  ['const w = window[\'__ba\' + \'se\'];', 'window['],
  ['const lignes = moteur.lignes(\'users\');', 'moteur'],
  ['const t = SCHEMA.tables;', 'SCHEMA.tables'],
  ['tx.inserer(\'users\', {});', 'tx.'],
  ['const base = __base;', '__base'],
  /* Les contournements du second contrôle (sonde s08) : un alias, une déstructuration, un code fait d'un texte, un accès
     calculé ou la fenêtre prise comme une valeur, chacun une fois. */
  ['const D = Demonstration;', 'Demonstration'],
  ['const { comptes } = Demonstration;', 'Demonstration'],
  ['const c = Demonstration?.comptes();', 'Demonstration'],
  ['Demonstration.demarrer(null);', 'Demonstration'],
  ['const G = GESTES;', 'GESTES'],
  ['const { declarer } = GESTES;', 'GESTES'],
  ['GESTES.sceller();', 'GESTES'],
  ['const f = Function(\'return __ba\' + \'se\')();', 'Function('],
  ['const f2 = new Function(\'return 1\');', 'Function('],
  ['const e = eval(\'__ba\' + \'se\');', 'eval('],
  ['const p = self[\'__pi\' + \'liqi\'];', 'self['],
  ['const r = Reflect.get(Lire, \'ici\');', 'Reflect.'],
  ['const s2 = self.sessionStorage;', 'sessionStorage'],
  ['const v = document.defaultView[\'sessionStor\' + \'age\'];', 'defaultView'],
  ['const k = (() => 0).constructor(\'return 1\');', 'constructor'],
  ['setTimeout(\'lire()\', 0);', 'setTimeout ou setInterval d\'un texte'],
  ['const w2 = window;', 'la fenêtre comme une valeur'],
  ['const g2 = globalThis;', 'la fenêtre comme une valeur'],
  ['const s3 = self;', 'la fenêtre comme une valeur'],
  ['const t2 = window.top;', 'la fenêtre comme une valeur'],
  ['const t3 = parent;', 'la fenêtre comme une valeur'],
  /* Un nom interdit atteint par un membre de la fenêtre. */
  ['const tous3 = window.Demonstration.comptes();', 'Demonstration.comptes'],
  ['self.GESTES.declarer(\'y\', {});', 'GESTES.declarer'],
]);

test('C7 : chaque nom interdit d\'un faux app-essai.js échoue une fois, à sa ligne ; un écran sans eux passe', () => {
  const essai = maquetteAPart({
    'app-essai.js': `/* un écran d'essai : Demonstration.comptes() dans un commentaire ne compte pas */\n${APPELS_INTERDITS.map(([appel]) => appel).join('\n')}\nconst permis = Lire.ici('etablissements'); const texte = 'moteur __base FICTIF';\n`,
    'app-propre.js': 'const lu = Lire.ici(\'users\');\nconst fenetre = window.innerWidth;\nconst etat = Demonstration.etat();\nconst pret = Demonstration.prete();\n'
      + 'const geste = GESTES.definition(\'x\');\nconst noms = GESTES.noms();\nsetTimeout(() => lu, 0);\nconst haut = window.innerHeight;\nconst c = window.claude === undefined ? null : window.claude;\n',
    'demonstration.js': DEMONSTRATION,
  });
  try {
    const echecs = python(`print(json.dumps(verifier.c7_lectures_directes(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    assert.equal(echecs.length, APPELS_INTERDITS.length, echecs.join('\n'));
    APPELS_INTERDITS.forEach(([appel, nom], rang) => {
      assert.ok(echecs.some((echec) => echec.startsWith(`C7 : app-essai.js:${rang + 2} nomme « ${nom} »`)), `${appel} : ${echecs.join('\n')}`);
    });
    assert.ok(echecs.every((echec) => echec.startsWith('C7 : app-essai.js:')), 'app-propre.js et demonstration.js passent');
  } finally {
    essai.retirer();
  }
});

test('C7 : demonstration.js ne nomme le moteur que dans Demonstration.comptes et __piliqi.lire', () => {
  const ajout = '\nfunction lectureEnTrop() {\n  return __base.moteur().lignes(\'users\');\n}\nconst moteur = null;\n';
  const essai = maquetteAPart({ 'app-vide.js': '\n', 'demonstration.js': DEMONSTRATION + ajout });
  try {
    const echecs = python(`print(json.dumps(verifier.c7_lectures_directes(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    const ligne = DEMONSTRATION.split('\n').length;
    assert.deepEqual([...echecs].sort(), [
      `C7 : demonstration.js:${ligne + 2} nomme « __base » hors de Demonstration.comptes et de __piliqi.lire, les deux seules lectures directes permises`,
      `C7 : demonstration.js:${ligne + 4} nomme « moteur » hors de Demonstration.comptes et de __piliqi.lire, les deux seules lectures directes permises`,
    ].sort());
  } finally {
    essai.retirer();
  }
});

test('C7 : un fichier des gestes ne nomme jamais le moteur, même par __base : il lit par la transaction et par ses outils', () => {
  const MESSAGE = 'un geste lit par la transaction dans sa cible et son action, et par ses outils dans son rejeu ; il ne lit jamais le moteur hors de la transaction ni de la portée';
  const essai = maquetteAPart({
    'app-vide.js': '\n',
    'demonstration.js': DEMONSTRATION,
    'base/gestes.js': '/* le moteur, nommé dans un commentaire, ne compte pas */\nconst O = __base.outils;\nconst lu = moteur.lignes(\'users\');\n',
    'base/gestes/m99.js': [
      '/* Un geste d\'essai : le moteur dans un commentaire ne compte pas, ni dans une chaîne. */',
      'function roleDuRejeu(outils, compte) {',
      '  return __base.moteur().lire(\'affectations\', { user_id: compte.id })[0];',
      '}',
      'const permis = (tx) => tx.lire(\'users\', () => true); const texte = \'moteur\'; const D = __base.droits;',
      'const { moteur } = __base;',
      '',
    ].join('\n'),
  });
  try {
    const echecs = python(`print(json.dumps(verifier.c7_lectures_directes(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    assert.deepEqual([...echecs].sort(), [
      `C7 : gestes.js:3 nomme « moteur » : ${MESSAGE}`,
      `C7 : gestes/m99.js:3 nomme « moteur » : ${MESSAGE}`,
      `C7 : gestes/m99.js:6 nomme « moteur » : ${MESSAGE}`,
    ].sort());
  } finally {
    essai.retirer();
  }
});

test('C7 : la maquette elle-même passe', () => {
  assert.deepEqual(python(`print(json.dumps(verifier.c7_lectures_directes(verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})), ensure_ascii=False))`), []);
});

const ECOUTER = `function ecouter(cible, evenement, gestionnaire, options) {
  if (marqueDe(gestionnaire) === null) {
    throw new Error('non marqué');
  }
  cible.addEventListener(evenement, gestionnaire, options);
}
`;

test('C9 : un écouteur se branche par ecouter, avec un gestionnaire marqué ; tout autre branchement échoue, à sa ligne', () => {
  const lignes = [
    'const nomme = affichage(() => null);',
    'A.registre = ecrit(\'transition.md\', () => null);',
    'ecouter(document, \'click\', affichage(e => e));',
    'ecouter(document, \'drop\', ecrit(\'transition.md\', e => e));',
    'ecouter(window, \'resize\', nomme);',
    'ecouter(document, \'keydown\', A.registre, true);',
    'ecouter(document, \'click\', aiguillage(e => { A.registre(e.target.dataset); }));',
    'document.addEventListener(\'drop\', e => e);',
    'ecouter(document, \'keydown\', e => e);',
    'ecouter(document, \'click\', inconnu);',
    'ecouter(document, \'click\', aiguillage(e => { S.per = e.target.dataset.p; }));',
    'ecouter(document, \'click\', aiguillage(e => { S.L.push(1); }));',
    'bouton.onclick = () => null;',
    'ecouter(document, \'click\');',
  ];
  const essai = maquetteAPart({ 'app-ui.js': ECOUTER, 'app-essai.js': `${lignes.join('\n')}\n` });
  try {
    const [decompte, echecs] = python(`print(json.dumps(verifier.c9_ecouteurs(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    const attendus = [
      [8, 'branche un écouteur par addEventListener'],
      [9, 'ecouter( reçoit un gestionnaire non marqué'],
      [10, 'ecouter( reçoit un gestionnaire non marqué'],
      [11, 'un aiguillage écrit dans S (« S.per ='],
      [12, 'un aiguillage écrit dans S (« S.L.push('],
      [13, 'pose un gestionnaire en propriété on…'],
      [14, 'ecouter( reçoit la cible, l\'événement et le gestionnaire marqué'],
    ];
    assert.equal(echecs.length, attendus.length, echecs.join('\n'));
    attendus.forEach(([ligne, texte]) => {
      assert.ok(echecs.some((echec) => echec.startsWith(`C9 : app-essai.js:${ligne} `) && echec.includes(texte)), `ligne ${ligne} : ${texte}\n${echecs.join('\n')}`);
    });
    assert.deepEqual(decompte, { ecouter: 10, affichage: 1, ecrit: 1, nom: 1, registre: 1, aiguillage: 3 });
  } finally {
    essai.retirer();
  }
});

test('C9 : sans définition d\'ecouter, tout addEventListener échoue', () => {
  const essai = maquetteAPart({ 'app-essai.js': 'window.addEventListener(\'resize\', () => null);\n' });
  try {
    const [, echecs] = python(`print(json.dumps(verifier.c9_ecouteurs(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    assert.deepEqual(echecs, [
      'C9 : aucun app-*.js ne définit function ecouter(cible, evenement, gestionnaire, options), par où passe tout écouteur d\'événement',
      'C9 : app-essai.js:1 branche un écouteur par addEventListener ; le brancher par ecouter(cible, evenement, gestionnaire marqué)',
    ]);
  } finally {
    essai.retirer();
  }
});

test('C9 : la maquette elle-même passe, et chacun de ses écouteurs est marqué', () => {
  const [decompte, echecs] = python(`print(json.dumps(verifier.c9_ecouteurs(verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})), ensure_ascii=False))`);
  assert.deepEqual(echecs, []);
  assert.deepEqual(decompte, { ecouter: 23, affichage: 10, aiguillage: 10, ecrit: 1, nom: 2 });
});

test('C9 : une fonction de registre écrite juste après un commentaire est vue au premier niveau, marquée ou non', () => {
  const essai = maquetteAPart({
    'app-essai.js': '/* un commentaire\n   sur deux lignes */\nA.apresUnCommentaire = () => null;\n// un autre\nF.marquee = affichage(() => null);\nfunction f() {\n  I.dedans = () => null;\n}\n',
  });
  try {
    const [definitions] = python(`print(json.dumps(verifier.registres_marques(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    assert.deepEqual(definitions.map(({ ligne, registre, cle, marque }) => [ligne, registre, cle, marque]), [
      [3, 'A', 'apresUnCommentaire', null],
      [5, 'F', 'marquee', 'affichage'],
    ]);
  } finally {
    essai.retirer();
  }
});
