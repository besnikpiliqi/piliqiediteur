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

   4. Une référence dans une valeur json se déclare dans cahier/2 (« Références json ») et se lit comme une colonne :
      l'uuid quand la session voit la ligne, vide sinon ; une liste ne garde que les uuid visibles ; aucune autre clé
      d'une valeur json, écrite par un geste ou par les données fictives, ne porte un uuid. Une déclaration qui vise une
      table absente ou sans uuid arrête la génération du schéma. Une colonne « vue de la société »
      (est_etablissement_principal) se lit vide pour tout compte qui ne voit pas toute la société ; une colonne « vue
      de l'équipe » (mot_de_passe_est_l_identifiant) vide pour tout compte autre que le compte lui-même, le
      propriétaire et le responsable d'un vendeur ou d'un observateur de son établissement.
   5. Toute clé d'une table d'un établissement, d'une société, d'un cabinet ou d'un lien vers une table d'une société
      porte la société de la ligne, et toute clé vers une table d'un établissement son établissement (CLAUDE.md,
      point 2) : sinon la génération du schéma s'arrête. Seule passe la clé simple vers users que cahier/2 déclare
      (« ; clé simple : raison ; gardée par `déclencheur` »), avec sa raison et un déclencheur nommé de sa table ; les
      clés de SCHEMA ainsi déclarées sont exactement les quatorze attendues, et le contrôle de nuit des clés simples de
      cahier/2 (app:verifier-isolation) excepte exactement celles-là. L'épreuve de chaque clé en service, ligne d'une
      autre société contre la base, est dans cles-de-la-societe.test.js.

   6. Le contrôle de nuit de chaque table est dans la section « ## Contrôle de la nuit » du fichier de sa table : toute
      table d'une société, d'un établissement, d'un lien ou du cabinet l'a, son bloc SQL a au moins une requête, elle
      n'entre pas dans la version du schéma, et plus aucune section « ### `table` » ne reste dans le fichier commun.

   Les positions du lien d'un cabinet avec ses clients (module 13) n'existent pas encore : leurs cas arrivent avec leur
   module. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { ouvrirUnePage, leMonde, SESSIONS, motDePasse, simple } = require('./plateau.js');
const { TABLES_DU_MODULE_1, chargerLaPage, FICHIER_DU_CONTROLE, PROGRAMME_DU_DOSSIER } = require('./charger.js');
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
 * Les comptes qui voient toute leur société (cahier/2, « Vue de la société ») : le propriétaire et l'administrateur de
 * tous les établissements ; ni l'administrateur d'une sélection, ni un compte de membre, ni l'expert-comptable, ni un
 * membre du cabinet.
 */
const VOIENT_TOUTE_LA_SOCIETE = Object.freeze(['pA', 'adminTousA', 'pB', 'pC']);

/** Les propriétaires du monde. */
const PROPRIETAIRES = Object.freeze(['pA', 'pB', 'pC']);

/**
 * Qui lit une colonne « vue de l'équipe » d'un compte (cahier/2 ; comptes-et-equipe.md, « Premier mot de passe ») :
 * le compte lui-même (son profil), le propriétaire, et, dans le panneau d'un établissement, le responsable de cet
 * établissement pour un compte qui y est vendeur ou observateur ; personne d'autre. Rend le prédicat d'un compte lu.
 */
function lecteurDeLEquipe(type) {
  if (SESSIONS[type] === null) {
    return () => false;
  }
  const [nom, espace, etablissement] = SESSIONS[type];
  const roleIci = (userId) => {
    const affectation = lignesDuMonde('affectations').find((ligne) => ligne.user_id === userId && etablissement !== null && ligne.etablissement_id === IDS[etablissement]);
    return affectation === undefined ? null : affectation.role;
  };
  return (compte) => compte.id === IDS[nom] || PROPRIETAIRES.includes(nom)
    || (espace === 'etablissement' && roleIci(IDS[nom]) === 'responsable' && ['vendeur', 'observateur'].includes(roleIci(compte.id)));
}

/**
 * Une valeur json projetée le long des références que son rôle déclare (cahier/2, « Références json ») : l'uuid quand
 * la session voit la ligne visée, vide sinon ; une liste ne garde que les uuid visibles ; une autre valeur à la place
 * d'une liste reste.
 */
function jsonAttendu(SCHEMA, interne, valeur, references) {
  const visibles = (visee) => new Set(interne.ici(visee).map((ligne) => ligne[designationDe(SCHEMA, visee)]));
  const suivre = (objet, chemin, reference) => {
    if (objet === null || typeof objet !== 'object' || Array.isArray(objet) || !Object.prototype.hasOwnProperty.call(objet, chemin[0])) {
      return objet;
    }
    if (chemin.length > 1) {
      return { ...objet, [chemin[0]]: suivre(objet[chemin[0]], chemin.slice(1), reference) };
    }
    const cite = objet[chemin[0]];
    if (reference.liste) {
      return { ...objet, [chemin[0]]: Array.isArray(cite) ? cite.filter((uuid) => visibles(reference.table).has(uuid)) : cite };
    }
    return { ...objet, [chemin[0]]: typeof cite === 'string' && visibles(reference.table).has(cite) ? cite : null };
  };
  return references.reduce((json, reference) => suivre(json, reference.chemin.split('.'), reference), valeur);
}

