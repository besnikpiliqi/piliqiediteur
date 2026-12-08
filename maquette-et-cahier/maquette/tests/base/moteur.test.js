/* Tests de base/moteur.js (plan, 1.17) : démarrage ; types, NOT NULL, longueurs ; sémantique du NULL (un test par
   point de 1.4) ; unicités simples, composées, partielles, NULLS NOT DISTINCT et md5 ; clés simples et composées,
   MATCH SIMPLE ; suppression refusée d'une ligne visée ; transaction tout ou rien ; ordre des contrôles ; compteurs
   d'identité qui avancent même annulés ; numéros de document sans trou ; préparer, charger, appliquer (le rejeu de
   persistance.test.js, pour sa part pure). Les règles de chaque table du module 1 sont dans regles.test.js. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { chargerLaBase, TABLES_DU_MODULE_1 } = require('./charger.js');
const { monde, photo, horlogeDeTest, creerMoteur, INSTANT_DU_MONDE } = require('./contexte.js');

/* ---------- Un schéma d'essai, fait par le test ---------- */

function col(type, { nul = true, defaut = null, longueur } = {}) {
  return longueur === undefined ? { type, nul, defaut } : { type, longueur, nul, defaut };
}

function table(nom, colonnes, { unicites = [], cles = [], controles = [], declencheurs = [], cle = ['id'] } = {}) {
  return {
    partie: 1,
    niveau: 'societe',
    colonnes,
    unicites: [{ nom: `${nom}_pkey`, colonnes: cle, ou: null }, ...unicites],
    cles,
    controles,
    declencheurs,
  };
}

function schemaDEssai() {
  return {
    version: 'essai',
    tables: {
      parents: table('parents', {
        id: col('identite', { nul: false }),
        groupe: col('bigint', { nul: false }),
        code: col('varchar', { longueur: 5, nul: false }),
      }, {
        unicites: [
          { nom: 'parents_groupe_id_unique', colonnes: ['groupe', 'id'], ou: null },
          { nom: 'parents_code_unique', colonnes: ['code'], ou: null },
        ],
      }),
      enfants: table('enfants', {
        id: col('identite', { nul: false }),
        groupe: col('bigint'),
        parent_id: col('bigint'),
        parent_simple: col('bigint'),
      }, {
        cles: [
          { nom: 'enfants_parent_simple_foreign', colonnes: ['parent_simple'], table: 'parents', vers: ['id'] },
          { nom: 'enfants_groupe_parent_id_foreign', colonnes: ['groupe', 'parent_id'], table: 'parents', vers: ['groupe', 'id'] },
        ],
      }),
      types: table('types', {
        id: col('identite', { nul: false }),
        petit: col('smallint'),
        moyen: col('integer'),
        grand: col('bigint'),
        drapeau: col('boolean'),
        jour: col('date'),
        instant: col('timestamptz'),
        uuid: col('uuid'),
        donnees: col('json'),
        liste: col('jsonb'),
        libre: col('text'),
        court: col('varchar', { longueur: 3 }),
        fixe: col('char', { longueur: 3 }),
        obligatoire: col('varchar', { longueur: 10, nul: false, defaut: 'par défaut' }),
        etiquettes: col('jsonb', { nul: false, defaut: ['a', 'b'] }),
      }),
      controles: table('controles', {
        id: col('identite', { nul: false }),
        x: col('integer'),
        y: col('integer'),
        z: col('integer'),
      }, {
        controles: [
          { nom: 'controles_b_second', sql: 'y > 0' },
          { nom: 'controles_a_premier', sql: 'x > 0' },
          { nom: 'controles_c_distincts', sql: 'z IS DISTINCT FROM y OR x IS NULL' },
          { nom: 'controles_d_liste', sql: 'z IN (1, 2, 3) OR z > 100' },
        ],
      }),
      partielles: table('partielles', {
        id: col('identite', { nul: false }),
        a: col('varchar', { longueur: 10 }),
        actif: col('boolean'),
        groupe: col('bigint'),
      }, {
        unicites: [
          { nom: 'partielles_a_actif', colonnes: ['a'], ou: 'actif' },
          { nom: 'partielles_groupe_a_unique', colonnes: ['groupe', 'a'], ou: null },
        ],
      }),
      sans_nuls: table('sans_nuls', {
        id: col('identite', { nul: false }),
        valeur: col('bigint'),
      }, {
        unicites: [{ nom: 'sans_nuls_valeur_unique', colonnes: ['valeur'], ou: null, nuls_distincts: false }],
      }),
      empreintes: table('empreintes', {
        id: col('identite', { nul: false }),
        texte: col('text', { nul: false }),
      }, {
        unicites: [{ nom: 'empreintes_texte_md5_unique', colonnes: [{ expression: 'md5', colonne: 'texte' }], ou: null }],
      }),
      arbre: table('arbre', {
        id: col('identite', { nul: false }),
        parent_id: col('bigint'),
      }, {
        cles: [{ nom: 'arbre_parent_id_foreign', colonnes: ['parent_id'], table: 'arbre', vers: ['id'] }],
      }),
      paires: table('paires', {
        gauche: col('bigint', { nul: false }),
        droite: col('varchar', { longueur: 10, nul: false }),
      }, { cle: ['gauche', 'droite'] }),
    },
  };
}

const TABLES_D_ESSAI = ['parents', 'enfants', 'types', 'controles', 'partielles', 'sans_nuls', 'empreintes', 'arbre', 'paires'];

function moteurDEssai({ base = chargerLaBase({ parties: false }), schema = schemaDEssai(), tables = TABLES_D_ESSAI, horloge = horlogeDeTest() } = {}) {
  return { base, horloge, moteur: base.Moteur.creer(schema, tables, { maintenant: horloge.maintenant }) };
}

function refusBase(regle, motif) {
  return (erreur) => {
    assert.equal(erreur.name, 'RefusBase', erreur.stack);
    assert.equal(erreur.regle, regle);
    assert.equal(erreur.parametres.motif, motif);
    return true;
  };
}

