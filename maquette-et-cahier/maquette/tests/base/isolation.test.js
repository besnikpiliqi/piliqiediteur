/* L'isolation de chaque lecture et de chaque écriture (plan, 1.6 et 1.17 ; étape 1c).

   1. Chaque type de compte de plateau.js voit exactement les lignes que attendus/isolation.json écrit depuis les
      règles, table par table (ici, compter, ou), nommées par leur id dans le lecteur interne de la base ; aucune autre.
      Lire, le lecteur des écrans, rend ces mêmes lignes projetées : chacune désignée par son uuid, jamais par son id ;
      une référence vers une autre ligne sous le nom de la colonne sans _id, avec l'uuid de la ligne visée quand la
      session la voit et vide sinon ; ni id, ni colonne *_id, ni colonne secrète. La projection attendue se recalcule ici
      depuis le schéma, sans le code de la page.
   2. Une ligne hors de la portée reçoit exactement la réponse d'une ligne absente : null pour un et parUuid, absente
      des listes ; une clé forgée d'un autre type ne vise rien et ne lève rien ; un id interne ne désigne rien.
   3. Un geste qui vise une ligne hors de la portée (uuid d'une ligne d'une autre société, d'un autre établissement,
      d'un compte que la session ne voit pas, ou id interne d'une ligne) rend exactement la réponse du même geste sur
      un uuid absent : même réponse, mêmes tables, mêmes compteurs, même inscription au compteur des appels, console
      vide.

   Les positions du lien d'un cabinet avec ses clients (module 13) n'existent pas encore : leurs cas arrivent avec leur
   module. */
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
  ecA: [], pB: ['B1'], vendB1: ['B1'], pC: ['C1', 'C2'], mcC: ['C1'], adminDeuxA: ['A1', 'A2'],
});

const { lignes: LIGNES_DU_MONDE, ids: IDS } = leMonde();
const NOMS = new Map(Object.entries(IDS).map(([nom, valeur]) => [valeur, nom]));

function nomDe(valeur) {
  assert.ok(NOMS.has(valeur), `ligne sans nom dans le monde : ${valeur}`);
  return NOMS.get(valeur);
}

/** Le nom d'une ligne (lue par le lecteur interne, avec ses id), comme isolation.json l'écrit. */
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

/** Le lecteur interne de la page dans la portée de sa session (les lignes entières, avec leurs id). */
function lecteurInterne(page) {
  return page.__base.lectures.creer(() => ({ lecteur: page.__base.moteur(), portee: page.__base.session.portee() }));
}

/** La colonne qui désigne une ligne de la table aux écrans : uuid, ou id quand la clé primaire est un uuid ; sinon null. */
function designationDe(SCHEMA, table) {
  const colonnes = SCHEMA.tables[table].colonnes;
  if (colonnes.uuid !== undefined && colonnes.uuid.type === 'uuid') {
    return 'uuid';
  }
  return colonnes.id !== undefined && colonnes.id.type === 'uuid' ? 'id' : null;
}

/**
 * La projection qu'un écran doit lire d'une ligne visible, recalculée depuis le schéma (plan, 1.6) : chaque colonne
 * recopiée, sauf une colonne secrète (omise), l'id (rendu sous « uuid » quand il est un uuid, omis sinon), une
 * référence vers une table qui a un uuid (rendue sous son nom sans _id, avec l'uuid de la ligne visée quand la session
 * la voit, vide sinon), une référence polymorphe (de même, par la table de son nom) ; toute autre colonne *_id omise.
 */
