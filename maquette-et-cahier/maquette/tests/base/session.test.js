/* La session et sa portée (plan, 1.6 et 1.11 ; étapes 1c et 1d) : elle se relit depuis les tables à chaque appel ;
   une session qui ne tient plus (compte suspendu, retiré, sessions du compte fermées depuis, numéro des sessions
   forgé, établissement qu'il n'ouvre pas, espace qui n'est pas le sien, champ forgé) vaut « public » et s'efface ;
   seuls connexion.demonstration, espace.ouvrir et deconnexion l'écrivent, par la plume que le serveur a prise ;
   jusqu'à la validation de sa transaction, l'onglet lit la session d'avant, et une session d'un geste annulé que le
   stockage refuse de remettre et d'effacer ne se lit plus (troisième contrôle, N2). La fermeture des sessions par les
   gestes est dans fermeture-des-sessions.test.js. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { ouvrirUnePage, simple, INSTANT_DU_MONDE } = require('./plateau.js');
const { chargerLaPage } = require('./charger.js');
const { fauxIndexedDB, laisserPasser } = require('./faux-navigateur.js');

const CLE = 'piliqi-session';

const PUBLIQUE = Object.freeze({
  user_id: null, espace: 'public', societe_id: null, etablissement_id: null, dossier_id: null, deux_facteurs_le: null, connecte_le: null,
});

/** Écrit une session brute dans le stockage de l'onglet. */
function ecrire(plateau, brute) {
  plateau.stockage.setItem('piliqi-session', typeof brute === 'string' ? brute : JSON.stringify(brute));
}

function sessionDe(plateau, nom, espace, etablissement) {
  const compte = plateau.moteur().un('users', plateau.ids[nom]);
  return {
    user_id: plateau.ids[nom], espace, societe_id: compte.societe_id,
    etablissement_id: etablissement === null ? null : plateau.ids[etablissement], dossier_id: null,
    deux_facteurs_le: INSTANT_DU_MONDE, connecte_le: INSTANT_DU_MONDE, numero_des_sessions: compte.numero_des_sessions,
  };
}

test('sans session : public, et rien dans la portée', async () => {
  const plateau = await ouvrirUnePage();
  assert.deepEqual(simple(plateau.page.__base.session.courante()), PUBLIQUE);
  assert.deepEqual(simple(plateau.page.__base.session.portee()), {
    espace: 'public', user_id: null, role_societe: null, societe_id: null, type_societe: null, etablissement_id: null, dossier_id: null,
  });
});

test('une session qui tient : la portée se lit dans les tables', async () => {
  const plateau = await ouvrirUnePage({ session: 'R@A1' });
  assert.deepEqual(simple(plateau.page.__base.session.courante()), {
    user_id: plateau.ids.respA1, espace: 'etablissement', societe_id: plateau.ids.A, etablissement_id: plateau.ids.A1, dossier_id: null,
    deux_facteurs_le: INSTANT_DU_MONDE, connecte_le: INSTANT_DU_MONDE,
  });
  assert.deepEqual(simple(plateau.page.__base.session.portee()), {
    espace: 'etablissement', user_id: plateau.ids.respA1, role_societe: 'membre', societe_id: plateau.ids.A, type_societe: 'entreprise', etablissement_id: plateau.ids.A1, dossier_id: null,
  });
  const cabinet = await ouvrirUnePage({ session: 'MC@cabinet' });
  assert.equal(cabinet.page.__base.session.portee().type_societe, 'cabinet');
  assert.equal(cabinet.page.__base.session.portee().role_societe, 'membre_cabinet');
});