function erreurTechnique(motif, message) {
  return (erreur) => {
    assert.equal(erreur.name, 'ErreurTechnique', erreur.stack);
    if (motif !== undefined) {
      assert.equal(erreur.detail.motif, motif);
    }
    if (message !== undefined) {
      assert.match(erreur.message, message);
    }
    return true;
  };
}

/** Une valeur venue du contexte vm, en objets de ce contexte-ci, pour deepEqual. */
function simple(valeur) {
  return JSON.parse(JSON.stringify(valeur));
}

function inserer(moteur, nomDeTable, valeurs) {
  return moteur.transaction((tx) => tx.inserer(nomDeTable, valeurs)).resultat;
}

/* ---------- Démarrage ---------- */

test('le moteur démarre sur les 19 tables du module 1', () => {
  const base = chargerLaBase();
  const moteur = creerMoteur(base, horlogeDeTest());
  assert.deepEqual([...moteur.tablesEnService], [...TABLES_DU_MODULE_1]);
});

test('le moteur refuse de démarrer sur une famille de déclencheurs pas encore codée (toutes les tables de SCHEMA)', () => {
  const base = chargerLaBase();
  assert.throws(() => base.Moteur.creer(base.SCHEMA, Object.keys(base.SCHEMA.tables), { maintenant: () => INSTANT_DU_MONDE }),
    erreurTechnique(undefined, /^déclencheurs : /));
});

test('le moteur refuse de démarrer sur une clé en cascade dans une table en service', () => {
  const schema = schemaDEssai();
  schema.tables.enfants.cles[0].suppression = 'cascade';
  assert.throws(() => moteurDEssai({ schema }), erreurTechnique(undefined, /cascade/));
});

