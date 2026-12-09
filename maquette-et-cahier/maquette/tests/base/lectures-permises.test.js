/* Les lectures permises hors de la portée (plan, 1.7 ; isolation-et-lectures.md ; étape 1c) : chaque LP vérifie
   d'abord la session, ne lit que sa société et ne rend que les champs que sa règle nomme, construits champ par champ.

   LP-01 : la liste et le tableau de bord des établissements et des membres de l'espace d'administration, limités à
   la portée de la personne (propriétaire : tous ses établissements, les administrateurs avec leur portée et les
   comptes de membre, jamais lui-même ni l'expert-comptable ; administrateur : ses établissements et leurs comptes de
   membre).
   LP-16 : les destinataires des notifications de la société (le propriétaire actif, sauf quand il est l'auteur),
   nommés par le mot « proprietaire », jamais par l'uuid de son compte, que la session ne voit pas toujours ;
   l'établissement nommé se cherche dans la portée de la session, sans oracle d'existence.
   est_etablissement_principal (« vue de la société ») ne sort, par LP-01 comme par Lire, qu'au propriétaire et à
   l'administrateur de tous les établissements ; tout autre compte lit la même valeur vide.
   mot_de_passe_est_l_identifiant (« vue de l'équipe ») ne sort, par Lire, qu'au compte lui-même, au propriétaire et,
   dans le panneau de son établissement, au responsable d'un vendeur ou d'un observateur ; par LP-01, qu'au
   propriétaire ; tout autre lecteur lit la valeur vide pour tout autre compte.
   Une ligne y est désignée par son uuid, jamais par son id interne (plan, 1.6). */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { ouvrirUnePage, simple, motDePasse } = require('./plateau.js');
const { DOSSIER_DE_LA_BASE } = require('./charger.js');
const { uuidFictif } = require('./contexte.js');

const CHAMPS_D_UN_ETABLISSEMENT = Object.freeze([
  'uuid', 'code', 'nom', 'ville', 'territoire', 'statut', 'motif_fermeture', 'est_etablissement_principal', 'proprietaire_vend',
  'periode_ouverte', 'ferme_le', 'nombre_responsables', 'nombre_vendeurs', 'nombre_observateurs',
  'revente_articles', 'objets_occasion', 'restauration', 'hebergement', 'chantiers', 'location',
].sort());
const CHAMPS_D_UN_MEMBRE = Object.freeze([
  'uuid', 'name', 'role_societe', 'role', 'etablissement', 'etablissements', 'statut', 'derniere_connexion_le', 'mot_de_passe_est_l_identifiant',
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
  return lue.membres.map((membre) => plateau.noms[membre.uuid]).sort();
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
  assert.deepEqual(lue.etablissements.map((fiche) => fiche.uuid), [plateau.uuids.A1, plateau.uuids.A2]);
  assert.deepEqual(
    [a1.nombre_responsables, a1.nombre_vendeurs, a1.nombre_observateurs, a1.periode_ouverte, a1.revente_articles, a1.objets_occasion],
    [1, 1, 1, true, true, true],
  );
  assert.deepEqual([a2.nombre_responsables, a2.nombre_vendeurs, a2.nombre_observateurs, a2.periode_ouverte, a2.revente_articles], [0, 1, 0, false, false]);
  assert.deepEqual(nomsDesMembres(plateau, lue), ['adminDeuxA', 'adminSelA', 'adminTousA', 'obsA1', 'respA1', 'vendA1', 'vendA2']);
  const parNom = (nom) => lue.membres.find((membre) => membre.uuid === plateau.uuids[nom]);
  assert.equal(parNom('adminTousA').etablissements, null, 'l\'accès à tous les établissements');
  assert.deepEqual(parNom('adminSelA').etablissements, [plateau.uuids.A1]);
  assert.deepEqual(parNom('adminDeuxA').etablissements, [plateau.uuids.A1, plateau.uuids.A2], 'une sélection de deux établissements');
  assert.deepEqual([parNom('vendA1').role, parNom('vendA1').etablissement, parNom('vendA1').etablissements], ['vendeur', plateau.uuids.A1, null]);
  assert.equal(parNom('vendA1').mot_de_passe_est_l_identifiant, true);
  assert.deepEqual(plateau.consignes, []);
});