test('la session des écrans (Session.courante, Session.portee) désigne le compte, la société et l\'établissement par leur uuid, jamais par un id', async () => {
  const plateau = await ouvrirUnePage({ session: 'R@A1' });
  assert.deepEqual(simple(plateau.page.Session.courante()), {
    espace: 'etablissement', compte: plateau.uuids.respA1, societe: plateau.uuids.A, etablissement: plateau.uuids.A1, dossier: null,
    deux_facteurs_le: INSTANT_DU_MONDE, connecte_le: INSTANT_DU_MONDE,
  });
  assert.deepEqual(simple(plateau.page.Session.portee()), {
    espace: 'etablissement', compte: plateau.uuids.respA1, role_societe: 'membre', societe: plateau.uuids.A, type_societe: 'entreprise', etablissement: plateau.uuids.A1, dossier: null,
  });
  const societe = await ouvrirUnePage({ session: 'P@societe' });
  assert.deepEqual([societe.page.Session.courante().compte, societe.page.Session.courante().etablissement], [societe.uuids.pA, null]);
  const publique = await ouvrirUnePage();
  assert.deepEqual(simple(publique.page.Session.courante()), {
    espace: 'public', compte: null, societe: null, etablissement: null, dossier: null, deux_facteurs_le: null, connecte_le: null,
  });
  assert.deepEqual(simple(publique.page.Session.portee()), {
    espace: 'public', compte: null, role_societe: null, societe: null, type_societe: null, etablissement: null, dossier: null,
  });
  [plateau, societe, publique].forEach((ouverte) => {
    [ouverte.page.Session.courante(), ouverte.page.Session.portee()].forEach((vue) => Object.keys(vue).forEach((cle) => {
      assert.ok(cle !== 'id' && !cle.endsWith('_id'), `la clé ${cle} ne sort pas de la base`);
    }));
  });
});

test('les sessions brutes de référence des cas qui suivent tiennent, chacune avec le numéro des sessions de son compte', async () => {
  const plateau = await ouvrirUnePage();
  [['vendA1', 'etablissement', 'A1'], ['pA', 'societe', null], ['pA', 'etablissement', 'A1']].forEach(([nom, espace, etablissement]) => {
    const brute = sessionDe(plateau, nom, espace, etablissement);
    assert.equal(brute.numero_des_sessions, 0, 'le monde n\'a fermé aucune session');
    ecrire(plateau, brute);
    assert.equal(plateau.page.__base.session.courante().user_id, plateau.ids[nom], `${nom} ${espace}`);
  });
});

/**
 * Les sessions brutes qui ne tiennent pas : [cas, préparation de la brute, écriture dans les tables]. La brute se
 * prépare avant l'écriture, comme une session ouverte avant que les tables changent.
 */