test('le moteur refuse de démarrer sur une table inconnue, sans horloge, ou sur un déclencheur sans code', () => {
  const base = chargerLaBase({ parties: false });
  assert.throws(() => base.Moteur.creer(schemaDEssai(), ['inconnue'], { maintenant: () => INSTANT_DU_MONDE }), erreurTechnique(undefined, /absente de SCHEMA/));
  assert.throws(() => base.Moteur.creer(schemaDEssai(), ['parents'], {}), erreurTechnique(undefined, /horloge/));
  assert.throws(() => base.Moteur.creer(schemaDEssai(), ['parents', 'parents'], { maintenant: () => INSTANT_DU_MONDE }), erreurTechnique(undefined, /sans doublon/));
  const schema = schemaDEssai();
  schema.tables.parents.declencheurs = ['parents_sans_code'];
  assert.throws(() => base.Moteur.creer(schema, ['parents'], { maintenant: () => INSTANT_DU_MONDE }), erreurTechnique(undefined, /n'est inscrit dans aucun fichier/));
});

test('le moteur refuse de démarrer quand le registre des déclencheurs vise un déclencheur absent du schéma', () => {
  const base = chargerLaBase({ parties: false });
  base.DECLENCHEURS.ajouter('parents_fantome', { table: 'parents', moments: ['insertion'], verifier() {} });
  assert.throws(() => base.Moteur.creer(schemaDEssai(), ['parents'], { maintenant: () => INSTANT_DU_MONDE }), erreurTechnique(undefined, /registre des déclencheurs/));
});

test('une table hors service se lit vide et refuse toute écriture ; une table inconnue est une erreur', () => {
  const { moteur } = monde();
  assert.equal(moteur.lignes('factures').length, 0);
  assert.equal(moteur.lire('factures', {}).length, 0);
  assert.equal(moteur.un('factures', 1), null);
  assert.throws(() => moteur.transaction((tx) => tx.inserer('factures', {})), erreurTechnique('hors_service', /^table pas encore en service : factures$/));
  assert.throws(() => moteur.lignes('tables_inconnues'), erreurTechnique(undefined, /table inconnue/));
});

/* ---------- Types, NOT NULL, longueurs ---------- */

test('entiers : dans les bornes de leur type, entiers sûrs seulement', () => {
  const { moteur } = moteurDEssai();
  assert.equal(inserer(moteur, 'types', { petit: 32767, moyen: -2147483648, grand: Number.MAX_SAFE_INTEGER }).petit, 32767);
  assert.equal(inserer(moteur, 'types', { petit: -32768, moyen: 2147483647, grand: -Number.MAX_SAFE_INTEGER }).petit, -32768);
  assert.throws(() => inserer(moteur, 'types', { petit: 32768 }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { petit: -32769 }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { moyen: 2147483648 }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { grand: Number.MAX_SAFE_INTEGER + 1 }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { grand: 1.5 }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { grand: '1' }), erreurTechnique('type'));
});

test('booléens, dates, instants, uuid', () => {
  const { moteur } = moteurDEssai();
  const ligne = inserer(moteur, 'types', { drapeau: false, jour: '2028-02-29', instant: '2027-12-03T08:12Z', uuid: '00000000-0000-4000-8000-00000000000A' });
  assert.equal(ligne.drapeau, false);
  assert.equal(ligne.jour, '2028-02-29');
  assert.equal(ligne.instant, '2027-12-03T08:12:00.000Z');
  assert.equal(ligne.uuid, '00000000-0000-4000-8000-00000000000a');
  assert.throws(() => inserer(moteur, 'types', { drapeau: 'true' }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { jour: '2027-02-29' }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { instant: '2027-12-03T09:12:00+01:00' }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { uuid: '00000000-0000-4000-8000-00000000000' }), erreurTechnique('type'));
});

test('varchar et char : longueur en caractères ; espaces de fin en trop tronqués ; char sans espaces de fin', () => {
  const { moteur } = moteurDEssai();
  assert.equal(inserer(moteur, 'types', { court: 'abc' }).court, 'abc');
  assert.equal(inserer(moteur, 'types', { court: 'éè😀' }).court, 'éè😀', 'trois caractères, quelle que soit leur taille');
  assert.equal(inserer(moteur, 'types', { court: 'ab    ' }).court, 'ab ', 'les espaces au-delà de la longueur se tronquent, comme PostgreSQL');
  assert.throws(() => inserer(moteur, 'types', { court: 'abcd' }), erreurTechnique('longueur'));
  assert.throws(() => inserer(moteur, 'types', { court: 'éè😀😀' }), erreurTechnique('longueur'));
  assert.equal(inserer(moteur, 'types', { fixe: 'ab ' }).fixe, 'ab');
  assert.equal(inserer(moteur, 'types', { fixe: 'abc   ' }).fixe, 'abc');
  assert.throws(() => inserer(moteur, 'types', { fixe: 'abcd' }), erreurTechnique('longueur'));
  assert.throws(() => inserer(moteur, 'types', { libre: 'a\u0000b' }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { libre: 12 }), erreurTechnique('type'));
});

test('json et jsonb : copie gelée en profondeur ; NULL SQL pour null ; ce qui n\'est pas du JSON est refusé', () => {
  const { moteur } = moteurDEssai();
  const source = { a: [1, { b: 'c' }] };
  const ligne = inserer(moteur, 'types', { donnees: source, liste: null });
  source.a[1].b = 'changé';
  assert.equal(ligne.donnees.a[1].b, 'c');
  assert.ok(Object.isFrozen(ligne.donnees.a[1]));
  assert.equal(ligne.liste, null);
  assert.throws(() => inserer(moteur, 'types', { donnees: { n: Number.NaN } }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { donnees: { quand: new Date(0) } }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { donnees: ['a\u0000'] }), erreurTechnique('type'));
  assert.throws(() => inserer(moteur, 'types', { donnees: { 'a\u0000': 1 } }), erreurTechnique('type'));
});

test('défauts : appliqués et copiés ; NOT NULL ; colonne inconnue ; valeur indéfinie ; ligne gelée', () => {
  const { moteur } = moteurDEssai();
  const premiere = inserer(moteur, 'types', {});
  const seconde = inserer(moteur, 'types', {});
  assert.equal(premiere.obligatoire, 'par défaut');
  assert.deepEqual(simple(premiere.etiquettes), ['a', 'b']);
  assert.notEqual(premiere.etiquettes, seconde.etiquettes, 'chaque ligne a sa copie du défaut');
  assert.ok(Object.isFrozen(premiere));
  assert.throws(() => inserer(moteur, 'types', { obligatoire: null }), erreurTechnique('non_nul'));
  assert.throws(() => inserer(moteur, 'types', { inconnue: 1 }), erreurTechnique('colonne_inconnue'));
  assert.throws(() => inserer(moteur, 'types', { libre: undefined }), erreurTechnique('indefinie'));
  assert.throws(() => moteur.transaction((tx) => tx.modifier('types', premiere.id, { obligatoire: null })), erreurTechnique('non_nul'));
});

test('NOT NULL se vérifie après les déclencheurs « avant », comme PostgreSQL', () => {
  const base = chargerLaBase({ parties: false });
  base.DECLENCHEURS.ajouter('types_veille', {
    table: 'types',
    moments: ['insertion'],
    verifier(ancienne, nouvelle) {
      if (nouvelle.obligatoire === null) {
        throw base.DECLENCHEURS.refus('types', 'types_veille', 'obligatoire_vide');
      }
    },
  });
  const schema = schemaDEssai();
  schema.tables.types.declencheurs = ['types_veille'];
  const { moteur } = moteurDEssai({ base, schema, tables: ['types'] });
  assert.throws(() => inserer(moteur, 'types', { obligatoire: null }), refusBase('types_veille', 'obligatoire_vide'));
});

/* ---------- Sémantique du NULL (1.4) ---------- */

test('NULL 1 : un contrôle passe quand son prédicat vaut inconnu (x > 0 avec x nul, NULL IN (…))', () => {
  const { moteur } = moteurDEssai();
  assert.equal(inserer(moteur, 'controles', { x: null, y: null, z: null }).x, null);
  assert.throws(() => inserer(moteur, 'controles', { x: 0, y: 1 }), refusBase('controles_a_premier', undefined));
  assert.equal(inserer(moteur, 'controles', { x: 1, y: 1, z: null }).x, 1);
});

test('NULL 2 : une unicité partielle ne couvre une ligne que si son prédicat vaut vrai', () => {
  const { moteur } = moteurDEssai();
  inserer(moteur, 'partielles', { a: 'z', actif: false });
  inserer(moteur, 'partielles', { a: 'z', actif: null, groupe: 1 });
  inserer(moteur, 'partielles', { a: 'z', actif: true, groupe: 2 });
  assert.throws(() => inserer(moteur, 'partielles', { a: 'z', actif: true, groupe: 3 }), refusBase('partielles_a_actif', undefined));
});

test('NULL 3 : dans une unicité, deux NULL sont différents ; sauf NULLS NOT DISTINCT', () => {
  const { moteur } = moteurDEssai();
  inserer(moteur, 'partielles', { groupe: 1, a: null });
  inserer(moteur, 'partielles', { groupe: 1, a: null });
  inserer(moteur, 'partielles', { groupe: 1, a: 'x' });
  assert.throws(() => inserer(moteur, 'partielles', { groupe: 1, a: 'x' }), refusBase('partielles_groupe_a_unique', undefined));
  inserer(moteur, 'sans_nuls', { valeur: null });
  assert.throws(() => inserer(moteur, 'sans_nuls', { valeur: null }), refusBase('sans_nuls_valeur_unique', undefined));
  inserer(moteur, 'sans_nuls', { valeur: 1 });
  assert.throws(() => inserer(moteur, 'sans_nuls', { valeur: 1 }), refusBase('sans_nuls_valeur_unique', undefined));
});

test('NULL 4 : une clé étrangère composée dont une colonne est nulle n\'est pas vérifiée (MATCH SIMPLE)', () => {
  const { moteur } = moteurDEssai();
  assert.equal(inserer(moteur, 'enfants', { groupe: null, parent_id: 999 }).parent_id, 999);
  assert.equal(inserer(moteur, 'enfants', { groupe: 999, parent_id: null }).groupe, 999);
  assert.throws(() => inserer(moteur, 'enfants', { groupe: 999, parent_id: 999 }), refusBase('enfants_groupe_parent_id_foreign', 'cible_absente'));
});

test('NULL 5 : IS DISTINCT FROM traite NULL comme une valeur', () => {
  const { moteur } = moteurDEssai();
  assert.throws(() => inserer(moteur, 'controles', { x: 1, y: null, z: null }), refusBase('controles_c_distincts', undefined));
  assert.equal(inserer(moteur, 'controles', { x: 1, y: null, z: 2 }).z, 2);
  assert.equal(inserer(moteur, 'controles', { x: 1, y: 1, z: null }).y, 1);
});

test('NULL 6 : AND, OR et NOT suivent la logique à trois valeurs (z IN (1, 2, 3) OR z > 100)', () => {
  const { moteur } = moteurDEssai();
  assert.equal(inserer(moteur, 'controles', { x: 1, y: 1, z: 3 }).z, 3);
  assert.equal(inserer(moteur, 'controles', { x: 1, y: 1, z: 101 }).z, 101);
  assert.throws(() => inserer(moteur, 'controles', { x: 1, y: 1, z: 4 }), refusBase('controles_d_liste', undefined));
});

test('les contrôles se vérifient dans l\'ordre alphabétique de leur nom, comme PostgreSQL', () => {
  const { moteur } = moteurDEssai();
  assert.throws(() => inserer(moteur, 'controles', { x: 0, y: 0 }), refusBase('controles_a_premier', undefined));
  assert.throws(() => inserer(moteur, 'controles', { x: 1, y: 0 }), refusBase('controles_b_second', undefined));
});

/* ---------- Unicités ---------- */

test('unicités simple, composée et md5 ; une modification ne se heurte pas à sa propre valeur ; la valeur se libère', () => {
  const { moteur } = moteurDEssai();
  const parent = inserer(moteur, 'parents', { groupe: 1, code: 'P1' });
  assert.throws(() => inserer(moteur, 'parents', { groupe: 2, code: 'P1' }), refusBase('parents_code_unique', undefined));
  inserer(moteur, 'parents', { groupe: 2, code: 'p1' });
  assert.equal(moteur.transaction((tx) => tx.modifier('parents', parent.id, { code: 'P1', groupe: 3 })).resultat.groupe, 3);
  assert.throws(() => moteur.transaction((tx) => tx.modifier('parents', parent.id, { code: 'p1' })), refusBase('parents_code_unique', undefined));
  inserer(moteur, 'empreintes', { texte: 'abc' });
  inserer(moteur, 'empreintes', { texte: 'abd' });
  assert.throws(() => inserer(moteur, 'empreintes', { texte: 'abc' }), refusBase('empreintes_texte_md5_unique', undefined));
  inserer(moteur, 'paires', { gauche: 1, droite: 'a' });
  inserer(moteur, 'paires', { gauche: 1, droite: 'b' });
  assert.throws(() => inserer(moteur, 'paires', { gauche: 1, droite: 'a' }), refusBase('paires_pkey', undefined));
  moteur.transaction((tx) => tx.supprimer('paires', { gauche: 1, droite: 'a' }));
  inserer(moteur, 'paires', { gauche: 1, droite: 'a' });
});

/* ---------- Clés étrangères ---------- */

test('clés simple et composée : cible absente refusée ; une ligne visée ne se supprime pas ; sa valeur visée ne change pas', () => {
  const { moteur } = moteurDEssai();
  const p1 = inserer(moteur, 'parents', { groupe: 1, code: 'P1' });
  const p2 = inserer(moteur, 'parents', { groupe: 2, code: 'P2' });
  assert.throws(() => inserer(moteur, 'enfants', { parent_simple: 999 }), refusBase('enfants_parent_simple_foreign', 'cible_absente'));
  assert.throws(() => inserer(moteur, 'enfants', { groupe: 2, parent_id: p1.id }), refusBase('enfants_groupe_parent_id_foreign', 'cible_absente'));
  const enfant = inserer(moteur, 'enfants', { groupe: 1, parent_id: p1.id, parent_simple: p2.id });
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('parents', p1.id)), refusBase('enfants_groupe_parent_id_foreign', 'ligne_visee'));
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('parents', p2.id)), refusBase('enfants_parent_simple_foreign', 'ligne_visee'));
  assert.throws(() => moteur.transaction((tx) => tx.modifier('parents', p1.id, { groupe: 5 })), refusBase('enfants_groupe_parent_id_foreign', 'ligne_visee'));
  moteur.transaction((tx) => tx.modifier('parents', p1.id, { code: 'P9' }));
  moteur.transaction((tx) => {
    tx.modifier('enfants', enfant.id, { groupe: 2, parent_id: p2.id });
    tx.modifier('parents', p1.id, { groupe: 5 });
    tx.supprimer('parents', p1.id);
  });
  assert.equal(moteur.un('parents', p1.id), null);
});