test('LP-01, administrateur de tous les établissements : les comptes de membre, aucun administrateur', async () => {
  const plateau = await ouvrirUnePage({ session: 'AT@societe' });
  const { lue } = lp01(plateau);
  assert.deepEqual(lue.etablissements.map((fiche) => fiche.uuid), [plateau.uuids.A1, plateau.uuids.A2]);
  assert.deepEqual(nomsDesMembres(plateau, lue), ['obsA1', 'respA1', 'vendA1', 'vendA2']);
});

test('LP-01, administrateur d\'une sélection : ses établissements et leurs membres seulement', async () => {
  const plateau = await ouvrirUnePage({ session: 'AS@societe' });
  const { lue } = lp01(plateau);
  assert.deepEqual(lue.etablissements.map((fiche) => fiche.uuid), [plateau.uuids.A1]);
  assert.deepEqual(nomsDesMembres(plateau, lue), ['obsA1', 'respA1', 'vendA1']);
});

test('LP-01, propriétaire d\'une autre société : la sienne seulement', async () => {
  const plateau = await ouvrirUnePage({ session: 'PV@societe' });
  const { lue } = lp01(plateau);
  assert.deepEqual(lue.etablissements.map((fiche) => fiche.uuid), [plateau.uuids.B1]);
  assert.equal(lue.etablissements[0].proprietaire_vend, true);
  assert.deepEqual(nomsDesMembres(plateau, lue), ['vendB1']);
});

test('LP-01 et Lire : est_etablissement_principal ne sort qu\'au propriétaire et à l\'administrateur de tous les établissements', async () => {
  const principalDeA = (plateau) => plateau.moteur().lire('etablissements', (ligne) => ligne.societe_id === plateau.ids.A && ligne.est_etablissement_principal).map((ligne) => ligne.uuid);
  const proprietaire = await ouvrirUnePage({ session: 'P@societe' });
  const [principal] = principalDeA(proprietaire);
  assert.equal(typeof principal, 'string', 'la société A a un établissement principal');
  for (const type of ['P@societe', 'AT@societe']) {
    const plateau = await ouvrirUnePage({ session: type });
    const lue = lp01(plateau).lue.etablissements;
    assert.deepEqual(lue.filter((fiche) => fiche.est_etablissement_principal === true).map((fiche) => fiche.uuid), [principal], type);
    assert.ok(lue.every((fiche) => typeof fiche.est_etablissement_principal === 'boolean'), type);
    assert.deepEqual(simple(plateau.page.Lire.ici('etablissements')).filter((ligne) => ligne.est_etablissement_principal === true).map((ligne) => ligne.uuid), [principal], type);
  }
  for (const type of ['AT@A1', 'P@A1', 'P@A2']) {
    const plateau = await ouvrirUnePage({ session: type });
    assert.ok(simple(plateau.page.Lire.ici('etablissements')).every((ligne) => typeof ligne.est_etablissement_principal === 'boolean'), type);
  }
  const lusParLesAutres = [];
  for (const type of ['AS@societe', 'AS@A1', 'R@A1', 'V@A1', 'O@A1', 'V2@A2', 'VB@B1', 'MC@cabinet', 'MC@C1']) {
    const plateau = await ouvrirUnePage({ session: type });
    const lignes = simple(plateau.page.Lire.ici('etablissements'));
    assert.ok(lignes.length > 0, `${type} lit au moins un établissement`);
    lignes.forEach((ligne) => lusParLesAutres.push([type, ligne.est_etablissement_principal]));
    if (type === 'AS@societe') {
      lp01(plateau).lue.etablissements.forEach((fiche) => lusParLesAutres.push([`${type} (LP-01)`, fiche.est_etablissement_principal]));
    }
  }
  assert.deepEqual(lusParLesAutres.filter(([, valeur]) => valeur !== null), [], 'tout compte qui ne voit pas toute la société lit la même valeur vide');
  assert.ok(lusParLesAutres.some(([type]) => type === 'AS@societe (LP-01)'));
});

