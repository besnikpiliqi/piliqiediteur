/* L'isolation de chaque lecture et de chaque écriture (plan, 1.17 ; étape 1c).

   1. Chaque type de compte de plateau.js lit par Lire exactement les lignes que attendus/isolation.json écrit depuis
      les règles, table par table (ici, compter, ou, un, parUuid) ; aucune autre.
   2. Une ligne hors de la portée reçoit exactement la réponse d'une ligne absente : null pour un et parUuid, absente
      des listes ; une clé forgée d'un autre type ne vise rien et ne lève rien.
   3. Un geste qui vise une ligne hors de la portée (identifiant d'une autre société, d'un autre établissement, d'un
      compte que la session ne voit pas) rend exactement la réponse du même geste sur un identifiant absent : même
      réponse, mêmes tables, mêmes compteurs, même inscription au compteur des appels, console vide.

   Les positions du lien d'un cabinet avec ses clients (module 13) et un second cabinet n'existent pas encore : leurs
   cas arrivent avec leur module. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { ouvrirUnePage, leMonde, SESSIONS, motDePasse, simple } = require('./plateau.js');
const { TABLES_DU_MODULE_1 } = require('./charger.js');
const { uuidFictif } = require('./contexte.js');
const ATTENDUS = require('./attendus/isolation.json');

const REFERENTIELS = Object.freeze(['referentiel_autorisations_etablissement', 'referentiel_autorisations_societe']);
const TABLES_LUES = Object.freeze(TABLES_DU_MODULE_1.filter((table) => !ATTENDUS.jamais.includes(table) && !REFERENTIELS.includes(table)));
const ABSENT = 999999;
const UUID_ABSENT = uuidFictif(4095);

/** Les établissements que chaque compte ouvre (comptes-et-equipe.md, cabinets.md). */
const OUVRABLES = Object.freeze({
  pA: ['A1', 'A2'], adminTousA: ['A1', 'A2'], adminSelA: ['A1'], respA1: ['A1'], vendA1: ['A1'], obsA1: ['A1'], vendA2: ['A2'],
  ecA: [], pB: ['B1'], vendB1: ['B1'], pC: ['C1'], mcC: ['C1'],
});

const { lignes: LIGNES_DU_MONDE, ids: IDS } = leMonde();
const NOMS = new Map(Object.entries(IDS).map(([nom, valeur]) => [valeur, nom]));

function nomDe(valeur) {
  assert.ok(NOMS.has(valeur), `ligne sans nom dans le monde : ${valeur}`);
  return NOMS.get(valeur);
}

/** Le nom d'une ligne, comme isolation.json l'écrit. */
function nomDeLaLigne(table, ligne) {
  switch (table) {
    case 'autorisations_affectations':
      return `${nomDe(ligne.affectation_id)}:${ligne.autorisation}`;
    case 'autorisations_societe':
      return `${nomDe(ligne.user_id)}:${ligne.autorisation}`;
    case 'traces_audit':
      return nomDe(ligne.entree_audit_id);
    default:
      return nomDe(ligne.id);
  }
}

function lignesDuMonde(table) {
  return LIGNES_DU_MONDE.find(([nom]) => nom === table)[1];
}

function trier(noms) {
  return [...noms].sort();
}

test('chaque table en service a sa politique de lecture, ou n\'est jamais lue', async () => {
  const plateau = await ouvrirUnePage();
  assert.deepEqual(trier(plateau.page.__base.lectures.tablesSansPolitique([...TABLES_DU_MODULE_1])), trier(ATTENDUS.jamais));
  assert.deepEqual(trier(Object.keys(ATTENDUS.sessions)), trier(Object.keys(SESSIONS)));
  Object.values(ATTENDUS.sessions).forEach((attendu) => assert.deepEqual(trier(Object.keys(attendu)), trier([...TABLES_LUES, 'referentiels'])));
});

