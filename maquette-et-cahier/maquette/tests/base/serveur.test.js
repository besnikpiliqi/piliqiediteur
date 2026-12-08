/* Le serveur de la page (plan, 1.9 et 1.10 ; étape 1c) : le compteur des appels, la file, les contrôles dans leur
   ordre (origine, geste, données, jeton, espace, autorisation, avant, transaction : session, autorisation et jeton de
   nouveau, action), la traduction de chaque refus par le catalogue (refus.base.structure pour une erreur technique ou
   une clé absente, son détail à la console seulement), l'annulation de tout ce qu'un geste refusé avait écrit, les
   branchements de la persistance, et le déterminisme : deux pages qui jouent la même suite écrivent les mêmes lignes,
   sans hasard ni heure réelle. Le résultat désigne sa ligne par { type (nom polymorphe), uuid }, vérifié dans la
   transaction : aucune clé « id », « *_id » ni colonne secrète ne sort. Rien après la validation ne change un succès
   en refus : la réponse entière, confirmation comprise, se vérifie avant elle ; la session s'écrit avant elle et
   revient telle qu'elle était quand elle échoue ; une annonce qui lève ne change pas la réponse. Les gestes « essai.* »
   sont déclarés par le test, dans le catalogue de sa seule page, avant qu'il se scelle ; scellé, le catalogue refuse
   toute déclaration, et ni lui ni une définition ne se changent. Un geste d'essai à jeton déclare sa cible et son
   rejeu (AVEC_JETON). */
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const test = require('node:test');
const assert = require('node:assert/strict');
const { ouvrirUnePage, simple, stockageEnMemoire, INSTANT_DU_MONDE } = require('./plateau.js');
const { fauxIndexedDB } = require('./faux-navigateur.js');
const { DOSSIER_DE_LA_BASE, FICHIERS_DE_LA_PAGE, chargerLaPage } = require('./charger.js');
const { uuidFictif } = require('./contexte.js');

/** Les tables des noms polymorphes (cahier/2), pour rejouer un résultat enregistré sous son nom polymorphe. */
const TABLE_DU_NOM = chargerLaPage().SCHEMA.nomsPolymorphes;
/**
 * Ce qu'un geste d'essai à jeton déclare en plus : une cible sans recherche, le rejeu du résultat enregistré (un
 * geste à jeton contrôle sa cible avant l'action comme avant le rejeu, isolation F1) et la forme de sa réponse, sans
 * autre champ que la ligne rendue (troisième contrôle, E2).
 */
const AVEC_JETON = Object.freeze({
  cible: () => null,
  rejouer: (trace) => ({ type: TABLE_DU_NOM[trace.resultat_type], id: trace.resultat_id }),
  reponse: {},
});

const STRUCTURE = Object.freeze({ cle_message: 'refus.base.structure', parametres: {}, regle: null });
const TEXTE_DE_LA_CONSOLE = 'PILIQI (démonstration) : refus.base.structure';

/**
 * Une page ouverte sur une session, avec les gestes d'essai donnés (déclarés avant que le catalogue se scelle ; une
 * fonction reçoit les noms globaux de la page et rend les gestes), le compteur remis à zéro.
 */
async function pageDEssai(session, gestes = {}) {
  const plateau = await ouvrirUnePage({
    session,
    avantLeScellement: (page) => {
      const definitions = typeof gestes === 'function' ? gestes(page) : gestes;
      Object.entries(definitions).forEach(([nom, definition]) => page.GESTES.declarer(nom, definition));
    },
  });
  plateau.page.serveur.remettreLeCompteur();
  return plateau;
}

/** Le refus d'une réponse, en vérifiant qu'elle n'a que lui. */
function refusDe(reponse) {
  assert.deepEqual(Object.keys(reponse).sort(), ['ok', 'refus']);
  assert.equal(reponse.ok, false);
  assert.deepEqual(Object.keys(reponse.refus).sort(), ['cle_message', 'parametres', 'regle']);
  return reponse.refus;
}

/** Ce que la console de la page a reçu, en objets simples. */
function consignesDe(plateau) {
  return plateau.consignes.map((elements) => simple(elements));
}

/* ---------- Le compteur et l'origine ---------- */

test('le compteur inscrit chaque appel, avec son origine, même refusé ; il se remet à zéro', async () => {
  const plateau = await pageDEssai('P@societe');
  assert.equal((await plateau.appeler('espace.ouvrir', { espace: 'societe' })).ok, true);
  assert.equal((await plateau.appeler('espace.ouvrir', { espace: 'societe' }, { origine: 'systeme' })).ok, true);
  assert.equal((await plateau.appeler('espace.ouvrir', { espace: 'societe' }, { origine: 'onglet' })).ok, true);
  assert.deepEqual(refusDe(await plateau.appeler('geste.inconnu', {})), STRUCTURE);
  assert.deepEqual(refusDe(await plateau.appeler('espace.ouvrir', { espace: 'societe' }, { origine: 'clavier' })), STRUCTURE);
  assert.deepEqual(plateau.appels(), [
    { geste: 'espace.ouvrir', origine: 'geste' },
    { geste: 'espace.ouvrir', origine: 'systeme' },
    { geste: 'espace.ouvrir', origine: 'onglet' },
    { geste: 'geste.inconnu', origine: 'geste' },
    { geste: 'espace.ouvrir', origine: 'clavier' },
  ]);
  assert.equal(await plateau.page.__base.serveur.rattraper(), null, 'en mémoire seule, rien à rattraper');
  assert.deepEqual(plateau.appels().at(-1), { geste: 'onglet.rattraper', origine: 'onglet' });
  const consignes = consignesDe(plateau);
  assert.deepEqual(consignes.map(([texte]) => texte), [TEXTE_DE_LA_CONSOLE, TEXTE_DE_LA_CONSOLE]);
  assert.match(consignes[0][1].message, /geste absent du catalogue : geste\.inconnu/u);
  assert.match(consignes[1][1].message, /origine inconnue : clavier/u);
  plateau.page.serveur.remettreLeCompteur();
  assert.deepEqual(plateau.appels(), []);
});

test('le compteur se lit en copie gelée, que rien ne change ; aucun compteur global (troisième contrôle)', async () => {
  const plateau = await pageDEssai('P@societe');
  await plateau.appeler('espace.ouvrir', { espace: 'societe' });
  const vue = plateau.page.serveur.appels();
  assert.equal(Object.isFrozen(vue), true);
  assert.equal(vue.every((appel) => Object.isFrozen(appel)), true);
  assert.throws(() => vue.push({ geste: 'faux', origine: 'geste' }), { name: 'TypeError' });
  assert.throws(() => { vue.length = 0; }, { name: 'TypeError' });
  assert.notEqual(plateau.page.serveur.appels(), vue, 'chaque lecture est une nouvelle copie');
  assert.deepEqual(plateau.appels(), [{ geste: 'espace.ouvrir', origine: 'geste' }]);
  assert.equal(Object.isFrozen(plateau.page.serveur), true);
  assert.equal('__appelsServeur' in plateau.page.globalThis, false, 'le compteur n\'est plus un nom global');
});

test('le compteur est celui de la page : un autre onglet a le sien', async () => {
  const premier = await pageDEssai('P@societe');
  const second = await pageDEssai('V@A1');
  await premier.appeler('espace.ouvrir', { espace: 'societe' });
  assert.equal(premier.appels().length, 1);
  assert.deepEqual(second.appels(), []);
});

/* ---------- Le geste, ses données, son jeton ---------- */

test('un geste absent du catalogue, des données qui ne sont pas un objet : refus.base.structure, rien d\'écrit', async () => {
  const plateau = await pageDEssai('P@societe');
  const photo = plateau.photo();
  assert.deepEqual(refusDe(await plateau.appeler('compte.inventer', {})), STRUCTURE);
  assert.deepEqual(refusDe(await plateau.appeler('', {})), STRUCTURE);
  for (const donnees of [null, [], 'texte', 42, true, new Map(), new Date('2027-12-03T08:12:00.000Z')]) {
    assert.deepEqual(refusDe(await plateau.appeler('compte.suspendre', donnees)), STRUCTURE, String(donnees));
  }
  assert.equal(plateau.photo(), photo);
  assert.equal(plateau.consignes.length, 9);
  consignesDe(plateau).slice(2).forEach(([, detail]) => assert.match(detail.message, /compte\.suspendre : les données sont un objet/u));
});

