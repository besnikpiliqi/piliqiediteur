/* La fermeture des sessions d'un compte (comptes-et-equipe.md, « Suspension et retrait » et « Accès perdu » ; décision
   de Claude du 08/12/2026 ; étape 1d) : la suspension, le retrait et l'accès redonné ferment aussitôt toutes les
   sessions du compte, dans tous les onglets ; elles ne reviennent pas à la réactivation ni à la réintégration, et la
   personne se reconnecte. Un seul mécanisme : users.numero_des_sessions, que le geste augmente de un dans la même
   écriture que le statut ou l'accès, et que chaque session porte depuis sa connexion.

   Le piège : Session.courante() efface une session qui ne tient plus. Un onglet qui la lit pendant la suspension
   l'efface, et sa fermeture ne prouverait rien. Les onglets décisifs ne lisent donc rien entre la fermeture et la
   réouverture, et les sessions d'avant se gardent en texte brut, telles que le stockage de l'onglet les tient, puis
   se remettent après la réouverture. Les sessions des autres comptes se contrôlent par __base.sessions.valider, qui ne
   les efface pas. Heure fixe, uuid déterministes : rien ne dépend du hasard ni de l'heure réelle. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { ouvrirUnePage, SESSIONS, simple } = require('./plateau.js');
const { fauxIndexedDB, fauxBroadcastChannel, laisserPasser } = require('./faux-navigateur.js');
const { uuidFictif } = require('./contexte.js');

const BASE = 'piliqi-demonstration';
const CLE = 'piliqi-session';

/** Un onglet sur le disque partagé, branché aux autres par le canal. */
async function onglet(disque, canal, session) {
  const plateau = await ouvrirUnePage({ session, indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange });
  plateau.page.Onglets.brancher({ BroadcastChannel: canal.BroadcastChannel, document: null });
  return plateau;
}

/** La session brute d'un type de compte, en texte, telle que le stockage de l'onglet la tiendrait après sa connexion. */
function sessionBrute(plateau, type) {
  const avant = plateau.stockage.getItem(CLE);
  plateau.connecter(type);
  const brute = plateau.stockage.getItem(CLE);
  if (avant === null) {
    plateau.stockage.removeItem(CLE);
  } else {
    plateau.stockage.setItem(CLE, avant);
  }
  return brute;
}

/** Les sessions brutes de plusieurs types de compte : { type: texte }. */
function sessionsBrutes(plateau, types) {
  return Object.fromEntries(types.map((type) => [type, sessionBrute(plateau, type)]));
}

/** Vrai quand la session brute tient encore d'après les tables, sans rien effacer. */
function tient(plateau, brute) {
  return plateau.page.__base.sessions.valider(plateau.moteur(), JSON.parse(brute)) !== null;
}

/** Remet une session brute dans le stockage de l'onglet, et rend la session courante qui en résulte. */
function remettre(plateau, brute) {
  plateau.stockage.setItem(CLE, brute);
  return simple(plateau.page.__base.session.courante());
}

function numero(plateau, nom) {
  return plateau.moteur().un('users', plateau.ids[nom]).numero_des_sessions;
}

/** Joue un geste dans la session du type donné ; il doit passer. */
async function reussir(plateau, type, geste, donnees) {
  plateau.connecter(type);
  const reponse = await plateau.appeler(geste, donnees);
  assert.equal(reponse.ok, true, `${type} ${geste} : ${JSON.stringify(reponse)}`);
  return reponse;
}

/** La session de l'onglet se refuse comme toute session qui ne tient plus : public, effacée, page introuvable. */
async function verifierFermee(plateau) {
  assert.equal(plateau.page.__base.session.courante().user_id, null);
  assert.equal(plateau.stockage.getItem(CLE), null);
  assert.equal(plateau.page.Lire.ici('etablissements').length, 0);
  const reponse = await plateau.appeler('notification.lue', { notification: uuidFictif(3) });
  assert.equal(reponse.refus.cle_message, 'page.introuvable');
}

