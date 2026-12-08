/* Le catalogue des messages (plan, 1.10 ; ecrans.md ; étape 1c) : demo/messages-fr.json, un objet plat de textes en
   français. Chaque clé que le code de demo/base/ écrit, en entier ou par famille (rôle, transition, événement,
   autorisation hors des cases, mode de l'accès redonné), est au catalogue ; chaque clé du catalogue sert (écrite dans
   le code, d'une famille, ou d'une règle de la base au format refus.<table>.<règle>) ; chaque paramètre :nom est l'un
   de ceux que les gestes donnent ; Messages.texte les remplace tous. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chargerLaPage, leCatalogue, DOSSIER_DE_LA_BASE } = require('./charger.js');
const { ouvrirUnePage } = require('./plateau.js');

const page = chargerLaPage();
const CATALOGUE = leCatalogue();
const PARAMETRES = Object.freeze(['autorisation', 'auteur', 'date', 'etablissement', 'identifiant', 'nom']);
const PREFIXES = Object.freeze(['autorisation', 'avertissement', 'confirmation', 'demonstration', 'notification', 'page', 'refus']);

/** Les sources de demo/base/, sous-dossiers compris, puis celles de demo/ qui disent un message à l'écran (demonstration.js et les app-*.js). */
function sources(dossier = DOSSIER_DE_LA_BASE) {
  const base = fs.readdirSync(dossier, { withFileTypes: true }).flatMap((entree) => {
    const chemin = path.join(dossier, entree.name);
    if (entree.isDirectory()) {
      return sources(chemin);
    }
    return entree.name.endsWith('.js') ? [fs.readFileSync(chemin, 'utf8')] : [];
  });
  if (dossier !== DOSSIER_DE_LA_BASE) {
    return base;
  }
  const demo = path.dirname(DOSSIER_DE_LA_BASE);
  const ecrans = fs.readdirSync(demo).filter((nom) => nom === 'demonstration.js' || /^app-.*\.js$/u.test(nom));
  return [...base, ...ecrans.map((nom) => fs.readFileSync(path.join(demo, nom), 'utf8'))];
}

/** Les clés écrites en entier entre guillemets dans le code, hors des noms de gestes. */
function clesEcrites() {
  const motif = new RegExp(`['\`]((?:${PREFIXES.join('|')})\\.[a-z_.]+)['\`]`, 'gu');
  const gestes = new Set(page.GESTES.noms());
  const cles = new Set();
  sources().forEach((texte) => {
    for (const trouve of texte.matchAll(motif)) {
      if (!gestes.has(trouve[1])) {
        cles.add(trouve[1]);
      }
    }
  });
  return cles;
}

/** Les clés que le code compose par famille. */
function clesDesFamilles() {
  const { __base } = page;
  return new Set([
    ...__base.comptes.ROLES_D_ETABLISSEMENT.map((role) => `confirmation.compte.creer.${role}`),
    ...['compte.suspendre', 'compte.reactiver', 'compte.retirer', 'compte.reintegrer'].map((nom) => `confirmation.${nom}`),
    ...['present', 'absent'].map((mode) => `confirmation.compte.redonner_acces.${mode}`),
    ...__base.lp.EVENEMENTS_DES_NOTIFICATIONS.map((evenement) => `notification.${evenement}`),
    ...__base.droits.AUTORISATIONS_HORS_DES_CASES.map((cle) => `autorisation.${cle}`),
  ]);
}

/** Vrai quand la clé est celle d'une règle de la base : refus.<table>.<règle de la table>. */
function estUneRegleDeLaBase(cle) {
  const [prefixe, table, regle, ...reste] = cle.split('.');
  const definition = page.SCHEMA.tables[table];
  if (prefixe !== 'refus' || reste.length > 0 || definition === undefined) {
    return false;
  }
  return [...definition.unicites.map((u) => u.nom), ...definition.cles.map((c) => c.nom), ...definition.controles.map((c) => c.nom), ...definition.declencheurs].includes(regle);
}

