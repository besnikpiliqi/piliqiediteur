/* Ce que verifier.py (plan, 1.16) ne peut lire que dans la page : charge la base de la maquette comme les tests Node
   (tests/base/charger.js, un contexte vm sans hasard ni heure réelle) et écrit en JSON, sur la sortie standard :
   - les tables de SCHEMA, leurs règles et la partie de cahier/2 de chacune (C2 à C5, C11, C12) ;
   - le niveau, les colonnes et les clés de chaque table, d'où C11 tire la portée de chaque clé
     (generer_schema.portee_de_la_cle) et les tests qu'en écrit cles-de-la-societe.test.js ;
   - le moteur sur les tables en service, ses écarts au registre des déclencheurs et ses cascades (C4, C5) ;
   - les clés de messages que le code écrit ou compose, celles du catalogue et celles des règles de la base (C6) ;
   - le catalogue des gestes, avec leur jeton (C9) ;
   - les lignes des référentiels (C14) ;
   - les numéros que portent les lignes fictives (C13) ;
   - les cas de chaque table en service, avec leurs titres : C12 compte les refusés, C11 en tire les noms des tests de
     regles.test.js que cite cahier/6.
   Il n'écrit rien d'autre et ne modifie aucun fichier. */
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const { chargerLaPage, DOSSIER_DE_LA_BASE } = require('../tests/base/charger.js');

const PREFIXES_DE_MESSAGES = ['autorisation', 'avertissement', 'confirmation', 'demonstration', 'notification', 'page', 'refus'];
const DOSSIER_DES_CAS = path.join(__dirname, '..', 'tests', 'base', 'cas');
const JOUR_D_ANCRAGE = '2027-12-03';
const COLONNES_DE_NUMEROS = /(^|_)(siren|siret|iban)($|_)/u;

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

function reglesDe(definition) {
  return {
    unicites: definition.unicites.map((unicite) => unicite.nom),
    cles: definition.cles.map((cle) => cle.nom),
    controles: definition.controles.map((controle) => controle.nom),
    declencheurs: [...definition.declencheurs],
  };
}

const page = chargerLaPage({ transitions: true });
const { SCHEMA, DECLENCHEURS, Moteur, GESTES, REFERENTIELS, NUMEROS_FICTIFS, TABLES_EN_SERVICE, FICTIF, Numeros, __base } = page;
const sortie = {};

sortie.tables = Object.keys(SCHEMA.tables);
sortie.version_du_schema = SCHEMA.version;
sortie.tables_en_service = [...TABLES_EN_SERVICE];
sortie.regles = Object.fromEntries(sortie.tables.map((table) => [table, reglesDe(SCHEMA.tables[table])]));
sortie.parties = Object.fromEntries(sortie.tables.map((table) => [table, SCHEMA.tables[table].partie]));
sortie.structure = Object.fromEntries(sortie.tables.map((table) => {
  const definition = SCHEMA.tables[table];
  return [table, {
    niveau: definition.niveau,
    colonnes: Object.keys(definition.colonnes),
    cles: definition.cles.map((cle) => ({ nom: cle.nom, colonnes: [...cle.colonnes], table: cle.table, vers: [...cle.vers] })),
  }];
}));

/* C4 et C5 */
sortie.ecarts_au_registre = DECLENCHEURS.ecartsAuSchema(SCHEMA);
sortie.moteur = { erreur: null };
try {
  Moteur.creer(SCHEMA, [...TABLES_EN_SERVICE], { maintenant: () => '2027-12-03T08:12:00.000Z' });
} catch (erreur) {
  sortie.moteur = { erreur: String(erreur.message) };
}
sortie.cascades = TABLES_EN_SERVICE.flatMap((table) => (SCHEMA.tables[table] === undefined ? [] : SCHEMA.tables[table].cles
  .filter((cle) => cle.suppression === 'cascade').map((cle) => `${table}.${cle.nom}`)));