/** La personne se reconnecte par « Qui regarde » et arrive dans son espace, avec le numéro des sessions du compte. */
async function verifierLaReconnexion(plateau, nom, espace) {
  plateau.connecter('public');
  const reponse = await plateau.appeler('connexion.demonstration', { compte: plateau.uuids[nom] });
  assert.equal(reponse.ok, true, `${nom} : ${JSON.stringify(reponse)}`);
  const session = simple(plateau.page.__base.session.courante());
  assert.deepEqual([session.user_id, session.espace], [plateau.ids[nom], espace], nom);
  assert.equal(JSON.parse(plateau.stockage.getItem(CLE)).numero_des_sessions, numero(plateau, nom), nom);
}

/* ---------- Deux onglets ---------- */

[
  ['suspension, puis réactivation', 'compte.suspendre', 'compte.reactiver', 'suspendu'],
  ['retrait, puis réintégration', 'compte.retirer', 'compte.reintegrer', 'retire'],
].forEach(([cas, fermer, rouvrir, statut]) => {
  test(`deux onglets : ${cas} ; les sessions du compte ne reviennent pas, une nouvelle connexion marche`, async () => {
    const disque = fauxIndexedDB();
    const canal = fauxBroadcastChannel();
    const proprietaire = await onglet(disque, canal, 'P@societe');
    const premier = await onglet(disque, canal, 'O@A1');
    const second = await onglet(disque, canal, 'O@A1');
    const responsable = await onglet(disque, canal, 'R@A1');
    assert.equal(premier.page.__base.session.courante().user_id, premier.ids.obsA1);
    const dAvant = second.stockage.getItem(CLE);
    assert.equal(JSON.parse(dAvant).numero_des_sessions, 0);

    await reussir(proprietaire, 'P@societe', fermer, { compte: proprietaire.uuids.obsA1 });
    await laisserPasser();
    assert.equal(numero(premier, 'obsA1'), 1, 'l\'autre onglet a rattrapé la fermeture');
    const journal = disque.contenu(BASE, 'journal');
    const ecritures = journal[journal.length - 1][1].changements.filter((changement) => changement.table === 'users');
    assert.equal(ecritures.length, 1, 'une seule écriture du compte, dans la transaction du geste');
    assert.deepEqual([ecritures[0].ligne.statut, ecritures[0].ligne.numero_des_sessions, ecritures[0].ligne.remember_token], [statut, 1, null]);
    await verifierFermee(premier);

    await reussir(proprietaire, 'P@societe', rouvrir, { compte: proprietaire.uuids.obsA1 });
    await laisserPasser();
    assert.equal(numero(second, 'obsA1'), 1, 'la réouverture ne change pas le numéro');
    assert.equal(second.stockage.getItem(CLE), dAvant, 'le second onglet n\'a rien lu pendant la fermeture');
    await verifierFermee(second);
    assert.equal(remettre(premier, dAvant).user_id, null, 'la session d\'avant, remise, reste fermée');

    const connexion = await second.appeler('connexion.demonstration', { compte: second.uuids.obsA1 });
    assert.equal(connexion.ok, true, JSON.stringify(connexion));
    assert.equal(connexion.confirmation.cle_message, 'confirmation.connexion.premiere');
    assert.deepEqual([second.page.__base.session.courante().user_id, second.page.__base.session.courante().etablissement_id], [second.ids.obsA1, second.ids.A1]);
    assert.equal(JSON.parse(second.stockage.getItem(CLE)).numero_des_sessions, 1);
    assert.equal(second.page.Lire.ici('etablissements').length, 1);
    assert.equal(premier.page.__base.session.courante().user_id, null, 'la connexion d\'un onglet n\'ouvre pas l\'autre');

    assert.equal(responsable.page.__base.session.courante().user_id, responsable.ids.respA1, 'la session du responsable de l\'établissement reste ouverte');
    assert.equal((await responsable.appeler('espace.ouvrir', { espace: 'etablissement', etablissement: responsable.uuids.A1 })).ok, true);
    assert.equal(proprietaire.page.__base.session.courante().user_id, proprietaire.ids.pA, 'la session de l\'auteur reste ouverte');
    assert.deepEqual([...proprietaire.consignes, ...premier.consignes, ...second.consignes, ...responsable.consignes], []);
  });
});