/**
 * Qui lit qu'un compte a encore son identifiant pour mot de passe (comptes-et-equipe.md, « Premier mot de passe » :
 * son profil le lui rappelle, et la liste de l'équipe l'indique au propriétaire et, pour un vendeur ou un observateur,
 * au responsable de son établissement ; cahier/2, « vue de l'équipe ») : [session, compte lu]. Tout autre couple d'un
 * lecteur et d'un compte qu'il voit lit la valeur vide. respBis est un second responsable de A1, créé par le test.
 */
const LECTEURS_DU_MOT_DE_PASSE = Object.freeze([
  ['P@societe', 'pA'], ['P@societe', 'adminTousA'], ['P@societe', 'adminSelA'], ['P@societe', 'adminDeuxA'], ['P@societe', 'respA1'],
  ['P@societe', 'respBis'], ['P@societe', 'vendA1'], ['P@societe', 'obsA1'], ['P@societe', 'vendA2'], ['P@societe', 'ecA'],
  ['P@A1', 'pA'], ['P@A1', 'adminTousA'], ['P@A1', 'adminSelA'], ['P@A1', 'adminDeuxA'], ['P@A1', 'respA1'], ['P@A1', 'respBis'],
  ['P@A1', 'vendA1'], ['P@A1', 'obsA1'],
  ['P@A2', 'pA'], ['P@A2', 'adminTousA'], ['P@A2', 'adminDeuxA'], ['P@A2', 'vendA2'],
  ['AT@societe', 'adminTousA'], ['AT@A1', 'adminTousA'], ['AT@A2', 'adminTousA'], ['AS@societe', 'adminSelA'], ['AS@A1', 'adminSelA'],
  ['R@A1', 'respA1'], ['R@A1', 'vendA1'], ['R@A1', 'obsA1'],
  ['V@A1', 'vendA1'], ['O@A1', 'obsA1'], ['V2@A2', 'vendA2'], ['EC@societe', 'ecA'],
  ['PV@societe', 'pB'], ['PV@societe', 'vendB1'], ['PV@B1', 'pB'], ['PV@B1', 'vendB1'], ['VB@B1', 'vendB1'],
  ['CP@cabinet', 'pC'], ['CP@cabinet', 'mcC'], ['CP@C1', 'pC'], ['CP@C1', 'mcC'], ['MC@cabinet', 'mcC'], ['MC@C1', 'mcC'],
]);

/** Ce que chaque lecteur doit voir, au moins, parmi les comptes : un couple qui manque ne prouverait rien. */
const COMPTES_VUS_AU_MOINS = Object.freeze({
  'P@societe': ['adminTousA', 'adminSelA', 'respA1', 'respBis', 'vendA1', 'obsA1', 'vendA2'],
  'AT@societe': ['respA1', 'respBis', 'vendA1', 'obsA1', 'vendA2'],
  'AT@A1': ['respA1', 'respBis', 'vendA1', 'obsA1'],
  'AS@societe': ['respA1', 'respBis', 'vendA1', 'obsA1'],
  'AS@A1': ['respA1', 'respBis', 'vendA1', 'obsA1'],
  'R@A1': ['respA1', 'respBis', 'vendA1', 'obsA1'],
  'V@A1': ['vendA1'],
  'O@A1': ['obsA1'],
  'EC@societe': ['ecA'],
  'CP@cabinet': ['mcC'],
  'MC@cabinet': ['mcC'],
});