test('des données sans prototype, ou d\'une autre page, sont un objet', async () => {
  const plateau = await pageDEssai('P@societe', {
    'essai.lire_les_donnees': { espace: 'societe', action: (tx, donnees, session) => ({ type: 'societes', id: session.societe_id, vu: donnees.ville }) },
  });
  const sansPrototype = Object.create(null);
  sansPrototype.ville = 'Lyon';
  assert.equal((await plateau.appeler('essai.lire_les_donnees', sansPrototype)).resultat.vu, 'Lyon');
  const dUnAutreContexte = plateau.page.globalThis.JSON.parse('{"ville":"Nice"}');
  assert.equal((await plateau.appeler('essai.lire_les_donnees', dUnAutreContexte)).resultat.vu, 'Nice');
});

test('le catalogue se scelle une fois la page chargée : un geste déclaré ensuite lève, et ni le catalogue ni une définition ne se changent', async () => {
  const plateau = await ouvrirUnePage({ session: 'V@A1' });
  const { GESTES } = plateau.page;
  const leve = (erreur) => erreur.name === 'TypeError';
  assert.equal(GESTES.estScelle(), true);
  const noms = GESTES.noms();
  assert.throws(() => GESTES.declarer('essai.apres_le_chargement', { espace: 'public', action: () => ({}) }), (erreur) => erreur.detail.motif === 'gestes_scelles');
  assert.equal(GESTES.definition('essai.apres_le_chargement'), null);
  assert.deepEqual(GESTES.noms(), noms);
  const creer = GESTES.definition('compte.creer');
  const { cible } = creer;
  assert.equal(Object.isFrozen(GESTES), true);
  assert.equal(Object.isFrozen(creer), true);
  assert.throws(() => { GESTES.definition = () => null; }, leve);
  assert.throws(() => { GESTES.declarer = () => null; }, leve);
  assert.throws(() => { creer.cible = () => null; }, leve);
  assert.throws(() => { creer.autorisation = null; }, leve);
  assert.equal(GESTES.definition('compte.creer'), creer);
  assert.equal(GESTES.definition('compte.creer').cible, cible);
  const refus = await plateau.appeler('compte.creer', { role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(230) });
  assert.equal(refus.ok, false, 'le vendeur ne crée toujours pas de compte');
});

test('l\'origine se contrôle avant le geste, le geste avant les données, les données avant le jeton', async () => {
  const plateau = await pageDEssai('public');
  await plateau.appeler('geste.inconnu', null, { origine: 'clavier' });
  await plateau.appeler('geste.inconnu', null);
  await plateau.appeler('compte.creer', null);
  await plateau.appeler('compte.creer', {});
  assert.deepEqual(consignesDe(plateau).map(([, detail]) => detail.message), [
    'origine inconnue : clavier',
    'geste absent du catalogue : geste.inconnu',
    'compte.creer : les données sont un objet',
    'compte.creer : jeton absent ou mal formé',
  ]);
});

test('le jeton se contrôle avant la session : sans jeton, même un visiteur reçoit refus.base.structure', async () => {
  const plateau = await pageDEssai('public');
  assert.deepEqual(refusDe(await plateau.appeler('compte.creer', {}, { jeton: 'pas-un-uuid' })), STRUCTURE);
  assert.equal(refusDe(await plateau.appeler('compte.creer', {}, { jeton: uuidFictif(9) })).cle_message, 'page.introuvable');
});

/* ---------- L'espace et l'autorisation ---------- */

test('l\'espace : sans session, introuvable ; un autre espace, page pas ouverte ; l\'action ne tourne pas', async () => {
  const appels = [];
  const definition = { espace: 'etablissement', action: (tx, donnees, session) => {
    appels.push(session.user_id);
    return { type: 'etablissements', id: session.etablissement_id };
  } };
  const visiteur = await pageDEssai('public', { 'essai.dans_le_panneau': definition });
  assert.equal(refusDe(await visiteur.appeler('essai.dans_le_panneau')).cle_message, 'page.introuvable');
  const proprietaire = await pageDEssai('P@societe', { 'essai.dans_le_panneau': definition });
  const refus = refusDe(await proprietaire.appeler('essai.dans_le_panneau'));
  assert.deepEqual(refus, { cle_message: 'page.pas_ouverte', parametres: {}, regle: null });
  assert.equal(proprietaire.texte(refus), 'Cette page n’est pas ouverte à votre compte.');
  assert.deepEqual(appels, []);
  const vendeur = await pageDEssai('V@A1', { 'essai.dans_le_panneau': definition });
  assert.equal((await vendeur.appeler('essai.dans_le_panneau')).ok, true);
  assert.deepEqual(appels, [vendeur.ids.vendA1]);
});

test('une autorisation par clé : la case du compte dans l\'établissement, avec son libellé dans le refus', async () => {
  const definition = { espace: 'etablissement', autorisation: 'produit.view', action: (tx, donnees, session) => ({ type: 'etablissements', id: session.etablissement_id }) };
  const vendeur = await pageDEssai('V@A1', { 'essai.voir_les_produits': definition });
  assert.equal((await vendeur.appeler('essai.voir_les_produits')).ok, true);
  const observateur = await pageDEssai('O@A1', { 'essai.voir_les_produits': definition });
  const refus = refusDe(await observateur.appeler('essai.voir_les_produits'));
  assert.deepEqual(refus, { cle_message: 'refus.autorisation', parametres: { autorisation: 'Produits : voir' }, regle: null });
  assert.equal(observateur.texte(refus), 'Votre compte n’a pas l’autorisation « Produits : voir ».');
  const proprietaire = await pageDEssai('P@A1', { 'essai.voir_les_produits': definition });
  assert.equal((await proprietaire.appeler('essai.voir_les_produits')).ok, true);
});

test('une autorisation par fonction : elle reçoit la session, les données et la transaction ; null laisse passer', async () => {
  const recus = [];
  const plateau = await pageDEssai('V@A1', {
    'essai.autorisation_calculee': {
      espace: 'etablissement',
      autorisation: (session, donnees, tx) => {
        recus.push([session.user_id, session.etablissement_id, donnees.cle, tx.un('etablissements', session.etablissement_id).code]);
        return donnees.cle;
      },
      action: (tx, donnees, session) => ({ type: 'etablissements', id: session.etablissement_id }),
    },
  });
  assert.equal((await plateau.appeler('essai.autorisation_calculee', { cle: null })).ok, true);
  assert.deepEqual(refusDe(await plateau.appeler('essai.autorisation_calculee', { cle: 'client.create' })), {
    cle_message: 'refus.autorisation', parametres: { autorisation: 'Clients : créer' }, regle: null,
  });
  assert.deepEqual(refusDe(await plateau.appeler('essai.autorisation_calculee', { cle: 'page.pas_ouverte' })), { cle_message: 'page.pas_ouverte', parametres: {}, regle: null });
  assert.deepEqual(refusDe(await plateau.appeler('essai.autorisation_calculee', { cle: 'autorisation.inventee' })), STRUCTURE);
  assert.deepEqual(recus, [[plateau.ids.vendA1, plateau.ids.A1, null, 'A1'], [plateau.ids.vendA1, plateau.ids.A1, 'client.create', 'A1'],
    [plateau.ids.vendA1, plateau.ids.A1, 'page.pas_ouverte', 'A1'], [plateau.ids.vendA1, plateau.ids.A1, 'autorisation.inventee', 'A1']]);
  assert.match(consignesDe(plateau)[0][1].message, /autorisation inconnue : autorisation\.inventee/u);
});

/* ---------- La traduction des refus ---------- */