test('deux onglets : l\'accès redonné ferme les sessions du compte dans l\'autre onglet ; la personne se reconnecte', async () => {
  const disque = fauxIndexedDB();
  const canal = fauxBroadcastChannel();
  const responsable = await onglet(disque, canal, 'R@A1');
  const vendeuse = await onglet(disque, canal, 'V@A1');
  const dAvant = vendeuse.stockage.getItem(CLE);
  await reussir(responsable, 'R@A1', 'compte.redonner_acces', { compte: responsable.uuids.vendA1, present: false });
  await laisserPasser();
  assert.equal(numero(vendeuse, 'vendA1'), 1);
  assert.equal(vendeuse.stockage.getItem(CLE), dAvant);
  await verifierFermee(vendeuse);
  await verifierLaReconnexion(vendeuse, 'vendA1', 'etablissement');
  assert.equal(remettre(vendeuse, dAvant).user_id, null, 'la session d\'avant l\'accès redonné reste fermée');
  assert.deepEqual([...responsable.consignes, ...vendeuse.consignes], []);
});

/* ---------- Les sessions des autres comptes restent ouvertes ---------- */

const AUTRES = Object.freeze(['P@societe', 'P@A1', 'AT@societe', 'AT@A2', 'AS@A1', 'R@A1', 'V@A1', 'V2@A2', 'EC@societe', 'PV@B1', 'VB@B1', 'CP@cabinet', 'MC@C1']);

test('les sessions des autres comptes (même établissement, autre établissement, même société, autre société, cabinet) restent ouvertes', async () => {
  const plateau = await ouvrirUnePage();
  const autres = sessionsBrutes(plateau, AUTRES);
  const observateur = sessionBrute(plateau, 'O@A1');
  const etapes = [
    ['R@A1', 'compte.suspendre', { compte: plateau.uuids.obsA1 }],
    ['R@A1', 'compte.reactiver', { compte: plateau.uuids.obsA1 }],
    ['P@societe', 'compte.retirer', { compte: plateau.uuids.obsA1 }],
    ['P@societe', 'compte.reintegrer', { compte: plateau.uuids.obsA1 }],
    ['P@A1', 'compte.redonner_acces', { compte: plateau.uuids.obsA1, present: false }],
  ];
  for (const [type, geste, donnees] of etapes) {
    await reussir(plateau, type, geste, donnees);
    Object.entries(autres).forEach(([autre, brute]) => assert.equal(tient(plateau, brute), true, `${geste} : la session ${autre} reste ouverte`));
    assert.equal(tient(plateau, observateur), false, `${geste} : la session de l'observateur reste fermée`);
  }
  assert.equal(numero(plateau, 'obsA1'), 3, 'suspension, retrait et accès redonné : trois fermetures');
  AUTRES.forEach((type) => assert.equal(numero(plateau, SESSIONS[type][0]), 0, type));
  assert.deepEqual(plateau.consignes, []);
});

/* ---------- Les auteurs, dans les limites de leurs droits ---------- */

/** Le propriétaire autorise adminTousA, ou adminSelA dans sa sélection (A1), à nommer et retirer les responsables. */
const NOMMER_PAR_AT = ['P@societe', 'autorisations.cocher', (uuids) => ({
  compte: uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: ['societe.responsables.nommer'],
})];
const NOMMER_PAR_AS = ['P@societe', 'autorisations.cocher', (uuids) => ({
  compte: uuids.adminSelA, etablissement: uuids.A1, autorisations: ['livre_police.inscrire'], autorisations_societe: ['societe.responsables.nommer'],
})];

/**
 * Chaque fermeture permise : [auteur, compte visé, fermeture, auteur de la réouverture, réouverture, type de la
 * session du compte visé, espace de sa reconnexion, gestes qui préparent le cas].
 */