/**
 * La projection qu'un écran doit lire d'une ligne visible, recalculée depuis le schéma (plan, 1.6) : chaque colonne
 * recopiée, sauf une colonne secrète (omise), l'id (rendu sous « uuid » quand il est un uuid, omis sinon), une
 * référence vers une table qui a un uuid (rendue sous son nom sans _id, avec l'uuid de la ligne visée quand la session
 * la voit, vide sinon), une référence polymorphe (de même, par la table de son nom) ; toute autre colonne *_id omise ;
 * une colonne « vue de la société » vide pour qui ne voit pas toute la société ; une colonne « vue de l'équipe » vide
 * pour qui ne lit pas l'équipe de ce compte (voitLEquipe) ; une valeur json projetée le long de ses références déclarées.
 */
function projectionAttendue(SCHEMA, interne, table, ligne, voitTouteLaSociete, voitLEquipe) {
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
    if (def.vue_de_la_societe === true) {
      attendue[colonne] = voitTouteLaSociete ? ligne[colonne] : null;
      return;
    }
    if (def.vue_de_l_equipe === true) {
      attendue[colonne] = voitLEquipe(ligne) ? ligne[colonne] : null;
      return;
    }
    attendue[colonne] = Array.isArray(def.references) ? jsonAttendu(SCHEMA, interne, ligne[colonne], def.references) : ligne[colonne];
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
    const voitTout = SESSIONS[type] !== null && VOIENT_TOUTE_LA_SOCIETE.includes(SESSIONS[type][0]);
    const voitLEquipe = lecteurDeLEquipe(type);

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
        const attendues = simple(interne.ici(table)).map((ligne) => projectionAttendue(SCHEMA, interne, table, ligne, voitTout, voitLEquipe));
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
              assert.deepEqual(simple(publique), projectionAttendue(SCHEMA, interne, table, simple(lue), voitTout, voitLEquipe), `${table} par uuid`);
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
  ['compte.afficher_identifiant', 'users', (cible) => ({ compte: cible })],
  ['autorisations.cocher', 'users', (cible) => ({ compte: cible, autorisations: [] })],
  ['compte.nommer_responsable', 'users', (cible) => ({ compte: cible })],
  ['compte.annuler_nomination', 'users', (cible) => ({ compte: cible })],
  ['compte.garder_nomination', 'users', (cible) => ({ compte: cible })],
  ['administrateur.portee', 'users', (cible) => ({ compte: cible, tous: true })],
  ['transmission.verifier', 'users', (cible, type) => ({ compte: cible, mot_de_passe: motDePasseDe(type) })],
  ['etablissement.modifier', 'etablissements', (cible) => ({ etablissement: cible, email: 'contact@exemple.fr' })],
  ['etablissement.activites', 'etablissements', (cible) => ({ etablissement: cible, activites: { revente_articles: true } })],
  ['etablissement.fermer', 'etablissements', (cible, type) => ({ etablissement: cible, motif: 'temporaire', mot_de_passe: motDePasseDe(type) })],
  ['etablissement.rouvrir', 'etablissements', (cible, type) => ({ etablissement: cible, mot_de_passe: motDePasseDe(type) })],
  ['etablissement.proprietaire_vend', 'etablissements', (cible, type) => ({ etablissement: cible, coche: true, mot_de_passe: motDePasseDe(type) })],
  ['cession.verifier', 'etablissements', (cible, type) => ({ etablissement: cible, nom: 'Établissement A2', mot_de_passe: motDePasseDe(type) })],
  ['changement_de_siret.verifier', 'etablissements', (cible, type) => ({ etablissement: cible, mot_de_passe: motDePasseDe(type) })],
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

/* ---------- Références dans les valeurs json (cahier/2, « Références json ») ---------- */

const FORME_D_UN_UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/u;

test('une référence d\'une valeur json se lit comme une colonne : avant_la_nomination.nomme_par, l\'uuid pour qui voit le compte, vide sinon', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('autorisations.cocher', {
    compte: plateau.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: ['societe.responsables.nommer'],
  })).ok, true);
  plateau.connecter('AT@societe');
  assert.equal((await plateau.appeler('compte.nommer_responsable', { compte: plateau.uuids.vendA1 })).ok, true);
  const [enregistree] = simple(plateau.moteur().lire('affectations', (ligne) => ligne.user_id === plateau.ids.vendA1 && ligne.role === 'responsable'));
  const cite = enregistree.avant_la_nomination.nomme_par;
  assert.match(cite, FORME_D_UN_UUID, 'la base garde l\'uuid du compte qui avait nommé le vendeur');
  const lus = new Map();
  for (const type of ['P@societe', 'P@A1', 'AT@societe', 'AT@A1', 'AS@societe', 'AS@A1', 'R@A1', 'V@A1']) {
    plateau.connecter(type);
    const lue = simple(plateau.page.Lire.parUuid('affectations', enregistree.uuid));
    assert.notEqual(lue, null, `${type} lit l'affectation nommée`);
    const voit = plateau.page.Lire.parUuid('users', cite) !== null;
    assert.deepEqual(lue.avant_la_nomination, { ...enregistree.avant_la_nomination, nomme_par: voit ? cite : null }, type);
    lus.set(type, lue.avant_la_nomination.nomme_par);
  }
  assert.equal(lus.get('P@societe'), cite, 'le propriétaire voit le compte qui avait nommé');
  assert.equal(lus.get('R@A1'), null, 'le responsable ne lit pas l\'uuid d\'un compte qu\'il ne voit pas');
  assert.deepEqual(plateau.consignes, []);
});