test('chaque refus d\'une action passe par le catalogue ; une clé absente rend refus.base.structure', async () => {
  const lancer = (erreur) => ({ espace: 'societe', action: () => {
    throw erreur();
  } });
  const plateau = await pageDEssai('P@societe', ({ RefusMetier, RefusAutorisation, Introuvable, ErreurTechnique }) => ({
    'essai.refus_connu': lancer(() => new RefusMetier({ cle_message: 'refus.comptes.ni_soi_ni_le_proprietaire' })),
    'essai.refus_avec_parametre': lancer(() => new RefusMetier({ cle_message: 'refus.etablissements.ne_se_rouvre_pas', parametres: { date: '2027-12-03' } })),
    'essai.refus_inconnu': lancer(() => new RefusMetier({ cle_message: 'refus.comptes.motif_invente' })),
    'essai.introuvable': lancer(() => new Introuvable()),
    'essai.pas_ouverte': lancer(() => new RefusAutorisation({ autorisation: 'page.pas_ouverte' })),
    'essai.page_inventee': lancer(() => new RefusAutorisation({ autorisation: 'page.inventee' })),
    'essai.case_de_societe': lancer(() => new RefusAutorisation({ autorisation: 'societe.responsables.nommer' })),
    'essai.technique': lancer(() => new ErreurTechnique('panne du moteur', { motif: 'essai' })),
    'essai.erreur_de_node': lancer(() => new TypeError('lecture de undefined')),
    'essai.valeur_lancee': lancer(() => 'une simple chaîne'),
  }));
  assert.deepEqual(refusDe(await plateau.appeler('essai.refus_connu')), { cle_message: 'refus.comptes.ni_soi_ni_le_proprietaire', parametres: {}, regle: null });
  const avecDate = refusDe(await plateau.appeler('essai.refus_avec_parametre'));
  assert.deepEqual(avecDate, { cle_message: 'refus.etablissements.ne_se_rouvre_pas', parametres: { date: '2027-12-03' }, regle: null });
  assert.ok(!plateau.texte(avecDate).includes('{date}'));
  assert.deepEqual(refusDe(await plateau.appeler('essai.refus_inconnu')), STRUCTURE);
  assert.deepEqual(refusDe(await plateau.appeler('essai.introuvable')), { cle_message: 'page.introuvable', parametres: {}, regle: null });
  assert.deepEqual(refusDe(await plateau.appeler('essai.pas_ouverte')), { cle_message: 'page.pas_ouverte', parametres: {}, regle: null });
  assert.deepEqual(refusDe(await plateau.appeler('essai.page_inventee')), STRUCTURE, 'une page absente du catalogue n\'arrive jamais à l\'écran');
  const deSociete = refusDe(await plateau.appeler('essai.case_de_societe'));
  assert.equal(deSociete.cle_message, 'refus.autorisation');
  assert.equal(typeof deSociete.parametres.autorisation, 'string');
  assert.ok(deSociete.parametres.autorisation.length > 0);
  assert.deepEqual(refusDe(await plateau.appeler('essai.technique')), STRUCTURE);
  assert.deepEqual(refusDe(await plateau.appeler('essai.erreur_de_node')), STRUCTURE);
  assert.deepEqual(refusDe(await plateau.appeler('essai.valeur_lancee')), STRUCTURE);
  const details = consignesDe(plateau).map(([texte, detail]) => [texte, detail]);
  assert.deepEqual(details.map(([texte]) => texte), Array(5).fill(TEXTE_DE_LA_CONSOLE));
  assert.deepEqual(details[0][1], { cle_message: 'refus.comptes.motif_invente' });
  assert.deepEqual(details[1][1], { autorisation: 'page.inventee' });
  assert.deepEqual(details[2][1], { message: 'panne du moteur', detail: { motif: 'essai' } });
  assert.deepEqual(details[3][1], { message: 'lecture de undefined' });
  assert.deepEqual(details[4][1], {}, 'une valeur lancée qui n\'est pas une erreur n\'a ni message ni détail');
});

test('une règle de la base absente du catalogue (le SIREN d\'une autre société) : refus.base.structure, détail à la console seulement', async () => {
  const plateau = await pageDEssai('P@societe', {
    'essai.siren_d_une_autre_societe': {
      espace: 'societe',
      action: (tx, donnees, session) => {
        const ailleurs = tx.un('societes', donnees.societe_id);
        tx.modifier('etablissements', donnees.etablissement_id, { nom: 'Lyon' });
        tx.modifier('societes', session.societe_id, { siren: ailleurs.siren });
        return { type: 'societes', id: session.societe_id };
      },
    },
  });
  const photo = plateau.photo();
  const compteurs = simple(plateau.moteur().compteurs());
  const reponse = await plateau.appeler('essai.siren_d_une_autre_societe', { societe_id: plateau.ids.B, etablissement_id: plateau.ids.A1 });
  assert.deepEqual(refusDe(reponse), STRUCTURE);
  const texte = plateau.texte(reponse.refus);
  const siren = plateau.moteur().un('societes', plateau.ids.B).siren;
  assert.ok(!texte.includes(siren) && !texte.includes('Société') && !JSON.stringify(reponse).includes(siren), 'rien de l\'autre société à l\'écran');
  assert.equal(plateau.photo(), photo, 'le nom changé avant le refus est annulé');
  assert.deepEqual(simple(plateau.moteur().compteurs()), compteurs);
  const [[texteDeLaConsole, detail]] = consignesDe(plateau);
  assert.equal(texteDeLaConsole, TEXTE_DE_LA_CONSOLE);
  assert.equal(detail.table, 'societes');
  assert.equal(typeof detail.regle, 'string');
  assert.ok(detail.regle.startsWith('societes_'), detail.regle);
});

test('une règle de la base du catalogue : sa clé, sa règle et ses paramètres', async () => {
  const plateau = await pageDEssai('P@societe', {
    'essai.code_deja_pris': {
      espace: 'societe',
      action: (tx, donnees) => {
        tx.modifier('etablissements', donnees.etablissement_id, { code: tx.un('etablissements', donnees.autre_id).code });
        return { type: 'etablissements', id: donnees.etablissement_id };
      },
    },
  });
  const photo = plateau.photo();
  const refus = refusDe(await plateau.appeler('essai.code_deja_pris', { etablissement_id: plateau.ids.A2, autre_id: plateau.ids.A1 }));
  assert.equal(refus.cle_message, 'refus.etablissements.etablissements_societe_id_code_unique');
  assert.equal(refus.regle, 'etablissements_societe_id_code_unique');
  assert.equal(typeof plateau.texte(refus), 'string');
  assert.equal(plateau.photo(), photo);
  assert.deepEqual(plateau.consignes, []);
});

/* ---------- Tout ou rien ---------- */

test('une erreur après des écritures annule toute la transaction ; le compteur d\'identité avance, comme en PostgreSQL', async () => {
  const plateau = await pageDEssai('P@societe', {
    'essai.ecrire_puis_tomber': {
      espace: 'societe',
      jeton: 'societe',
      ...AVEC_JETON,
      action: (tx, donnees, session) => {
        tx.modifier('etablissements', donnees.etablissement_id, { nom: 'Lyon' });
        tx.modifier('users', donnees.user_id, { statut: 'suspendu', numero_des_sessions: tx.un('users', donnees.user_id).numero_des_sessions + 1 });
        tx.inserer('identifiants', { identifiant: '10000099', societe_id: session.societe_id, user_id: donnees.user_id, etablissement_id: null, created_at: tx.maintenant() });
        throw new Error('panne après trois écritures');
      },
    },
  });
  const photo = plateau.photo();
  const compteurs = simple(plateau.moteur().compteurs());
  const reponse = await plateau.appeler('essai.ecrire_puis_tomber', { etablissement_id: plateau.ids.A1, user_id: plateau.ids.adminTousA }, { jeton: uuidFictif(20) });
  assert.deepEqual(refusDe(reponse), STRUCTURE);
  assert.equal(plateau.photo(), photo);
  assert.deepEqual(simple(plateau.moteur().compteurs()), { ...compteurs, identifiants: compteurs.identifiants + 1 }, 'une séquence de PostgreSQL ne recule pas à l\'annulation');
  assert.equal(plateau.moteur().lire('identifiants', (ligne) => ligne.identifiant === '10000099').length, 0);
  assert.equal(plateau.moteur().lire('actions_traitees_de_la_societe', (ligne) => ligne.jeton === uuidFictif(20)).length, 0, 'le jeton d\'une demande refusée ne s\'inscrit pas');
});

