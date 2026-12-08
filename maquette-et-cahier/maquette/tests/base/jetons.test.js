/* Les jetons des demandes (plan, 1.9 ; paiements-et-avoirs.md, comptes-et-equipe.md ; étape 1c) : une demande répétée
   avec le même jeton et le même contenu, par le même compte, rend le résultat déjà enregistré sans rien écrire ; le
   même jeton avec un autre contenu, un autre compte ou un autre geste est refusé (refus.jeton.autre_demande) ; le
   jeton vaut dans sa société (actions_traitees_de_la_societe) ou dans son établissement (actions_traitees), jamais
   au-delà. Une création de compte écrit aussi son jeton et l'empreinte de la demande dans identifiants.
   Le rejeu se contrôle comme une demande neuve : pour chaque type d'auteur, sans changement, il rend le résultat
   enregistré, identifiant compris ; pour chaque geste à jeton du catalogue, un auteur retiré, suspendu, hors de sa
   portée ou privé d'un droit ou d'une case reçoit exactement la réponse d'une demande neuve. Le serveur relit la ligne
   de la trace et celle que le rejeu rend, contrôle la cible au rejeu, et ne donne pas la transaction au rejeu. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const { ouvrirUnePage, simple, leMonde } = require('./plateau.js');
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
async function rejeuCommeNeuve(plateau, geste, donnees, jeton, jetonNeuf, sessionBrute) {
  const photo = plateau.photo();
  const appels = plateau.appels().length;
  plateau.stockage.setItem(CLE_DE_LA_SESSION, sessionBrute);
  const neuve = await plateau.appeler(geste, donnees, { jeton: jetonNeuf });
  plateau.stockage.setItem(CLE_DE_LA_SESSION, sessionBrute);
  const rejeu = await plateau.appeler(geste, donnees, { jeton });
  assert.equal(neuve.ok, false);
  assert.deepEqual(rejeu, neuve);
  assert.equal(plateau.photo(), photo);
  assert.deepEqual(plateau.appels().slice(appels), [{ geste, origine: 'geste' }, { geste, origine: 'geste' }]);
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
  const sansChangement = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.deepEqual(sansChangement, { ...premiere, rejoue: true }, 'avant la perte de la portée, le rejeu rend le résultat enregistré, identifiant compris');
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('administrateur.portee', { compte: plateau.uuids.adminTousA, tous: false, etablissements: [plateau.uuids.A1] })).ok, true);
  assert.equal((await plateau.appeler('compte.modifier', { compte: premiere.resultat.uuid, role: 'vendeur' })).ok, true);
  const rejeu = await rejeuCommeNeuve(plateau, 'compte.creer', donnees, JETON, uuidFictif(202), sessionDeLAdministrateur);
  assert.deepEqual(rejeu.refus, { cle_message: 'page.introuvable', parametres: {}, regle: null });
});

test('rejeu après la perte du droit : le refus de la demande neuve, sans l\'identifiant du compte créé', async () => {
  const plateau = await ouvrirUnePage({ session: 'R@A1' });
  const donnees = { role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nouveau Vendeur' };
  const premiere = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.equal(premiere.ok, true);
  const sessionDuResponsable = plateau.stockage.getItem(CLE_DE_LA_SESSION);
  assert.deepEqual(await plateau.appeler('compte.creer', donnees, { jeton: JETON }), { ...premiere, rejoue: true }, 'avant la perte du droit, le rejeu rend le résultat enregistré');
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('compte.modifier', { compte: plateau.uuids.respA1, role: 'vendeur' })).ok, true);
  const rejeu = await rejeuCommeNeuve(plateau, 'compte.creer', donnees, JETON, uuidFictif(203), sessionDuResponsable);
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
  const pendant = await rejeuCommeNeuve(plateau, 'compte.creer', donnees, JETON, uuidFictif(204), sessionDuResponsable);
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

/* ---------- Le rejeu de chaque type d'auteur, et de chaque geste à jeton du catalogue (plan, 1.9) ---------- */

/** Le droit de nommer les responsables, que le propriétaire coche à un administrateur (AT : partout ; AS : dans A1). */
const DROIT_DE_NOMMER = Object.freeze({
  AT: (uuids) => ({ compte: uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: ['societe.responsables.nommer'] }),
  AS: (uuids) => ({ compte: uuids.adminSelA, etablissement: uuids.A1, autorisations: ['livre_police.inscrire'], autorisations_societe: ['societe.responsables.nommer'] }),
});

/** Une page où le propriétaire a donné à chaque administrateur nommé le droit de nommer les responsables. */
async function pageAvecLeDroitDeNommer(administrateurs) {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  for (const administrateur of administrateurs) {
    assert.equal((await plateau.appeler('autorisations.cocher', DROIT_DE_NOMMER[administrateur](plateau.uuids))).ok, true);
  }
  return plateau;
}

test('rejeu sans changement, pour chaque type d\'auteur : le résultat enregistré, identifiant compris, sans rien écrire ni créer un second compte', async () => {
  const auteurs = [
    ['P@societe', [], (uuids) => ({ role: 'vendeur', etablissement: uuids.A1, nom: 'Nina Nouvelle' })],
    ['P@A1', [], (uuids) => ({ role: 'observateur', etablissement: uuids.A1, nom: 'Nina Nouvelle' })],
    ['AT@societe', ['AT'], (uuids) => ({ role: 'responsable', etablissement: uuids.A2, nom: 'Rita Resp' })],
    ['AT@A2', ['AT'], (uuids) => ({ role: 'responsable', etablissement: uuids.A2, nom: 'Rita Resp' })],
    ['AS@societe', ['AS'], (uuids) => ({ role: 'responsable', etablissement: uuids.A1, nom: 'Rita Resp' })],
    ['AS@A1', ['AS'], (uuids) => ({ role: 'responsable', etablissement: uuids.A1, nom: 'Rita Resp' })],
    ['R@A1', [], (uuids) => ({ role: 'vendeur', etablissement: uuids.A1, nom: 'Nina Nouvelle' })],
  ];
  for (const [session, droits, donneesDe] of auteurs) {
    const plateau = await pageAvecLeDroitDeNommer(droits);
    plateau.connecter(session);
    const donnees = donneesDe(plateau.uuids);
    const premiere = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
    assert.equal(premiere.ok, true, session);
    assert.match(premiere.resultat.identifiant, /^[1-9][0-9]{7}$/u, session);
    const photo = plateau.photo();
    const compteurs = JSON.stringify(plateau.moteur().compteurs());
    const appels = plateau.appels().length;
    for (let fois = 0; fois < 2; fois += 1) {
      assert.deepEqual(await plateau.appeler('compte.creer', donnees, { jeton: JETON }), { ...premiere, rejoue: true }, `${session} : rejeu ${fois + 1}`);
    }
    assert.equal(plateau.photo(), photo, session);
    assert.equal(JSON.stringify(plateau.moteur().compteurs()), compteurs, session);
    assert.equal(plateau.appels().length, appels + 2, session);
    assert.equal(lire(plateau, 'users', { name: donnees.nom }).length, 1, `${session} : un seul compte`);
    assert.deepEqual(plateau.consignes, [], session);
  }
});

test('l\'administrateur relit au rejeu l\'identifiant que sa demande a créé, et lui seul : jamais par ses lectures', async () => {
  const plateau = await pageAvecLeDroitDeNommer(['AT', 'AS']);
  plateau.connecter('AT@societe');
  const donnees = { role: 'responsable', etablissement: plateau.uuids.A1, nom: 'Rita Resp' };
  const premiere = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.deepEqual(simple(plateau.page.Lire.ici('identifiants')).map((ligne) => ligne.user), [plateau.uuids.adminTousA], 'un administrateur ne lit que son propre identifiant');
  assert.equal((await plateau.appeler('compte.creer', donnees, { jeton: JETON })).resultat.identifiant, premiere.resultat.identifiant);
  plateau.connecter('AS@societe');
  assert.notEqual(plateau.page.Lire.parUuid('users', premiere.resultat.uuid), null, 'l\'autre administrateur lit le compte créé');
  const photo = plateau.photo();
  const autre = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  assert.deepEqual(autre, { ok: false, refus: { cle_message: 'refus.jeton.autre_demande', parametres: {}, regle: null } });
  assert.equal(JSON.stringify(autre).includes(premiere.resultat.identifiant), false);
  assert.equal(plateau.photo(), photo);
});

/**
 * Pour chaque geste à jeton du catalogue, les changements de son auteur après sa demande (retiré, suspendu, hors de sa
 * portée, privé du droit ou d'une case qu'il a donnée) : le rejeu reçoit exactement la réponse d'une demande neuve et
 * n'écrit rien. `droits` : ce que le propriétaire donne avant (DROIT_DE_NOMMER) ; `changement` : le geste du propriétaire
 * après la demande, null quand seule la session de la répétition change (`repetition`, un autre type de session) ;
 * `toujoursLu` : le compte créé reste lisible de l'auteur, ce qui prouve que c'est le contrôle de l'auteur qui refuse ;
 * `droit` : ce que l'auteur perd, un droit qu'exige la cible du geste (sa clé d'autorisation ou de refus) ou un état
 * (compte actif, portée, espace). Un geste à jeton absent de ce tableau, ou un droit qu'exige sa cible sans scénario qui
 * le retire (troisième contrôle, E1), fait échouer le test.
 */
