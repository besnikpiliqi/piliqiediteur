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
const CREATION = (ids) => ({ role: 'vendeur', etablissement_id: ids.A1, nom: 'Nina Nouvelle' });

function lire(plateau, table, filtre) {
  return simple(plateau.moteur().lire(table, filtre));
}

/** L'empreinte d'une demande, calculée ici par node:crypto sur le JSON canonique de la page. */
function empreinteDe(plateau, geste, donnees) {
  return crypto.createHash('sha256').update(plateau.page.Empreinte.json({ geste, donnees }), 'utf8').digest('hex');
}

test('même jeton, même contenu, même compte : le résultat enregistré, sans rien écrire', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const premiere = await plateau.appeler('compte.creer', CREATION(plateau.ids), { jeton: JETON });
  assert.equal(premiere.ok, true);
  assert.equal(premiere.rejoue, false);
  const photo = plateau.photo();
  const compteurs = JSON.stringify(plateau.moteur().compteurs());
  const seconde = await plateau.appeler('compte.creer', CREATION(plateau.ids), { jeton: JETON });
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
  const premiere = await plateau.appeler('compte.creer', CREATION(plateau.ids), { jeton: JETON });
  assert.equal((await plateau.appeler('compte.modifier', { user_id: premiere.resultat.id, role: 'observateur' })).ok, true);
  const seconde = await plateau.appeler('compte.creer', CREATION(plateau.ids), { jeton: JETON });
  assert.equal(seconde.rejoue, true);
  assert.equal(seconde.resultat.id, premiere.resultat.id);
  assert.equal(seconde.resultat.identifiant, premiere.resultat.identifiant);
  assert.equal(seconde.resultat.role, 'observateur');
  assert.equal(seconde.confirmation.cle_message, 'confirmation.compte.creer.observateur');
});

test('même jeton, autre contenu : refusé, rien n\'est écrit', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('compte.creer', CREATION(plateau.ids), { jeton: JETON })).ok, true);
  const photo = plateau.photo();
  const reponse = await plateau.appeler('compte.creer', { ...CREATION(plateau.ids), nom: 'Autre Nom' }, { jeton: JETON });
  assert.deepEqual(reponse, { ok: false, refus: { cle_message: 'refus.jeton.autre_demande', parametres: {}, regle: null } });
  assert.equal(plateau.texte(reponse.refus), 'Cette demande a déjà été envoyée avec un autre contenu. Rechargez la page.');
  assert.equal(plateau.photo(), photo);
});

test('même jeton, même contenu, autre compte de la société : refusé', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('compte.creer', CREATION(plateau.ids), { jeton: JETON })).ok, true);
  plateau.connecter('R@A1');
  const photo = plateau.photo();
  const reponse = await plateau.appeler('compte.creer', CREATION(plateau.ids), { jeton: JETON });
  assert.equal(reponse.refus.cle_message, 'refus.jeton.autre_demande');
  assert.equal(plateau.photo(), photo);
});

test('même jeton, autre geste : refusé', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('compte.creer', CREATION(plateau.ids), { jeton: JETON })).ok, true);
  const reponse = await plateau.appeler('administrateur.creer', { nom: 'Ada Admin', tous: true }, { jeton: JETON });
  assert.equal(reponse.refus.cle_message, 'refus.jeton.autre_demande');
});

test('le jeton d\'une demande déjà traitée du monde : refusé dans sa société, libre dans une autre', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const ici = await plateau.appeler('compte.creer', CREATION(plateau.ids), { jeton: uuidFictif(2) });
  assert.equal(ici.refus.cle_message, 'refus.jeton.autre_demande');
  plateau.connecter('PV@B1');
  const ailleurs = await plateau.appeler('compte.creer', { role: 'vendeur', etablissement_id: plateau.ids.B1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(2) });
  assert.equal(ailleurs.ok, true);
  assert.equal(ailleurs.rejoue, false);
  assert.equal(lire(plateau, 'actions_traitees_de_la_societe', { jeton: uuidFictif(2) }).length, 2);
});

test('un refusé n\'inscrit pas son jeton : la demande corrigée passe avec le même jeton', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const refusee = await plateau.appeler('compte.creer', { ...CREATION(plateau.ids), nom: '' }, { jeton: JETON });
  assert.equal(refusee.refus.cle_message, 'refus.comptes.nom_obligatoire');
  assert.equal(lire(plateau, 'actions_traitees_de_la_societe', { jeton: JETON }).length, 0);
  const corrigee = await plateau.appeler('compte.creer', CREATION(plateau.ids), { jeton: JETON });
  assert.equal(corrigee.ok, true);
  assert.equal(corrigee.rejoue, false);
});

