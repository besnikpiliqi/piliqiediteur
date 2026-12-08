/* Les clés vers une table d'une société ou d'un établissement (CLAUDE.md, point 2 ; cahier/2, « Notation » et « Clés
   composées »), générées depuis SCHEMA, de sorte qu'une clé ajoutée par un module à venir s'y éprouve seule :
   1. toute clé d'une table en service vers une table d'une société porte la société de la ligne (le prédicat de
      generer_schema.py, rejoué ici), ou est la clé simple vers users que cahier/2 déclare, gardée par son déclencheur ;
      toute clé vers une table d'un établissement porte l'établissement de la ligne ; les clés laissées de côté le sont
      chacune pour une raison nommée ;
   2. pour chaque clé ainsi éprouvée, une ligne de la table, valide (cas/<table>.js), qui vise la ligne d'une autre
      société (et, vers une table d'un établissement, celle d'un autre établissement de la même société) est refusée
      par la base : par la clé elle-même, ou, pour une clé simple déclarée, par son déclencheur. Quand les données du
      monde n'ont pas une telle ligne, le test la crée (FABRIQUES) ; une clé qui n'a pas pu être éprouvée fait échouer
      le test, et une table visée sans fabrique se signale par son nom ;
   3. preuve par mutation : la même clé rendue simple, ou une clé déclarée dont le refus vient d'une autre règle, dans
      un schéma en mémoire, n'est plus éprouvée ; la portée « établissement », qu'aucune clé du module 1 n'a encore,
      s'éprouve sur une clé ajoutée en mémoire. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chargerLaBase, TABLES_DU_MODULE_1, DOSSIER_DE_LA_BASE } = require('./charger.js');
const {
  monde, horlogeDeTest, creerMoteur, ecrireLeMonde, passeLuhn, SIRENS, SIRETS, empreinte, uuidFictif, societe, etablissement, compte, proprietaire,
} = require('./contexte.js');

const { SCHEMA } = chargerLaBase();
/** Les tables en service, lues où la page les lit : une table qu'un module à venir y ajoute s'éprouve ici sans rien écrire. */
const TABLES_EN_SERVICE = Object.freeze(JSON.parse(fs.readFileSync(path.join(DOSSIER_DE_LA_BASE, 'tables-en-service.json'), 'utf8')));

const NIVEAUX_D_UNE_SOCIETE = Object.freeze(['etablissement', 'societe', 'cabinet', 'lien', 'lien_etablissement']);
const NIVEAUX_DES_TABLES_D_UNE_SOCIETE = Object.freeze(['societe', 'cabinet', 'lien', 'lien_etablissement']);
const COLONNES_DE_LA_SOCIETE = Object.freeze(['societe_id', 'cabinet_id', 'client_societe_id']);

/** Vrai quand `colonne` de la table porte une société : societe_id, ou une colonne dont la clé simple vise societes (id). */
function colonneDeLaSociete(definition, colonne) {
  return colonne === 'societe_id' || definition.cles.some((cle) => cle.colonnes.length === 1 && cle.colonnes[0] === colonne && cle.table === 'societes' && cle.vers[0] === 'id');
}

/** La clé d'une table d'un établissement sans societe_id vers son établissement (generer_schema.est_ancre). */
function estAncre(definition, cle) {
  return definition.niveau === 'etablissement' && definition.colonnes.societe_id === undefined && cle.colonnes.length === 1
    && cle.colonnes[0] === 'etablissement_id' && cle.table === 'etablissements' && cle.vers[0] === 'id';
}

/**
 * La portée d'une clé de `table` : { portee: 'societe' } vers une table d'une société, { portee: 'etablissement' } vers
 * une table d'un établissement, ou { portee: null, raison } pour une clé que rien n'oblige à porter la société ni
 * l'établissement de la ligne.
 */