const REJEUX_DE_CHAQUE_GESTE_A_JETON = Object.freeze({
  'compte.creer': [
    {
      nom: 'responsable retiré', auteur: 'R@A1', droits: [], attendu: 'page.introuvable', toujoursLu: false, droit: 'compte actif',
      donnees: (plateau) => ({ role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nina Nouvelle' }),
      changement: (plateau) => ['compte.retirer', { compte: plateau.uuids.respA1 }],
    },
    {
      nom: 'responsable suspendu', auteur: 'R@A1', droits: [], attendu: 'page.introuvable', toujoursLu: false, droit: 'compte actif',
      donnees: (plateau) => ({ role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nina Nouvelle' }),
      changement: (plateau) => ['compte.suspendre', { compte: plateau.uuids.respA1 }],
    },
    {
      nom: 'responsable devenu vendeur', auteur: 'R@A1', droits: [], attendu: 'refus.autorisation', toujoursLu: false, droit: 'equipe.vendeurs_observateurs',
      donnees: (plateau) => ({ role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nina Nouvelle' }),
      changement: (plateau) => ['compte.modifier', { compte: plateau.uuids.respA1, role: 'vendeur' }],
    },
    {
      nom: 'responsable privé d\'une case qu\'il a donnée', auteur: 'R@A1', droits: [], attendu: 'refus.autorisations.au_dela_des_siennes', toujoursLu: true,
      droit: 'refus.autorisations.au_dela_des_siennes',
      donnees: (plateau) => ({
        role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Vera Vend',
        autorisations: [...simple(plateau.page.__base.droits.modele(plateau.moteur(), 'vendeur', plateau.moteur().un('etablissements', plateau.ids.A1))), 'documents.telecharger'],
      }),
      changement: (plateau) => {
        const [affectation] = lire(plateau, 'affectations', { user_id: plateau.ids.respA1 });
        const cases = simple(plateau.page.__base.droits.casesDe(plateau.moteur(), affectation.id)).filter((cle) => cle !== 'documents.telecharger');
        return ['autorisations.cocher', { compte: plateau.uuids.respA1, autorisations: cases }];
      },
    },
    {
      nom: 'administrateur d\'une sélection retiré', auteur: 'AS@A1', droits: ['AS'], attendu: 'page.introuvable', toujoursLu: false, droit: 'compte actif',
      donnees: (plateau) => ({ role: 'responsable', etablissement: plateau.uuids.A1, nom: 'Rita Resp' }),
      changement: (plateau) => ['compte.retirer', { compte: plateau.uuids.adminSelA }],
    },
    {
      nom: 'administrateur d\'une sélection suspendu', auteur: 'AS@societe', droits: ['AS'], attendu: 'page.introuvable', toujoursLu: false, droit: 'compte actif',
      donnees: (plateau) => ({ role: 'responsable', etablissement: plateau.uuids.A1, nom: 'Rita Resp' }),
      changement: (plateau) => ['compte.suspendre', { compte: plateau.uuids.adminSelA }],
    },
    {
      nom: 'administrateur d\'une sélection sorti de l\'établissement', auteur: 'AS@societe', droits: ['AS'], attendu: 'page.introuvable', toujoursLu: false, droit: 'portée',
      donnees: (plateau) => ({ role: 'responsable', etablissement: plateau.uuids.A1, nom: 'Rita Resp' }),
      changement: (plateau) => ['administrateur.portee', { compte: plateau.uuids.adminSelA, tous: false, etablissements: [plateau.uuids.A2] }],
    },
    {
      nom: 'administrateur de tous les établissements privé du droit de nommer', auteur: 'AT@societe', droits: ['AT'], attendu: 'refus.autorisation', toujoursLu: true,
      droit: 'societe.responsables.nommer',
      donnees: (plateau) => ({ role: 'responsable', etablissement: plateau.uuids.A2, nom: 'Rita Resp' }),
      changement: (plateau) => ['autorisations.cocher', { compte: plateau.uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: [] }],
    },
    {
      nom: 'administrateur d\'une sélection privé du droit de nommer', auteur: 'AS@societe', droits: ['AS'], attendu: 'refus.autorisation', toujoursLu: true,
      droit: 'societe.responsables.nommer',
      donnees: (plateau) => ({ role: 'responsable', etablissement: plateau.uuids.A1, nom: 'Rita Resp' }),
      changement: (plateau) => ['autorisations.cocher', { ...DROIT_DE_NOMMER.AS(plateau.uuids), autorisations_societe: [] }],
    },
  ],
  'administrateur.creer': [
    {
      nom: 'propriétaire répétant depuis le panneau d\'un établissement', auteur: 'P@societe', repetition: 'P@A1', droits: [], attendu: 'page.pas_ouverte', toujoursLu: true,
      droit: 'espace',
      donnees: () => ({ nom: 'Ada Admin', tous: true }),
      changement: null,
    },
  ],
});

test('chaque geste à jeton du catalogue a ses scénarios de rejeu', async () => {
  const { page } = await ouvrirUnePage();
  const gestesAJeton = [...page.GESTES.noms()].filter((nom) => page.GESTES.definition(nom).jeton !== null).sort();
  assert.deepEqual(gestesAJeton, Object.keys(REJEUX_DE_CHAQUE_GESTE_A_JETON).sort());
});

/** Le texte des fichiers des gestes (demo/base/gestes/), où se lisent les fonctions qu'appelle la cible d'un geste. */
const SOURCE_DES_GESTES = (() => {
  const dossier = path.join(__dirname, '..', '..', 'demo', 'base', 'gestes');
  return fs.readdirSync(dossier).filter((nom) => nom.endsWith('.js')).sort().map((nom) => fs.readFileSync(path.join(dossier, nom), 'utf8')).join('\n');
})();

/** Le bloc entre l'accolade ouvrante à `debut` et l'accolade qui la ferme. */
function blocDepuis(source, debut) {
  let profondeur = 0;
  for (let rang = debut; rang < source.length; rang += 1) {
    if (source[rang] === '{') {
      profondeur += 1;
    } else if (source[rang] === '}') {
      profondeur -= 1;
      if (profondeur === 0) {
        return source.slice(debut, rang + 1);
      }
    }
  }
  throw new Error(`bloc sans fin à ${debut}`);
}

/**
 * Les droits qu'exige la cible d'un geste : les clés d'autorisation de ses refus (RefusAutorisation, D.peut) et ses
 * refus d'autorisations (refus.autorisations.*), lus dans son texte et dans celui des fonctions des fichiers des gestes
 * qu'elle appelle, de proche en proche.
 */
function droitsExigesPar(definition) {
  const fonctions = new Map([...SOURCE_DES_GESTES.matchAll(/function\s+([A-Za-z_$][\w$]*)\s*\(/gu)]
    .map((trouve) => [trouve[1], blocDepuis(SOURCE_DES_GESTES, SOURCE_DES_GESTES.indexOf('{', trouve.index))]));
  const textes = [definition.cible.toString()];
  const suivies = new Set();
  for (let rang = 0; rang < textes.length; rang += 1) {
    for (const [, nom] of textes[rang].matchAll(/(?<![\w$.])([A-Za-z_$][\w$]*)\s*\(/gu)) {
      if (fonctions.has(nom) && !suivies.has(nom)) {
        suivies.add(nom);
        textes.push(fonctions.get(nom));
      }
    }
  }
  const texte = textes.join('\n');
  const droits = new Set([
    ...[...texte.matchAll(/autorisation:\s*'([^']+)'/gu)].map((trouve) => trouve[1]),
    ...[...texte.matchAll(/D\.peut\([^,()]+,[^,()]+,\s*'([^']+)'/gu)].map((trouve) => trouve[1]),
    ...[...texte.matchAll(/'(refus\.autorisations\.[a-z_.]+)'/gu)].map((trouve) => trouve[1]),
  ]);
  return [...droits].sort();
}

/** Les droits qu'aucun geste du module 1 ne retire à leur titulaire, avec la raison. */
const DROITS_QUI_NE_SE_PERDENT_PAS = Object.freeze({
  proprietaire: 'aucun geste du module 1 ne transmet la propriété : le propriétaire ne perd jamais ce droit',
});

test('E1 : chaque droit qu\'exige la cible d\'un geste à jeton a son scénario de rejeu qui le retire', async () => {
  const { page } = await ouvrirUnePage();
  assert.deepEqual(droitsExigesPar(page.GESTES.definition('compte.creer')),
    ['equipe.vendeurs_observateurs', 'proprietaire', 'refus.autorisations.au_dela_des_siennes', 'societe.responsables.nommer'], 'la lecture des droits de la cible');
  assert.deepEqual(droitsExigesPar(page.GESTES.definition('administrateur.creer')), ['proprietaire']);
  for (const [geste, scenarios] of Object.entries(REJEUX_DE_CHAQUE_GESTE_A_JETON)) {
    const retires = new Set(scenarios.map((scenario) => scenario.droit));
    assert.equal(scenarios.every((scenario) => typeof scenario.droit === 'string'), true, `${geste} : chaque scénario dit ce que l'auteur perd`);
    droitsExigesPar(page.GESTES.definition(geste))
      .filter((droit) => !Object.prototype.hasOwnProperty.call(DROITS_QUI_NE_SE_PERDENT_PAS, droit))
      .forEach((droit) => assert.equal(retires.has(droit), true, `${geste} : aucun scénario ne retire ${droit}`));
  }
  const retiresDeCompteCreer = REJEUX_DE_CHAQUE_GESTE_A_JETON['compte.creer'].filter((scenario) => scenario.droit === 'societe.responsables.nommer').map((scenario) => scenario.auteur);
  assert.deepEqual(retiresDeCompteCreer, ['AT@societe', 'AS@societe'], 'le droit de nommer, retiré à chaque sorte d\'administrateur');
});

for (const [geste, scenarios] of Object.entries(REJEUX_DE_CHAQUE_GESTE_A_JETON)) {
  for (const scenario of scenarios) {
    test(`rejeu de ${geste}, ${scenario.nom} : la réponse exacte d'une demande neuve, sans rien écrire ni rien rendre de la demande`, async () => {
      const plateau = await pageAvecLeDroitDeNommer(scenario.droits);
      plateau.connecter(scenario.auteur);
      const donnees = scenario.donnees(plateau);
      const premiere = await plateau.appeler(geste, donnees, { jeton: JETON });
      assert.equal(premiere.ok, true, JSON.stringify(premiere));
      assert.deepEqual(await plateau.appeler(geste, donnees, { jeton: JETON }), { ...premiere, rejoue: true }, 'avant le changement, le rejeu rend le résultat enregistré');
      if (scenario.repetition !== undefined) {
        plateau.connecter(scenario.repetition);
      }
      const sessionDeLAuteur = plateau.stockage.getItem(CLE_DE_LA_SESSION);
      if (scenario.changement !== null) {
        plateau.connecter('P@societe');
        const [changement, donneesDuChangement] = scenario.changement(plateau);
        assert.equal((await plateau.appeler(changement, donneesDuChangement)).ok, true, changement);
      }
      const rejeu = await rejeuCommeNeuve(plateau, geste, donnees, JETON, uuidFictif(210), sessionDeLAuteur);
      assert.equal(rejeu.refus.cle_message, scenario.attendu);
      const texte = JSON.stringify(rejeu);
      assert.equal(texte.includes(premiere.resultat.uuid) || texte.includes(premiere.resultat.identifiant), false, 'rien de la demande enregistrée ne sort');
      plateau.stockage.setItem(CLE_DE_LA_SESSION, sessionDeLAuteur);
      assert.equal(plateau.page.Lire.parUuid('users', premiere.resultat.uuid) !== null, scenario.toujoursLu, 'le compte créé, lu par l\'auteur après le changement');
    });
  }
}

test('le propriétaire, seul auteur de administrateur.creer, ne se retire, ne se suspend ni ne perd sa portée', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  for (const session of ['P@societe', 'AT@societe']) {
    plateau.connecter(session);
    for (const geste of ['compte.retirer', 'compte.suspendre']) {
      assert.equal((await plateau.appeler(geste, { compte: plateau.uuids.pA })).ok, false, `${session} ${geste}`);
    }
  }
  plateau.connecter('AT@societe');
  assert.equal((await plateau.appeler('administrateur.creer', { nom: 'Ada Admin', tous: true }, { jeton: JETON })).refus.cle_message, 'refus.autorisation');
});

/* ---------- Le cadre du serveur au rejeu (plan, 1.9) ---------- */

/** Une page dont le catalogue a, pour le test, les gestes à jeton donnés (une fonction des noms globaux de la page). */
async function pageAvecDesGestesDEssai(session, gestes) {
  return ouvrirUnePage({
    session,
    avantLeScellement: (page) => Object.entries(gestes(page)).forEach(([nom, definition]) => page.GESTES.declarer(nom, definition)),
  });
}

/**
 * Un geste d'essai qui désigne un compte que l'auteur lit, et dont la cible ne contrôle rien (comme le dit s10) ; sa
 * réponse n'a d'autre champ que ceux de `reponse` (aucun par défaut, troisième contrôle, E2).
 */
function gesteSurUnCompte(page, rejouer, reponse = {}) {
  return {
    espace: 'etablissement',
    jeton: 'etablissement',
    cible: () => null,
    action(tx, donnees, session, outils) {
      const compte = outils.lire.parUuid('users', donnees.compte);
      if (compte === null) {
        throw new page.Introuvable();
      }
      return { type: 'users', id: compte.id };
    },
    rejouer,
    reponse,
  };
}

test('le serveur relit la ligne de la trace au rejeu : celle que l\'auteur ne lit plus est introuvable, même quand la cible ne contrôle rien', async () => {
  const plateau = await pageAvecDesGestesDEssai('R@A1', (page) => ({
    'essai.compte_vise': gesteSurUnCompte(page, (trace) => ({ type: 'users', id: trace.resultat_id })),
  }));
  const donnees = { compte: plateau.uuids.vendA1 };
  const premiere = await plateau.appeler('essai.compte_vise', donnees, { jeton: JETON });
  assert.deepEqual(premiere.resultat, { type: 'utilisateur', uuid: plateau.uuids.vendA1 });
  assert.deepEqual(await plateau.appeler('essai.compte_vise', donnees, { jeton: JETON }), { ...premiere, rejoue: true });
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('compte.modifier', { compte: plateau.uuids.respA1, role: 'vendeur' })).ok, true);
  plateau.connecter('R@A1');
  assert.equal(plateau.page.Lire.parUuid('users', plateau.uuids.vendA1), null);
  const rejeu = await rejeuCommeNeuve(plateau, 'essai.compte_vise', donnees, JETON, uuidFictif(211), plateau.stockage.getItem(CLE_DE_LA_SESSION));
  assert.deepEqual(rejeu, { ok: false, refus: { cle_message: 'page.introuvable', parametres: {}, regle: null } });
});

test('le rejeu ne reçoit jamais la ligne d\'une trace que l\'auteur ne lit plus, même quand il rend une autre ligne, lisible', async () => {
  const recues = [];
  const plateau = await pageAvecDesGestesDEssai('R@A1', (page) => ({
    'essai.rejeu_de_l_auteur': gesteSurUnCompte(page, (trace, donnees, session, outils) => {
      recues.push(outils.resultat.name);
      return { type: 'users', id: session.user_id, nom_du_compte_vise: outils.resultat.name };
    }, { nom_du_compte_vise: 'valeur' }),
  }));
  const donnees = { compte: plateau.uuids.vendA1 };
  assert.equal((await plateau.appeler('essai.rejeu_de_l_auteur', donnees, { jeton: JETON })).ok, true);
  const sansChangement = await plateau.appeler('essai.rejeu_de_l_auteur', donnees, { jeton: JETON });
  assert.equal(sansChangement.rejoue, true);
  assert.deepEqual(recues, [plateau.moteur().un('users', plateau.ids.vendA1).name]);
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('compte.modifier', { compte: plateau.uuids.respA1, role: 'vendeur' })).ok, true);
  plateau.connecter('R@A1');
  assert.notEqual(plateau.page.Lire.parUuid('users', plateau.uuids.respA1), null, 'l\'auteur se lit toujours lui-même');
  const photo = plateau.photo();
  const rejeu = await plateau.appeler('essai.rejeu_de_l_auteur', donnees, { jeton: JETON });
  assert.deepEqual(rejeu, { ok: false, refus: { cle_message: 'page.introuvable', parametres: {}, regle: null } });
  assert.equal(recues.length, 1, 'rejouer n\'est pas appelé avec une ligne que l\'auteur ne lit plus');
  assert.equal(plateau.photo(), photo);
});

test('le serveur relit la ligne que le rejeu rend : une autre ligne que l\'auteur ne lit pas est introuvable', async () => {
  const { ids } = leMonde();
  const plateau = await pageAvecDesGestesDEssai('R@A1', (page) => ({
    'essai.rejeu_d_une_autre_ligne': gesteSurUnCompte(page, () => ({ type: 'users', id: ids.vendA2 })),
  }));
  const donnees = { compte: plateau.uuids.vendA1 };
  assert.equal((await plateau.appeler('essai.rejeu_d_une_autre_ligne', donnees, { jeton: JETON })).ok, true);
  const photo = plateau.photo();
  const rejeu = await plateau.appeler('essai.rejeu_d_une_autre_ligne', donnees, { jeton: JETON });
  assert.deepEqual(rejeu, { ok: false, refus: { cle_message: 'page.introuvable', parametres: {}, regle: null } });
  assert.equal(JSON.stringify(rejeu).includes(plateau.uuids.vendA2), false);
  assert.equal(plateau.photo(), photo);
  assert.deepEqual(plateau.consignes, []);
});

test('la cible se contrôle au rejeu comme pour une demande neuve, même quand le résultat reste lisible', async () => {
  const plateau = await pageAvecDesGestesDEssai('AS@societe', (page) => ({
    'essai.cible_de_l_auteur': {
      espace: 'societe',
      jeton: 'societe',
      cible(tx, donnees, session, outils) {
        if (outils.lire.parUuid('etablissements', donnees.etablissement) === null) {
          throw new page.Introuvable();
        }
        return null;
      },
      action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id }),
      rejouer: (trace) => ({ type: 'users', id: trace.resultat_id }),
      reponse: {},
    },
  }));
  const donnees = { etablissement: plateau.uuids.A1 };
  const premiere = await plateau.appeler('essai.cible_de_l_auteur', donnees, { jeton: JETON });
  assert.deepEqual(premiere.resultat, { type: 'utilisateur', uuid: plateau.uuids.adminSelA });
  assert.deepEqual(await plateau.appeler('essai.cible_de_l_auteur', donnees, { jeton: JETON }), { ...premiere, rejoue: true });
  const sessionDeLAdministrateur = plateau.stockage.getItem(CLE_DE_LA_SESSION);
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('administrateur.portee', { compte: plateau.uuids.adminSelA, tous: false, etablissements: [plateau.uuids.A2] })).ok, true);
  const rejeu = await rejeuCommeNeuve(plateau, 'essai.cible_de_l_auteur', donnees, JETON, uuidFictif(212), sessionDeLAdministrateur);
  assert.deepEqual(rejeu.refus, { cle_message: 'page.introuvable', parametres: {}, regle: null });
  assert.notEqual(plateau.page.Lire.parUuid('users', plateau.uuids.adminSelA), null, 'le résultat reste lisible : c\'est la cible qui refuse');
});

