/* L'enregistrement dans IndexedDB et les onglets (plan, 1.13 et 1.14 ; D4, D5 ; étape 1c), sur le faux navigateur de
   faux-navigateur.js : rejeu de la surcouche après un rechargement, remise à zéro (version, données, surcouche
   illisible, « Réinitialiser »), quota, journal limité à mille transactions, deux onglets (annonce, rattrapage, même
   jeton en même temps, identifiants qui ne se croisent pas, sans BroadcastChannel), mémoire seule. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { ouvrirUnePage, leMonde, simple, stockageEnMemoire } = require('./plateau.js');
const { fauxIndexedDB, fauxBroadcastChannel, fauxDocument, laisserPasser } = require('./faux-navigateur.js');
const { TABLES_DU_MODULE_1 } = require('./charger.js');
const { uuidFictif } = require('./contexte.js');

const BASE = 'piliqi-demonstration';

/** Un onglet sur le disque partagé, branché aux autres par le canal donné (ou non). */
async function onglet(disque, { session = null, canal = null, document = null, stockage = stockageEnMemoire(), versionSchema = null, empreinteDonnees } = {}) {
  const options = { session, indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange, stockage, versionSchema };
  if (empreinteDonnees !== undefined) {
    options.empreinteDonnees = empreinteDonnees;
  }
  const plateau = await ouvrirUnePage(options);
  plateau.branchement = plateau.page.Onglets.brancher({ BroadcastChannel: canal === null ? null : canal.BroadcastChannel, document });
  return plateau;
}

function meta(disque) {
  const entrees = disque.contenu(BASE, 'meta');
  assert.equal(entrees.length, 1);
  return entrees[0][1];
}

/** La photo du monde, sans rien d'écrit par-dessus. */
async function photoDuMonde() {
  return (await ouvrirUnePage()).photo();
}

/** Le plus grand identifiant numérique jamais pris dans une table, par les compteurs du moteur. */
function compteur(plateau, table) {
  return plateau.moteur().compteurs()[table];
}

async function suspendreObsA1(plateau) {
  const reponse = await plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 });
  assert.equal(reponse.ok, true, JSON.stringify(reponse));
  return reponse;
}

test('la surface publique : ouvrir, reinitialiser, mode, numero, generation ; aucune écriture', async () => {
  const plateau = await ouvrirUnePage();
  assert.deepEqual(Object.keys(plateau.page.Persistance).sort(), ['generation', 'mode', 'numero', 'ouvrir', 'reinitialiser']);
  assert.throws(() => plateau.page.Persistance.ouvrir({}), (erreur) => erreur.detail.motif === 'persistance');
  assert.throws(() => plateau.page.Persistance.ouvrir({ fabrique: () => null, lignesFictives: [], versionSchema: 1, empreinteDonnees: 'x' }), (erreur) => erreur.detail.motif === 'persistance');
});