test('une action qui ne rend pas un objet : refus.base.structure, ses écritures annulées', async () => {
  const valeurs = [null, undefined, [], 3, 'texte', true];
  const plateau = await pageDEssai('P@societe', {
    'essai.mauvais_resultat': {
      espace: 'societe',
      action: (tx, donnees) => {
        tx.modifier('etablissements', donnees.etablissement_id, { nom: 'Lyon' });
        return valeurs[donnees.rang];
      },
    },
  });
  const photo = plateau.photo();
  for (let rang = 0; rang < valeurs.length; rang += 1) {
    assert.deepEqual(refusDe(await plateau.appeler('essai.mauvais_resultat', { etablissement_id: plateau.ids.A1, rang })), STRUCTURE, String(valeurs[rang]));
  }
  assert.equal(plateau.photo(), photo);
  consignesDe(plateau).forEach(([, detail]) => assert.match(detail.message, /essai\.mauvais_resultat : l'action rend un objet/u));
});

/* ---------- avant, la file, la revalidation ---------- */

test('avant : son résultat va à l\'action dans outils.service, jamais dans les données ; l\'empreinte du jeton reste celle de la demande', async () => {
  const vus = [];
  const plateau = await pageDEssai('P@societe', {
    'essai.avec_un_service': {
      espace: 'societe',
      jeton: 'societe',
      ...AVEC_JETON,
      reponse: { societe: { reference: 'societes' } },
      avant: async (donnees, session, enLectureSeule) => {
        vus.push(['avant', donnees.ville, session.user_id, typeof enLectureSeule]);
        return { ville: donnees.ville.toUpperCase(), reference: `R-${donnees.ville}` };
      },
      action: (tx, donnees, session, outils) => {
        vus.push(['action', { ...donnees }, { ...outils.service }]);
        tx.modifier('etablissements', donnees.etablissement_id, { nom: outils.service.ville });
        return { type: 'etablissements', id: donnees.etablissement_id, societe: tx.un('societes', session.societe_id).uuid };
      },
    },
    'essai.service_sans_reponse': {
      espace: 'societe',
      avant: async () => null,
      action: (tx, donnees, session, outils) => ({ type: 'etablissements', id: donnees.etablissement_id, cles: Object.keys(donnees).sort(), service: outils.service }),
    },
    'essai.sans_avant': {
      espace: 'societe',
      action: (tx, donnees, session, outils) => ({ type: 'etablissements', id: donnees.etablissement_id, service: outils.service }),
    },
  });
  const donnees = { etablissement_id: plateau.ids.A1, ville: 'Lyon' };
  const reponse = await plateau.appeler('essai.avec_un_service', donnees, { jeton: uuidFictif(21) });
  assert.equal(reponse.ok, true);
  assert.equal(reponse.rejoue, false);
  assert.deepEqual(simple(vus), [['avant', 'Lyon', plateau.ids.pA, 'function'], ['action', donnees, { ville: 'LYON', reference: 'R-Lyon' }]]);
  assert.equal(plateau.moteur().un('etablissements', plateau.ids.A1).nom, 'LYON');
  const [trace] = simple(plateau.moteur().lire('actions_traitees_de_la_societe', (ligne) => ligne.jeton === uuidFictif(21)));
  const attendue = crypto.createHash('sha256').update(plateau.page.Empreinte.json({ geste: 'essai.avec_un_service', donnees })).digest('hex');
  assert.equal(trace.empreinte_demande, attendue);
  assert.deepEqual([trace.action, trace.user_id, trace.resultat_type, trace.resultat_id], ['essai.avec_un_service', plateau.ids.pA, 'etablissement', plateau.ids.A1]);
  assert.deepEqual(reponse.resultat, { type: 'etablissement', uuid: plateau.uuids.A1, societe: plateau.uuids.A });
  const rejeu = await plateau.appeler('essai.avec_un_service', donnees, { jeton: uuidFictif(21) });
  assert.equal(rejeu.rejoue, true);
  assert.deepEqual(rejeu.resultat, { type: 'etablissement', uuid: plateau.uuids.A1 });
  assert.equal(vus.length, 3, 'avant tourne au rejeu (le service est appelé avant la transaction), l\'action non');
  const sansReponse = await plateau.appeler('essai.service_sans_reponse', { etablissement_id: plateau.ids.A1 });
  assert.deepEqual([sansReponse.resultat.cles, sansReponse.resultat.service], [['etablissement_id'], null]);
  assert.equal((await plateau.appeler('essai.sans_avant', { etablissement_id: plateau.ids.A1 })).resultat.service, null);
});

test('avant refuse : rien d\'écrit, le jeton reste libre ; une panne du service rend refus.base.structure', async () => {
  let reponseDuService = 'refus';
  const plateau = await pageDEssai('P@societe', ({ RefusMetier }) => ({ 'essai.service_qui_refuse': {
    espace: 'societe',
    jeton: 'societe',
    ...AVEC_JETON,
    avant: async () => {
      if (reponseDuService === 'refus') {
        throw new RefusMetier({ cle_message: 'refus.comptes.ni_soi_ni_le_proprietaire' });
      }
      if (reponseDuService === 'panne') {
        throw new Error('service injoignable');
      }
      return { ville: 'Lyon' };
    },
    action: (tx, donnees, session, outils) => {
      tx.modifier('etablissements', donnees.etablissement_id, { nom: outils.service.ville });
      return { type: 'etablissements', id: donnees.etablissement_id };
    },
  } }));
  const photo = plateau.photo();
  const donnees = { etablissement_id: plateau.ids.A1 };
  assert.equal(refusDe(await plateau.appeler('essai.service_qui_refuse', donnees, { jeton: uuidFictif(22) })).cle_message, 'refus.comptes.ni_soi_ni_le_proprietaire');
  reponseDuService = 'panne';
  assert.deepEqual(refusDe(await plateau.appeler('essai.service_qui_refuse', donnees, { jeton: uuidFictif(22) })), STRUCTURE);
  assert.equal(plateau.photo(), photo);
  reponseDuService = 'reponse';
  const reponse = await plateau.appeler('essai.service_qui_refuse', donnees, { jeton: uuidFictif(22) });
  assert.equal(reponse.ok, true);
  assert.equal(reponse.rejoue, false);
  assert.equal(plateau.moteur().un('etablissements', plateau.ids.A1).nom, 'Lyon');
});

test('avant : enLectureSeule fait les contrôles d\'avant le service dans une transaction en lecture seule, jetée ; un refus y rend son message, une écriture ou un résultat qui n\'est pas des données rend refus.base.structure, et le service n\'est pas appelé', async () => {
  let controle = null;
  const appels = [];
  const plateau = await pageDEssai('P@societe', {
    'essai.controle_avant': {
      espace: 'societe',
      avant: async (donnees, session, enLectureSeule) => {
        const resultat = enLectureSeule(controle);
        appels.push(resultat);
        return null;
      },
      action: (tx, donnees, session) => ({ type: 'societes', id: session.societe_id }),
    },
  });
  const photo = plateau.photo();
  const compteurs = simple(plateau.moteur().compteurs());
  controle = (tx, outils) => ({ siren: tx.un('societes', outils.moi.societe_id).siren, nom: outils.moi.name, a1: outils.lire.parUuid('etablissements', plateau.uuids.A1).code });
  assert.equal((await plateau.appeler('essai.controle_avant', {})).ok, true);
  assert.deepEqual(simple(appels), [{ siren: '100000001', nom: plateau.moteur().un('users', plateau.ids.pA).name, a1: 'A1' }]);
  controle = (tx, outils) => ({ b1: outils.lire.parUuid('etablissements', plateau.uuids.B1) });
  assert.equal((await plateau.appeler('essai.controle_avant', {})).ok, true);
  assert.deepEqual(simple(appels[1]), { b1: null }, 'les lectures des contrôles sont celles de la portée de la session');
  controle = () => {
    throw new plateau.page.RefusMetier({ cle_message: 'refus.comptes.ni_soi_ni_le_proprietaire' });
  };
  assert.equal(refusDe(await plateau.appeler('essai.controle_avant', {})).cle_message, 'refus.comptes.ni_soi_ni_le_proprietaire');
  const ecritures = [
    (tx) => tx.modifier('etablissements', plateau.ids.A1, { nom: 'Écrit avant le service' }),
    (tx, outils) => tx.inserer('identifiants', { identifiant: '10000098', societe_id: outils.moi.societe_id, user_id: outils.moi.id, etablissement_id: null, created_at: tx.maintenant() }),
    (tx) => tx.uuid(),
  ];
  for (const ecriture of ecritures) {
    controle = ecriture;
    assert.deepEqual(refusDe(await plateau.appeler('essai.controle_avant', {})), STRUCTURE);
    assert.equal(consignesDe(plateau).at(-1)[1].detail.motif, 'lecture_seule');
  }
  controle = () => () => null;
  assert.deepEqual(refusDe(await plateau.appeler('essai.controle_avant', {})), STRUCTURE);
  assert.match(consignesDe(plateau).at(-1)[1].message, /essai\.controle_avant : les contrôles d'avant le service ne rendent que des données/u);
  controle = 'pas une fonction';
  assert.deepEqual(refusDe(await plateau.appeler('essai.controle_avant', {})), STRUCTURE);
  assert.match(consignesDe(plateau).at(-1)[1].message, /essai\.controle_avant : enLectureSeule\(controle\) reçoit une fonction/u);
  assert.equal(appels.length, 2, 'un contrôle refusé n\'appelle pas le service');
  assert.equal(plateau.photo(), photo, 'rien n\'est écrit');
  assert.deepEqual(simple(plateau.moteur().compteurs()), compteurs, 'aucun compteur n\'avance : la transaction des contrôles est jetée, ses écritures levées avant d\'agir');
  controle = (tx) => ({ nom: tx.un('etablissements', plateau.ids.A1).nom });
  assert.equal((await plateau.appeler('essai.controle_avant', {})).ok, true, 'une transaction des contrôles jetée laisse ouvrir les suivantes');
});

test('la file : un appel ne commence qu\'après la fin du précédent, même quand avant attend', async () => {
  const ordre = [];
  let liberer = null;
  const attente = new Promise((resoudre) => {
    liberer = resoudre;
  });
  const plateau = await pageDEssai('P@societe', {
    'essai.lent': {
      espace: 'societe',
      avant: async () => {
        ordre.push('lent:avant');
        await attente;
        ordre.push('lent:libere');
        return null;
      },
      action: (tx, donnees, session) => {
        ordre.push('lent:action');
        return { type: 'societes', id: session.societe_id };
      },
    },
    'essai.rapide': {
      espace: 'societe',
      avant: async () => {
        ordre.push('rapide:avant');
        return null;
      },
      action: (tx, donnees, session) => {
        ordre.push('rapide:action');
        return { type: 'societes', id: session.societe_id };
      },
    },
    'essai.tombe': {
      espace: 'societe',
      action: () => {
        ordre.push('tombe:action');
        throw new Error('panne');
      },
    },
  });
  const lent = plateau.appeler('essai.lent');
  const tombe = plateau.appeler('essai.tombe');
  const rapide = plateau.appeler('essai.rapide');
  for (let tour = 0; tour < 20; tour += 1) {
    await new Promise((resoudre) => {
      setImmediate(resoudre);
    });
  }
  assert.deepEqual(ordre, ['lent:avant'], 'les suivants attendent');
  assert.equal(plateau.appels().length, 1, 'un appel ne s\'inscrit au compteur qu\'à son tour');
  liberer();
  const reponses = await Promise.all([lent, tombe, rapide]);
  assert.deepEqual(reponses.map((reponse) => reponse.ok), [true, false, true]);
  assert.deepEqual(ordre, ['lent:avant', 'lent:libere', 'lent:action', 'tombe:action', 'rapide:avant', 'rapide:action']);
  assert.deepEqual(plateau.appels().map((appel) => appel.geste), ['essai.lent', 'essai.tombe', 'essai.rapide']);
});

test('la session se relit dans la transaction : un compte suspendu entre le contrôle et l\'écriture est introuvable', async () => {
  let action = 0;
  const plateau = await pageDEssai('V@A1', {
    'essai.suspendu_entre_temps': {
      espace: 'etablissement',
      jeton: 'etablissement',
      ...AVEC_JETON,
      avant: async (donnees, session) => {
        plateau.moteur().transaction((tx) => tx.modifier('users', session.user_id, { statut: 'suspendu', numero_des_sessions: tx.un('users', session.user_id).numero_des_sessions + 1 }));
        return null;
      },
      action: () => {
        action += 1;
        return { type: 'users', id: 1 };
      },
    },
  });
  const refus = refusDe(await plateau.appeler('essai.suspendu_entre_temps', {}, { jeton: uuidFictif(23) }));
  assert.equal(refus.cle_message, 'page.introuvable');
  assert.equal(action, 0);
  assert.equal(plateau.moteur().lire('actions_traitees', (ligne) => ligne.jeton === uuidFictif(23)).length, 0);
});

test('l\'autorisation se relit dans la transaction : une case décochée entre le contrôle et l\'écriture refuse', async () => {
  let action = 0;
  const plateau = await pageDEssai('V@A1', {
    'essai.case_decochee_entre_temps': {
      espace: 'etablissement',
      autorisation: 'produit.view',
      avant: async () => {
        const affectation = plateau.moteur().lire('affectations', (ligne) => ligne.user_id === plateau.ids.vendA1)[0];
        plateau.moteur().transaction((tx) => tx.supprimer('autorisations_affectations', { affectation_id: affectation.id, autorisation: 'produit.view' }));
        return null;
      },
      action: () => {
        action += 1;
        return { type: 'users', id: 1 };
      },
    },
  });
  assert.deepEqual(refusDe(await plateau.appeler('essai.case_decochee_entre_temps')), {
    cle_message: 'refus.autorisation', parametres: { autorisation: 'Produits : voir' }, regle: null,
  });
  assert.equal(action, 0);
});

/* ---------- Le résultat ---------- */

test('la réponse : ok, résultat sans session, rejoue, confirmation calculée sur le résultat publié', async () => {
  const recus = [];
  const plateau = await pageDEssai('P@societe', {
    'essai.avec_confirmation': {
      espace: 'societe',
      action: (tx, donnees, session) => ({ type: 'societes', id: session.societe_id, session: 'jamais publiée', nom: donnees.nom }),
      confirmation: (resultat, donnees) => {
        recus.push([Object.keys(resultat).sort(), donnees.nom]);
        return { cle_message: 'confirmation.deconnexion', parametres: {} };
      },
    },
    'essai.sans_confirmation': { espace: 'societe', action: (tx, donnees, session) => ({ type: 'etablissements', id: tx.lire('etablissements', (ligne) => ligne.societe_id === session.societe_id)[0].id }) },
  });
  const reponse = await plateau.appeler('essai.avec_confirmation', { nom: 'Ada' });
  assert.deepEqual(reponse, {
    ok: true, resultat: { type: 'societe', uuid: plateau.uuids.A, nom: 'Ada' }, rejoue: false, confirmation: { cle_message: 'confirmation.deconnexion', parametres: {} },
  });
  assert.deepEqual(recus, [[['nom', 'type', 'uuid'], 'Ada']]);
  assert.deepEqual(await plateau.appeler('essai.sans_confirmation'), { ok: true, resultat: { type: 'etablissement', uuid: plateau.uuids.A1 }, rejoue: false, confirmation: null });
  assert.equal(plateau.stockage.getItem('piliqi-session') !== null, true, 'un geste qui ne change pas la session ne la touche pas');
});

test('un résultat qui porterait un id, une clé « *_id » ou une colonne secrète : refus.base.structure, rien d\'écrit, détail à la console', async () => {
  const fuites = [
    { cle: 'id', valeur: (session) => ({ autre: { id: session.user_id } }) },
    { cle: 'user_id', valeur: (session) => ({ user_id: session.user_id }) },
    { cle: 'etablissement_id', valeur: () => ({ etablissements: [{ etablissement_id: 1 }] }) },
    { cle: 'password', valeur: () => ({ password: 'secret' }) },
    { cle: 'remember_token', valeur: () => ({ remember_token: null }) },
  ];
  const gestes = Object.fromEntries(fuites.map((fuite, rang) => [`essai.fuite_${'abcde'[rang]}`, {
    espace: 'societe',
    action: (tx, donnees, session) => {
      tx.modifier('societes', session.societe_id, { raison_sociale: `Écrite ${rang}` });
      return { type: 'societes', id: session.societe_id, ...fuite.valeur(session) };
    },
  }]));
  const plateau = await pageDEssai('P@societe', gestes);
  const photo = plateau.photo();
  for (let rang = 0; rang < fuites.length; rang += 1) {
    assert.deepEqual(refusDe(await plateau.appeler(`essai.fuite_${'abcde'[rang]}`)), STRUCTURE, fuites[rang].cle);
  }
  assert.equal(plateau.photo(), photo, 'le résultat se vérifie dans la transaction : rien ne s\'écrit');
  const messages = consignesDe(plateau).map(([, detail]) => detail.message);
  fuites.forEach((fuite, rang) => assert.match(messages[rang], new RegExp(`\\.${fuite.cle} ne sort jamais de la base`, 'u')));
});

test('un résultat qui désigne une ligne absente, ou d\'une table sans uuid : refus.base.structure, rien d\'écrit', async () => {
  const plateau = await pageDEssai('P@societe', {
    'essai.ligne_absente': { espace: 'societe', action: () => ({ type: 'societes', id: 999999 }) },
    'essai.table_sans_uuid': { espace: 'societe', action: (tx, donnees, session) => ({ type: 'identifiants', id: tx.lire('identifiants', (ligne) => ligne.user_id === session.user_id)[0].id }) },
  });
  assert.deepEqual(refusDe(await plateau.appeler('essai.ligne_absente')), STRUCTURE);
  assert.deepEqual(refusDe(await plateau.appeler('essai.table_sans_uuid')), STRUCTURE);
  consignesDe(plateau).forEach(([, detail]) => assert.match(detail.message, /n'a pas d'uuid/u));
});

/* ---------- Rien après la validation ne change un succès en refus (plan, 1.9, étapes 6 à 9) ---------- */

/** Un geste d'essai qui écrit le téléphone de l'établissement du panneau, avec la confirmation donnée. */
function gesteDuTelephone(confirmation) {
  return {
    espace: 'etablissement',
    action: (tx, donnees, session) => {
      tx.modifier('etablissements', session.etablissement_id, { telephone: '01 02 03 04 05' });
      return { type: 'etablissements', id: session.etablissement_id };
    },
    confirmation,
  };
}

test('une confirmation qui porterait un id, ou qui lève : refus.base.structure, et rien n\'est écrit (la réponse se vérifie avant la validation)', async () => {
  const plateau = await pageDEssai('P@A1', {
    'essai.confirmation_avec_un_id': gesteDuTelephone(() => ({ cle_message: 'confirmation.deconnexion', parametres: { etablissement_id: 1 } })),
    'essai.confirmation_qui_leve': gesteDuTelephone(() => {
      throw new Error('confirmation impossible');
    }),
  });
  const photo = plateau.photo();
  const telephone = plateau.moteur().un('etablissements', plateau.ids.A1).telephone;
  for (const geste of ['essai.confirmation_avec_un_id', 'essai.confirmation_qui_leve']) {
    const reponse = await plateau.appeler(geste);
    assert.deepEqual(refusDe(reponse), STRUCTURE, geste);
    assert.match(plateau.texte(reponse.refus), /Rien n’a été modifié/u);
    assert.equal(plateau.photo(), photo, geste);
    assert.equal(plateau.moteur().un('etablissements', plateau.ids.A1).telephone, telephone, geste);
  }
  const messages = consignesDe(plateau).map(([, detail]) => detail.message);
  assert.match(messages[0], /\.etablissement_id ne sort jamais de la base/u);
  assert.equal(messages[1], 'confirmation impossible');
});

test('une clé symbole ne sort jamais, même d\'un geste sans jeton : au premier niveau du résultat, plus bas, dans une liste, non énumérable, ou dans la confirmation ; refus.base.structure, rien d\'écrit (contrôle du correctif)', async () => {
  const SYMBOLE = Symbol('cache');
  const ecrireEtRendre = (champs) => (tx, donnees, session) => {
    tx.modifier('etablissements', session.etablissement_id, { telephone: '01 02 03 04 05' });
    return { type: 'etablissements', id: session.etablissement_id, ...champs() };
  };
  const cas = [
    ['essai.symbole_en_tete', () => ({ [SYMBOLE]: 'caché' }), 'essai.symbole_en_tete : le résultat porte une clé symbole, que la forme de la réponse ne lirait pas', 'gestes'],
    ['essai.symbole_plus_bas', () => ({ detail: { liste: [{ [SYMBOLE]: 'caché' }] } }), 'résultat de essai.symbole_plus_bas : la clé symbole .detail.liste[0][Symbol(cache)] ne sort jamais de la base (aucune vérification ne la verrait)', 'sortie'],
    ['essai.symbole_d_une_liste', () => ({ liste: Object.assign(['a'], { [SYMBOLE]: 'caché' }) }), 'résultat de essai.symbole_d_une_liste : la clé symbole .liste[Symbol(cache)] ne sort jamais de la base (aucune vérification ne la verrait)', 'sortie'],
    ['essai.symbole_non_enumerable', () => ({ detail: Object.defineProperty({}, SYMBOLE, { value: 'caché', enumerable: false }) }), 'résultat de essai.symbole_non_enumerable : la clé symbole .detail[Symbol(cache)] ne sort jamais de la base (aucune vérification ne la verrait)', 'sortie'],
  ];
  const plateau = await pageDEssai('P@A1', {
    ...Object.fromEntries(cas.map(([geste, champs]) => [geste, { espace: 'etablissement', action: ecrireEtRendre(champs) }])),
    'essai.symbole_de_la_confirmation': gesteDuTelephone(() => ({ cle_message: 'confirmation.deconnexion', parametres: { [SYMBOLE]: 'caché' } })),
  });
  const photo = plateau.photo();
  const telephone = plateau.moteur().un('etablissements', plateau.ids.A1).telephone;
  const attendus = [
    ...cas.map(([geste, , message, motif]) => [geste, message, motif]),
    ['essai.symbole_de_la_confirmation', 'réponse du serveur : la clé symbole .confirmation.parametres[Symbol(cache)] ne sort jamais de la base (aucune vérification ne la verrait)', 'sortie'],
  ];
  for (const [geste] of attendus) {
    const brute = await plateau.page.serveur(geste, {});
    assert.deepEqual(refusDe(simple(brute)), STRUCTURE, geste);
    assert.equal(brute.resultat, undefined, geste);
    assert.equal(plateau.photo(), photo, geste);
    assert.equal(plateau.moteur().un('etablissements', plateau.ids.A1).telephone, telephone, geste);
  }
  assert.deepEqual(consignesDe(plateau).map(([, detail]) => [detail.message, detail.detail.motif]), attendus.map(([, message, motif]) => [message, motif]));

  const sortie = plateau.page.__base.sortie;
  const leve = (valeur, message) => assert.throws(() => sortie.verifier(valeur, 'essai'), (erreur) => erreur.detail.motif === 'sortie' && erreur.message === message);
  leve({ [SYMBOLE]: 1 }, 'essai : la clé symbole [Symbol(cache)] ne sort jamais de la base (aucune vérification ne la verrait)');
  leve({ a: [{ b: Object.assign([], { [Symbol.for('autre')]: 1 }) }] }, 'essai : la clé symbole .a[0].b[Symbol(autre)] ne sort jamais de la base (aucune vérification ne la verrait)');
  const permise = { a: [{ b: 'texte' }], c: null, d: 1 };
  assert.equal(sortie.verifier(permise, 'essai'), permise, 'sans clé symbole, la valeur passe telle quelle');
});

/** Un stockage d'onglet dont l'écriture lève tant que `refuser` est vrai (stockage plein ou bloqué). */
function stockageQuiRefuse() {
  const stockage = stockageEnMemoire();
  const ecrire = stockage.setItem;
  stockage.refuser = true;
  stockage.setItem = (cle, valeur) => {
    if (stockage.refuser) {
      throw new Error('QuotaExceededError');
    }
    ecrire(cle, valeur);
  };
  return stockage;
}

test('la session s\'écrit avant la validation : un stockage qui refuse d\'écrire annule toute la connexion, et le refus dit vrai', async () => {
  const stockage = stockageQuiRefuse();
  const plateau = await ouvrirUnePage({ stockage });
  const photo = plateau.photo();
  const entrees = plateau.moteur().lire('journal_audit').length;
  const avant = simple(plateau.moteur().un('users', plateau.ids.vendA2));
  const reponse = await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA2 });
  assert.deepEqual(refusDe(reponse), STRUCTURE);
  assert.match(plateau.texte(reponse.refus), /Rien n’a été modifié/u);
  assert.equal(plateau.photo(), photo);
  assert.equal(plateau.moteur().lire('journal_audit').length, entrees);
  assert.deepEqual(simple(plateau.moteur().un('users', plateau.ids.vendA2)), avant);
  assert.equal(stockage.getItem('piliqi-session'), null);
  assert.equal(consignesDe(plateau)[0][1].message, 'QuotaExceededError');

  stockage.refuser = false;
  const connexion = await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA2 });
  assert.equal(connexion.ok, true);
  assert.equal(JSON.parse(stockage.getItem('piliqi-session')).user_id, plateau.ids.vendA2);
  assert.equal(plateau.moteur().lire('journal_audit').length > entrees, true);
});

