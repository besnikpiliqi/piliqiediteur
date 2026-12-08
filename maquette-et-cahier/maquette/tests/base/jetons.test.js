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
 * `toujoursLu` : le compte créé reste lisible de l'auteur, ce qui prouve que c'est le contrôle de l'auteur qui refuse.
 * Un geste à jeton absent de ce tableau fait échouer le test.
 */
const REJEUX_DE_CHAQUE_GESTE_A_JETON = Object.freeze({
  'compte.creer': [
    {
      nom: 'responsable retiré', auteur: 'R@A1', droits: [], attendu: 'page.introuvable', toujoursLu: false,
      donnees: (plateau) => ({ role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nina Nouvelle' }),
      changement: (plateau) => ['compte.retirer', { compte: plateau.uuids.respA1 }],
    },
    {
      nom: 'responsable suspendu', auteur: 'R@A1', droits: [], attendu: 'page.introuvable', toujoursLu: false,
      donnees: (plateau) => ({ role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nina Nouvelle' }),
      changement: (plateau) => ['compte.suspendre', { compte: plateau.uuids.respA1 }],
    },
    {
      nom: 'responsable devenu vendeur', auteur: 'R@A1', droits: [], attendu: 'refus.autorisation', toujoursLu: false,
      donnees: (plateau) => ({ role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nina Nouvelle' }),
      changement: (plateau) => ['compte.modifier', { compte: plateau.uuids.respA1, role: 'vendeur' }],
    },
    {
      nom: 'responsable privé d\'une case qu\'il a donnée', auteur: 'R@A1', droits: [], attendu: 'refus.autorisations.au_dela_des_siennes', toujoursLu: true,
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
      nom: 'administrateur d\'une sélection retiré', auteur: 'AS@A1', droits: ['AS'], attendu: 'page.introuvable', toujoursLu: false,
      donnees: (plateau) => ({ role: 'responsable', etablissement: plateau.uuids.A1, nom: 'Rita Resp' }),
      changement: (plateau) => ['compte.retirer', { compte: plateau.uuids.adminSelA }],
    },
    {
      nom: 'administrateur d\'une sélection suspendu', auteur: 'AS@societe', droits: ['AS'], attendu: 'page.introuvable', toujoursLu: false,
      donnees: (plateau) => ({ role: 'responsable', etablissement: plateau.uuids.A1, nom: 'Rita Resp' }),
      changement: (plateau) => ['compte.suspendre', { compte: plateau.uuids.adminSelA }],
    },
    {
      nom: 'administrateur d\'une sélection sorti de l\'établissement', auteur: 'AS@societe', droits: ['AS'], attendu: 'page.introuvable', toujoursLu: false,
      donnees: (plateau) => ({ role: 'responsable', etablissement: plateau.uuids.A1, nom: 'Rita Resp' }),
      changement: (plateau) => ['administrateur.portee', { compte: plateau.uuids.adminSelA, tous: false, etablissements: [plateau.uuids.A2] }],
    },
    {
      nom: 'administrateur de tous les établissements privé du droit de nommer', auteur: 'AT@societe', droits: ['AT'], attendu: 'refus.autorisation', toujoursLu: true,
      donnees: (plateau) => ({ role: 'responsable', etablissement: plateau.uuids.A2, nom: 'Rita Resp' }),
      changement: (plateau) => ['autorisations.cocher', { compte: plateau.uuids.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: [] }],
    },
  ],
  'administrateur.creer': [
    {
      nom: 'propriétaire répétant depuis le panneau d\'un établissement', auteur: 'P@societe', repetition: 'P@A1', droits: [], attendu: 'page.pas_ouverte', toujoursLu: true,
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

/** Un geste d'essai qui désigne un compte que l'auteur lit, et dont la cible ne contrôle rien (comme le dit s10). */
function gesteSurUnCompte(page, rejouer) {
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
    }),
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
    outils: ['cible', 'ecritsParLaDemande', 'empreinte', 'jeton', 'lire', 'moi', 'resultat'], resultat: plateau.uuids.vendA1, gele: true,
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
  const plateau = await pageAvecDesGestesDEssai('R@A1', (page) => {
    const creer = page.GESTES.definition('compte.creer');
    return {
      'essai.lignes_de_la_demande': gesteSurUnCompte(page, (trace, donnees, session, outils) => {
        lignesDeLaDemande(outils);
        return { type: 'users', id: trace.resultat_id };
      }),
      /* La création d'un compte de l'établissement de la session : ses données ne nomment pas l'établissement, et la
         même demande, faite avec le même jeton dans une autre société, écrit des lignes au même jeton et à la même
         empreinte. */
      'essai.compte_de_l_etablissement': {
        espace: 'etablissement',
        jeton: 'etablissement',
        cible: () => null,
        action(tx, donnees, session, outils) {
          const completes = { ...donnees, etablissement: outils.lire.un('etablissements', session.etablissement_id).uuid };
          const cible = creer.cible(tx, completes, session, outils);
          return { type: 'users', id: creer.action(tx, completes, session, Object.freeze({ ...outils, cible })).id };
        },
        rejouer(trace, donnees, session, outils) {
          lignesDeLaDemande(outils);
          return { type: 'users', id: trace.resultat_id };
        },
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
        tx.modifier('etablissements', ici.etablissement_id, { ville: donnees.ville });
        return { type: 'etablissements', id: ici.etablissement_id };
      },
      rejouer: (trace) => ({ type: 'etablissements', id: trace.resultat_id }),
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