test('fusionner : pure, dans l\'ordre des transactions puis des changements ; suppression et vidage', async () => {
  const plateau = await ouvrirUnePage();
  const { fusionner, entreesDeLaSurcouche } = plateau.page.__base.persistance;
  const fictives = Object.freeze([
    Object.freeze(['notifications', Object.freeze([Object.freeze({ id: uuidFictif(1), x: 1 }), Object.freeze({ id: uuidFictif(2), x: 2 })])]),
    Object.freeze(['autorisations_societe', Object.freeze([Object.freeze({ societe_id: 1, user_id: 7, autorisation: 'a' })])]),
  ]);
  const surcouche = [
    ...entreesDeLaSurcouche([{ type: 'modification', table: 'notifications', cle: uuidFictif(1), ligne: { id: uuidFictif(1), x: 30 } }], 3),
    ...entreesDeLaSurcouche([
      { type: 'insertion', table: 'notifications', cle: uuidFictif(1), ligne: { id: uuidFictif(1), x: 10 } },
      { type: 'modification', table: 'notifications', cle: uuidFictif(1), ligne: { id: uuidFictif(1), x: 20 } },
      { type: 'suppression', table: 'notifications', cle: uuidFictif(2) },
      { type: 'suppression', table: 'autorisations_societe', cle: { user_id: 7, autorisation: 'a' } },
    ], 2),
  ];
  const resultat = simple(fusionner(fictives, surcouche.map(({ valeur }) => valeur)));
  assert.deepEqual(resultat, [['notifications', [{ id: uuidFictif(1), x: 30 }]], ['autorisations_societe', []]]);
  assert.equal(fictives[0][1].length, 2, 'les lignes fictives ne changent pas');
  const vidage = entreesDeLaSurcouche([{ type: 'vidage', table: 'notifications' }, { type: 'insertion', table: 'notifications', cle: uuidFictif(5), ligne: { id: uuidFictif(5) } }], 4);
  assert.deepEqual(simple(fusionner(fictives, vidage.map(({ valeur }) => valeur))), [['notifications', [{ id: uuidFictif(5) }]], ['autorisations_societe', [{ societe_id: 1, user_id: 7, autorisation: 'a' }]]]);
  assert.deepEqual(simple(vidage.map(({ cle }) => cle)), [['notifications', '\u0000vidage'], ['notifications', JSON.stringify(uuidFictif(5))]]);
});

test('rechargement : la surcouche rejouée sur les lignes fictives redonne les mêmes tables et la même session', async () => {
  const disque = fauxIndexedDB();
  const premier = await onglet(disque, { session: 'P@societe' });
  assert.deepEqual(premier.ouverture, { mode: 'indexeddb', remise_a_zero: null, motif_du_repli: null, bandeau: null, jour_ancre: '2027-12-03', ancre_horloge: '2027-12-03T08:12:00.000Z' });
  await suspendreObsA1(premier);
  const creation = await premier.appeler('compte.creer', { role: 'vendeur', etablissement: premier.uuids.A1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(300) });
  assert.equal((await premier.appeler('autorisations.cocher', { compte: creation.resultat.uuid, autorisations: ['client.view'] })).ok, true);
  assert.equal(premier.page.Persistance.numero(), 3);
  assert.equal(meta(disque).n, 3);
  assert.deepEqual(disque.contenu(BASE, 'journal').map(([cle]) => cle), [1, 2, 3]);

  const recharge = await onglet(disque, { stockage: premier.stockage });
  assert.equal(recharge.ouverture.remise_a_zero, null);
  assert.equal(recharge.photo(), premier.photo());
  assert.deepEqual(simple(recharge.moteur().compteurs()), simple(premier.moteur().compteurs()));
  assert.equal(recharge.page.__base.session.courante().user_id, recharge.ids.pA);
  assert.equal(recharge.page.Persistance.numero(), 3);
  const rejeu = await recharge.appeler('compte.creer', { role: 'vendeur', etablissement: recharge.uuids.A1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(300) });
  assert.equal(rejeu.rejoue, true);
  assert.equal(rejeu.resultat.uuid, creation.resultat.uuid);
  assert.deepEqual([...premier.consignes, ...recharge.consignes], []);
});

test('le journal du disque, rejoué sur un moteur neuf du monde, redonne les mêmes tables', async () => {
  const disque = fauxIndexedDB();
  const plateau = await onglet(disque, { session: 'P@societe' });
  await suspendreObsA1(plateau);
  assert.equal((await plateau.appeler('etablissement.fermer', { etablissement: plateau.uuids.A2, motif: 'temporaire', mot_de_passe: 'Demonstration-pA' })).ok, true);
  const neuf = await ouvrirUnePage();
  disque.contenu(BASE, 'journal').forEach(([, entree]) => neuf.moteur().appliquer(entree.changements));
  assert.equal(neuf.photo(), plateau.photo());
});

