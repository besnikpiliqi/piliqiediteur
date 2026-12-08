/* Les lectures permises hors de la portée (plan, 1.7 ; isolation-et-lectures.md ; étape 1c) : chaque LP vérifie
   d'abord la session, ne lit que sa société et ne rend que les champs que sa règle nomme, construits champ par champ.

   LP-01 : la liste et le tableau de bord des établissements et des membres de l'espace d'administration, limités à
   la portée de la personne (propriétaire : tous ses établissements, les administrateurs avec leur portée et les
   comptes de membre, jamais lui-même ni l'expert-comptable ; administrateur : ses établissements et leurs comptes de
   membre).
   LP-16 : les destinataires des notifications de la société (le propriétaire actif, sauf quand il est l'auteur), son
   seul user_id. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { ouvrirUnePage, simple } = require('./plateau.js');
const { DOSSIER_DE_LA_BASE } = require('./charger.js');

const CHAMPS_D_UN_ETABLISSEMENT = Object.freeze([
  'id', 'uuid', 'code', 'nom', 'ville', 'territoire', 'statut', 'motif_fermeture', 'est_etablissement_principal', 'proprietaire_vend',
  'periode_ouverte', 'nombre_responsables', 'nombre_vendeurs', 'nombre_observateurs',
  'revente_articles', 'objets_occasion', 'restauration', 'hebergement', 'chantiers', 'location',
].sort());
const CHAMPS_D_UN_MEMBRE = Object.freeze([
  'id', 'uuid', 'name', 'role_societe', 'role', 'etablissement_id', 'etablissements', 'statut', 'derniere_connexion_le', 'mot_de_passe_est_l_identifiant',
].sort());

/** LP-01 lue par la page, en objets simples, ou l'erreur levée. */
function lp01(plateau) {
  try {
    return { lue: simple(plateau.page.LP.adminEtablissementsEtMembres()) };
  } catch (erreur) {
    return { erreur };
  }
}

function nomsDesMembres(plateau, lue) {
  const noms = new Map(Object.entries(plateau.ids).map(([nom, valeur]) => [valeur, nom]));
  return lue.membres.map((membre) => noms.get(membre.id)).sort();
}

test('chaque lecture permise est marquée une seule fois dans lectures-permises.js', () => {
  const source = fs.readFileSync(path.join(DOSSIER_DE_LA_BASE, 'lectures-permises.js'), 'utf8');
  const marques = source.match(/\/\* LP-[0-9]{2} \*\//gu);
  assert.deepEqual(marques, ['/* LP-01 */', '/* LP-16 */']);
});

test('LP-01, propriétaire : ses établissements, les administrateurs et les membres, rien d\'autre', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const { lue } = lp01(plateau);
  assert.deepEqual(Object.keys(lue).sort(), ['etablissements', 'membres']);
  lue.etablissements.forEach((fiche) => assert.deepEqual(Object.keys(fiche).sort(), CHAMPS_D_UN_ETABLISSEMENT));
  lue.membres.forEach((fiche) => assert.deepEqual(Object.keys(fiche).sort(), CHAMPS_D_UN_MEMBRE));
  const [a1, a2] = lue.etablissements;
  assert.deepEqual(lue.etablissements.map((fiche) => fiche.id), [plateau.ids.A1, plateau.ids.A2]);
  assert.deepEqual(
    [a1.nombre_responsables, a1.nombre_vendeurs, a1.nombre_observateurs, a1.periode_ouverte, a1.revente_articles, a1.objets_occasion],
    [1, 1, 1, true, true, true],
  );
  assert.deepEqual([a2.nombre_responsables, a2.nombre_vendeurs, a2.nombre_observateurs, a2.periode_ouverte, a2.revente_articles], [0, 1, 0, false, false]);
  assert.deepEqual(nomsDesMembres(plateau, lue), ['adminSelA', 'adminTousA', 'obsA1', 'respA1', 'vendA1', 'vendA2']);
  const parNom = (nom) => lue.membres.find((membre) => membre.id === plateau.ids[nom]);
  assert.equal(parNom('adminTousA').etablissements, null, 'l\'accès à tous les établissements');
  assert.deepEqual(parNom('adminSelA').etablissements, [plateau.ids.A1]);
  assert.deepEqual([parNom('vendA1').role, parNom('vendA1').etablissement_id, parNom('vendA1').etablissements], ['vendeur', plateau.ids.A1, null]);
  assert.equal(parNom('vendA1').mot_de_passe_est_l_identifiant, true);
  assert.deepEqual(plateau.consignes, []);
});