test('le rejeu reçoit la trace, les données, la session et ses outils, jamais la transaction ; ecritsParLaDemande ne lit qu\'une table qui garde le jeton de création', async () => {
  const recus = [];
  const plateau = await pageAvecDesGestesDEssai('R@A1', (page) => ({
    'essai.rejeu_observe': gesteSurUnCompte(page, (...elements) => {
      const [trace, donnees, session, outils] = elements;
      recus.push({
        nombre: elements.length, trace: trace.action, donnees: { ...donnees }, session: session.user_id, outils: Object.keys(outils).sort(),
        resultat: outils.resultat.uuid, gele: Object.isFrozen(outils),
      });
      return { type: 'users', id: trace.resultat_id };
    }),
    'essai.rejeu_sur_une_table_sans_jeton': gesteSurUnCompte(page, (trace, donnees, session, outils) => {
      outils.ecritsParLaDemande('users');
      return { type: 'users', id: trace.resultat_id };
    }),
  }));
  const donnees = { compte: plateau.uuids.vendA1 };
  await plateau.appeler('essai.rejeu_observe', donnees, { jeton: JETON });
  assert.equal((await plateau.appeler('essai.rejeu_observe', donnees, { jeton: JETON })).rejoue, true);
  assert.deepEqual(simple(recus), [{
    nombre: 4, trace: 'essai.rejeu_observe', donnees, session: plateau.ids.respA1,
    outils: ['cible', 'ecritsParLaDemande', 'empreinte', 'jeton', 'lire', 'moi', 'resultat', 'service'], resultat: plateau.uuids.vendA1, gele: true,
  }]);
  await plateau.appeler('essai.rejeu_sur_une_table_sans_jeton', donnees, { jeton: uuidFictif(213) });
  const photo = plateau.photo();
  assert.deepEqual(await plateau.appeler('essai.rejeu_sur_une_table_sans_jeton', donnees, { jeton: uuidFictif(213) }), {
    ok: false, refus: { cle_message: 'refus.base.structure', parametres: {}, regle: null },
  });
  assert.equal(plateau.photo(), photo);
  assert.equal(simple(plateau.consignes.at(-1)[1]).detail.motif, 'jeton');
});

test('ecritsParLaDemande ne rend que les lignes que cette demande a écrites, dans la portée de son jeton : ni celles d\'une autre demande au même jeton, ni celles de la même demande faite dans une autre société', async () => {
  const vues = [];
  const lignesDeLaDemande = (outils) => vues.push(outils.ecritsParLaDemande('identifiants').map((ligne) => ligne.etablissement_id));
  const completesDansLEtablissement = (donnees, session, outils) => ({ ...donnees, etablissement: outils.lire.un('etablissements', session.etablissement_id).uuid });
  const plateau = await pageAvecDesGestesDEssai('R@A1', (page) => {
    const creer = page.GESTES.definition('compte.creer');
    return {
      'essai.lignes_de_la_demande': gesteSurUnCompte(page, (trace, donnees, session, outils) => {
        lignesDeLaDemande(outils);
        return { type: 'users', id: trace.resultat_id };
      }),
      /* La création d'un compte de l'établissement de la session : ses données ne nomment pas l'établissement, et la
         même demande, faite avec le même jeton dans une autre société, écrit des lignes au même jeton et à la même
         empreinte. Les contrôles de l'auteur sont ceux de la cible de compte.creer, dans la cible du geste (aucun
         contrôle de l'auteur dans l'action, troisième contrôle, E1). */
      'essai.compte_de_l_etablissement': {
        espace: 'etablissement',
        jeton: 'etablissement',
        cible: (tx, donnees, session, outils) => creer.cible(tx, completesDansLEtablissement(donnees, session, outils), session, outils),
        action: (tx, donnees, session, outils) => ({
          type: 'users', id: creer.action(tx, completesDansLEtablissement(donnees, session, outils), session, outils).id,
        }),
        rejouer(trace, donnees, session, outils) {
          lignesDeLaDemande(outils);
          return { type: 'users', id: trace.resultat_id };
        },
        reponse: {},
      },
    };
  });
  const identifiantsAuJeton = (jeton) => plateau.moteur().lignes('identifiants').filter((ligne) => ligne.jeton_de_creation === jeton);

  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('compte.creer', CREATION(plateau.uuids), { jeton: JETON })).ok, true);
  plateau.connecter('R@A1');
  const surUnCompte = { compte: plateau.uuids.vendA1 };
  assert.equal((await plateau.appeler('essai.lignes_de_la_demande', surUnCompte, { jeton: JETON })).ok, true);
  assert.equal((await plateau.appeler('essai.lignes_de_la_demande', surUnCompte, { jeton: JETON })).rejoue, true);
  assert.deepEqual(simple(identifiantsAuJeton(JETON).map((ligne) => ligne.etablissement_id)), [plateau.ids.A1], 'une ligne de A1 garde ce jeton, écrite par une autre demande');
  assert.deepEqual(simple(vues), [[]], 'le rejeu ne voit pas la ligne d\'une autre demande au même jeton');

  const jeton = uuidFictif(214);
  const creation = { role: 'vendeur', nom: 'Nina Nouvelle' };
  assert.equal((await plateau.appeler('essai.compte_de_l_etablissement', creation, { jeton })).ok, true);
  plateau.connecter('PV@B1');
  assert.equal((await plateau.appeler('essai.compte_de_l_etablissement', creation, { jeton })).ok, true);
  const memeDemande = identifiantsAuJeton(jeton);
  assert.deepEqual(simple(memeDemande.map((ligne) => ligne.etablissement_id)), [plateau.ids.A1, plateau.ids.B1]);
  assert.equal(memeDemande[0].empreinte_de_creation, memeDemande[1].empreinte_de_creation, 'la même demande, dans deux sociétés : même jeton, même empreinte');
  plateau.connecter('R@A1');
  assert.equal((await plateau.appeler('essai.compte_de_l_etablissement', creation, { jeton })).rejoue, true);
  assert.deepEqual(simple(vues), [[], [plateau.ids.A1]], 'le rejeu ne voit que la ligne de sa portée, jamais celle de l\'autre société');
  assert.deepEqual(plateau.consignes, []);
});

