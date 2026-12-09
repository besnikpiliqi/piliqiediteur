/* Les gestes et les autorisations (plan, 1.17 ; étape 1c).

   1. La matrice : chaque geste du catalogue, pour chaque type de compte de plateau.js, rend ce que
      attendus/gestes.json écrit depuis les règles (permis, ou la clé du refus et le libellé de l'autorisation qui
      manque). Un refus ne change rien aux tables ; chaque texte se lit en entier (aucun :paramètre laissé) ; la console
      reste vide.
   2. Les scénarios : chaque refus d'une action et chaque règle de la base qu'un geste du module 1 peut atteindre, avec
      leurs limites de part et d'autre (longueurs, délais, codes postaux, territoires, mots de passe).
   3. La couverture : chaque clé refus.* du catalogue est atteinte ici, ou dans le fichier de tests que la liste nomme,
      ou est une clé défensive dont le chemin est fermé avant elle (le test le montre).
   Après chaque réponse : aucun id interne, aucune colonne *_id ni secrète, à toute profondeur, ni aucun nombre hors
   d'un décompte (isolation-et-lectures.md, plan 1.6). Après chaque geste permis : la même chose dans tout ce que la
   session lit, et les contrôles de la vérification de l'isolation de cahier/2 (« Compte cité », « Établissement dans
   la société de la ligne », « Référence entre lignes ») rejoués sur le moteur ne rendent aucune ligne. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { ouvrirUnePage, SESSIONS, motDePasse, siretAvecCle, simple, REPERTOIRE } = require('./plateau.js');
const { leCatalogue, lignesDuReferentiel, TABLES_DU_MODULE_1 } = require('./charger.js');
const { SIRENS, SIRETS, uuidFictif, etablissement: ligneDEtablissement } = require('./contexte.js');
const ATTENDUS = require('./attendus/gestes.json');
const { jamais: TABLES_JAMAIS_LUES } = require('./attendus/isolation.json');
const { controlesDuCahier, executer } = require('./controles-du-cahier.js');

const CONTROLES_DU_CAHIER = controlesDuCahier();

const JETON = uuidFictif(100);
/** Les SIRET de A3 et A4, actifs et diffusés au répertoire Sirene simulé du monde (plateau.js, REPERTOIRE). */
const SIRET_A3 = REPERTOIRE.A3;
const SIRET_A4 = REPERTOIRE.A4;
const SIRET_DE_B = siretAvecCle(`${SIRENS.B}0009`);
const UUID_ABSENT = uuidFictif(4095);
/** Les clés sous lesquelles une réponse porte un nombre : une quantité ou un délai, jamais une ligne désignée. */
const NOMBRES_PERMIS = Object.freeze(['autorisations_retirees']);

/** Les clés de refus atteintes par ce fichier (matrice et scénarios). */
const ATTEINTES = new Set();

/** Le libellé attendu d'une autorisation : celui de cahier/2 pour une case, sinon celui du catalogue. */
function libelleAttendu(cle) {
  const ligne = [
    ...lignesDuReferentiel('referentiel_autorisations_etablissement'),
    ...lignesDuReferentiel('referentiel_autorisations_societe'),
  ].find((candidate) => candidate.cle === cle);
  if (ligne !== undefined) {
    return ligne.libelle;
  }
  const texte = leCatalogue()[`autorisation.${cle}`];
  assert.equal(typeof texte, 'string', `libellé absent : autorisation.${cle}`);
  return texte;
}

/** Un texte rendu se lit en entier : aucun paramètre :nom n'y reste. */
function verifierLeTexte(texte) {
  assert.equal(typeof texte, 'string');
  assert.ok(texte.length > 0);
  assert.doesNotMatch(texte, /:[a-z_]+/u, `paramètre laissé dans « ${texte} »`);
}

/** Les lignes d'une table du moteur de la page, en objets simples de ce processus. */
function lire(plateau, table, filtre) {
  return simple(plateau.moteur().lire(table, filtre));
}

/** Une ligne du moteur de la page, en objet simple de ce processus. */
function un(plateau, table, cle) {
  return simple(plateau.moteur().un(table, cle));
}

/** Le compte d'un type de session, et son mot de passe de démonstration. */
function compteDu(type) {
  return SESSIONS[type] === null ? null : SESSIONS[type][0];
}

function motDePasseDu(type) {
  const compte = compteDu(type);
  return compte === null ? 'aucun-compte' : motDePasse(compte);
}

/* ---------- 1. La matrice ---------- */

/**
 * Les données de chaque geste de la matrice, pour une session : { donnees, options, avant } ; avant : les gestes qui
 * préparent le cas, chacun [type de session, geste, données, options].
 */
const DONNEES = Object.freeze({
  'connexion.demonstration': (uuids) => ({ donnees: { compte: uuids.obsA1 } }),
  'espace.ouvrir': (uuids) => ({ donnees: { espace: 'etablissement', etablissement: uuids.A1 } }),
  deconnexion: () => ({ donnees: {} }),
  'compte.creer': (uuids) => ({ donnees: { role: 'vendeur', etablissement: uuids.A1, nom: 'Nina Nouvelle' }, options: { jeton: JETON } }),
  'compte.modifier': (uuids) => ({ donnees: { compte: uuids.vendA1, role: 'observateur' } }),
  'compte.suspendre': (uuids) => ({ donnees: { compte: uuids.obsA1 } }),
  'compte.reactiver': (uuids) => ({ donnees: { compte: uuids.obsA1 }, avant: [['R@A1', 'compte.suspendre', { compte: uuids.obsA1 }]] }),
  'compte.retirer': (uuids) => ({ donnees: { compte: uuids.obsA1 } }),
  'compte.reintegrer': (uuids) => ({ donnees: { compte: uuids.obsA1 }, avant: [['R@A1', 'compte.retirer', { compte: uuids.obsA1 }]] }),
  'compte.redonner_acces': (uuids) => ({ donnees: { compte: uuids.obsA1, present: false } }),
  'compte.afficher_identifiant': (uuids) => ({ donnees: { compte: uuids.vendA1 } }),
  'compte.nommer_responsable': (uuids) => ({ donnees: { compte: uuids.vendA1 } }),
  'compte.annuler_nomination': (uuids) => ({ donnees: { compte: uuids.vendA1 }, avant: nominationParUnAdministrateur(uuids) }),
  'compte.garder_nomination': (uuids) => ({ donnees: { compte: uuids.vendA1 }, avant: nominationParUnAdministrateur(uuids) }),
  'autorisations.cocher': (uuids) => ({ donnees: { compte: uuids.vendA1, autorisations: ['client.view', 'produit.view', 'client.create'] } }),
  'administrateur.creer': () => ({ donnees: { nom: 'Ada Admin', tous: true }, options: { jeton: JETON } }),
  'administrateur.portee': (uuids) => ({ donnees: { compte: uuids.adminSelA, tous: false, etablissements: [uuids.A1, uuids.A2] } }),
  /* L'administrateur visé a renseigné son adresse e-mail, que la transmission exige (correction 7, A5). */
  'transmission.verifier': (uuids, type) => ({ donnees: { compte: uuids.adminTousA, mot_de_passe: motDePasseDu(type) }, avant: [ADRESSE_D_ALAIN_TOUS] }),
  'etablissement.creer': () => ({ donnees: { nom: 'Établissement A3', code: 'A3', siret: SIRET_A3 } }),
  'etablissement.modifier': (uuids) => ({ donnees: { etablissement: uuids.A1, email: 'contact@exemple.fr' } }),
  'etablissement.activites': (uuids) => ({ donnees: { etablissement: uuids.A2, activites: { restauration: true } } }),
  'etablissement.proprietaire_vend': (uuids, type) => ({ donnees: { etablissement: uuids.A1, coche: true, mot_de_passe: motDePasseDu(type) } }),
  'etablissement.fermer': (uuids, type) => ({ donnees: { etablissement: uuids.A2, motif: 'temporaire', mot_de_passe: motDePasseDu(type) } }),
  'etablissement.rouvrir': (uuids, type) => ({
    donnees: { etablissement: uuids.A2, mot_de_passe: motDePasseDu(type) },
    avant: [['P@societe', 'etablissement.fermer', { etablissement: uuids.A2, motif: 'temporaire', mot_de_passe: motDePasse('pA') }]],
  }),
  'cession.verifier': (uuids, type) => ({ donnees: { etablissement: uuids.A2, nom: 'Établissement A2', mot_de_passe: motDePasseDu(type) }, avant: [(plateau) => societeAValidee(plateau)] }),
  'changement_de_siret.verifier': (uuids, type) => ({ donnees: { etablissement: uuids.A2, mot_de_passe: motDePasseDu(type) } }),
  'notification.lue': () => ({ donnees: { notification: uuidFictif(3) } }),
});

/** Un administrateur autorisé à nommer les responsables nomme vendA1 : la nomination attend la décision du propriétaire. */
function nominationParUnAdministrateur(uuids) {
  return [
    ['P@societe', 'autorisations.cocher', {
      compte: uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: ['societe.etablissements.gerer', 'societe.responsables.nommer'],
    }],
    ['AT@societe', 'compte.nommer_responsable', { compte: uuids.vendA1 }],
  ];
}

/** Joue les gestes qui préparent un cas ; chacun doit passer. */
async function preparer(plateau, etapes) {
  for (const etape of etapes || []) {
    if (typeof etape === 'function') {
      await etape(plateau);
    } else {
      const [type, geste, donnees, options] = etape;
      plateau.connecter(type);
      const reponse = await plateau.appeler(geste, donnees, options);
      assert.equal(reponse.ok, true, `préparation ${type} ${geste} : ${JSON.stringify(reponse)}`);
    }
  }
}

/** Les colonnes secrètes du schéma (cahier/2) : aucune réponse ne les nomme. */
function colonnesSecretes(plateau) {
  return new Set(Object.values(plateau.page.SCHEMA.tables).flatMap((table) => Object.entries(table.colonnes)
    .filter(([, colonne]) => colonne.secret === true).map(([nom]) => nom)));
}

/**
 * Aucune réponse ni aucune lecture ne sort un id interne (isolation-et-lectures.md, plan 1.6) : à toute profondeur, ni
 * clé id, ni clé *_id, ni colonne secrète. Dans une réponse d'un geste, un nombre n'apparaît en plus que sous une clé de
 * NOMBRES_PERMIS, jamais comme désignation (une lecture, elle, rend les colonnes numériques de ses lignes).
 */
function verifierSansIdInterne(plateau, valeur, chemin = 'réponse', reponseDUnGeste = true) {
  if (Array.isArray(valeur)) {
    valeur.forEach((element, rang) => verifierSansIdInterne(plateau, element, `${chemin}[${rang}]`, reponseDUnGeste));
    return;
  }
  if (valeur === null || typeof valeur !== 'object') {
    return;
  }
  const secretes = colonnesSecretes(plateau);
  Object.entries(valeur).forEach(([cle, element]) => {
    assert.notEqual(cle, 'id', `${chemin}.${cle} : un id interne`);
    assert.ok(!cle.endsWith('_id'), `${chemin}.${cle} : une colonne *_id`);
    assert.ok(!secretes.has(cle), `${chemin}.${cle} : une colonne secrète`);
    assert.ok(!reponseDUnGeste || typeof element !== 'number' || NOMBRES_PERMIS.includes(cle), `${chemin}.${cle} : un nombre (${element}) hors des clés permises`);
    verifierSansIdInterne(plateau, element, `${chemin}.${cle}`, reponseDUnGeste);
  });
}

/** Ce que la session lit après un geste permis, table par table (journal et notifications compris, jusque dans leurs valeurs JSON) : aucun id interne. */
function verifierLesLecturesSansIdInterne(plateau) {
  TABLES_DU_MODULE_1.filter((table) => !TABLES_JAMAIS_LUES.includes(table)).forEach((table) => {
    verifierSansIdInterne(plateau, simple(plateau.page.Lire.ici(table)), `Lire.ici('${table}')`, false);
  });
}

/** Les contrôles « Compte cité », « Établissement dans la société de la ligne » et « Référence entre lignes » de cahier/2, rejoués sur le moteur : aucune ligne. */
function verifierLesControlesDuCahier(plateau) {
  CONTROLES_DU_CAHIER.forEach(({ table, titre, requete }) => {
    assert.deepEqual(executer(plateau.moteur(), requete), [], `contrôle de cahier/2, ${table} : ${titre}`);
  });
}

/** Vérifie une réponse contre l'attendu : « permis », une clé de refus, ou « refus.autorisation:<clé> ». */
function verifierLaReponse(plateau, reponse, attendu, avant) {
  verifierSansIdInterne(plateau, reponse);
  if (attendu === 'permis') {
    assert.equal(reponse.ok, true, JSON.stringify(reponse));
    verifierLesLecturesSansIdInterne(plateau);
    verifierLesControlesDuCahier(plateau);
    if (reponse.confirmation !== null) {
      verifierLeTexte(plateau.texte(reponse.confirmation));
    }
  } else {
    assert.equal(reponse.ok, false, `refus attendu (${attendu}) : ${JSON.stringify(reponse)}`);
    const separateur = attendu.indexOf(':');
    const cle = separateur === -1 ? attendu : attendu.slice(0, separateur);
    assert.equal(reponse.refus.cle_message, cle, JSON.stringify(reponse.refus));
    if (separateur !== -1) {
      assert.deepEqual(reponse.refus.parametres, { autorisation: libelleAttendu(attendu.slice(separateur + 1)) });
    }
    assert.equal(plateau.photo(), avant, 'un refus ne change rien aux tables');
    verifierLeTexte(plateau.texte(reponse.refus));
    ATTEINTES.add(cle);
  }
  assert.deepEqual(plateau.consignes, [], 'la console reste vide');
}

test('le catalogue des gestes est celui de la matrice', async () => {
  const plateau = await ouvrirUnePage();
  assert.deepEqual([...plateau.page.GESTES.noms()], Object.keys(ATTENDUS.gestes).sort());
  assert.deepEqual(Object.keys(DONNEES).sort(), Object.keys(ATTENDUS.gestes).sort());
  Object.values(ATTENDUS.gestes).forEach((attendu) => {
    Object.keys(attendu.comptes).forEach((type) => assert.ok(Object.prototype.hasOwnProperty.call(SESSIONS, type), `type inconnu : ${type}`));
  });
});

Object.entries(ATTENDUS.gestes).forEach(([geste, attendus]) => {
  test(`matrice : ${geste}`, async (t) => {
    for (const type of Object.keys(SESSIONS)) {
      const attendu = Object.prototype.hasOwnProperty.call(attendus.comptes, type) ? attendus.comptes[type] : attendus.defaut;
      await t.test(`${type} : ${attendu}`, async () => {
        const plateau = await ouvrirUnePage();
        const { donnees, options = {}, avant = [] } = DONNEES[geste](plateau.uuids, type);
        await preparer(plateau, avant);
        plateau.connecter(type);
        const photo = plateau.photo();
        const reponse = await plateau.appeler(geste, donnees, options);
        verifierLaReponse(plateau, reponse, attendu, photo);
      });
    }
  });
});

/* ---------- 2. Les scénarios ---------- */

/** La création d'un établissement de A : son nom, son code et son SIRET (A3 par défaut) ; le répertoire Sirene donne le reste. */
const creation = (valeurs = {}) => ({ nom: 'Établissement A3', code: 'A3', siret: SIRET_A3, ...valeurs });
const redonner = (uuids, motDePasseChoisi) => ({ compte: uuids.obsA1, present: true, mot_de_passe: motDePasseChoisi });
const fermerA2 = (uuids) => ['P@societe', 'etablissement.fermer', { etablissement: uuids.A2, motif: 'temporaire', mot_de_passe: motDePasse('pA') }];
/** Le propriétaire autorise un administrateur à nommer et retirer les responsables (adminSelA dans sa sélection, A1), ou le lui retire. */
const nommerLesResponsables = (uuids, nom, autorise = true) => ['P@societe', 'autorisations.cocher', nom === 'adminTousA'
  ? { compte: uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: autorise ? ['societe.responsables.nommer'] : [] }
  : { compte: uuids.adminSelA, etablissement: uuids.A1, autorisations: ['livre_police.inscrire'], autorisations_societe: autorise ? ['societe.responsables.nommer'] : [] }];

/** Écrit directement dans le moteur ce qu'un module à venir écrira (fermeture par cession, suspension de la société). */
function ecrireDirectement(table, cle, valeurs) {
  return (plateau) => {
    plateau.moteur().transaction((tx) => {
      tx.modifier(table, typeof cle === 'string' ? plateau.ids[cle] : cle, valeurs);
    });
  };
}

/** L'uuid d'un établissement de la société A créé par un scénario, lu à son code. */
function uuidDuCode(plateau, code) {
  return lire(plateau, 'etablissements', { code })[0].uuid;
}

/**
 * L'établissement A3, en diffusion partielle au répertoire Sirene, à Lyon (commune 69381) : le répertoire n'en diffuse
 * ni la voie, ni le complément, ni le code postal ; le propriétaire tape son code postal, 69001, à la création.
 */
const creerA3EnDiffusionPartielle = () => [['P@societe', 'etablissement.creer', creation({ siret: REPERTOIRE.partielle, adresse: '3 place Bellecour', code_postal: '69001' })]];
/** A3 en diffusion partielle à Saint-Martin, sa voie et son code postal tapés. */
const creerA3EnDiffusionPartielleASaintMartin = () => [['P@societe', 'etablissement.creer', creation({ siret: REPERTOIRE.partielleDeSaintMartin, adresse: '1 rue de Hollande', code_postal: '97150' })]];

/**
 * Un établissement de la société A, fermé temporairement, au SIRET donné (fermé ou inconnu au répertoire Sirene),
 * écrit directement : celui qu'un établissement fermé devient quand le répertoire le ferme, ou ne le connaît plus.
 */
const fermeAuSiret = (code, siret) => (plateau) => {
  plateau.moteur().transaction((tx) => {
    const ligne = tx.inserer('etablissements', ligneDEtablissement(plateau.ids.A, code, siret, { statut: 'ferme', motif_fermeture: 'temporaire' }));
    tx.inserer('sirets_etablissements', { societe_id: plateau.ids.A, etablissement_id: ligne.id, siret, reserve_le: tx.maintenant() });
  });
};
/** Un établissement créé : sa ligne, lue par l'uuid de la réponse. */
const cree = (plateau, reponse) => un(plateau, 'etablissements', plateau.idDe('etablissements', reponse.resultat.uuid));

/** Le SIRET de A3 libéré de son établissement, mais encore réservé à son historique (comme le fera un déménagement). */
const siretDeA3Libere = (plateau) => {
  plateau.moteur().transaction((tx) => {
    tx.modifier('etablissements', plateau.idDe('etablissements', uuidDuCode(plateau, 'A3')), { siret_libere_le: plateau.horloge.instant });
  });
};

/** L'adresse d'un établissement, champ par champ : celle du répertoire Sirene (societe-et-etablissements.md, décision du 08/12/2026). */
const CHAMPS_DE_L_ADRESSE = Object.freeze([
  ['adresse', '1 rue de la République'], ['complement_adresse', 'Bâtiment B'], ['code_postal', '69001'], ['code_commune', '69381'], ['ville', 'Lyon'],
]);

/** La société A, mise par l'éditeur dans un autre statut (module de l'éditeur). */
const societeA = (statut) => ecrireDirectement('societes', 'A', { statut });

/** La société A validée (module 2) : la création et la réouverture d'un établissement lui ouvrent une période d'activité. */
const societeAValidee = ecrireDirectement('societes', 'A', { validee_le: '2027-01-01T00:00:00.000Z' });
/** AT renseigne son adresse e-mail, que la transmission de la propriété exige (correction 7, A5). */
const ADRESSE_D_ALAIN_TOUS = ecrireDirectement('users', 'adminTousA', { email: 'alain.tous@exemple.fr' });

/**
 * Les scénarios : [nom, session, geste, données ((uuids, plateau) → objet), attendu, { avant, options, verifier }]. « verifier »
 * reçoit le plateau et la réponse d'un cas permis.
 */