test('une validation qui échoue après l\'écriture de la session remet la session d\'avant', async () => {
  const plateau = await pageDEssai('P@societe');
  const avant = plateau.stockage.getItem('piliqi-session');
  const serveurInterne = plateau.page.__base.serveur;
  const vues = [];
  serveurInterne.brancherPorte({
    mode: 'essai',
    ecrire(preparer) {
      const preparee = preparer(plateau.moteur());
      vues.push(JSON.parse(plateau.stockage.getItem('piliqi-session')).user_id);
      preparee.jeter();
      return Promise.reject(new Error('disque plein'));
    },
    rattraper: () => Promise.resolve(null),
  });
  const photo = plateau.photo();
  assert.deepEqual(refusDe(await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA2 })), STRUCTURE);
  assert.deepEqual(vues, [plateau.ids.vendA2], 'la session du geste est écrite avant la validation');
  assert.equal(plateau.stockage.getItem('piliqi-session'), avant, 'puis remise telle qu\'elle était');
  assert.equal(plateau.photo(), photo);

  const sansSession = await pageDEssai('public');
  sansSession.page.__base.serveur.brancherPorte({
    mode: 'essai',
    ecrire(preparer) {
      preparer(sansSession.moteur()).jeter();
      return Promise.reject(new Error('disque plein'));
    },
    rattraper: () => Promise.resolve(null),
  });
  assert.deepEqual(refusDe(await sansSession.appeler('connexion.demonstration', { compte: sansSession.uuids.vendA2 })), STRUCTURE);
  assert.equal(sansSession.stockage.getItem('piliqi-session'), null, 'un onglet sans session le reste');
});

