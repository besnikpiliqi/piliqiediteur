/* Les jetons des demandes (plan, 1.9 ; paiements-et-avoirs.md, comptes-et-equipe.md ; étape 1c) : une demande répétée
   avec le même jeton et le même contenu, par le même compte, rend le résultat déjà enregistré sans rien écrire ; le
   même jeton avec un autre contenu, un autre compte ou un autre geste est refusé (refus.jeton.autre_demande) ; le
   jeton vaut dans sa société (actions_traitees_de_la_societe) ou dans son établissement (actions_traitees), jamais
   au-delà. Une création de compte écrit aussi son jeton et l'empreinte de la demande dans identifiants. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const { ouvrirUnePage, simple } = require('./plateau.js');
const { uuidFictif, empreinte } = require('./contexte.js');

const JETON = uuidFictif(200);
const CREATION = (uuids) => ({ role: 'vendeur', etablissement: uuids.A1, nom: 'Nina Nouvelle' });

function lire(plateau, table, filtre) {
  return simple(plateau.moteur().lire(table, filtre));
}

/** L'id interne du compte que désigne l'uuid d'un résultat (la base seule le connaît). */
function idDuCompte(plateau, uuid) {
  const [compte] = lire(plateau, 'users', { uuid });
  return compte.id;
}

/** L'empreinte d'une demande, calculée ici par node:crypto sur le JSON canonique de la page. */
function empreinteDe(plateau, geste, donnees) {
  return crypto.createHash('sha256').update(plateau.page.Empreinte.json({ geste, donnees }), 'utf8').digest('hex');
}

test('même jeton, même contenu, même compte : le résultat enregistré, sans rien écrire', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const premiere = await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: JETON });
  assert.equal(premiere.ok, true);
  assert.equal(premiere.rejoue, false);
  const photo = plateau.photo();
  const compteurs = JSON.stringify(plateau.moteur().compteurs());
  const seconde = await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: JETON });
  assert.equal(seconde.ok, true);
  assert.equal(seconde.rejoue, true);
  assert.deepEqual(seconde.resultat, premiere.resultat);
  assert.deepEqual(seconde.confirmation, premiere.confirmation);
  assert.equal(plateau.photo(), photo);
  assert.equal(JSON.stringify(plateau.moteur().compteurs()), compteurs);
  assert.equal(lire(plateau, 'users', { name: 'Nina Nouvelle' }).length, 1);
  assert.deepEqual(plateau.consignes, []);
});

test('le rejeu rend l\'état enregistré du compte créé', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const premiere = await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: JETON });
  assert.equal((await plateau.appeler('compte.modifier', { compte: premiere.resultat.uuid, role: 'observateur' })).ok, true);
  const seconde = await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: JETON });
  assert.equal(seconde.rejoue, true);
  assert.equal(seconde.resultat.uuid, premiere.resultat.uuid);
  assert.equal(seconde.resultat.identifiant, premiere.resultat.identifiant);
  assert.equal(seconde.resultat.role, 'observateur');
  assert.equal(seconde.confirmation.cle_message, 'confirmation.compte.creer.observateur');
});

test('même jeton, autre contenu : refusé, rien n\'est écrit', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: JETON })).ok, true);
  const photo = plateau.photo();
  const reponse = await plateau.appeler('compte.creer', { ...CREATION(plateau.uuids), nom: 'Autre Nom' }, { jeton: JETON });
  assert.deepEqual(reponse, { ok: false, refus: { cle_message: 'refus.jeton.autre_demande', parametres: {}, regle: null } });
  assert.equal(plateau.texte(reponse.refus), 'Cette demande a déjà été envoyée avec un autre contenu. Rechargez la page.');
  assert.equal(plateau.photo(), photo);
});