const SCENARIOS = [
  /* Connexion */
  ['connexion : compte absent', 'public', 'connexion.demonstration', () => ({ compte: UUID_ABSENT }), 'refus.connexion.impossible'],
  ['connexion : id interne du compte', 'public', 'connexion.demonstration', (uuids, plateau) => ({ compte: plateau.ids.obsA1 }), 'refus.connexion.impossible'],
  ['connexion : id interne du compte en texte', 'public', 'connexion.demonstration', (uuids, plateau) => ({ compte: String(plateau.ids.obsA1) }), 'refus.connexion.impossible'],
  ['connexion : uuid du compte en majuscules', 'public', 'connexion.demonstration', (uuids) => ({ compte: uuids.obsA1.toUpperCase() }), 'refus.connexion.impossible'],
  ['connexion : compte suspendu, même réponse qu\'un compte absent', 'public', 'connexion.demonstration', (uuids) => ({ compte: uuids.obsA1 }), 'refus.connexion.impossible',
    { avant: (uuids) => [['R@A1', 'compte.suspendre', { compte: uuids.obsA1 }]] }],
  ['connexion : première connexion, le propriétaire est prévenu', 'public', 'connexion.demonstration', (uuids) => ({ compte: uuids.obsA1 }), 'permis', {
    verifier: (plateau, reponse) => {
      assert.equal(reponse.confirmation.cle_message, 'confirmation.connexion.premiere');
      const notifications = lire(plateau, 'notifications', (ligne) => ligne.type === 'notification.premiere_connexion');
      assert.deepEqual(notifications.map((ligne) => ligne.notifiable_id), [plateau.ids.pA]);
      assert.deepEqual(notifications[0].data, { cle_message: 'notification.premiere_connexion', parametres: { nom: 'Omar Observateur' } });
      verifierLeTexte(plateau.texte(notifications[0].data));
      assert.equal(plateau.page.__base.session.courante().user_id, plateau.ids.obsA1);
      assert.equal(plateau.page.__base.session.courante().etablissement_id, plateau.ids.A1);
    },
  }],
  ['connexion : la suivante donne la date de la précédente', 'public', 'connexion.demonstration', (uuids) => ({ compte: uuids.obsA1 }), 'permis', {
    avant: (uuids) => [['public', 'connexion.demonstration', { compte: uuids.obsA1 }]],
    verifier: (plateau, reponse) => {
      assert.equal(reponse.confirmation.cle_message, 'confirmation.connexion.precedente');
      assert.deepEqual(reponse.confirmation.parametres, { date: plateau.horloge.instant });
      assert.equal(lire(plateau, 'notifications', (ligne) => ligne.type === 'notification.premiere_connexion').length, 1);
    },
  }],
  ['connexion : le propriétaire n\'est pas prévenu de sa propre première connexion', 'public', 'connexion.demonstration', (uuids) => ({ compte: uuids.pB }), 'permis', {
    verifier: (plateau) => assert.equal(lire(plateau, 'notifications', (ligne) => ligne.type === 'notification.premiere_connexion').length, 0),
  }],

  /* Mots de passe choisis (accès redonné en présence de la personne ; identifiant de obsA1 : 10000004) */
  ['mot de passe : 7 caractères', 'P@societe', 'compte.redonner_acces', (uuids) => redonner(uuids, 'Abcdef7'), 'refus.mot_de_passe.trop_court'],
  ['mot de passe : 8 caractères', 'P@societe', 'compte.redonner_acces', (uuids) => redonner(uuids, 'Abcdefg8'), 'permis', {
    verifier: (plateau, reponse) => {
      assert.equal(reponse.confirmation.cle_message, 'confirmation.compte.redonner_acces.present');
      const compte = un(plateau, 'users', plateau.ids.obsA1);
      assert.equal(plateau.page.Empreinte.verifierMotDePasse('Abcdefg8', compte.password), true);
      assert.equal(compte.mot_de_passe_est_l_identifiant, false);
      assert.equal(compte.acces_redonne_mode, 'present');
    },
  }],
  ['mot de passe : l\'identifiant lui-même', 'P@societe', 'compte.redonner_acces', (uuids) => redonner(uuids, '10000004'), 'refus.mot_de_passe.identifiant'],
  ['mot de passe : contient l\'identifiant', 'P@societe', 'compte.redonner_acces', (uuids) => redonner(uuids, 'x10000004y'), 'refus.mot_de_passe.identifiant'],
  ['mot de passe : un caractère répété', 'P@societe', 'compte.redonner_acces', (uuids) => redonner(uuids, 'aaaaaaaa'), 'refus.mot_de_passe.repete'],
  ['mot de passe : presque répété', 'P@societe', 'compte.redonner_acces', (uuids) => redonner(uuids, 'aaaaaaab'), 'permis'],
  ['mot de passe : suite croissante', 'P@societe', 'compte.redonner_acces', (uuids) => redonner(uuids, '12345678'), 'refus.mot_de_passe.suite'],
  ['mot de passe : suite décroissante', 'P@societe', 'compte.redonner_acces', (uuids) => redonner(uuids, '98765432'), 'refus.mot_de_passe.suite'],
  ['mot de passe : suite de dix chiffres', 'P@societe', 'compte.redonner_acces', (uuids) => redonner(uuids, '0123456789'), 'refus.mot_de_passe.suite'],
  ['mot de passe : chiffres qui ne se suivent pas', 'P@societe', 'compte.redonner_acces', (uuids) => redonner(uuids, '12345679'), 'permis'],
  ['mot de passe redemandé : faux', 'P@societe', 'etablissement.proprietaire_vend', (uuids) => ({ etablissement: uuids.A1, coche: true, mot_de_passe: 'faux' }), 'refus.mot_de_passe.incorrect'],
  ['mot de passe redemandé : faux pour fermer', 'P@societe', 'etablissement.fermer', (uuids) => ({ etablissement: uuids.A2, motif: 'temporaire', mot_de_passe: motDePasse('pB') }), 'refus.mot_de_passe.incorrect'],
  ['transmission : le mot de passe d\'un autre compte', 'P@societe', 'transmission.verifier', (uuids) => ({ compte: uuids.adminTousA, mot_de_passe: motDePasse('adminTousA') }), 'refus.mot_de_passe.incorrect'],
  ['transmission : un mot de passe faux', 'P@societe', 'transmission.verifier', (uuids) => ({ compte: uuids.adminTousA, mot_de_passe: `${motDePasse('pA')}x` }), 'refus.mot_de_passe.incorrect'],
  ['transmission : sans mot de passe', 'P@societe', 'transmission.verifier', (uuids) => ({ compte: uuids.adminTousA }), 'refus.mot_de_passe.incorrect'],
  ['transmission : vers un vendeur', 'P@societe', 'transmission.verifier', (uuids) => ({ compte: uuids.vendA1, mot_de_passe: motDePasse('pA') }), 'refus.transmission.autre_administrateur'],
  ['transmission : vers soi-même', 'P@societe', 'transmission.verifier', (uuids) => ({ compte: uuids.pA, mot_de_passe: motDePasse('pA') }), 'refus.transmission.autre_administrateur'],
  ['transmission : vers le compte d\'une autre société', 'P@societe', 'transmission.verifier', (uuids) => ({ compte: uuids.pB, mot_de_passe: motDePasse('pA') }), 'page.introuvable'],
  ['transmission : vers un administrateur d\'une sélection', 'P@societe', 'transmission.verifier', (uuids) => ({ compte: uuids.adminSelA, mot_de_passe: motDePasse('pA') }), 'permis',
    { avant: () => [ecrireDirectement('users', 'adminSelA', { email: 'agnes.choix@exemple.fr' })] }],

  /* Accès redonné */
  ['accès : absent, le mot de passe redevient l\'identifiant', 'R@A1', 'compte.redonner_acces', (uuids) => ({ compte: uuids.obsA1, present: false }), 'permis', {
    verifier: (plateau, reponse) => {
      assert.equal(reponse.confirmation.cle_message, 'confirmation.compte.redonner_acces.absent');
      assert.deepEqual(reponse.confirmation.parametres, { nom: 'Omar Observateur', identifiant: '10000004' });
      const compte = un(plateau, 'users', plateau.ids.obsA1);
      assert.equal(plateau.page.Empreinte.verifierMotDePasse('10000004', compte.password), true);
      assert.equal(compte.signaler_le_prochain_mot_de_passe, true);
      const notifications = lire(plateau, 'notifications', (ligne) => ligne.type === 'notification.acces_redonne');
      assert.deepEqual(notifications.map((ligne) => ligne.notifiable_id), [plateau.ids.pA]);
      verifierLeTexte(plateau.texte(notifications[0].data));
    },
  }],
  ['accès : celui du propriétaire ne se redonne pas ici', 'P@societe', 'compte.redonner_acces', (uuids) => ({ compte: uuids.pA, present: false }), 'refus.comptes.acces_du_proprietaire'],
  ['accès : un membre du cabinet doit être présent', 'CP@cabinet', 'compte.redonner_acces', (uuids) => ({ compte: uuids.mcC, present: false }), 'refus.comptes.present_obligatoire'],
  ['accès : un membre du cabinet présent', 'CP@cabinet', 'compte.redonner_acces', (uuids) => ({ compte: uuids.mcC, present: true, mot_de_passe: 'Choisi-par-Marc' }), 'permis'],
  ['accès : l\'expert-comptable reçoit un lien, au module 14', 'P@societe', 'compte.redonner_acces', (uuids) => ({ compte: uuids.ecA, present: false }), 'demonstration.pas_encore'],
  ['accès : compte retiré', 'P@societe', 'compte.redonner_acces', (uuids) => ({ compte: uuids.obsA1, present: false }), 'refus.comptes.deja_retire',
    { avant: (uuids) => [['P@societe', 'compte.retirer', { compte: uuids.obsA1 }]] }],
  ['accès : un responsable, par un administrateur qui ne nomme pas les responsables', 'AT@societe', 'compte.redonner_acces', (uuids) => ({ compte: uuids.respA1, present: false }),
    'refus.autorisation:societe.responsables.nommer'],
  ['accès : un administrateur, par un autre que le propriétaire', 'AT@societe', 'compte.redonner_acces', (uuids) => ({ compte: uuids.adminSelA, present: false }), 'page.introuvable'],
  ['accès : les sessions du compte se ferment', 'P@societe', 'compte.redonner_acces', (uuids) => ({ compte: uuids.obsA1, present: false }), 'permis', {
    avant: () => [(plateau) => {
      plateau.connecter('O@A1');
      plateau.sessionDAvant = plateau.stockage.getItem('piliqi-session');
    }],
    verifier: (plateau) => {
      const compte = un(plateau, 'users', plateau.ids.obsA1);
      assert.deepEqual([compte.numero_des_sessions, compte.remember_token], [1, null]);
      assert.equal(JSON.parse(plateau.sessionDAvant).numero_des_sessions, 0);
      assert.equal(plateau.page.__base.sessions.valider(plateau.moteur(), JSON.parse(plateau.sessionDAvant)), null);
      plateau.stockage.setItem('piliqi-session', plateau.sessionDAvant);
      assert.equal(plateau.page.__base.session.courante().user_id, null);
      assert.equal(plateau.stockage.getItem('piliqi-session'), null);
    },
  }],

  /* Identifiant de connexion (comptes-et-equipe.md, « Identifiant de connexion » : à un administrateur, seulement par
     un geste inscrit au journal d'audit ; identifiants : vendA1 10000003, son mot de passe encore l'identifiant ;
     obsA1 10000004, mot de passe choisi) */
  ['identifiant : un administrateur le demande, le mot de passe encore l\'identifiant : la confirmation le donne, le journal le tait, le propriétaire est prévenu', 'AT@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.vendA1 }), 'permis', {
    verifier: (plateau, reponse) => {
      assert.equal(reponse.confirmation.cle_message, 'confirmation.compte.afficher_identifiant');
      assert.deepEqual(reponse.confirmation.parametres, { nom: 'Vera Vendeuse', identifiant: '10000003' });
      verifierLeTexte(plateau.texte(reponse.confirmation));
      const entrees = lire(plateau, 'journal_audit', (ligne) => ligne.action === 'identifiant_affiche');
      assert.deepEqual(entrees.map((ligne) => [ligne.categorie, ligne.etablissement_id, ligne.auteur_id, ligne.cible_id, ligne.anciennes_valeurs, ligne.nouvelles_valeurs]),
        [['acces', plateau.ids.A1, plateau.ids.adminTousA, plateau.ids.vendA1, null, null]]);
      const notifications = lire(plateau, 'notifications', (ligne) => ligne.type === 'notification.identifiant_affiche');
      assert.deepEqual(notifications.map((ligne) => ligne.notifiable_id), [plateau.ids.pA]);
      assert.deepEqual(notifications[0].data, { cle_message: 'notification.identifiant_affiche', parametres: { nom: 'Vera Vendeuse', auteur: 'Alain Tous' } });
      verifierLeTexte(plateau.texte(notifications[0].data));
      assert.doesNotMatch(JSON.stringify([entrees, notifications, lire(plateau, 'traces_audit')]), /10000003/u);
      assert.equal(lire(plateau, 'users', { id: plateau.ids.vendA1 })[0].mot_de_passe_est_l_identifiant, true);
    },
  }],
  ['identifiant : un administrateur le demande, le mot de passe choisi : inscrit au journal, le propriétaire n\'est pas prévenu', 'AS@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.obsA1 }), 'permis', {
    verifier: (plateau, reponse) => {
      assert.deepEqual(reponse.confirmation.parametres, { nom: 'Omar Observateur', identifiant: '10000004' });
      assert.deepEqual(lire(plateau, 'journal_audit', (ligne) => ligne.action === 'identifiant_affiche').map((ligne) => [ligne.auteur_id, ligne.cible_id]), [[plateau.ids.adminSelA, plateau.ids.obsA1]]);
      assert.equal(lire(plateau, 'notifications', (ligne) => ligne.type === 'notification.identifiant_affiche').length, 0);
    },
  }],
  ['identifiant : deux demandes, deux entrées au journal', 'AT@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.obsA1 }), 'permis', {
    avant: (uuids) => [['AT@societe', 'compte.afficher_identifiant', { compte: uuids.obsA1 }]],
    verifier: (plateau) => assert.equal(lire(plateau, 'journal_audit', (ligne) => ligne.action === 'identifiant_affiche').length, 2),
  }],
  ['identifiant : un compte retiré, demandé par un administrateur', 'AT@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.obsA1 }), 'permis', {
    avant: (uuids) => [['P@societe', 'compte.retirer', { compte: uuids.obsA1 }]],
  }],
  ['identifiant : le sien, que l\'administrateur lit déjà', 'AT@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.adminTousA }), 'refus.comptes.identifiant_deja_lu'],
  ['identifiant : un responsable, demandé par un administrateur', 'AT@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.respA1 }), 'permis'],
  ['identifiant : un autre administrateur, que l\'administrateur ne voit pas', 'AT@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.adminSelA }), 'page.introuvable'],
  ['identifiant : le propriétaire, que l\'administrateur ne voit pas', 'AT@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.pA }), 'page.introuvable'],
  ['identifiant : un compte hors de la sélection de l\'administrateur', 'AS@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.vendA2 }), 'page.introuvable'],
  ['identifiant : un compte d\'une autre société', 'AT@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.vendB1 }), 'page.introuvable'],
  ['identifiant : l\'id interne du compte', 'AT@societe', 'compte.afficher_identifiant', (uuids, plateau) => ({ compte: plateau.ids.vendA1 }), 'page.introuvable'],
  ['identifiant : le propriétaire lit déjà celui d\'un administrateur', 'P@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.adminTousA }), 'refus.comptes.identifiant_deja_lu'],
  ['identifiant : l\'expert-comptable lit déjà le sien', 'EC@societe', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.ecA }), 'refus.comptes.identifiant_deja_lu'],
  ['identifiant : un responsable, depuis le panneau de son établissement', 'R@A1', 'compte.afficher_identifiant', (uuids) => ({ compte: uuids.vendA1 }), 'page.pas_ouverte'],

  /* Comptes de membre */
  ['création : nom vide', 'P@societe', 'compte.creer', (uuids) => ({ role: 'vendeur', etablissement: uuids.A1, nom: '   ' }), 'refus.comptes.nom_obligatoire', { options: { jeton: JETON } }],
  ['création : nom de 256 caractères', 'P@societe', 'compte.creer', (uuids) => ({ role: 'vendeur', etablissement: uuids.A1, nom: 'n'.repeat(256) }), 'refus.comptes.nom_obligatoire', { options: { jeton: JETON } }],
  ['création : nom de 255 caractères', 'P@societe', 'compte.creer', (uuids) => ({ role: 'vendeur', etablissement: uuids.A1, nom: 'n'.repeat(255) }), 'permis', { options: { jeton: JETON } }],
  ['création : nom d\'un caractère', 'P@societe', 'compte.creer', (uuids) => ({ role: 'observateur', etablissement: uuids.A1, nom: 'É' }), 'permis', {
    options: { jeton: JETON },
    verifier: (plateau, reponse) => {
      assert.equal(reponse.confirmation.cle_message, 'confirmation.compte.creer.observateur');
      assert.match(reponse.resultat.identifiant, /^[1-9][0-9]{7}$/u);
      const compte = un(plateau, 'users', plateau.idDe('users', reponse.resultat.uuid));
      assert.equal(plateau.page.Empreinte.verifierMotDePasse(reponse.resultat.identifiant, compte.password), true);
      assert.equal(compte.mot_de_passe_est_l_identifiant, true);
      const affectation = lire(plateau, 'affectations', { user_id: compte.id })[0];
      const modele = lignesDuReferentiel('referentiel_autorisations_etablissement').filter((ligne) => ligne.modele_observateur).map((ligne) => ligne.cle).sort();
      assert.deepEqual(lire(plateau, 'autorisations_affectations', { affectation_id: affectation.id }).map((ligne) => ligne.autorisation).sort(), modele);
    },
  }],
  ['création : dans un établissement fermé', 'P@societe', 'compte.creer', (uuids) => ({ role: 'vendeur', etablissement: uuids.A2, nom: 'Nina Nouvelle' }), 'refus.comptes.etablissement_ferme',
    { options: { jeton: JETON }, avant: (uuids) => [fermerA2(uuids)] }],
  ['création : un vendeur dans un cabinet', 'CP@C1', 'compte.creer', (uuids) => ({ role: 'vendeur', etablissement: uuids.C1, nom: 'Nina Nouvelle' }), 'refus.comptes.pas_de_membre_dans_un_cabinet', { options: { jeton: JETON } }],
  ['création : un responsable, par un responsable', 'R@A1', 'compte.creer', (uuids) => ({ role: 'responsable', etablissement: uuids.A1, nom: 'Nina Nouvelle' }), 'refus.autorisation:societe.responsables.nommer', { options: { jeton: JETON } }],
  ['création : un responsable, par le propriétaire', 'P@A1', 'compte.creer', (uuids) => ({ role: 'responsable', etablissement: uuids.A1, nom: 'Nina Nouvelle' }), 'permis', {
    options: { jeton: JETON },
    verifier: (plateau, reponse) => assert.equal(reponse.confirmation.cle_message, 'confirmation.compte.creer.responsable'),
  }],
  ['création : un responsable, par un administrateur qui nomme, prévient le propriétaire', 'AT@A1', 'compte.creer', (uuids) => ({ role: 'responsable', etablissement: uuids.A1, nom: 'Nina Nouvelle' }), 'permis', {
    options: { jeton: JETON },
    avant: (uuids) => [['P@societe', 'autorisations.cocher', { compte: uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: ['societe.responsables.nommer'] }]],
    verifier: (plateau) => {
      const notifications = lire(plateau, 'notifications', (ligne) => ligne.type === 'notification.compte_cree_par_un_administrateur');
      assert.deepEqual(notifications.map((ligne) => ligne.notifiable_id), [plateau.ids.pA]);
      assert.deepEqual(notifications[0].data.parametres, { nom: 'Nina Nouvelle', auteur: 'Alain Tous', etablissement: 'Établissement A1' });
    },
  }],
  ['création : une case au-delà de celles du responsable', 'R@A1', 'compte.creer', (uuids) => ({ role: 'vendeur', etablissement: uuids.A1, nom: 'Nina Nouvelle', autorisations: ['client.view', 'livre_police.inscrire'] }),
    'refus.autorisations.au_dela_des_siennes', { options: { jeton: JETON } }],
  ['création : l\'ajout des charges à un observateur', 'P@societe', 'compte.creer', (uuids) => ({ role: 'observateur', etablissement: uuids.A1, nom: 'Nina Nouvelle', autorisations: ['charges.ajouter'] }),
    'refus.autorisations.jamais_au_vendeur', { options: { jeton: JETON } }],
  ['création : une case d\'articles là où l\'activité n\'est pas cochée', 'P@societe', 'compte.creer', (uuids) => ({ role: 'vendeur', etablissement: uuids.A2, nom: 'Nina Nouvelle', autorisations: ['produit.view'] }),
    'refus.autorisations.sans_objet_ici', { options: { jeton: JETON } }],
  ['création : dans un établissement d\'une autre société', 'P@societe', 'compte.creer', (uuids) => ({ role: 'vendeur', etablissement: uuids.B1, nom: 'Nina Nouvelle' }), 'page.introuvable', { options: { jeton: JETON } }],

  ['rôle : le même', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.vendA1, role: 'vendeur' }), 'refus.comptes.meme_role'],
  ['rôle : responsable par ce geste', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.vendA1, role: 'responsable' }), 'refus.comptes.nommer_par_son_geste'],
  ['rôle : celui de l\'expert-comptable', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.ecA, role: 'vendeur' }), 'refus.comptes.role_fixe'],
  ['rôle : compte retiré', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.obsA1, role: 'vendeur' }), 'refus.comptes.deja_retire',
    { avant: (uuids) => [['P@societe', 'compte.retirer', { compte: uuids.obsA1 }]] }],
  ['rôle : un responsable ne change pas son propre rôle', 'R@A1', 'compte.modifier', (uuids) => ({ compte: uuids.respA1, role: 'vendeur' }), 'refus.comptes.ni_soi_ni_le_proprietaire'],
  ['rôle : un responsable redevient vendeur', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.respA1, role: 'vendeur' }), 'permis', {
    verifier: (plateau) => {
      const affectation = un(plateau, 'affectations', plateau.ids.affRespA1);
      assert.equal(affectation.role, 'vendeur');
      const cases = lire(plateau, 'autorisations_affectations', { affectation_id: affectation.id }).map((ligne) => ligne.autorisation);
      assert.ok(cases.includes('documents.telecharger'));
    },
  }],
  ['rôle : un vendeur devient administrateur, son identifiant garde son établissement', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.obsA1, role: 'administrateur', tous: true }), 'permis', {
    verifier: (plateau) => {
      assert.equal(un(plateau, 'users', plateau.ids.obsA1).role_societe, 'administrateur');
      assert.equal(un(plateau, 'identifiants', plateau.ids.idObsA1).etablissement_id, plateau.ids.A1);
    },
  }],
  ['rôle : un ancien membre redevient membre dans un autre établissement', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.obsA1, role: 'vendeur', etablissement: uuids.A2 }),
    'refus.comptes.etablissement_de_l_identifiant', { avant: (uuids) => [['P@societe', 'compte.modifier', { compte: uuids.obsA1, role: 'administrateur', tous: true }]] }],
  ['rôle : un ancien membre redevient membre dans l\'établissement de son identifiant', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.obsA1, role: 'vendeur', etablissement: uuids.A1 }),
    'permis', { avant: (uuids) => [['P@societe', 'compte.modifier', { compte: uuids.obsA1, role: 'administrateur', tous: true }]] }],
  ['rôle : un administrateur devient membre, l\'établissement choisi la première fois', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.adminTousA, role: 'vendeur', etablissement: uuids.A2 }), 'permis', {
    verifier: (plateau) => {
      assert.equal(un(plateau, 'identifiants', plateau.ids.idAdminTousA).etablissement_id, plateau.ids.A2);
      assert.equal(lire(plateau, 'autorisations_societe', { user_id: plateau.ids.adminTousA }).length, 0);
    },
  }],
  ['rôle : un vendeur devient observateur dans un établissement fermé', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.vendA2, role: 'observateur' }),
    'refus.comptes.etablissement_ferme', { avant: (uuids) => [fermerA2(uuids)] }],
  ['rôle : un vendeur devient administrateur dans un établissement fermé', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.vendA2, role: 'administrateur', tous: true }),
    'refus.comptes.etablissement_ferme', { avant: (uuids) => [fermerA2(uuids)] }],
  ['rôle : un administrateur devient membre dans un établissement fermé', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.adminTousA, role: 'vendeur', etablissement: uuids.A2 }),
    'refus.comptes.etablissement_ferme', { avant: (uuids) => [fermerA2(uuids)] }],

  ['statut : soi-même', 'P@societe', 'compte.suspendre', (uuids) => ({ compte: uuids.pA }), 'refus.comptes.ni_soi_ni_le_proprietaire'],
  ['statut : soi-même, par un responsable', 'R@A1', 'compte.suspendre', (uuids) => ({ compte: uuids.respA1 }), 'refus.comptes.ni_soi_ni_le_proprietaire'],
  ['statut : le propriétaire, que le panneau d\'un responsable ne montre pas', 'R@A1', 'compte.suspendre', (uuids) => ({ compte: uuids.pA }), 'page.introuvable'],
  ['statut : réactiver un compte actif', 'P@societe', 'compte.reactiver', (uuids) => ({ compte: uuids.obsA1 }), 'refus.comptes.pas_suspendu'],
  ['statut : réintégrer un compte actif', 'P@societe', 'compte.reintegrer', (uuids) => ({ compte: uuids.obsA1 }), 'refus.comptes.pas_retire'],
  ['statut : retirer deux fois', 'P@societe', 'compte.retirer', (uuids) => ({ compte: uuids.obsA1 }), 'refus.comptes.deja_retire', { avant: (uuids) => [['P@societe', 'compte.retirer', { compte: uuids.obsA1 }]] }],
  ['statut : suspendu par le propriétaire, réactivé par un responsable', 'R@A1', 'compte.reactiver', (uuids) => ({ compte: uuids.vendA1 }), 'refus.comptes.decision_du_proprietaire',
    { avant: (uuids) => [['P@societe', 'compte.suspendre', { compte: uuids.vendA1 }]] }],
  ['statut : suspendu par le propriétaire, retiré par un responsable', 'R@A1', 'compte.retirer', (uuids) => ({ compte: uuids.vendA1 }), 'refus.comptes.decision_du_proprietaire',
    { avant: (uuids) => [['P@societe', 'compte.suspendre', { compte: uuids.vendA1 }]] }],
  ['statut : suspendu par un responsable, réactivé par lui', 'R@A1', 'compte.reactiver', (uuids) => ({ compte: uuids.vendA1 }), 'permis',
    { avant: (uuids) => [['R@A1', 'compte.suspendre', { compte: uuids.vendA1 }]] }],
  ['statut : réintégrer dans un établissement fermé', 'P@societe', 'compte.reintegrer', (uuids) => ({ compte: uuids.vendA2 }), 'refus.comptes.etablissement_ferme',
    { avant: (uuids) => [['P@societe', 'compte.retirer', { compte: uuids.vendA2 }], fermerA2(uuids)] }],
  ['statut : un responsable retiré par un administrateur qui nomme les responsables', 'AT@societe', 'compte.retirer', (uuids) => ({ compte: uuids.respA1 }), 'permis',
    { avant: (uuids) => [['P@societe', 'autorisations.cocher', { compte: uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: ['societe.responsables.nommer'] }]] }],
  ['statut : un responsable suspendu par un administrateur', 'AT@societe', 'compte.suspendre', (uuids) => ({ compte: uuids.respA1 }), 'refus.autorisation:proprietaire',
    { avant: (uuids) => [['P@societe', 'autorisations.cocher', { compte: uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: ['societe.responsables.nommer'] }]] }],
  ['statut : un responsable suspendu par le propriétaire, réactivé par un administrateur qui nomme les responsables', 'AT@societe', 'compte.reactiver', (uuids) => ({ compte: uuids.respA1 }),
    'refus.autorisation:proprietaire', { avant: (uuids) => [nommerLesResponsables(uuids, 'adminTousA'), ['P@societe', 'compte.suspendre', { compte: uuids.respA1 }]] }],
  ['statut : un responsable réintégré par l\'administrateur qui l\'a retiré, autorisé à nommer et retirer les responsables', 'AT@societe', 'compte.reintegrer', (uuids) => ({ compte: uuids.respA1 }), 'permis', {
    avant: (uuids) => [nommerLesResponsables(uuids, 'adminTousA'), ['AT@societe', 'compte.retirer', { compte: uuids.respA1 }]],
    verifier: (plateau, reponse) => {
      assert.equal(reponse.confirmation.cle_message, 'confirmation.compte.reintegrer');
      const compte = un(plateau, 'users', plateau.ids.respA1);
      assert.deepEqual([compte.statut, compte.statut_change_par, compte.statut_decide_par_le_proprietaire], ['actif', plateau.ids.adminTousA, false]);
      assert.equal(compte.numero_des_sessions, 1, 'la réintégration ne rouvre pas les sessions fermées au retrait');
      assert.equal(un(plateau, 'affectations', plateau.ids.affRespA1).role, 'responsable', 'il garde son rôle et son établissement');
      const entrees = lire(plateau, 'journal_audit', (ligne) => ligne.action === 'compte_reintegre' && ligne.cible_id === plateau.ids.respA1);
      assert.deepEqual(entrees.map((ligne) => [ligne.auteur_id, ligne.etablissement_id]), [[plateau.ids.adminTousA, plateau.ids.A1]]);
    },
  }],
  ['statut : un responsable retiré par un autre administrateur autorisé, réintégré par un administrateur autorisé dans sa sélection', 'AS@societe', 'compte.reintegrer', (uuids) => ({ compte: uuids.respA1 }), 'permis', {
    avant: (uuids) => [nommerLesResponsables(uuids, 'adminTousA'), nommerLesResponsables(uuids, 'adminSelA'), ['AT@societe', 'compte.retirer', { compte: uuids.respA1 }]],
    verifier: (plateau) => assert.equal(un(plateau, 'users', plateau.ids.respA1).statut_change_par, plateau.ids.adminSelA),
  }],
  ['statut : un responsable retiré par le propriétaire, réintégré par un administrateur autorisé', 'AT@societe', 'compte.reintegrer', (uuids) => ({ compte: uuids.respA1 }), 'refus.comptes.decision_du_proprietaire',
    { avant: (uuids) => [nommerLesResponsables(uuids, 'adminTousA'), ['P@societe', 'compte.retirer', { compte: uuids.respA1 }]] }],
  ['statut : un responsable réintégré par un administrateur qui n\'est plus autorisé à nommer les responsables', 'AT@societe', 'compte.reintegrer', (uuids) => ({ compte: uuids.respA1 }),
    'refus.autorisation:societe.responsables.nommer',
    { avant: (uuids) => [nommerLesResponsables(uuids, 'adminTousA'), ['AT@societe', 'compte.retirer', { compte: uuids.respA1 }], nommerLesResponsables(uuids, 'adminTousA', false)] }],
  ['statut : un responsable réintégré par un administrateur jamais autorisé', 'AS@societe', 'compte.reintegrer', (uuids) => ({ compte: uuids.respA1 }), 'refus.autorisation:societe.responsables.nommer',
    { avant: (uuids) => [nommerLesResponsables(uuids, 'adminTousA'), ['AT@societe', 'compte.retirer', { compte: uuids.respA1 }]] }],
  ['statut : un responsable hors de la sélection de l\'administrateur autorisé, même réponse qu\'un compte absent', 'AS@societe', 'compte.reintegrer', (uuids) => ({ compte: uuids.vendA2 }), 'page.introuvable', {
    avant: (uuids) => [
      nommerLesResponsables(uuids, 'adminTousA'), nommerLesResponsables(uuids, 'adminSelA'),
      ['P@societe', 'compte.nommer_responsable', { compte: uuids.vendA2 }], ['AT@societe', 'compte.retirer', { compte: uuids.vendA2 }],
    ],
  }],
  ['statut : un compte absent, réintégré par un administrateur autorisé', 'AS@societe', 'compte.reintegrer', () => ({ compte: UUID_ABSENT }), 'page.introuvable',
    { avant: (uuids) => [nommerLesResponsables(uuids, 'adminSelA')] }],
  ['statut : un vendeur retiré, réintégré par un administrateur autorisé à nommer les responsables', 'AT@societe', 'compte.reintegrer', (uuids) => ({ compte: uuids.vendA1 }),
    'refus.autorisation:equipe.vendeurs_observateurs', { avant: (uuids) => [nommerLesResponsables(uuids, 'adminTousA'), ['R@A1', 'compte.retirer', { compte: uuids.vendA1 }]] }],
  ['statut : la session d\'un compte suspendu ne tient plus', 'R@A1', 'compte.suspendre', (uuids) => ({ compte: uuids.vendA1 }), 'permis', {
    verifier: (plateau) => {
      plateau.connecter('V@A1');
      assert.equal(plateau.page.__base.session.courante().user_id, null);
      assert.equal(plateau.stockage.getItem('piliqi-session'), null);
    },
  }],

  ['nomination : un compte suspendu', 'P@societe', 'compte.nommer_responsable', (uuids) => ({ compte: uuids.vendA1 }), 'refus.comptes.pas_actif', { avant: (uuids) => [['P@societe', 'compte.suspendre', { compte: uuids.vendA1 }]] }],
  ['nomination : déjà responsable', 'P@societe', 'compte.nommer_responsable', (uuids) => ({ compte: uuids.respA1 }), 'refus.comptes.deja_responsable'],
  ['nomination : un administrateur', 'P@societe', 'compte.nommer_responsable', (uuids) => ({ compte: uuids.adminTousA }), 'refus.comptes.pas_un_membre'],
  ['nomination : dans un établissement fermé', 'P@societe', 'compte.nommer_responsable', (uuids) => ({ compte: uuids.vendA2 }), 'refus.comptes.etablissement_ferme', { avant: (uuids) => [fermerA2(uuids)] }],
  ['nomination : annulée dans un établissement fermé', 'P@societe', 'compte.annuler_nomination', (uuids) => ({ compte: uuids.vendA2 }), 'refus.comptes.etablissement_ferme', {
    avant: (uuids) => [nommerLesResponsables(uuids, 'adminTousA'), ['AT@societe', 'compte.nommer_responsable', { compte: uuids.vendA2 }], fermerA2(uuids)],
  }],
  ['nomination : écrite au nom de l\'administrateur qui nomme, dans la société de la session', 'AT@societe', 'compte.nommer_responsable', (uuids) => ({ compte: uuids.vendA1 }), 'permis', {
    avant: (uuids) => [nommerLesResponsables(uuids, 'adminTousA')],
    verifier: (plateau) => {
      const affectation = un(plateau, 'affectations', plateau.ids.affVendA1);
      assert.deepEqual([affectation.societe_id, affectation.role, affectation.nomme_par], [plateau.ids.A, 'responsable', plateau.ids.adminTousA]);
    },
  }],
  ['nomination : par le propriétaire, rien n\'attend', 'P@societe', 'compte.annuler_nomination', (uuids) => ({ compte: uuids.respA1 }), 'refus.comptes.aucune_nomination_en_attente'],
  ['nomination : garder sans nomination en attente', 'P@societe', 'compte.garder_nomination', (uuids) => ({ compte: uuids.respA1 }), 'refus.comptes.aucune_nomination_en_attente'],
  ['nomination : annulée, le compte retrouve son rôle et ses cases', 'P@societe', 'compte.annuler_nomination', (uuids) => ({ compte: uuids.vendA1 }), 'permis', {
    avant: nominationParUnAdministrateur,
    verifier: (plateau) => {
      const affectation = un(plateau, 'affectations', plateau.ids.affVendA1);
      assert.equal(affectation.role, 'vendeur');
      assert.equal(affectation.nomme_par, plateau.ids.pA);
      assert.equal(affectation.avant_la_nomination, null);
      assert.deepEqual(lire(plateau, 'autorisations_affectations', { affectation_id: affectation.id }).map((ligne) => ligne.autorisation).sort(), ['client.view', 'produit.view']);
      const notifications = lire(plateau, 'notifications', (ligne) => ligne.type === 'notification.nomination_par_un_administrateur');
      assert.deepEqual(notifications.map((ligne) => ligne.notifiable_id), [plateau.ids.pA]);
      verifierLeTexte(plateau.texte(notifications[0].data));
    },
  }],

  /* Autorisations */
  ['cases : au-delà de celles du responsable', 'R@A1', 'autorisations.cocher', (uuids) => ({ compte: uuids.vendA1, autorisations: ['client.view', 'produit.view', 'livre_police.inscrire'] }), 'refus.autorisations.au_dela_des_siennes'],
  ['cases : une case cochée au responsable', 'R@A1', 'autorisations.cocher', (uuids) => ({ compte: uuids.vendA1, autorisations: ['client.view', 'produit.view', 'documents.telecharger'] }), 'permis'],
  ['cases : l\'expert-comptable n\'en a pas', 'P@societe', 'autorisations.cocher', (uuids) => ({ compte: uuids.ecA, autorisations: [] }), 'refus.autorisations.compte_sans_autorisations'],
  ['cases : l\'ajout des charges à un vendeur', 'P@A1', 'autorisations.cocher', (uuids) => ({ compte: uuids.vendA1, autorisations: ['client.view', 'produit.view', 'charges.ajouter'] }), 'refus.autorisations.jamais_au_vendeur'],
  ['cases : les graphiques à un vendeur', 'P@A1', 'autorisations.cocher', (uuids) => ({ compte: uuids.vendA1, autorisations: ['client.view', 'tableau_de_bord.graphiques'] }), 'refus.autorisations.jamais_au_vendeur'],
  ['cases : le téléchargement à un vendeur', 'P@A1', 'autorisations.cocher', (uuids) => ({ compte: uuids.vendA1, autorisations: ['client.view', 'documents.telecharger'] }), 'permis'],
  ['cases : les notes de frais d\'un observateur', 'P@A1', 'autorisations.cocher', (uuids) => ({ compte: uuids.obsA1, autorisations: ['client.view', 'charges.notes_de_frais'] }), 'refus.autorisations.notes_de_frais_de_l_observateur'],
  ['cases : les notes de frais d\'un vendeur', 'P@A1', 'autorisations.cocher', (uuids) => ({ compte: uuids.vendA1, autorisations: ['client.view', 'charges.notes_de_frais'] }), 'permis'],
  ['cases : un responsable, hors de celles du propriétaire', 'P@A1', 'autorisations.cocher', (uuids) => ({ compte: uuids.respA1, autorisations: ['documents.telecharger', 'client.view'] }), 'refus.autorisations.responsable_sans_case'],
  ['cases : un responsable, celles du propriétaire', 'P@A1', 'autorisations.cocher', (uuids) => ({ compte: uuids.respA1, autorisations: ['documents.telecharger', 'tableau_de_bord.graphiques'] }), 'permis'],
  ['cases : une case d\'articles sans « Revente d\'articles »', 'P@societe', 'autorisations.cocher', (uuids) => ({ compte: uuids.vendA2, autorisations: ['client.view', 'produit.view'] }), 'refus.autorisations.sans_objet_ici'],
  ['cases : une case commune sans activité', 'P@societe', 'autorisations.cocher', (uuids) => ({ compte: uuids.vendA2, autorisations: ['client.view', 'client.create'] }), 'permis'],
  ['cases : le livre de police d\'un administrateur, sans « Objets d\'occasion »', 'P@societe', 'autorisations.cocher', (uuids) => ({ compte: uuids.adminSelA, etablissement: uuids.A2, autorisations: ['livre_police.inscrire'] }),
    'refus.autorisations.sans_objet_ici', { avant: (uuids) => [['P@societe', 'administrateur.portee', { compte: uuids.adminSelA, tous: false, etablissements: [uuids.A2] }]] }],
  ['cases : une case commune d\'un administrateur', 'P@societe', 'autorisations.cocher', (uuids) => ({ compte: uuids.adminSelA, etablissement: uuids.A2, autorisations: ['client.view'] }),
    'permis', { avant: (uuids) => [['P@societe', 'administrateur.portee', { compte: uuids.adminSelA, tous: false, etablissements: [uuids.A2] }]] }],
  ['cases : le livre de police, par l\'administrateur de tous les établissements', 'AT@societe', 'autorisations.cocher', (uuids) => ({ compte: uuids.vendA1, autorisations: ['client.view', 'produit.view', 'livre_police.inscrire'] }), 'permis'],
  ['cases : d\'un vendeur, dans un autre établissement que le sien', 'P@societe', 'autorisations.cocher', (uuids) => ({ compte: uuids.vendA1, etablissement: uuids.A2, autorisations: ['client.view'] }), 'page.introuvable'],
  ['cases : d\'un administrateur, là où il n\'est pas affecté', 'P@societe', 'autorisations.cocher', (uuids) => ({ compte: uuids.adminSelA, etablissement: uuids.A2, autorisations: ['client.view'] }), 'page.introuvable'],

  /* Administrateurs */
  ['administrateur : paramètres de la société sans l\'accès à tous', 'P@societe', 'administrateur.creer', (uuids) => ({ nom: 'Ada Admin', tous: false, etablissements: [uuids.A1], autorisations_societe: ['societe.parametres.gerer'] }),
    'refus.administrateurs.parametres_avec_tous', { options: { jeton: JETON } }],
  ['administrateur : paramètres de la société avec l\'accès à tous', 'P@societe', 'administrateur.creer', () => ({ nom: 'Ada Admin', tous: true, autorisations_societe: ['societe.parametres.gerer'] }), 'permis', {
    options: { jeton: JETON },
    verifier: (plateau, reponse) => {
      assert.deepEqual(lire(plateau, 'autorisations_societe', { user_id: plateau.idDe('users', reponse.resultat.uuid) }).map((ligne) => ligne.autorisation), ['societe.parametres.gerer']);
      assert.equal(lire(plateau, 'identifiants', { user_id: plateau.idDe('users', reponse.resultat.uuid) })[0].etablissement_id, null);
    },
  }],
  ['administrateur : aucun établissement choisi', 'P@societe', 'administrateur.creer', () => ({ nom: 'Ada Admin', tous: false, etablissements: [] }), 'refus.administrateurs.portee_vide', { options: { jeton: JETON } }],
  ['administrateur : un établissement choisi', 'P@societe', 'administrateur.creer', (uuids) => ({ nom: 'Ada Admin', tous: false, etablissements: [uuids.A2] }), 'permis', {
    options: { jeton: JETON },
    verifier: (plateau, reponse) => {
      const affectations = lire(plateau, 'affectations', { user_id: plateau.idDe('users', reponse.resultat.uuid) });
      assert.deepEqual(affectations.map((ligne) => ligne.etablissement_id), [plateau.ids.A2]);
      assert.deepEqual(lire(plateau, 'autorisations_societe', { user_id: plateau.idDe('users', reponse.resultat.uuid) }).map((ligne) => ligne.autorisation), ['societe.etablissements.gerer']);
    },
  }],
  ['administrateur : un établissement d\'une autre société', 'P@societe', 'administrateur.creer', (uuids) => ({ nom: 'Ada Admin', tous: false, etablissements: [uuids.B1] }), 'page.introuvable', { options: { jeton: JETON } }],
  ['administrateur : la portée d\'un vendeur', 'P@societe', 'administrateur.portee', (uuids) => ({ compte: uuids.vendA1, tous: true }), 'refus.administrateurs.pas_un_administrateur'],
  ['administrateur : sans l\'accès à tous, les paramètres de la société partent', 'P@societe', 'administrateur.portee', (uuids) => ({ compte: uuids.adminTousA, tous: false, etablissements: [uuids.A1] }), 'permis', {
    avant: (uuids) => [['P@societe', 'autorisations.cocher', { compte: uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: ['societe.etablissements.gerer', 'societe.parametres.gerer'] }]],
    verifier: (plateau) => {
      assert.deepEqual(lire(plateau, 'autorisations_societe', { user_id: plateau.ids.adminTousA }).map((ligne) => ligne.autorisation), ['societe.etablissements.gerer']);
      assert.deepEqual(lire(plateau, 'affectations', { user_id: plateau.ids.adminTousA }).map((ligne) => ligne.etablissement_id), [plateau.ids.A1]);
    },
  }],
  ['administrateur : sa portée vidée', 'P@societe', 'administrateur.portee', (uuids) => ({ compte: uuids.adminSelA, tous: false, etablissements: [] }), 'refus.administrateurs.portee_vide'],
  ['administrateur : un vendeur qui le devient sans établissement', 'P@societe', 'compte.modifier', (uuids) => ({ compte: uuids.vendA1, role: 'administrateur', tous: false, etablissements: [] }),
    'refus.administrateurs.portee_vide'],
  ['administrateur : paramètres de la société cochés à un administrateur d\'une sélection', 'P@societe', 'autorisations.cocher', (uuids) => ({
    compte: uuids.adminSelA, etablissement: uuids.A1, autorisations: ['livre_police.inscrire'], autorisations_societe: ['societe.parametres.gerer'],
  }), 'refus.administrateurs.parametres_avec_tous'],

  /* Établissements : création */
  ['établissement : SIRET dont la clé est fausse', 'P@societe', 'etablissement.creer', () => creation({ siret: SIRETS.libreA1 }), 'refus.etablissements.siret_invalide'],
  ['établissement : SIRET de 13 chiffres', 'P@societe', 'etablissement.creer', () => creation({ siret: SIRET_A3.slice(0, 13) }), 'refus.etablissements.siret_invalide'],
  ['établissement : SIRET avec des espaces', 'P@societe', 'etablissement.creer', () => creation({ siret: `${SIRET_A3.slice(0, 3)} ${SIRET_A3.slice(3, 6)} ${SIRET_A3.slice(6, 9)} ${SIRET_A3.slice(9)}` }), 'permis', {
    verifier: (plateau, reponse) => {
      const etablissement = un(plateau, 'etablissements', plateau.idDe('etablissements', reponse.resultat.uuid));
      assert.equal(etablissement.siret, SIRET_A3);
      assert.equal(etablissement.territoire, 'metropole');
      assert.equal(etablissement.est_etablissement_principal, false);
      assert.deepEqual(reponse.resultat.avertissements, []);
      assert.equal(lire(plateau, 'sirets_etablissements', { etablissement_id: etablissement.id }).length, 1);
      assert.equal(lire(plateau, 'periodes_activite', { etablissement_id: etablissement.id }).length, 0, 'la société n\'est pas validée');
    },
  }],
  ['établissement : SIRET d\'une autre société', 'P@societe', 'etablissement.creer', () => creation({ siret: SIRET_DE_B }), 'refus.etablissements.siret_hors_du_siren'],
  ['établissement : SIRET déjà dans la société', 'P@societe', 'etablissement.creer', () => creation({ code: 'A4' }), 'refus.etablissements.etablissements_siret_par_societe',
    { avant: () => [['P@societe', 'etablissement.creer', creation()]] }],
  ['établissement : un autre SIRET', 'P@societe', 'etablissement.creer', () => creation({ code: 'A4', siret: SIRET_A4 }), 'permis', { avant: () => [['P@societe', 'etablissement.creer', creation()]] }],
  ['établissement : SIRET réservé à l\'historique d\'un établissement de la société', 'P@societe', 'etablissement.creer', () => creation({ code: 'A4' }), 'refus.etablissements.siret_reserve', {
    avant: () => [['P@societe', 'etablissement.creer', creation()], siretDeA3Libere],
    verifier: (plateau, reponse) => {
      assert.deepEqual(reponse.refus.parametres, { etablissement: 'Établissement A3' });
      assert.equal(plateau.texte(reponse.refus), 'Ce SIRET reste réservé à l’historique de l’établissement « Établissement A3 » de la société.');
    },
  }],
  ['établissement : code déjà pris', 'P@societe', 'etablissement.creer', () => creation({ code: 'A1' }), 'refus.etablissements.etablissements_societe_id_code_unique'],
  ['établissement : code déjà pris, en minuscules', 'P@societe', 'etablissement.creer', () => creation({ code: 'a1' }), 'refus.etablissements.etablissements_societe_id_code_unique'],
  ['établissement : code d\'un caractère', 'P@societe', 'etablissement.creer', () => creation({ code: 'A' }), 'refus.etablissements.code_invalide'],
  ['établissement : code de 2 caractères', 'P@societe', 'etablissement.creer', () => creation({ code: 'a3' }), 'permis', {
    verifier: (plateau, reponse) => assert.equal(un(plateau, 'etablissements', plateau.idDe('etablissements', reponse.resultat.uuid)).code, 'A3'),
  }],
  ['établissement : code de 10 caractères', 'P@societe', 'etablissement.creer', () => creation({ code: 'ABCDEFGHIJ' }), 'permis'],
  ['établissement : code de 11 caractères', 'P@societe', 'etablissement.creer', () => creation({ code: 'ABCDEFGHIJK' }), 'refus.etablissements.code_invalide'],
  ['établissement : code avec un tiret', 'P@societe', 'etablissement.creer', () => creation({ code: 'A-3' }), 'refus.etablissements.code_invalide'],
  ['établissement : nom vide', 'P@societe', 'etablissement.creer', () => creation({ nom: '' }), 'refus.etablissements.nom_obligatoire'],
  ['établissement : nom de 150 caractères', 'P@societe', 'etablissement.creer', () => creation({ nom: 'n'.repeat(150) }), 'permis'],
  ['établissement : nom de 151 caractères', 'P@societe', 'etablissement.creer', () => creation({ nom: 'n'.repeat(151) }), 'refus.etablissements.nom_obligatoire'],
  ['établissement : ville vide', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.villeVide }), 'refus.etablissements.ville_obligatoire'],
  ['établissement : ville de 100 caractères', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.ville100 }), 'permis'],
  ['établissement : ville de 101 caractères', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.ville101 }), 'refus.etablissements.ville_obligatoire'],
  ['établissement : code postal de 4 chiffres', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.postalA4Chiffres }), 'refus.etablissements.code_postal_invalide'],
  ['établissement : code postal 00100', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.postal00100 }), 'refus.etablissements.code_postal_invalide'],
  ['établissement : code postal 01000', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.postal01000 }), 'permis'],
  ['établissement : code de commune invalide', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.communeInvalide }), 'refus.etablissements.commune_invalide'],
  ['établissement : commune et code postal de territoires différents', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.communeEtPostalDifferents }), 'refus.etablissements.commune_et_code_postal'],
  ['établissement : commune de Corse et code postal de métropole', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.communeDeCorsePostalDeMetropole }), 'refus.etablissements.commune_et_code_postal'],
  ['établissement : code postal invalide avec une commune', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.postalInvalideAvecCommune }), 'refus.etablissements.code_postal_invalide'],
  ['établissement : la commune du répertoire se garde', 'P@societe', 'etablissement.creer', () => creation(), 'permis', {
    verifier: (plateau, reponse) => {
      const etablissement = cree(plateau, reponse);
      assert.deepEqual([etablissement.adresse, etablissement.complement_adresse, etablissement.code_commune, etablissement.code_postal, etablissement.ville, etablissement.territoire, etablissement.diffusion_partielle],
        ['5 place des Terreaux', null, '69381', '69001', 'Lyon', 'metropole', false]);
    },
  }],
  ['établissement : sans commune', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.sansCommune }), 'permis', {
    verifier: (plateau, reponse) => assert.deepEqual([cree(plateau, reponse).code_commune, cree(plateau, reponse).territoire], [null, 'metropole']),
  }],
  ['établissement : le code d\'activité du répertoire et l\'e-mail tapé se gardent, l\'établissement est vérifié', 'P@societe', 'etablissement.creer', () => creation({ email: 'a3@exemple.fr' }), 'permis', {
    verifier: (plateau, reponse) => {
      const etablissement = cree(plateau, reponse);
      assert.deepEqual([etablissement.code_activite, etablissement.nomenclature_activite, etablissement.email, etablissement.etablissement_verifie_le], ['47.25Z', 'naf_rev2', 'a3@exemple.fr', plateau.horloge.instant]);
    },
  }],
  ['établissement : un code d\'activité de la NAF 2025 se garde en naf_2025', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.naf2025 }), 'permis', {
    verifier: (plateau, reponse) => assert.deepEqual([cree(plateau, reponse).code_activite, cree(plateau, reponse).nomenclature_activite], ['47.71Y', 'naf_2025']),
  }],
  ['établissement : SIRET inconnu au répertoire Sirene', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.inconnu }), 'refus.etablissements.siret_inconnu_au_repertoire'],
  ['établissement : SIRET fermé au répertoire Sirene', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.ferme }), 'refus.etablissements.siret_ferme_au_repertoire'],
  ['établissement : hors diffusion partielle, une adresse tapée est refusée', 'P@societe', 'etablissement.creer', () => creation({ adresse: '1 rue Inventée' }), 'refus.etablissements.adresse_du_repertoire'],
  ['établissement : hors diffusion partielle, un complément d\'adresse tapé est refusé', 'P@societe', 'etablissement.creer', () => creation({ complement_adresse: 'Bâtiment B' }), 'refus.etablissements.adresse_du_repertoire'],
  ['établissement : hors diffusion partielle, un code postal tapé est refusé', 'P@societe', 'etablissement.creer', () => creation({ code_postal: '69001' }), 'refus.etablissements.adresse_du_repertoire'],
  ['établissement : hors diffusion partielle, un code postal tapé est refusé, même celui du répertoire', 'P@societe', 'etablissement.creer', () => creation({ siret: SIRET_A4, code: 'A4', code_postal: '69002' }), 'refus.etablissements.adresse_du_repertoire'],
  ['établissement : en diffusion partielle, il est vérifié au répertoire', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielle, adresse: '3 place Bellecour', code_postal: '69002' }), 'permis', {
    verifier: (plateau, reponse) => {
      const etablissement = cree(plateau, reponse);
      assert.deepEqual([etablissement.etablissement_verifie_le, etablissement.diffusion_partielle, etablissement.adresse, etablissement.complement_adresse, etablissement.code_postal, etablissement.code_commune, etablissement.ville, etablissement.territoire, etablissement.code_activite],
        [plateau.horloge.instant, true, '3 place Bellecour', null, '69002', '69381', 'Lyon', 'metropole', '47.29Z']);
    },
  }],
  ['établissement : en diffusion partielle, son adresse se tape', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielle, adresse: '3 place Bellecour', complement_adresse: 'Au fond de la cour', code_postal: '69002' }), 'permis', {
    verifier: (plateau, reponse) => {
      const etablissement = cree(plateau, reponse);
      assert.deepEqual([etablissement.diffusion_partielle, etablissement.adresse, etablissement.complement_adresse, etablissement.code_postal, etablissement.code_commune, etablissement.ville, etablissement.territoire],
        [true, '3 place Bellecour', 'Au fond de la cour', '69002', '69381', 'Lyon', 'metropole']);
    },
  }],
  ['établissement : en diffusion partielle, un code postal d\'une autre commune du même territoire', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielle, adresse: '3 place Bellecour', code_postal: '13001' }), 'permis', {
    verifier: (plateau, reponse) => {
      const etablissement = cree(plateau, reponse);
      assert.deepEqual([etablissement.code_postal, etablissement.code_commune, etablissement.ville, etablissement.territoire], ['13001', '69381', 'Lyon', 'metropole']);
    },
  }],
  ['établissement : en diffusion partielle, un code postal d\'un autre territoire que la commune du répertoire', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielle, code_postal: '97150' }), 'refus.etablissements.commune_et_code_postal'],
  ['établissement : en diffusion partielle, un code postal de Corse pour une commune de métropole', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielle, code_postal: '20000' }), 'refus.etablissements.commune_et_code_postal'],
  ['établissement : en diffusion partielle, un code postal invalide', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielle, code_postal: '6900' }), 'refus.etablissements.code_postal_invalide'],
  ['établissement : en diffusion partielle à Saint-Martin, le code postal de Saint-Martin', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielleDeSaintMartin, adresse: '1 rue de Hollande', code_postal: '97150' }), 'permis', {
    verifier: territoireAttendu('saint_martin'),
  }],
  ['établissement : en diffusion partielle à Saint-Martin, un code postal de Guadeloupe', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielleDeSaintMartin, code_postal: '97100' }), 'refus.etablissements.commune_et_code_postal'],
  ['établissement : en diffusion partielle, une adresse de 256 caractères', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielle, adresse: 'a'.repeat(256) }), 'refus.etablissements.adresse_invalide'],
  ['établissement : en diffusion partielle, le territoire est celui de la commune du répertoire', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielleDeSaintMartin, adresse: '1 rue de Hollande', code_postal: '97150' }), 'permis', {
    verifier: territoireAttendu('saint_martin'),
  }],
  ...[
    ['sans voie', { code_postal: '69002' }],
    ['à la voie vide', { adresse: '', code_postal: '69002' }],
    ['à la voie faite d\'espaces', { adresse: '   ', code_postal: '69002' }],
    ['sans code postal', { adresse: '3 place Bellecour' }],
    ['au code postal vide', { adresse: '3 place Bellecour', code_postal: '' }],
    ['au code postal fait d\'espaces', { adresse: '3 place Bellecour', code_postal: '     ' }],
    ['sans voie ni code postal, avec un complément', { complement_adresse: 'Bâtiment B' }],
    ['sans rien de tapé', {}],
  ].map(([titre, adresse]) => [
    `établissement : en diffusion partielle, ${titre}`, 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielle, ...adresse }),
    'refus.etablissements.etablissements_adresse_en_diffusion_partielle',
  ]),
  ['établissement : en diffusion partielle à Saint-Martin, sans voie', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielleDeSaintMartin, code_postal: '97150' }),
    'refus.etablissements.etablissements_adresse_en_diffusion_partielle'],
  ['établissement : en diffusion partielle, la voie et le code postal sans complément', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.partielle, adresse: '3 place Bellecour', code_postal: '69002' }), 'permis', {
    verifier: (plateau, reponse) => {
      const etablissement = cree(plateau, reponse);
      assert.deepEqual([etablissement.adresse, etablissement.complement_adresse, etablissement.code_postal], ['3 place Bellecour', null, '69002']);
    },
  }],
  ['établissement : code de commune de Corse', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.communeDeCorse }), 'permis', { verifier: territoireAttendu('corse') }],
  ['établissement : code postal de Corse', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.postalDeCorse }), 'permis', { verifier: territoireAttendu('corse') }],
  ['établissement : Monaco', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.monaco }), 'refus.etablissements.territoire_hors_de_piliqi'],
  ['établissement : Nouvelle-Calédonie', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.nouvelleCaledonie }), 'refus.etablissements.territoire_hors_de_piliqi'],
  ['établissement : commune de Polynésie', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.polynesie }), 'refus.etablissements.territoire_hors_de_piliqi'],
  ['établissement : Saint-Martin', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.saintMartin }), 'permis', { verifier: territoireAttendu('saint_martin') }],
  ['établissement : Saint-Barthélemy', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.saintBarthelemy }), 'permis', { verifier: territoireAttendu('saint_barthelemy') }],
  ['établissement : Saint-Pierre-et-Miquelon', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.saintPierreEtMiquelon }), 'permis', { verifier: territoireAttendu('saint_pierre_et_miquelon') }],
  ['établissement : commune de Saint-Martin, code postal de Guadeloupe', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.communeDeSaintMartin }), 'permis', { verifier: territoireAttendu('saint_martin') }],
  ['établissement : Guadeloupe', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.guadeloupe }), 'permis', { verifier: territoireAttendu('guadeloupe') }],
  ['établissement : Martinique, sans avertissement', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.martinique }), 'permis', { verifier: territoireAttendu('martinique') }],
  ['établissement : La Réunion', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.reunion }), 'permis', { verifier: territoireAttendu('reunion') }],
  ['établissement : Guyane, octroi de mer non calculé', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.guyane }), 'permis', { verifier: territoireAttendu('guyane', true) }],
  ['établissement : Mayotte, octroi de mer non calculé', 'P@societe', 'etablissement.creer', () => creation({ siret: REPERTOIRE.mayotte }), 'permis', { verifier: territoireAttendu('mayotte', true) }],
  ['établissement : objets d\'occasion sans revente d\'articles', 'P@societe', 'etablissement.creer', () => creation({ activites: { objets_occasion: true } }), 'refus.etablissements.etablissements_occasion_avec_articles'],
  ['établissement : objets d\'occasion avec revente d\'articles', 'P@societe', 'etablissement.creer', () => creation({ activites: { objets_occasion: true, revente_articles: true } }), 'permis'],
  ['établissement : « Je vends moi-même ici » à la création', 'P@societe', 'etablissement.creer', () => creation({ proprietaire_vend: true, mot_de_passe: motDePasse('pA') }), 'permis', {
    verifier: (plateau, reponse) => assert.equal(un(plateau, 'etablissements', plateau.idDe('etablissements', reponse.resultat.uuid)).proprietaire_vend, true),
  }],
  ['établissement : « Je vends moi-même ici » sans le mot de passe', 'P@societe', 'etablissement.creer', () => creation({ proprietaire_vend: true }), 'refus.mot_de_passe.incorrect'],
  ['établissement : par un administrateur sans l\'accès à tous', 'AS@societe', 'etablissement.creer', () => creation(), 'refus.autorisation:acces_a_tous_les_etablissements', {
    avant: (uuids) => [['P@societe', 'autorisations.cocher', { compte: uuids.adminSelA, etablissement: uuids.A1, autorisations: ['livre_police.inscrire'], autorisations_societe: ['societe.etablissements.gerer'] }]],
  }],
  ['établissement : société qui n\'est plus active', 'P@societe', 'etablissement.creer', () => creation(), 'refus.societe.pas_active', { avant: () => [ecrireDirectement('societes', 'A', { statut: 'suspendue' })] }],

  /* Établissements : paramètres. L'adresse est celle du répertoire Sirene ; elle ne se tape qu'en diffusion partielle. */
  ...CHAMPS_DE_L_ADRESSE.flatMap(([champ, valeur]) => ['R@A1', 'P@A1', 'P@societe'].map((session) => [
    `paramètres : ${champ} du répertoire Sirene, par ${session}`, session, 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, [champ]: valeur }),
    'refus.etablissements.adresse_du_repertoire',
  ])),
  ['paramètres : adresse de 255 caractères, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), adresse: 'a'.repeat(255) }), 'permis', {
    avant: creerA3EnDiffusionPartielle,
    verifier: (plateau) => assert.equal(lire(plateau, 'etablissements', { code: 'A3' })[0].adresse, 'a'.repeat(255)),
  }],
  ['paramètres : adresse de 256 caractères, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), adresse: 'a'.repeat(256) }), 'refus.etablissements.adresse_invalide',
    { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : complément d\'adresse de 256 caractères, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), complement_adresse: 'a'.repeat(256) }),
    'refus.etablissements.adresse_invalide', { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : ville vide, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), ville: ' ' }), 'refus.etablissements.commune_du_repertoire',
    { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : code de commune invalide, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), code_commune: '2C001' }), 'refus.etablissements.commune_du_repertoire',
    { avant: creerA3EnDiffusionPartielle }],
  ...[['code_commune', '69382'], ['ville', 'Lyon 2e']].flatMap(([champ, valeur]) => ['P@societe', 'AT@societe'].map((session) => [
    `paramètres : ${champ} du répertoire Sirene, en diffusion partielle, par ${session}`, session, 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), [champ]: valeur }),
    'refus.etablissements.commune_du_repertoire', { avant: creerA3EnDiffusionPartielle },
  ])),
  ['paramètres : la même ville, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), adresse: '4 rue Neuve', ville: 'Lyon' }),
    'refus.etablissements.commune_du_repertoire', { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : voie, complément et code postal, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({
    etablissement: uuidDuCode(plateau, 'A3'), adresse: '4 rue Neuve', complement_adresse: 'Escalier C', code_postal: '69002',
  }), 'permis', {
    avant: creerA3EnDiffusionPartielle,
    verifier: (plateau, reponse) => {
      const etablissement = lire(plateau, 'etablissements', { code: 'A3' })[0];
      assert.deepEqual([etablissement.adresse, etablissement.complement_adresse, etablissement.code_postal, etablissement.code_commune, etablissement.ville, etablissement.territoire],
        ['4 rue Neuve', 'Escalier C', '69002', '69381', 'Lyon', 'metropole']);
      assert.deepEqual(reponse.resultat.champs_changes, ['adresse', 'code_postal', 'complement_adresse']);
    },
  }],
  ['paramètres : voie, complément et code postal, en diffusion partielle, par l\'administrateur de tous les établissements', 'AT@societe', 'etablissement.modifier', (uuids, plateau) => ({
    etablissement: uuidDuCode(plateau, 'A3'), adresse: '4 rue Neuve', complement_adresse: null, code_postal: '13001',
  }), 'permis', {
    avant: creerA3EnDiffusionPartielle,
    verifier: (plateau) => {
      const etablissement = lire(plateau, 'etablissements', { code: 'A3' })[0];
      assert.deepEqual([etablissement.adresse, etablissement.code_postal, etablissement.code_commune, etablissement.ville], ['4 rue Neuve', '13001', '69381', 'Lyon']);
    },
  }],
  ['paramètres : voie d\'un établissement en diffusion partielle, par un administrateur d\'une sélection où il n\'est pas', 'AS@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), adresse: '4 rue Neuve' }),
    'page.introuvable', { avant: (uuids) => [...creerA3EnDiffusionPartielle(), GERER_PAR_AS(uuids)] }],
  ['paramètres : voie d\'un établissement en diffusion partielle, par le responsable d\'un autre établissement', 'R@A1', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), adresse: '4 rue Neuve' }),
    'page.introuvable', { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : voie d\'un établissement en diffusion partielle, par le propriétaire d\'une autre société', 'PV@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), adresse: '4 rue Neuve' }),
    'page.introuvable', { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : voie d\'un établissement en diffusion partielle, par l\'expert-comptable de la société', 'EC@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), adresse: '4 rue Neuve' }),
    'page.introuvable', { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : e-mail invalide', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, email: 'pas-une-adresse' }), 'refus.etablissements.email_invalide'],
  ['paramètres : e-mail valide', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, email: 'Contact@Exemple.fr' }), 'permis', {
    verifier: (plateau) => assert.equal(un(plateau, 'etablissements', plateau.ids.A1).email, 'contact@exemple.fr'),
  }],
  ['paramètres : téléphone de 5 caractères', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, telephone: '12345' }), 'refus.etablissements.telephone_invalide'],
  ['paramètres : téléphone de 6 caractères', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, telephone: '123456' }), 'permis'],
  ['paramètres : téléphone avec des lettres', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, telephone: '01 23 AB 45' }), 'refus.etablissements.telephone_invalide'],
  ['paramètres : téléphone international', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, telephone: '+33 1 23 45 67 89' }), 'permis'],
  ['paramètres : délai de paiement de -1 jour', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delai_paiement_jours: -1 }), 'refus.etablissements.delai_de_paiement'],
  ['paramètres : délai de paiement de 0 jour', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delai_paiement_jours: 0 }), 'permis'],
  ['paramètres : délai de paiement de 60 jours', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delai_paiement_jours: 60 }), 'permis'],
  ['paramètres : délai de paiement de 61 jours', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delai_paiement_jours: 61 }), 'refus.etablissements.delai_de_paiement'],
  ['paramètres : délai de paiement non entier', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delai_paiement_jours: 1.5 }), 'refus.etablissements.delai_de_paiement'],
  ['paramètres : aucun délai de relance', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delais_relance: [] }), 'refus.etablissements.delais_de_relance'],
  ['paramètres : relance à 0 jour', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delais_relance: [0] }), 'refus.etablissements.delais_de_relance'],
  ['paramètres : relance à 1 jour', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delais_relance: [1] }), 'permis'],
  ['paramètres : relance à 365 jours', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delais_relance: [365] }), 'permis'],
  ['paramètres : relance à 366 jours', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delais_relance: [366] }), 'refus.etablissements.delais_de_relance'],
  ['paramètres : deux relances le même jour', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delais_relance: [10, 10] }), 'refus.etablissements.delais_de_relance'],
  ['paramètres : cinq relances', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delais_relance: [1, 2, 3, 4, 5] }), 'permis'],
  ['paramètres : six relances', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, delais_relance: [1, 2, 3, 4, 5, 6] }), 'refus.etablissements.delais_de_relance'],
  ['paramètres : mention vide', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, mention_escompte: '' }), 'refus.etablissements.mention_obligatoire'],
  ['paramètres : mention de 500 caractères', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, mention_penalites_retard: 'm'.repeat(500) }), 'permis'],
  ['paramètres : mention de 501 caractères', 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, mention_indemnite_recouvrement: 'm'.repeat(501) }), 'refus.etablissements.mention_obligatoire'],
  ['paramètres : code postal invalide, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), code_postal: 'abcde' }),
    'refus.etablissements.code_postal_invalide', { avant: creerA3EnDiffusionPartielle }],
  ...[
    ['la voie effacée', { adresse: '' }],
    ['la voie à null', { adresse: null }],
    ['la voie faite d\'espaces', { adresse: '   ' }],
    ['le code postal effacé', { code_postal: '' }],
    ['le code postal à null', { code_postal: null }],
    ['la voie et le code postal effacés, le complément tapé', { adresse: '', code_postal: '', complement_adresse: 'Escalier C' }],
  ].flatMap(([titre, champs]) => ['P@societe', 'AT@societe'].map((session) => [
    `paramètres : ${titre}, en diffusion partielle, par ${session}`, session, 'etablissement.modifier',
    (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), ...champs }), 'refus.etablissements.etablissements_adresse_en_diffusion_partielle', { avant: creerA3EnDiffusionPartielle },
  ])),
  ['paramètres : le complément effacé, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), complement_adresse: '' }), 'permis', {
    avant: () => [['P@societe', 'etablissement.creer', creation({ siret: REPERTOIRE.partielle, adresse: '3 place Bellecour', complement_adresse: 'Au fond de la cour', code_postal: '69001' })]],
    verifier: (plateau) => {
      const etablissement = lire(plateau, 'etablissements', { code: 'A3' })[0];
      assert.deepEqual([etablissement.adresse, etablissement.complement_adresse, etablissement.code_postal], ['3 place Bellecour', null, '69001']);
    },
  }],
  ['paramètres : déménagement dans le même territoire, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({
    etablissement: uuidDuCode(plateau, 'A3'), adresse: '2 quai du Port', code_postal: '13001', code_commune: '13201', ville: 'Marseille',
  }), 'refus.etablissements.commune_du_repertoire', {
    avant: creerA3EnDiffusionPartielle,
    verifier: (plateau) => {
      const etablissement = lire(plateau, 'etablissements', { code: 'A3' })[0];
      assert.deepEqual([etablissement.adresse, etablissement.code_postal, etablissement.code_commune, etablissement.ville, etablissement.territoire],
        ['3 place Bellecour', '69001', '69381', 'Lyon', 'metropole'], 'la commune et la ville ne changent qu\'avec le SIRET, la voie gardée');
    },
  }],
  ['paramètres : un code postal d\'un autre territoire que la commune gardée, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), code_postal: '97150' }),
    'refus.etablissements.commune_et_code_postal', { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : une commune d\'un autre territoire que le code postal gardé, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), code_commune: '97801' }),
    'refus.etablissements.commune_du_repertoire', { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : un code postal de Corse pour la commune de métropole gardée, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), code_postal: '20000' }),
    'refus.etablissements.commune_et_code_postal', { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : un code postal de Saint-Martin pour la commune de Saint-Martin gardée, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), code_postal: '97150' }), 'permis', {
    avant: creerA3EnDiffusionPartielleASaintMartin,
    verifier: (plateau) => assert.deepEqual([lire(plateau, 'etablissements', { code: 'A3' })[0].code_postal, lire(plateau, 'etablissements', { code: 'A3' })[0].territoire], ['97150', 'saint_martin']),
  }],
  ['paramètres : un code postal de Guadeloupe pour la commune de Saint-Martin gardée, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), code_postal: '97100' }),
    'refus.etablissements.commune_et_code_postal', { avant: creerA3EnDiffusionPartielleASaintMartin }],
  ['paramètres : déménagement dans un autre territoire, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), code_postal: '97150', code_commune: '97801' }),
    'refus.etablissements.commune_du_repertoire', { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : déménagement en Corse, en diffusion partielle', 'P@societe', 'etablissement.modifier', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A3'), code_postal: '20000', code_commune: '2A004' }),
    'refus.etablissements.commune_du_repertoire', { avant: creerA3EnDiffusionPartielle }],
  ['paramètres : le nom, depuis le panneau', 'R@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, nom: 'Nouveau nom' }), 'refus.autorisation:societe.etablissements.gerer'],
  ['paramètres : le nom et le code, depuis l\'espace de la société', 'P@societe', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, nom: 'Nouveau nom', code: 'n1' }), 'permis', {
    verifier: (plateau, reponse) => {
      assert.deepEqual(reponse.resultat.champs_changes, ['code', 'nom']);
      assert.equal(un(plateau, 'etablissements', plateau.ids.A1).code, 'N1');
    },
  }],
  ['paramètres : le code d\'un autre établissement', 'P@societe', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, code: 'A2' }), 'refus.etablissements.etablissements_societe_id_code_unique'],
  ['paramètres : établissement fermé', 'P@societe', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A2, ville: 'Lyon' }), 'refus.etablissements.ferme', { avant: (uuids) => [fermerA2(uuids)] }],

  /* Établissements : activités, « Je vends moi-même ici », fermeture */
  ['activités : objets d\'occasion sans revente d\'articles', 'P@societe', 'etablissement.activites', (uuids) => ({ etablissement: uuids.A2, activites: { objets_occasion: true } }), 'refus.etablissements.etablissements_occasion_avec_articles'],
  ['activités : établissement fermé', 'P@societe', 'etablissement.activites', (uuids) => ({ etablissement: uuids.A2, activites: { restauration: true } }), 'refus.etablissements.ferme', { avant: (uuids) => [fermerA2(uuids)] }],
  ['activités : décocher les objets d\'occasion retire le livre de police', 'P@societe', 'etablissement.activites', (uuids) => ({ etablissement: uuids.A1, activites: { revente_articles: true } }), 'permis', {
    verifier: (plateau, reponse) => {
      assert.equal(reponse.resultat.autorisations_retirees, 1);
      assert.equal(lire(plateau, 'autorisations_affectations', { affectation_id: plateau.ids.affAdminSelA }).length, 0);
    },
  }],
  ['activités : décocher la revente retire les cases d\'articles', 'P@societe', 'etablissement.activites', (uuids) => ({ etablissement: uuids.A1, activites: {} }), 'permis', {
    verifier: (plateau) => {
      assert.deepEqual(lire(plateau, 'autorisations_affectations', { affectation_id: plateau.ids.affVendA1 }).map((ligne) => ligne.autorisation), ['client.view']);
      assert.deepEqual(lire(plateau, 'autorisations_affectations', { affectation_id: plateau.ids.affAdminTousA }).map((ligne) => ligne.autorisation), ['client.view']);
    },
  }],
  ['je vends : cocher dans un établissement fermé', 'P@societe', 'etablissement.proprietaire_vend', (uuids) => ({ etablissement: uuids.A2, coche: true, mot_de_passe: motDePasse('pA') }), 'refus.etablissements.ferme', { avant: (uuids) => [fermerA2(uuids)] }],
  ['je vends : décocher dans un établissement fermé', 'P@societe', 'etablissement.proprietaire_vend', (uuids) => ({ etablissement: uuids.A2, coche: false, mot_de_passe: motDePasse('pA') }), 'permis', {
    avant: (uuids) => [fermerA2(uuids)],
    verifier: (plateau, reponse) => assert.equal(reponse.confirmation.cle_message, 'confirmation.etablissement.proprietaire_vend.decoche'),
  }],
  ['fermeture : deux fois', 'P@societe', 'etablissement.fermer', (uuids) => ({ etablissement: uuids.A2, motif: 'cessation', mot_de_passe: motDePasse('pA') }), 'refus.etablissements.deja_ferme', { avant: (uuids) => [fermerA2(uuids)] }],
  ['fermeture : la période d\'activité ouverte se ferme', 'P@societe', 'etablissement.fermer', (uuids) => ({ etablissement: uuids.A1, motif: 'cessation', mot_de_passe: motDePasse('pA') }), 'permis', {
    verifier: (plateau) => {
      const periode = un(plateau, 'periodes_activite', plateau.ids.periodeA1);
      assert.equal(periode.fin, plateau.horloge.instant);
      assert.equal(periode.motif_fin, 'cessation');
    },
  }],
  ['réouverture : un établissement ouvert', 'P@societe', 'etablissement.rouvrir', (uuids) => ({ etablissement: uuids.A1, mot_de_passe: motDePasse('pA') }), 'refus.etablissements.pas_ferme'],
  ['réouverture : un établissement cédé', 'P@societe', 'etablissement.rouvrir', (uuids) => ({ etablissement: uuids.A2, mot_de_passe: motDePasse('pA') }), 'refus.etablissements.ne_se_rouvre_pas',
    { avant: () => [ecrireDirectement('etablissements', 'A2', { statut: 'ferme', motif_fermeture: 'cession' })] }],
  ['réouverture : société qui n\'est plus active', 'P@societe', 'etablissement.rouvrir', (uuids) => ({ etablissement: uuids.A2, mot_de_passe: motDePasse('pA') }), 'refus.societe.pas_active',
    { avant: (uuids) => [fermerA2(uuids), ecrireDirectement('societes', 'A', { statut: 'suspendue' })] }],
  ['réouverture : SIRET fermé au répertoire Sirene', 'P@societe', 'etablissement.rouvrir', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A8'), mot_de_passe: motDePasse('pA') }),
    'refus.etablissements.siret_ferme_au_repertoire', { avant: () => [fermeAuSiret('A8', REPERTOIRE.ferme)] }],
  ['réouverture : SIRET inconnu au répertoire Sirene', 'P@societe', 'etablissement.rouvrir', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A9'), mot_de_passe: motDePasse('pA') }),
    'refus.etablissements.siret_inconnu_au_repertoire', { avant: () => [fermeAuSiret('A9', REPERTOIRE.inconnu)] }],
  ['réouverture : SIRET fermé au répertoire Sirene, par l\'administrateur de tous les établissements', 'AT@societe', 'etablissement.rouvrir', (uuids, plateau) => ({ etablissement: uuidDuCode(plateau, 'A8'), mot_de_passe: motDePasse('adminTousA') }),
    'refus.etablissements.siret_ferme_au_repertoire', { avant: () => [fermeAuSiret('A8', REPERTOIRE.ferme)] }],
  ['réouverture : l\'établissement est revérifié au répertoire Sirene', 'P@societe', 'etablissement.rouvrir', (uuids) => ({ etablissement: uuids.A2, mot_de_passe: motDePasse('pA') }), 'permis', {
    avant: (uuids) => [fermerA2(uuids)],
    verifier: (plateau) => {
      const etablissement = un(plateau, 'etablissements', plateau.ids.A2);
      assert.deepEqual([etablissement.statut, etablissement.motif_fermeture, etablissement.etablissement_verifie_le], ['actif', null, plateau.horloge.instant]);
    },
  }],
  ['réouverture : un établissement d\'une autre société', 'PV@societe', 'etablissement.rouvrir', (uuids) => ({ etablissement: uuids.A2, mot_de_passe: motDePasse('pB') }), 'page.introuvable',
    { avant: (uuids) => [fermerA2(uuids)] }],

  /* Société suspendue, résiliée ou révoquée : ses établissements en lecture seule ; elle les ferme ; son équipe se gère */
  ...['suspendue', 'resiliee', 'revoquee'].flatMap((statut) => [
    [`société ${statut} : les paramètres, dans l'espace de la société`, 'P@societe', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, email: 'contact@exemple.fr' }),
      'refus.societe.pas_active', { avant: () => [societeA(statut)] }],
    [`société ${statut} : les paramètres, dans le panneau`, 'P@A1', 'etablissement.modifier', (uuids) => ({ etablissement: uuids.A1, telephone: '0102030405' }),
      'refus.societe.pas_active', { avant: () => [societeA(statut)] }],
    [`société ${statut} : les activités`, 'P@societe', 'etablissement.activites', (uuids) => ({ etablissement: uuids.A2, activites: { restauration: true } }),
      'refus.societe.pas_active', { avant: () => [societeA(statut)] }],
    [`société ${statut} : « Je vends moi-même ici » ne se coche pas`, 'P@societe', 'etablissement.proprietaire_vend', (uuids) => ({ etablissement: uuids.A1, coche: true, mot_de_passe: motDePasse('pA') }),
      'refus.societe.pas_active', { avant: () => [societeA(statut)] }],
    [`société ${statut} : « Je vends moi-même ici » ne se décoche pas`, 'P@societe', 'etablissement.proprietaire_vend', (uuids) => ({ etablissement: uuids.A1, coche: false, mot_de_passe: motDePasse('pA') }),
      'refus.societe.pas_active', { avant: (uuids) => [['P@societe', 'etablissement.proprietaire_vend', { etablissement: uuids.A1, coche: true, mot_de_passe: motDePasse('pA') }], societeA(statut)] }],
    [`société ${statut} : un établissement se crée`, 'P@societe', 'etablissement.creer', () => creation(), 'refus.societe.pas_active', { avant: () => [societeA(statut)] }],
    [`société ${statut} : un établissement se rouvre`, 'P@societe', 'etablissement.rouvrir', (uuids) => ({ etablissement: uuids.A2, mot_de_passe: motDePasse('pA') }),
      'refus.societe.pas_active', { avant: (uuids) => [fermerA2(uuids), societeA(statut)] }],
    [`société ${statut} : un établissement se ferme`, 'P@societe', 'etablissement.fermer', (uuids) => ({ etablissement: uuids.A2, motif: 'cessation', mot_de_passe: motDePasse('pA') }), 'permis', {
      avant: () => [societeA(statut)],
      verifier: (plateau) => assert.equal(un(plateau, 'etablissements', plateau.ids.A2).statut, 'ferme'),
    }],
    [`société ${statut} : son équipe se gère, un compte se crée`, 'P@societe', 'compte.creer', (uuids) => ({ role: 'vendeur', etablissement: uuids.A1, nom: 'Nina Nouvelle' }), 'permis',
      { options: { jeton: JETON }, avant: () => [societeA(statut)] }],
    [`société ${statut} : son équipe se gère, un compte se suspend`, 'R@A1', 'compte.suspendre', (uuids) => ({ compte: uuids.obsA1 }), 'permis', { avant: () => [societeA(statut)] }],
  ]),

  /* Ce que les gestes écrivent : la société de la session, l'établissement lu dans sa portée et le compte connecté,
     jamais une valeur de la demande (cahier/6, clés « référence lue ») */
  ['écrit : un établissement créé, dans la société de la session, avec sa réservation de SIRET et sa période ouverte par son auteur', 'AT@societe', 'etablissement.creer', () => creation(), 'permis', {
    avant: () => [societeAValidee],
    verifier: (plateau, reponse) => {
      const etablissement = un(plateau, 'etablissements', plateau.idDe('etablissements', reponse.resultat.uuid));
      assert.equal(etablissement.societe_id, plateau.ids.A);
      assert.deepEqual(lire(plateau, 'sirets_etablissements', { etablissement_id: etablissement.id }).map((ligne) => [ligne.societe_id, ligne.siret]), [[plateau.ids.A, SIRET_A3]]);
      assert.deepEqual(lire(plateau, 'periodes_activite', { etablissement_id: etablissement.id }).map((ligne) => [ligne.societe_id, ligne.ouverte_par, ligne.ouverte_par_nom, ligne.fin]),
        [[plateau.ids.A, plateau.ids.adminTousA, un(plateau, 'users', plateau.ids.adminTousA).name, null]]);
    },
  }],
  ['écrit : une fermeture ferme la période au nom de son auteur', 'AT@societe', 'etablissement.fermer', (uuids) => ({ etablissement: uuids.A1, motif: 'temporaire', mot_de_passe: motDePasse('adminTousA') }), 'permis', {
    verifier: (plateau) => {
      const periode = un(plateau, 'periodes_activite', plateau.ids.periodeA1);
      assert.deepEqual([periode.societe_id, periode.fermee_par, periode.fermee_par_nom, periode.fin],
        [plateau.ids.A, plateau.ids.adminTousA, un(plateau, 'users', plateau.ids.adminTousA).name, plateau.horloge.instant]);
    },
  }],
  ['écrit : une réouverture ouvre la période au nom de son auteur', 'AT@societe', 'etablissement.rouvrir', (uuids) => ({ etablissement: uuids.A1, mot_de_passe: motDePasse('adminTousA') }), 'permis', {
    avant: (uuids) => [societeAValidee, ['P@societe', 'etablissement.fermer', { etablissement: uuids.A1, motif: 'temporaire', mot_de_passe: motDePasse('pA') }]],
    verifier: (plateau) => {
      assert.equal(un(plateau, 'periodes_activite', plateau.ids.periodeA1).fermee_par, plateau.ids.pA);
      assert.deepEqual(lire(plateau, 'periodes_activite', (ligne) => ligne.etablissement_id === plateau.ids.A1 && ligne.fin === null).map((ligne) => [ligne.societe_id, ligne.ouverte_par, ligne.ouverte_par_nom]),
        [[plateau.ids.A, plateau.ids.adminTousA, un(plateau, 'users', plateau.ids.adminTousA).name]]);
    },
  }],
  ['écrit : un compte créé, son identifiant et son affectation, dans la société de la session, au nom de leur auteur', 'R@A1', 'compte.creer', (uuids) => ({ role: 'vendeur', etablissement: uuids.A1, nom: 'Nina Nouvelle' }), 'permis', {
    options: { jeton: JETON },
    verifier: (plateau, reponse) => {
      const compteId = plateau.idDe('users', reponse.resultat.uuid);
      const compte = un(plateau, 'users', compteId);
      assert.deepEqual([compte.societe_id, compte.cree_par], [plateau.ids.A, plateau.ids.respA1]);
      assert.deepEqual(lire(plateau, 'identifiants', { user_id: compteId }).map((ligne) => [ligne.societe_id, ligne.etablissement_id]), [[plateau.ids.A, plateau.ids.A1]]);
      assert.deepEqual(lire(plateau, 'affectations', { user_id: compteId }).map((ligne) => [ligne.societe_id, ligne.etablissement_id, ligne.role, ligne.nomme_par]),
        [[plateau.ids.A, plateau.ids.A1, 'vendeur', plateau.ids.respA1]]);
    },
  }],
  ['écrit : un administrateur créé, avec ses affectations et ses autorisations de société, dans la société de la session, au nom de son auteur', 'P@societe', 'administrateur.creer',
    () => ({ nom: 'Ada Admin', tous: true, autorisations_societe: ['societe.etablissements.gerer', 'societe.parametres.gerer'] }), 'permis', {
      options: { jeton: JETON },
      verifier: (plateau, reponse) => {
        const compteId = plateau.idDe('users', reponse.resultat.uuid);
        const compte = un(plateau, 'users', compteId);
        assert.deepEqual([compte.societe_id, compte.cree_par], [plateau.ids.A, plateau.ids.pA]);
        assert.deepEqual(lire(plateau, 'identifiants', { user_id: compteId }).map((ligne) => [ligne.societe_id, ligne.etablissement_id]), [[plateau.ids.A, null]]);
        assert.deepEqual(lire(plateau, 'affectations', { user_id: compteId }).map((ligne) => [ligne.societe_id, ligne.etablissement_id, ligne.role, ligne.nomme_par]),
          [[plateau.ids.A, null, null, plateau.ids.pA]]);
        assert.deepEqual(lire(plateau, 'autorisations_societe', { user_id: compteId }).map((ligne) => [ligne.societe_id, ligne.autorisation]).sort(),
          [[plateau.ids.A, 'societe.etablissements.gerer'], [plateau.ids.A, 'societe.parametres.gerer']]);
      },
    }],
  ['écrit : un accès redonné au nom de son auteur', 'R@A1', 'compte.redonner_acces', (uuids) => ({ compte: uuids.obsA1, present: false }), 'permis', {
    verifier: (plateau) => {
      const compte = un(plateau, 'users', plateau.ids.obsA1);
      assert.deepEqual([compte.societe_id, compte.acces_redonne_par], [plateau.ids.A, plateau.ids.respA1]);
    },
  }],

  /* Notifications */
  ['notification : absente', 'P@societe', 'notification.lue', () => ({ notification: uuidFictif(4) }), 'page.introuvable'],
  ['notification : celle du propriétaire d\'une autre société', 'P@societe', 'notification.lue', (uuids, plateau) => ({ notification: lire(plateau, 'notifications', { notifiable_id: plateau.ids.pB })[0].id }),
    'page.introuvable', { avant: (uuids) => [['public', 'connexion.demonstration', { compte: uuids.vendB1 }]] }],
  ['notification : forgée d\'un autre type', 'P@societe', 'notification.lue', (uuids) => ({ notification: uuids.pA }), 'page.introuvable'],
  ['notification : lue, puis relue', 'P@societe', 'notification.lue', () => ({ notification: uuidFictif(3) }), 'permis', {
    avant: () => [['P@societe', 'notification.lue', { notification: uuidFictif(3) }]],
    verifier: (plateau) => assert.equal(un(plateau, 'notifications', uuidFictif(3)).read_at, plateau.horloge.instant),
  }],
];