/**
 * Une page de P@societe où respBis, second responsable de A1, vient d'être créé (son mot de passe est son identifiant)
 * et où chaque compte qui le peut a encore son identifiant pour mot de passe : une valeur lue vaut true, false (le
 * propriétaire, l'expert-comptable et le membre du cabinet ne l'ont jamais) ou vide.
 */
async function pageDuMotDePasse() {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const cree = await plateau.appeler('compte.creer', { role: 'responsable', etablissement: plateau.uuids.A1, nom: 'Rose Seconde' }, { jeton: uuidFictif(3101) });
  assert.equal(cree.ok, true, JSON.stringify(cree));
  const noms = { ...plateau.noms, [cree.resultat.uuid]: 'respBis' };
  plateau.moteur().transaction((tx) => ['adminTousA', 'adminSelA', 'adminDeuxA', 'respA1', 'obsA1', 'vendA2', 'vendB1']
    .forEach((nom) => tx.modifier('users', plateau.ids[nom], { mot_de_passe_est_l_identifiant: true })));
  const enBase = Object.fromEntries(plateau.moteur().lignes('users').map((compte) => [noms[compte.uuid], compte.mot_de_passe_est_l_identifiant]));
  return { plateau, noms, enBase };
}

test('Lire : mot_de_passe_est_l_identifiant ne sort qu\'au compte lui-même, au propriétaire et au responsable d\'un vendeur ou d\'un observateur de son établissement', async () => {
  const { plateau, noms, enBase } = await pageDuMotDePasse();
  const permis = new Set(LECTEURS_DU_MOT_DE_PASSE.map(([type, nom]) => `${type} ${nom}`));
  const ecarts = [];
  const vus = new Set();
  const lecteurs = [...new Set(LECTEURS_DU_MOT_DE_PASSE.map(([type]) => type)), 'MC@C2', 'public'];
  lecteurs.forEach((type) => {
    plateau.connecter(type);
    const lues = simple(plateau.page.Lire.ici('users'));
    lues.forEach((ligne) => {
      const nom = noms[ligne.uuid];
      vus.add(`${type} ${nom}`);
      const attendue = permis.has(`${type} ${nom}`) ? enBase[nom] : null;
      if (ligne.mot_de_passe_est_l_identifiant !== attendue) {
        ecarts.push([type, nom, ligne.mot_de_passe_est_l_identifiant, attendue]);
      }
      const parUuid = simple(plateau.page.Lire.parUuid('users', ligne.uuid));
      if (parUuid.mot_de_passe_est_l_identifiant !== attendue) {
        ecarts.push([`${type} (parUuid)`, nom, parUuid.mot_de_passe_est_l_identifiant, attendue]);
      }
    });
  });
  assert.deepEqual(ecarts, []);
  assert.deepEqual([...permis].filter((couple) => !vus.has(couple)), [], 'chaque couple permis est lu');
  Object.entries(COMPTES_VUS_AU_MOINS).forEach(([type, comptes]) => comptes.forEach((nom) => assert.ok(vus.has(`${type} ${nom}`), `${type} voit ${nom}`)));
  [['AT@societe', 'vendA1'], ['AS@A1', 'obsA1'], ['R@A1', 'respBis'], ['AT@A1', 'respA1']].forEach(([type, nom]) => {
    assert.equal(enBase[nom], true, `${nom} a encore son identifiant pour mot de passe`);
    assert.ok(vus.has(`${type} ${nom}`) && !permis.has(`${type} ${nom}`), `${type} lit ${nom} sans son mot de passe`);
  });
});