function projectionAttendue(SCHEMA, interne, table, ligne) {
  const definition = SCHEMA.tables[table];
  const references = new Map();
  definition.cles.forEach((cle) => cle.colonnes.forEach((colonne, rang) => {
    if (cle.vers[rang] === 'id' && !references.has(colonne)) {
      references.set(colonne, cle.table);
    }
  }));
  const uuidVisible = (visee, id) => {
    const colonne = designationDe(SCHEMA, visee);
    if (id === null || colonne === null) {
      return null;
    }
    const trouvee = interne.ici(visee).find((candidate) => candidate.id === id);
    return trouvee === undefined ? null : trouvee[colonne];
  };
  const attendue = {};
  Object.entries(definition.colonnes).forEach(([colonne, def]) => {
    if (def.secret === true) {
      return;
    }
    if (colonne === 'id') {
      if (def.type === 'uuid') {
        attendue.uuid = ligne.id;
      }
      return;
    }
    const nom = colonne.endsWith('_id') ? colonne.slice(0, -3) : colonne;
    if (references.has(colonne)) {
      if (designationDe(SCHEMA, references.get(colonne)) !== null) {
        attendue[nom] = uuidVisible(references.get(colonne), ligne[colonne]);
      }
      return;
    }
    if (colonne.endsWith('_id')) {
      if (definition.colonnes[`${nom}_type`] !== undefined) {
        const visee = ligne[`${nom}_type`] === null ? null : SCHEMA.nomsPolymorphes[ligne[`${nom}_type`]];
        attendue[nom] = visee === undefined || visee === null ? null : uuidVisible(visee, ligne[colonne]);
      }
      return;
    }
    attendue[colonne] = ligne[colonne];
  });
  return attendue;
}

/** Une ligne lue par un écran ne porte ni id, ni colonne *_id, ni colonne secrète d'aucune table. */
function verifierSansIdentifiantInterne(SCHEMA, table, ligne) {
  const secretes = new Set(Object.values(SCHEMA.tables).flatMap((definition) => Object.entries(definition.colonnes)
    .filter(([, def]) => def.secret === true).map(([colonne]) => colonne)));
  Object.keys(ligne).forEach((cle) => {
    assert.notEqual(cle, 'id', `${table} : id`);
    assert.equal(cle.endsWith('_id'), false, `${table} : ${cle}`);
    assert.equal(secretes.has(cle), false, `${table} : ${cle} est secrète`);
  });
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
    const interne = lecteurInterne(plateau.page);
    const attendu = ATTENDUS.sessions[type];

    await t.test('ici, compter et ou montrent exactement les lignes de la portée', () => {
      TABLES_LUES.forEach((table) => {
        const vues = simple(interne.ici(table)).map((ligne) => nomDeLaLigne(table, ligne));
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
        assert.equal(interne.ici(table).length, 0, table);
      });
    });

    await t.test('Lire rend ces lignes projetées : uuid, références visibles, ni id, ni *_id, ni secret', () => {
      [...TABLES_LUES, ...REFERENTIELS].forEach((table) => {
        const lues = simple(Lire.ici(table));
        const attendues = simple(interne.ici(table)).map((ligne) => projectionAttendue(SCHEMA, interne, table, ligne));
        assert.deepEqual(lues, attendues, table);
        lues.forEach((ligne) => verifierSansIdentifiantInterne(SCHEMA, table, ligne));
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
        const designation = designationDe(SCHEMA, table);
        lignesDuMonde(table).forEach((ligne) => {
          const visible = estVisible(ligne);
          const lue = interne.un(table, cleDe(ligne));
          if (visible) {
            assert.deepEqual(simple(lue), simple(ligne), `${table} ${JSON.stringify(cleDe(ligne))}`);
          } else {
            assert.equal(lue, null, `${table} ${JSON.stringify(cleDe(ligne))}`);
          }
          if (designation !== null) {
            const publique = Lire.parUuid(table, ligne[designation]);
            if (visible) {
              assert.deepEqual(simple(publique), projectionAttendue(SCHEMA, interne, table, simple(lue)), `${table} par uuid`);
            } else {
              assert.equal(publique, null, `${table} par uuid`);
            }
          }
        });
      });
      assert.equal(interne.un('users', ABSENT), null);
      assert.equal(interne.un('notifications', UUID_ABSENT), null);
      assert.equal(Lire.parUuid('notifications', UUID_ABSENT), null);
      assert.equal(Lire.parUuid('etablissements', UUID_ABSENT), null);
    });

    await t.test('une clé forgée d\'un autre type ne vise rien et ne lève rien ; un id interne ne désigne rien', () => {
      const ligne = lignesDuMonde('users')[0];
      [String(ligne.id), -ligne.id, 0, ligne.id + 0.5, null, undefined, {}, [ligne.id], true].forEach((forgee) => {
        assert.equal(interne.un('users', forgee), null, JSON.stringify(forgee));
      });
      const affectation = lignesDuMonde('autorisations_affectations')[0];
      assert.equal(interne.un('autorisations_affectations', { affectation_id: affectation.affectation_id }), null);
      assert.equal(interne.un('autorisations_affectations', { ...affectation, autre: 1 }), null);
      assert.equal(interne.un('autorisations_affectations', { affectation_id: String(affectation.affectation_id), autorisation: affectation.autorisation }), null);
      assert.deepEqual(simple(interne.ici('users', { id: String(ligne.id) })), []);
      assert.deepEqual(simple(interne.ici('users', { societe_id: 'A' })), []);
      assert.deepEqual(simple(Lire.ici('users', { uuid: String(ligne.id) })), []);
      assert.deepEqual(simple(Lire.ici('users', { societe: 'A' })), []);
      assert.equal(Lire.parUuid('users', 'pas-un-uuid'), null);
      assert.equal(Lire.parUuid('users', 42), null);
      assert.equal(Lire.parUuid('users', ligne.id), null);
      assert.equal(Lire.parUuid('users', String(ligne.id)), null);
      assert.equal(Lire.parUuid('users', ligne.uuid.toUpperCase()), null);
      assert.equal(Lire.un, undefined, 'les écrans ne lisent pas une ligne par son id');
      assert.throws(() => Lire.ici('users', { id: ligne.id }), (erreur) => erreur.detail.motif === 'filtre');
      assert.throws(() => Lire.ici('users', { societe_id: ligne.societe_id }), (erreur) => erreur.detail.motif === 'filtre');
      assert.throws(() => Lire.ici('users', { colonne_inconnue: 1 }), (erreur) => erreur.detail.motif === 'filtre');
      assert.throws(() => Lire.ici('table_inconnue'), (erreur) => erreur.detail.motif === 'table_inconnue');
      assert.throws(() => Lire.parUuid('autorisations_societe', ligne.uuid), (erreur) => erreur.detail.motif === 'uuid');
    });
    assert.deepEqual(plateau.consignes, []);
  });
});