/** Vérifie le territoire écrit, et l'avertissement de l'octroi de mer en Guyane et à Mayotte seulement. */
function territoireAttendu(territoire, avertissement = false) {
  return (plateau, reponse) => {
    assert.equal(un(plateau, 'etablissements', plateau.idDe('etablissements', reponse.resultat.uuid)).territoire, territoire);
    assert.deepEqual(reponse.resultat.avertissements, avertissement ? [{ cle_message: 'avertissement.etablissements.octroi_de_mer_non_calcule', parametres: {} }] : []);
    reponse.resultat.avertissements.forEach((message) => verifierLeTexte(plateau.texte(message)));
  };
}

SCENARIOS.forEach(([nom, session, geste, donnees, attendu, { avant = () => [], options = {}, verifier = null } = {}]) => {
  test(`scénario : ${nom}`, async () => {
    const plateau = await ouvrirUnePage();
    await preparer(plateau, avant(plateau.uuids));
    plateau.connecter(session);
    const photo = plateau.photo();
    const reponse = await plateau.appeler(geste, donnees(plateau.uuids, plateau), options);
    verifierLaReponse(plateau, reponse, attendu, photo);
    if (verifier !== null) {
      verifier(plateau, reponse);
      assert.deepEqual(plateau.consignes, []);
    }
  });
});