/* C6 */
const gestes = new Set(GESTES.noms());
const motif = new RegExp(`['\`]((?:${PREFIXES_DE_MESSAGES.join('|')})\\.[a-z_.]+)['\`]`, 'gu');
const ecrites = new Set();
sources().forEach((texte) => {
  for (const trouve of texte.matchAll(motif)) {
    if (!gestes.has(trouve[1])) {
      ecrites.add(trouve[1]);
    }
  }
});
sortie.messages = {
  catalogue: Object.keys(page.MESSAGES_FR).sort(),
  ecrites: [...ecrites].sort(),
  familles: [
    ...__base.comptes.ROLES_D_ETABLISSEMENT.map((role) => `confirmation.compte.creer.${role}`),
    ...['compte.suspendre', 'compte.reactiver', 'compte.retirer', 'compte.reintegrer'].map((nom) => `confirmation.${nom}`),
    ...['present', 'absent'].map((mode) => `confirmation.compte.redonner_acces.${mode}`),
    ...__base.lp.EVENEMENTS_DES_NOTIFICATIONS.map((evenement) => `notification.${evenement}`),
    ...__base.droits.AUTORISATIONS_HORS_DES_CASES.map((cle) => `autorisation.${cle}`),
  ].sort(),
  regles_de_la_base: sortie.tables.flatMap((table) => {
    const regles = reglesDe(SCHEMA.tables[table]);
    return [...regles.unicites, ...regles.cles, ...regles.controles, ...regles.declencheurs].map((regle) => `refus.${table}.${regle}`);
  }).sort(),
};

/* C9 */
sortie.gestes = GESTES.noms().map((nom) => ({ nom, jeton: GESTES.definition(nom).jeton }));

/* C14 */
sortie.referentiels = JSON.parse(JSON.stringify(REFERENTIELS));

/* C13 */
const lignesFictives = FICTIF.generer(JOUR_D_ANCRAGE, FICTIF.SECRET_DE_REFERENCE);
sortie.numeros_des_lignes = lignesFictives.flatMap(([table, lignes]) => {
  const colonnes = Object.keys(SCHEMA.tables[table].colonnes).filter((colonne) => COLONNES_DE_NUMEROS.test(colonne));
  return lignes.flatMap((ligne, rang) => colonnes
    .filter((colonne) => ligne[colonne] !== null && ligne[colonne] !== undefined)
    .map((colonne) => ({ table, rang, colonne, valeur: String(ligne[colonne]) })));
});
sortie.numeros_fictifs = JSON.parse(JSON.stringify(NUMEROS_FICTIFS));
sortie.numeros_valides = {
  siren: NUMEROS_FICTIFS.siren.map((entree) => [entree.valeur, Numeros.sirenValide(entree.valeur)]),
  siret: NUMEROS_FICTIFS.siret.map((entree) => [entree.valeur, Numeros.siretValide(entree.valeur)]),
  iban: NUMEROS_FICTIFS.iban.map((entree) => [entree.valeur, Numeros.ibanValide(entree.valeur)]),
};
sortie.siret_de_chaque_siren = NUMEROS_FICTIFS.siret.map((entree) => [entree.valeur, NUMEROS_FICTIFS.siren.some((siren) => entree.valeur.startsWith(siren.valeur))]);

/* C11 et C12 */
sortie.cas = Object.fromEntries(TABLES_EN_SERVICE.map((table) => {
  const chemin = path.join(DOSSIER_DES_CAS, `${table}.js`);
  if (!fs.existsSync(chemin)) {
    return [table, null];
  }
  const { regles } = require(chemin);
  return [table, Object.fromEntries(Object.entries(regles).map(([nom, cas]) => [nom, {
    refusees: Array.isArray(cas.refusees) ? cas.refusees.map((refusee) => refusee.titre) : [],
    permises: Array.isArray(cas.permises) ? cas.permises.map((permise) => permise.titre) : [],
    sans_refus: typeof cas.sans_refus === 'string' ? cas.sans_refus : null,
  }]))];
}));

process.stdout.write(JSON.stringify(sortie));