/* ---------- 3. Les gestes sur une ligne hors de la portée ---------- */

/** Le mot de passe de la session (celui de son compte), ou un mot quelconque sans session. */
function motDePasseDe(type) {
  return SESSIONS[type] === null ? 'aucun' : motDePasse(SESSIONS[type][0]);
}

/**
 * Les sondes : [geste, table visée, données (cible, session) → objet, options]. La cible est l'uuid d'une ligne de la
 * table, un uuid absent, ou l'id interne d'une ligne.
 */
const SONDES = Object.freeze([
  ['compte.suspendre', 'users', (cible) => ({ compte: cible })],
  ['compte.reactiver', 'users', (cible) => ({ compte: cible })],
  ['compte.retirer', 'users', (cible) => ({ compte: cible })],
  ['compte.reintegrer', 'users', (cible) => ({ compte: cible })],
  ['compte.modifier', 'users', (cible) => ({ compte: cible, role: 'observateur' })],
  ['compte.redonner_acces', 'users', (cible) => ({ compte: cible, present: false })],
  ['autorisations.cocher', 'users', (cible) => ({ compte: cible, autorisations: [] })],
  ['compte.nommer_responsable', 'users', (cible) => ({ compte: cible })],
  ['compte.annuler_nomination', 'users', (cible) => ({ compte: cible })],
  ['compte.garder_nomination', 'users', (cible) => ({ compte: cible })],
  ['administrateur.portee', 'users', (cible) => ({ compte: cible, tous: true })],
  ['etablissement.modifier', 'etablissements', (cible) => ({ etablissement: cible, email: 'contact@exemple.fr' })],
  ['etablissement.activites', 'etablissements', (cible) => ({ etablissement: cible, activites: { revente_articles: true } })],
  ['etablissement.fermer', 'etablissements', (cible, type) => ({ etablissement: cible, motif: 'temporaire', mot_de_passe: motDePasseDe(type) })],
  ['etablissement.rouvrir', 'etablissements', (cible, type) => ({ etablissement: cible, mot_de_passe: motDePasseDe(type) })],
  ['etablissement.proprietaire_vend', 'etablissements', (cible, type) => ({ etablissement: cible, coche: true, mot_de_passe: motDePasseDe(type) })],
  ['compte.creer', 'etablissements', (cible) => ({ role: 'vendeur', etablissement: cible, nom: 'Nina Nouvelle' }), { jeton: uuidFictif(100) }],
  ['administrateur.creer', 'etablissements', (cible) => ({ nom: 'Ada Admin', tous: false, etablissements: [cible] }), { jeton: uuidFictif(101) }],
  ['notification.lue', 'notifications', (cible) => ({ notification: cible })],
]);