const QUI_NE_TIENNENT_PAS = [
  ['compte absent', (p) => ({ ...sessionDe(p, 'vendA1', 'etablissement', 'A1'), user_id: 999999 })],
  ['compte suspendu, la session au numéro du compte (le statut seul la refuse)', (p) => ({ ...sessionDe(p, 'vendA1', 'etablissement', 'A1'), numero_des_sessions: 1 }),
    (tx, ids) => tx.modifier('users', ids.vendA1, { statut: 'suspendu', numero_des_sessions: 1 })],
  ['compte retiré, la session au numéro du compte (le statut seul la refuse)', (p) => ({ ...sessionDe(p, 'vendA1', 'etablissement', 'A1'), numero_des_sessions: 1 }),
    (tx, ids) => tx.modifier('users', ids.vendA1, { statut: 'retire', numero_des_sessions: 1 })],
  ['sessions du compte fermées depuis la connexion', (p) => sessionDe(p, 'vendA1', 'etablissement', 'A1'), (tx, ids) => tx.modifier('users', ids.vendA1, { numero_des_sessions: 1 })],
  ['numéro des sessions forgé, plus grand que celui du compte', (p) => ({ ...sessionDe(p, 'vendA1', 'etablissement', 'A1'), numero_des_sessions: 1 })],
  ['numéro des sessions d\'avant une fermeture, plus petit que celui du compte', (p) => ({ ...sessionDe(p, 'vendA1', 'etablissement', 'A1'), numero_des_sessions: 1 }),
    (tx, ids) => tx.modifier('users', ids.vendA1, { numero_des_sessions: 2 })],
  ['numéro des sessions négatif', (p) => ({ ...sessionDe(p, 'vendA1', 'etablissement', 'A1'), numero_des_sessions: -1 })],
  ['numéro des sessions en texte', (p) => ({ ...sessionDe(p, 'vendA1', 'etablissement', 'A1'), numero_des_sessions: '0' })],
  ['numéro des sessions décimal', (p) => ({ ...sessionDe(p, 'vendA1', 'etablissement', 'A1'), numero_des_sessions: 0.5 })],
  ['numéro des sessions nul', (p) => ({ ...sessionDe(p, 'vendA1', 'etablissement', 'A1'), numero_des_sessions: null })],
  ['ancien champ de l\'accès redonné à la place du numéro', (p) => {
    const brute = sessionDe(p, 'vendA1', 'etablissement', 'A1');
    delete brute.numero_des_sessions;
    return { ...brute, acces_redonne_le: null };
  }],
  ['établissement qu\'il n\'ouvre pas', (p) => sessionDe(p, 'vendA1', 'etablissement', 'A2')],
  ['établissement d\'une autre société', (p) => sessionDe(p, 'pA', 'etablissement', 'B1')],
  ['établissement du cabinet où le membre n\'est pas affecté', (p) => sessionDe(p, 'mcC', 'etablissement', 'C2')],
  ['établissement absent', (p) => ({ ...sessionDe(p, 'pA', 'etablissement', 'A1'), etablissement_id: 999999 })],
  ['espace de la société pour un compte de membre', (p) => sessionDe(p, 'vendA1', 'societe', null)],
  ['panneau d\'un établissement pour l\'expert-comptable', (p) => sessionDe(p, 'ecA', 'etablissement', 'A1')],
  ['espace du cabinet pour une entreprise', (p) => sessionDe(p, 'pA', 'cabinet', null)],
  ['espace de la société pour un cabinet', (p) => sessionDe(p, 'pC', 'societe', null)],
  ['société forgée', (p) => ({ ...sessionDe(p, 'pA', 'societe', null), societe_id: p.ids.B })],
  ['établissement dans l\'espace de la société', (p) => ({ ...sessionDe(p, 'pA', 'societe', null), etablissement_id: p.ids.A1 })],
  ['espace public écrit', (p) => ({ ...sessionDe(p, 'pA', 'societe', null), espace: 'public' })],
  ['champ en trop', (p) => ({ ...sessionDe(p, 'pA', 'societe', null), role_societe: 'proprietaire' })],
  ['champ manquant', (p) => {
    const brute = sessionDe(p, 'pA', 'societe', null);
    delete brute.numero_des_sessions;
    return brute;
  }],
  ['identifiant en texte', (p) => ({ ...sessionDe(p, 'pA', 'societe', null), user_id: String(p.ids.pA) })],
  ['instant mal écrit', (p) => ({ ...sessionDe(p, 'pA', 'societe', null), connecte_le: '2027-12-03 08:12' })],
  ['dossier forgé', (p) => ({ ...sessionDe(p, 'pA', 'societe', null), dossier_id: 1 })],
];

QUI_NE_TIENNENT_PAS.forEach(([cas, brute, changement]) => {
  test(`une session qui ne tient plus vaut « public » et s'efface : ${cas}`, async () => {
    const plateau = await ouvrirUnePage();
    const ouverte = brute(plateau);
    if (changement !== undefined) {
      plateau.moteur().transaction((tx) => changement(tx, plateau.ids));
    }
    ecrire(plateau, ouverte);
    assert.deepEqual(simple(plateau.page.__base.session.courante()), PUBLIQUE);
    assert.equal(plateau.stockage.getItem('piliqi-session'), null);
    assert.equal(plateau.page.Lire.ici('societes').length, 0);
    const reponse = await plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 });
    assert.equal(reponse.refus.cle_message, 'page.introuvable');
  });
});