test('jeton absent ou mal formé : refus.base.structure, détail à la console', async () => {
  for (const options of [{}, { jeton: 'pas-un-uuid' }, { jeton: JETON.toUpperCase() }, { jeton: 42 }]) {
    const plateau = await ouvrirUnePage({ session: 'P@societe' });
    const photo = plateau.photo();
    const reponse = await plateau.appeler('compte.creer', CREATION(plateau.ids), options);
    assert.deepEqual(reponse, { ok: false, refus: { cle_message: 'refus.base.structure', parametres: {}, regle: null } });
    assert.equal(plateau.photo(), photo);
    assert.equal(plateau.consignes.length, 1);
    assert.equal(simple(plateau.consignes[0][1]).detail.motif, 'jeton');
  }
});

test('un geste sans jeton ignore celui qu\'on lui donne', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const premiere = await plateau.appeler('compte.suspendre', { user_id: plateau.ids.obsA1 }, { jeton: JETON });
  assert.equal(premiere.ok, true);
  assert.equal(lire(plateau, 'actions_traitees_de_la_societe', { jeton: JETON }).length, 0);
  const seconde = await plateau.appeler('compte.suspendre', { user_id: plateau.ids.obsA1 }, { jeton: JETON });
  assert.equal(seconde.refus.cle_message, 'refus.comptes.pas_actif');
});

test('l\'inscription du jeton et l\'identifiant créé gardent le jeton et l\'empreinte de la demande', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const donnees = CREATION(plateau.ids);
  const reponse = await plateau.appeler('compte.creer', donnees, { jeton: JETON });
  const attendue = empreinteDe(plateau, 'compte.creer', donnees);
  const [trace] = lire(plateau, 'actions_traitees_de_la_societe', { jeton: JETON });
  assert.deepEqual({ ...trace, id: null }, {
    id: null, societe_id: plateau.ids.A, jeton: JETON, action: 'compte.creer', user_id: plateau.ids.pA, empreinte_demande: attendue,
    resultat_type: 'users', resultat_id: reponse.resultat.id, created_at: plateau.horloge.instant,
  });
  const [identifiant] = lire(plateau, 'identifiants', { user_id: reponse.resultat.id });
  assert.equal(identifiant.jeton_de_creation, JETON);
  assert.equal(identifiant.empreinte_de_creation, attendue);
  assert.equal(identifiant.identifiant, reponse.resultat.identifiant);

  const administrateur = await plateau.appeler('administrateur.creer', { nom: 'Ada Admin', tous: true }, { jeton: uuidFictif(201) });
  const [identifiantAdministrateur] = lire(plateau, 'identifiants', { user_id: administrateur.resultat.id });
  assert.equal(identifiantAdministrateur.jeton_de_creation, uuidFictif(201));
  assert.equal(identifiantAdministrateur.empreinte_de_creation, empreinteDe(plateau, 'administrateur.creer', { nom: 'Ada Admin', tous: true }));
  const rejeu = await plateau.appeler('administrateur.creer', { nom: 'Ada Admin', tous: true }, { jeton: uuidFictif(201) });
  assert.equal(rejeu.rejoue, true);
  assert.deepEqual(rejeu.resultat, administrateur.resultat);
});

test('l\'empreinte ne dépend pas de l\'ordre des champs, et change avec leur valeur', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const donnees = CREATION(plateau.ids);
  const inverses = Object.fromEntries(Object.entries(donnees).reverse());
  assert.equal(empreinteDe(plateau, 'compte.creer', inverses), empreinteDe(plateau, 'compte.creer', donnees));
  assert.equal((await plateau.appeler('compte.creer', donnees, { jeton: JETON })).rejoue, false);
  assert.equal((await plateau.appeler('compte.creer', inverses, { jeton: JETON })).rejoue, true);
  assert.notEqual(empreinteDe(plateau, 'compte.creer', { ...donnees, role: 'observateur' }), empreinteDe(plateau, 'compte.creer', donnees));
});

/* ---------- Jeton d'établissement (actions_traitees) ---------- */

/** Une page dont le catalogue a, pour le test, un geste au jeton d'établissement (comme la vente du module 6). */
async function pageAvecUnGesteDEtablissement(session) {
  const plateau = await ouvrirUnePage({ session });
  plateau.page.GESTES.declarer('essai.jeton_d_etablissement', {
    espace: 'etablissement',
    jeton: 'etablissement',
    action(tx, donnees, ici) {
      tx.modifier('etablissements', ici.etablissement_id, { ville: donnees.ville });
      return { type: 'etablissements', id: ici.etablissement_id };
    },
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
  assert.deepEqual(seconde.resultat, { type: 'etablissements', id: plateau.ids.A1 });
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
  assert.deepEqual(ailleurs.resultat, { type: 'etablissements', id: plateau.ids.A2 });
});

test('un jeton d\'établissement ne se déclare que dans le panneau d\'un établissement', async () => {
  const plateau = await ouvrirUnePage();
  assert.throws(() => plateau.page.GESTES.declarer('essai.jeton_hors_du_panneau', {
    espace: ['etablissement', 'societe'], jeton: 'etablissement', action: () => ({}),
  }), (erreur) => erreur.detail.motif === 'gestes');
});