function porteeDeLaCle(schema, table, cle) {
  const definition = schema.tables[table];
  const cible = schema.tables[cle.table];
  if (!NIVEAUX_D_UNE_SOCIETE.includes(definition.niveau)) {
    return { portee: null, raison: `table de niveau ${definition.niveau} (rattachée à sa ligne mère)` };
  }
  if (cle.table === 'societes') {
    return { portee: null, raison: 'clé de la société de la ligne' };
  }
  if (estAncre(definition, cle)) {
    return { portee: null, raison: 'clé de l\'établissement d\'une table sans societe_id' };
  }
  if (NIVEAUX_DES_TABLES_D_UNE_SOCIETE.includes(cible.niveau)) {
    return { portee: 'societe' };
  }
  if (cible.niveau === 'etablissement') {
    return { portee: 'etablissement' };
  }
  return { portee: null, raison: `cible de niveau ${cible.niveau}` };
}

/**
 * La paire (colonne de la ligne, colonne de la cible) qui porte la portée de la clé : une colonne de la société vers
 * celle de la cible, ou etablissement_id vers etablissement_id ; null quand la clé ne la porte pas.
 */
function paireDeLaPortee(schema, cle, portee) {
  const cible = schema.tables[cle.table];
  const rang = cle.colonnes.findIndex((colonne, i) => (portee === 'societe'
    ? COLONNES_DE_LA_SOCIETE.includes(colonne) && colonneDeLaSociete(cible, cle.vers[i])
    : colonne === 'etablissement_id' && cle.vers[i] === 'etablissement_id'));
  return rang === -1 ? null : { source: cle.colonnes[rang], cible: cle.vers[rang] };
}

/** Les clés éprouvées d'un schéma : celles des tables en service qui ont une portée. */
function clesEprouvees(schema) {
  return TABLES_EN_SERVICE.flatMap((table) => schema.tables[table].cles
    .map((cle) => ({ table, cle, portee: porteeDeLaCle(schema, table, cle).portee }))
    .filter(({ portee }) => portee !== null));
}

const CLES_EPROUVEES = clesEprouvees(SCHEMA);

/* ---------- Les lignes d'ailleurs ---------- */

/** La société d'un établissement. */
function societeDeLEtablissement(ctx, etablissementId) {
  const ligne = ctx.moteur.lignes('etablissements').find((candidate) => candidate.id === etablissementId);
  assert.notEqual(ligne, undefined, `l'établissement ${etablissementId} existe`);
  return ligne.societe_id;
}

/** Le propriétaire d'une société. */
function proprietaireDe(ctx, societeId) {
  const ligne = ctx.moteur.lignes('users').find((candidate) => candidate.societe_id === societeId && candidate.role_societe === 'proprietaire');
  assert.notEqual(ligne, undefined, `la société ${societeId} a son propriétaire`);
  return ligne.id;
}

/** Un SIRET libre du SIREN de la société, qui passe la clé de Luhn. */
function siretLibre(ctx, societeId) {
  const { siren } = ctx.moteur.lignes('societes').find((ligne) => ligne.id === societeId);
  const pris = new Set([...ctx.moteur.lignes('etablissements'), ...ctx.moteur.lignes('sirets_etablissements')].map((ligne) => ligne.siret));
  const libres = Array.from({ length: 99 }, (_, rang) => `${siren}${String(rang + 1).padStart(5, '0')}`).filter((siret) => passeLuhn(siret) && !pris.has(siret));
  assert.ok(libres.length > 0, `un SIRET libre pour le SIREN ${siren}`);
  return libres[0];
}

/**
 * Une ligne créée dans la table visée, dans la société (et l'établissement, pour une table d'un établissement) donnés,
 * quand les données du monde n'en ont pas : une par table visée par une clé éprouvée.
 */