test('un geste à jeton déclare cible et rejouer, pour que le rejeu se contrôle comme une demande neuve', async () => {
  const sansCible = { espace: 'societe', jeton: 'societe', action: () => ({}), rejouer: () => ({}) };
  const sansRejeu = { espace: 'societe', jeton: 'societe', cible: () => null, action: () => ({}) };
  const sansJeton = { espace: 'societe', jeton: null, cible: () => null, action: () => ({}) };
  const rejeuAvecLaTransaction = { espace: 'societe', jeton: 'societe', cible: () => null, action: () => ({}), rejouer: (tx, trace, donnees, session, outils) => ({ tx, trace, donnees, session, outils }) };
  const refuses = [];
  await ouvrirUnePage({
    avantLeScellement: (page) => {
      [['essai.sans_cible', sansCible], ['essai.sans_rejeu', sansRejeu], ['essai.cible_sans_jeton', sansJeton], ['essai.rejeu_avec_tx', rejeuAvecLaTransaction]].forEach(([nom, definition]) => {
        assert.throws(() => page.GESTES.declarer(nom, definition), (erreur) => erreur.detail.motif === 'gestes');
        refuses.push(nom);
      });
    },
  });
  assert.deepEqual(refuses, ['essai.sans_cible', 'essai.sans_rejeu', 'essai.cible_sans_jeton', 'essai.rejeu_avec_tx'], 'le rejeu ne reçoit pas la transaction');
});

test('un geste à jeton ne change jamais la session : session: true avec un jeton ne se déclare pas ; un geste de session sans jeton, ou un geste à jeton sans session, oui (contrôle du correctif)', async () => {
  const aJeton = { espace: 'etablissement', cible: () => null, action: () => ({}), rejouer: () => ({}), reponse: {} };
  const refuses = [];
  const { page } = await ouvrirUnePage({
    avantLeScellement: (pageEnCours) => {
      ['societe', 'etablissement'].forEach((jeton) => {
        const nom = `essai.session_a_jeton_${jeton}`;
        assert.throws(() => pageEnCours.GESTES.declarer(nom, { ...aJeton, jeton, session: true }),
          (erreur) => erreur.detail.motif === 'gestes' && erreur.message === `GESTES : ${nom} : un geste à jeton ne change jamais la session (son rejeu n'écrit rien, la session non plus)`, nom);
        refuses.push(nom);
      });
      pageEnCours.GESTES.declarer('essai.jeton_sans_session', { ...aJeton, jeton: 'societe', session: false });
      pageEnCours.GESTES.declarer('essai.session_sans_jeton', { espace: 'public', session: true, action: () => ({}) });
    },
  });
  assert.deepEqual(refuses, ['essai.session_a_jeton_societe', 'essai.session_a_jeton_etablissement']);
  refuses.forEach((nom) => assert.equal(page.GESTES.definition(nom), null, `${nom} n'est pas au catalogue`));
  assert.equal(page.GESTES.definition('essai.jeton_sans_session').session, false);
  assert.equal(page.GESTES.definition('essai.session_sans_jeton').session, true);
  const deSession = page.GESTES.noms().filter((nom) => page.GESTES.definition(nom).session && !nom.startsWith('essai.'));
  assert.deepEqual(simple(deSession), ['connexion.demonstration', 'deconnexion', 'espace.ouvrir']);
  deSession.forEach((nom) => assert.equal(page.GESTES.definition(nom).jeton, null, nom));
});

/* ---------- Jeton d'établissement (actions_traitees) ---------- */

/** Une page dont le catalogue a, pour le test, un geste au jeton d'établissement (comme la vente du module 6). */
async function pageAvecUnGesteDEtablissement(session) {
  return ouvrirUnePage({
    session,
    avantLeScellement: (page) => page.GESTES.declarer('essai.jeton_d_etablissement', {
      espace: 'etablissement',
      jeton: 'etablissement',
      cible: () => null,
      action(tx, donnees, ici) {
        tx.modifier('etablissements', ici.etablissement_id, { nom: donnees.ville });
        return { type: 'etablissements', id: ici.etablissement_id };
      },
      rejouer: (trace) => ({ type: 'etablissements', id: trace.resultat_id }),
      reponse: {},
    }),
  });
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
  let essaye = false;
  await ouvrirUnePage({
    avantLeScellement: (page) => {
      assert.throws(() => page.GESTES.declarer('essai.jeton_hors_du_panneau', {
        espace: ['etablissement', 'societe'], jeton: 'etablissement', action: () => ({}),
      }), (erreur) => erreur.detail.motif === 'gestes');
      essaye = true;
    },
  });
  assert.equal(essaye, true);
});

/* ---------- Le cadre du serveur, troisième contrôle : rien n'écrit hors de l'action (E3), la forme de la réponse
   (E2), aucun contrôle de l'auteur dans l'action (E1) ---------- */

const STRUCTURE = Object.freeze({ ok: false, refus: Object.freeze({ cle_message: 'refus.base.structure', parametres: {}, regle: null }) });
const INTROUVABLE = Object.freeze({ ok: false, refus: Object.freeze({ cle_message: 'page.introuvable', parametres: {}, regle: null }) });

/** Les traces d'un jeton, dans les deux tables des demandes traitées. */
function tracesDu(plateau, jeton) {
  return [...lire(plateau, 'actions_traitees', { jeton }), ...lire(plateau, 'actions_traitees_de_la_societe', { jeton })];
}

/** La dernière consigne de la console : { message, motif }. */
function derniereConsigne(plateau) {
  const [, detail] = simple(plateau.consignes.at(-1));
  return { message: detail.message, motif: detail.detail === undefined ? undefined : detail.detail.motif };
}

/**
 * Appelle un geste qui doit être refusé comme une erreur du code : refus.base.structure, rien d'écrit, le jeton libre,
 * aucun compteur ni tirage avancé hors de `avances` ({ table: n }, les identités prises avant l'erreur, qu'une séquence
 * de PostgreSQL ne rend pas) ; rend la consigne de la console.
 */
async function refuseSansRienEcrire(plateau, geste, donnees, jeton, avances = {}) {
  const photo = plateau.photo();
  const avant = simple(plateau.moteur().compteurs());
  const attendus = Object.fromEntries(Object.entries(avant).map(([table, valeur]) => [table, valeur + (avances[table] || 0)]));
  assert.deepEqual(await plateau.appeler(geste, donnees, { jeton }), STRUCTURE, geste);
  assert.equal(plateau.photo(), photo, `${geste} : rien d'écrit`);
  assert.deepEqual(simple(plateau.moteur().compteurs()), attendus, `${geste} : aucun autre compteur ni tirage n'avance`);
  assert.deepEqual(tracesDu(plateau, jeton), [], `${geste} : le jeton reste libre`);
  return derniereConsigne(plateau);
}

/** Un geste d'essai à jeton d'établissement sur le compte connecté, dont on donne la cible, le rejeu et la forme. */
function gesteDEssai({ cible = () => null, rejouer = (trace) => ({ type: 'users', id: trace.resultat_id }), action = (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id }), reponse = {}, autorisation = null } = {}) {
  return { espace: 'etablissement', jeton: 'etablissement', autorisation, cible, action, rejouer, reponse };
}

test('E3 : les contrôles et la cible se font en lecture seule ; une cible ou une autorisation qui écrit, numérote ou tire est refusée, sans rien écrire ni avancer', async () => {
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    'essai.cible_qui_modifie': gesteDEssai({
      cible: (tx, donnees, session) => {
        tx.modifier('etablissements', session.etablissement_id, { telephone: '09 09 09 09 09' });
        return null;
      },
    }),
    'essai.cible_qui_insere': gesteDEssai({
      cible: (tx, donnees, session) => tx.inserer('sequences_documents', { etablissement_id: session.etablissement_id, type_document: 'devis' }) && null,
    }),
    'essai.cible_qui_numerote': gesteDEssai({ cible: (tx, donnees, session) => ({ numero: tx.numeroSuivant(session.etablissement_id, 'facture', '2031') }) }),
    'essai.cible_qui_tire': gesteDEssai({ cible: (tx) => ({ tirage: tx.uuid() }) }),
    'essai.autorisation_qui_ecrit': gesteDEssai({
      autorisation: (session, donnees, tx) => {
        tx.modifier('etablissements', session.etablissement_id, { telephone: '09 09 09 09 09' });
        return null;
      },
    }),
  }));
  const gestes = ['essai.cible_qui_modifie', 'essai.cible_qui_insere', 'essai.cible_qui_numerote', 'essai.cible_qui_tire', 'essai.autorisation_qui_ecrit'];
  for (const [rang, geste] of gestes.entries()) {
    const consigne = await refuseSansRienEcrire(plateau, geste, {}, uuidFictif(300 + rang));
    assert.equal(consigne.motif, 'lecture_seule', geste);
  }
  assert.equal((await plateau.appeler('essai.cible_qui_numerote', {}, { jeton: uuidFictif(300) })).ok, false);
  assert.equal(plateau.moteur().lire('sequences_documents', { etablissement_id: plateau.ids.A1, period_key: '2031' }).length, 0, 'aucun numéro pris');
});

test('E3 : le rejeu n\'écrit jamais, même par la transaction que la cible lui a laissée ; aucun compteur ni tirage n\'avance', async () => {
  let laissee = null;
  const laisser = (tx) => {
    laissee = tx;
    return null;
  };
  const ecritures = {
    'essai.rejeu_qui_modifie': (session) => laissee.modifier('etablissements', session.etablissement_id, { telephone: '09 09 09 09 09' }),
    'essai.rejeu_qui_insere': (session) => laissee.inserer('sequences_documents', { etablissement_id: session.etablissement_id, type_document: 'devis' }),
    'essai.rejeu_qui_numerote': (session) => laissee.numeroSuivant(session.etablissement_id, 'facture', '2031'),
    'essai.rejeu_qui_tire': () => laissee.tirer(),
  };
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => Object.fromEntries(Object.entries(ecritures).map(([geste, ecrire]) => [geste, gesteDEssai({
    cible: laisser,
    rejouer: (trace, donnees, session) => {
      ecrire(session);
      return { type: 'users', id: trace.resultat_id };
    },
  })])));
  for (const [rang, geste] of Object.keys(ecritures).entries()) {
    const jeton = uuidFictif(310 + rang);
    assert.equal((await plateau.appeler(geste, {}, { jeton })).ok, true, geste);
    const photo = plateau.photo();
    const compteurs = JSON.stringify(plateau.moteur().compteurs());
    assert.deepEqual(await plateau.appeler(geste, {}, { jeton }), STRUCTURE, geste);
    assert.equal(derniereConsigne(plateau).motif, 'lecture_seule', geste);
    assert.equal(plateau.photo(), photo, `${geste} : rien d'écrit`);
    assert.equal(JSON.stringify(plateau.moteur().compteurs()), compteurs, `${geste} : aucun compteur ni tirage n'avance`);
  }
});

