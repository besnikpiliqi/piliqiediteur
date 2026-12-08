/* Les contrôles de la vérification de l'isolation de cahier/2 (section « ## Contrôle de la nuit » du fichier de chaque table), rejoués sur le moteur
   (controles-du-cahier.js ; isolation.md de la revue du module 1, « Clés simples vers users ») :
   1. chaque contrôle des tables du module 1 se lit, et l'interprète suit la logique à trois valeurs de SQL ;
   2. sur le monde des tests, aucun ne rend de ligne ;
   3. un compte d'une autre société dans une clé vers users des tables du module 1 est refusé par la base elle-même
      (clé composée, ou déclencheur de la clé simple déclarée de journal_audit) ; écrit hors de la base (rejeu du
      journal, comme une écriture SQL qui contournerait clés et déclencheurs), il est trouvé par le contrôle de sa table,
      et par lui seul.
   gestes.test.js les rejoue après chaque geste permis de sa matrice et de ses scénarios. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { ouvrirUnePage } = require('./plateau.js');
const { uuidFictif } = require('./contexte.js');
const { controlesDuCahier, analyser, executer } = require('./controles-du-cahier.js');

const TITRES = Object.freeze([
  'Compte cité', 'Compte cité : un membre l\'est de cet établissement', 'Établissement dans la société de la ligne', 'Référence entre lignes',
]);

/** Un moteur de lignes données, pour essayer l'interprète. */
function moteurDe(tables) {
  return { lignes: (table) => tables[table] };
}

test('chaque contrôle des tables du module 1 se lit, sous un titre connu', () => {
  const controles = controlesDuCahier();
  assert.equal(controles.length, 24);
  controles.forEach(({ table, titre, requete }) => {
    assert.ok(TITRES.includes(titre), `${table} : titre inconnu « ${titre} »`);
    const arbre = analyser(requete);
    assert.equal(arbre.table, table, requete);
  });
  assert.deepEqual([...new Set(controles.map((controle) => controle.table))], [
    'regimes_tva_societe', 'users', 'identifiants', 'sirets_etablissements', 'periodes_activite', 'affectations',
    'autorisations_societe', 'journal_audit', 'tetes_journal_audit', 'traces_audit', 'actions_traitees', 'actions_traitees_de_la_societe',
  ]);
});

test('l\'interprète : jointure, =, <>, or, and, is not null, not exists corrélé, et NULL inconnu', () => {
  const moteur = moteurDe({
    t: [{ id: 1, s: 10, u: 100 }, { id: 2, s: 10, u: 200 }, { id: 3, s: 10, u: null }, { id: 4, s: null, u: 100 }],
    users: [{ id: 100, s: 10, role: 'membre' }, { id: 200, s: 20, role: 'membre' }],
    liens: [{ id: 7, client: 10, cabinet: 20 }],
  });
  assert.deepEqual(executer(moteur, 'select t.id from t t join users u on u.id = t.u where u.s <> t.s;'), [[2]]);
  assert.deepEqual(executer(moteur, 'select t.id from t t join users u on u.id = t.u where u.s <> t.s and not exists (select 1 from liens l where l.client = t.s and l.cabinet = u.s);'), []);
  assert.deepEqual(executer(moteur, 'select t.id from t t join users u on u.id = t.u where u.s <> t.s or u.role = \'membre\''), [[1], [2], [4]]);
  assert.deepEqual(executer(moteur, 'select t.id, t.u from t t where t.u is not null and t.s = 10'), [[1, 100], [2, 200]]);
  assert.deepEqual(executer(moteur, 'select t.id from t t where t.u is null'), [[3]]);
  assert.deepEqual(executer(moteur, 'select t.id from t t where not exists (select 1 from users u where u.id = t.u)'), [[3]]);
  assert.deepEqual(executer(moteur, 'select t.id from t t where t.s <> 10'), [], 'NULL <> 10 est inconnu : la ligne 4 ne sort pas');
  assert.deepEqual(executer(moteur, 'select t.id from t t where (t.s = 10 or t.s <> 10) and t.id <> 1'), [[2], [3]]);
});