test('LP-01 : mot_de_passe_est_l_identifiant ne sort qu\'au propriétaire ; un administrateur lit la valeur vide pour chaque membre', async () => {
  const { plateau, noms, enBase } = await pageDuMotDePasse();
  const parType = {};
  ['P@societe', 'AT@societe', 'AS@societe', 'PV@societe'].forEach((type) => {
    plateau.connecter(type);
    parType[type] = Object.fromEntries(lp01(plateau).lue.membres.map((membre) => [noms[membre.uuid], membre.mot_de_passe_est_l_identifiant]));
  });
  assert.deepEqual(parType['P@societe'], Object.fromEntries(['adminDeuxA', 'adminSelA', 'adminTousA', 'obsA1', 'respA1', 'respBis', 'vendA1', 'vendA2'].map((nom) => [nom, enBase[nom]])));
  assert.ok(Object.values(parType['P@societe']).every((valeur) => valeur === true), 'chaque compte de la liste a encore son identifiant pour mot de passe');
  assert.deepEqual(parType['AT@societe'], { obsA1: null, respA1: null, respBis: null, vendA1: null, vendA2: null }, 'administrateur de tous les établissements');
  assert.deepEqual(parType['AS@societe'], { obsA1: null, respA1: null, respBis: null, vendA1: null }, 'administrateur d\'une sélection');
  assert.deepEqual(parType['PV@societe'], { vendB1: true }, 'le propriétaire d\'une autre société, pour la sienne');
  for (const type of ['R@A1', 'V@A1', 'O@A1', 'EC@societe', 'MC@cabinet', 'CP@cabinet', 'AT@A1', 'public']) {
    plateau.connecter(type);
    const { erreur } = lp01(plateau);
    assert.ok(erreur instanceof plateau.page.Introuvable || erreur instanceof plateau.page.RefusAutorisation, `${type} ne lit pas LP-01`);
  }
});

test('LP-01 : un compte suspendu reste dans la liste et ne compte plus', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('compte.suspendre', { compte: plateau.uuids.vendA1 })).ok, true);
  const { lue } = lp01(plateau);
  assert.equal(lue.etablissements[0].nombre_vendeurs, 0);
  assert.equal(lue.membres.find((membre) => membre.uuid === plateau.uuids.vendA1).statut, 'suspendu');
});

/**
 * Une page de P@societe où A2, qui n'a aucun document numéroté (son territoire se pose encore), reçoit le territoire
 * donné et une période d'activité ouverte depuis le 01/06/2027, puis se ferme à 23 h 30 UTC un 31 décembre, par le
 * geste etablissement.fermer.
 */
async function pageDeLaFermeture(territoire) {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  plateau.moteur().transaction((tx) => {
    tx.modifier('etablissements', plateau.ids.A2, { territoire });
    tx.inserer('periodes_activite', { societe_id: plateau.ids.A, etablissement_id: plateau.ids.A2, debut: '2027-06-01T08:00:00.000Z', ouverte_par: plateau.ids.pA, ouverte_par_nom: 'Paule Ardent' });
  });
  plateau.horloge.instant = '2027-12-31T23:30:00.000Z';
  const ferme = await plateau.appeler('etablissement.fermer', { etablissement: plateau.uuids.A2, motif: 'temporaire', mot_de_passe: motDePasse('pA') });
  assert.equal(ferme.ok, true, JSON.stringify(ferme));
  const fins = plateau.moteur().lignes('periodes_activite').filter((ligne) => ligne.etablissement_id === plateau.ids.A2).map((ligne) => ligne.fin);
  assert.deepEqual(Array.from(fins), ['2027-12-31T23:30:00.000Z'], 'la période de A2, fermée à cet instant');
  return plateau;
}
const ficheDe = (plateau, lue, code) => lue.etablissements.find((fiche) => fiche.uuid === plateau.uuids[code]);