test('même jeton, même contenu, autre compte de la société : refusé', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: JETON })).ok, true);
  plateau.connecter('R@A1');
  const photo = plateau.photo();
  const reponse = await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: JETON });
  assert.equal(reponse.refus.cle_message, 'refus.jeton.autre_demande');
  assert.equal(plateau.photo(), photo);
});

test('même jeton, autre geste : refusé', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: JETON })).ok, true);
  const reponse = await plateau.appeler('administrateur.creer', { nom: 'Ada Admin', tous: true }, { jeton: JETON });
  assert.equal(reponse.refus.cle_message, 'refus.jeton.autre_demande');
});

test('le jeton d\'une demande déjà traitée du monde : refusé dans sa société, libre dans une autre', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const ici = await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: uuidFictif(2) });
  assert.equal(ici.refus.cle_message, 'refus.jeton.autre_demande');
  plateau.connecter('PV@B1');
  const ailleurs = await plateau.appeler('compte.creer', { role: 'vendeur', etablissement: plateau.uuids.B1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(2) });
  assert.equal(ailleurs.ok, true);
  assert.equal(ailleurs.rejoue, false);
  assert.equal(lire(plateau, 'actions_traitees_de_la_societe', { jeton: uuidFictif(2) }).length, 2);
});

test('un refusé n\'inscrit pas son jeton : la demande corrigée passe avec le même jeton', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const refusee = await plateau.appeler('compte.creer', { ...CREATION(plateau.uuids), nom: '' }, { jeton: JETON });
  assert.equal(refusee.refus.cle_message, 'refus.comptes.nom_obligatoire');
  assert.equal(lire(plateau, 'actions_traitees_de_la_societe', { jeton: JETON }).length, 0);
  const corrigee = await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: JETON });
  assert.equal(corrigee.ok, true);
  assert.equal(corrigee.rejoue, false);
});

test('jeton absent ou mal formé : refus.base.structure, détail à la console', async () => {
  for (const options of [{}, { jeton: 'pas-un-uuid' }, { jeton: JETON.toUpperCase() }, { jeton: 42 }]) {
    const plateau = await ouvrirUnePage({ session: 'P@societe' });
    const photo = plateau.photo();
    const reponse = await plateau.appeler('compte.creer', CREATION(plateau.uuids), options);
    assert.deepEqual(reponse, { ok: false, refus: { cle_message: 'refus.base.structure', parametres: {}, regle: null } });
    assert.equal(plateau.photo(), photo);
    assert.equal(plateau.consignes.length, 1);
    assert.equal(simple(plateau.consignes[0][1]).detail.motif, 'jeton');
  }
});

test('un geste sans jeton ignore celui qu\'on lui donne', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const premiere = await plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 }, { jeton: JETON });
  assert.equal(premiere.ok, true);
  assert.equal(lire(plateau, 'actions_traitees_de_la_societe', { jeton: JETON }).length, 0);
  const seconde = await plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 }, { jeton: JETON });
  assert.equal(seconde.refus.cle_message, 'refus.comptes.pas_actif');
});

test('l\'inscription du jeton et l\'identifiant créé gardent le jeton et l\'empreinte de la demande', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const donnees = CREATION(plateau.uuids);
  const reponse = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  const attendue = empreinteDe(plateau, 'compte.creer', donnees);
  const [trace] = lire(plateau, 'actions_traitees_de_la_societe', { jeton: JETON });
  assert.deepEqual({ ...trace, id: null }, {
    id: null, societe_id: plateau.ids.A, jeton: JETON, action: 'compte.creer', user_id: plateau.ids.pA, empreinte_demande: attendue,
    resultat_type: 'utilisateur', resultat_id: idDuCompte(plateau, reponse.resultat.uuid), created_at: plateau.horloge.instant,
  });
  const [identifiant] = lire(plateau, 'identifiants', { user_id: idDuCompte(plateau, reponse.resultat.uuid) });
  assert.equal(identifiant.jeton_de_creation, JETON);
  assert.equal(identifiant.empreinte_de_creation, attendue);
  assert.equal(identifiant.identifiant, reponse.resultat.identifiant);

  const administrateur = await plateau.appeler('administrateur.creer', { nom: 'Ada Admin', tous: true }, { jeton: uuidFictif(201) });
  const [identifiantAdministrateur] = lire(plateau, 'identifiants', { user_id: idDuCompte(plateau, administrateur.resultat.uuid) });
  assert.equal(identifiantAdministrateur.jeton_de_creation, uuidFictif(201));
  assert.equal(identifiantAdministrateur.empreinte_de_creation, empreinteDe(plateau, 'administrateur.creer', { nom: 'Ada Admin', tous: true }));
  const rejeu = await plateau.appeler('administrateur.creer', { nom: 'Ada Admin', tous: true }, { jeton: uuidFictif(201) });
  assert.equal(rejeu.rejoue, true);
  assert.deepEqual(rejeu.resultat, administrateur.resultat);
});