test('un texte illisible dans le stockage vaut « public »', async () => {
  const plateau = await ouvrirUnePage();
  ecrire(plateau, '{pas du json');
  assert.deepEqual(simple(plateau.page.__base.session.courante()), PUBLIQUE);
});

test('un stockage qui lève vaut « public », sans erreur', async () => {
  const stockage = {
    getItem: () => {
      throw new Error('stockage bloqué');
    },
    setItem: () => {
      throw new Error('stockage bloqué');
    },
    removeItem: () => {
      throw new Error('stockage bloqué');
    },
  };
  const plateau = await ouvrirUnePage({ stockage });
  assert.deepEqual(simple(plateau.page.__base.session.courante()), PUBLIQUE);
  const reponse = await plateau.appeler('compte.suspendre', { compte: plateau.uuids.obsA1 });
  assert.equal(reponse.refus.cle_message, 'page.introuvable');
});

test('avant l\'ouverture de la base, toute session vaut « public »', () => {
  const page = chargerLaPage();
  const valeurs = new Map([['piliqi-session', JSON.stringify({ user_id: 1001 })]]);
  page.Session.brancherStockage({ getItem: (cle) => valeurs.get(cle) || null, setItem: () => {}, removeItem: () => {} });
  assert.deepEqual(simple(page.__base.session.courante()), PUBLIQUE);
});

test('le stockage se branche une seule fois ; la plume est déjà prise par le serveur', () => {
  const page = chargerLaPage();
  assert.throws(() => page.Session.brancherStockage({}), (erreur) => erreur.detail.motif === 'session');
  assert.throws(() => page.Session.brancherStockage(null), (erreur) => erreur.detail.motif === 'session');
  const stockage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
  page.Session.brancherStockage(stockage);
  assert.throws(() => page.Session.brancherStockage(stockage), (erreur) => erreur.detail.motif === 'session');
  assert.throws(() => page.Session.prendreLaPlume(), (erreur) => erreur.detail.motif === 'session');
});

/* ---------- Les gestes qui écrivent la session ---------- */

test('connexion.demonstration : chaque compte arrive dans son espace', async () => {
  const arrivees = [
    ['pA', 'societe', null], ['adminTousA', 'societe', null], ['ecA', 'societe', null], ['vendA1', 'etablissement', 'A1'],
    ['vendA2', 'etablissement', 'A2'], ['pC', 'cabinet', null], ['mcC', 'cabinet', null], ['vendB1', 'etablissement', 'B1'],
  ];
  for (const [nom, espace, etablissement] of arrivees) {
    const plateau = await ouvrirUnePage({ session: nom === 'vendB1' ? 'P@societe' : null });
    const reponse = await plateau.appeler('connexion.demonstration', { compte: plateau.uuids[nom] });
    assert.equal(reponse.ok, true, nom);
    assert.equal(reponse.resultat.session, undefined, 'la session ne sort pas du serveur');
    const session = simple(plateau.page.__base.session.courante());
    assert.deepEqual([session.user_id, session.espace, session.etablissement_id], [plateau.ids[nom], espace, etablissement === null ? null : plateau.ids[etablissement]], nom);
    assert.equal(session.deux_facteurs_le, plateau.horloge.instant);
    const compte = plateau.moteur().un('users', plateau.ids[nom]);
    assert.equal(compte.derniere_connexion_le, plateau.horloge.instant);
    assert.equal(JSON.parse(plateau.stockage.getItem('piliqi-session')).numero_des_sessions, compte.numero_des_sessions, 'la session porte le numéro des sessions du compte');
    const entrees = simple(plateau.moteur().lire('journal_audit', (ligne) => ligne.cible_id === plateau.ids[nom] && ligne.action === 'connexion_depuis_le_bandeau'));
    assert.equal(entrees.length, 1, nom);
    assert.equal(entrees[0].categorie, 'acces');
    assert.equal(entrees[0].etablissement_id, null);
    assert.deepEqual(plateau.consignes, []);
  }
});