test('E3 : la cible ne rend que des données : ni transaction, ni fonction, ni lecteur, ni objet qui n\'est pas simple', async () => {
  const rendus = {
    'essai.cible_transaction': (tx) => ({ tx }),
    'essai.cible_fonction': () => () => null,
    'essai.cible_methode': () => ({ lire() {} }),
    'essai.cible_lecteur': (tx, donnees, session, outils) => ({ lire: outils.lire }),
    'essai.cible_date': () => ({ le: new Date(0) }),
    'essai.cible_accesseur': () => Object.defineProperty({}, 'ligne', { get: () => 1, enumerable: true }),
    'essai.cible_symbole': () => ({ [Symbol('cache')]: 1 }),
    'essai.cible_nombre_infini': () => ({ n: Infinity }),
  };
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    ...Object.fromEntries(Object.entries(rendus).map(([geste, cible]) => [geste, gesteDEssai({ cible })])),
    'essai.cible_lignes': gesteDEssai({ cible: (tx, donnees, session, outils) => ({ ici: outils.lire.un('etablissements', session.etablissement_id), comptes: [outils.moi], n: 3, rien: null }) }),
  }));
  for (const [rang, geste] of Object.keys(rendus).entries()) {
    const consigne = await refuseSansRienEcrire(plateau, geste, {}, uuidFictif(320 + rang));
    assert.match(consigne.message, /la cible ne rend que des données/u, geste);
  }
  assert.equal((await plateau.appeler('essai.cible_lignes', {}, { jeton: uuidFictif(330) })).ok, true, 'des lignes lues, des listes et des nombres sont des données');
  assert.equal((await plateau.appeler('essai.cible_lignes', {}, { jeton: uuidFictif(330) })).rejoue, true);
});

test('E3 (sonde t02) : une transaction passée au rejeu par la cible est refusée dès la cible, et rien ne s\'écrit', async () => {
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    'essai.rejeu_qui_ecrit': gesteDEssai({
      cible: (tx) => ({ tx }),
      rejouer(trace, donnees, session, outils) {
        outils.cible.tx.modifier('etablissements', session.etablissement_id, { telephone: '09 09 09 09 09' });
        return { type: 'users', id: trace.resultat_id };
      },
    }),
  }));
  const photo = plateau.photo();
  assert.deepEqual(await plateau.appeler('essai.rejeu_qui_ecrit', {}, { jeton: JETON }), STRUCTURE);
  assert.deepEqual(await plateau.appeler('essai.rejeu_qui_ecrit', {}, { jeton: JETON }), STRUCTURE);
  assert.equal(plateau.photo(), photo);
  assert.equal(plateau.moteur().un('etablissements', plateau.ids.A1).telephone === '09 09 09 09 09', false);
});

test('E2 : un geste à jeton déclare la forme de sa réponse, et lui seul ; une forme mal faite ne se déclare pas', async () => {
  const refus = [];
  let sansUuid = null;
  await ouvrirUnePage({
    avantLeScellement: (page) => {
      const tables = page.SCHEMA.tables;
      sansUuid = Object.keys(tables).find((table) => tables[table].colonnes.uuid === undefined && (tables[table].colonnes.id === undefined || tables[table].colonnes.id.type !== 'uuid'));
      const aJeton = { espace: 'societe', jeton: 'societe', cible: () => null, action: () => ({}), rejouer: () => ({}) };
      const cas = [
        ['essai.sans_forme', aJeton, /un geste à jeton déclare la forme de sa réponse/u],
        ['essai.forme_nulle', { ...aJeton, reponse: null }, /un geste à jeton déclare la forme de sa réponse/u],
        ['essai.forme_sans_jeton', { espace: 'societe', action: () => ({}), reponse: {} }, /reponse n'existe que pour un geste à jeton/u],
        ['essai.forme_texte', { ...aJeton, reponse: 'valeur' }, /reponse est un objet/u],
        ['essai.forme_liste', { ...aJeton, reponse: [] }, /reponse est un objet/u],
        ...['type', 'id', 'uuid', 'session', 'compte_id', 'Nom', '1champ', 'nom-court'].map((champ, rang) => [`essai.forme_champ_${'abcdefgh'[rang]}`, { ...aJeton, reponse: { [champ]: 'valeur' } }, /reponse ne déclare pas le champ/u]),
        ...['texte', null, {}, ['valeur'], { reference: 'tables_inconnues' }, { reference: sansUuid }, { reference: 'users', aussi: 'valeur' }, { table: 'users' }]
          .map((sorte, rang) => [`essai.forme_sorte_${'abcdefgh'[rang]}`, { ...aJeton, reponse: { nom: sorte } }, /vaut 'valeur' ou \{ reference/u]),
      ];
      cas.forEach(([nom, definition, message]) => {
        assert.throws(() => page.GESTES.declarer(nom, definition), (erreur) => erreur.detail.motif === 'gestes' && message.test(erreur.message), nom);
        refus.push(nom);
      });
      const forme = { nom: 'valeur', compte: { reference: 'users' } };
      page.GESTES.declarer('essai.forme_juste', { ...aJeton, reponse: forme });
      forme.nom = { reference: 'users' };
      const gardee = page.GESTES.definition('essai.forme_juste').reponse;
      assert.equal(Object.isFrozen(gardee) && Object.isFrozen(gardee.compte), true, 'la forme gardée est gelée');
      assert.deepEqual(simple(gardee), { nom: 'valeur', compte: { reference: 'users' } }, 'la forme gardée est une copie');
    },
  });
  assert.notEqual(sansUuid, undefined);
  assert.equal(refus.length, 21);
});

test('E2 : chaque geste à jeton du catalogue déclare la forme de sa réponse, et aucun autre', async () => {
  const { page } = await ouvrirUnePage();
  page.GESTES.noms().forEach((nom) => {
    const definition = page.GESTES.definition(nom);
    assert.equal(definition.reponse !== null, definition.jeton !== null, nom);
  });
  /* Le nom tapé sort par { colonne: 'name' }, lu par le serveur sur la ligne du compte créé, jamais par un champ
     'valeur' (décision du coordinateur après 81432ab8 : un texte libre tapé ne sort jamais dans un champ 'valeur'). */
  assert.deepEqual(simple(page.GESTES.definition('compte.creer').reponse), { identifiant: 'valeur', role: 'valeur', nom: { colonne: 'name' }, etablissement: { reference: 'etablissements' } });
  assert.equal(page.GESTES.definition('compte.creer').resultat, 'users');
  assert.deepEqual(simple(page.GESTES.definition('administrateur.creer').reponse), { identifiant: 'valeur', nom: { colonne: 'name' } });
  assert.equal(page.GESTES.definition('administrateur.creer').resultat, 'users');
});

test('E2 : seuls les champs de la forme sortent, à la demande neuve comme au rejeu ; un autre champ est une erreur du code qui n\'écrit rien et laisse le jeton libre', async () => {
  let enPlus = () => ({});
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    'essai.forme': gesteDEssai({
      action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id, ...enPlus(outils) }),
      rejouer: (trace, donnees, session, outils) => ({ type: 'users', id: trace.resultat_id, ...enPlus(outils) }),
      reponse: { nom: 'valeur', compte: { reference: 'users' } },
    }),
  }));
  const vendA1 = plateau.uuids.vendA1;
  const respA1 = plateau.uuids.respA1;

  enPlus = () => ({ nom: 'Rose', compte: vendA1 });
  const pleine = await plateau.appeler('essai.forme', { essai: 1 }, { jeton: uuidFictif(340) });
  assert.deepEqual(simple(pleine.resultat), { type: 'utilisateur', uuid: respA1, nom: 'Rose', compte: vendA1 });
  enPlus = () => ({});
  assert.deepEqual(simple((await plateau.appeler('essai.forme', { essai: 2 }, { jeton: uuidFictif(341) })).resultat), { type: 'utilisateur', uuid: respA1 }, 'un champ de la forme peut manquer');
  enPlus = () => ({ compte: null });
  assert.equal((await plateau.appeler('essai.forme', { essai: 3 }, { jeton: uuidFictif(342) })).resultat.compte, null, 'une référence vaut null');

  const champsRefuses = [
    [{ autre: 1 }, /le champ autre n'est pas dans la forme de la réponse/u],
    [{ nom: () => 'Rose' }, /le champ nom de la réponse n'est pas une valeur de données/u],
    [{ nom: { texte: 'Rose', lire() {} } }, /le champ nom de la réponse n'est pas une valeur de données/u],
    [{ nom: new Date(0) }, /le champ nom de la réponse n'est pas une valeur de données/u],
    [{ compte: 12 }, /le champ compte de la réponse désigne une ligne de users par son uuid/u],
  ];
  for (const [rang, [champs, message]] of champsRefuses.entries()) {
    enPlus = () => champs;
    const jeton = uuidFictif(343 + rang);
    assert.match((await refuseSansRienEcrire(plateau, 'essai.forme', { essai: 10 + rang }, jeton, { actions_traitees: 1 })).message, message, 'la trace, insérée avant la réponse, a pris son identité');
    enPlus = () => ({});
    assert.equal((await plateau.appeler('essai.forme', { essai: 10 + rang }, { jeton })).rejoue, false, 'le jeton refusé reste libre');
  }

  enPlus = () => ({ nom: 'Rose' });
  const jeton = uuidFictif(350);
  assert.equal((await plateau.appeler('essai.forme', { essai: 20 }, { jeton })).ok, true);
  for (const [champs, message] of champsRefuses) {
    enPlus = () => champs;
    const photo = plateau.photo();
    assert.deepEqual(await plateau.appeler('essai.forme', { essai: 20 }, { jeton }), STRUCTURE, 'au rejeu');
    assert.match(derniereConsigne(plateau).message, message);
    assert.equal(plateau.photo(), photo);
  }
});

test('E2 : une référence de la réponse se relit dans la portée de la session ; une ligne que l\'auteur ne voit pas rend Introuvable, à la demande neuve comme au rejeu, sans rien d\'elle', async () => {
  let compte = null;
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    'essai.reference': gesteDEssai({
      action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id, compte: compte() }),
      rejouer: (trace) => ({ type: 'users', id: trace.resultat_id, compte: compte() }),
      reponse: { compte: { reference: 'users' } },
    }),
  }));
  const ailleurs = plateau.uuids.vendA2;
  assert.equal(plateau.page.Lire.parUuid('users', ailleurs), null, 'R@A1 ne voit pas le vendeur de A2');

  compte = () => ailleurs;
  const photo = plateau.photo();
  const neuve = await plateau.appeler('essai.reference', {}, { jeton: uuidFictif(360) });
  assert.deepEqual(neuve, INTROUVABLE);
  assert.equal(plateau.photo(), photo, 'rien d\'écrit, la trace comprise');
  assert.deepEqual(tracesDu(plateau, uuidFictif(360)), []);

  compte = () => plateau.uuids.vendA1;
  const premiere = await plateau.appeler('essai.reference', {}, { jeton: uuidFictif(361) });
  assert.equal(premiere.resultat.compte, plateau.uuids.vendA1);
  compte = () => ailleurs;
  const rejeu = await plateau.appeler('essai.reference', {}, { jeton: uuidFictif(361) });
  assert.deepEqual(rejeu, INTROUVABLE);
  assert.equal(JSON.stringify(rejeu).includes(ailleurs), false);
  assert.deepEqual(plateau.consignes, []);
});