test('l\'identifiant de connexion se tire du secret de la base, jamais de la demande', async () => {
  const AUTRE_SECRET = 'ab'.repeat(32);
  /** L'identifiant que tire la création d'un vendeur dans A1, sur une page neuve du secret donné. */
  async function identifiantTire(secret, jeton, nom) {
    const plateau = await ouvrirUnePage({ session: 'P@societe', secret });
    const reponse = await plateau.appeler('compte.creer', { role: 'vendeur', etablissement: plateau.uuids.A1, nom }, { jeton });
    assert.equal(reponse.ok, true, JSON.stringify(reponse));
    assert.deepEqual(plateau.consignes, []);
    return reponse.resultat.identifiant;
  }
  const premier = await identifiantTire(undefined, JETON, 'Nina Nouvelle');
  assert.match(premier, /^[1-9][0-9]{7}$/u);
  assert.equal(await identifiantTire(undefined, JETON, 'Nina Nouvelle'), premier, 'la même base, la même demande : le même identifiant');
  assert.notEqual(await identifiantTire(AUTRE_SECRET, JETON, 'Nina Nouvelle'), premier, 'un autre secret, la même demande : un autre identifiant');
  assert.equal(await identifiantTire(undefined, uuidFictif(201), 'Paul Autre'), premier, 'un autre jeton et un autre nom ne changent rien au tirage');
});

test('l\'empreinte ne dépend pas de l\'ordre des champs, et change avec leur valeur', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const donnees = CREATION(plateau.uuids);
  const inverses = Object.fromEntries(Object.entries(donnees).reverse());
  assert.equal(empreinteDe(plateau, 'compte.creer', inverses), empreinteDe(plateau, 'compte.creer', donnees));
  assert.equal((await plateau.appeler('compte.creer', donnees, { jeton: JETON })).rejoue, false);
  assert.equal((await plateau.appeler('compte.creer', inverses, { jeton: JETON })).rejoue, true);
  assert.notEqual(empreinteDe(plateau, 'compte.creer', { ...donnees, role: 'observateur' }), empreinteDe(plateau, 'compte.creer', donnees));
});

/* ---------- Le rejeu se contrôle comme une demande neuve (plan, 1.9) ---------- */

const CLE_DE_LA_SESSION = 'piliqi-session';

/**
 * La demande neuve (jeton neuf) puis le rejeu (jeton déjà traité) du même contenu : le rejeu rend exactement la réponse
 * de la demande neuve, refusée, n'écrit rien, compte un seul appel et n'écrit rien à la console. La session de l'onglet
 * est remise avant chaque appel, telle que le stockage la tenait (une session qui ne tient plus s'efface à sa lecture).
 */