/* ---------- Les saisies forgées hors des listes du code (cahier/6, « valeur du code ») ---------- */

/** Une demande forgée : refus.base.structure, rien d'écrit, son seul détail à la console. */
async function verifierLaSaisieForgee(plateau, geste, donnees, detail, options = {}) {
  const photo = plateau.photo();
  const deja = plateau.consignes.length;
  const reponse = await plateau.appeler(geste, donnees, options);
  assert.equal(reponse.ok, false, JSON.stringify(reponse));
  assert.deepEqual(simple(reponse.refus), { cle_message: 'refus.base.structure', parametres: {}, regle: null });
  assert.equal(plateau.photo(), photo, 'rien n\'est écrit');
  verifierLeTexte(plateau.texte(reponse.refus));
  const nouvelles = plateau.consignes.slice(deja).map((elements) => simple(elements));
  assert.equal(nouvelles.length, 1, JSON.stringify(nouvelles));
  assert.match(nouvelles[0][1].message, detail);
}

test('saisie forgée : un motif de fermeture hors de la liste rend refus.base.structure, rien d\'écrit, le détail à la console', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  for (const motif of ['cession', 'autre', 'TEMPORAIRE', '']) {
    await verifierLaSaisieForgee(plateau, 'etablissement.fermer', { etablissement: plateau.uuids.A2, motif, mot_de_passe: motDePasse('pA') }, /etablissement\.fermer : motif inconnu/u);
  }
});