test('connexion.demonstration : chaque inscription au journal d\'audit suit la précédente de sa chaîne', async () => {
  const plateau = await ouvrirUnePage();
  const chaineDeA = () => simple(plateau.moteur().lire('journal_audit', (ligne) => ligne.societe_id === plateau.ids.A && ligne.etablissement_id === null && ligne.categorie === 'acces'))
    .sort((a, b) => a.sequence - b.sequence);
  const avant = chaineDeA();
  await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA1 });
  await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.pA });
  const apres = chaineDeA();
  assert.ok(apres.length >= avant.length + 2);
  assert.deepEqual(apres.map((ligne) => ligne.sequence), apres.map((_, rang) => rang + 1));
  apres.slice(avant.length).forEach((entree) => {
    const precedente = apres[entree.sequence - 2];
    const contenu = { ...entree };
    delete contenu.id;
    delete contenu.empreinte;
    assert.equal(entree.empreinte, plateau.page.Empreinte.hmac('piliqi-demonstration', `${precedente.empreinte}\n${plateau.page.Empreinte.json(contenu)}`));
  });
  const tete = simple(plateau.moteur().lire('tetes_journal_audit', (ligne) => ligne.societe_id === plateau.ids.A && ligne.etablissement_id === null && ligne.categorie === 'acces'));
  assert.equal(tete.length, 1);
  assert.equal(tete[0].sequence, apres[apres.length - 1].sequence);
  assert.equal(tete[0].empreinte, apres[apres.length - 1].empreinte);
});

test('espace.ouvrir : le panneau d\'un établissement ouvert, l\'espace de la société, jamais un autre', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const vers = await plateau.appeler('espace.ouvrir', { espace: 'etablissement', etablissement: plateau.uuids.A2 });
  assert.equal(vers.ok, true);
  assert.deepEqual([plateau.page.__base.session.courante().espace, plateau.page.__base.session.courante().etablissement_id], ['etablissement', plateau.ids.A2]);
  assert.equal(plateau.page.__base.session.courante().connecte_le, INSTANT_DU_MONDE, 'l\'instant de la connexion se garde');
  assert.equal(JSON.parse(plateau.stockage.getItem('piliqi-session')).numero_des_sessions, 0, 'le numéro des sessions se garde');
  assert.equal((await plateau.appeler('espace.ouvrir', { espace: 'societe' })).ok, true);
  assert.equal(plateau.page.__base.session.courante().espace, 'societe');
  assert.equal((await plateau.appeler('espace.ouvrir', { espace: 'cabinet' })).refus.cle_message, 'page.pas_ouverte');
  assert.equal((await plateau.appeler('espace.ouvrir', { espace: 'etablissement', etablissement: plateau.uuids.B1 })).refus.cle_message, 'page.introuvable');
  assert.equal((await plateau.appeler('espace.ouvrir', { espace: 'inconnu' })).refus.cle_message, 'refus.base.structure');
  assert.equal(plateau.consignes.length, 1);
  assert.equal(plateau.page.__base.session.courante().espace, 'societe');

  const vendeur = await ouvrirUnePage({ session: 'V@A1' });
  assert.equal((await vendeur.appeler('espace.ouvrir', { espace: 'societe' })).refus.cle_message, 'page.pas_ouverte');
  assert.equal((await vendeur.appeler('espace.ouvrir', { espace: 'etablissement', etablissement: vendeur.uuids.A2 })).refus.cle_message, 'page.introuvable');
  const cabinet = await ouvrirUnePage({ session: 'MC@cabinet' });
  assert.equal((await cabinet.appeler('espace.ouvrir', { espace: 'etablissement', etablissement: cabinet.uuids.C1 })).ok, true);
  assert.equal((await cabinet.appeler('espace.ouvrir', { espace: 'cabinet' })).ok, true);
  assert.equal((await cabinet.appeler('espace.ouvrir', { espace: 'societe' })).refus.cle_message, 'page.pas_ouverte');
});