const FERMETURES = [
  ['P@societe', 'vendA1', 'compte.suspendre', 'P@societe', 'compte.reactiver', 'V@A1', 'etablissement', []],
  ['P@societe', 'respA1', 'compte.suspendre', 'P@societe', 'compte.reactiver', 'R@A1', 'etablissement', []],
  ['P@societe', 'adminSelA', 'compte.suspendre', 'P@societe', 'compte.reactiver', 'AS@A1', 'societe', []],
  ['P@societe', 'adminTousA', 'compte.retirer', 'P@societe', 'compte.reintegrer', 'AT@societe', 'societe', []],
  ['P@societe', 'ecA', 'compte.suspendre', 'P@societe', 'compte.reactiver', 'EC@societe', 'societe', []],
  ['P@A1', 'respA1', 'compte.retirer', 'P@societe', 'compte.reintegrer', 'R@A1', 'etablissement', []],
  ['P@A2', 'vendA2', 'compte.retirer', 'P@A2', 'compte.reintegrer', 'V2@A2', 'etablissement', []],
  ['PV@B1', 'vendB1', 'compte.suspendre', 'PV@societe', 'compte.reactiver', 'VB@B1', 'etablissement', []],
  ['CP@cabinet', 'mcC', 'compte.suspendre', 'CP@cabinet', 'compte.reactiver', 'MC@C1', 'cabinet', []],
  ['R@A1', 'vendA1', 'compte.suspendre', 'R@A1', 'compte.reactiver', 'V@A1', 'etablissement', []],
  ['R@A1', 'obsA1', 'compte.retirer', 'R@A1', 'compte.reintegrer', 'O@A1', 'etablissement', []],
  ['AT@societe', 'respA1', 'compte.retirer', 'P@societe', 'compte.reintegrer', 'R@A1', 'etablissement', [NOMMER_PAR_AT]],
  ['AT@societe', 'respA1', 'compte.retirer', 'AT@societe', 'compte.reintegrer', 'R@A1', 'etablissement', [NOMMER_PAR_AT]],
  ['AT@societe', 'respA1', 'compte.retirer', 'AS@societe', 'compte.reintegrer', 'R@A1', 'etablissement', [NOMMER_PAR_AT, NOMMER_PAR_AS]],
];

FERMETURES.forEach(([auteur, nom, fermer, rouvreur, rouvrir, type, espace, preparation]) => {
  test(`${auteur} : ${fermer} de ${nom} ferme ses sessions ; ${rouvreur} : ${rouvrir} ne les rouvre pas ; ${nom} se reconnecte`, async () => {
    const plateau = await ouvrirUnePage();
    for (const [qui, geste, donnees] of preparation) {
      await reussir(plateau, qui, geste, donnees(plateau.uuids));
    }
    const dAvant = sessionBrute(plateau, type);
    const autres = sessionsBrutes(plateau, AUTRES.filter((autre) => SESSIONS[autre][0] !== nom));
    assert.equal(tient(plateau, dAvant), true);
    const avant = numero(plateau, nom);

    await reussir(plateau, auteur, fermer, { compte: plateau.uuids[nom] });
    assert.equal(numero(plateau, nom), avant + 1);
    assert.equal(plateau.moteur().un('users', plateau.ids[nom]).remember_token, null);
    assert.equal(tient(plateau, dAvant), false);
    await reussir(plateau, rouvreur, rouvrir, { compte: plateau.uuids[nom] });
    assert.equal(numero(plateau, nom), avant + 1, 'la réouverture ne change pas le numéro');
    assert.equal(plateau.moteur().un('users', plateau.ids[nom]).statut, 'actif');
    assert.equal(tient(plateau, dAvant), false, 'la session d\'avant ne revient pas');
    assert.equal(remettre(plateau, dAvant).user_id, null);
    assert.equal(plateau.stockage.getItem(CLE), null);
    Object.entries(autres).forEach(([autre, brute]) => assert.equal(tient(plateau, brute), true, `la session ${autre} reste ouverte`));

    await verifierLaReconnexion(plateau, nom, espace);
    assert.equal(tient(plateau, plateau.stockage.getItem(CLE)), true);
    assert.deepEqual(plateau.consignes, []);
  });
});

/**
 * Les gestes refusés ne ferment rien : [auteur, geste, compte visé, refus attendu, gestes qui préparent le cas]. Le
 * numéro des sessions du compte visé ne change pas, sa session tient, et l'auteur garde la sienne.
 */