test('une liste d\'uuid d\'une valeur json ne garde que les lignes visibles, sans dire combien manquent ; « tous » reste', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  plateau.moteur().transaction((tx) => {
    plateau.page.__base.outils.auditer(tx, {
      societeId: plateau.ids.A, categorie: 'acces', action: 'essai_references', auteur: tx.un('users', plateau.ids.pA),
      anciennes: { portee: 'tous', etablissement: plateau.uuids.B1 },
      nouvelles: { portee: [plateau.uuids.A1, plateau.uuids.B1, plateau.uuids.A2], etablissement: plateau.uuids.A2 },
    });
  });
  const [lue] = simple(plateau.page.Lire.ici('journal_audit')).filter((ligne) => ligne.action === 'essai_references');
  assert.deepEqual(lue.anciennes_valeurs, { portee: 'tous', etablissement: null }, 'l\'établissement d\'une autre société est vide');
  assert.deepEqual(lue.nouvelles_valeurs, { portee: [plateau.uuids.A1, plateau.uuids.A2], etablissement: plateau.uuids.A2 }, 'la liste ne garde que les établissements visibles');
  const [enregistree] = simple(plateau.moteur().lire('journal_audit', (ligne) => ligne.action === 'essai_references'));
  assert.deepEqual(enregistree.nouvelles_valeurs.portee, [plateau.uuids.A1, plateau.uuids.B1, plateau.uuids.A2], 'la base garde la valeur entière');
});

/** Les chemins des uuid d'une valeur json : « a.b » pour une clé, « a.b[] » pour un élément d'une liste. */
function cheminsDesUuid(valeur, chemin = '') {
  if (typeof valeur === 'string') {
    return FORME_D_UN_UUID.test(valeur) ? [chemin] : [];
  }
  if (Array.isArray(valeur)) {
    return valeur.flatMap((element) => cheminsDesUuid(element, `${chemin}[]`));
  }
  if (valeur !== null && typeof valeur === 'object') {
    return Object.entries(valeur).flatMap(([cle, sous]) => cheminsDesUuid(sous, chemin === '' ? cle : `${chemin}.${cle}`));
  }
  return [];
}

/** Les uuid de chaque valeur json des lignes données qui ne sont pas sous une clé que cahier/2 déclare. */
function uuidsNonDeclares(SCHEMA, lignesParTable) {
  const ecarts = [];
  Object.entries(lignesParTable).forEach(([table, lignes]) => {
    Object.entries(SCHEMA.tables[table].colonnes).filter(([, def]) => def.type === 'json' || def.type === 'jsonb').forEach(([colonne, def]) => {
      const declares = new Set((def.references || []).map((reference) => (reference.liste ? `${reference.chemin}[]` : reference.chemin)));
      lignes.forEach((ligne) => cheminsDesUuid(ligne[colonne]).filter((chemin) => !declares.has(chemin))
        .forEach((chemin) => ecarts.push(`${table}.${colonne} : ${chemin}`)));
    });
  });
  return ecarts;
}