test('toutes les clés sont immédiates : l\'enfant avant son parent est refusé, même dans la même transaction', () => {
  const { moteur } = moteurDEssai();
  assert.throws(() => moteur.transaction((tx) => {
    tx.inserer('enfants', { parent_simple: 1 });
    tx.inserer('parents', { groupe: 1, code: 'P1' });
  }), refusBase('enfants_parent_simple_foreign', 'cible_absente'));
});

test('une ligne qui se vise elle-même s\'insère et se supprime', () => {
  const { moteur } = moteurDEssai();
  moteur.charger([['arbre', [{ id: 5, parent_id: 5 }]]], { declencheurs: true });
  moteur.transaction((tx) => tx.supprimer('arbre', 5));
  assert.equal(moteur.lignes('arbre').length, 0);
});

test('vider une table visée par une clé d\'une autre table est refusé, avant ses déclencheurs ; une autre se vide', () => {
  const { moteur, ids } = monde();
  assert.throws(() => moteur.transaction((tx) => tx.vider('users')), (erreur) => {
    assert.equal(erreur.name, 'RefusBase');
    assert.equal(erreur.regle, 'actions_traitees_de_la_societe_societe_id_user_id_foreign');
    assert.equal(erreur.table, 'actions_traitees_de_la_societe');
    assert.equal(erreur.parametres.motif, 'vidage');
    return true;
  });
  assert.throws(() => moteur.transaction((tx) => tx.vider('societes')), refusBase('actions_traitees_de_la_societe_societe_id_foreign', 'vidage'));
  const { changements } = moteur.transaction((tx) => tx.vider('actions_traitees'));
  assert.equal(moteur.lignes('actions_traitees').length, 0);
  assert.deepEqual(simple(changements.map((changement) => changement.type)), ['vidage']);
  assert.ok(moteur.un('etablissements', ids.A1) !== null);
});