/**
 * Les cibles hors de la portée d'une session, pour une table : l'uuid de chaque ligne qu'elle ne lit pas, et l'id
 * interne de chaque ligne (qui ne désigne jamais rien, visible ou non) ; [valeur, nom].
 */
function ciblesCachees(type, table) {
  const visibles = new Set(ATTENDUS.sessions[type][table]);
  const designation = table === 'notifications' ? 'id' : 'uuid';
  const cachees = lignesDuMonde(table).filter((ligne) => !visibles.has(nomDeLaLigne(table, ligne)))
    .map((ligne) => [ligne[designation], nomDeLaLigne(table, ligne)]);
  const ids = table === 'notifications' ? [] : lignesDuMonde(table).map((ligne) => [ligne.id, `id interne de ${nomDeLaLigne(table, ligne)}`]);
  return [...cachees, ...ids];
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
        const absente = await sonder(geste, donnees(UUID_ABSENT, type), options);
        assert.equal(absente.ok, false);
        for (const [cible, nom] of ciblesCachees(type, table)) {
          assert.deepEqual(await sonder(geste, donnees(cible, type), options), absente, `${geste} sur ${nom}`);
        }
      });
    }

    await t.test('espace.ouvrir', async () => {
      const compte = SESSIONS[type] === null ? null : SESSIONS[type][0];
      const ouvrables = new Set(compte === null ? [] : OUVRABLES[compte]);
      const absente = await sonder('espace.ouvrir', { espace: 'etablissement', etablissement: UUID_ABSENT });
      for (const ligne of lignesDuMonde('etablissements').filter((candidate) => !ouvrables.has(nomDe(candidate.id)))) {
        assert.deepEqual(await sonder('espace.ouvrir', { espace: 'etablissement', etablissement: ligne.uuid }), absente, nomDe(ligne.id));
      }
      for (const ligne of lignesDuMonde('etablissements')) {
        assert.deepEqual(await sonder('espace.ouvrir', { espace: 'etablissement', etablissement: ligne.id }), absente, `id interne de ${nomDe(ligne.id)}`);
      }
    });
    assert.deepEqual(plateau.consignes, []);
  });
});

test('sonde du rejeu : un jeton déjà traité, rejoué par une session qui ne voit plus la cible, reçoit la réponse d\'une cible absente', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('autorisations.cocher', {
    compte: plateau.uuids.adminTousA, autorisations: ['client.view', 'produit.view'],
    autorisations_societe: ['societe.etablissements.gerer', 'societe.responsables.nommer'],
  })).ok, true);
  plateau.connecter('AT@societe');
  const jeton = uuidFictif(110);
  const donnees = (etablissement) => ({ role: 'responsable', etablissement, nom: 'Rita Resp' });
  assert.equal((await plateau.appeler('compte.creer', donnees(plateau.uuids.A2), { jeton })).ok, true);
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('administrateur.portee', { compte: plateau.uuids.adminTousA, tous: false, etablissements: [plateau.uuids.A1] })).ok, true);
  plateau.connecter('AT@societe');
  assert.equal(plateau.page.Lire.parUuid('etablissements', plateau.uuids.A2), null);
  const photo = plateau.photo();
  const appels = plateau.appels().length;
  const absente = await plateau.appeler('compte.creer', donnees(UUID_ABSENT), { jeton: uuidFictif(111) });
  const rejeu = await plateau.appeler('compte.creer', donnees(plateau.uuids.A2), { jeton });
  assert.equal(absente.ok, false);
  assert.deepEqual(rejeu, absente);
  assert.equal(plateau.photo(), photo);
  assert.deepEqual(plateau.appels().slice(appels), [{ geste: 'compte.creer', origine: 'geste' }, { geste: 'compte.creer', origine: 'geste' }]);
  assert.deepEqual(plateau.consignes, []);
});