test('sur IndexedDB plein, la connexion est refusée (refus.base.quota), rien n\'est écrit et la session d\'avant revient', async () => {
  const disque = fauxIndexedDB();
  const plateau = await ouvrirUnePage({ session: 'P@societe', indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange });
  const avant = plateau.stockage.getItem('piliqi-session');
  const photo = plateau.photo();
  disque.regler({ quota: 0 });
  const reponse = await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA2 });
  assert.deepEqual(reponse, { ok: false, refus: { cle_message: 'refus.base.quota', parametres: {}, regle: null } });
  assert.equal(plateau.stockage.getItem('piliqi-session'), avant);
  assert.equal(plateau.photo(), photo);
  assert.equal(plateau.page.Persistance.numero(), 0);
  disque.regler({ quota: null });
  assert.equal((await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA2 })).ok, true);
  assert.equal(JSON.parse(plateau.stockage.getItem('piliqi-session')).user_id, plateau.ids.vendA2);
});

test('une annonce aux autres onglets qui lève ne change pas la réponse : ok, écrit, la console le dit', async () => {
  const disque = fauxIndexedDB();
  const plateau = await ouvrirUnePage({ session: 'P@societe', indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange });
  const serveurInterne = plateau.page.__base.serveur;
  serveurInterne.brancherAnnonce(() => {
    throw new Error('canal fermé');
  });
  const reponse = await plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 });
  assert.equal(reponse.ok, true);
  assert.equal(plateau.moteur().un('users', plateau.ids.obsA1).statut, 'suspendu');
  assert.equal(plateau.page.Persistance.numero(), 1);
  assert.deepEqual(consignesDe(plateau), [['PILIQI (démonstration) : annonce impossible aux autres onglets', { message: 'canal fermé' }]]);
});