async function rejeuCommeNeuve(plateau, donnees, jeton, jetonNeuf, sessionBrute) {
  const photo = plateau.photo();
  const appels = plateau.appels().length;
  plateau.stockage.setItem(CLE_DE_LA_SESSION, sessionBrute);
  const neuve = await plateau.appeler('compte.creer', donnees, { jeton: jetonNeuf });
  plateau.stockage.setItem(CLE_DE_LA_SESSION, sessionBrute);
  const rejeu = await plateau.appeler('compte.creer', donnees, { jeton });
  assert.equal(neuve.ok, false);
  assert.deepEqual(rejeu, neuve);
  assert.equal(plateau.photo(), photo);
  assert.deepEqual(plateau.appels().slice(appels), [{ geste: 'compte.creer', origine: 'geste' }, { geste: 'compte.creer', origine: 'geste' }]);
  assert.deepEqual(plateau.consignes, []);
  return rejeu;
}

test('rejeu après la perte de la portée : introuvable, comme la demande neuve, sans rien rendre du compte', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const cocher = await plateau.appeler('autorisations.cocher', {
    compte: plateau.uuids.adminTousA, autorisations: ['client.view', 'produit.view'],
    autorisations_societe: ['societe.etablissements.gerer', 'societe.responsables.nommer'],
  });
  assert.equal(cocher.ok, true);
  plateau.connecter('AT@societe');
  const donnees = { role: 'responsable', etablissement: plateau.uuids.A2, nom: 'Rita Resp' };
  const premiere = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.equal(premiere.ok, true);
  const sessionDeLAdministrateur = plateau.stockage.getItem(CLE_DE_LA_SESSION);
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('administrateur.portee', { compte: plateau.uuids.adminTousA, tous: false, etablissements: [plateau.uuids.A1] })).ok, true);
  assert.equal((await plateau.appeler('compte.modifier', { compte: premiere.resultat.uuid, role: 'vendeur' })).ok, true);
  const rejeu = await rejeuCommeNeuve(plateau, donnees, JETON, uuidFictif(202), sessionDeLAdministrateur);
  assert.deepEqual(rejeu.refus, { cle_message: 'page.introuvable', parametres: {}, regle: null });
});

test('rejeu après la perte du droit : le refus de la demande neuve, sans l\'identifiant du compte créé', async () => {
  const plateau = await ouvrirUnePage({ session: 'R@A1' });
  const donnees = { role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nouveau Vendeur' };
  const premiere = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.equal(premiere.ok, true);
  const sessionDuResponsable = plateau.stockage.getItem(CLE_DE_LA_SESSION);
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('compte.modifier', { compte: plateau.uuids.respA1, role: 'vendeur' })).ok, true);
  const rejeu = await rejeuCommeNeuve(plateau, donnees, JETON, uuidFictif(203), sessionDuResponsable);
  assert.equal(rejeu.refus.cle_message, 'refus.autorisation');
  assert.equal(JSON.stringify(rejeu).includes(premiere.resultat.identifiant), false);
});

test('rejeu d\'un compte que l\'auteur ne lit plus (nommé responsable depuis) : introuvable, sans son identifiant, rien d\'écrit', async () => {
  const plateau = await ouvrirUnePage({ session: 'R@A1' });
  const donnees = { role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Victor Promu' };
  const premiere = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.equal(premiere.ok, true);
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('compte.nommer_responsable', { compte: premiere.resultat.uuid, etablissement: plateau.uuids.A1 })).ok, true);
  plateau.connecter('R@A1');
  assert.notEqual(plateau.page.Lire.parUuid('users', premiere.resultat.uuid), null);
  assert.equal(simple(plateau.page.Lire.ici('identifiants')).some((ligne) => ligne.identifiant === premiere.resultat.identifiant), false);
  const photo = plateau.photo();
  const appels = plateau.appels().length;
  const rejeu = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.deepEqual(rejeu, { ok: false, refus: { cle_message: 'page.introuvable', parametres: {}, regle: null } });
  assert.equal(JSON.stringify(rejeu).includes(premiere.resultat.identifiant), false);
  assert.equal(plateau.photo(), photo);
  assert.deepEqual(plateau.appels().slice(appels), [{ geste: 'compte.creer', origine: 'geste' }]);
  assert.deepEqual(plateau.consignes, []);
});