/* ---------- Transaction ---------- */

test('tout ou rien : un refus à la troisième écriture ne laisse rien des deux premières', () => {
  const { moteur, ids } = monde();
  const avant = photo(moteur);
  assert.throws(() => moteur.transaction((tx) => {
    tx.inserer('sequences_documents', { etablissement_id: ids.A2, type_document: 'devis', period_key: '2027' });
    tx.modifier('etablissements', ids.A2, { nom: 'Autre nom' });
    tx.inserer('sequences_documents', { etablissement_id: ids.A1, type_document: 'facture', period_key: '2027' });
  }), refusBase('sequences_documents_unique', undefined));
  assert.equal(photo(moteur), avant);
});

test('une erreur levée par la fonction annule tout et remonte telle quelle', () => {
  const { moteur, ids } = monde();
  const avant = photo(moteur);
  const erreur = new Error('abandon');
  assert.throws(() => moteur.transaction((tx) => {
    tx.modifier('etablissements', ids.A2, { nom: 'Autre nom' });
    throw erreur;
  }), (levee) => levee === erreur);
  assert.equal(photo(moteur), avant);
});

test('une transaction qui a échoué refuse tout, puis rend l\'erreur d\'origine, même rattrapée', () => {
  const { moteur, ids } = monde();
  const avant = photo(moteur);
  assert.throws(() => moteur.transaction((tx) => {
    tx.modifier('etablissements', ids.A2, { nom: 'Autre nom' });
    try {
      tx.inserer('sequences_documents', { etablissement_id: ids.A1, type_document: 'facture', period_key: '2027' });
    } catch (refus) {
      assert.equal(refus.regle, 'sequences_documents_unique');
    }
    assert.throws(() => tx.lire('etablissements', {}), erreurTechnique(undefined, /a échoué/));
    return 'fini';
  }), refusBase('sequences_documents_unique', undefined));
  assert.equal(photo(moteur), avant);
});

test('enLectureSeule (troisième contrôle, E3) : comme READ ONLY, toute écriture et tout tirage lèvent avant d\'agir, sans qu\'aucun compteur n\'avance ; la transaction est en échec', () => {
  const { moteur, ids } = monde();
  const sequence = inserer(moteur, 'sequences_documents', { etablissement_id: ids.A2, type_document: 'devis' });
  const avant = photo(moteur);
  const compteurs = simple(moteur.compteurs());
  const ecritures = {
    inserer: (tx) => tx.inserer('sequences_documents', { etablissement_id: ids.A2, type_document: 'avoir' }),
    modifier: (tx) => tx.modifier('etablissements', ids.A2, { nom: 'Autre nom' }),
    supprimer: (tx) => tx.supprimer('sequences_documents', sequence.id),
    vider: (tx) => tx.vider('sequences_documents'),
    verrouiller: (tx) => tx.verrouiller('etablissements', ids.A2),
    numeroSuivant: (tx) => tx.numeroSuivant(ids.A1, 'facture', '2031'),
    tirer: (tx) => tx.tirer(),
    uuid: (tx) => tx.uuid(),
  };
  Object.entries(ecritures).forEach(([nom, ecriture]) => {
    assert.throws(() => moteur.transaction((tx) => tx.enLectureSeule(() => ecriture(tx))), erreurTechnique('lecture_seule', new RegExp(`^${nom} : la transaction est en lecture seule`, 'u')), nom);
    assert.throws(() => moteur.transaction((tx) => {
      try {
        tx.enLectureSeule(() => ecriture(tx));
      } catch (refus) {
        assert.equal(refus.detail.motif, 'lecture_seule');
      }
      assert.throws(() => tx.lire('etablissements', {}), erreurTechnique(undefined, /a échoué/u));
      return 'fini';
    }), erreurTechnique('lecture_seule'), `${nom} : rattrapée, l'écriture refusée laisse la transaction en échec`);
  });
  assert.equal(photo(moteur), avant);
  assert.deepEqual(simple(moteur.compteurs()), compteurs, 'ni compteur d\'identité ni tirage n\'avance');
  const temoin = monde().moteur;
  temoin.fixerCompteurs(compteurs);
  assert.equal(moteur.transaction((tx) => tx.tirer()).resultat, temoin.transaction((tx) => tx.tirer()).resultat, 'le tirage suivant est celui qu\'il aurait été');
  assert.equal(moteur.transaction((tx) => tx.numeroSuivant(ids.A1, 'facture', '2031')).resultat, 1, 'aucun numéro n\'a été pris');
});