test('une autorisation de société ne vaut que dans les établissements de la portée de l\'administrateur', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const cocher = await plateau.appeler('autorisations.cocher', {
    compte: plateau.uuids.adminSelA, etablissement: plateau.uuids.A1, autorisations: ['livre_police.inscrire'],
    autorisations_societe: ['societe.acces.redonner', 'societe.responsables.nommer'],
  });
  assert.equal(cocher.ok, true, JSON.stringify(cocher));
  const { page, ids, uuids } = plateau;
  const moteur = page.__base.moteur();
  const adminSelA = moteur.un('users', ids.adminSelA);
  const adminTousA = moteur.un('users', ids.adminTousA);
  const cle = 'societe.responsables.nommer';

  assert.equal(page.__base.droits.peut(moteur, adminSelA, cle, null), true, 'sans établissement visé : la case seule');
  assert.equal(page.__base.droits.peut(moteur, adminSelA, cle, ids.A1), true, 'A1 est dans sa sélection');
  for (const [nom, etablissementId] of [['A2', ids.A2], ['B1', ids.B1], ['C1', ids.C1], ['absent', ABSENT]]) {
    assert.equal(page.__base.droits.peut(moteur, adminSelA, cle, etablissementId), false, `${nom} est hors de sa sélection`);
  }
  assert.equal(page.__base.droits.peut(moteur, adminSelA, 'societe.etablissements.gerer', ids.A1), false, 'une case qu\'il n\'a pas');
  assert.equal(page.__base.droits.peut(moteur, adminTousA, cle, ids.A1), false, 'adminTousA n\'a pas la case');

  plateau.connecter('AS@societe');
  assert.equal(page.Autorisations.peut(cle), true);
  assert.equal(page.Autorisations.peut(cle, { etablissement: uuids.A1 }), true);
  assert.equal(page.Autorisations.raison(cle, { etablissement: uuids.A1 }), null);
  const refus = simple(page.Autorisations.raison(cle, { etablissement: UUID_ABSENT }));
  assert.deepEqual(refus, { cle_message: 'refus.autorisation', parametres: { autorisation: page.__base.droits.libelle(moteur, cle) } });
  for (const [nom, cible] of [['A2', uuids.A2], ['B1', uuids.B1], ['C1', uuids.C1], ['id interne de A1', ids.A1], ['id interne de A2', ids.A2]]) {
    assert.equal(page.Autorisations.peut(cle, { etablissement: cible }), false, nom);
    assert.deepEqual(simple(page.Autorisations.raison(cle, { etablissement: cible })), refus, `${nom} : le refus d'un établissement absent`);
  }
  assert.deepEqual(plateau.consignes, []);
});

test('l\'administrateur de deux établissements a sa case de société dans les deux, et nulle part ailleurs', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const cocher = await plateau.appeler('autorisations.cocher', {
    compte: plateau.uuids.adminDeuxA, etablissement: plateau.uuids.A1, autorisations: ['client.view'],
    autorisations_societe: ['societe.responsables.nommer'],
  });
  assert.equal(cocher.ok, true, JSON.stringify(cocher));
  const { page, ids } = plateau;
  const moteur = page.__base.moteur();
  const adminDeuxA = moteur.un('users', ids.adminDeuxA);
  assert.equal(page.__base.droits.peut(moteur, adminDeuxA, 'societe.responsables.nommer', ids.A1), true);
  assert.equal(page.__base.droits.peut(moteur, adminDeuxA, 'societe.responsables.nommer', ids.A2), true);
  assert.equal(page.__base.droits.peut(moteur, adminDeuxA, 'societe.responsables.nommer', ids.B1), false);
  assert.deepEqual(plateau.consignes, []);
});