test('rejeu d\'un compte devenu administrateur, que l\'auteur ne lit plus : introuvable, sans son identifiant, rien d\'écrit', async () => {
  const plateau = await ouvrirUnePage({ session: 'R@A1' });
  const donnees = { role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Alix Admin' };
  const premiere = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.equal(premiere.ok, true);
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('compte.modifier', { compte: premiere.resultat.uuid, role: 'administrateur', tous: false, etablissements: [plateau.uuids.A1] })).ok, true);
  plateau.connecter('R@A1');
  assert.equal(plateau.page.Lire.parUuid('users', premiere.resultat.uuid), null);
  const photo = plateau.photo();
  const rejeu = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.deepEqual(rejeu, { ok: false, refus: { cle_message: 'page.introuvable', parametres: {}, regle: null } });
  assert.equal(JSON.stringify(rejeu).includes(premiere.resultat.identifiant), false);
  assert.equal(plateau.photo(), photo);
  assert.deepEqual(plateau.consignes, []);
});

test('rejeu pendant la suspension de l\'auteur, puis après sa réactivation : la réponse d\'une demande neuve', async () => {
  const plateau = await ouvrirUnePage({ session: 'R@A1' });
  const donnees = { role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nouveau Vendeur' };
  const premiere = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.equal(premiere.ok, true);
  const sessionDuResponsable = plateau.stockage.getItem(CLE_DE_LA_SESSION);
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('compte.suspendre', { compte: plateau.uuids.respA1 })).ok, true);
  const pendant = await rejeuCommeNeuve(plateau, donnees, JETON, uuidFictif(204), sessionDuResponsable);
  assert.deepEqual(pendant.refus, { cle_message: 'page.introuvable', parametres: {}, regle: null });

  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('compte.reactiver', { compte: plateau.uuids.respA1 })).ok, true);
  plateau.connecter('R@A1');
  const photo = plateau.photo();
  const appels = plateau.appels().length;
  const rejeu = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.equal(rejeu.ok, true);
  assert.equal(rejeu.rejoue, true);
  assert.deepEqual(rejeu.resultat, premiere.resultat);
  assert.equal(plateau.photo(), photo);
  assert.deepEqual(plateau.appels().slice(appels), [{ geste: 'compte.creer', origine: 'geste' }]);
  const neuve = await plateau.appeler('compte.creer', donnees, { jeton: uuidFictif(205) });
  assert.equal(neuve.ok, true);
  assert.equal(neuve.rejoue, false);
  assert.deepEqual(plateau.consignes, []);
});

test('un geste à jeton déclare cible et rejouer, pour que le rejeu se contrôle comme une demande neuve', async () => {
  const plateau = await ouvrirUnePage();
  const sansCible = { espace: 'societe', jeton: 'societe', action: () => ({}), rejouer: () => ({}) };
  const sansRejeu = { espace: 'societe', jeton: 'societe', cible: () => null, action: () => ({}) };
  const sansJeton = { espace: 'societe', jeton: null, cible: () => null, action: () => ({}) };
  [['essai.sans_cible', sansCible], ['essai.sans_rejeu', sansRejeu], ['essai.cible_sans_jeton', sansJeton]].forEach(([nom, definition]) => {
    assert.throws(() => plateau.page.GESTES.declarer(nom, definition), (erreur) => erreur.detail.motif === 'gestes');
  });
});

/* ---------- Jeton d'établissement (actions_traitees) ---------- */