test('enLectureSeule : la lecture reste ; l\'écriture revient après, même imbriquée ; fn est une fonction', () => {
  const { moteur, ids } = monde();
  const { resultat } = moteur.transaction((tx) => {
    const lu = tx.enLectureSeule(() => [tx.un('etablissements', ids.A2).nom, tx.lire('etablissements', { id: ids.A2 }).length, tx.maintenant()]);
    return lu;
  });
  assert.equal(resultat[0], 'Établissement A2');
  assert.equal(resultat[1], 1);
  assert.equal(resultat[2], INSTANT_DU_MONDE);
  const ecrit = moteur.transaction((tx) => {
    tx.enLectureSeule(() => tx.enLectureSeule(() => tx.lire('etablissements', {})));
    tx.modifier('etablissements', ids.A2, { nom: 'Après la lecture' });
    return tx.un('etablissements', ids.A2).nom;
  });
  assert.equal(ecrit.resultat, 'Après la lecture');
  assert.equal(moteur.un('etablissements', ids.A2).nom, 'Après la lecture');
  assert.throws(() => moteur.transaction((tx) => tx.enLectureSeule(() => {
    tx.enLectureSeule(() => tx.un('etablissements', ids.A2));
    return tx.vider('sequences_documents');
  })), erreurTechnique('lecture_seule', /^vider :/u), 'la lecture seule imbriquée rend celle qui l\'entoure');
  ['fn', null, {}].forEach((fn) => {
    assert.throws(() => moteur.transaction((tx) => tx.enLectureSeule(fn)), erreurTechnique(undefined, /enLectureSeule\(fn\) : fn est une fonction/u));
  });
});

test('ni transaction imbriquée, ni promesse, ni tx gardée après la fin', () => {
  const { moteur, ids } = monde();
  const avant = photo(moteur);
  assert.throws(() => moteur.transaction(() => moteur.transaction(() => 1)), erreurTechnique(undefined, /imbriquée/));
  assert.throws(() => moteur.transaction((tx) => {
    tx.modifier('etablissements', ids.A2, { nom: 'Autre nom' });
    return Promise.resolve(1);
  }), erreurTechnique(undefined, /synchrone/));
  assert.equal(photo(moteur), avant);
  let gardee = null;
  moteur.transaction((tx) => {
    gardee = tx;
  });
  assert.throws(() => gardee.lire('etablissements', {}), erreurTechnique(undefined, /terminée/));
});

test('l\'heure d\'une transaction est fixe ; la transaction voit ses écritures, les autres lecteurs non', () => {
  const { moteur, ids, horloge } = monde();
  moteur.transaction((tx) => {
    const debut = tx.maintenant();
    horloge.instant = '2027-12-03T09:00:00.000Z';
    assert.equal(tx.maintenant(), debut);
    tx.modifier('etablissements', ids.A2, { nom: 'Nouveau nom' });
    assert.equal(tx.un('etablissements', ids.A2).nom, 'Nouveau nom');
    assert.equal(moteur.un('etablissements', ids.A2).nom, 'Établissement A2');
  });
  assert.equal(moteur.transaction((tx) => tx.maintenant()).resultat, '2027-12-03T09:00:00.000Z');
  assert.equal(moteur.un('etablissements', ids.A2).nom, 'Nouveau nom');
});

test('les changements rendus sont gelés et disent chaque écriture', () => {
  const { moteur, ids } = monde();
  const { resultat, changements } = moteur.transaction((tx) => {
    const sequence = tx.inserer('sequences_documents', { etablissement_id: ids.A2, type_document: 'devis' });
    tx.modifier('sequences_documents', sequence.id, { prefixe: 'D-' });
    tx.supprimer('sequences_documents', sequence.id);
    return sequence.id;
  });
  assert.deepEqual(simple(changements.map((changement) => [changement.type, changement.table, changement.cle])), [
    ['insertion', 'sequences_documents', resultat],
    ['modification', 'sequences_documents', resultat],
    ['suppression', 'sequences_documents', resultat],
  ]);
  assert.ok(Object.isFrozen(changements) && changements.every((changement) => Object.isFrozen(changement)));
});

test('modifier et supprimer : ligne introuvable, colonne inconnue et clé primaire changée sont des erreurs techniques', () => {
  const { moteur, ids } = monde();
  assert.throws(() => moteur.transaction((tx) => tx.modifier('etablissements', 999999, { nom: 'x' })), erreurTechnique('ligne_introuvable'));
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('sequences_documents', 999999)), erreurTechnique('ligne_introuvable'));
  assert.throws(() => moteur.transaction((tx) => tx.modifier('etablissements', ids.A2, { inconnue: 'x' })), erreurTechnique('colonne_inconnue'));
  assert.throws(() => moteur.transaction((tx) => tx.modifier('etablissements', ids.A2, { id: ids.A2 + 100 })), erreurTechnique('cle_primaire'));
  assert.throws(() => moteur.transaction((tx) => tx.verrouiller('etablissements', 999999)), erreurTechnique('ligne_introuvable'));
  moteur.transaction((tx) => tx.verrouiller('etablissements', ids.A2));
});

test('la colonne identité se tire du compteur : jamais donnée à l\'insertion', () => {
  const { moteur, ids } = monde();
  assert.throws(() => moteur.transaction((tx) => tx.inserer('sequences_documents', { id: 1, etablissement_id: ids.A2, type_document: 'devis' })), erreurTechnique('identite'));
});

test('les compteurs d\'identité avancent même quand la transaction est annulée, et ne reculent jamais', () => {
  const { moteur, ids } = monde();
  const avant = moteur.compteurs().sequences_documents;
  assert.throws(() => moteur.transaction((tx) => {
    tx.inserer('sequences_documents', { etablissement_id: ids.A2, type_document: 'devis' });
    throw new Error('abandon');
  }));
  assert.equal(moteur.compteurs().sequences_documents, avant + 1);
  const ligne = moteur.transaction((tx) => tx.inserer('sequences_documents', { etablissement_id: ids.A2, type_document: 'devis' })).resultat;
  assert.equal(ligne.id, avant + 2);
  assert.throws(() => moteur.fixerCompteurs({ sequences_documents: avant }), erreurTechnique(undefined, /ne recule jamais/));
  assert.throws(() => moteur.fixerCompteurs({ notifications: 1 }), erreurTechnique(undefined, /pas de compteur/));
  moteur.fixerCompteurs({ sequences_documents: avant + 10 });
  assert.equal(moteur.compteurs().sequences_documents, avant + 10);
});