const FABRIQUES = Object.freeze({
  users: (ctx, ou) => {
    const creePar = proprietaireDe(ctx, ou.societeId);
    return ctx.moteur.transaction((tx) => tx.inserer('users', ctx.compte(ou.societeId, 'membre', 'Compte d\'ailleurs', { cree_par: creePar }))).resultat;
  },
  etablissements: (ctx, ou) => {
    const siret = siretLibre(ctx, ou.societeId);
    return ctx.moteur.transaction((tx) => tx.inserer('etablissements', ctx.etablissement(ou.societeId, `X${siret.slice(-5)}`, siret))).resultat;
  },
  journal_audit: (ctx, ou) => {
    const auteur = proprietaireDe(ctx, ou.societeId);
    const sequences = ctx.moteur.lignes('journal_audit')
      .filter((ligne) => ligne.societe_id === ou.societeId && ligne.etablissement_id === null && ligne.categorie === 'acces')
      .map((ligne) => ligne.sequence);
    return ctx.moteur.transaction((tx) => tx.inserer('journal_audit', {
      societe_id: ou.societeId, etablissement_id: null, categorie: 'acces', sequence: Math.max(0, ...sequences) + 1, origine: 'membre', auteur_id: auteur,
      action: 'connexion', cle_id: 'journal-1', empreinte: ctx.empreinte(95), created_at: ctx.horloge.instant,
    })).resultat;
  },
});

/** La société et l'établissement d'une ligne de `table` (l'établissement est null pour une table d'une société). */
function ouEstLaLigne(ctx, schema, table, ligne, colonneDeSaSociete) {
  const etablissementId = schema.tables[table].niveau === 'etablissement' ? ligne.etablissement_id : null;
  const societeId = ligne[colonneDeSaSociete] !== undefined ? ligne[colonneDeSaSociete] : societeDeLEtablissement(ctx, etablissementId);
  return { societeId, etablissementId };
}

/**
 * Les passes de l'épreuve d'une clé pour une ligne située `ici` : chacune garde les lignes d'ailleurs de la table visée
 * et dit où la fabrique en crée une. Vers une table d'une société, une autre société ; vers une table d'un
 * établissement, un autre établissement de la même société, puis une autre société.
 */
function passesDeLEpreuve(ctx, portee, ici) {
  const etablissementsDe = (societeId) => ctx.moteur.lignes('etablissements').filter((ligne) => ligne.societe_id === societeId);
  const autreSociete = [ctx.ids.B, ctx.ids.A].find((societeId) => societeId !== ici.societeId);
  const ailleurs = { nom: 'une autre société', garde: (la) => la.societeId !== ici.societeId, ou: { societeId: autreSociete, etablissementId: etablissementsDe(autreSociete)[0].id } };
  if (portee === 'societe') {
    return [ailleurs];
  }
  const voisin = etablissementsDe(ici.societeId).find((ligne) => ligne.id !== ici.etablissementId);
  assert.notEqual(voisin, undefined, 'la société de la ligne a un autre établissement');
  return [
    { nom: 'un autre établissement de la société', garde: (la) => la.societeId === ici.societeId && la.etablissementId !== ici.etablissementId, ou: { societeId: ici.societeId, etablissementId: voisin.id } },
    ailleurs,
  ];
}

/**
 * Éprouve la clé : une ligne valide dont les colonnes de la clé (hors celle de sa portée) visent une ligne d'ailleurs.
 * Rend { eprouvee, essais } : eprouvee quand, à chaque passe, la base l'a refusée par la clé (chargée sans
 * déclencheurs), ou, pour une clé simple déclarée, par son déclencheur (écrite avec eux), la clé seule la laissant
 * passer. Une ligne acceptée arrête l'épreuve, la clé est en défaut ; une ligne refusée par une autre règle (une
 * unicité, un contrôle) n'éprouve rien, la ligne d'ailleurs suivante est essayée.
 */