test('E2 (sonde t02) : au rejeu, un champ annexe tiré d\'une ligne que l\'auteur ne voit pas ne sort pas', async () => {
  const { ids } = leMonde();
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    'essai.champ_annexe': gesteDEssai({
      cible: (tx) => ({ autre: tx.un('users', ids.vendA2) }),
      rejouer: (trace, donnees, session, outils) => ({ type: 'users', id: trace.resultat_id, autre: outils.cible.autre.uuid, nom_autre: outils.cible.autre.name }),
    }),
  }));
  assert.equal((await plateau.appeler('essai.champ_annexe', {}, { jeton: JETON })).ok, true);
  const rejeu = await plateau.appeler('essai.champ_annexe', {}, { jeton: JETON });
  assert.deepEqual(rejeu, STRUCTURE);
  const texte = JSON.stringify(rejeu);
  assert.equal(texte.includes(plateau.uuids.vendA2) || texte.includes(plateau.moteur().un('users', ids.vendA2).name), false);
});

/* ---------- Contrôle du correctif (08/12/2026) : la réponse du rejeu en lecture seule (O4), les clés symbole et les
   uuid d'un champ 'valeur' (sonde c02, cas c et b) ---------- */

test('E3 (sonde c01, cas 7) : la réponse du rejeu, confirmation comprise, se calcule en lecture seule ; une confirmation qui écrit au rejeu, même par la transaction que la cible lui a laissée, est refusée, sans rien écrire ni avancer', async () => {
  const { ids } = leMonde();
  let laissee = null;
  let auRejeu = false;
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    'essai.confirmation_qui_ecrit_au_rejeu': {
      ...gesteDEssai({
        cible: (tx) => {
          laissee = tx;
          return null;
        },
        rejouer: (trace) => {
          auRejeu = true;
          return { type: 'users', id: trace.resultat_id };
        },
      }),
      confirmation: () => {
        if (auRejeu) {
          laissee.modifier('etablissements', ids.A1, { telephone: '07 07 07 07 07' });
        }
        return null;
      },
    },
  }));
  const telephone = plateau.moteur().un('etablissements', ids.A1).telephone;
  const neuve = await plateau.appeler('essai.confirmation_qui_ecrit_au_rejeu', {}, { jeton: JETON });
  assert.equal(neuve.ok, true);
  assert.equal(auRejeu, false, 'la demande neuve ne rejoue rien');
  const photo = plateau.photo();
  const compteurs = JSON.stringify(plateau.moteur().compteurs());
  assert.deepEqual(await plateau.appeler('essai.confirmation_qui_ecrit_au_rejeu', {}, { jeton: JETON }), STRUCTURE);
  assert.equal(auRejeu, true, 'le rejeu a tourné, puis sa confirmation');
  assert.equal(derniereConsigne(plateau).motif, 'lecture_seule');
  assert.equal(plateau.photo(), photo, 'rien d\'écrit');
  assert.equal(JSON.stringify(plateau.moteur().compteurs()), compteurs, 'aucun compteur n\'avance');
  assert.equal(plateau.moteur().un('etablissements', ids.A1).telephone, telephone);
});

test('E2 (sonde c02, cas c) : une clé symbole du résultat d\'un geste à jeton ne sort jamais, à la demande neuve comme au rejeu, à aucune profondeur ; c\'est une erreur du code qui n\'écrit rien et laisse le jeton libre', async () => {
  const { ids } = leMonde();
  const SYMBOLE = Symbol.for('piliqi.essai.autre');
  let enPlus = () => ({});
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    'essai.symbole': gesteDEssai({
      cible: (tx) => ({ autre: tx.un('users', ids.vendA2) }),
      action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id, ...enPlus(outils) }),
      rejouer: (trace, donnees, session, outils) => ({ type: 'users', id: trace.resultat_id, ...enPlus(outils) }),
      reponse: { nom: 'valeur' },
    }),
  }));
  const ailleurs = plateau.uuids.vendA2;
  assert.equal(plateau.page.Lire.parUuid('users', ailleurs), null, 'R@A1 ne voit pas le vendeur de A2');
  const MESSAGE_DU_RESULTAT = 'essai.symbole : le résultat porte une clé symbole, que la forme de la réponse ne lirait pas';

  assert.equal((await plateau.appeler('essai.symbole', {}, { jeton: JETON })).ok, true);
  enPlus = (outils) => ({ [SYMBOLE]: outils.cible.autre.uuid });
  const photo = plateau.photo();
  const brut = await plateau.page.serveur('essai.symbole', {}, { jeton: JETON });
  assert.deepEqual(simple(brut), STRUCTURE, 'au rejeu, la clé symbole de la sonde c02 ne sort pas');
  assert.equal(brut.resultat, undefined, 'la réponse brute de la page, que lirait un écran, n\'a pas de résultat');
  assert.deepEqual(Object.getOwnPropertySymbols(brut), []);
  assert.equal(JSON.stringify(simple(brut)).includes(ailleurs), false);
  assert.deepEqual(derniereConsigne(plateau), { message: MESSAGE_DU_RESULTAT, motif: 'gestes' });
  assert.equal(plateau.photo(), photo);

  const refuses = [
    [(outils) => ({ [SYMBOLE]: outils.cible.autre.uuid }), MESSAGE_DU_RESULTAT],
    [() => ({ [Symbol('cache')]: 1, nom: 'Rose' }), MESSAGE_DU_RESULTAT],
    [(outils) => ({ nom: { [SYMBOLE]: outils.cible.autre.uuid } }), 'essai.symbole : le champ nom de la réponse n\'est pas une valeur de données'],
    [(outils) => ({ nom: [{ texte: Object.defineProperty({}, SYMBOLE, { value: outils.cible.autre.uuid, enumerable: false }) }] }), 'essai.symbole : le champ nom de la réponse n\'est pas une valeur de données'],
  ];
  for (const [rang, [champs, message]] of refuses.entries()) {
    enPlus = champs;
    const jeton = uuidFictif(400 + rang);
    assert.equal((await refuseSansRienEcrire(plateau, 'essai.symbole', { essai: rang }, jeton, { actions_traitees: 1 })).message, message, `cas ${rang}`);
    enPlus = () => ({});
    assert.equal((await plateau.appeler('essai.symbole', { essai: rang }, { jeton })).rejoue, false, 'le jeton refusé reste libre');
  }
});

test('E2 (sonde c02, cas b) : un champ \'valeur\' ne porte jamais un uuid, ni dans un texte ni dans une clé, à aucune profondeur, en minuscules comme en majuscules ; à la demande neuve comme au rejeu, c\'est une erreur du code qui n\'écrit rien et ne montre pas l\'uuid', async () => {
  const { ids } = leMonde();
  let enPlus = () => ({});
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    'essai.valeur_uuid': gesteDEssai({
      cible: (tx) => ({ autre: tx.un('users', ids.vendA2) }),
      action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id, ...enPlus(outils) }),
      rejouer: (trace, donnees, session, outils) => ({ type: 'users', id: trace.resultat_id, ...enPlus(outils) }),
      reponse: { autre: 'valeur' },
    }),
  }));
  const ailleurs = plateau.uuids.vendA2;
  const visible = plateau.uuids.vendA1;
  assert.equal(plateau.page.Lire.parUuid('users', ailleurs), null, 'R@A1 ne voit pas le vendeur de A2');
  assert.notEqual(plateau.page.Lire.parUuid('users', visible), null, 'R@A1 voit le vendeur de A1');
  const message = 'essai.valeur_uuid : le champ autre de la réponse porte un uuid, que jamais un champ \'valeur\' ne porte : une ligne se désigne par { reference }';
  const sansLUuid = (reponse) => {
    const texte = JSON.stringify(reponse).toLowerCase();
    return !texte.includes(ailleurs) && !texte.includes(visible);
  };

  assert.equal((await plateau.appeler('essai.valeur_uuid', {}, { jeton: JETON })).ok, true);
  enPlus = (outils) => ({ autre: outils.cible.autre.uuid });
  const photo = plateau.photo();
  const rejeu = await plateau.appeler('essai.valeur_uuid', {}, { jeton: JETON });
  assert.deepEqual(rejeu, STRUCTURE, 'au rejeu, l\'uuid de la sonde c02 ne sort pas par un champ \'valeur\'');
  assert.equal(sansLUuid(rejeu), true);
  assert.deepEqual(derniereConsigne(plateau), { message, motif: 'gestes' });
  assert.equal(plateau.photo(), photo);

  const refuses = [
    (outils) => ({ autre: outils.cible.autre.uuid }),
    () => ({ autre: visible }),
    (outils) => ({ autre: outils.cible.autre.uuid.toUpperCase() }),
    (outils) => ({ autre: `voir ${outils.cible.autre.uuid}.` }),
    (outils) => ({ autre: ['a', { b: [1, { c: outils.cible.autre.uuid }] }] }),
    (outils) => ({ autre: { [outils.cible.autre.uuid]: true } }),
    (outils) => ({ autre: { liste: [{ [outils.cible.autre.uuid.toUpperCase()]: 1 }] } }),
  ];
  for (const [rang, champs] of refuses.entries()) {
    enPlus = champs;
    const jeton = uuidFictif(410 + rang);
    const avant = plateau.consignes.length;
    assert.equal((await refuseSansRienEcrire(plateau, 'essai.valeur_uuid', { essai: rang }, jeton, { actions_traitees: 1 })).message, message, `cas ${rang}`);
    assert.equal(plateau.consignes.length, avant + 1);
    enPlus = () => ({});
    assert.equal((await plateau.appeler('essai.valeur_uuid', { essai: rang }, { jeton })).rejoue, false, 'le jeton refusé reste libre');
  }

  const permise = { identifiant: '12345678', empreinte: 'ab'.repeat(32), code: 'A1', reference: '2031-0001', tirets: '0000-0000-0000', n: 3, oui: true, rien: null, liste: ['A2'] };
  enPlus = () => ({ autre: permise });
  const jeton = uuidFictif(420);
  const neuve = await plateau.appeler('essai.valeur_uuid', { essai: 'permis' }, { jeton });
  assert.deepEqual(simple(neuve.resultat.autre), permise, 'des valeurs sans uuid sortent');
  assert.deepEqual(simple((await plateau.appeler('essai.valeur_uuid', { essai: 'permis' }, { jeton })).resultat.autre), permise, 'au rejeu aussi');
});