test('saisie forgée : une case hors du référentiel rend refus.base.structure, rien d\'écrit, le détail à la console', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const { uuids } = plateau;
  await verifierLaSaisieForgee(plateau, 'autorisations.cocher', { compte: uuids.vendA1, autorisations: ['client.view', 'produit.view', 'case.inventee'] }, /case inconnue : case\.inventee/u);
  await verifierLaSaisieForgee(plateau, 'autorisations.cocher', { compte: uuids.adminTousA, autorisations: ['client.view', 'case.inventee'] }, /case inconnue : case\.inventee/u);
  await verifierLaSaisieForgee(plateau, 'administrateur.creer', { nom: 'Ada Admin', tous: true, autorisations: ['case.inventee'] }, /case inconnue : case\.inventee/u, { jeton: JETON });
});

test('saisie forgée : une autorisation de société hors du référentiel rend refus.base.structure, rien d\'écrit, le détail à la console', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const { uuids } = plateau;
  await verifierLaSaisieForgee(plateau, 'administrateur.creer', { nom: 'Ada Admin', tous: true, autorisations_societe: ['societe.inventee'] }, /case de société inconnue : societe\.inventee/u, { jeton: JETON });
  await verifierLaSaisieForgee(plateau, 'autorisations.cocher', { compte: uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: ['societe.inventee'] },
    /case de société inconnue : societe\.inventee/u);
});

/** Une entrée du répertoire Sirene que l'écran forgerait pour le SIRET donné (D5 du second contrôle). */
const entreeForgee = (siret, diffusionPartielle) => ({
  siret, categorie_juridique: '5710', enseigne: null, nom_commercial: null, adresse: '1 rue Inventée', complement_adresse: null, code_postal: '97150', code_commune: '97801', ville: 'Marigot',
  code_activite: '69.20Y', nomenclature_activite: 'naf_2025', etat: 'actif', diffusion_partielle: diffusionPartielle,
});

test('saisie forgée : à la création d\'un établissement, un champ que donne le répertoire Sirene rend refus.base.structure, rien d\'écrit, le détail à la console', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const lectures = plateau.page.Services.insee.lectures();
  const forges = {
    code_commune: '97801', ville: 'Marigot', territoire: 'saint_martin', pays: 'MF', diffusion_partielle: true,
    code_activite: '69.20Y', nomenclature_activite: 'naf_2025', etablissement_verifie_le: '2026-01-01T00:00:00.000Z', etat: 'actif', enseigne: 'ENSEIGNE INVENTÉE',
    nom_commercial: 'NOM COMMERCIAL INVENTÉ', categorie_juridique: '1000',
  };
  for (const [champ, valeur] of Object.entries(forges)) {
    for (const siret of [SIRET_A3, REPERTOIRE.partielle]) {
      await verifierLaSaisieForgee(plateau, 'etablissement.creer', { ...creation({ siret }), [champ]: valeur }, new RegExp(`^champ inconnu : ${champ}$`, 'u'));
    }
  }
  assert.equal(plateau.page.Services.insee.lectures(), lectures, 'une saisie forgée se refuse avant toute lecture du répertoire');
});

test('saisie forgée : une entrée du répertoire Sirene envoyée par l\'écran rend refus.base.structure, rien d\'écrit, le détail à la console, le répertoire jamais lu (D5)', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const lectures = plateau.page.Services.insee.lectures();
  const cas = [
    { ...creation(), repertoire: entreeForgee(SIRET_A3, true) },
    { ...creation({ siret: REPERTOIRE.inconnu }), repertoire: entreeForgee(REPERTOIRE.inconnu, false) },
    { ...creation({ siret: REPERTOIRE.ferme }), repertoire: entreeForgee(REPERTOIRE.ferme, false) },
    { ...creation({ siret: REPERTOIRE.partielle }), repertoire: entreeForgee(REPERTOIRE.partielle, false) },
    { ...creation(), repertoire: null },
    { ...creation(), repertoire: undefined },
  ];
  for (const donnees of cas) {
    await verifierLaSaisieForgee(plateau, 'etablissement.creer', donnees, /^champ inconnu : repertoire$/u);
  }
  assert.equal(plateau.page.Services.insee.lectures(), lectures, 'le répertoire n\'est pas lu');
  assert.equal(lire(plateau, 'etablissements', { siret: SIRET_A3 }).length, 0);
});

/**
 * Les champs qu'une fermeture ou une réouverture ne déclarent pas, que l'écran forgerait : une entrée du répertoire, le
 * statut, le territoire et les autres colonnes de l'établissement ou de sa période, le SIRET, la société.
 */
const FORGES_DE_LA_FERMETURE = (siret) => ({
  repertoire: entreeForgee(siret, false), statut: 'actif', territoire: 'saint_martin', motif_fermeture: null, diffusion_partielle: true,
  etablissement_verifie_le: '2026-01-01T00:00:00.000Z', code_commune: '97801', siret, societe: 'Société inventée', fin: null, etat: 'actif',
});

test('saisie forgée : à la réouverture d\'un établissement, un champ qu\'elle ne déclare pas (répertoire, statut, territoire…) rend refus.base.structure, rien d\'écrit, le journal inchangé, le répertoire jamais lu', async () => {
  const plateau = await ouvrirUnePage();
  await preparer(plateau, [fermerA2(plateau.uuids)]);
  plateau.connecter('P@societe');
  const lectures = plateau.page.Services.insee.lectures();
  const journal = lire(plateau, 'journal_audit', {}).length;
  const demande = { etablissement: plateau.uuids.A2, mot_de_passe: motDePasse('pA') };
  const forges = { ...FORGES_DE_LA_FERMETURE(SIRETS.A2), motif: 'temporaire' };
  for (const [champ, valeur] of Object.entries(forges)) {
    await verifierLaSaisieForgee(plateau, 'etablissement.rouvrir', { ...demande, [champ]: valeur }, new RegExp(`^champ inconnu : ${champ}$`, 'u'));
    await verifierLaSaisieForgee(plateau, 'etablissement.rouvrir', { ...demande, mot_de_passe: 'pas-le-bon', [champ]: valeur }, new RegExp(`^champ inconnu : ${champ}$`, 'u'));
  }
  assert.equal(plateau.page.Services.insee.lectures(), lectures, 'une saisie forgée se refuse avant toute lecture du répertoire');
  assert.equal(lire(plateau, 'journal_audit', {}).length, journal, 'le journal est inchangé');
  const sansForge = await ouvrirUnePage();
  await preparer(sansForge, [fermerA2(sansForge.uuids)]);
  sansForge.connecter('P@societe');
  verifierLaReponse(sansForge, await sansForge.appeler('etablissement.rouvrir', { ...demande, etablissement: sansForge.uuids.A2 }), 'permis', null);
  assert.equal(un(sansForge, 'etablissements', sansForge.ids.A2).statut, 'actif', 'sans champ forgé, la même demande rouvre');
});

test('saisie forgée : à la fermeture d\'un établissement, un champ qu\'elle ne déclare pas (répertoire, statut, territoire…) rend refus.base.structure, rien d\'écrit, le journal inchangé', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const lectures = plateau.page.Services.insee.lectures();
  const journal = lire(plateau, 'journal_audit', {}).length;
  const demande = { etablissement: plateau.uuids.A2, motif: 'temporaire', mot_de_passe: motDePasse('pA') };
  for (const [champ, valeur] of Object.entries(FORGES_DE_LA_FERMETURE(SIRETS.A2))) {
    await verifierLaSaisieForgee(plateau, 'etablissement.fermer', { ...demande, [champ]: valeur }, new RegExp(`^champ inconnu : ${champ}$`, 'u'));
    await verifierLaSaisieForgee(plateau, 'etablissement.fermer', { ...demande, mot_de_passe: 'pas-le-bon', [champ]: valeur }, new RegExp(`^champ inconnu : ${champ}$`, 'u'));
  }
  assert.equal(plateau.page.Services.insee.lectures(), lectures, 'la fermeture ne lit pas le répertoire');
  assert.equal(lire(plateau, 'journal_audit', {}).length, journal, 'le journal est inchangé');
  const sansForge = await ouvrirUnePage({ session: 'P@societe' });
  verifierLaReponse(sansForge, await sansForge.appeler('etablissement.fermer', { ...demande, etablissement: sansForge.uuids.A2 }), 'permis', null);
  assert.equal(un(sansForge, 'etablissements', sansForge.ids.A2).statut, 'ferme', 'sans champ forgé, la même demande ferme');
});

/* ---------- L'ordre des contrôles : ceux de PILIQI avant toute lecture du répertoire Sirene (règle, l. 41 et l. 118) ---------- */

/**
 * Une demande refusée avant la lecture du répertoire : le refus attendu, rien d'écrit, et le compteur des lectures de
 * Services.insee inchangé ; une demande acceptée, ou refusée par le répertoire, le lit une fois et une seule.
 */
async function verifierLesLectures(plateau, geste, donnees, attendu, lecturesAttendues) {
  const avant = plateau.page.Services.insee.lectures();
  const photo = plateau.photo();
  const reponse = await plateau.appeler(geste, donnees);
  verifierLaReponse(plateau, reponse, attendu, photo);
  assert.equal(plateau.page.Services.insee.lectures() - avant, lecturesAttendues, `${geste} ${JSON.stringify(donnees)} : lectures du répertoire`);
  return reponse;
}