test('cahier/2 : les références json et la vue de la société passent dans le schéma ; une référence vers une table absente ou sans uuid arrête la génération', () => {
  const { SCHEMA } = chargerLaPage();
  assert.deepEqual(simple(SCHEMA.tables.affectations.colonnes.avant_la_nomination.references), [{ chemin: 'nomme_par', liste: false, table: 'users' }]);
  ['anciennes_valeurs', 'nouvelles_valeurs'].forEach((colonne) => assert.deepEqual(simple(SCHEMA.tables.journal_audit.colonnes[colonne].references), [
    { chemin: 'etablissement', liste: false, table: 'etablissements' }, { chemin: 'portee', liste: true, table: 'etablissements' },
  ]));
  assert.equal(SCHEMA.tables.notifications.colonnes.data.references, undefined);
  assert.equal(SCHEMA.tables.etablissements.colonnes.est_etablissement_principal.vue_de_la_societe, true);
  const declaration = 'références json : `nomme_par` → `users`';
  const programme = [
    ...PROGRAMME_DU_DOSSIER,
    `declaration = ${JSON.stringify(declaration)}`,
    'def essai(table):',
    '    try:',
    '        generer_schema.lire(modifie(declaration, declaration.replace("`users`", "`" + table + "`")))',
    '        return None',
    '    except generer_schema.ErreurDeLecture as erreur:',
    '        return str(erreur)',
    'print(json.dumps({"absente": essai("table_absente"), "sans_uuid": essai("identifiants")}, ensure_ascii=False))',
  ].join('\n');
  const env = { ...process.env, PYTHONDONTWRITEBYTECODE: '1', PATH: path.dirname(process.execPath) + path.delimiter + (process.env.PATH || '') };
  const erreurs = JSON.parse(execFileSync('python3', ['-B', '-c', programme], { encoding: 'utf8', env, maxBuffer: 64 * 1024 * 1024 }));
  assert.match(erreurs.absente, /affectations\.avant_la_nomination : la référence json « nomme_par » vise une table qui n'est pas générée : table_absente/u);
  assert.match(erreurs.sans_uuid, /affectations\.avant_la_nomination : la référence json « nomme_par » vise identifiants, qui n'a pas d'uuid/u);
});

test('cahier/2 : la vue de l\'équipe passe dans le schéma, seulement dans users et jamais sur une colonne qui désigne une ligne', () => {
  const { SCHEMA } = chargerLaPage();
  const marquees = Object.entries(SCHEMA.tables).flatMap(([table, definition]) => Object.entries(definition.colonnes)
    .filter(([, colonne]) => colonne.vue_de_l_equipe === true).map(([colonne]) => `${table}.${colonne}`));
  assert.deepEqual(marquees, ['users.mot_de_passe_est_l_identifiant']);
  const ligne = '| `mot_de_passe_est_l_identifiant` | boolean | non | false | vue de l\'équipe : ';
  const programme = [
    ...PROGRAMME_DU_DOSSIER,
    `ligne = ${JSON.stringify(ligne)}`,
    'modifie(ligne, ligne)',
    'def essai(remplace, par):',
    '    try:',
    '        generer_schema.lire(modifie(remplace, par))',
    '        return None',
    '    except generer_schema.ErreurDeLecture as erreur:',
    '        return str(erreur)',
    'print(json.dumps({',
    '    "autre_table": essai("| `est_etablissement_principal` | boolean | non | false | vue de la société", "| `est_etablissement_principal` | boolean | non | false | vue de l\'équipe"),',
    '    "designation": essai("| `societe_id` | bigint | non | — |  |\\n| `role_societe`", "| `societe_id` | bigint | non | — | vue de l\'équipe : essai |\\n| `role_societe`"),',
    '}, ensure_ascii=False))',
  ].join('\n');
  const env = { ...process.env, PYTHONDONTWRITEBYTECODE: '1', PATH: path.dirname(process.execPath) + path.delimiter + (process.env.PATH || '') };
  const erreurs = JSON.parse(execFileSync('python3', ['-B', '-c', programme], { encoding: 'utf8', env, maxBuffer: 64 * 1024 * 1024 }));
  assert.match(erreurs.autre_table, /« vue de l'équipe » n'est connue que dans users, pas dans etablissements/u);
  assert.match(erreurs.designation, /la colonne « societe_id » désigne une ligne : elle n'est pas « vue de l'équipe »/u);
});

const CLES_SIMPLES_DECLAREES = Object.freeze([
  'charges.charges_renvoyee_par_foreign → charges_comptes_de_la_societe_ou_de_son_cabinet',
  'charges.charges_validee_par_compte_foreign → charges_comptes_de_la_societe_ou_de_son_cabinet',
  'declarations_fiscales.declarations_fiscales_accord_par_foreign → declarations_fiscales_accord_du_proprietaire',
  'fils_messages.fils_messages_ouvert_par_foreign → fils_messages_ouvert_par_le_cabinet_ou_le_client_lie',
  'journal_audit.journal_audit_auteur_id_foreign → journal_audit_auteur_de_la_societe_ou_de_son_cabinet',
  'lettres_mission.lettres_mission_signee_client_par_foreign → lettres_mission_signataire_du_client_lie',
  'liens_cabinet.liens_cabinet_demande_par_foreign → liens_cabinet_comptes_des_deux_societes',
  'liens_cabinet.liens_cabinet_repondu_par_foreign → liens_cabinet_comptes_des_deux_societes',
  'liens_cabinet.liens_cabinet_termine_par_foreign → liens_cabinet_comptes_des_deux_societes',
  'messages.messages_auteur_id_foreign → messages_auteur_du_cabinet_ou_du_client_lie',
  'questions_dossier.questions_dossier_repondue_par_foreign → questions_dossier_reponse_du_client_lie',
  'remboursements_credit_tva.remboursements_credit_tva_saisi_par_foreign → remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet',
  'signatures_electroniques.signatures_electroniques_signataire_id_foreign → signatures_electroniques_signataire_du_cabinet_ou_du_client_lie',
  'telechargements_documents.telechargements_documents_demande_par_foreign → telechargements_documents_demandeur_de_la_societe_ou_de_son_cabinet',
]);

test('cahier/2 : les clés simples vers users déclarées, chacune gardée par son déclencheur, sont exactement les quatorze attendues', () => {
  const { SCHEMA } = chargerLaPage();
  const declarees = Object.entries(SCHEMA.tables).flatMap(([table, definition]) => definition.cles
    .filter((cle) => cle.exception !== undefined)
    .map((cle) => `${table}.${cle.nom} → ${cle.exception.declencheur}`));
  assert.deepEqual(declarees.sort(), [...CLES_SIMPLES_DECLAREES]);
  Object.entries(SCHEMA.tables).forEach(([table, definition]) => definition.cles.filter((cle) => cle.exception !== undefined).forEach((cle) => {
    assert.deepEqual([cle.colonnes.length, cle.table, [...cle.vers]], [1, 'users', ['id']], cle.nom);
    assert.ok(definition.declencheurs.includes(cle.exception.declencheur), `${table} : ${cle.exception.declencheur}`);
    assert.ok(cle.exception.raison.length > 0, cle.nom);
  }));
});

test('cahier/2 : le contrôle de nuit des clés simples (app:verifier-isolation) excepte exactement les quatorze clés simples déclarées', () => {
  const debut = 'select c.conrelid::regclass, c.conname from pg_constraint c join pg_attribute a on a.attrelid = c.conrelid and a.attnum = c.conkey[1] where c.contype = \'f\' and array_length(c.conkey, 1) = 1 and a.attname not in (\'societe_id\', \'cabinet_id\', \'client_societe_id\')';
  const controles = fs.readFileSync(FICHIER_DU_CONTROLE, 'utf8').split('\n').filter((ligne) => ligne.startsWith(debut));
  assert.equal(controles.length, 1, 'un seul contrôle de nuit des clés simples');
  const excepte = /and c\.conname not in \(([^)]*)\);$/u.exec(controles[0]);
  assert.ok(excepte !== null, 'le contrôle finit par la liste des clés simples déclarées');
  const noms = excepte[1].split(', ').map((nom) => /^'([a-z0-9_]+)'$/u.exec(nom)[1]);
  assert.deepEqual([...noms].sort(), CLES_SIMPLES_DECLAREES.map((entree) => entree.split(' → ')[0].split('.')[1]).sort());
});