test('numéros de document : suivis, par clé, sans trou après une annulation', () => {
  const { moteur, ids } = monde();
  const suivant = (cle) => moteur.transaction((tx) => tx.numeroSuivant(ids.A1, 'facture', cle)).resultat;
  assert.equal(suivant('2027'), 1);
  assert.equal(suivant('2027'), 2);
  assert.throws(() => moteur.transaction((tx) => {
    assert.equal(tx.numeroSuivant(ids.A1, 'facture', '2027'), 3);
    throw new Error('vente abandonnée');
  }));
  assert.equal(suivant('2027'), 3);
  assert.equal(suivant('2028'), 1);
  const sequence = moteur.lire('sequences_documents', { etablissement_id: ids.A1, type_document: 'facture', period_key: '2028' })[0];
  assert.equal(sequence.prochain_numero, 2);
  assert.equal(sequence.created_at, INSTANT_DU_MONDE);
  assert.equal(moteur.transaction((tx) => [tx.numeroSuivant(ids.A2, 'avoir', '2027'), tx.numeroSuivant(ids.A2, 'avoir', '2027')]).resultat.join(','), '1,2');
  assert.throws(() => moteur.transaction((tx) => tx.numeroSuivant(999999, 'facture', '2027')), refusBase('sequences_documents_etablissement_id_foreign', 'cible_absente'));
});

/* ---------- Déclencheurs différés ---------- */

/**
 * Un moteur d'essai dont la table parents a un déclencheur différé, parents_code_final : il relit la ligne à la fin de
 * la transaction et refuse un parent dont le code commence encore par « M » ; chaque appel est noté dans `appels`.
 */
function moteurAvecUnDifere() {
  const base = chargerLaBase({ parties: false });
  const appels = [];
  base.DECLENCHEURS.ajouter('parents_code_final', {
    table: 'parents',
    moments: ['insertion', 'modification', 'suppression'],
    differe: true,
    verifier(ancienne, nouvelle, tx) {
      appels.push({ ancienne: ancienne === null ? null : ancienne.code, nouvelle: nouvelle === null ? null : nouvelle.code });
      const ligne = tx.un('parents', (nouvelle === null ? ancienne : nouvelle).id);
      if (ligne !== null && ligne.code.startsWith('M')) {
        throw base.DECLENCHEURS.refus('parents', 'parents_code_final', 'code_final');
      }
    },
  });
  const schema = schemaDEssai();
  schema.tables.parents.declencheurs = ['parents_code_final'];
  return { ...moteurDEssai({ base, schema }), appels };
}

test('déclencheur différé : il passe à la fin de la transaction, une fois par écriture, et lit l\'état final', () => {
  const { moteur, appels } = moteurAvecUnDifere();
  const parent = moteur.transaction((tx) => {
    const ligne = tx.inserer('parents', { groupe: 1, code: 'MAUV' });
    assert.equal(appels.length, 0, 'rien ne passe pendant la transaction');
    tx.modifier('parents', ligne.id, { code: 'BON' });
    return ligne;
  }).resultat;
  assert.deepEqual(simple(appels), [{ ancienne: null, nouvelle: 'MAUV' }, { ancienne: 'MAUV', nouvelle: 'BON' }], 'chaque écriture garde ses deux lignes');
  assert.equal(moteur.un('parents', parent.id).code, 'BON');
  appels.length = 0;
  moteur.transaction((tx) => tx.supprimer('parents', parent.id));
  assert.deepEqual(simple(appels), [{ ancienne: 'BON', nouvelle: null }]);
  assert.equal(moteur.un('parents', parent.id), null);
});

test('déclencheur différé : son refus à la fin annule toute la transaction, même les écritures faites après', () => {
  const { moteur } = moteurAvecUnDifere();
  const premier = inserer(moteur, 'parents', { groupe: 1, code: 'P1' });
  const avant = JSON.stringify([moteur.lignes('parents'), moteur.lignes('enfants')]);
  const compteur = moteur.compteurs().parents;
  assert.throws(() => moteur.transaction((tx) => {
    tx.modifier('parents', premier.id, { code: 'MAUV' });
    tx.inserer('enfants', { parent_simple: premier.id });
    return 'la fonction est allée au bout';
  }), refusBase('parents_code_final', 'code_final'));
  assert.equal(JSON.stringify([moteur.lignes('parents'), moteur.lignes('enfants')]), avant);
  assert.ok(moteur.compteurs().enfants >= 1, 'le compteur de l\'enfant a avancé et ne recule pas');
  assert.equal(moteur.compteurs().parents, compteur);
  assert.throws(() => inserer(moteur, 'parents', { groupe: 1, code: 'MAUV' }), refusBase('parents_code_final', 'code_final'));
  assert.equal(moteur.lignes('parents').length, 1);
});

test('déclencheur différé : charger le fait passer avec les déclencheurs, pas sans eux', () => {
  const { moteur, appels } = moteurAvecUnDifere();
  moteur.charger([['parents', [{ id: 1, groupe: 1, code: 'M1' }]]]);
  assert.equal(appels.length, 0, 'sans les déclencheurs, rien ne passe');
  assert.equal(moteur.un('parents', 1).code, 'M1');
  assert.throws(() => moteur.charger([['parents', [{ id: 2, groupe: 1, code: 'M2' }]]], { declencheurs: true }), refusBase('parents_code_final', 'code_final'));
  assert.equal(moteur.un('parents', 2), null);
  moteur.charger([['parents', [{ id: 3, groupe: 1, code: 'P3' }]]], { declencheurs: true });
  assert.equal(moteur.un('parents', 3).code, 'P3');
});

test('déclencheur différé : appliquer (le rejeu du journal) ne le fait pas passer, comme les autres déclencheurs', () => {
  const { moteur, appels } = moteurAvecUnDifere();
  moteur.appliquer([{ type: 'insertion', table: 'parents', cle: 1, ligne: { id: 1, groupe: 1, code: 'MAUV' } }]);
  assert.equal(appels.length, 0);
  assert.equal(moteur.un('parents', 1).code, 'MAUV');
});

/* ---------- Lectures ---------- */