test('E1 : l\'action d\'un geste à jeton ne lit aucun droit de son auteur (affectation, case, autorisation de société), ni par tx ni par ses lectures ; elle lève, sans rien écrire', async () => {
  const { ids } = leMonde();
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => {
    const lisant = (lecture) => gesteDEssai({
      action: (tx, donnees, session, outils) => {
        lecture(tx, outils, donnees);
        return { type: 'users', id: outils.moi.id };
      },
    });
    return {
      'essai.affectation_tx_lire': lisant((tx, outils) => tx.lire('affectations', (ligne) => ligne.user_id === outils.moi.id)),
      'essai.affectation_tx_un': lisant((tx, outils, donnees) => tx.un('affectations', donnees.affectation)),
      'essai.cases_tx_lire': lisant((tx, outils, donnees) => tx.lire('autorisations_affectations', (ligne) => ligne.affectation_id === donnees.affectation)),
      'essai.affectation_lire_ici': lisant((tx, outils) => outils.lire.ici('affectations')),
      'essai.affectation_lire_un': lisant((tx, outils, donnees) => outils.lire.un('affectations', donnees.affectation)),
      'essai.affectation_lire_compter': lisant((tx, outils) => outils.lire.compter('affectations')),
      'essai.affectation_lire_par_uuid': lisant((tx, outils, donnees) => outils.lire.parUuid('affectations', donnees.ligne)),
      'essai.affectation_lire_ou': lisant((tx, outils) => outils.lire.ou('affectations', () => true)),
      'essai.affectation_d_un_autre': lisant((tx) => tx.lire('affectations', (ligne) => ligne.user_id === ids.vendA1)),
      'essai.cases_d_un_autre': lisant((tx) => {
        const [autre] = tx.lire('affectations', { user_id: ids.vendA1 });
        if (tx.lire('autorisations_affectations', (ligne) => ligne.affectation_id === autre.id).length === 0) {
          throw new Error('le vendeur de A1 a des cases');
        }
      }),
      'essai.droits_dans_la_cible': gesteDEssai({
        cible: (tx, donnees, session, outils) => ({ cases: tx.lire('autorisations_affectations', (ligne) => ligne.affectation_id === donnees.affectation).length, ici: outils.lire.ici('affectations').length }),
      }),
    };
  });
  const [affectation] = lire(plateau, 'affectations', { user_id: plateau.ids.respA1 });
  const donnees = { affectation: affectation.id, ligne: affectation.uuid };
  const lisantLesDroits = [
    ['essai.affectation_tx_lire', 'affectations'], ['essai.affectation_tx_un', 'affectations'], ['essai.cases_tx_lire', 'autorisations_affectations'],
    ['essai.affectation_lire_ici', 'affectations'], ['essai.affectation_lire_un', 'affectations'], ['essai.affectation_lire_compter', 'affectations'],
    ['essai.affectation_lire_par_uuid', 'affectations'], ['essai.affectation_lire_ou', 'affectations'],
  ];
  for (const [rang, [geste, table]] of lisantLesDroits.entries()) {
    const consigne = await refuseSansRienEcrire(plateau, geste, donnees, uuidFictif(370 + rang));
    assert.equal(consigne.message, `l'action d'un geste à jeton lit un droit de son auteur (${table}) : ce contrôle va dans la cible, que le rejeu refait`, geste);
  }
  for (const [rang, geste] of ['essai.affectation_d_un_autre', 'essai.cases_d_un_autre', 'essai.droits_dans_la_cible'].entries()) {
    assert.equal((await plateau.appeler(geste, donnees, { jeton: uuidFictif(380 + rang) })).ok, true, `${geste} : les droits d'un autre compte, ou ceux de l'auteur lus par la cible`);
  }
});

test('E1 : sans jeton, l\'action lit les droits de son auteur (elle n\'a pas de rejeu)', async () => {
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    'essai.sans_jeton': {
      espace: 'etablissement',
      action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id, n: tx.lire('affectations', (ligne) => ligne.user_id === outils.moi.id).length + outils.lire.ici('affectations').length }),
    },
  }));
  const reponse = await plateau.appeler('essai.sans_jeton', {});
  assert.equal(reponse.ok, true);
  assert.equal(reponse.resultat.n > 1, true);
});

test('E1 (sonde t02) : le droit de l\'auteur contrôlé dans l\'action lève dès qu\'il l\'a ; perdu, le même jeton et un jeton neuf reçoivent la même réponse', async () => {
  const plateau = await pageAvecDesGestesDEssai('P@societe', (page) => ({
    'essai.droit_dans_l_action': {
      espace: ['societe', 'etablissement'], jeton: 'societe', autorisation: null, reponse: {},
      cible: () => null,
      action(tx, donnees, session, outils) {
        if (tx.lire('autorisations_societe', (ligne) => ligne.user_id === outils.moi.id && ligne.autorisation === 'societe.responsables.nommer').length === 0) {
          throw new page.RefusAutorisation({ autorisation: 'societe.responsables.nommer' });
        }
        return { type: 'users', id: outils.moi.id };
      },
      rejouer: (trace) => ({ type: 'users', id: trace.resultat_id }),
    },
  }));
  assert.equal((await plateau.appeler('autorisations.cocher', DROIT_DE_NOMMER.AT(plateau.uuids))).ok, true);
  plateau.connecter('AT@societe');
  const consigne = await refuseSansRienEcrire(plateau, 'essai.droit_dans_l_action', {}, JETON);
  assert.match(consigne.message, /lit un droit de son auteur \(autorisations_societe\)/u);
  plateau.consignes.splice(0);
  const sessionDeLAdministrateur = plateau.stockage.getItem(CLE_DE_LA_SESSION);
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('autorisations.cocher', { ...DROIT_DE_NOMMER.AT(plateau.uuids), autorisations_societe: [] })).ok, true);
  const rejeu = await rejeuCommeNeuve(plateau, 'essai.droit_dans_l_action', {}, JETON, uuidFictif(390), sessionDeLAdministrateur);
  assert.equal(rejeu.refus.cle_message, 'refus.autorisation');
});

/* ---------- Un texte tapé dans la réponse (08/12/2026, après 81432ab8) : le nom d'un compte sort par { colonne },
   lu par le serveur sur la seule ligne du résultat, relue dans la portée et projetée comme Lire la montre ; la
   confirmation d'un geste à jeton se construit sur la réponse mise en forme ---------- */

/** Des noms qui portent un uuid : exact, en majuscules, au milieu d'un texte ; l'uuid d'une ligne invisible de l'auteur ou d'une autre société. */
function nomsAuFormatUuid(uuids) {
  return [
    '8002d5d0-139b-4a4f-aee4-14c44c1aa768',
    '8002D5D0-139B-4A4F-AEE4-14C44C1AA768',
    'Jean 8002d5d0-139b-4a4f-aee4-14c44c1aa768 Dupont',
    uuids.vendA2,
    `Voir ${uuids.vendB1.toUpperCase()}`,
  ];
}

test('un nom qui porte un uuid crée le compte, par compte.creer (propriétaire, responsable) et par administrateur.creer ; la réponse rejouée est la réponse neuve, nom compris, dans le même ordre ; la confirmation porte le nom', async () => {
  const creations = [
    ['P@societe', 'compte.creer', (plateau, nom) => ({ role: 'vendeur', etablissement: plateau.uuids.A1, nom }), ['type', 'uuid', 'identifiant', 'role', 'nom', 'etablissement'], 'confirmation.compte.creer.vendeur'],
    ['R@A1', 'compte.creer', (plateau, nom) => ({ role: 'observateur', etablissement: plateau.uuids.A1, nom }), ['type', 'uuid', 'identifiant', 'role', 'nom', 'etablissement'], 'confirmation.compte.creer.observateur'],
    ['P@societe', 'administrateur.creer', (plateau, nom) => ({ nom, tous: true }), ['type', 'uuid', 'identifiant', 'nom'], 'confirmation.administrateur.creer'],
  ];
  let rang = 0;
  for (const [session, geste, donneesDe, cles, message] of creations) {
    const plateau = await ouvrirUnePage({ session });
    assert.equal(plateau.page.Lire.parUuid('users', plateau.uuids.vendA2) === null, session === 'R@A1', `${session} : l'uuid de vendA2, invisible du responsable de A1`);
    for (const nom of nomsAuFormatUuid(plateau.uuids)) {
      const jeton = uuidFictif(600 + rang);
      rang += 1;
      const donnees = donneesDe(plateau, nom);
      const neuve = await plateau.appeler(geste, donnees, { jeton });
      assert.equal(neuve.ok, true, `${session} ${geste} « ${nom} » : ${JSON.stringify(neuve)}`);
      assert.equal(neuve.rejoue, false);
      assert.deepEqual(Object.keys(neuve.resultat), cles, 'les champs de la forme, dans son ordre');
      assert.equal(neuve.resultat.nom, nom);
      assert.equal(lire(plateau, 'users', { uuid: neuve.resultat.uuid })[0].name, nom, 'le compte est créé sous le nom tapé');
      assert.deepEqual(neuve.confirmation, { cle_message: message, parametres: { nom, identifiant: neuve.resultat.identifiant } });
      assert.equal(plateau.texte(neuve.confirmation).includes(nom), true, 'le message de confirmation porte le nom');
      const photo = plateau.photo();
      const compteurs = JSON.stringify(plateau.moteur().compteurs());
      const rejeu = await plateau.appeler(geste, donnees, { jeton });
      assert.equal(JSON.stringify(rejeu), JSON.stringify({ ...neuve, rejoue: true }), `${session} ${geste} « ${nom} » : la réponse rejouée est la réponse neuve, champ pour champ et dans le même ordre`);
      assert.equal(plateau.photo(), photo, 'le rejeu n\'écrit rien');
      assert.equal(JSON.stringify(plateau.moteur().compteurs()), compteurs);
    }
    assert.deepEqual(plateau.consignes, [], session);
  }
});

test('rejeu d\'un compte au nom qui porte un uuid, que l\'auteur ne voit plus : introuvable, comme une donnée absente, sans son nom ni son identifiant, rien d\'écrit', async () => {
  const changements = [
    ['nommé responsable', (plateau, uuid) => ['compte.nommer_responsable', { compte: uuid, etablissement: plateau.uuids.A1 }]],
    ['devenu administrateur', (plateau, uuid) => ['compte.modifier', { compte: uuid, role: 'administrateur', tous: false, etablissements: [plateau.uuids.A1] }]],
  ];
  for (const [rang, [etiquette, changement]] of changements.entries()) {
    const plateau = await ouvrirUnePage({ session: 'R@A1' });
    const nom = `Jean ${plateau.uuids.vendA2} ${etiquette}`;
    const donnees = { role: 'vendeur', etablissement: plateau.uuids.A1, nom };
    const jeton = uuidFictif(640 + rang);
    const premiere = await plateau.appeler('compte.creer', donnees, { jeton });
    assert.equal(premiere.ok, true, etiquette);
    assert.equal(premiere.resultat.nom, nom);
    plateau.connecter('P@societe');
    const [geste, donneesDuChangement] = changement(plateau, premiere.resultat.uuid);
    assert.equal((await plateau.appeler(geste, donneesDuChangement)).ok, true, etiquette);
    plateau.connecter('R@A1');
    const photo = plateau.photo();
    const rejeu = await plateau.appeler('compte.creer', donnees, { jeton });
    assert.deepEqual(rejeu, INTROUVABLE, etiquette);
    const texte = JSON.stringify(rejeu);
    assert.equal(texte.includes(nom) || texte.includes(plateau.uuids.vendA2) || texte.includes(premiere.resultat.identifiant) || texte.includes(premiere.resultat.uuid), false, etiquette);
    assert.equal(plateau.photo(), photo);
    assert.deepEqual(plateau.consignes, []);
  }
});

/**
 * Un geste d'essai à jeton de société sur un compte que l'auteur lit (donnees.compte), dont la forme lit le nom et
 * mot_de_passe_est_l_identifiant (« vue de l'équipe ») de la ligne du résultat ; sa confirmation garde ce qu'elle
 * reçoit dans `recues`.
 */
function gesteQuiLitDesColonnes(page, recues) {
  return {
    espace: ['societe', 'etablissement'],
    jeton: 'societe',
    cible: () => null,
    action(tx, donnees, session, outils) {
      const compte = outils.lire.parUuid('users', donnees.compte);
      if (compte === null) {
        throw new page.Introuvable();
      }
      return { type: 'users', id: compte.id };
    },
    rejouer: (trace) => ({ type: 'users', id: trace.resultat_id }),
    reponse: { nom: { colonne: 'name' }, provisoire: { colonne: 'mot_de_passe_est_l_identifiant' } },
    resultat: 'users',
    confirmation: (...recu) => {
      recues.push(recu);
      return { cle_message: 'confirmation.deconnexion', parametres: {} };
    },
  };
}