test('LP-01, ferme_le : une fin à 23 h 30 UTC un 31 décembre est le 31/12 en Martinique et le 01/01 à Paris, au jour, jamais à l\'instant', async () => {
  for (const [territoire, jour] of [['martinique', '2027-12-31'], ['metropole', '2028-01-01'], ['corse', '2028-01-01'], ['reunion', '2028-01-01'], ['saint_barthelemy', '2027-12-31'], ['saint_pierre_et_miquelon', '2027-12-31']]) {
    const plateau = await pageDeLaFermeture(territoire);
    const a2 = ficheDe(plateau, lp01(plateau).lue, 'A2');
    assert.deepEqual([a2.statut, a2.territoire, a2.ferme_le], ['ferme', territoire, jour], territoire);
    assert.match(a2.ferme_le, /^[0-9]{4}-[0-9]{2}-[0-9]{2}$/u, 'un jour, sans heure ni fuseau');
  }
});

test('LP-01, ferme_le : null pour un établissement ouvert et pour un établissement fermé sans période d\'activité', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.deepEqual(lp01(plateau).lue.etablissements.map((fiche) => [fiche.statut, fiche.ferme_le]), [['actif', null], ['actif', null]], 'A1 et A2 ouverts');
  assert.equal(plateau.moteur().lignes('periodes_activite').filter((ligne) => ligne.etablissement_id === plateau.ids.A2).length, 0, 'A2 n\'a aucune période d\'activité');
  const ferme = await plateau.appeler('etablissement.fermer', { etablissement: plateau.uuids.A2, motif: 'temporaire', mot_de_passe: motDePasse('pA') });
  assert.equal(ferme.ok, true, JSON.stringify(ferme));
  const { lue } = lp01(plateau);
  assert.deepEqual([ficheDe(plateau, lue, 'A2').statut, ficheDe(plateau, lue, 'A2').ferme_le], ['ferme', null], 'A2 fermé sans période');
  assert.deepEqual([ficheDe(plateau, lue, 'A1').statut, ficheDe(plateau, lue, 'A1').ferme_le], ['actif', null], 'A1 ouvert');
  /* A1 fermé à son tour : sa période se ferme ; A2 reste sans jour, la fin d'un autre établissement n'est jamais la sienne. */
  const fermeA1 = await plateau.appeler('etablissement.fermer', { etablissement: plateau.uuids.A1, motif: 'temporaire', mot_de_passe: motDePasse('pA') });
  assert.equal(fermeA1.ok, true, JSON.stringify(fermeA1));
  const { lue: apres } = lp01(plateau);
  assert.deepEqual([ficheDe(plateau, apres, 'A1').ferme_le, ficheDe(plateau, apres, 'A2').ferme_le], ['2027-12-03', null], 'A1 fermé le jour du monde à Paris, A2 toujours sans jour');
});

test('LP-01, ferme_le : la dernière fin, quand l\'établissement a été rouvert puis fermé de nouveau', async () => {
  const plateau = await pageDeLaFermeture('martinique');
  plateau.moteur().transaction((tx) => {
    tx.modifier('etablissements', plateau.ids.A2, { statut: 'actif', motif_fermeture: null });
    tx.inserer('periodes_activite', { societe_id: plateau.ids.A, etablissement_id: plateau.ids.A2, debut: '2028-01-05T12:00:00.000Z', ouverte_par: plateau.ids.pA, ouverte_par_nom: 'Paule Ardent' });
  });
  plateau.horloge.instant = '2028-03-10T03:30:00.000Z';
  const ferme = await plateau.appeler('etablissement.fermer', { etablissement: plateau.uuids.A2, motif: 'cessation', mot_de_passe: motDePasse('pA') });
  assert.equal(ferme.ok, true, JSON.stringify(ferme));
  assert.equal(ficheDe(plateau, lp01(plateau).lue, 'A2').ferme_le, '2028-03-09', 'la seconde fin (le 9 mars à 23 h 30 en Martinique), pas la première');
});