const REFUS = [
  ['AT@societe', 'compte.suspendre', 'respA1', 'refus.autorisation', [NOMMER_PAR_AT]],
  ['AT@societe', 'compte.retirer', 'respA1', 'refus.autorisation', []],
  ['AT@societe', 'compte.suspendre', 'vendA1', 'refus.autorisation', []],
  ['AS@A1', 'compte.retirer', 'obsA1', 'refus.autorisation', []],
  ['AT@societe', 'compte.suspendre', 'adminSelA', 'page.introuvable', []],
  ['AT@societe', 'compte.redonner_acces', 'vendA1', 'refus.autorisation', []],
  ['R@A1', 'compte.suspendre', 'respA1', 'refus.comptes.ni_soi_ni_le_proprietaire', []],
  ['R@A1', 'compte.suspendre', 'adminSelA', 'page.introuvable', []],
  ['R@A1', 'compte.suspendre', 'vendA2', 'page.introuvable', []],
  ['R@A1', 'compte.suspendre', 'pA', 'page.introuvable', []],
  ['V@A1', 'compte.suspendre', 'obsA1', 'page.introuvable', []],
  ['O@A1', 'compte.retirer', 'obsA1', 'refus.comptes.ni_soi_ni_le_proprietaire', []],
  ['V2@A2', 'compte.suspendre', 'vendA1', 'page.introuvable', []],
  ['VB@B1', 'compte.suspendre', 'obsA1', 'page.introuvable', []],
  ['PV@societe', 'compte.retirer', 'vendA1', 'page.introuvable', []],
  ['CP@cabinet', 'compte.suspendre', 'vendA1', 'page.introuvable', []],
  ['EC@societe', 'compte.suspendre', 'vendA1', 'page.introuvable', []],
  ['P@societe', 'compte.suspendre', 'pA', 'refus.comptes.ni_soi_ni_le_proprietaire', []],
  ['public', 'compte.suspendre', 'vendA1', 'page.introuvable', []],
];

const TYPE_DU_COMPTE = Object.freeze({
  respA1: 'R@A1', vendA1: 'V@A1', obsA1: 'O@A1', adminSelA: 'AS@A1', vendA2: 'V2@A2', pA: 'P@societe',
});

REFUS.forEach(([auteur, geste, nom, attendu, preparation]) => {
  test(`refusé, rien ne se ferme : ${auteur} ${geste} de ${nom} (${attendu})`, async () => {
    const plateau = await ouvrirUnePage();
    for (const [qui, gestePrepare, donnees] of preparation) {
      await reussir(plateau, qui, gestePrepare, donnees(plateau.uuids));
    }
    const visee = sessionBrute(plateau, TYPE_DU_COMPTE[nom]);
    const sienne = auteur === 'public' ? null : sessionBrute(plateau, auteur);
    plateau.connecter(auteur);
    const donnees = geste === 'compte.redonner_acces' ? { compte: plateau.uuids[nom], present: false } : { compte: plateau.uuids[nom] };
    const reponse = await plateau.appeler(geste, donnees);
    assert.equal(reponse.ok, false, JSON.stringify(reponse));
    assert.equal(reponse.refus.cle_message, attendu);
    assert.equal(numero(plateau, nom), 0);
    assert.equal(tient(plateau, visee), true, 'la session du compte visé reste ouverte');
    if (sienne !== null) {
      assert.equal(tient(plateau, sienne), true, 'l\'auteur garde sa session');
    }
    assert.deepEqual(plateau.consignes, []);
  });
});

test('une réactivation refusée (décision du propriétaire) ne change rien : la session reste fermée, le numéro aussi', async () => {
  const plateau = await ouvrirUnePage();
  const dAvant = sessionBrute(plateau, 'V@A1');
  await reussir(plateau, 'P@societe', 'compte.suspendre', { compte: plateau.uuids.vendA1 });
  plateau.connecter('R@A1');
  const reponse = await plateau.appeler('compte.reactiver', { compte: plateau.uuids.vendA1 });
  assert.equal(reponse.refus.cle_message, 'refus.comptes.decision_du_proprietaire');
  assert.equal(numero(plateau, 'vendA1'), 1);
  assert.equal(tient(plateau, dAvant), false);
});

/* ---------- Fermetures répétées, à la même heure ---------- */