test('le catalogue est un objet plat de textes en français, aux clés en points', () => {
  Object.entries(CATALOGUE).forEach(([cle, texte]) => {
    assert.match(cle, /^[a-z_]+(\.[a-z_]+)+$/u, cle);
    assert.ok(PREFIXES.includes(cle.split('.')[0]), cle);
    assert.equal(typeof texte, 'string', cle);
    assert.equal(texte, texte.trim(), cle);
    assert.ok(texte.length > 0, cle);
    assert.doesNotMatch(texte, /'/u, `${cle} : apostrophe typographique attendue`);
    assert.doesNotMatch(texte, / {2}/u, cle);
  });
  assert.deepEqual([...page.Messages.cles()], Object.keys(CATALOGUE).sort());
});

test('chaque clé écrite par le code ou composée par famille est au catalogue', () => {
  const absentes = [...clesEcrites(), ...clesDesFamilles()].filter((cle) => !Object.prototype.hasOwnProperty.call(CATALOGUE, cle));
  assert.deepEqual(absentes, []);
});

test('chaque clé du catalogue sert', () => {
  const ecrites = clesEcrites();
  const familles = clesDesFamilles();
  const inutiles = Object.keys(CATALOGUE).filter((cle) => !ecrites.has(cle) && !familles.has(cle) && !estUneRegleDeLaBase(cle));
  assert.deepEqual(inutiles, []);
});

test('une clé refus.<table>.<table>_… du catalogue nomme une règle de cette table', () => {
  const cles = Object.keys(CATALOGUE).filter((cle) => {
    const [prefixe, table, motif] = cle.split('.');
    return prefixe === 'refus' && page.SCHEMA.tables[table] !== undefined && typeof motif === 'string' && motif.startsWith(`${table}_`);
  });
  assert.ok(cles.length > 0);
  cles.forEach((cle) => assert.ok(estUneRegleDeLaBase(cle), cle));
});

test('chaque paramètre est l\'un de ceux que les gestes donnent, et Messages.texte les remplace tous', () => {
  Object.entries(CATALOGUE).forEach(([cle, texte]) => {
    const parametres = [...texte.matchAll(/:([a-z_]+)/gu)].map((trouve) => trouve[1]);
    parametres.forEach((nom) => assert.ok(PARAMETRES.includes(nom), `${cle} : paramètre inconnu :${nom}`));
    const valeurs = Object.fromEntries(parametres.map((nom) => [nom, `«${nom}»`]));
    const rendu = page.Messages.texte(cle, valeurs);
    assert.doesNotMatch(rendu, /:[a-z_]+/u, cle);
    parametres.forEach((nom) => assert.ok(rendu.includes(`«${nom}»`), cle));
  });
});

test('Messages.texte : les noms les plus longs d\'abord, une clé absente ou des paramètres mal formés sont un défaut', () => {
  assert.equal(page.Messages.texte('confirmation.administrateur.creer', { nom: 'Ada', identifiant: '12345678' }),
    'Administrateur Ada créé. Son identifiant est 12345678 ; c’est aussi son premier mot de passe, à lui remettre en main propre.');
  assert.equal(page.Messages.texte('page.introuvable'), 'Page introuvable.');
  assert.equal(page.Messages.existe('refus.inconnu'), false);
  assert.equal(page.Messages.existe(42), false);
  assert.throws(() => page.Messages.texte('refus.inconnu'), (erreur) => erreur.detail.motif === 'messages');
  assert.throws(() => page.Messages.texte('page.introuvable', [1]), (erreur) => erreur.detail.motif === 'messages');
  assert.throws(() => page.Messages.texte('page.introuvable', null), (erreur) => erreur.detail.motif === 'messages');
});

test('le libellé d\'une autorisation : celui du référentiel, ou celui du catalogue', async () => {
  const plateau = await ouvrirUnePage();
  const lecteur = plateau.moteur();
  const { droits } = plateau.page.__base;
  assert.equal(droits.libelle(lecteur, 'client.view'), 'Clients : voir');
  assert.equal(droits.libelle(lecteur, 'societe.etablissements.gerer'), lecteur.un('referentiel_autorisations_societe', 'societe.etablissements.gerer').libelle);
  droits.AUTORISATIONS_HORS_DES_CASES.forEach((cle) => assert.equal(droits.libelle(lecteur, cle), CATALOGUE[`autorisation.${cle}`]));
  assert.throws(() => droits.libelle(lecteur, 'cle.inconnue'), (erreur) => erreur.detail.motif === 'autorisation');
});