test('LP-01, ferme_le : un administrateur d\'une sélection ne lit que ceux de sa portée', async () => {
  const plateau = await pageDeLaFermeture('martinique');
  const ferme = await plateau.appeler('etablissement.fermer', { etablissement: plateau.uuids.A1, motif: 'temporaire', mot_de_passe: motDePasse('pA') });
  assert.equal(ferme.ok, true, JSON.stringify(ferme));
  const attendus = [[plateau.uuids.A1, '2028-01-01'], [plateau.uuids.A2, '2027-12-31']];
  assert.deepEqual(lp01(plateau).lue.etablissements.map((fiche) => [fiche.uuid, fiche.ferme_le]), attendus, 'le propriétaire lit les deux (A1 en métropole, A2 en Martinique)');
  plateau.connecter('AS@societe');
  const { lue } = lp01(plateau);
  assert.deepEqual(lue.etablissements.map((fiche) => [fiche.uuid, fiche.ferme_le]), [attendus[0]], 'A1 seul, sa portée');
  assert.equal(JSON.stringify(lue).includes('2027-12-31'), false, 'la fermeture de A2 ne sort nulle part');
  plateau.connecter('AT@societe');
  assert.deepEqual(lp01(plateau).lue.etablissements.map((fiche) => [fiche.uuid, fiche.ferme_le]), attendus, 'l\'administrateur de tous les établissements lit les deux');
});

test('LP-01 : la portée se relit à chaque appel', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('administrateur.portee', { compte: plateau.uuids.adminSelA, tous: false, etablissements: [plateau.uuids.A2] })).ok, true);
  plateau.connecter('AS@societe');
  const { lue } = lp01(plateau);
  assert.deepEqual(lue.etablissements.map((fiche) => fiche.uuid), [plateau.uuids.A2]);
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

test('LP-16 : le propriétaire actif, nommé par le mot proprietaire, jamais par son uuid, pour chaque événement de la liste', async () => {
  const plateau = await ouvrirUnePage({ session: 'V@A1' });
  assert.equal(plateau.page.Lire.parUuid('users', plateau.uuids.pA), null, 'le vendeur ne voit pas le compte du propriétaire');
  plateau.page.__base.lp.EVENEMENTS_DES_NOTIFICATIONS.forEach((evenement) => {
    assert.deepEqual(lp16(plateau, { evenement }).lue, [{ destinataire: 'proprietaire' }], evenement);
    assert.deepEqual(lp16(plateau, { evenement, etablissement: plateau.uuids.A1 }).lue, [{ destinataire: 'proprietaire' }], evenement);
    assert.equal(JSON.stringify(lp16(plateau, { evenement }).lue).includes(plateau.uuids.pA), false, evenement);
  });
  assert.deepEqual(plateau.consignes, []);
});

test('LP-16 : un établissement de la société hors de la portée répond comme un établissement absent ; prevenir prévient toujours le propriétaire', async () => {
  const plateau = await ouvrirUnePage({ session: 'V@A1' });
  const horsDeLaPortee = lp16(plateau, { evenement: 'premiere_connexion', etablissement: plateau.uuids.A2 });
  const absent = lp16(plateau, { evenement: 'premiere_connexion', etablissement: '00000000-0000-4000-8000-000000000999' });
  assert.equal(horsDeLaPortee.lue, undefined);
  assert.ok(horsDeLaPortee.erreur instanceof plateau.page.Introuvable);
  assert.equal(horsDeLaPortee.erreur.message, absent.erreur.message);
  const interne = plateau.page.__base.lp.destinatairesNotifications(plateau.moteur(), { user_id: plateau.ids.vendA1, societe_id: plateau.ids.A }, {
    evenement: 'premiere_connexion', etablissement_id: plateau.ids.A2,
  });
  assert.deepEqual(simple(interne), [{ user_id: plateau.ids.pA }]);
  plateau.connecter('P@societe');
  assert.equal((await plateau.appeler('autorisations.cocher', {
    compte: plateau.uuids.adminTousA, autorisations: ['client.view', 'produit.view'],
    autorisations_societe: ['societe.etablissements.gerer', 'societe.responsables.nommer'],
  })).ok, true);
  plateau.connecter('AT@societe');
  assert.equal((await plateau.appeler('compte.creer', { role: 'responsable', etablissement: plateau.uuids.A2, nom: 'Rita Resp' }, { jeton: '00000000-0000-4000-8000-000000000998' })).ok, true);
  const prevenu = simple(plateau.moteur().lire('notifications')).filter((ligne) => ligne.notifiable_id === plateau.ids.pA && ligne.type === 'notification.compte_cree_par_un_administrateur');
  assert.equal(prevenu.length, 1);
});