test('ordre des contrôles : etablissement.creer refusé par l\'autorisation, la forme du SIRET, son SIREN, le SIRET pris ou réservé, la société, le nom, la forme du code, le code déjà pris, la forme de l\'adresse tapée ou de l\'e-mail ou le mot de passe ne lit pas le répertoire Sirene ; accepté, refusé par le répertoire ou par une règle de la base à l\'écriture, il le lit une fois', async () => {
  const refuses = [
    ['AS@societe', creation(), 'refus.autorisation:acces_a_tous_les_etablissements', (uuids) => [GERER_PAR_AS(uuids)]],
    ['AS@societe', creation(), 'refus.autorisation:societe.etablissements.gerer', () => []],
    ['P@societe', creation({ siret: SIRET_A3.slice(0, 13) }), 'refus.etablissements.siret_invalide', () => []],
    ['P@societe', creation({ siret: `${SIRET_A3.slice(0, 13)}${(Number(SIRET_A3[13]) + 1) % 10}` }), 'refus.etablissements.siret_invalide', () => []],
    ['P@societe', creation({ siret: SIRET_DE_B }), 'refus.etablissements.siret_hors_du_siren', () => []],
    ['P@societe', creation({ code: 'A4' }), 'refus.etablissements.etablissements_siret_par_societe', () => [['P@societe', 'etablissement.creer', creation()]]],
    ['P@societe', creation({ code: 'A4' }), 'refus.etablissements.siret_reserve', () => [['P@societe', 'etablissement.creer', creation()], siretDeA3Libere]],
    ['P@societe', creation(), 'refus.societe.pas_active', () => [societeA('suspendue')]],
    ['P@societe', creation({ nom: '' }), 'refus.etablissements.nom_obligatoire', () => []],
    ['P@societe', creation({ code: 'A' }), 'refus.etablissements.code_invalide', () => []],
    ['P@societe', creation({ proprietaire_vend: true }), 'refus.mot_de_passe.incorrect', () => []],
    ['P@societe', creation({ proprietaire_vend: true, mot_de_passe: 'pas-le-bon' }), 'refus.mot_de_passe.incorrect', () => []],
    ['AT@societe', creation({ proprietaire_vend: true, mot_de_passe: motDePasse('adminTousA') }), 'refus.autorisation:proprietaire', () => []],
    ['P@societe', creation({ siret: REPERTOIRE.inconnu, nom: '' }), 'refus.etablissements.nom_obligatoire', () => []],
    ['P@societe', creation({ siret: REPERTOIRE.ferme, nom: '' }), 'refus.etablissements.nom_obligatoire', () => []],
    ['P@societe', creation({ code: 'A1' }), 'refus.etablissements.etablissements_societe_id_code_unique', () => []],
    ['P@societe', creation({ code: 'a1' }), 'refus.etablissements.etablissements_societe_id_code_unique', () => []],
    ['P@societe', creation({ code: 'A1', siret: REPERTOIRE.inconnu }), 'refus.etablissements.etablissements_societe_id_code_unique', () => []],
    ['P@societe', creation({ code: 'A1', siret: REPERTOIRE.ferme }), 'refus.etablissements.etablissements_societe_id_code_unique', () => []],
    ['P@societe', creation({ code: 'A1', siret: REPERTOIRE.partielle, code_postal: '69002' }), 'refus.etablissements.etablissements_societe_id_code_unique', () => []],
    ['P@societe', creation({ code: 'A2' }), 'refus.etablissements.etablissements_societe_id_code_unique', (uuids) => [fermerA2(uuids)]],
    ['P@societe', creation({ email: 'pas-une-adresse' }), 'refus.etablissements.email_invalide', () => []],
    ['P@societe', creation({ email: 'pas-une-adresse', siret: REPERTOIRE.inconnu }), 'refus.etablissements.email_invalide', () => []],
    ['P@societe', creation({ email: `${'a'.repeat(140)}@exemple.fr` }), 'refus.etablissements.email_invalide', () => []],
    ['P@societe', creation({ siret: REPERTOIRE.partielle, adresse: 'a'.repeat(256), code_postal: '69002' }), 'refus.etablissements.adresse_invalide', () => []],
    ['P@societe', creation({ siret: REPERTOIRE.partielle, adresse: '3 place Bellecour', complement_adresse: 'c'.repeat(256), code_postal: '69002' }), 'refus.etablissements.adresse_invalide', () => []],
    ['P@societe', creation({ siret: REPERTOIRE.partielle, adresse: '3 place Bellecour', code_postal: '6900' }), 'refus.etablissements.code_postal_invalide', () => []],
    ['P@societe', creation({ siret: REPERTOIRE.inconnu, adresse: '3 place Bellecour', code_postal: 'abcde' }), 'refus.etablissements.code_postal_invalide', () => []],
  ];
  for (const [session, donnees, attendu, avant] of refuses) {
    const plateau = await ouvrirUnePage();
    await preparer(plateau, avant(plateau.uuids));
    plateau.connecter(session);
    await verifierLesLectures(plateau, 'etablissement.creer', donnees, attendu, 0);
  }
  const lus = [
    [creation(), 'permis'],
    [creation({ siret: REPERTOIRE.inconnu }), 'refus.etablissements.siret_inconnu_au_repertoire'],
    [creation({ siret: REPERTOIRE.ferme }), 'refus.etablissements.siret_ferme_au_repertoire'],
    [creation({ adresse: '1 rue Inventée' }), 'refus.etablissements.adresse_du_repertoire'],
    [creation({ siret: REPERTOIRE.partielle, code_postal: '97150' }), 'refus.etablissements.commune_et_code_postal'],
    [creation({ email: 'a3@exemple.fr' }), 'permis'],
    [creation({ activites: { objets_occasion: true } }), 'refus.etablissements.etablissements_occasion_avec_articles'],
  ];
  for (const [donnees, attendu] of lus) {
    const plateau = await ouvrirUnePage({ session: 'P@societe' });
    await verifierLesLectures(plateau, 'etablissement.creer', donnees, attendu, 1);
  }
});

test('ordre des contrôles : etablissement.rouvrir refusé par l\'autorisation, le mot de passe, l\'établissement ou la société ne lit pas le répertoire Sirene ; accepté ou refusé par le répertoire, il le lit une fois', async () => {
  const donnees = (uuids, motDePasseDonne = motDePasse('pA'), etablissement = uuids.A2) => ({ etablissement, mot_de_passe: motDePasseDonne });
  const refuses = [
    ['AS@societe', (uuids) => donnees(uuids, motDePasse('adminSelA')), 'page.introuvable', (uuids) => [fermerA2(uuids), GERER_PAR_AS(uuids)]],
    ['AS@societe', (uuids) => donnees(uuids, motDePasse('adminSelA'), uuids.A1), 'refus.autorisation:societe.etablissements.gerer', (uuids) => [['P@societe', 'etablissement.fermer', { etablissement: uuids.A1, motif: 'temporaire', mot_de_passe: motDePasse('pA') }]]],
    ['P@societe', (uuids) => donnees(uuids, 'pas-le-bon'), 'refus.mot_de_passe.incorrect', (uuids) => [fermerA2(uuids)]],
    ['P@societe', (uuids) => ({ etablissement: uuids.A2 }), 'refus.mot_de_passe.incorrect', (uuids) => [fermerA2(uuids)]],
    ['P@societe', (uuids) => donnees(uuids), 'refus.etablissements.pas_ferme', () => []],
    ['P@societe', (uuids) => donnees(uuids), 'refus.etablissements.ne_se_rouvre_pas', () => [ecrireDirectement('etablissements', 'A2', { statut: 'ferme', motif_fermeture: 'cession' })]],
    ['P@societe', (uuids) => donnees(uuids), 'refus.societe.pas_active', (uuids) => [fermerA2(uuids), societeA('suspendue')]],
    ['P@societe', (uuids) => donnees(uuids, motDePasse('pA'), UUID_ABSENT), 'page.introuvable', () => []],
    ['PV@societe', (uuids) => donnees(uuids, motDePasse('pB')), 'page.introuvable', (uuids) => [fermerA2(uuids)]],
    ['P@societe', (uuids, plateau) => donnees(uuids, 'pas-le-bon', uuidDuCode(plateau, 'A8')), 'refus.mot_de_passe.incorrect', () => [fermeAuSiret('A8', REPERTOIRE.ferme)]],
  ];
  for (const [session, demande, attendu, avant] of refuses) {
    const plateau = await ouvrirUnePage();
    await preparer(plateau, avant(plateau.uuids));
    plateau.connecter(session);
    await verifierLesLectures(plateau, 'etablissement.rouvrir', demande(plateau.uuids, plateau), attendu, 0);
  }
  const lus = [
    [(uuids) => donnees(uuids), 'permis', (uuids) => [fermerA2(uuids)]],
    [(uuids, plateau) => donnees(uuids, motDePasse('pA'), uuidDuCode(plateau, 'A8')), 'refus.etablissements.siret_ferme_au_repertoire', () => [fermeAuSiret('A8', REPERTOIRE.ferme)]],
    [(uuids, plateau) => donnees(uuids, motDePasse('pA'), uuidDuCode(plateau, 'A9')), 'refus.etablissements.siret_inconnu_au_repertoire', () => [fermeAuSiret('A9', REPERTOIRE.inconnu)]],
  ];
  for (const [demande, attendu, avant] of lus) {
    const plateau = await ouvrirUnePage();
    await preparer(plateau, avant(plateau.uuids));
    plateau.connecter('P@societe');
    await verifierLesLectures(plateau, 'etablissement.rouvrir', demande(plateau.uuids, plateau), attendu, 1);
  }
});

/* ---------- Le répertoire Sirene muet (doute 1 du second contrôle) ---------- */

/** Une page dont le répertoire Sirene simulé est muet (panne, mode test), avec ce que `avant` prépare, à la session donnée. */
async function pageAuRepertoireMuet(session, avant = () => []) {
  const plateau = await ouvrirUnePage();
  await preparer(plateau, avant(plateau.uuids));
  plateau.connecter(session);
  plateau.page.Services.autoriserLeModeTest();
  plateau.page.Services.insee.panne(true);
  return plateau;
}

test('répertoire muet : la création d\'un établissement, ses contrôles passés, est refusée par refus.etablissements.repertoire_muet, rien d\'écrit, le répertoire lu une fois ; la panne finie, la même demande crée', async () => {
  for (const donnees of [creation(), creation({ siret: REPERTOIRE.partielle, adresse: '3 place Bellecour', code_postal: '69002' }), creation({ siret: REPERTOIRE.inconnu }), creation({ siret: REPERTOIRE.ferme })]) {
    const plateau = await pageAuRepertoireMuet('P@societe');
    const journal = lire(plateau, 'journal_audit', {}).length;
    await verifierLesLectures(plateau, 'etablissement.creer', donnees, 'refus.etablissements.repertoire_muet', 1);
    assert.equal(lire(plateau, 'journal_audit', {}).length, journal, 'le journal est inchangé');
    assert.equal(lire(plateau, 'etablissements', { siret: donnees.siret }).length, 0);
    assert.equal(lire(plateau, 'sirets_etablissements', { siret: donnees.siret }).length, 0, 'le SIRET n\'est pas réservé');
  }
  const plateau = await pageAuRepertoireMuet('P@societe');
  await verifierLesLectures(plateau, 'etablissement.creer', creation(), 'refus.etablissements.repertoire_muet', 1);
  plateau.page.Services.insee.panne(false);
  await verifierLesLectures(plateau, 'etablissement.creer', creation(), 'permis', 1);
  assert.equal(lire(plateau, 'etablissements', { siret: SIRET_A3 }).length, 1);
});

test('répertoire muet : la réouverture d\'un établissement, ses contrôles passés, est refusée par refus.etablissements.repertoire_muet, l\'établissement toujours fermé, sans période ouverte, rien d\'écrit ; la panne finie, la même demande rouvre', async () => {
  const plateau = await pageAuRepertoireMuet('P@societe', (uuids) => [fermerA2(uuids)]);
  const demande = { etablissement: plateau.uuids.A2, mot_de_passe: motDePasse('pA') };
  const journal = lire(plateau, 'journal_audit', {}).length;
  await verifierLesLectures(plateau, 'etablissement.rouvrir', demande, 'refus.etablissements.repertoire_muet', 1);
  assert.deepEqual([un(plateau, 'etablissements', plateau.ids.A2).statut, un(plateau, 'etablissements', plateau.ids.A2).motif_fermeture], ['ferme', 'temporaire']);
  assert.equal(lire(plateau, 'periodes_activite', { etablissement_id: plateau.ids.A2, fin: null }).length, 0, 'aucune période ouverte');
  assert.equal(lire(plateau, 'journal_audit', {}).length, journal, 'le journal est inchangé');
  plateau.page.Services.insee.panne(false);
  await verifierLesLectures(plateau, 'etablissement.rouvrir', demande, 'permis', 1);
  assert.equal(un(plateau, 'etablissements', plateau.ids.A2).statut, 'actif');
});

test('répertoire muet : un geste refusé par un contrôle de PILIQI (autorisation, mot de passe, code pris, SIRET, champ forgé) garde ce refus et ne lit pas le répertoire', async () => {
  const creations = [
    ['AS@societe', creation(), 'refus.autorisation:societe.etablissements.gerer'],
    ['P@societe', creation({ proprietaire_vend: true, mot_de_passe: 'pas-le-bon' }), 'refus.mot_de_passe.incorrect'],
    ['P@societe', creation({ code: 'A1' }), 'refus.etablissements.etablissements_societe_id_code_unique'],
    ['P@societe', creation({ siret: SIRET_DE_B }), 'refus.etablissements.siret_hors_du_siren'],
    ['P@societe', creation({ email: 'pas-une-adresse' }), 'refus.etablissements.email_invalide'],
  ];
  for (const [session, donnees, attendu] of creations) {
    const plateau = await pageAuRepertoireMuet(session);
    await verifierLesLectures(plateau, 'etablissement.creer', donnees, attendu, 0);
  }
  const rouvertures = [
    ['P@societe', (uuids) => ({ etablissement: uuids.A2, mot_de_passe: 'pas-le-bon' }), 'refus.mot_de_passe.incorrect', (uuids) => [fermerA2(uuids)]],
    ['P@societe', (uuids) => ({ etablissement: uuids.A2, mot_de_passe: motDePasse('pA') }), 'refus.etablissements.pas_ferme', () => []],
    ['AS@societe', (uuids) => ({ etablissement: uuids.A1, mot_de_passe: motDePasse('adminSelA') }), 'refus.autorisation:societe.etablissements.gerer', (uuids) => [['P@societe', 'etablissement.fermer', { etablissement: uuids.A1, motif: 'temporaire', mot_de_passe: motDePasse('pA') }]]],
  ];
  for (const [session, demande, attendu, avant] of rouvertures) {
    const plateau = await pageAuRepertoireMuet(session, avant);
    await verifierLesLectures(plateau, 'etablissement.rouvrir', demande(plateau.uuids), attendu, 0);
  }
  const forgee = await pageAuRepertoireMuet('P@societe', (uuids) => [fermerA2(uuids)]);
  const lectures = forgee.page.Services.insee.lectures();
  await verifierLaSaisieForgee(forgee, 'etablissement.rouvrir', { etablissement: forgee.uuids.A2, mot_de_passe: motDePasse('pA'), repertoire: entreeForgee(SIRETS.A2, false) }, /^champ inconnu : repertoire$/u);
  assert.equal(forgee.page.Services.insee.lectures(), lectures);
});

/* ---------- Le code d'un établissement (comptes-et-equipe.md, societe-et-etablissements.md) ---------- */

/** adminSelA (sélection : A1) autorisé à gérer les établissements, ou adminTousA tel que le monde l'autorise. */
const GERER_PAR_AS = (uuids) => ['P@societe', 'autorisations.cocher', {
  compte: uuids.adminSelA, etablissement: uuids.A1, autorisations: ['livre_police.inscrire'], autorisations_societe: ['societe.etablissements.gerer'],
}];

test('le code d\'un établissement : un administrateur d\'une sélection reçoit le même refus, code pris, inchangé ou libre, sans rien écrire', async () => {
  const reponses = [];
  for (const code of ['A2', 'a2', 'A1', 'Z9', 'trop-long-et-invalide']) {
    const plateau = await ouvrirUnePage();
    await preparer(plateau, [GERER_PAR_AS(plateau.uuids)]);
    plateau.connecter('AS@societe');
    const photo = plateau.photo();
    const reponse = await plateau.appeler('etablissement.modifier', { etablissement: plateau.uuids.A1, code });
    verifierLaReponse(plateau, reponse, 'refus.autorisation:acces_a_tous_les_etablissements', photo);
    reponses.push(reponse);
  }
  reponses.forEach((reponse) => assert.deepEqual(reponse, reponses[0]));
  const avecLeNom = await ouvrirUnePage();
  await preparer(avecLeNom, [GERER_PAR_AS(avecLeNom.uuids)]);
  avecLeNom.connecter('AS@societe');
  const refus = await avecLeNom.appeler('etablissement.modifier', { etablissement: avecLeNom.uuids.A1, nom: 'Nouveau nom', code: 'Z9' });
  assert.deepEqual(refus, reponses[0], 'le code refuse toute la demande, même avec un autre champ');
});

test('le code d\'un établissement : l\'administrateur d\'une sélection garde le nom et les paramètres ; le propriétaire et l\'administrateur de tous les établissements changent le code', async () => {
  const selection = await ouvrirUnePage();
  await preparer(selection, [GERER_PAR_AS(selection.uuids)]);
  selection.connecter('AS@societe');
  const nom = await selection.appeler('etablissement.modifier', { etablissement: selection.uuids.A1, nom: 'Nouveau nom', email: 'a1@exemple.fr' });
  verifierLaReponse(selection, nom, 'permis', null);
  assert.deepEqual([un(selection, 'etablissements', selection.ids.A1).nom, un(selection, 'etablissements', selection.ids.A1).email], ['Nouveau nom', 'a1@exemple.fr']);
  for (const type of ['P@societe', 'AT@societe']) {
    const plateau = await ouvrirUnePage({ session: type });
    const reponse = await plateau.appeler('etablissement.modifier', { etablissement: plateau.uuids.A1, code: 'z9' });
    verifierLaReponse(plateau, reponse, 'permis', null);
    assert.equal(un(plateau, 'etablissements', plateau.ids.A1).code, 'Z9', type);
    const pris = await plateau.appeler('etablissement.modifier', { etablissement: plateau.uuids.A1, code: 'A2' });
    verifierLaReponse(plateau, pris, 'refus.etablissements.etablissements_societe_id_code_unique', plateau.photo());
  }
});

/* ---------- 3. La couverture des refus ---------- */

/** Les clés atteintes par un autre fichier de tests. */
const ATTEINTES_AILLEURS = Object.freeze({
  'refus.base.quota': 'persistance.test.js',
  'refus.base.structure': 'serveur.test.js',
  'refus.jeton.autre_demande': 'jetons.test.js',
});

/** Les clés défensives : le chemin du geste est fermé avant elles ; le test le montre. */
const CLES_DEFENSIVES = Object.freeze({
  'refus.administrateurs.pas_dans_un_cabinet': async () => {
    const plateau = await ouvrirUnePage({ session: 'CP@cabinet' });
    const reponse = await plateau.appeler('administrateur.creer', { nom: 'Ada Admin', tous: true }, { jeton: JETON });
    assert.equal(reponse.refus.cle_message, 'page.pas_ouverte', 'un cabinet n\'a pas d\'espace de société : administrateur.creer ne s\'y ouvre pas');
    const ici = await ouvrirUnePage({ session: 'CP@C1' });
    assert.equal((await ici.appeler('administrateur.creer', { nom: 'Ada Admin', tous: true }, { jeton: JETON })).refus.cle_message, 'page.pas_ouverte');
  },
});

test('un responsable n\'a le téléchargement, les graphiques et l\'ajout des charges que si le propriétaire les lui coche', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@A1' });
  const { page, ids, uuids } = plateau;
  const RESERVEES = ['charges.ajouter', 'documents.telecharger', 'tableau_de_bord.graphiques'];
  const casesDeRespA1 = () => page.__base.droits.dans(page.__base.moteur(), page.__base.moteur().un('users', ids.respA1), ids.A1);

  const retirer = await plateau.appeler('autorisations.cocher', { compte: uuids.respA1, autorisations: [] });
  assert.equal(retirer.ok, true, JSON.stringify(retirer));
  assert.deepEqual(RESERVEES.filter((cle) => casesDeRespA1().includes(cle)), []);
  assert.ok(casesDeRespA1().includes('client.view'), 'les autres autorisations de l\'établissement restent');
  plateau.connecter('R@A1');
  for (const cle of RESERVEES) {
    assert.equal(page.Autorisations.peut(cle), false, cle);
    assert.equal(page.Autorisations.dans().includes(cle), false, cle);
  }
  const photo = plateau.photo();
  const refus = await plateau.appeler('autorisations.cocher', { compte: uuids.vendA1, autorisations: ['client.view', 'produit.view', 'documents.telecharger'] });
  assert.equal(refus.refus.cle_message, 'refus.autorisations.au_dela_des_siennes');
  assert.equal(plateau.photo(), photo);

  plateau.connecter('P@A1');
  const rendre = await plateau.appeler('autorisations.cocher', { compte: uuids.respA1, autorisations: ['documents.telecharger'] });
  assert.equal(rendre.ok, true, JSON.stringify(rendre));
  assert.deepEqual(RESERVEES.filter((cle) => casesDeRespA1().includes(cle)), ['documents.telecharger']);
  plateau.connecter('R@A1');
  assert.equal(page.Autorisations.peut('documents.telecharger'), true);
  assert.equal(page.Autorisations.peut('tableau_de_bord.graphiques'), false);
  assert.equal(page.Autorisations.peut('charges.ajouter'), false);
  const permis = await plateau.appeler('autorisations.cocher', { compte: uuids.vendA1, autorisations: ['client.view', 'produit.view', 'documents.telecharger'] });
  assert.equal(permis.ok, true, JSON.stringify(permis));
  assert.deepEqual(plateau.consignes, []);
});

/** Les cases d'un compte dans son affectation (celle de l'établissement donné, sinon celle de tous les établissements), triées. */
function casesDuCompte(plateau, compte, etablissement = null) {
  const affectation = lire(plateau, 'affectations', (ligne) => ligne.user_id === plateau.ids[compte] && ligne.etablissement_id === (etablissement === null ? null : plateau.ids[etablissement]))[0];
  return lire(plateau, 'autorisations_affectations', (ligne) => ligne.affectation_id === affectation.id).map((ligne) => ligne.autorisation).sort();
}

/** Les cases de société d'un compte, triées. */
function casesDeSocieteDuCompte(plateau, compte) {
  return lire(plateau, 'autorisations_societe', (ligne) => ligne.user_id === plateau.ids[compte]).map((ligne) => ligne.autorisation).sort();
}

test('autorisations.cocher : l’état lu à l’ouverture de la fenêtre, changé depuis dans un autre onglet, est refusé sans rien écrire ; le même état est accepté (m9)', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@A1' });
  const { uuids } = plateau;
  const REFUS = 'refus.autorisations.changees_depuis_l_ouverture';

  /* Rôle et autorisations : le premier onglet lit les cases du vendeur ; le second en coche une, avec l'état qu'il a lu. */
  const lues = casesDuCompte(plateau, 'vendA1', 'A1');
  assert.ok(lues.length > 0 && !lues.includes('documents.telecharger') && !lues.includes('client.create'), JSON.stringify(lues));
  const autreOnglet = await plateau.appeler('autorisations.cocher', { compte: uuids.vendA1, autorisations: [...lues, 'documents.telecharger'], autorisations_lues: lues });
  verifierLaReponse(plateau, autreOnglet, 'permis', null);
  const depuis = casesDuCompte(plateau, 'vendA1', 'A1');
  assert.deepEqual(depuis, [...lues, 'documents.telecharger'].sort());
  for (const ancien of [lues, [...lues, 'client.create'], [], [...depuis, 'client.create']]) {
    const photo = plateau.photo();
    const perime = await plateau.appeler('autorisations.cocher', { compte: uuids.vendA1, autorisations: [...lues, 'client.create'], autorisations_lues: ancien });
    verifierLaReponse(plateau, perime, REFUS, photo);
    assert.equal(plateau.texte(perime.refus), 'Ces autorisations ont changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir leur état.');
  }
  assert.deepEqual(casesDuCompte(plateau, 'vendA1', 'A1'), depuis, 'la case cochée dans l’autre onglet n’est pas défaite');
  /* Le même état, dans un autre ordre et avec un doublon : c'est le même ensemble, accepté. */
  const aJour = await plateau.appeler('autorisations.cocher', { compte: uuids.vendA1, autorisations: [...depuis, 'client.create'], autorisations_lues: [...depuis].reverse().concat(depuis[0]) });
  verifierLaReponse(plateau, aJour, 'permis', null);
  assert.deepEqual(casesDuCompte(plateau, 'vendA1', 'A1'), [...depuis, 'client.create'].sort());
  /* Sans état lu (une demande qui ne vient pas d'une fenêtre), le geste reste celui d'avant. */
  verifierLaReponse(plateau, await plateau.appeler('autorisations.cocher', { compte: uuids.vendA1, autorisations: lues }), 'permis', null);
  assert.deepEqual(casesDuCompte(plateau, 'vendA1', 'A1'), lues);

  /* Modifier la portée et les autorisations de société : l'administrateur de tous les établissements. */
  plateau.connecter('P@societe');
  const grille = casesDuCompte(plateau, 'adminTousA');
  const societeLue = casesDeSocieteDuCompte(plateau, 'adminTousA');
  const ajoutee = ['societe.responsables.nommer', 'societe.acces.redonner'].find((cle) => !societeLue.includes(cle));
  assert.ok(ajoutee !== undefined, JSON.stringify(societeLue));
  verifierLaReponse(plateau, await plateau.appeler('autorisations.cocher', { compte: uuids.adminTousA, autorisations: grille, autorisations_lues: grille, autorisations_societe: [...societeLue, ajoutee], autorisations_societe_lues: societeLue }), 'permis', null);
  const societeDepuis = casesDeSocieteDuCompte(plateau, 'adminTousA');
  assert.deepEqual(societeDepuis, [...societeLue, ajoutee].sort());
  const photo = plateau.photo();
  const perimee = await plateau.appeler('autorisations.cocher', { compte: uuids.adminTousA, autorisations: grille, autorisations_lues: grille, autorisations_societe: societeLue, autorisations_societe_lues: societeLue });
  verifierLaReponse(plateau, perimee, REFUS, photo);
  assert.deepEqual(casesDeSocieteDuCompte(plateau, 'adminTousA'), societeDepuis, 'la case de société cochée dans l’autre onglet n’est pas défaite');
  /* Les cases de l'établissement changées depuis, les cases de société lues à jour : refusé aussi. */
  const grilleChangee = await plateau.appeler('autorisations.cocher', { compte: uuids.adminTousA, autorisations: grille, autorisations_lues: [...grille, 'case.d.un.autre.onglet'], autorisations_societe: societeDepuis, autorisations_societe_lues: societeDepuis });
  verifierLaReponse(plateau, grilleChangee, REFUS, photo);
  verifierLaReponse(plateau, await plateau.appeler('autorisations.cocher', { compte: uuids.adminTousA, autorisations: grille, autorisations_lues: grille, autorisations_societe: societeLue, autorisations_societe_lues: societeDepuis }), 'permis', null);
  assert.deepEqual(casesDeSocieteDuCompte(plateau, 'adminTousA'), societeLue);
  /* Un état lu qui n'est pas une liste de textes : une saisie forgée. */
  await verifierLaSaisieForgee(plateau, 'autorisations.cocher', { compte: uuids.adminTousA, autorisations: grille, autorisations_lues: grille.join(',') }, /autorisations_lues est une liste de textes/u);
  await verifierLaSaisieForgee(plateau, 'autorisations.cocher', { compte: uuids.adminTousA, autorisations: grille, autorisations_societe: societeLue, autorisations_societe_lues: [1] }, /autorisations_societe_lues est une liste de textes/u);
});