test('une autre version du schéma, ou d\'autres données, remet tout à zéro et le dit ; les identifiants ne reviennent pas', async () => {
  for (const changement of [{ versionSchema: 'une-autre-version' }, { empreinteDonnees: 'd-autres-donnees' }]) {
    const disque = fauxIndexedDB();
    const premier = await onglet(disque, { session: 'P@societe' });
    const creation = await premier.appeler('compte.creer', { role: 'vendeur', etablissement: premier.uuids.A1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(300) });
    const idCree = premier.idDe('users', creation.resultat.uuid);
    const generation = meta(disque).generation;
    const nouveau = await onglet(disque, { ...changement, stockage: premier.stockage });
    assert.equal(nouveau.ouverture.remise_a_zero, 'version');
    assert.equal(nouveau.ouverture.bandeau, 'demonstration.remise_a_zero.version');
    assert.equal(nouveau.photo(), await photoDuMonde());
    assert.equal(meta(disque).generation, generation + 1);
    assert.equal(meta(disque).n, 0);
    assert.deepEqual(disque.contenu(BASE, 'lignes'), []);
    assert.deepEqual(disque.contenu(BASE, 'journal'), []);
    assert.ok(compteur(nouveau, 'users') >= idCree, 'un identifiant donné ne revient jamais');
    assert.equal(nouveau.page.__base.session.courante().user_id, nouveau.ids.pA, 'la session d\'un compte du monde tient encore');
  }
});

test('une surcouche illisible remet tout à zéro et le dit', async () => {
  const disque = fauxIndexedDB();
  const premier = await onglet(disque, { session: 'P@societe' });
  await suspendreObsA1(premier);
  disque.ecrireDirectement(BASE, 'lignes', ['users', '"abime"'], { table: 'users', cleTexte: '"abime"', n: 2, rang: 0, ligne: { id: 'abime' } });
  const recharge = await onglet(disque);
  assert.equal(recharge.ouverture.remise_a_zero, 'illisible');
  assert.equal(recharge.ouverture.bandeau, 'demonstration.remise_a_zero.illisible');
  assert.equal(recharge.ouverture.mode, 'indexeddb');
  assert.equal(recharge.photo(), await photoDuMonde());
  assert.deepEqual(disque.contenu(BASE, 'lignes'), []);
  assert.equal((await ouvrirUnePage()).page.Messages.existe(recharge.ouverture.bandeau), true);
});

test('quota dépassé : refus.base.quota, rien n\'a changé, ni en mémoire ni sur le disque ; le geste suivant passe', async () => {
  for (const ecrituresPermises of [0, 1, 2]) {
    const disque = fauxIndexedDB();
    const plateau = await onglet(disque, { session: 'P@societe' });
    const photo = plateau.photo();
    const disqueAvant = JSON.stringify(['meta', 'lignes', 'journal'].map((compartiment) => disque.contenu(BASE, compartiment)));
    disque.regler({ quota: ecrituresPermises });
    const reponse = await plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 });
    assert.deepEqual(reponse, { ok: false, refus: { cle_message: 'refus.base.quota', parametres: {}, regle: null } });
    assert.match(plateau.texte(reponse.refus), /stockage de votre navigateur est plein/u);
    assert.equal(plateau.photo(), photo);
    assert.equal(JSON.stringify(['meta', 'lignes', 'journal'].map((compartiment) => disque.contenu(BASE, compartiment))), disqueAvant);
    assert.equal(plateau.page.Persistance.numero(), 0);
    disque.regler({ quota: null });
    await suspendreObsA1(plateau);
    assert.equal(meta(disque).n, 1);
    assert.deepEqual(plateau.consignes, []);
  }
});