Object.keys(SESSIONS).forEach((type) => {
  test(`lectures : ${type}`, async (t) => {
    const plateau = await ouvrirUnePage({ session: type });
    const { Lire, SCHEMA } = plateau.page;
    const attendu = ATTENDUS.sessions[type];

    await t.test('ici, compter et ou montrent exactement les lignes de la portée', () => {
      TABLES_LUES.forEach((table) => {
        const vues = simple(Lire.ici(table)).map((ligne) => nomDeLaLigne(table, ligne));
        assert.deepEqual(trier(vues), trier(attendu[table]), table);
        assert.equal(Lire.compter(table), attendu[table].length, table);
        assert.equal(Lire.ou(table, () => true).length, attendu[table].length, table);
      });
      REFERENTIELS.forEach((table) => {
        assert.equal(Lire.ici(table).length, attendu.referentiels ? lignesDuMonde(table).length : 0, table);
      });
      ATTENDUS.jamais.forEach((table) => {
        assert.ok(lignesDuMonde(table).length > 0, `${table} a des lignes dans le monde`);
        assert.equal(Lire.ici(table).length, 0, table);
      });
    });

    await t.test('une ligne hors de la portée reçoit la réponse d\'une ligne absente', () => {
      TABLES_DU_MODULE_1.forEach((table) => {
        const definition = SCHEMA.tables[table];
        const colonnes = definition.unicites.find((unicite) => unicite.nom === `${table}_pkey`).colonnes;
        const cleDe = (ligne) => (colonnes.length === 1 ? ligne[colonnes[0]] : Object.fromEntries(colonnes.map((colonne) => [colonne, ligne[colonne]])));
        const estVisible = (ligne) => {
          if (REFERENTIELS.includes(table)) {
            return attendu.referentiels;
          }
          return !ATTENDUS.jamais.includes(table) && attendu[table].includes(nomDeLaLigne(table, ligne));
        };
        lignesDuMonde(table).forEach((ligne) => {
          const visible = estVisible(ligne);
          const lue = Lire.un(table, cleDe(ligne));
          if (visible) {
            assert.deepEqual(simple(lue), simple(ligne), `${table} ${JSON.stringify(cleDe(ligne))}`);
          } else {
            assert.equal(lue, null, `${table} ${JSON.stringify(cleDe(ligne))}`);
          }
          if (definition.colonnes.uuid !== undefined && definition.colonnes.uuid.type === 'uuid') {
            assert.equal(Lire.parUuid(table, ligne.uuid) !== null, visible, `${table} par uuid`);
          }
        });
      });
      assert.equal(Lire.un('users', ABSENT), null);
      assert.equal(Lire.un('notifications', UUID_ABSENT), null);
      assert.equal(Lire.parUuid('etablissements', UUID_ABSENT), null);
    });

    await t.test('une clé forgée d\'un autre type ne vise rien et ne lève rien', () => {
      const ligne = lignesDuMonde('users')[0];
      [String(ligne.id), -ligne.id, 0, ligne.id + 0.5, null, undefined, {}, [ligne.id], true].forEach((forgee) => {
        assert.equal(Lire.un('users', forgee), null, JSON.stringify(forgee));
      });
      const affectation = lignesDuMonde('autorisations_affectations')[0];
      assert.equal(Lire.un('autorisations_affectations', { affectation_id: affectation.affectation_id }), null);
      assert.equal(Lire.un('autorisations_affectations', { ...affectation, autre: 1 }), null);
      assert.equal(Lire.un('autorisations_affectations', { affectation_id: String(affectation.affectation_id), autorisation: affectation.autorisation }), null);
      assert.deepEqual(simple(Lire.ici('users', { id: String(ligne.id) })), []);
      assert.deepEqual(simple(Lire.ici('users', { societe_id: 'A' })), []);
      assert.equal(Lire.parUuid('users', 'pas-un-uuid'), null);
      assert.equal(Lire.parUuid('users', 42), null);
      assert.throws(() => Lire.ici('users', { colonne_inconnue: 1 }), (erreur) => erreur.detail.motif === 'filtre');
      assert.throws(() => Lire.ici('table_inconnue'), (erreur) => erreur.detail.motif === 'table_inconnue');
    });
    assert.deepEqual(plateau.consignes, []);
  });
});

/* ---------- 3. Les gestes sur une ligne hors de la portée ---------- */