/** La nomination en attente d'un compte telle que la carte de l'« À faire » la lit et l'envoie (nomination_lue). */
function nominationLueDe(plateau, compte) {
  const affectation = lire(plateau, 'affectations', (ligne) => ligne.user_id === plateau.ids[compte] && ligne.role === 'responsable')[0];
  return { nomme_par: un(plateau, 'users', affectation.nomme_par).uuid, role_avant: affectation.avant_la_nomination.role, autorisations_avant: [...affectation.avant_la_nomination.autorisations] };
}

test('la carte de la nomination dans l’« À faire » : « Garder » et « Annuler la nomination » envoient la nomination lue ; refusés au compte qui n’est pas le propriétaire, pour une nomination déjà décidée et pour une nomination changée depuis, sans rien écrire ; acceptés avec la nomination à jour (point 8)', async () => {
  const CHANGEE = 'refus.comptes.nomination_changee';
  /** Une page neuve où adminTousA a nommé vendA1 responsable de A1, puis les étapes données. */
  const nouvelle = async (etapes = () => []) => {
    const plateau = await ouvrirUnePage();
    await preparer(plateau, nominationParUnAdministrateur(plateau.uuids));
    const lue = nominationLueDe(plateau, 'vendA1');
    await preparer(plateau, etapes(plateau.uuids));
    return { plateau, lue };
  };
  /** Un geste de la carte : la réponse, contrôlée contre l'attendu ; refusé, rien n'est écrit. */
  const essayer = async (plateau, session, geste, donnees, attendu) => {
    plateau.connecter(session);
    const photo = plateau.photo();
    const reponse = await plateau.appeler(geste, donnees);
    verifierLaReponse(plateau, reponse, attendu, attendu === 'permis' ? null : photo);
    return reponse;
  };
  const audits = (plateau, action) => lire(plateau, 'journal_audit', (ligne) => ligne.action === action && ligne.cible_id === plateau.ids.vendA1).length;

  /* Le compte qui n'est pas le propriétaire : « Garder » n'est qu'au propriétaire ; « Annuler » qu'à lui et à l'administrateur qui a nommé. La carte ne se propose qu'à qui la garde. */
  {
    const { plateau, lue } = await nouvelle();
    const { uuids } = plateau;
    for (const session of ['AT@societe', 'AT@A1', 'AS@societe', 'AS@A1', 'R@A1']) {
      await essayer(plateau, session, 'compte.garder_nomination', { compte: uuids.vendA1, nomination_lue: lue }, 'refus.autorisation:proprietaire');
    }
    for (const session of ['AS@societe', 'AS@A1', 'R@A1']) {
      await essayer(plateau, session, 'compte.annuler_nomination', { compte: uuids.vendA1, nomination_lue: lue }, 'refus.autorisation:proprietaire');
    }
    await essayer(plateau, 'V@A1', 'compte.garder_nomination', { compte: uuids.vendA1, nomination_lue: lue }, 'refus.comptes.ni_soi_ni_le_proprietaire');
    await essayer(plateau, 'VB@B1', 'compte.garder_nomination', { compte: uuids.vendA1, nomination_lue: lue }, 'page.introuvable');
    const proposes = (session) => {
      plateau.connecter(session);
      return simple(plateau.page.Autorisations.gestesSurLaNomination(uuids.vendA1));
    };
    assert.deepEqual(proposes('P@societe'), ['compte.annuler_nomination', 'compte.garder_nomination']);
    assert.deepEqual(proposes('P@A1'), ['compte.annuler_nomination', 'compte.garder_nomination']);
    assert.deepEqual(proposes('AT@societe'), ['compte.annuler_nomination']);
    assert.deepEqual(proposes('AS@societe'), []);
    assert.deepEqual(proposes('R@A1'), []);
    assert.deepEqual(proposes('VB@B1'), []);
    assert.notEqual(un(plateau, 'affectations', plateau.ids.affVendA1).avant_la_nomination, null, 'la nomination attend toujours');
    assert.equal(audits(plateau, 'nomination_gardee') + audits(plateau, 'nomination_annulee'), 0);
  }

  /* Une nomination déjà décidée (gardée ou annulée, dans l'autre onglet) : la carte qui l'avait lue est refusée. */
  for (const [premier, second] of [['garder', 'garder'], ['garder', 'annuler'], ['annuler', 'garder'], ['annuler', 'annuler']]) {
    const { plateau, lue } = await nouvelle();
    const donnees = { compte: plateau.uuids.vendA1, nomination_lue: lue };
    await essayer(plateau, 'P@societe', `compte.${premier}_nomination`, donnees, 'permis');
    const action = premier === 'garder' ? 'nomination_gardee' : 'nomination_annulee';
    assert.equal(audits(plateau, action), 1, `${premier} : sa ligne au journal d’audit`);
    const refusee = await essayer(plateau, 'P@A1', `compte.${second}_nomination`, donnees, 'refus.comptes.aucune_nomination_en_attente');
    assert.equal(plateau.texte(refusee.refus), 'Aucune nomination de ce compte n’attend votre décision.');
    assert.equal(audits(plateau, action), 1, `${premier} puis ${second} : aucune ligne de plus au journal d’audit`);
  }

  /* Une nomination changée depuis (annulée puis refaite autrement) : par un autre administrateur, sur d'autres cases
     d'avant, depuis un autre rôle. La carte qui avait lue la première est refusée, pour l'un et l'autre geste ; la carte
     relue est acceptée. */
  const annuler = (uuids) => ['P@societe', 'compte.annuler_nomination', { compte: uuids.vendA1 }];
  for (const [nom, etapes] of [
    ['par un autre administrateur', (uuids) => [annuler(uuids), nommerLesResponsables(uuids, 'adminSelA'), ['AS@societe', 'compte.nommer_responsable', { compte: uuids.vendA1 }]]],
    ['sur d’autres cases d’avant', (uuids) => [annuler(uuids), ['P@A1', 'autorisations.cocher', { compte: uuids.vendA1, autorisations: ['client.view', 'produit.view', 'client.create'] }], ['AT@societe', 'compte.nommer_responsable', { compte: uuids.vendA1 }]]],
    ['depuis un autre rôle', (uuids) => [annuler(uuids), ['P@A1', 'compte.modifier', { compte: uuids.vendA1, role: 'observateur' }], ['AT@societe', 'compte.nommer_responsable', { compte: uuids.vendA1 }]]],
  ]) {
    for (const geste of ['compte.garder_nomination', 'compte.annuler_nomination']) {
      const { plateau, lue } = await nouvelle(etapes);
      const aJour = nominationLueDe(plateau, 'vendA1');
      assert.notDeepEqual(aJour, lue, `${nom} : la nomination a changé`);
      const refusee = await essayer(plateau, 'P@societe', geste, { compte: plateau.uuids.vendA1, nomination_lue: lue }, CHANGEE);
      assert.equal(plateau.texte(refusee.refus), 'Cette nomination a changé depuis l’affichage de la page. Rechargez la page pour voir son état.', nom);
      /* Les cases d'avant dans un autre ordre, avec un doublon : le même ensemble, accepté. */
      await essayer(plateau, 'P@societe', geste, { compte: plateau.uuids.vendA1, nomination_lue: { ...aJour, autorisations_avant: [...aJour.autorisations_avant].reverse().concat(aJour.autorisations_avant[0]) } }, 'permis');
      assert.equal(un(plateau, 'affectations', plateau.ids.affVendA1).avant_la_nomination, null, `${nom}, ${geste} : la nomination est décidée`);
    }
  }
  /* La même nomination refaite à l'identique (le même administrateur, le même rôle et les mêmes cases d'avant) est celle
     que la carte montre : acceptée. */
  {
    const { plateau, lue } = await nouvelle((uuids) => [annuler(uuids), ['AT@societe', 'compte.nommer_responsable', { compte: uuids.vendA1 }]]);
    assert.deepEqual(nominationLueDe(plateau, 'vendA1'), lue);
    await essayer(plateau, 'P@societe', 'compte.garder_nomination', { compte: plateau.uuids.vendA1, nomination_lue: lue }, 'permis');
  }

  /* Une nomination lue d'une autre forme : une saisie forgée. */
  {
    const { plateau, lue } = await nouvelle();
    const compte = plateau.uuids.vendA1;
    plateau.connecter('P@societe');
    for (const geste of ['compte.garder_nomination', 'compte.annuler_nomination']) {
      await verifierLaSaisieForgee(plateau, geste, { compte, nomination_lue: JSON.stringify(lue) }, /nomination_lue est un objet/u);
      await verifierLaSaisieForgee(plateau, geste, { compte, nomination_lue: null }, /nomination_lue est un objet/u);
      await verifierLaSaisieForgee(plateau, geste, { compte, nomination_lue: [lue] }, /nomination_lue est un objet/u);
      await verifierLaSaisieForgee(plateau, geste, { compte, nomination_lue: { ...lue, updated_at: 'x' } }, /champ inconnu : updated_at/u);
      await verifierLaSaisieForgee(plateau, geste, { compte, nomination_lue: { ...lue, nomme_par: 3 } }, /nomination_lue.nomme_par et nomination_lue.role_avant sont des textes/u);
      await verifierLaSaisieForgee(plateau, geste, { compte, nomination_lue: { nomme_par: lue.nomme_par, role_avant: lue.role_avant } }, /nomination_lue.autorisations_avant est une liste de textes/u);
    }
  }
});

test('transmission.verifier : le serveur vérifie le mot de passe redonné du propriétaire ; accepté, rien ne s’écrit, ni table ni journal d’audit ; une saisie forgée est refusée (défaut 3)', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  ADRESSE_D_ALAIN_TOUS(plateau);
  const { uuids } = plateau;
  const photo = plateau.photo();
  const acceptee = await plateau.appeler('transmission.verifier', { compte: uuids.adminTousA, mot_de_passe: motDePasse('pA') });
  verifierLaReponse(plateau, acceptee, 'permis', null);
  assert.equal(acceptee.confirmation, null, 'aucune confirmation : l’écran annonce le lien envoyé');
  assert.equal(plateau.photo(), photo, 'accepté, rien ne s’écrit');
  /* Refusé : le mot de passe d'un autre compte, un mot de passe faux, vide, absent, d'un autre type ; rien ne s'écrit. */
  for (const faux of [motDePasse('adminTousA'), motDePasse('pB'), `${motDePasse('pA')} `, '', undefined, null, 12345678, [motDePasse('pA')]]) {
    const donnees = { compte: uuids.adminTousA };
    if (faux !== undefined) {
      donnees.mot_de_passe = faux;
    }
    const refusee = await plateau.appeler('transmission.verifier', donnees);
    verifierLaReponse(plateau, refusee, 'refus.mot_de_passe.incorrect', photo);
    assert.equal(plateau.texte(refusee.refus), 'Le mot de passe est incorrect.');
  }
  /* Le compte visé se contrôle avant le mot de passe : un vendeur, avec un mot de passe faux, n'est pas un autre compte administrateur de la société (correction 7, A5). */
  verifierLaReponse(plateau, await plateau.appeler('transmission.verifier', { compte: uuids.vendA1, mot_de_passe: 'faux' }), 'refus.transmission.autre_administrateur', photo);
  /* Une saisie forgée : un champ que le geste ne déclare pas. */
  await verifierLaSaisieForgee(plateau, 'transmission.verifier', { compte: uuids.adminTousA, mot_de_passe: motDePasse('pA'), email: 'nouvelle@exemple.fr' }, /champ inconnu : email/u);
  await verifierLaSaisieForgee(plateau, 'transmission.verifier', { compte: uuids.adminTousA, mot_de_passe: motDePasse('pA'), etablissement: uuids.A1 }, /champ inconnu : etablissement/u);
});

/**
 * La demande de transmission, contrôlée dans l'ordre de la règle (comptes-et-equipe.md, « Transmettre la propriété » ne
 * se montre que pour un administrateur actif ; correction 7, A5). Les conditions après le propriétaire et le compte
 * visé, dans l'ordre : l'inscription non close ; un autre compte, administrateur de la société ; actif ; aucun autre
 * champ ; le mot de passe redonné, saisi puis juste ; le mot de passe choisi par l'administrateur ; son adresse e-mail
 * renseignée, différente de l'adresse de connexion de tout propriétaire, des autres sociétés comprises.
 */
const ORDRE_DE_LA_TRANSMISSION = Object.freeze([
  ['l’inscription close', 'refus.transmission.inscription_close'],
  ['un compte qui n’est pas administrateur', 'refus.transmission.autre_administrateur'],
  ['un administrateur suspendu', 'refus.transmission.administrateur_actif'],
  ['un champ de plus', 'refus.base.structure'],
  ['un mot de passe faux', 'refus.mot_de_passe.incorrect'],
  ['le mot de passe de l’administrateur encore son identifiant', 'refus.transmission.mot_de_passe_a_choisir'],
  ['l’administrateur sans adresse e-mail', 'refus.transmission.adresse_e_mail'],
]);

/**
 * Un plateau où les conditions de la transmission de rang premier et suivants manquent, et celles d'avant sont
 * remplies ; rend la demande à faire (la cible est AT, sauf quand « un compte qui n'est pas administrateur » manque :
 * V, vendeur de A1, dont le mot de passe est encore l'identifiant et qui n'a pas d'adresse).
 */
async function plateauDeLaTransmission(premier) {
  const plateau = await ouvrirUnePage();
  plateau.connecter('P@societe');
  const manque = (rang) => rang >= premier;
  if (manque(2)) {
    const suspendu = await plateau.appeler('compte.suspendre', { compte: plateau.uuids.adminTousA });
    assert.equal(suspendu.ok, true, JSON.stringify(suspendu));
  }
  plateau.moteur().transaction((tx) => {
    if (manque(0)) {
      tx.modifier('societes', plateau.ids.A, { close_le: '2027-11-30T09:00:00.000Z' });
    }
    tx.modifier('users', plateau.ids.adminTousA, { mot_de_passe_est_l_identifiant: manque(5), email: manque(6) ? null : 'alain.tous@exemple.fr' });
  });
  const donnees = { compte: manque(1) ? plateau.uuids.vendA1 : plateau.uuids.adminTousA, mot_de_passe: manque(4) ? `${motDePasse('pA')}x` : motDePasse('pA') };
  if (manque(3)) {
    donnees.adresse = 'nouvelle@exemple.fr';
  }
  return { plateau, donnees };
}

test('transmission.verifier : la demande se contrôle dans l’ordre de la règle ; chaque refus est celui de la première condition qui manque, même quand toutes les suivantes manquent aussi, avec sa clé du catalogue, sans rien écrire (correction 7, A5)', async () => {
  for (let premier = 0; premier < ORDRE_DE_LA_TRANSMISSION.length; premier += 1) {
    const [condition, attendu] = ORDRE_DE_LA_TRANSMISSION[premier];
    for (const seule of [true, false]) {
      /* seule : la condition manque seule ; sinon, elle et toutes les suivantes. */
      const { plateau, donnees } = seule ? await plateauSeul(premier) : await plateauDeLaTransmission(premier);
      const photo = plateau.photo();
      const reponse = await plateau.appeler('transmission.verifier', donnees);
      assert.equal(reponse.ok, false, `${condition} (${seule ? 'seule' : 'et les suivantes'}) : ${JSON.stringify(reponse)}`);
      assert.equal(reponse.refus.cle_message, attendu, `${condition} (${seule ? 'seule' : 'et les suivantes'}) : ${JSON.stringify(simple(reponse.refus))}`);
      assert.equal(plateau.photo(), photo, `${condition} : rien n’est écrit, ni table ni journal d’audit`);
      assert.ok(!/\bB\b|Bruno|bruno\.bel/u.test(plateau.texte(reponse.refus)), `${condition} : le refus ne dit rien d’une autre société`);
      if (attendu !== 'refus.base.structure') {
        verifierLaReponse(plateau, reponse, attendu, photo);
      }
    }
  }
  /* Toutes les conditions remplies : permis, rien n'écrit. */
  const { plateau, donnees } = await plateauDeLaTransmission(ORDRE_DE_LA_TRANSMISSION.length);
  const photo = plateau.photo();
  verifierLaReponse(plateau, await plateau.appeler('transmission.verifier', donnees), 'permis', null);
  assert.equal(plateau.photo(), photo, 'permis : rien n’est écrit');
});

/** Un plateau où seule la condition de ce rang manque (les autres remplies). */
async function plateauSeul(rang) {
  const { plateau, donnees } = await plateauDeLaTransmission(ORDRE_DE_LA_TRANSMISSION.length);
  if (rang === 0) {
    plateau.moteur().transaction((tx) => tx.modifier('societes', plateau.ids.A, { close_le: '2027-11-30T09:00:00.000Z' }));
  } else if (rang === 1) {
    donnees.compte = plateau.uuids.adminTousA === donnees.compte ? plateau.uuids.respA1 : donnees.compte;
  } else if (rang === 2) {
    const suspendu = await plateau.appeler('compte.suspendre', { compte: plateau.uuids.adminTousA });
    assert.equal(suspendu.ok, true, JSON.stringify(suspendu));
  } else if (rang === 3) {
    donnees.adresse = 'nouvelle@exemple.fr';
  } else if (rang === 4) {
    donnees.mot_de_passe = motDePasse('adminTousA');
  } else if (rang === 5) {
    plateau.moteur().transaction((tx) => tx.modifier('users', plateau.ids.adminTousA, { mot_de_passe_est_l_identifiant: true }));
  } else {
    plateau.moteur().transaction((tx) => tx.modifier('users', plateau.ids.adminTousA, { email: '' }));
  }
  return { plateau, donnees };
}

test('transmission.verifier : un seul message pour l’adresse e-mail de l’administrateur, absente, vide, celle du propriétaire de sa société (aux majuscules et aux blancs près) ou celle du propriétaire d’une autre société, sans rien en dire ; une adresse qui n’est celle d’aucun propriétaire est permise (correction 7, A5)', async () => {
  const cas = [
    ['absente', null, 'refus.transmission.adresse_e_mail'],
    ['vide', '', 'refus.transmission.adresse_e_mail'],
    ['faite d’espaces', '   ', 'refus.transmission.adresse_e_mail'],
    ['celle du propriétaire de sa société', 'paule.ardent@exemple.fr', 'refus.transmission.adresse_e_mail'],
    ['celle du propriétaire, en majuscules et entre des blancs', ' Paule.Ardent@EXEMPLE.fr ', 'refus.transmission.adresse_e_mail'],
    ['celle du propriétaire d’une autre société', 'bruno.bel@exemple.fr', 'refus.transmission.adresse_e_mail'],
    ['celle du propriétaire d’un cabinet', 'Claire.Cabinet@exemple.fr', 'refus.transmission.adresse_e_mail'],
    ['celle de l’expert-comptable de la société, qui n’est pas propriétaire', 'elise.comptable@exemple.fr', 'permis'],
    ['une autre adresse', 'alain.tous@exemple.fr', 'permis'],
  ];
  const textes = new Set();
  for (const [nom, adresse, attendu] of cas) {
    const plateau = await ouvrirUnePage();
    plateau.connecter('P@societe');
    plateau.moteur().transaction((tx) => tx.modifier('users', plateau.ids.adminTousA, { email: adresse }));
    const photo = plateau.photo();
    const reponse = await plateau.appeler('transmission.verifier', { compte: plateau.uuids.adminTousA, mot_de_passe: motDePasse('pA') });
    verifierLaReponse(plateau, reponse, attendu, attendu === 'permis' ? null : photo);
    assert.equal(plateau.photo(), photo, `${nom} : rien n’est écrit`);
    if (attendu !== 'permis') {
      textes.add(plateau.texte(reponse.refus));
      assert.deepEqual(simple(reponse.refus.parametres), {}, `${nom} : le refus n’a aucun paramètre`);
    }
  }
  assert.deepEqual([...textes], ['L’adresse e-mail de cet administrateur ne peut pas devenir une adresse de connexion : il doit en renseigner une autre.'], 'un seul message, le même pour tous les cas, le texte de la règle');
});

test('transmission.verifier : l’inscription close et l’administrateur retiré sont refusés avec leur message ; l’expert-comptable et un responsable ne sont pas « un autre compte, administrateur de la société » (correction 7, A5)', async () => {
  {
    const plateau = await ouvrirUnePage();
    plateau.connecter('P@societe');
    plateau.moteur().transaction((tx) => tx.modifier('societes', plateau.ids.A, { close_le: '2027-11-30T09:00:00.000Z' }));
    const photo = plateau.photo();
    const reponse = await plateau.appeler('transmission.verifier', { compte: plateau.uuids.adminTousA, mot_de_passe: motDePasse('pA') });
    verifierLaReponse(plateau, reponse, 'refus.transmission.inscription_close', photo);
    assert.equal(plateau.texte(reponse.refus), 'L’inscription de votre société est close : sa propriété ne se transmet plus.');
  }
  {
    const plateau = await ouvrirUnePage();
    plateau.connecter('P@societe');
    assert.equal((await plateau.appeler('compte.suspendre', { compte: plateau.uuids.adminTousA })).ok, true);
    assert.equal((await plateau.appeler('compte.retirer', { compte: plateau.uuids.adminTousA })).ok, true);
    const photo = plateau.photo();
    const reponse = await plateau.appeler('transmission.verifier', { compte: plateau.uuids.adminTousA, mot_de_passe: motDePasse('pA') });
    verifierLaReponse(plateau, reponse, 'refus.transmission.administrateur_actif', photo);
    assert.equal(plateau.texte(reponse.refus), 'La propriété ne se transmet qu’à un administrateur actif.');
  }
  for (const cible of ['ecA', 'respA1', 'obsA1']) {
    const plateau = await ouvrirUnePage();
    plateau.connecter('P@societe');
    const photo = plateau.photo();
    const reponse = await plateau.appeler('transmission.verifier', { compte: plateau.uuids[cible], mot_de_passe: motDePasse('pA') });
    verifierLaReponse(plateau, reponse, 'refus.transmission.autre_administrateur', photo);
    assert.equal(plateau.texte(reponse.refus), 'La propriété se transmet à un autre compte, administrateur de la société.');
  }
});

/* ---------- « Céder l'établissement » et « Changer de SIRET » : la garde et le mot de passe vérifiés par le serveur (correction 6) ---------- */

/** Les mots de passe que le serveur refuse au compte `nom` : celui d'un autre compte, faux, avec un blanc, vide, absent, d'un autre type. */
function motsDePasseRefuses(nom) {
  const autre = nom === 'pA' ? 'adminTousA' : 'pA';
  return [motDePasse(autre), motDePasse('pB'), `${motDePasse(nom)} `, `${motDePasse(nom)}x`, '', undefined, null, 12345678, [motDePasse(nom)]];
}

/** Les gestes que la garde propose sur un établissement de la société A, par son nom dans le monde, à la session connectée. */
function proposesSur(plateau, nom) {
  return simple(plateau.page.Autorisations.gestesSurLEtablissement(plateau.uuids[nom]));
}