/** Une page dont le catalogue a, pour le test, un geste au jeton d'établissement (comme la vente du module 6). */
async function pageAvecUnGesteDEtablissement(session) {
  const plateau = await ouvrirUnePage({ session });
  plateau.page.GESTES.declarer('essai.jeton_d_etablissement', {
    espace: 'etablissement',
    jeton: 'etablissement',
    cible: () => null,
    action(tx, donnees, ici) {
      tx.modifier('etablissements', ici.etablissement_id, { ville: donnees.ville });
      return { type: 'etablissements', id: ici.etablissement_id };
    },
    rejouer: (tx, trace) => ({ type: 'etablissements', id: trace.resultat_id }),
  });
  return plateau;
}

test('jeton d\'établissement : rejeu dans l\'établissement, sans rien écrire', async () => {
  const plateau = await pageAvecUnGesteDEtablissement('V@A1');
  const premiere = await plateau.appeler('essai.jeton_d_etablissement', { ville: 'Lyon' }, { jeton: JETON });
  assert.equal(premiere.ok, true);
  const [trace] = lire(plateau, 'actions_traitees', { jeton: JETON });
  assert.equal(trace.etablissement_id, plateau.ids.A1);
  assert.equal(trace.user_id, plateau.ids.vendA1);
  const photo = plateau.photo();
  const seconde = await plateau.appeler('essai.jeton_d_etablissement', { ville: 'Lyon' }, { jeton: JETON });
  assert.equal(seconde.rejoue, true);
  assert.deepEqual(seconde.resultat, { type: 'etablissement', uuid: plateau.uuids.A1 });
  assert.equal(plateau.photo(), photo);
  const autre = await plateau.appeler('essai.jeton_d_etablissement', { ville: 'Nice' }, { jeton: JETON });
  assert.equal(autre.refus.cle_message, 'refus.jeton.autre_demande');
  assert.equal(plateau.photo(), photo);
});

test('jeton d\'établissement : celui d\'une demande de A1 est refusé dans A1, libre dans A2', async () => {
  const plateau = await pageAvecUnGesteDEtablissement('V@A1');
  const ici = await plateau.appeler('essai.jeton_d_etablissement', { ville: 'Lyon' }, { jeton: uuidFictif(1) });
  assert.equal(ici.refus.cle_message, 'refus.jeton.autre_demande');
  plateau.connecter('V2@A2');
  const ailleurs = await plateau.appeler('essai.jeton_d_etablissement', { ville: 'Lyon' }, { jeton: uuidFictif(1) });
  assert.equal(ailleurs.ok, true);
  assert.equal(ailleurs.rejoue, false);
  assert.deepEqual(lire(plateau, 'actions_traitees', { jeton: uuidFictif(1) }).map((ligne) => ligne.etablissement_id).sort(), [plateau.ids.A1, plateau.ids.A2].sort());
  assert.equal(lire(plateau, 'actions_traitees', { jeton: uuidFictif(1), etablissement_id: plateau.ids.A1 })[0].empreinte_demande, empreinte(10));
});

test('jeton d\'établissement : le même compte, dans un autre établissement, n\'y retrouve pas sa demande', async () => {
  const plateau = await pageAvecUnGesteDEtablissement('P@A1');
  assert.equal((await plateau.appeler('essai.jeton_d_etablissement', { ville: 'Lyon' }, { jeton: JETON })).rejoue, false);
  plateau.connecter('P@A2');
  const ailleurs = await plateau.appeler('essai.jeton_d_etablissement', { ville: 'Lyon' }, { jeton: JETON });
  assert.equal(ailleurs.ok, true);
  assert.equal(ailleurs.rejoue, false);
  assert.deepEqual(ailleurs.resultat, { type: 'etablissement', uuid: plateau.uuids.A2 });
});

test('un jeton d\'établissement ne se déclare que dans le panneau d\'un établissement', async () => {
  const plateau = await ouvrirUnePage();
  assert.throws(() => plateau.page.GESTES.declarer('essai.jeton_hors_du_panneau', {
    espace: ['etablissement', 'societe'], jeton: 'etablissement', action: () => ({}),
  }), (erreur) => erreur.detail.motif === 'gestes');
});