test('les outils de l\'action : lectures dans la portée, le compte connecté, l\'empreinte et le jeton', async () => {
  /* Le jeton, un uuid, se relève ici : un champ 'valeur' de la réponse ne porte jamais un uuid (contrôle du correctif). */
  let jetonRecu = null;
  const plateau = await pageDEssai('V@A1', {
    'essai.outils': {
      espace: 'etablissement',
      jeton: 'etablissement',
      ...AVEC_JETON,
      reponse: { etablissements: 'valeur', empreinte: 'valeur', cible: 'valeur' },
      action: (tx, donnees, session, outils) => {
        jetonRecu = outils.jeton;
        return {
          type: 'users',
          id: outils.moi.id,
          etablissements: outils.lire.ici('etablissements').map((ligne) => ligne.code),
          empreinte: outils.empreinte,
          cible: outils.cible,
        };
      },
    },
  });
  const reponse = await plateau.appeler('essai.outils', { a: 1 }, { jeton: uuidFictif(24) });
  assert.equal(reponse.resultat.uuid, plateau.uuids.vendA1);
  assert.equal(reponse.resultat.type, 'utilisateur');
  assert.deepEqual(reponse.resultat.etablissements, ['A1']);
  assert.equal(reponse.resultat.empreinte, plateau.page.Empreinte.sha256(plateau.page.Empreinte.json({ geste: 'essai.outils', donnees: { a: 1 } })));
  assert.equal(jetonRecu, uuidFictif(24));
  assert.equal(reponse.resultat.cible, null, 'outils.cible : ce que la cible du geste a rendu');
});

/* ---------- Les branchements ---------- */