test('LP-01, administrateur de tous les établissements : les comptes de membre, aucun administrateur', async () => {
  const plateau = await ouvrirUnePage({ session: 'AT@societe' });
  const { lue } = lp01(plateau);
  assert.deepEqual(lue.etablissements.map((fiche) => fiche.id), [plateau.ids.A1, plateau.ids.A2]);
  assert.deepEqual(nomsDesMembres(plateau, lue), ['obsA1', 'respA1', 'vendA1', 'vendA2']);
});

test('LP-01, administrateur d\'une sélection : ses établissements et leurs membres seulement', async () => {
  const plateau = await ouvrirUnePage({ session: 'AS@societe' });
  const { lue } = lp01(plateau);
  assert.deepEqual(lue.etablissements.map((fiche) => fiche.id), [plateau.ids.A1]);
  assert.deepEqual(nomsDesMembres(plateau, lue), ['obsA1', 'respA1', 'vendA1']);
});

test('LP-01, propriétaire d\'une autre société : la sienne seulement', async () => {
  const plateau = await ouvrirUnePage({ session: 'PV@societe' });
  const { lue } = lp01(plateau);
  assert.deepEqual(lue.etablissements.map((fiche) => fiche.id), [plateau.ids.B1]);
  assert.equal(lue.etablissements[0].proprietaire_vend, true);
  assert.deepEqual(nomsDesMembres(plateau, lue), ['vendB1']);
});

test('LP-01 : un compte suspendu reste dans la liste et ne compte plus', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('compte.suspendre', { user_id: plateau.ids.vendA1 })).ok, true);
  const { lue } = lp01(plateau);
  assert.equal(lue.etablissements[0].nombre_vendeurs, 0);
  assert.equal(lue.membres.find((membre) => membre.id === plateau.ids.vendA1).statut, 'suspendu');
});

test('LP-01 : la portée se relit à chaque appel', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('administrateur.portee', { user_id: plateau.ids.adminSelA, tous: false, etablissements: [plateau.ids.A2] })).ok, true);
  plateau.connecter('AS@societe');
  const { lue } = lp01(plateau);
  assert.deepEqual(lue.etablissements.map((fiche) => fiche.id), [plateau.ids.A2]);
  assert.deepEqual(nomsDesMembres(plateau, lue), ['vendA2']);
});

test('LP-01 : l\'expert-comptable de la société n\'ouvre pas la page ; hors de l\'espace de la société, elle est introuvable', async () => {
  const expert = await ouvrirUnePage({ session: 'EC@societe' });
  const { erreur } = lp01(expert);
  assert.ok(erreur instanceof expert.page.RefusAutorisation);
  assert.equal(erreur.autorisation, 'page.pas_ouverte');
  for (const type of ['P@A1', 'AT@A1', 'R@A1', 'V@A1', 'CP@cabinet', 'MC@cabinet', 'CP@C1', 'public']) {
    const plateau = await ouvrirUnePage({ session: type });
    const resultat = lp01(plateau);
    assert.ok(resultat.erreur instanceof plateau.page.Introuvable, type);
  }
});

test('LP-01 : une session qui ne tient plus est publique', async () => {
  const plateau = await ouvrirUnePage({ session: 'AS@societe' });
  plateau.moteur().transaction((tx) => tx.modifier('users', plateau.ids.adminSelA, { statut: 'suspendu', numero_des_sessions: 1 }));
  assert.ok(lp01(plateau).erreur instanceof plateau.page.Introuvable);
});