test('{ colonne } : une colonne « vue de l\'équipe » sort comme Lire la montre, null au lecteur que la règle ne nomme pas, sa valeur au lecteur qu\'elle nomme, à la demande neuve comme au rejeu ; la confirmation ne reçoit que la réponse mise en forme', async () => {
  const recues = [];
  const plateau = await pageAvecDesGestesDEssai('P@societe', (page) => ({ 'essai.colonnes': gesteQuiLitDesColonnes(page, recues) }));
  const { ids } = plateau;
  assert.equal(plateau.moteur().un('users', ids.vendA1).mot_de_passe_est_l_identifiant, true, 'vendA1 a l\'identifiant pour mot de passe');
  ['pA', 'adminTousA', 'adminSelA', 'respA1'].forEach((nom) => assert.equal(plateau.moteur().un('users', ids[nom]).mot_de_passe_est_l_identifiant, false, `${nom}, l'auteur, ne l'a pas`));
  /* comptes-et-equipe.md : le compte lui-même, le propriétaire, et le responsable d'un vendeur de son établissement ;
     aucun administrateur. */
  const lecteurs = [['P@societe', true], ['P@A1', true], ['R@A1', true], ['V@A1', true], ['AT@societe', null], ['AT@A1', null], ['AS@societe', null], ['AS@A1', null]];
  for (const [rang, [session, attendu]] of lecteurs.entries()) {
    plateau.connecter(session);
    assert.equal(simple(plateau.page.Lire.parUuid('users', plateau.uuids.vendA1)).mot_de_passe_est_l_identifiant, attendu, `${session} : ce que Lire montre`);
    const jeton = uuidFictif(650 + rang);
    const avant = recues.length;
    const neuve = await plateau.appeler('essai.colonnes', { compte: plateau.uuids.vendA1 }, { jeton });
    assert.deepEqual(neuve, {
      ok: true,
      resultat: { type: 'utilisateur', uuid: plateau.uuids.vendA1, nom: 'Vera Vendeuse', provisoire: attendu },
      rejoue: false,
      confirmation: { cle_message: 'confirmation.deconnexion', parametres: {} },
    }, session);
    const rejeu = await plateau.appeler('essai.colonnes', { compte: plateau.uuids.vendA1 }, { jeton });
    assert.equal(JSON.stringify(rejeu), JSON.stringify({ ...neuve, rejoue: true }), `${session} : au rejeu`);
    assert.equal(recues.length, avant + 2, 'une confirmation par réponse');
    recues.slice(avant).forEach((recu) => {
      assert.equal(recu.length, 1, 'la confirmation d\'un geste à jeton ne reçoit que la réponse mise en forme, ni les données ni le résultat brut');
      assert.equal(Object.isFrozen(recu[0]), true);
      assert.deepEqual(Object.keys(recu[0]), ['type', 'uuid', 'nom', 'provisoire'], 'ni id ni autre champ brut');
      assert.deepEqual(simple(recu[0]), neuve.resultat, `${session} : exactement ce qui sort`);
    });
  }
  assert.deepEqual(plateau.consignes, []);
});

test('{ colonne } : seule la ligne du résultat se lit ; invisible de l\'auteur, elle est introuvable dès la demande neuve, sans rien d\'elle ; un champ { colonne } rendu par l\'action ou le rejeu, ou un résultat d\'une autre table que celle déclarée, est une erreur du code qui n\'écrit rien et laisse le jeton libre', async () => {
  const { ids } = leMonde();
  let rendu = () => ({ type: 'users', id: ids.respA1 });
  const plateau = await pageAvecDesGestesDEssai('R@A1', () => ({
    'essai.colonne': {
      ...gesteDEssai({
        action: () => rendu(),
        rejouer: (trace) => ({ ...rendu(), id: trace.resultat_id }),
        reponse: { nom: { colonne: 'name' } },
      }),
      resultat: 'users',
    },
  }));
  assert.equal(plateau.page.Lire.parUuid('users', plateau.uuids.vendA2), null, 'R@A1 ne voit pas le vendeur de A2');

  rendu = () => ({ type: 'users', id: ids.vendA2 });
  const photo = plateau.photo();
  const invisible = await plateau.appeler('essai.colonne', { essai: 'invisible' }, { jeton: uuidFictif(670) });
  assert.deepEqual(invisible, INTROUVABLE);
  assert.equal(JSON.stringify(invisible).includes('Valentin') || JSON.stringify(invisible).includes(plateau.uuids.vendA2), false);
  assert.equal(plateau.photo(), photo, 'rien d\'écrit, la trace comprise');
  assert.deepEqual(tracesDu(plateau, uuidFictif(670)), []);

  const refuses = [
    [() => ({ type: 'users', id: ids.respA1, nom: 'Rémi Responsable' }), 'essai.colonne : le champ nom de la réponse est une colonne de la ligne du résultat, que le serveur lit lui-même : ni l\'action ni le rejeu ne le rendent'],
    [() => ({ type: 'users', id: ids.respA1, nom: null }), 'essai.colonne : le champ nom de la réponse est une colonne de la ligne du résultat, que le serveur lit lui-même : ni l\'action ni le rejeu ne le rendent'],
    [() => ({ type: 'etablissements', id: ids.A1 }), 'essai.colonne : le résultat est une ligne de etablissements, et la forme de la réponse lit les colonnes d\'une ligne de users'],
  ];
  for (const [rang, [resultat, message]] of refuses.entries()) {
    rendu = resultat;
    const jeton = uuidFictif(671 + rang);
    assert.equal((await refuseSansRienEcrire(plateau, 'essai.colonne', { essai: rang }, jeton, { actions_traitees: 1 })).message, message, `cas ${rang}`);
    rendu = () => ({ type: 'users', id: ids.respA1 });
    assert.equal((await plateau.appeler('essai.colonne', { essai: rang }, { jeton })).rejoue, false, 'le jeton refusé reste libre');
  }

  rendu = () => ({ type: 'users', id: ids.respA1 });
  const jeton = uuidFictif(680);
  assert.deepEqual((await plateau.appeler('essai.colonne', { essai: 'rejeu' }, { jeton })).resultat, { type: 'utilisateur', uuid: plateau.uuids.respA1, nom: 'Rémi Responsable' });
  for (const [resultat, message] of refuses.slice(0, 2)) {
    rendu = resultat;
    const avant = plateau.photo();
    assert.deepEqual(await plateau.appeler('essai.colonne', { essai: 'rejeu' }, { jeton }), STRUCTURE, 'au rejeu');
    assert.equal(derniereConsigne(plateau).message, message);
    assert.equal(plateau.photo(), avant);
  }
});

test('{ colonne } : une colonne de la ligne même du résultat, que Lire montre, dans la table que le geste déclare (resultat) ; id, uuid, *_id, une référence, une colonne secrète, inexistante ou d\'une autre table, et une table sans politique de lecture se refusent à la déclaration', async () => {
  const refus = [];
  let sansPolitique = null;
  await ouvrirUnePage({
    avantLeScellement: (page) => {
      const tables = page.SCHEMA.tables;
      sansPolitique = Object.keys(tables).find((table) => tables[table].colonnes.uuid !== undefined && tables[table].colonnes.uuid.type === 'uuid'
        && !page.__base.lectures.TABLES_AVEC_POLITIQUE.includes(table));
      const aJeton = { espace: 'societe', jeton: 'societe', cible: () => null, action: () => ({}), rejouer: () => ({}) };
      const COLONNE = /qui n'est pas une valeur de la ligne de/u;
      const TABLE = /resultat est une table du schéma désignée par un uuid, qui a une politique de lecture/u;
      const cas = [
        ...[
          ['id', 'users'], ['uuid', 'users'], ['societe_id', 'users'], ['compte_id', 'users'], ['cree_par', 'users'], ['statut_change_par', 'users'],
          ['password', 'users'], ['jeton_acces_redonne', 'users'], ['inexistante', 'users'], ['nom', 'users'], ['est_etablissement_principal', 'users'],
          ['name', 'etablissements'], ['avant_la_nomination', 'affectations'], ['nomme_par', 'affectations'], ['Name', 'users'], [12, 'users'], [null, 'users'],
        ].map(([colonne, resultat]) => [{ ...aJeton, reponse: { nom: { colonne } }, resultat }, COLONNE]),
        [{ ...aJeton, reponse: { nom: { colonne: 'name' } } }, /le geste déclare la table de cette ligne \(resultat\)/u],
        [{ ...aJeton, reponse: { nom: { colonne: 'name' } }, resultat: null }, /le geste déclare la table de cette ligne \(resultat\)/u],
        [{ ...aJeton, reponse: { nom: 'valeur' }, resultat: 'users' }, /resultat n'existe que pour un geste dont la forme de la réponse lit une colonne/u],
        [{ espace: 'societe', action: () => ({}), resultat: 'users' }, /resultat n'existe que pour un geste dont la forme de la réponse lit une colonne/u],
        [{ ...aJeton, reponse: { nom: { colonne: 'name' } }, resultat: sansPolitique }, TABLE],
        [{ ...aJeton, reponse: { nom: { colonne: 'identifiant' } }, resultat: 'identifiants' }, TABLE],
        [{ ...aJeton, reponse: { nom: { colonne: 'action' } }, resultat: 'actions_traitees' }, TABLE],
        [{ ...aJeton, reponse: { nom: { colonne: 'name' } }, resultat: 'tables_inconnues' }, TABLE],
        [{ ...aJeton, reponse: { nom: { colonne: 'name', aussi: 'valeur' } }, resultat: 'users' }, /vaut 'valeur' ou \{ reference/u],
        [{ ...aJeton, reponse: { nom: { colonne: 'name', reference: 'users' } }, resultat: 'users' }, /vaut 'valeur' ou \{ reference/u],
      ];
      cas.forEach(([definition, message], rang) => {
        const nom = `essai.colonne_${String.fromCharCode(97 + Math.floor(rang / 26), 97 + (rang % 26))}`;
        assert.throws(() => page.GESTES.declarer(nom, definition), (erreur) => erreur.detail.motif === 'gestes' && message.test(erreur.message), `${nom} : ${JSON.stringify(definition.reponse)} ${String(definition.resultat)}`);
        assert.equal(page.GESTES.definition(nom), null);
        refus.push(nom);
      });
      const forme = { nom: { colonne: 'name' }, provisoire: { colonne: 'mot_de_passe_est_l_identifiant' }, compte: { reference: 'users' }, n: 'valeur' };
      page.GESTES.declarer('essai.colonnes_justes', { ...aJeton, reponse: forme, resultat: 'users' });
      forme.nom.colonne = 'email';
      const gardee = page.GESTES.definition('essai.colonnes_justes');
      assert.equal(Object.isFrozen(gardee.reponse.nom) && Object.isFrozen(gardee.reponse.provisoire), true, 'la forme gardée est gelée');
      assert.deepEqual(simple(gardee.reponse), { nom: { colonne: 'name' }, provisoire: { colonne: 'mot_de_passe_est_l_identifiant' }, compte: { reference: 'users' }, n: 'valeur' }, 'la forme gardée est une copie');
      assert.equal(gardee.resultat, 'users');
      page.GESTES.declarer('essai.colonne_de_la_societe', { ...aJeton, reponse: { principal: { colonne: 'est_etablissement_principal' }, nom: { colonne: 'nom' } }, resultat: 'etablissements' });
      assert.equal(page.GESTES.definition('essai.colonne_de_la_societe').resultat, 'etablissements');
      page.GESTES.declarer('essai.sans_colonne', { ...aJeton, reponse: { nom: 'valeur' } });
      assert.equal(page.GESTES.definition('essai.sans_colonne').resultat, null, 'sans { colonne }, aucune table du résultat');
    },
  });
  assert.notEqual(sansPolitique, undefined);
  assert.equal(refus.length, 27);
});