function eprouver(ctx, table, cle, { schema = SCHEMA, fabriques = FABRIQUES } = {}) {
  const { portee } = porteeDeLaCle(schema, table, cle);
  const paire = paireDeLaPortee(schema, cle, portee);
  const parSaSociete = portee === 'societe' && paire !== null;
  const valide = require(`./cas/${table}.js`).valide(ctx);
  const ici = ouEstLaLigne(ctx, schema, table, valide, parSaSociete ? paire.source : 'societe_id');
  const attendue = cle.exception === undefined ? cle.nom : cle.exception.declencheur;
  const fabrique = fabriques[cle.table];
  const essais = [];
  for (const passe of passesDeLEpreuve(ctx, portee, ici)) {
    const deLaPasse = (ligne) => passe.garde(ouEstLaLigne(ctx, schema, cle.table, ligne, parSaSociete ? paire.cible : 'societe_id'));
    const candidates = ctx.moteur.lignes(cle.table).filter(deLaPasse);
    if (fabrique !== undefined) {
      const fabriquee = fabrique(ctx, passe.ou);
      assert.ok(deLaPasse(fabriquee), `${cle.table} : la ligne fabriquée est d'${passe.nom}`);
      candidates.push(fabriquee);
    }
    let refusee = false;
    for (const ailleurs of candidates) {
      const ligne = { ...valide };
      cle.colonnes.forEach((colonne, rang) => {
        if (paire === null || colonne !== paire.source) {
          ligne[colonne] = ailleurs[cle.vers[rang]];
        }
      });
      let erreur = null;
      try {
        if (cle.exception === undefined) {
          ctx.moteur.charger([[table, [ligne]]]);
        } else {
          ctx.moteur.transaction((tx) => tx.inserer(table, ligne));
        }
      } catch (levee) {
        erreur = levee;
      }
      essais.push(`${passe.nom} : ${erreur === null ? 'acceptée' : `${erreur.name} ${erreur.regle || erreur.message}`}`);
      if (erreur === null) {
        return { eprouvee: false, essais };
      }
      if (erreur.name === 'RefusBase' && erreur.regle === attendue) {
        if (cle.exception === undefined) {
          assert.equal(erreur.parametres.motif, 'cible_absente');
        } else {
          assert.doesNotThrow(() => ctx.moteur.charger([[table, [ligne]]]), `${cle.nom} : la clé simple déclarée laisse passer la ligne, son déclencheur la refuse`);
        }
        refusee = true;
        break;
      }
    }
    if (!refusee) {
      essais.push(`${passe.nom} : ${candidates.length === 0 ? `aucune ligne, et ${cle.table} n'a pas de fabrique (FABRIQUES)` : 'aucun refus par la règle attendue'}`);
      return { eprouvee: false, essais };
    }
  }
  return { eprouvee: true, essais };
}

/* ---------- Les tests ---------- */

test('les clés des tables en service vers une table d\'une société ou d\'un établissement portent sa société ou son établissement, ou sont des clés simples déclarées et gardées', () => {
  assert.ok(CLES_EPROUVEES.length >= 20, `${CLES_EPROUVEES.length} clés éprouvées`);
  CLES_EPROUVEES.forEach(({ table, cle, portee }) => {
    if (cle.exception === undefined) {
      assert.notEqual(paireDeLaPortee(SCHEMA, cle, portee), null, `${cle.nom} porte ${portee === 'societe' ? 'la société' : 'l\'établissement'} de la ligne`);
    } else {
      assert.equal(portee, 'societe', `${cle.nom} : seule une clé vers une table d'une société se déclare`);
      assert.equal(paireDeLaPortee(SCHEMA, cle, portee), null, `${cle.nom} : clé simple déclarée`);
      assert.deepEqual([cle.colonnes.length, cle.table], [1, 'users'], `${cle.nom} : seule une clé simple vers users se déclare`);
      assert.ok(SCHEMA.tables[table].declencheurs.includes(cle.exception.declencheur), `${cle.nom} : gardée par un déclencheur de ${table}`);
      assert.ok(cle.exception.raison.length > 0, `${cle.nom} : sa raison`);
    }
  });
  assert.ok(CLES_EPROUVEES.some(({ cle }) => cle.exception !== undefined), 'une clé simple déclarée au moins est éprouvée (les quatorze de cahier/2 : isolation.test.js)');
});

test('chaque clé des tables en service est éprouvée, ou laissée de côté pour une raison nommée', () => {
  const laissees = TABLES_EN_SERVICE.flatMap((table) => SCHEMA.tables[table].cles
    .map((cle) => [cle.nom, porteeDeLaCle(SCHEMA, table, cle)])
    .filter(([, { portee }]) => portee === null)
    .map(([nom, { raison }]) => [nom, raison]));
  const toutes = TABLES_EN_SERVICE.reduce((total, table) => total + SCHEMA.tables[table].cles.length, 0);
  assert.equal(laissees.length + CLES_EPROUVEES.length, toutes);
  laissees.forEach(([nom, raison]) => assert.match(raison, /^(table de niveau (derivee|site|technique)|clé de la société de la ligne|cible de niveau (site|technique)|clé de l'établissement d'une table sans societe_id)/u, nom));
  assert.deepEqual(laissees.filter(([, raison]) => raison.startsWith('clé de l\'établissement')).map(([nom]) => nom), ['sequences_documents_etablissement_id_foreign']);
});

test('chaque fabrique sert une table visée par une clé éprouvée', () => {
  const visees = new Set(CLES_EPROUVEES.map(({ cle }) => cle.table));
  assert.deepEqual(Object.keys(FABRIQUES).filter((table) => !visees.has(table)), []);
});

CLES_EPROUVEES.forEach(({ table, cle, portee }) => {
  test(`${table}.${cle.nom} : la ligne ${portee === 'societe' ? 'd\'une autre société' : 'd\'un autre établissement'} est refusée par la base`, () => {
    const { eprouvee, essais } = eprouver(monde(), table, cle);
    assert.ok(eprouvee, `${cle.nom} n'a pas pu être éprouvée : ${essais.join(' ; ')}`);
  });
});

/* ---------- Schémas modifiés en mémoire ---------- */

/** Un monde écrit sur un schéma modifié en mémoire : le contexte que rend monde(), avec ce schéma. */
function mondeSur(schema) {
  const base = chargerLaBase();
  const horloge = horlogeDeTest();
  const moteur = creerMoteur(base, horloge, TABLES_DU_MODULE_1, schema);
  const ids = ecrireLeMonde(moteur);
  return { base, moteur, ids, horloge, SIRENS, SIRETS, empreinte, uuidFictif, societe, etablissement, compte, proprietaire };
}

/** Une copie de SCHEMA et la clé `nom` de `table` dans cette copie, à modifier. */
function copieEtCle(table, nom) {
  const schema = JSON.parse(JSON.stringify(SCHEMA));
  return { schema, cle: schema.tables[table].cles.find((candidate) => candidate.nom === nom) };
}

/**
 * Une copie de SCHEMA où actions_traitees, table d'un établissement, vise periodes_activite, une autre table d'un
 * établissement, par la clé `colonnes` → `vers` (vers une unicité de periodes_activite sur `vers`) : la portée
 * « établissement », qu'aucune clé du module 1 n'a encore. Rend { schema, cle, fabriques }, la fabrique de
 * periodes_activite créant une période close dans le lieu donné.
 */
function cleVersUnAutreEtablissement(colonnes, vers) {
  const schema = JSON.parse(JSON.stringify(SCHEMA));
  schema.tables.actions_traitees.colonnes.periode_id = { type: 'bigint', nul: true, defaut: null };
  schema.tables.periodes_activite.unicites.push({ nom: `periodes_activite_${vers.join('_')}_unique`, colonnes: vers, ou: null });
  const cle = { nom: 'actions_traitees_periode_id_foreign', colonnes, table: 'periodes_activite', vers };
  schema.tables.actions_traitees.cles.push(cle);
  const fabriques = {
    ...FABRIQUES,
    periodes_activite: (ctx, ou) => ctx.moteur.transaction((tx) => tx.inserer('periodes_activite', {
      societe_id: ou.societeId, etablissement_id: ou.etablissementId, debut: '2026-01-01T00:00:00.000Z', fin: '2026-12-31T23:00:00.000Z', motif_fin: 'fermeture',
    })).resultat,
  };
  return { schema, cle, fabriques };
}

test('portée « établissement » : une clé (etablissement_id, …) vers une table d\'un établissement refuse un autre établissement de la société, puis une autre société', () => {
  const { schema, cle, fabriques } = cleVersUnAutreEtablissement(['etablissement_id', 'periode_id'], ['etablissement_id', 'id']);
  assert.equal(clesEprouvees(schema).filter((eprouvee) => eprouvee.cle.nom === cle.nom && eprouvee.portee === 'etablissement').length, 1,
    'la clé ajoutée est éprouvée sans rien écrire de plus');
  const { eprouvee, essais } = eprouver(mondeSur(schema), 'actions_traitees', cle, { schema, fabriques });
  assert.ok(eprouvee, essais.join(' ; '));
  assert.deepEqual(essais.map((essai) => essai.split(' : ')[0]), ['un autre établissement de la société', 'une autre société']);
});

test('mutation : la même clé sans etablissement_id laisse passer la période d\'un autre établissement, l\'épreuve échoue', () => {
  const { schema, cle, fabriques } = cleVersUnAutreEtablissement(['periode_id'], ['id']);
  const { eprouvee, essais } = eprouver(mondeSur(schema), 'actions_traitees', cle, { schema, fabriques });
  assert.deepEqual([eprouvee, essais], [false, ['un autre établissement de la société : acceptée']]);
});

test('mutation : la même clé portée par societe_id seul laisse passer un autre établissement de la société, l\'épreuve échoue', () => {
  const { schema, cle, fabriques } = cleVersUnAutreEtablissement(['societe_id', 'periode_id'], ['societe_id', 'id']);
  const { eprouvee, essais } = eprouver(mondeSur(schema), 'actions_traitees', cle, { schema, fabriques });
  assert.deepEqual([eprouvee, essais], [false, ['un autre établissement de la société : acceptée']]);
});

test('mutation : une clé composée vers users rendue simple laisse passer le compte d\'une autre société, l\'épreuve échoue', () => {
  const { schema, cle } = copieEtCle('periodes_activite', 'periodes_activite_societe_id_ouverte_par_foreign');
  cle.colonnes = ['ouverte_par'];
  cle.vers = ['id'];
  const { eprouvee, essais } = eprouver(mondeSur(schema), 'periodes_activite', cle, { schema });
  assert.deepEqual([eprouvee, essais], [false, ['une autre société : acceptée']]);
});

test('mutation : une clé composée vers etablissements rendue simple laisse passer l\'établissement d\'une autre société, l\'épreuve échoue', () => {
  const { schema, cle } = copieEtCle('affectations', 'affectations_societe_id_etablissement_id_foreign');
  cle.colonnes = ['etablissement_id'];
  cle.vers = ['id'];
  const { eprouvee, essais } = eprouver(mondeSur(schema), 'affectations', cle, { schema });
  assert.deepEqual([eprouvee, essais], [false, ['une autre société : acceptée']]);
});

test('mutation : une clé simple déclarée dont le refus vient d\'une autre règle que son déclencheur n\'est pas éprouvée', () => {
  const { schema, cle } = copieEtCle('journal_audit', 'journal_audit_auteur_id_foreign');
  cle.exception.declencheur = 'journal_audit_effacement_apres_expiration_update';
  const { eprouvee, essais } = eprouver(mondeSur(schema), 'journal_audit', cle, { schema });
  assert.equal(eprouvee, false);
  assert.ok(essais.length > 1, essais.join(' ; '));
  assert.ok(essais.slice(0, -1).every((essai) => essai === 'une autre société : RefusBase journal_audit_auteur_de_la_societe_ou_de_son_cabinet'), essais.join(' ; '));
  assert.equal(essais[essais.length - 1], 'une autre société : aucun refus par la règle attendue');
});

test('une table visée sans fabrique ni ligne d\'une autre société : l\'épreuve échoue et le dit', () => {
  const ctx = monde();
  const cle = SCHEMA.tables.traces_audit.cles.find((candidate) => candidate.nom === 'traces_audit_societe_id_entree_audit_id_foreign');
  const lignes = (table) => ctx.moteur.lignes(table).filter((ligne) => table !== 'journal_audit' || ligne.societe_id === ctx.ids.A);
  const sansLignesDAilleurs = { ...ctx, moteur: { lignes, charger: ctx.moteur.charger, transaction: ctx.moteur.transaction } };
  const { eprouvee, essais } = eprouver(sansLignesDAilleurs, 'traces_audit', cle, { fabriques: {} });
  assert.deepEqual([eprouvee, essais], [false, ['une autre société : aucune ligne, et journal_audit n\'a pas de fabrique (FABRIQUES)']]);
});