test('les branchements : porte, annonce et console se contrôlent ; mode dit la porte', async () => {
  const plateau = await pageDEssai('P@societe', {
    'essai.ecrire': {
      espace: 'societe',
      action: (tx, donnees) => {
        tx.modifier('etablissements', donnees.etablissement_id, { nom: donnees.ville });
        return { type: 'etablissements', id: donnees.etablissement_id };
      },
    },
  });
  const serveurInterne = plateau.page.__base.serveur;
  assert.equal(serveurInterne.mode(), 'memoire');
  [null, {}, { ecrire: () => null }, { rattraper: () => null }, 'porte'].forEach((porte) => {
    assert.throws(() => serveurInterne.brancherPorte(porte), (erreur) => erreur.detail.motif === 'serveur');
  });
  ['annonce', 3, {}].forEach((annonce) => {
    assert.throws(() => serveurInterne.brancherAnnonce(annonce), (erreur) => erreur.detail.motif === 'serveur');
  });
  [null, 'console', {}].forEach((console) => {
    assert.throws(() => serveurInterne.brancherConsole(console), (erreur) => erreur.detail.motif === 'serveur');
  });
  const annonces = [];
  serveurInterne.brancherAnnonce((n) => annonces.push(n));
  assert.equal((await plateau.appeler('essai.ecrire', { etablissement_id: plateau.ids.A1, ville: 'Lyon' })).ok, true);
  assert.deepEqual(annonces, [], 'en mémoire seule, aucun numéro à annoncer');

  let prochain = 7;
  serveurInterne.brancherPorte({
    mode: 'essai',
    ecrire(preparer) {
      const preparee = preparer(plateau.moteur());
      preparee.valider();
      prochain += 1;
      return Promise.resolve({ resultat: preparee.resultat, changements: preparee.changements, n: prochain });
    },
    rattraper: () => Promise.resolve(41),
  });
  assert.equal(serveurInterne.mode(), 'essai');
  assert.equal((await plateau.appeler('essai.ecrire', { etablissement_id: plateau.ids.A1, ville: 'Nice' })).ok, true);
  assert.deepEqual(annonces, [8]);
  assert.equal(await serveurInterne.rattraper(), 41);

  serveurInterne.brancherPorte({
    mode: 'essai',
    ecrire(preparer) {
      const preparee = preparer(plateau.moteur());
      preparee.jeter();
      return Promise.reject(new Error('disque plein'));
    },
    rattraper: () => Promise.reject(new Error('disque illisible')),
  });
  const photo = plateau.photo();
  const consignes = [];
  serveurInterne.brancherConsole((texte, detail) => consignes.push([texte, simple(detail)]));
  assert.deepEqual(refusDe(await plateau.appeler('essai.ecrire', { etablissement_id: plateau.ids.A1, ville: 'Brest' })), STRUCTURE);
  assert.equal(plateau.photo(), photo);
  assert.deepEqual(annonces, [8]);
  await assert.rejects(serveurInterne.rattraper(), { message: 'disque illisible' }, 'un rattrapage qui échoue rejette : Onglets.rattraper garde l\'erreur');
  assert.deepEqual(consignes, [
    [TEXTE_DE_LA_CONSOLE, { message: 'disque plein' }],
  ]);
  assert.deepEqual(plateau.consignes, [], 'la console branchée remplace celle de la page');

  serveurInterne.porteEnMemoire();
  serveurInterne.brancherAnnonce(null);
  assert.equal(serveurInterne.mode(), 'memoire');
  assert.equal((await plateau.appeler('essai.ecrire', { etablissement_id: plateau.ids.A1, ville: 'Brest' })).ok, true);
  assert.equal(plateau.moteur().un('etablissements', plateau.ids.A1).nom, 'Brest');
});

test('sur IndexedDB, la porte est celle de la persistance et chaque écriture s\'annonce par son numéro', async () => {
  const disque = fauxIndexedDB();
  const plateau = await ouvrirUnePage({ session: 'P@societe', indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange });
  const serveurInterne = plateau.page.__base.serveur;
  assert.equal(serveurInterne.mode(), 'indexeddb');
  const annonces = [];
  serveurInterne.brancherAnnonce((n) => annonces.push(n));
  assert.equal((await plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 })).ok, true);
  assert.equal((await plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 })).ok, false);
  assert.equal((await plateau.appeler('compte.reactiver', { compte: plateau.uuids.obsA1 })).ok, true);
  assert.deepEqual(annonces, [1, 2], 'un geste refusé n\'écrit rien et ne s\'annonce pas');
  assert.equal(plateau.page.Persistance.numero(), 2);
});

/* ---------- Déterminisme ---------- */

/** La même suite de gestes, de plusieurs comptes, avec jetons, notifications, journal d'audit et mots de passe. */
async function jouerLaSuite(plateau) {
  const reponses = [];
  const jouer = async (session, geste, donnees, options = {}) => {
    plateau.connecter(session);
    reponses.push(await plateau.appeler(geste, donnees, options));
  };
  const { uuids } = plateau;
  await jouer('public', 'connexion.demonstration', { compte: uuids.vendA2 });
  await jouer('P@societe', 'compte.creer', { role: 'vendeur', etablissement: uuids.A1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(30) });
  await jouer('P@societe', 'administrateur.creer', { nom: 'Ada Admin', tous: true }, { jeton: uuidFictif(31) });
  await jouer('R@A1', 'compte.suspendre', { compte: uuids.obsA1 });
  await jouer('P@societe', 'compte.redonner_acces', { compte: uuids.vendA1, present: false });
  await jouer('AT@societe', 'compte.nommer_responsable', { compte: uuids.vendA1 });
  await jouer('P@societe', 'etablissement.modifier', { etablissement: uuids.A1, email: 'contact@exemple.fr' });
  await jouer('V@A1', 'compte.suspendre', { compte: uuids.obsA1 });
  return reponses;
}

test('deux pages qui jouent la même suite écrivent les mêmes lignes et rendent les mêmes réponses', async () => {
  const premiere = await ouvrirUnePage();
  const seconde = await ouvrirUnePage();
  const reponsesDeLaPremiere = await jouerLaSuite(premiere);
  const reponsesDeLaSeconde = await jouerLaSuite(seconde);
  assert.deepEqual(reponsesDeLaPremiere, reponsesDeLaSeconde);
  assert.ok(reponsesDeLaPremiere.filter((reponse) => reponse.ok).length >= 6, JSON.stringify(reponsesDeLaPremiere));
  assert.equal(premiere.photo(), seconde.photo());
  assert.deepEqual(simple(premiere.moteur().compteurs()), simple(seconde.moteur().compteurs()));
  assert.ok(premiere.moteur().lire('notifications').length > 0);
});

test('l\'heure de la page est celle de son horloge, jamais l\'heure réelle', async () => {
  const plateau = await ouvrirUnePage();
  plateau.horloge.instant = '2028-02-29T23:59:59.000Z';
  assert.equal((await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA1 })).ok, true);
  assert.equal(plateau.moteur().un('users', plateau.ids.vendA1).derniere_connexion_le, '2028-02-29T23:59:59.000Z');
  assert.equal(plateau.page.__base.session.courante().connecte_le, '2028-02-29T23:59:59.000Z');
  assert.notEqual(INSTANT_DU_MONDE, plateau.horloge.instant);
});

test('dans la page, Math.random, Date.now et new Date() lèvent ; new Date(instant) reste permis', async () => {
  const plateau = await ouvrirUnePage();
  const { globalThis: page } = plateau.page;
  assert.throws(() => page.Math.random(), /Math\.random/u);
  assert.throws(() => page.Date.now(), /Date\.now/u);
  assert.throws(() => new page.Date(), /new Date\(\)/u);
  assert.equal(new page.Date('2027-12-03T08:12:00.000Z').toISOString(), '2027-12-03T08:12:00.000Z');
  assert.equal(typeof page.crypto, 'undefined');
  assert.equal(typeof page.setTimeout, 'undefined');
});

test('aucun fichier de la base ne lit le hasard ni l\'heure réelle', () => {
  const interdits = [/Math\.random\s*\(/u, /Date\.now\s*\(/u, /new Date\(\s*\)/u, /performance\.now/u, /crypto\.getRandomValues/u, /crypto\.randomUUID/u];
  FICHIERS_DE_LA_PAGE.forEach((fichier) => {
    const texte = fs.readFileSync(path.join(DOSSIER_DE_LA_BASE, fichier), 'utf8');
    interdits.forEach((motif) => assert.ok(!motif.test(texte), `${fichier} : ${motif}`));
  });
});