test('cession.verifier : le serveur vérifie le nom retapé et le mot de passe redonné du propriétaire ; accepté, rien ne s’écrit ; un mot de passe faux ou absent, un nom faux sont refusés sans rien écrire (correction 6)', async () => {
  const plateau = await ouvrirUnePage();
  await preparer(plateau, [societeAValidee]);
  plateau.connecter('P@societe');
  const { uuids } = plateau;
  const nom = un(plateau, 'etablissements', plateau.ids.A2).nom;
  const photo = plateau.photo();
  const acceptee = await plateau.appeler('cession.verifier', { etablissement: uuids.A2, nom, mot_de_passe: motDePasse('pA') });
  verifierLaReponse(plateau, acceptee, 'permis', null);
  assert.equal(acceptee.confirmation, null, 'aucune confirmation : l’écran annonce la cession');
  assert.equal(plateau.photo(), photo, 'accepté, rien ne s’écrit, ni table ni journal d’audit');
  /* Un mot de passe faux ou absent : « Le mot de passe est incorrect. », rien n'est écrit. */
  for (const faux of motsDePasseRefuses('pA')) {
    const donnees = { etablissement: uuids.A2, nom };
    if (faux !== undefined) {
      donnees.mot_de_passe = faux;
    }
    const refusee = await plateau.appeler('cession.verifier', donnees);
    verifierLaReponse(plateau, refusee, 'refus.mot_de_passe.incorrect', photo);
    assert.equal(plateau.texte(refusee.refus), 'Le mot de passe est incorrect.');
  }
  /* Le nom retapé, celui de l'établissement tel qu'il est écrit, seuls les espaces de tête et de fin ôtés (correction 7, A2) : un autre nom, le nom d'un autre établissement, l'espace intérieur doublé, en minuscules, sans accent, vide, fait d'espaces, absent, d'un autre type. */
  const sansAccent = nom.normalize('NFD').replace(/\p{M}/gu, '');
  assert.notEqual(sansAccent, nom, 'le nom de l’établissement d’essai a un accent');
  for (const autre of ['Autre nom', un(plateau, 'etablissements', plateau.ids.A1).nom, nom.replace(' ', '  '), nom.toLowerCase(), nom.toUpperCase(), sansAccent, ` ${sansAccent} `, '', '   ', undefined, null, 2, [nom]]) {
    const donnees = { etablissement: uuids.A2, mot_de_passe: motDePasse('pA') };
    if (autre !== undefined) {
      donnees.nom = autre;
    }
    const refusee = await plateau.appeler('cession.verifier', donnees);
    verifierLaReponse(plateau, refusee, 'refus.etablissements.nom_retape', photo);
    assert.equal(plateau.texte(refusee.refus), 'Le nom retapé n’est pas celui de l’établissement.');
  }
  /* Le nom se contrôle avant le mot de passe : un nom faux et un mot de passe faux disent le nom. */
  verifierLaReponse(plateau, await plateau.appeler('cession.verifier', { etablissement: uuids.A2, nom: 'Autre nom', mot_de_passe: 'faux' }), 'refus.etablissements.nom_retape', photo);
  /* Une saisie forgée : un champ que le geste ne déclare pas (le motif, le statut, un SIRET), même avec un mot de passe faux. */
  await verifierLaSaisieForgee(plateau, 'cession.verifier', { etablissement: uuids.A2, nom, mot_de_passe: motDePasse('pA'), motif: 'cession' }, /^champ inconnu : motif$/u);
  await verifierLaSaisieForgee(plateau, 'cession.verifier', { etablissement: uuids.A2, nom, mot_de_passe: 'faux', statut: 'ferme' }, /^champ inconnu : statut$/u);
  await verifierLaSaisieForgee(plateau, 'cession.verifier', { etablissement: uuids.A2, nom, mot_de_passe: motDePasse('pA'), siret: SIRET_DE_B }, /^champ inconnu : siret$/u);
});

test('cession.verifier : le nom retapé se compare tel qu’il est écrit, majuscules et accents compris, seuls les espaces de tête et de fin étant ôtés ; une requête forgée avec des espaces autour du bon nom passe, sans rien écrire ; un nom en minuscules reste refusé (correction 7, A2)', async () => {
  const plateau = await ouvrirUnePage();
  await preparer(plateau, [societeAValidee]);
  plateau.connecter('P@societe');
  const { uuids } = plateau;
  const nom = un(plateau, 'etablissements', plateau.ids.A2).nom;
  assert.equal(nom, nom.trim(), 'le nom enregistré n’a ni espace de tête ni espace de fin');
  const photo = plateau.photo();
  /* Les espaces de tête et de fin d'une requête forgée sont ôtés, comme l'écran les ôte avant l'envoi : accepté, rien ne s'écrit. */
  for (const entoure of [` ${nom}`, `${nom} `, `   ${nom}   `, `\t${nom}\n`]) {
    const acceptee = await plateau.appeler('cession.verifier', { etablissement: uuids.A2, nom: entoure, mot_de_passe: motDePasse('pA') });
    verifierLaReponse(plateau, acceptee, 'permis', null);
    assert.equal(plateau.photo(), photo, `${JSON.stringify(entoure)} : accepté, rien ne s’écrit`);
  }
  /* Le reste du nom se compare tel qu'il est écrit : en minuscules, en majuscules, sans accent, à l'espace intérieur doublé ou ôté, même entouré d'espaces : refusé, rien n'écrit. */
  const sansAccent = nom.normalize('NFD').replace(/\p{M}/gu, '');
  for (const autre of [nom.toLowerCase(), ` ${nom.toLowerCase()} `, nom.toUpperCase(), sansAccent, nom.replace(' ', '  '), ` ${nom.replace(' ', '  ')} `, nom.replace(' ', '')]) {
    assert.notEqual(autre.trim(), nom, `${JSON.stringify(autre)} : un nom qui n’est pas celui de l’établissement`);
    const refusee = await plateau.appeler('cession.verifier', { etablissement: uuids.A2, nom: autre, mot_de_passe: motDePasse('pA') });
    verifierLaReponse(plateau, refusee, 'refus.etablissements.nom_retape', photo);
  }
  /* Les espaces ôtés ne valent que pour le nom : le mot de passe entouré d'un espace reste faux, et le nom se contrôle toujours avant lui. */
  verifierLaReponse(plateau, await plateau.appeler('cession.verifier', { etablissement: uuids.A2, nom: ` ${nom} `, mot_de_passe: ` ${motDePasse('pA')}` }), 'refus.mot_de_passe.incorrect', photo);
  verifierLaReponse(plateau, await plateau.appeler('cession.verifier', { etablissement: uuids.A2, nom: ` ${nom.toLowerCase()} `, mot_de_passe: 'faux' }), 'refus.etablissements.nom_retape', photo);
});

test('cession.verifier : seul le propriétaire d’une société validée cède un établissement ouvert ou déjà fermé, jamais deux fois ; un autre compte, une autre société, un autre espace sont refusés avant le mot de passe ; le bouton suit la garde (correction 6)', async () => {
  const demande = (plateau, nom, compte = 'pA') => ({ etablissement: plateau.uuids[nom], nom: un(plateau, 'etablissements', plateau.ids[nom]).nom, mot_de_passe: motDePasse(compte) });

  /* La société A n'est pas encore validée : « Céder » n'est pas proposé, et le serveur refuse avec le message de la règle, même avec un mot de passe faux. */
  {
    const plateau = await ouvrirUnePage({ session: 'P@societe' });
    const photo = plateau.photo();
    assert.ok(!proposesSur(plateau, 'A2').includes('cession.verifier'), 'société non validée : « Céder » n’est pas proposé');
    assert.ok(proposesSur(plateau, 'A2').includes('etablissement.fermer'), 'société non validée : « Fermer » reste proposé (fermer pour cessation)');
    const refusee = await plateau.appeler('cession.verifier', demande(plateau, 'A2'));
    verifierLaReponse(plateau, refusee, 'refus.etablissements.cession_avant_validation', photo);
    assert.equal(plateau.texte(refusee.refus), 'Votre société n’est pas encore validée : un établissement ne se cède qu’une fois la société validée. D’ici là, fermez-le pour cessation.');
    verifierLaReponse(plateau, await plateau.appeler('cession.verifier', { ...demande(plateau, 'A2'), mot_de_passe: 'faux' }), 'refus.etablissements.cession_avant_validation', photo);
  }

  /* La société A validée : ouvert, fermé temporairement, fermé pour cessation, l'établissement se cède ; déjà cédé, jamais. */
  for (const [cas, avant, attendu] of [
    ['ouvert', [], 'permis'],
    ['fermé temporairement', [fermerA2], 'permis'],
    ['fermé pour cessation', [(uuids) => ['P@societe', 'etablissement.fermer', { etablissement: uuids.A2, motif: 'cessation', mot_de_passe: motDePasse('pA') }]], 'permis'],
    ['déjà cédé', [() => ecrireDirectement('etablissements', 'A2', { statut: 'ferme', motif_fermeture: 'cession' })], 'refus.etablissements.deja_cede'],
  ]) {
    const plateau = await ouvrirUnePage();
    await preparer(plateau, [societeAValidee, ...avant.map((etape) => etape(plateau.uuids))]);
    plateau.connecter('P@societe');
    const photo = plateau.photo();
    assert.equal(proposesSur(plateau, 'A2').includes('cession.verifier'), attendu === 'permis', `${cas} : « Céder » ${attendu === 'permis' ? 'proposé' : 'pas proposé'}`);
    const reponse = await plateau.appeler('cession.verifier', demande(plateau, 'A2'));
    verifierLaReponse(plateau, reponse, attendu, photo);
    assert.equal(plateau.photo(), photo, `${cas} : rien ne s’écrit`);
    if (attendu !== 'permis') {
      assert.equal(plateau.texte(reponse.refus), 'Cet établissement est déjà cédé.');
    }
  }

  /* Un autre compte que le propriétaire, une autre société, un autre espace : refusés avant le nom et le mot de passe, sans rien écrire. */
  const plateau = await ouvrirUnePage();
  await preparer(plateau, [societeAValidee]);
  const photo = plateau.photo();
  const absente = {};
  for (const type of ['AT@societe', 'AS@societe', 'PV@societe', 'EC@societe', 'CP@cabinet', 'P@A1', 'AT@A1', 'R@A1']) {
    plateau.connecter(type);
    absente[type] = await plateau.appeler('cession.verifier', { ...demande(plateau, 'A2'), etablissement: UUID_ABSENT });
  }
  const cas = [
    ['AT@societe', 'A2', 'adminTousA', 'refus.autorisation:proprietaire'],
    ['AT@societe', 'A2', 'pA', 'refus.autorisation:proprietaire'],
    ['AS@societe', 'A1', 'adminSelA', 'refus.autorisation:proprietaire'],
    ['AS@societe', 'A2', 'adminSelA', 'page.introuvable'],
    ['PV@societe', 'A2', 'pB', 'page.introuvable'],
    ['EC@societe', 'A2', 'ecA', 'page.introuvable'],
    ['CP@cabinet', 'A2', 'pC', 'page.introuvable'],
    ['P@A1', 'A1', 'pA', 'page.pas_ouverte'],
    ['AT@A1', 'A1', 'adminTousA', 'page.pas_ouverte'],
    ['R@A1', 'A1', 'respA1', 'page.pas_ouverte'],
  ];
  for (const [type, nom, compte, attendu] of cas) {
    plateau.connecter(type);
    assert.ok(!proposesSur(plateau, nom).includes('cession.verifier'), `${type} → ${nom} : « Céder » n’est pas proposé`);
    const reponse = await plateau.appeler('cession.verifier', demande(plateau, nom, compte));
    verifierLaReponse(plateau, reponse, attendu, photo);
    if (attendu === 'page.introuvable' || attendu === 'page.pas_ouverte') {
      assert.deepEqual(reponse, absente[type], `${type} → ${nom} : la même réponse qu’un établissement qui n’existe pas`);
    }
  }
  /* Le propriétaire de la société validée : proposé sur chaque établissement de sa société, accepté sur chacun, rien n'est écrit. */
  plateau.connecter('P@societe');
  for (const nom of ['A1', 'A2']) {
    assert.ok(proposesSur(plateau, nom).includes('cession.verifier'), `P → ${nom} : « Céder » proposé`);
    verifierLaReponse(plateau, await plateau.appeler('cession.verifier', demande(plateau, nom)), 'permis', null);
  }
  assert.equal(plateau.photo(), photo, 'aucune tentative n’a rien écrit');
});

test('changement_de_siret.verifier : le propriétaire et l’administrateur de tous les établissements, ainsi autorisé, avec leur mot de passe ; un mot de passe faux ou absent, une sélection, un établissement fermé, une société qui n’est plus active, une autre société, un autre espace sont refusés sans rien écrire ; le bouton suit la garde (correction 6)', async () => {
  const plateau = await ouvrirUnePage();
  const { uuids } = plateau;
  const photo = plateau.photo();
  /* Permis, et rien ne s'écrit. */
  for (const [type, compte] of [['P@societe', 'pA'], ['AT@societe', 'adminTousA']]) {
    plateau.connecter(type);
    assert.ok(proposesSur(plateau, 'A2').includes('changement_de_siret.verifier'), `${type} : « Changer de SIRET » proposé`);
    const acceptee = await plateau.appeler('changement_de_siret.verifier', { etablissement: uuids.A2, mot_de_passe: motDePasse(compte) });
    verifierLaReponse(plateau, acceptee, 'permis', null);
    assert.equal(acceptee.confirmation, null);
    assert.equal(plateau.photo(), photo, `${type} : accepté, rien ne s’écrit`);
    /* Un mot de passe faux ou absent : « Le mot de passe est incorrect. », rien n'est écrit. */
    for (const faux of motsDePasseRefuses(compte)) {
      const donnees = { etablissement: uuids.A2 };
      if (faux !== undefined) {
        donnees.mot_de_passe = faux;
      }
      const refusee = await plateau.appeler('changement_de_siret.verifier', donnees);
      verifierLaReponse(plateau, refusee, 'refus.mot_de_passe.incorrect', photo);
      assert.equal(plateau.texte(refusee.refus), 'Le mot de passe est incorrect.');
    }
  }
  /* Une autre société, un autre espace, un établissement hors de la portée : la même réponse qu'un établissement absent. */
  for (const [type, nom, compte, attendu] of [
    ['AS@societe', 'A2', 'adminSelA', 'page.introuvable'], ['PV@societe', 'A2', 'pB', 'page.introuvable'], ['EC@societe', 'A2', 'ecA', 'page.introuvable'],
    ['CP@cabinet', 'A2', 'pC', 'page.introuvable'], ['P@A1', 'A1', 'pA', 'page.pas_ouverte'], ['AT@A1', 'A1', 'adminTousA', 'page.pas_ouverte'],
    ['AS@societe', 'A1', 'adminSelA', 'refus.autorisation:societe.etablissements.gerer'],
  ]) {
    plateau.connecter(type);
    assert.ok(!proposesSur(plateau, nom).includes('changement_de_siret.verifier'), `${type} → ${nom} : « Changer de SIRET » n’est pas proposé`);
    const reponse = await plateau.appeler('changement_de_siret.verifier', { etablissement: uuids[nom], mot_de_passe: motDePasse(compte) });
    verifierLaReponse(plateau, reponse, attendu, photo);
    if (attendu.startsWith('page.')) {
      assert.deepEqual(reponse, await plateau.appeler('changement_de_siret.verifier', { etablissement: UUID_ABSENT, mot_de_passe: motDePasse(compte) }), `${type} → ${nom} : la même réponse qu’un établissement absent`);
    }
  }
  /* Une saisie forgée : le NIC, un SIRET, le statut. */
  plateau.connecter('P@societe');
  await verifierLaSaisieForgee(plateau, 'changement_de_siret.verifier', { etablissement: uuids.A2, mot_de_passe: motDePasse('pA'), nic: '00091' }, /^champ inconnu : nic$/u);
  await verifierLaSaisieForgee(plateau, 'changement_de_siret.verifier', { etablissement: uuids.A2, mot_de_passe: 'faux', siret: SIRET_A3 }, /^champ inconnu : siret$/u);

  /* L'administrateur d'une sélection, autorisé à gérer les établissements : il lui faut l'accès à tous. */
  {
    const selection = await ouvrirUnePage();
    await preparer(selection, [GERER_PAR_AS(selection.uuids)]);
    selection.connecter('AS@societe');
    const avant = selection.photo();
    assert.ok(!proposesSur(selection, 'A1').includes('changement_de_siret.verifier'), 'AS (gérer, sélection) : « Changer de SIRET » n’est pas proposé');
    assert.ok(proposesSur(selection, 'A1').includes('etablissement.fermer'), 'AS (gérer, sélection) : « Fermer » reste proposé');
    verifierLaReponse(selection, await selection.appeler('changement_de_siret.verifier', { etablissement: selection.uuids.A1, mot_de_passe: motDePasse('adminSelA') }), 'refus.autorisation:acces_a_tous_les_etablissements', avant);
    verifierLaReponse(selection, await selection.appeler('changement_de_siret.verifier', { etablissement: selection.uuids.A1, mot_de_passe: 'faux' }), 'refus.autorisation:acces_a_tous_les_etablissements', avant);
  }
  /* Un établissement fermé, une société qui n'est plus active : refusés avant le mot de passe, sans être proposés. */
  for (const [cas, etapes, attendu] of [
    ['A2 fermé', (u) => [fermerA2(u)], 'refus.etablissements.ferme'],
    ['A2 cédé', () => [ecrireDirectement('etablissements', 'A2', { statut: 'ferme', motif_fermeture: 'cession' })], 'refus.etablissements.ferme'],
    ['société suspendue', () => [societeA('suspendue')], 'refus.societe.pas_active'],
  ]) {
    const page = await ouvrirUnePage();
    await preparer(page, etapes(page.uuids));
    for (const [type, compte] of [['P@societe', 'pA'], ['AT@societe', 'adminTousA']]) {
      page.connecter(type);
      const avant = page.photo();
      assert.ok(!proposesSur(page, 'A2').includes('changement_de_siret.verifier'), `${cas}, ${type} : « Changer de SIRET » n’est pas proposé`);
      verifierLaReponse(page, await page.appeler('changement_de_siret.verifier', { etablissement: page.uuids.A2, mot_de_passe: motDePasse(compte) }), attendu, avant);
      verifierLaReponse(page, await page.appeler('changement_de_siret.verifier', { etablissement: page.uuids.A2, mot_de_passe: 'faux' }), attendu, avant);
    }
  }
});

/** La portée d'un administrateur : l'accès à tous, et les uuid de ses établissements, triés. */
function porteeDuCompte(plateau, compte) {
  const lignes = lire(plateau, 'affectations', (ligne) => ligne.user_id === plateau.ids[compte]);
  return {
    tous: lignes.some((ligne) => ligne.etablissement_id === null),
    etablissements: lignes.filter((ligne) => ligne.etablissement_id !== null).map((ligne) => un(plateau, 'etablissements', ligne.etablissement_id).uuid).sort(),
  };
}

test('administrateur.portee : la portée lue à l’ouverture de la fenêtre, changée depuis dans un autre onglet, est refusée sans rien écrire ; la même portée est acceptée (défaut 7)', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const { uuids } = plateau;
  const REFUS = 'refus.autorisations.changees_depuis_l_ouverture';
  const TEXTE = 'Ces autorisations ont changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir leur état.';
  const portee = (donnees) => plateau.appeler('administrateur.portee', { compte: uuids.adminSelA, ...donnees });

  /* Le premier onglet lit la portée de l'administrateur d'une sélection (A1) ; le second y ajoute A2, avec la portée qu'il a lue. */
  const lue = porteeDuCompte(plateau, 'adminSelA');
  assert.deepEqual(lue, { tous: false, etablissements: [uuids.A1] });
  verifierLaReponse(plateau, await portee({ tous: false, etablissements: [uuids.A1, uuids.A2], tous_lu: false, etablissements_lus: [uuids.A1] }), 'permis', null);
  const depuis = porteeDuCompte(plateau, 'adminSelA');
  assert.deepEqual(depuis, { tous: false, etablissements: [uuids.A1, uuids.A2].sort() });
  /* Le premier onglet enregistre ensuite avec la portée qu'il avait lue : refusé, sans rien écrire. De même l'accès à tous
     lu à tort, un établissement en moins ou de trop, et un établissement d'une autre société (le même refus, qui ne dit
     rien d'elle) ; la portée lue se compare avant la portée voulue, même vide. */
  for (const [tousLu, lus, voulue] of [
    [false, [uuids.A1], { tous: false, etablissements: [uuids.A1] }],
    [true, [], { tous: false, etablissements: [uuids.A1] }],
    [true, [uuids.A1, uuids.A2], { tous: true }],
    [false, [uuids.A2], { tous: true }],
    [false, [uuids.A1, uuids.A2, uuids.B1], { tous: false, etablissements: [uuids.A1] }],
    [false, [uuids.A1], { tous: false, etablissements: [] }],
  ]) {
    const photo = plateau.photo();
    const perimee = await portee({ ...voulue, tous_lu: tousLu, etablissements_lus: lus });
    verifierLaReponse(plateau, perimee, REFUS, photo);
    assert.equal(plateau.texte(perimee.refus), TEXTE);
  }
  assert.deepEqual(porteeDuCompte(plateau, 'adminSelA'), depuis, 'l’établissement ajouté dans l’autre onglet n’est pas retiré');
  /* La même portée, dans un autre ordre et avec un doublon : le même ensemble, accepté ; l'administrateur a alors accès à tous. */
  verifierLaReponse(plateau, await portee({ tous: true, tous_lu: false, etablissements_lus: [...depuis.etablissements].reverse().concat(depuis.etablissements[0]) }), 'permis', null);
  assert.deepEqual(porteeDuCompte(plateau, 'adminSelA'), { tous: true, etablissements: [] });
  /* Depuis l'accès à tous : la sélection lue d'avant est refusée, l'accès à tous lu est accepté. */
  const photoTous = plateau.photo();
  verifierLaReponse(plateau, await portee({ tous: false, etablissements: [uuids.A2], tous_lu: false, etablissements_lus: depuis.etablissements }), REFUS, photoTous);
  verifierLaReponse(plateau, await portee({ tous: false, etablissements: [uuids.A2], tous_lu: true, etablissements_lus: [] }), 'permis', null);
  assert.deepEqual(porteeDuCompte(plateau, 'adminSelA'), { tous: false, etablissements: [uuids.A2] });
  /* Sans portée lue (une demande qui ne vient pas d'une fenêtre), le geste reste celui d'avant. */
  verifierLaReponse(plateau, await portee({ tous: false, etablissements: [uuids.A1] }), 'permis', null);
  assert.deepEqual(porteeDuCompte(plateau, 'adminSelA'), lue);
  /* Une portée lue qui n'a pas sa forme, ou dont une moitié manque : une saisie forgée. */
  await verifierLaSaisieForgee(plateau, 'administrateur.portee', { compte: uuids.adminSelA, tous: true, tous_lu: 'non', etablissements_lus: [uuids.A1] }, /tous_lu est un booléen/u);
  await verifierLaSaisieForgee(plateau, 'administrateur.portee', { compte: uuids.adminSelA, tous: true, tous_lu: false, etablissements_lus: uuids.A1 }, /etablissements_lus est une liste de textes/u);
  await verifierLaSaisieForgee(plateau, 'administrateur.portee', { compte: uuids.adminSelA, tous: true, tous_lu: false }, /etablissements_lus est une liste de textes/u);
  await verifierLaSaisieForgee(plateau, 'administrateur.portee', { compte: uuids.adminSelA, tous: true, etablissements_lus: [uuids.A1] }, /tous_lu est un booléen/u);
});

test('chaque clé refus.* du catalogue est atteinte, ou défensive et fermée avant elle', async () => {
  for (const verifier of Object.values(CLES_DEFENSIVES)) {
    await verifier();
  }
  const refus = Object.keys(leCatalogue()).filter((cle) => cle.startsWith('refus.') || cle === 'demonstration.pas_encore');
  const manquantes = refus.filter((cle) => !ATTEINTES.has(cle) && !Object.prototype.hasOwnProperty.call(ATTEINTES_AILLEURS, cle)
    && !Object.prototype.hasOwnProperty.call(CLES_DEFENSIVES, cle));
  assert.deepEqual(manquantes, []);
  Object.keys(ATTEINTES_AILLEURS).forEach((cle) => assert.ok(refus.includes(cle), cle));
  Object.keys(CLES_DEFENSIVES).forEach((cle) => assert.ok(refus.includes(cle), cle));
});