/**
 * Les sondes : [geste, table visée, données (cible, session) → objet, options]. La cible est un identifiant d'une
 * ligne de la table, ou ABSENT.
 */
const SONDES = Object.freeze([
  ['compte.suspendre', 'users', (cible) => ({ user_id: cible })],
  ['compte.redonner_acces', 'users', (cible) => ({ user_id: cible, present: false })],
  ['autorisations.cocher', 'users', (cible) => ({ user_id: cible, autorisations: [] })],
  ['compte.nommer_responsable', 'users', (cible) => ({ user_id: cible })],
  ['administrateur.portee', 'users', (cible) => ({ user_id: cible, tous: true })],
  ['etablissement.modifier', 'etablissements', (cible) => ({ etablissement_id: cible, ville: 'Lyon' })],
  ['etablissement.fermer', 'etablissements', (cible, type) => ({ etablissement_id: cible, motif: 'temporaire', mot_de_passe: SESSIONS[type] === null ? 'aucun' : motDePasse(SESSIONS[type][0]) })],
  ['etablissement.proprietaire_vend', 'etablissements', (cible, type) => ({ etablissement_id: cible, coche: true, mot_de_passe: SESSIONS[type] === null ? 'aucun' : motDePasse(SESSIONS[type][0]) })],
  ['compte.creer', 'etablissements', (cible) => ({ role: 'vendeur', etablissement_id: cible, nom: 'Nina Nouvelle' }), { jeton: uuidFictif(100) }],
  ['administrateur.creer', 'etablissements', (cible) => ({ nom: 'Ada Admin', tous: false, etablissements: [cible] }), { jeton: uuidFictif(101) }],
  ['notification.lue', 'notifications', (cible) => ({ notification_id: cible })],
]);

/** Les cibles hors de la portée d'une session, pour une table : celles qu'elle ne lit pas. */
function ciblesCachees(type, table) {
  const visibles = new Set(ATTENDUS.sessions[type][table]);
  return lignesDuMonde(table).filter((ligne) => !visibles.has(nomDeLaLigne(table, ligne))).map((ligne) => ligne.id);
}

Object.keys(SESSIONS).forEach((type) => {
  test(`gestes hors de la portée : ${type}`, async (t) => {
    const plateau = await ouvrirUnePage({ session: type });
    const photo = plateau.photo();
    const compteurs = JSON.stringify(plateau.moteur().compteurs());
    let appels = plateau.appels().length;

    /** Un appel de sonde : la réponse, et rien n'a changé dans les tables ni dans les compteurs. */
    async function sonder(geste, donnees, options) {
      const reponse = await plateau.appeler(geste, donnees, options);
      assert.equal(plateau.photo(), photo, `${geste} ${JSON.stringify(donnees)} n'écrit rien`);
      assert.equal(JSON.stringify(plateau.moteur().compteurs()), compteurs);
      const nouveaux = plateau.appels().slice(appels);
      assert.deepEqual(nouveaux, [{ geste, origine: 'geste' }]);
      appels += 1;
      return reponse;
    }

    for (const [geste, table, donnees, options = {}] of SONDES) {
      await t.test(geste, async () => {
        const absente = await sonder(geste, donnees(table === 'notifications' ? UUID_ABSENT : ABSENT, type), options);
        assert.equal(absente.ok, false);
        for (const cible of ciblesCachees(type, table)) {
          assert.deepEqual(await sonder(geste, donnees(cible, type), options), absente, `${geste} sur ${NOMS.get(cible) || cible}`);
        }
      });
    }

    await t.test('espace.ouvrir', async () => {
      const compte = SESSIONS[type] === null ? null : SESSIONS[type][0];
      const ouvrables = new Set(compte === null ? [] : OUVRABLES[compte]);
      const absente = await sonder('espace.ouvrir', { espace: 'etablissement', etablissement_id: ABSENT });
      for (const ligne of lignesDuMonde('etablissements').filter((candidate) => !ouvrables.has(nomDe(candidate.id)))) {
        assert.deepEqual(await sonder('espace.ouvrir', { espace: 'etablissement', etablissement_id: ligne.id }), absente, nomDe(ligne.id));
      }
    });
    assert.deepEqual(plateau.consignes, []);
  });
});