test('une notification écrite par un geste nomme son destinataire par le nom polymorphe « utilisateur », et il la lit et la marque lue', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.equal((await plateau.appeler('autorisations.cocher', {
    compte: plateau.uuids.adminTousA, autorisations: ['client.view', 'produit.view'],
    autorisations_societe: ['societe.etablissements.gerer', 'societe.responsables.nommer'],
  })).ok, true);
  plateau.connecter('AT@societe');
  assert.equal((await plateau.appeler('compte.creer', { role: 'responsable', etablissement: plateau.uuids.A2, nom: 'Rita Resp' }, { jeton: '00000000-0000-4000-8000-000000000997' })).ok, true);
  const ecrites = simple(plateau.moteur().lire('notifications')).filter((ligne) => ligne.type === 'notification.compte_cree_par_un_administrateur');
  assert.equal(ecrites.length, 1);
  assert.equal(ecrites[0].notifiable_type, plateau.page.__base.polymorphes.nomDe('users'));
  assert.equal(ecrites[0].notifiable_type, 'utilisateur');
  assert.equal(ecrites[0].notifiable_id, plateau.ids.pA);
  plateau.connecter('P@societe');
  const lue = simple(plateau.page.Lire.parUuid('notifications', ecrites[0].id));
  assert.notEqual(lue, null);
  assert.equal(lue.notifiable, plateau.uuids.pA);
  const marquee = await plateau.appeler('notification.lue', { notification: ecrites[0].id });
  assert.equal(marquee.ok, true);
  assert.equal(plateau.moteur().un('notifications', ecrites[0].id).read_at, plateau.horloge.instant);
  assert.deepEqual(plateau.consignes, []);
});

test('LP-16 : le propriétaire n\'est pas prévenu de ses propres gestes', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  assert.deepEqual(lp16(plateau, { evenement: 'acces_redonne' }).lue, []);
});

test('LP-16 : un cabinet prévient son propriétaire', async () => {
  const plateau = await ouvrirUnePage({ session: 'MC@cabinet' });
  assert.deepEqual(lp16(plateau, { evenement: 'premiere_connexion' }).lue, [{ destinataire: 'proprietaire' }]);
});

test('LP-16 : un événement hors de la liste, un établissement hors de la portée, d\'une autre société ou absent, une session publique : la même erreur', async () => {
  const plateau = await ouvrirUnePage({ session: 'V@A1' });
  const erreurs = [
    lp16(plateau, { evenement: 'autre_evenement' }),
    lp16(plateau, { evenement: 'premiere_connexion', etablissement: plateau.uuids.A2 }),
    lp16(plateau, { evenement: 'premiere_connexion', etablissement: plateau.uuids.B1 }),
    lp16(plateau, { evenement: 'premiere_connexion', etablissement: plateau.uuids.C1 }),
    lp16(plateau, { evenement: 'premiere_connexion', etablissement: '00000000-0000-4000-8000-000000000999' }),
    lp16(plateau, { evenement: 'premiere_connexion', etablissement: plateau.uuids.A1.toUpperCase() }),
    lp16(plateau, { evenement: 'premiere_connexion', etablissement: plateau.ids.A1 }),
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