test('deconnexion : la session s\'efface', async () => {
  const plateau = await ouvrirUnePage({ session: 'V@A1' });
  const reponse = await plateau.appeler('deconnexion');
  assert.equal(reponse.ok, true);
  assert.equal(reponse.confirmation.cle_message, 'confirmation.deconnexion');
  assert.equal(plateau.stockage.getItem('piliqi-session'), null);
  assert.deepEqual(simple(plateau.page.__base.session.courante()), PUBLIQUE);
  assert.equal((await plateau.appeler('deconnexion')).refus.cle_message, 'page.introuvable');
});

test('deux onglets ont chacun leur session', async () => {
  const premier = await ouvrirUnePage({ session: 'P@societe' });
  const second = await ouvrirUnePage({ session: 'V@A1' });
  await premier.appeler('espace.ouvrir', { espace: 'etablissement', etablissement: premier.uuids.A2 });
  assert.equal(second.page.__base.session.courante().user_id, second.ids.vendA1);
  assert.equal(second.page.__base.session.courante().etablissement_id, second.ids.A1);
});

/* ---------- La session écrite attend la validation de sa transaction (troisième contrôle, N2) ---------- */

/**
 * Un stockage d'onglet en mémoire dont on règle les pannes : `ecrituresPermises` écritures ou effacements réussissent
 * encore (Infinity : toutes), puis chacun lève ; `lectures` compte les getItem.
 */
function stockageQuiTombe() {
  const valeurs = new Map();
  const etat = { ecrituresPermises: Infinity, lectures: 0 };
  const consommer = (nom) => {
    if (etat.ecrituresPermises <= 0) {
      throw Object.assign(new Error(`${nom} refusé`), { name: 'QuotaExceededError' });
    }
    etat.ecrituresPermises -= 1;
  };
  return {
    etat,
    getItem: (cle) => {
      etat.lectures += 1;
      return valeurs.has(cle) ? valeurs.get(cle) : null;
    },
    setItem: (cle, valeur) => {
      consommer('setItem');
      valeurs.set(cle, String(valeur));
    },
    removeItem: (cle) => {
      consommer('removeItem');
      valeurs.delete(cle);
    },
  };
}

/** Appelle un geste et relève, à chaque tour de la boucle des événements jusqu'à sa réponse, ce que l'onglet lit. */
async function lecturesPendant(plateau, geste, donnees) {
  const vues = [];
  const ecrites = new Set();
  let reponse = null;
  const promesse = plateau.appeler(geste, donnees).then((recue) => {
    reponse = recue;
  });
  while (reponse === null) {
    vues.push(JSON.stringify([simple(plateau.page.Session.courante()).compte, plateau.page.__base.session.courante().user_id]));
    ecrites.add(plateau.stockage.getItem(CLE));
    await laisserPasser(1);
  }
  await promesse;
  return { reponse, vues: [...new Set(vues)].map((vue) => JSON.parse(vue)), ecrites: [...ecrites] };
}

test('N2 a : tant que sa transaction n\'est pas validée, la session écrite ne se lit pas ; IndexedDB plein, la connexion est refusée et la session d\'avant revient', async () => {
  const disque = fauxIndexedDB();
  const plateau = await ouvrirUnePage({ session: 'P@societe', indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange });
  const avant = plateau.stockage.getItem(CLE);
  const photo = plateau.photo();
  disque.regler({ quota: 0 });
  const refusee = await lecturesPendant(plateau, 'connexion.demonstration', { compte: plateau.uuids.vendA2 });
  assert.equal(refusee.reponse.ok, false);
  assert.equal(refusee.ecrites.some((texte) => texte !== null && JSON.parse(texte).user_id === plateau.ids.vendA2), true, 'la nouvelle session est écrite dans le stockage avant la validation');
  assert.deepEqual(refusee.vues, [[plateau.uuids.pA, plateau.ids.pA]], 'l\'onglet ne lit que la session d\'avant');
  assert.equal(plateau.stockage.getItem(CLE), avant);
  assert.equal(plateau.photo(), photo);

  disque.regler({ quota: null });
  const validee = await lecturesPendant(plateau, 'connexion.demonstration', { compte: plateau.uuids.vendA2 });
  assert.equal(validee.reponse.ok, true);
  assert.deepEqual(validee.vues, [[plateau.uuids.pA, plateau.ids.pA]], 'même quand elle sera validée, la session écrite attend sa validation');
  assert.equal(simple(plateau.page.Session.courante()).compte, plateau.uuids.vendA2);
  assert.equal(plateau.page.__base.session.courante().user_id, plateau.ids.vendA2);
});