test('fermer, rouvrir, se reconnecter, fermer de nouveau, à la même heure : chaque fermeture ferme la session ouverte entre-temps', async () => {
  const plateau = await ouvrirUnePage();
  const premiere = sessionBrute(plateau, 'O@A1');
  await reussir(plateau, 'R@A1', 'compte.suspendre', { compte: plateau.uuids.obsA1 });
  await reussir(plateau, 'R@A1', 'compte.reactiver', { compte: plateau.uuids.obsA1 });
  await verifierLaReconnexion(plateau, 'obsA1', 'etablissement');
  const deuxieme = plateau.stockage.getItem(CLE);
  assert.equal(JSON.parse(deuxieme).numero_des_sessions, 1);
  assert.equal(JSON.parse(deuxieme).connecte_le, plateau.horloge.instant, 'la nouvelle session s\'ouvre à l\'heure fixe des tests');

  await reussir(plateau, 'R@A1', 'compte.suspendre', { compte: plateau.uuids.obsA1 });
  assert.equal(plateau.moteur().un('users', plateau.ids.obsA1).updated_at, JSON.parse(deuxieme).connecte_le, 'la seconde fermeture tombe à l\'heure de la connexion');
  await reussir(plateau, 'R@A1', 'compte.reactiver', { compte: plateau.uuids.obsA1 });
  assert.equal(numero(plateau, 'obsA1'), 2);
  assert.equal(tient(plateau, premiere), false);
  assert.equal(tient(plateau, deuxieme), false, 'la session ouverte entre les deux fermetures, à la même heure, est fermée');
  await verifierLaReconnexion(plateau, 'obsA1', 'etablissement');
  assert.equal(JSON.parse(plateau.stockage.getItem(CLE)).numero_des_sessions, 2);
});

test('retirer un compte suspendu ferme de nouveau ; le réintégrer ne rouvre rien', async () => {
  const plateau = await ouvrirUnePage();
  const dAvant = sessionBrute(plateau, 'V@A1');
  await reussir(plateau, 'P@societe', 'compte.suspendre', { compte: plateau.uuids.vendA1 });
  await reussir(plateau, 'P@societe', 'compte.retirer', { compte: plateau.uuids.vendA1 });
  assert.equal(numero(plateau, 'vendA1'), 2);
  await reussir(plateau, 'P@societe', 'compte.reintegrer', { compte: plateau.uuids.vendA1 });
  assert.equal(numero(plateau, 'vendA1'), 2);
  assert.equal(tient(plateau, dAvant), false);
  await verifierLaReconnexion(plateau, 'vendA1', 'etablissement');
});

test('un compte suspendu ne se connecte pas, même avec une session au bon numéro ; réactivé, il se connecte', async () => {
  const plateau = await ouvrirUnePage();
  await reussir(plateau, 'P@societe', 'compte.suspendre', { compte: plateau.uuids.obsA1 });
  plateau.connecter('public');
  const refus = await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.obsA1 });
  assert.equal(refus.refus.cle_message, 'refus.connexion.impossible');
  const forgee = sessionBrute(plateau, 'O@A1');
  assert.equal(JSON.parse(forgee).numero_des_sessions, 1, 'le numéro du compte, après la suspension');
  assert.equal(tient(plateau, forgee), false, 'le statut refuse la session, même au bon numéro');
  await reussir(plateau, 'P@societe', 'compte.reactiver', { compte: plateau.uuids.obsA1 });
  await verifierLaReconnexion(plateau, 'obsA1', 'etablissement');
});

test('un rejeu du même geste ne ferme pas deux fois, et la déconnexion ne change pas le numéro', async () => {
  const plateau = await ouvrirUnePage();
  await reussir(plateau, 'R@A1', 'compte.suspendre', { compte: plateau.uuids.obsA1 });
  plateau.connecter('R@A1');
  const deuxieme = await plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 });
  assert.equal(deuxieme.refus.cle_message, 'refus.comptes.pas_actif');
  assert.equal(numero(plateau, 'obsA1'), 1);
  await reussir(plateau, 'R@A1', 'deconnexion', {});
  assert.equal(numero(plateau, 'respA1'), 0);
});