test('l\'interprète refuse toute autre forme de requête', () => {
  [
    'select * from t t where t.id = 1',
    'select t.id from t t where t.id > 1',
    'select t.id from t t',
    'select t.id from t t where t.id = 1 limit 1',
    'select t.id from t t left join u u on u.id = t.id where t.id = 1',
    'select t.id from t t where t.id in (1, 2)',
    'select t.id from t t where t.id = 1;;',
  ].forEach((requete) => assert.throws(() => analyser(requete), Error, requete));
  assert.throws(() => executer(moteurDe({ t: [{ id: 1 }] }), 'select t.id from t t where t.absente = 1'), /colonne inconnue/u);
  assert.throws(() => executer(moteurDe({ t: [{ id: 1 }] }), 'select t.id from t t where x.id = 1'), /alias inconnu/u);
});

test('sur le monde des tests, aucun contrôle ne rend de ligne', async () => {
  const plateau = await ouvrirUnePage();
  controlesDuCahier().forEach(({ table, titre, requete }) => {
    assert.deepEqual(executer(plateau.moteur(), requete), [], `${table} : ${titre}`);
  });
});

test('un compte d\'une autre société dans une clé vers users du module 1 : la base le refuse elle-même, rien n\'est écrit', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const { ids } = plateau;
  const photo = plateau.photo();
  const [traitee] = plateau.moteur().lire('actions_traitees_de_la_societe', { societe_id: ids.A });
  const [periode] = plateau.moteur().lire('periodes_activite', { societe_id: ids.A });
  const [action] = plateau.moteur().lire('actions_traitees', { societe_id: ids.A });
  const essais = [
    ['actions_traitees_de_la_societe_societe_id_user_id_foreign', (tx) => tx.modifier('actions_traitees_de_la_societe', traitee.id, { user_id: ids.pB })],
    ['periodes_activite_societe_id_ouverte_par_foreign', (tx) => tx.modifier('periodes_activite', periode.id, { ouverte_par: ids.pB })],
    ['periodes_activite_societe_id_fermee_par_foreign', (tx) => tx.modifier('periodes_activite', periode.id, { fin: '2027-12-02T23:00:00.000Z', fermee_par: ids.mcC })],
    ['actions_traitees_societe_id_user_id_foreign', (tx) => tx.modifier('actions_traitees', action.id, { user_id: ids.vendB1 })],
    ['journal_audit_auteur_de_la_societe_ou_de_son_cabinet', (tx) => tx.inserer('journal_audit', {
      societe_id: ids.A, etablissement_id: null, categorie: 'acces', sequence: 999, origine: 'cabinet', auteur_id: ids.mcC, action: 'connexion',
      cle_id: 'journal-1', empreinte: 'e'.repeat(64), created_at: '2027-12-03T08:12:00.000Z',
    })],
  ];
  essais.forEach(([regle, ecrire]) => {
    assert.throws(() => plateau.moteur().transaction(ecrire), (erreur) => erreur.name === 'RefusBase' && erreur.regle === regle, regle);
    assert.equal(plateau.photo(), photo, `${regle} : rien n'est écrit`);
  });
});

test('écrit hors de la base, un compte d\'une autre société dans actions_traitees_de_la_societe est trouvé par son contrôle, et par lui seul', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const reponse = await plateau.appeler('compte.creer', { role: 'vendeur', etablissement: plateau.uuids.A1, nom: 'Nina Nouvelle' }, { jeton: uuidFictif(400) });
  assert.equal(reponse.ok, true, JSON.stringify(reponse));
  const [traitee] = plateau.moteur().lire('actions_traitees_de_la_societe', { jeton: uuidFictif(400) });
  plateau.moteur().appliquer([{ type: 'modification', table: 'actions_traitees_de_la_societe', cle: traitee.id, ligne: { ...traitee, user_id: plateau.ids.pB } }]);
  const trouves = controlesDuCahier().map((controle) => [controle, executer(plateau.moteur(), controle.requete)]).filter(([, lignes]) => lignes.length > 0);
  assert.deepEqual(trouves.map(([controle, lignes]) => [controle.table, controle.titre, lignes]), [['actions_traitees_de_la_societe', 'Compte cité', [[traitee.id]]]]);
});

test('une clé composée vers users refuse elle-même le compte d\'une autre société : le contrôle n\'a rien à trouver', async () => {
  const plateau = await ouvrirUnePage();
  assert.throws(() => plateau.moteur().transaction((tx) => {
    tx.modifier('users', plateau.ids.vendA1, { cree_par: plateau.ids.pB });
  }), (erreur) => erreur.name === 'RefusBase' && erreur.regle === 'users_societe_id_cree_par_foreign' && erreur.parametres.motif === 'cible_absente');
  controlesDuCahier().forEach(({ table, titre, requete }) => {
    assert.deepEqual(executer(plateau.moteur(), requete), [], `${table} : ${titre}`);
  });
});