test('un geste refusé n\'écrit rien sur le disque ; un rejeu non plus', async () => {
  const disque = fauxIndexedDB();
  const plateau = await onglet(disque, { session: 'P@societe' });
  assert.equal((await plateau.appeler('compte.reactiver', { compte: plateau.uuids.obsA1 })).refus.cle_message, 'refus.comptes.pas_suspendu');
  assert.equal(meta(disque).n, 0);
  const donnees = { role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nina Nouvelle' };
  await plateau.appeler('compte.creer', donnees, { jeton: uuidFictif(300) });
  assert.equal((await plateau.appeler('compte.creer', donnees, { jeton: uuidFictif(300) })).rejoue, true);
  assert.equal(meta(disque).n, 1);
});

test('le journal garde les mille dernières transactions ; un onglet en retard de plus relit tout', async () => {
  const disque = fauxIndexedDB();
  const premier = await onglet(disque, { session: 'P@societe' });
  const enRetard = await onglet(disque, { session: 'P@A1' });
  for (let rang = 0; rang < 1001; rang += 1) {
    const reponse = await premier.appeler(rang % 2 === 0 ? 'compte.suspendre' : 'compte.reactiver', { compte: premier.uuids.obsA1 });
    assert.equal(reponse.ok, true);
  }
  const cles = disque.contenu(BASE, 'journal').map(([cle]) => cle);
  assert.equal(cles.length, 1000);
  assert.deepEqual([cles[0], cles[cles.length - 1]], [2, 1001]);
  assert.equal(enRetard.page.Persistance.numero(), 0);
  const reponse = await enRetard.appeler('compte.reactiver', { compte: enRetard.uuids.obsA1 });
  assert.equal(reponse.ok, true, JSON.stringify(reponse));
  assert.equal(enRetard.page.Persistance.numero(), 1002);
  const recharge = await onglet(disque);
  assert.equal(enRetard.photo(), recharge.photo());
  assert.equal(enRetard.moteur().un('users', enRetard.ids.obsA1).statut, 'actif');
});

test('un trou dans le journal du disque : l\'onglet en retard ne rejoue pas la suite, il relit toute la surcouche', async () => {
  const disque = fauxIndexedDB();
  const premier = await onglet(disque, { session: 'P@societe' });
  const enRetard = await onglet(disque, { session: 'P@A1' });
  await suspendreObsA1(premier);
  assert.equal((await premier.appeler('etablissement.fermer', { etablissement: premier.uuids.A2, motif: 'temporaire', mot_de_passe: 'Demonstration-pA' })).ok, true);
  assert.equal((await premier.appeler('compte.suspendre', { compte: premier.uuids.vendA1 })).ok, true);
  assert.deepEqual(disque.contenu(BASE, 'journal').map(([cle]) => cle), [1, 2, 3]);
  disque.effacerDirectement(BASE, 'journal', 2);
  assert.equal(enRetard.page.Persistance.numero(), 0);
  const reponse = await enRetard.appeler('compte.reactiver', { compte: enRetard.uuids.obsA1 });
  assert.equal(reponse.ok, true, JSON.stringify(reponse));
  assert.equal(enRetard.moteur().un('etablissements', enRetard.ids.A2).statut, 'ferme', 'la fermeture de A2, dans l\'entrée effacée, est relue');
  assert.equal(enRetard.moteur().un('users', enRetard.ids.vendA1).statut, 'suspendu');
  assert.equal(enRetard.page.Persistance.numero(), 4);
  const recharge = await onglet(disque);
  assert.equal(enRetard.photo(), recharge.photo());
  assert.deepEqual([...premier.consignes, ...enRetard.consignes], []);
});

test('deux onglets : l\'annonce fait rattraper l\'autre, avec l\'origine « onglet »', async () => {
  const disque = fauxIndexedDB();
  const canal = fauxBroadcastChannel();
  const premier = await onglet(disque, { session: 'P@societe', canal });
  const second = await onglet(disque, { session: 'R@A1', canal });
  assert.deepEqual([premier.branchement, second.branchement], ['canal', 'canal']);
  const vus = [];
  second.page.Onglets.ecouter((n) => vus.push(n));
  await suspendreObsA1(premier);
  await laisserPasser();
  assert.deepEqual(simple(canal.envoyes), [{ nom: BASE, donnees: { n: 1 } }]);
  assert.deepEqual(vus, [1]);
  assert.equal(second.photo(), premier.photo());
  assert.deepEqual(second.appels(), [{ geste: 'onglet.rattraper', origine: 'onglet' }]);
  const reponse = await second.appeler('compte.suspendre', { compte: second.uuids.obsA1 });
  assert.equal(reponse.refus.cle_message, 'refus.comptes.pas_actif');
});

test('deux onglets : le même jeton en même temps crée un seul compte', async () => {
  const disque = fauxIndexedDB();
  const canal = fauxBroadcastChannel();
  const premier = await onglet(disque, { session: 'P@societe', canal });
  const second = await onglet(disque, { session: 'P@societe', canal });
  const donnees = { role: 'vendeur', etablissement: premier.uuids.A1, nom: 'Nina Nouvelle' };
  const [a, b] = await Promise.all([
    premier.appeler('compte.creer', donnees, { jeton: uuidFictif(300) }),
    second.appeler('compte.creer', donnees, { jeton: uuidFictif(300) }),
  ]);
  assert.deepEqual([a.ok, b.ok, a.rejoue, b.rejoue], [true, true, false, true]);
  assert.deepEqual(b.resultat, a.resultat);
  await laisserPasser();
  assert.equal(premier.photo(), second.photo());
  assert.equal(premier.moteur().lire('users', { name: 'Nina Nouvelle' }).length, 1);
  assert.equal(meta(disque).n, 1);
});

test('deux onglets : deux créations en même temps prennent des identifiants différents, dans l\'ordre', async () => {
  const disque = fauxIndexedDB();
  const premier = await onglet(disque, { session: 'P@societe' });
  const second = await onglet(disque, { session: 'R@A1' });
  const reponses = await Promise.all([
    premier.appeler('compte.creer', { role: 'vendeur', etablissement: premier.uuids.A1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(301) }),
    second.appeler('compte.creer', { role: 'vendeur', etablissement: second.uuids.A1, nom: 'Noé Nouveau' }, { jeton: uuidFictif(302) }),
    premier.appeler('compte.creer', { role: 'observateur', etablissement: premier.uuids.A1, nom: 'Nadia Nouvelle' }, { jeton: uuidFictif(303) }),
  ]);
  reponses.forEach((reponse) => assert.equal(reponse.ok, true, JSON.stringify(reponse)));
  const ids = reponses.map((reponse, rang) => [premier, second, premier][rang].idDe('users', reponse.resultat.uuid));
  assert.equal(new Set(ids).size, 3);
  assert.equal(new Set(reponses.map((reponse) => reponse.resultat.identifiant)).size, 3);
  assert.deepEqual([...ids].sort((x, y) => x - y), ids);
  assert.equal(meta(disque).n, 3);
  assert.equal((await second.appeler('compte.suspendre', { compte: reponses[2].resultat.uuid })).ok, true, 'le geste a d\'abord rattrapé la création de l\'autre onglet');
  assert.equal(second.moteur().un('users', ids[2]).statut, 'suspendu');
  const recharge = await onglet(disque);
  assert.equal(recharge.photo(), second.photo());
});

test('deux onglets : un rattrapage qui échoue garde son erreur, sans promesse rejetée ; le suivant rattrape tout', async () => {
  const disque = fauxIndexedDB();
  const canal = fauxBroadcastChannel();
  const premier = await onglet(disque, { session: 'P@societe', canal });
  const second = await onglet(disque, { session: 'P@A1', canal });
  const rejets = [];
  const surveiller = (raison) => rejets.push(raison);
  process.on('unhandledRejection', surveiller);
  try {
    const compteur = second.page.globalThis.__appelsServeur;
    second.page.globalThis.__appelsServeur = Object.freeze({ push: () => { throw new Error('compteur indisponible'); } });
    assert.equal((await premier.appeler('compte.suspendre', { compte: premier.uuids.vendA1 })).ok, true);
    await laisserPasser();
    assert.deepEqual(simple(second.page.Onglets.erreur()), { message: 'compteur indisponible' });
    assert.equal(second.consignes.length, 1);
    assert.equal(second.consignes[0][0], 'PILIQI (démonstration) : le rattrapage des onglets a échoué');
    assert.equal(second.moteur().un('users', second.ids.vendA1).statut, 'actif', 'rien n\'est rattrapé');
    second.page.globalThis.__appelsServeur = compteur;
    assert.equal(await second.page.Onglets.rattraper(), 1);
    assert.equal(second.page.Onglets.erreur(), null);
    assert.equal(second.moteur().un('users', second.ids.vendA1).statut, 'suspendu');
    assert.equal(second.photo(), premier.photo());
    await laisserPasser();
    assert.deepEqual(rejets, []);
  } finally {
    process.off('unhandledRejection', surveiller);
  }
});

test('deux onglets sans BroadcastChannel : rattrapage au retour sur l\'onglet, et au début de chaque geste', async () => {
  const disque = fauxIndexedDB();
  const premier = await onglet(disque, { session: 'P@societe' });
  const visibilite = fauxDocument();
  const second = await onglet(disque, { session: 'R@A1', document: visibilite.document });
  assert.equal(second.branchement, 'retour');
  await suspendreObsA1(premier);
  await laisserPasser();
  assert.notEqual(second.photo(), premier.photo());
  visibilite.changerDeVisibilite('hidden');
  await laisserPasser();
  assert.notEqual(second.photo(), premier.photo());
  visibilite.changerDeVisibilite('visible');
  await laisserPasser();
  assert.equal(second.photo(), premier.photo());
  assert.equal(premier.page.Persistance.numero(), 1);
  assert.equal((await premier.appeler('compte.reactiver', { compte: premier.uuids.obsA1 })).ok, true);
  const reponse = await second.appeler('compte.reactiver', { compte: second.uuids.obsA1 });
  assert.equal(reponse.refus.cle_message, 'refus.comptes.pas_suspendu', 'le geste a d\'abord rattrapé l\'autre onglet');
});

test('deux onglets : un compte suspendu dans l\'un perd sa session dans l\'autre', async () => {
  const disque = fauxIndexedDB();
  const canal = fauxBroadcastChannel();
  const proprietaire = await onglet(disque, { session: 'P@societe', canal });
  const observateur = await onglet(disque, { session: 'O@A1', canal });
  assert.equal(observateur.page.__base.session.courante().user_id, observateur.ids.obsA1);
  await suspendreObsA1(proprietaire);
  await laisserPasser();
  assert.equal(observateur.page.__base.session.courante().user_id, null);
  assert.equal(observateur.page.Lire.ici('etablissements').length, 0);
});

test('« Réinitialiser » : tout repart du monde, l\'autre onglet relit tout, aucun identifiant ne revient', async () => {
  const disque = fauxIndexedDB();
  const canal = fauxBroadcastChannel();
  const premier = await onglet(disque, { session: 'P@societe', canal });
  const second = await onglet(disque, { canal });
  const nina = await premier.appeler('compte.creer', { role: 'vendeur', etablissement: premier.uuids.A1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(300) });
  const idDeNina = premier.idDe('users', nina.resultat.uuid);
  await laisserPasser();
  assert.equal((await second.appeler('connexion.demonstration', { compte: nina.resultat.uuid })).ok, true);
  await laisserPasser();
  const generation = meta(disque).generation;
  const compteurs = premier.moteur().compteurs();

  const resultat = simple(await premier.page.Persistance.reinitialiser());
  assert.deepEqual(resultat, { mode: 'indexeddb', bandeau: 'demonstration.reinitialisee', jour_ancre: '2027-12-03', ancre_horloge: '2027-12-03T08:12:00.000Z' });
  assert.equal(meta(disque).generation, generation + 1);
  assert.equal(meta(disque).n, 0);
  assert.deepEqual(disque.contenu(BASE, 'lignes'), []);
  assert.deepEqual(disque.contenu(BASE, 'journal'), []);
  const monde = await photoDuMonde();
  assert.equal(premier.photo(), monde);
  assert.deepEqual(simple(canal.envoyes).map(({ donnees }) => donnees.n).slice(-1), [0]);
  await laisserPasser();
  assert.equal(second.photo(), monde);
  assert.equal(second.page.Persistance.generation(), generation + 1);
  assert.equal(second.page.__base.session.courante().user_id, null, 'la session d\'un compte qui n\'existe plus ne tient plus');

  TABLES_DU_MODULE_1.forEach((table) => {
    if (compteurs[table] !== undefined) {
      assert.ok(premier.moteur().compteurs()[table] >= compteurs[table], table);
    }
  });
  const noe = await premier.appeler('compte.creer', { role: 'vendeur', etablissement: premier.uuids.A1, nom: 'Noé Nouveau' }, { jeton: uuidFictif(301) });
  assert.ok(premier.idDe('users', noe.resultat.uuid) > idDeNina, 'l\'identifiant de Nina n\'est pas redonné');
  await laisserPasser();
  assert.equal(second.page.__base.session.courante().user_id, null);
  assert.equal(second.photo(), premier.photo());
});

test('mémoire seule : sans IndexedDB, ou quand il échoue, la démonstration marche et le dit', async () => {
  const sans = await ouvrirUnePage({ session: 'P@societe' });
  assert.deepEqual(sans.ouverture, { mode: 'memoire', remise_a_zero: null, motif_du_repli: 'absent', bandeau: 'demonstration.memoire_seule', jour_ancre: '2027-12-03', ancre_horloge: '2027-12-03T08:12:00.000Z' });
  for (const ouverture of ['leve', 'erreur']) {
    const disque = fauxIndexedDB();
    disque.regler({ ouverture });
    const plateau = await onglet(disque, { session: 'P@societe' });
    assert.equal(plateau.ouverture.mode, 'memoire');
    assert.equal(plateau.ouverture.motif_du_repli, 'ouverture');
    assert.equal(plateau.page.Persistance.mode(), 'memoire');
    assert.equal(plateau.page.__base.serveur.mode(), 'memoire');
    await suspendreObsA1(plateau);
    assert.equal(plateau.moteur().un('users', plateau.ids.obsA1).statut, 'suspendu');
    const recharge = await onglet(disque, { stockage: plateau.stockage });
    assert.equal(recharge.photo(), await photoDuMonde(), 'rien ne se garde en mémoire seule');
  }
});

test('« Réinitialiser » en mémoire seule', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const creation = await plateau.appeler('compte.creer', { role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(300) });
  const idCree = plateau.idDe('users', creation.resultat.uuid);
  const resultat = simple(await plateau.page.Persistance.reinitialiser());
  assert.deepEqual(resultat, { mode: 'memoire', bandeau: 'demonstration.reinitialisee', jour_ancre: '2027-12-03', ancre_horloge: '2027-12-03T08:12:00.000Z' });
  assert.equal(plateau.photo(), await photoDuMonde());
  assert.ok(compteur(plateau, 'users') >= idCree);
  const { lignes } = leMonde();
  assert.equal(plateau.moteur().lignes('users').length, lignes.find(([table]) => table === 'users')[1].length);
});

test('« Réinitialiser » attend la fin du geste en cours', async () => {
  const disque = fauxIndexedDB();
  const plateau = await onglet(disque, { session: 'P@societe' });
  const geste = plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 });
  const remise = plateau.page.Persistance.reinitialiser();
  const reponse = await geste;
  await remise;
  assert.equal(reponse.ok, true);
  assert.equal(plateau.moteur().un('users', plateau.ids.obsA1).statut, 'actif');
  assert.equal(meta(disque).n, 0);
});