test('N2 c : le stockage refuse de remettre puis d\'effacer la session d\'un geste annulé ; l\'onglet n\'en lit plus aucune, jusqu\'à la prochaine écriture réussie', async () => {
  const disque = fauxIndexedDB();
  const stockage = stockageQuiTombe();
  const plateau = await ouvrirUnePage({ session: 'P@societe', indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange, stockage });
  const photo = plateau.photo();
  disque.regler({ quota: 0 });
  stockage.etat.ecrituresPermises = 1;
  const reponse = await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA2 });
  assert.equal(reponse.ok, false);
  assert.equal(plateau.photo(), photo);
  assert.equal(JSON.parse(stockage.getItem(CLE)).user_id, plateau.ids.vendA2, 'le stockage garde la session du geste annulé, qui tiendrait');
  assert.deepEqual(simple(plateau.page.Session.courante()), {
    espace: 'public', compte: null, societe: null, etablissement: null, dossier: null, deux_facteurs_le: null, connecte_le: null,
  });
  assert.deepEqual(simple(plateau.page.__base.session.courante()), PUBLIQUE);
  assert.equal(simple(plateau.page.Session.portee()).compte, null);
  const lectures = stockage.etat.lectures;
  assert.equal((await plateau.appeler('deconnexion', {})).refus.cle_message, 'page.introuvable', 'le serveur ne lit pas non plus la session annulée');
  assert.equal(stockage.etat.lectures, lectures, 'la session annulée ne se relit pas dans le stockage');

  stockage.etat.ecrituresPermises = Infinity;
  disque.regler({ quota: 0 });
  assert.equal((await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA1 })).ok, false);
  assert.equal(stockage.getItem(CLE), null, 'un geste suivant annulé efface la session annulée : il ne la remet pas');
  assert.deepEqual(simple(plateau.page.__base.session.courante()), PUBLIQUE);

  disque.regler({ quota: null });
  assert.equal((await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA1 })).ok, true);
  assert.equal(simple(plateau.page.Session.courante()).compte, plateau.uuids.vendA1, 'la prochaine écriture réussie se lit');
});

test('N2 c : une session qui ne tient plus et que le stockage refuse d\'effacer ne se lit plus, jusqu\'à la prochaine écriture réussie', async () => {
  const stockage = stockageQuiTombe();
  const plateau = await ouvrirUnePage({ session: 'V@A1', stockage });
  const brute = JSON.parse(stockage.getItem(CLE));
  stockage.setItem(CLE, JSON.stringify({ ...brute, numero_des_sessions: brute.numero_des_sessions + 1 }));
  stockage.etat.ecrituresPermises = 0;
  assert.deepEqual(simple(plateau.page.__base.session.courante()), PUBLIQUE);
  assert.notEqual(stockage.getItem(CLE), null, 'le stockage a refusé de l\'effacer');
  const lectures = stockage.etat.lectures;
  assert.deepEqual(simple(plateau.page.__base.session.courante()), PUBLIQUE);
  assert.equal(stockage.etat.lectures, lectures, 'l\'onglet ne relit plus la session qu\'il n\'a pas pu effacer');
  stockage.etat.ecrituresPermises = Infinity;
  assert.equal((await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA1 })).ok, true);
  assert.equal(plateau.page.__base.session.courante().user_id, plateau.ids.vendA1);
});