test('cahier/2 : une clé vers une table d\'une société sans sa société, vers une table d\'un établissement sans son établissement, ou une clé simple mal déclarée arrête la génération', () => {
  const gardee = ' ; clé simple : un compte du cabinet lié écrit au journal du client ; gardée par `journal_audit_auteur_de_la_societe_ou_de_son_cabinet`';
  const programme = [
    ...PROGRAMME_DU_DOSSIER,
    'def generer_schema_lire_partout(remplace, par):',
    '    try:',
    '        generer_schema.lire(modifie(remplace, par))',
    '        return None',
    '    except generer_schema.ErreurDeLecture as erreur:',
    '        return str(erreur)',
    'def essai(table, remplace, par):',
    '    try:',
    '        generer_schema.lire(modifie(remplace, par, table + ".md"))',
    '        return None',
    '    except generer_schema.ErreurDeLecture as erreur:',
    '        return str(erreur)',
    `gardee = ${JSON.stringify(gardee)}`,
    'print(json.dumps({',
    '    "telle_quelle": essai("journal_audit", gardee, gardee),',
    '    "users_simple": essai("periodes_activite", "(societe_id, ouverte_par) → users (societe_id, id)", "ouverte_par → users (id)"),',
    '    "etablissements_simple": essai("identifiants", "(societe_id, etablissement_id) → etablissements (societe_id, id)", "etablissement_id → etablissements (id)"),',
    '    "ancre_avec_societe_id": essai("periodes_activite", "(societe_id, etablissement_id) → etablissements (societe_id, id)", "etablissement_id → etablissements (id)"),',
    '    "lien_simple": essai("suivis_pieces_cabinet", "(societe_id, lien_id) → liens_cabinet (societe_id, id)\\n  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)", "lien_id → liens_cabinet (id)"),',
    '    "etablissement_sans_etablissement_id": essai("suivis_pieces_cabinet", "(etablissement_id, facture_id) → factures (etablissement_id, id)", "facture_id → factures (id)"),',
    '    "etablissement_croise": essai("suivis_pieces_cabinet", "(etablissement_id, facture_id) → factures (etablissement_id, id)", "(etablissement_id, facture_id) → factures (id, etablissement_id)"),',
    '    "sans_declencheur": essai("journal_audit", gardee, " ; clé simple : un compte du cabinet lié écrit au journal du client"),',
    '    "sans_raison": essai("journal_audit", gardee, " ; clé simple :  ; gardée par `journal_audit_auteur_de_la_societe_ou_de_son_cabinet`"),',
    '    "declencheur_absent": essai("journal_audit", gardee, gardee.replace("journal_audit_auteur_de_la_societe_ou_de_son_cabinet", "journal_audit_auteur_absent")),',
    '    "declencheur_d_une_famille": essai("journal_audit", gardee, gardee.replace("journal_audit_auteur_de_la_societe_ou_de_son_cabinet", "journal_audit_effacement_apres_expiration_update")),',
    '    "sur_une_cle_composee": essai("periodes_activite", "(societe_id, ouverte_par) → users (societe_id, id)", "(societe_id, ouverte_par) → users (societe_id, id) ; clé simple : essai ; gardée par `periodes_activite_sans_suppression_delete`"),',
    '    "vers_une_autre_table": essai("identifiants", "(societe_id, etablissement_id) → etablissements (societe_id, id)", "etablissement_id → etablissements (id) ; clé simple : essai ; gardée par `identifiants_sans_suppression_delete`"),',
    '    "sans_objet": essai("notifications", "- Clés étrangères : aucune", "- Clés étrangères :\\n  - notifiable_id → users (id) ; clé simple : essai ; gardée par `notifications_essai`"),',
    '    "entete_nom": essai("identifiants", "- Nom dans le code existant : `identifiants`", "- Nom dans le code existant : `autre`"),',
    '    "entete_migration": essai("identifiants", "- Migration existante : `database/migrations/2026_10_02_100002_create_identifiants_table.php`", "- Migration existante : aucune (nouvelle table)"),',
    '    "entete_etat": essai("identifiants", "- État : existe\\n- Ce qui change", "- État : nouvelle\\n- Ce qui change"),',
    '    "index_etat": generer_schema_lire_partout("| [`identifiants`](identifiants.md) | `identifiants` | 1 | Société | existe | — | — |", "| [`identifiants`](identifiants.md) | `identifiants` | 1 | Société | nouvelle | — | — |"),',
    '}, ensure_ascii=False))',
  ].join('\n');
  const env = { ...process.env, PYTHONDONTWRITEBYTECODE: '1', PATH: path.dirname(process.execPath) + path.delimiter + (process.env.PATH || '') };
  const erreurs = JSON.parse(execFileSync('python3', ['-B', '-c', programme], { encoding: 'utf8', env, maxBuffer: 64 * 1024 * 1024 }));
  const sansSaSociete = (nom, cible) => new RegExp(`${nom} vise ${cible}, une table d'une société, sans la société de la ligne : clé composée \\(societe_id, …\\)`, 'u');
  assert.equal(erreurs.telle_quelle, null);
  assert.match(erreurs.users_simple, sansSaSociete('periodes_activite_ouverte_par_foreign', 'users'));
  assert.match(erreurs.etablissements_simple, sansSaSociete('identifiants_etablissement_id_foreign', 'etablissements'));
  assert.match(erreurs.ancre_avec_societe_id, sansSaSociete('periodes_activite_etablissement_id_foreign', 'etablissements'));
  assert.match(erreurs.lien_simple, sansSaSociete('suivis_pieces_cabinet_lien_id_foreign', 'liens_cabinet'));
  assert.match(erreurs.etablissement_sans_etablissement_id, /suivis_pieces_cabinet_facture_id_foreign vise une table d'un établissement sans etablissement_id \(clé composée\)/u);
  assert.match(erreurs.etablissement_croise, /suivis_pieces_cabinet_etablissement_id_facture_id_foreign vise une table d'un établissement sans etablissement_id \(clé composée\)/u);
  assert.match(erreurs.sans_declencheur, /une clé simple déclarée donne sa raison et le déclencheur qui refuse tout compte d'une autre société/u);
  assert.match(erreurs.sans_raison, /une clé simple déclarée donne sa raison et le déclencheur qui refuse tout compte d'une autre société/u);
  assert.match(erreurs.declencheur_absent, /journal_audit_auteur_id_foreign est gardée par « journal_audit_auteur_absent », qui n'est pas un déclencheur nommé de journal_audit/u);
  assert.match(erreurs.declencheur_d_une_famille, /journal_audit_auteur_id_foreign est gardée par « journal_audit_effacement_apres_expiration_update », qui n'est pas un déclencheur nommé de journal_audit/u);
  assert.match(erreurs.sur_une_cle_composee, /periodes_activite_societe_id_ouverte_par_foreign : seule une clé simple vers users se déclare « clé simple »/u);
  assert.match(erreurs.vers_une_autre_table, /identifiants_etablissement_id_foreign : seule une clé simple vers users se déclare « clé simple »/u);
  assert.match(erreurs.sans_objet, /notifications_notifiable_id_foreign : « clé simple » déclarée sans objet, la clé n'a pas à porter de société/u);
  assert.match(erreurs.users_simple, /^periodes_activite\.md, ligne 1 : /u, 'un échec cite le fichier de la table et sa ligne');
  assert.match(erreurs.entete_nom, /^identifiants\.md, ligne 5 : « Nom dans le code existant » est « `identifiants` » dans l'index$/u);
  assert.match(erreurs.entete_migration, /^identifiants\.md, ligne 6 : la migration existante est le chemin d'un fichier de `database\/migrations\/`$/u);
  assert.match(erreurs.entete_etat, /^identifiants\.md, ligne 7 : « État » est « existe » dans l'index$/u);
  assert.match(erreurs.index_etat, /^partie-01-socle\.md, ligne \d+ : identifiants : la partie, le niveau et l'état de ce tableau sont ceux de l'index/u);
});

test('cahier/2 : le contrôle de nuit de chaque table est dans le fichier de sa table ; une section de table restée dans le fichier commun, un bloc sans requête, ou une table contrôlée sans sa section arrête la génération', () => {
  const programme = [
    ...PROGRAMME_DU_DOSSIER,
    'COMMUN = "0-controle-verifier-isolation.md"',
    'SECTION = "\\n## Contrôle de la nuit\\n"',
    'def retouche(fichier, transforme):',
    '    copie = dict(fichiers)',
    '    copie[fichier] = transforme(fichiers[fichier])',
    '    return copie',
    'def essai(fichier, transforme):',
    '    try:',
    '        generer_schema.lire(retouche(fichier, transforme))',
    '        return None',
    '    except generer_schema.ErreurDeLecture as erreur:',
    '        return str(erreur)',
    'def sans_section(t):',
    '    assert SECTION in t',
    '    return t[:t.index(SECTION)]',
    'def sans_requete(t):',
    '    avant, apres = t.split("\\n```sql\\n")',
    '    return avant + "\\n```sql\\n" + "\\n".join(l for l in apres.split("\\n") if not l.startswith("select "))',
    'def sans_phrase(t):',
    '    phrase = "Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.\\n\\n"',
    '    assert phrase in t',
    '    return t.replace(phrase, "")',
    'def requete_changee(t):',
    '    assert t.count("select ") >= 1',
    '    return t.replace("select ", "select  ", 1)',
    'def ancien_regroupement(t):',
    '    avant = "\\n## Tables dérivées et racine"',
    '    assert avant in t',
    '    return t.replace(avant, "\\n### `periodes_activite`\\n\\n```sql\\n-- Clé de sa portée\\nselect 1;\\n```\\n" + avant)',
    'niveaux = {"societe": "regimes_tva_societe", "etablissement": "periodes_activite", "lien": "liens_cabinet", "lien_etablissement": "suivis_pieces_cabinet", "cabinet": "cabinets"}',
    'version = generer_schema.lire(fichiers)["version"]',
    'resultats = {',
    '    "telle_quelle": essai("periodes_activite.md", lambda t: t),',
    '    "ancien_regroupement": essai(COMMUN, ancien_regroupement),',
    '    "titre_commun_absent": essai(COMMUN, lambda t: t.replace("\\n## Contrôles par table\\n", "\\n## Contrôles\\n")),',
    '    "sans_requete": essai("periodes_activite.md", sans_requete),',
    '    "sans_bloc": essai("periodes_activite.md", lambda t: sans_section(t) + SECTION + "\\n" + "Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.\\n"),',
    '    "bloc_non_ferme": essai("periodes_activite.md", lambda t: t.rstrip("\\n").removesuffix("```")),',
    '    "sans_phrase": essai("periodes_activite.md", sans_phrase),',
    '    "section_en_double": essai("periodes_activite.md", lambda t: t + SECTION + "\\nautre\\n"),',
    '    "texte_apres_le_bloc": essai("periodes_activite.md", lambda t: t + "\\n- une note\\n"),',
    '    "section_d_une_derivee": essai("notifications.md", sans_requete),',
    '    "version_inchangee": generer_schema.lire(retouche("periodes_activite.md", requete_changee))["version"] == version,',
    '}',
    'for niveau, table in niveaux.items():',
    '    resultats["sans_section_" + niveau] = essai(table + ".md", sans_section)',
    '    resultats["niveau_" + niveau] = [t.niveau for t in generer_schema.lire(fichiers)["tables"] if t.nom == table][0]',
    'print(json.dumps(resultats, ensure_ascii=False))',
  ].join('\n');
  const env = { ...process.env, PYTHONDONTWRITEBYTECODE: '1', PATH: path.dirname(process.execPath) + path.delimiter + (process.env.PATH || '') };
  const resultats = JSON.parse(execFileSync('python3', ['-B', '-c', programme], { encoding: 'utf8', env, maxBuffer: 64 * 1024 * 1024 }));
  assert.equal(resultats.telle_quelle, null);
  assert.match(resultats.ancien_regroupement, /^0-controle-verifier-isolation\.md, ligne \d+ : « ### `periodes_activite` » sous « ## Contrôles par table » : les contrôles d'une table sont dans « ## Contrôle de la nuit » du fichier de sa table$/u);
  assert.match(resultats.titre_commun_absent, /^0-controle-verifier-isolation\.md, ligne 1 : « ## Contrôles par table » est écrit une fois$/u);
  assert.match(resultats.sans_requete, /^periodes_activite\.md, ligne \d+ : periodes_activite : le bloc SQL de « ## Contrôle de la nuit » n'a aucune requête/u);
  assert.match(resultats.sans_bloc, /^periodes_activite\.md, ligne \d+ : periodes_activite : « ## Contrôle de la nuit » est suivi d'une ligne vide, de la phrase .*, d'une ligne vide, puis du bloc SQL$/u);
  assert.match(resultats.bloc_non_ferme, /^periodes_activite\.md, ligne \d+ : periodes_activite : « ## Contrôle de la nuit » est un bloc SQL/u);
  assert.match(resultats.sans_phrase, /^periodes_activite\.md, ligne \d+ : periodes_activite : « ## Contrôle de la nuit » est suivi d'une ligne vide, de la phrase/u);
  assert.match(resultats.section_en_double, /^periodes_activite\.md, ligne \d+ : « ## Contrôle de la nuit » est écrit une fois dans periodes_activite\.md$/u);
  assert.match(resultats.texte_apres_le_bloc, /^periodes_activite\.md, ligne \d+ : periodes_activite : « ## Contrôle de la nuit » est un bloc SQL/u);
  assert.match(resultats.section_d_une_derivee, /^notifications\.md, ligne \d+ : notifications : le bloc SQL de « ## Contrôle de la nuit » n'a aucune requête/u);
  assert.equal(resultats.version_inchangee, true, 'le texte de la section n\'entre pas dans la version du schéma');
  assert.deepEqual(['societe', 'etablissement', 'lien', 'lien_etablissement', 'cabinet'].map((niveau) => resultats[`niveau_${niveau}`]), ['societe', 'etablissement', 'lien', 'lien_etablissement', 'cabinet']);
  ['societe', 'etablissement', 'lien', 'lien_etablissement', 'cabinet'].forEach((niveau) => assert.match(resultats[`sans_section_${niveau}`],
    /^[a-z_]+\.md, ligne 1 : [a-z_]+, table d'un niveau contrôlé chaque nuit, n'a pas de section « ## Contrôle de la nuit » ; l'écrire à la fin de [a-z_]+\.md$/u, niveau));
});

test('aucune valeur json, écrite par un geste ou par les données fictives, ne porte un uuid sous une clé non déclarée', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const jeton = (n) => uuidFictif(3000 + n);
  const gestes = [
    ['P@societe', 'autorisations.cocher', { compte: plateau.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: ['societe.responsables.nommer'] }],
    ['AT@societe', 'compte.nommer_responsable', { compte: plateau.uuids.vendA1 }],
    ['P@societe', 'compte.modifier', { compte: plateau.uuids.vendA2, role: 'administrateur', tous: false, etablissements: [plateau.uuids.A1] }],
    ['P@societe', 'administrateur.portee', { compte: plateau.uuids.adminSelA, tous: false, etablissements: [plateau.uuids.A1, plateau.uuids.A2] }],
    ['P@societe', 'administrateur.creer', { nom: 'Ada Admin', tous: false, etablissements: [plateau.uuids.A2] }, { jeton: jeton(1) }],
    ['P@societe', 'compte.modifier', { compte: plateau.uuids.adminSelA, role: 'vendeur', etablissement: plateau.uuids.A2 }],
    ['P@societe', 'compte.creer', { role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Victor Vend' }, { jeton: jeton(2) }],
  ];
  for (const [session, geste, donnees, options] of gestes) {
    plateau.connecter(session);
    const reponse = await plateau.appeler(geste, donnees, options || {});
    assert.equal(reponse.ok, true, `${geste} : ${JSON.stringify(reponse.refus)}`);
  }
  const { SCHEMA } = plateau.page;
  const tables = Object.keys(SCHEMA.tables).filter((table) => TABLES_DU_MODULE_1.includes(table));
  const ecrites = Object.fromEntries(tables.map((table) => [table, simple(plateau.moteur().lire(table))]));
  const portees = ecrites.journal_audit.flatMap((ligne) => [ligne.anciennes_valeurs, ligne.nouvelles_valeurs]).filter((valeur) => valeur !== null && Array.isArray(valeur.portee));
  assert.ok(portees.length >= 3, 'les gestes ont écrit des portées au journal');
  assert.deepEqual(uuidsNonDeclares(SCHEMA, ecrites), []);
  const page = chargerLaPage();
  const fictives = Object.fromEntries(JSON.parse(JSON.stringify(page.FICTIF.generer('2027-12-03', '66696374697665732d64752d6d6f64756c652d312d2d2d2d2d2d2d2d2d2d2d01'))));
  assert.ok(fictives.affectations.some((ligne) => ligne.avant_la_nomination !== null), 'les données fictives ont une nomination en attente');
  assert.deepEqual(uuidsNonDeclares(page.SCHEMA, fictives), []);
});