/* ---------- LP-16 ---------- */

/** LP-16 lue par la page, ou l'erreur levée. */
function lp16(plateau, demande) {
  try {
    return { lue: simple(plateau.page.LP.destinatairesNotifications(demande)) };
  } catch (erreur) {
    return { erreur };
  }
}

test('LP-16 : le propriétaire actif, son seul user_id, pour chaque événement de la liste', async () => {
  const plateau = await ouvrirUnePage({ session: 'V@A1' });
  plateau.page.__base.lp.EVENEMENTS_DES_NOTIFICATIONS.forEach((evenement) => {
    assert.deepEqual(lp16(plateau, { evenement }).lue, [{ user_id: plateau.ids.pA }], evenement);
    assert.deepEqual(lp16(plateau, { evenement, etablissement_id: plateau.ids.A1 }).lue, [{ user_id: plateau.ids.pA }], evenement);
  });
  assert.deepEqual(lp16(plateau, { evenement: 'premiere_connexion', etablissement_id: plateau.ids.A2 }).lue, [{ user_id: plateau.ids.pA }]);
});

test('LP-16 : le propriétaire n\'est pas prévenu de ses propres gestes', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.deepEqual(lp16(plateau, { evenement: 'acces_redonne' }).lue, []);
});

test('LP-16 : un cabinet prévient son propriétaire', async () => {
  const plateau = await ouvrirUnePage({ session: 'MC@cabinet' });
  assert.deepEqual(lp16(plateau, { evenement: 'premiere_connexion' }).lue, [{ user_id: plateau.ids.pC }]);
});

test('LP-16 : un événement hors de la liste, un établissement d\'une autre société ou absent, une session publique : la même erreur', async () => {
  const plateau = await ouvrirUnePage({ session: 'V@A1' });
  const erreurs = [
    lp16(plateau, { evenement: 'autre_evenement' }),
    lp16(plateau, { evenement: 'premiere_connexion', etablissement_id: plateau.ids.B1 }),
    lp16(plateau, { evenement: 'premiere_connexion', etablissement_id: plateau.ids.C1 }),
    lp16(plateau, { evenement: 'premiere_connexion', etablissement_id: 999999 }),
    lp16(plateau, { evenement: 'premiere_connexion', etablissement_id: String(plateau.ids.A1) }),
    lp16(plateau, undefined),
  ];
  const publique = await ouvrirUnePage();
  erreurs.push(lp16(publique, { evenement: 'premiere_connexion' }));
  erreurs.forEach(({ lue, erreur }, rang) => {
    assert.equal(lue, undefined, `cas ${rang}`);
    assert.equal(erreur.constructor.name, 'Introuvable', `cas ${rang}`);
    assert.equal(erreur.message, erreurs[0].erreur.message);
  });
});

test('LP-16 : un acteur forgé (compte d\'une autre société, compte absent) est introuvable', async () => {
  const plateau = await ouvrirUnePage();
  const { __base } = plateau.page;
  const moteur = plateau.moteur();
  const essais = [
    { user_id: plateau.ids.vendA1, societe_id: plateau.ids.B },
    { user_id: 999999, societe_id: plateau.ids.A },
    { user_id: String(plateau.ids.vendA1), societe_id: plateau.ids.A },
    null,
  ];
  essais.forEach((acteur) => {
    assert.throws(() => __base.lp.destinatairesNotifications(moteur, acteur, { evenement: 'premiere_connexion' }), (erreur) => erreur instanceof plateau.page.Introuvable);
  });
});

test('LP-16 : un propriétaire suspendu par l\'éditeur n\'est pas prévenu', async () => {
  const plateau = await ouvrirUnePage({ session: 'V@A1' });
  plateau.moteur().transaction((tx) => tx.modifier('users', plateau.ids.pA, { statut: 'suspendu', numero_des_sessions: 1 }));
  assert.deepEqual(lp16(plateau, { evenement: 'premiere_connexion' }).lue, []);
});