/* ---------- Contrôle du correctif (08/12/2026) : l'effacement pendant une écriture en attente (O2), la seconde
   écriture en attente (O1) ---------- */

test('N2 (contrôle du correctif, O2) : un autre onglet ferme la session d\'avant pendant l\'écriture de la nouvelle ; elle ne se lit plus et s\'oublie sans toucher au stockage ; validée, la session écrite se lit', async () => {
  const disque = fauxIndexedDB();
  const proprietaire = await ouvrirUnePage({ session: 'P@societe', indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange });
  const observateur = await ouvrirUnePage({ session: 'O@A1', indexedDB: disque.indexedDB, IDBKeyRange: disque.IDBKeyRange });
  assert.equal((await proprietaire.appeler('compte.suspendre', { compte: proprietaire.uuids.obsA1 })).ok, true);
  assert.equal(observateur.page.__base.session.courante().user_id, observateur.ids.obsA1, 'l\'onglet de l\'observateur n\'a pas encore rattrapé la suspension');

  const connexion = await lecturesPendant(observateur, 'connexion.demonstration', { compte: observateur.uuids.vendA1 });
  assert.equal(connexion.reponse.ok, true);
  assert.deepEqual(connexion.vues, [[observateur.uuids.obsA1, observateur.ids.obsA1], [null, null]],
    'la session d\'avant, que le rattrapage du geste ferme, ne se lit plus pendant l\'écriture ; la nouvelle pas encore');
  assert.equal(connexion.ecrites.some((texte) => texte !== null && JSON.parse(texte).user_id === observateur.ids.vendA1), true, 'la nouvelle session est écrite avant la validation');
  assert.equal(JSON.parse(observateur.stockage.getItem(CLE)).user_id, observateur.ids.vendA1, 'l\'effacement pendant l\'écriture n\'a pas touché au stockage');
  assert.equal(simple(observateur.page.Session.courante()).compte, observateur.uuids.vendA1, 'validée, la session écrite se lit');
  assert.equal(observateur.page.__base.session.courante().user_id, observateur.ids.vendA1);
});

test('N2 (contrôle du correctif, O1) : une seconde écriture de la session pendant qu\'une autre attend sa validation est refusée ; jetée, la session d\'avant revient', async () => {
  /* Inatteignable par la file de l'onglet, qui sérialise les gestes : une porte d'essai prépare deux fois le même geste,
     la seconde sur un faux moteur, qui ne rouvre pas de transaction et mène tout droit à la plume. */
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const avant = plateau.stockage.getItem(CLE);
  const photo = plateau.photo();
  const refus = [];
  plateau.page.__base.serveur.brancherPorte({
    mode: 'essai',
    ecrire(preparer) {
      const premiere = preparer(plateau.moteur());
      const seconde = Object.freeze({ resultat: premiere.resultat, changements: [], valider() {}, jeter() {} });
      try {
        preparer({ preparer: () => seconde });
      } catch (erreur) {
        refus.push([erreur.message, erreur.detail.motif]);
      }
      premiere.jeter();
      return Promise.reject(new Error('écriture d\'essai jetée'));
    },
    rattraper: () => Promise.resolve(null),
  });
  const reponse = await plateau.appeler('connexion.demonstration', { compte: plateau.uuids.vendA2 });
  assert.equal(reponse.ok, false);
  assert.equal(reponse.refus.cle_message, 'refus.base.structure');
  assert.deepEqual(refus, [['une écriture de la session attend déjà la validation de sa transaction', 'session']]);
  assert.equal(plateau.stockage.getItem(CLE), avant, 'la session d\'avant revient dans le stockage');
  assert.equal(plateau.page.__base.session.courante().user_id, plateau.ids.pA, 'aucune session du geste jeté ne reste ouverte');
  assert.equal(plateau.photo(), photo);
});