test('lignes() garde le même tableau gelé jusqu\'au prochain changement de la table ; lire() et un()', () => {
  const { moteur, ids } = monde();
  const premiere = moteur.lignes('etablissements');
  assert.equal(moteur.lignes('etablissements'), premiere);
  assert.ok(Object.isFrozen(premiere));
  moteur.transaction((tx) => tx.modifier('etablissements', ids.A2, { nom: 'x' }));
  assert.notEqual(moteur.lignes('etablissements'), premiere);
  assert.deepEqual(simple(moteur.lire('etablissements', { societe_id: ids.A }).map((ligne) => ligne.id)), [ids.A1, ids.A2]);
  assert.deepEqual(simple(moteur.lire('identifiants', { etablissement_id: null }).map((ligne) => ligne.id)), [ids.idPA, ids.idPB, ids.idPC, ids.idMcC]);
  assert.deepEqual(simple(moteur.lire('etablissements', (ligne) => ligne.revente_articles).map((ligne) => ligne.id)), [ids.A1, ids.B1]);
  assert.equal(moteur.un('autorisations_affectations', { affectation_id: ids.affVendA1, autorisation: 'client.view' }).autorisation, 'client.view');
  assert.equal(moteur.un('autorisations_affectations', { affectation_id: ids.affVendA1, autorisation: 'facture.emettre' }), null);
  assert.throws(() => moteur.un('autorisations_affectations', ids.affVendA1), erreurTechnique(undefined, /la clé est un objet/));
  assert.throws(() => moteur.lire('etablissements', { inconnue: 1 }), erreurTechnique('colonne_inconnue'));
});

/* ---------- Préparer, charger, appliquer ---------- */

test('preparer : rien n\'est validé avant valider() ; jeter() annule ; rien d\'autre ne s\'ouvre entre les deux', () => {
  const { moteur, ids } = monde();
  const avant = photo(moteur);
  const preparee = moteur.preparer((tx) => tx.modifier('etablissements', ids.A2, { nom: 'Préparé' }).nom);
  assert.equal(preparee.resultat, 'Préparé');
  assert.equal(photo(moteur), avant);
  assert.throws(() => moteur.transaction(() => 1), erreurTechnique(undefined, /attend encore/));
  preparee.jeter();
  assert.equal(photo(moteur), avant);
  assert.throws(() => preparee.valider(), erreurTechnique(undefined, /déjà validée ou jetée/));
  const seconde = moteur.preparer((tx) => tx.modifier('etablissements', ids.A2, { nom: 'Validé' }));
  seconde.valider();
  assert.equal(moteur.un('etablissements', ids.A2).nom, 'Validé');
});

test('charger : identités données, compteur porté au plus grand ; clés vérifiées à la fin, tout ou rien', () => {
  const { moteur } = moteurDEssai();
  moteur.charger([
    ['enfants', [{ id: 3, parent_simple: 7 }]],
    ['parents', [{ id: 7, groupe: 1, code: 'P7' }]],
  ]);
  assert.equal(moteur.compteurs().parents, 7);
  assert.equal(inserer(moteur, 'parents', { groupe: 1, code: 'P8' }).id, 8);
  const avant = JSON.stringify([moteur.lignes('parents'), moteur.lignes('enfants')]);
  assert.throws(() => moteur.charger([['enfants', [{ id: 4, parent_simple: 70 }]]]), refusBase('enfants_parent_simple_foreign', 'cible_absente'));
  assert.equal(JSON.stringify([moteur.lignes('parents'), moteur.lignes('enfants')]), avant);
  assert.throws(() => moteur.charger([['enfants', [{ id: 5, parent_simple: 9 }]], ['parents', [{ id: 9, groupe: 1, code: 'P9' }]]], { declencheurs: true }),
    refusBase('enfants_parent_simple_foreign', 'cible_absente'));
});

test('appliquer : le journal du monde, rejoué sur un moteur neuf, redonne les mêmes tables (rejeu de persistance)', () => {
  const premier = monde();
  premier.moteur.transaction((tx) => {
    tx.numeroSuivant(premier.ids.A1, 'facture', '2027');
    tx.supprimer('journal_audit', premier.ids.jExpireA);
  });
  const journal = [];
  const { moteur: second } = monde();
  journal.push(...second.transaction((tx) => {
    tx.numeroSuivant(premier.ids.A1, 'facture', '2027');
    tx.supprimer('journal_audit', premier.ids.jExpireA);
  }).changements);
  const neuf = creerMoteur(premier.base, horlogeDeTest());
  const { leModele } = require('./contexte.js');
  neuf.appliquer(leModele().journal);
  neuf.appliquer(journal);
  assert.equal(photo(neuf), photo(premier.moteur));
  Object.entries(neuf.compteurs()).forEach(([nomDeTable, valeur]) => {
    assert.ok(valeur <= premier.moteur.compteurs()[nomDeTable], nomDeTable);
    if (nomDeTable !== premier.base.Moteur.TIRAGES) {
      assert.ok(valeur >= Math.max(0, ...neuf.lignes(nomDeTable).map((ligne) => ligne.id)), nomDeTable);
    }
  });
});

test('appliquer : une unicité qui ne tient plus est une erreur technique, et rien n\'est appliqué', () => {
  const { moteur, ids } = monde();
  const avant = photo(moteur);
  const ligne = moteur.un('sequences_documents', ids.sequenceA1);
  assert.throws(() => moteur.appliquer([
    { type: 'modification', table: 'etablissements', cle: ids.A2, ligne: { ...moteur.un('etablissements', ids.A2), nom: 'x' } },
    { type: 'insertion', table: 'sequences_documents', cle: 99999, ligne: { ...ligne, id: 99999 } },
  ]), erreurTechnique(undefined, /sequences_documents_unique ne tient plus/));
  assert.equal(photo(moteur), avant);
  assert.throws(() => moteur.appliquer([{ type: 'renommage', table: 'etablissements' }]), erreurTechnique(undefined, /illisible/));
  assert.throws(() => moteur.appliquer([{ type: 'suppression', table: 'etablissements', cle: 999999 }]), erreurTechnique(undefined, /n'a pas la ligne/));
});
