/* Le plateau des tests de la session et du serveur (plan, 1.17 ; étape 1c) : le monde de contexte.js, complété de ce
   qu'il faut pour se connecter et écrire par les gestes, chargé dans une page neuve (tous les fichiers de base/, dans
   l'ordre de build.py), ouverte par Persistance.ouvrir comme le ferait le démarrage de la page.

   Ce que le plateau ajoute au monde, dans une transaction du moteur, déclencheurs compris :
   - un mot de passe de démonstration à chaque compte (vendA1 garde son identifiant pour mot de passe) ;
   - l'identifiant des comptes qui n'en ont pas dans le monde (les deux administrateurs, l'expert-comptable) ;
   - vendA2, vendeur de A2, avec son identifiant, son affectation et une case ;
   - « Je vends moi-même ici » cochée par pB dans B1 ;
   - la tête de chaque chaîne du journal d'audit à la séquence et à l'empreinte de sa dernière entrée, comme PILIQI
     la tient à chaque inscription : ajoutée aux chaînes que le monde écrit sans elle (société B, accès ; société A,
     vérification), alignée sur les autres (le monde leur donne une empreinte fictive qui n'est pas celle de l'entrée).

   Les sessions des types de compte s'écrivent dans le stockage de l'onglet, comme après une connexion. Heure fixe,
   jetons fictifs ; uuid déterministes : ceux du monde tirés du secret du monde (espace « monde »), ceux que la page
   écrit tirés du secret de la page (SECRET_DES_PAGES, ou celui de l'option `secret`, espace « moteur ») : aucun test ne
   dépend du hasard ni de l'heure réelle. Les gestes reçoivent des uuid, jamais des id : plateau.uuids[nom] donne
   l'uuid de chaque ligne nommée du monde. Ce fichier n'est pas un test. */
'use strict';

const { chargerLaPage, TABLES_DU_MODULE_1 } = require('./charger.js');
const { leModele, horlogeDeTest, creerMoteur, passeLuhn, etablissement, INSTANT_DU_MONDE, SIRENS, SIRETS } = require('./contexte.js');

const JOUR_DU_MONDE = '2027-12-03';
const EMPREINTE_DES_DONNEES = 'monde-des-tests-de-la-base';
/** Le secret des pages des tests (64 chiffres hexadécimaux), qu'IndexedDB garde comme celui d'une vraie page. */
const SECRET_DES_PAGES = '706167652d6465732d74657374732d64652d6c612d626173652d2d2d2d2d2d01';

/** Les tables des lignes nommées du monde, pour leur uuid (plateau.uuids). */
const TABLES_DES_NOMS = Object.freeze({
  A: 'societes', B: 'societes', C: 'societes',
  A1: 'etablissements', A2: 'etablissements', B1: 'etablissements', C1: 'etablissements', C2: 'etablissements',
  pA: 'users', adminTousA: 'users', adminSelA: 'users', adminDeuxA: 'users', respA1: 'users', vendA1: 'users', obsA1: 'users', ecA: 'users',
  pB: 'users', vendB1: 'users', pC: 'users', mcC: 'users', vendA2: 'users',
  affAdminTousA: 'affectations', affAdminSelA: 'affectations', affAdminDeuxA1: 'affectations', affAdminDeuxA2: 'affectations',
  affRespA1: 'affectations', affVendA1: 'affectations', affObsA1: 'affectations', affVendB1: 'affectations', affMcC1: 'affectations', affVendA2: 'affectations',
  notificationPA: 'notifications',
});

/** Les comptes du monde complété. */
const COMPTES = Object.freeze(['pA', 'adminTousA', 'adminSelA', 'adminDeuxA', 'respA1', 'vendA1', 'obsA1', 'ecA', 'pB', 'vendB1', 'pC', 'mcC', 'vendA2']);

/** Le mot de passe de démonstration d'un compte ; vendA1 a encore son identifiant pour mot de passe. */
function motDePasse(nom) {
  return nom === 'vendA1' ? '10000003' : `Demonstration-${nom}`;
}

/**
 * Les types de compte des matrices (plan, 1.17), chacun avec sa session : [compte, espace, établissement].
 * P : propriétaire ; PV : propriétaire d'une autre société qui vend lui-même dans son établissement ; AT :
 * administrateur de tous les établissements ; AS : administrateur d'une sélection (A1) ; R, V, O : responsable,
 * vendeur, observateur de A1 ; V2 : vendeur de A2 ; VB : vendeur d'une autre société ; EC : expert-comptable de la
 * société ; CP : propriétaire du cabinet ; MC : membre du cabinet (affecté à C1 seul ; MC@C2, la session qu'il
 * forgerait dans le second établissement du cabinet, ne tient pas) ; public : aucune session. adminDeuxA, administrateur
 * d'une sélection de deux établissements (A1 et A2), n'a pas de type de session : il sert aux lectures des autres.
 */
const SESSIONS = Object.freeze({
  'P@societe': ['pA', 'societe', null],
  'P@A1': ['pA', 'etablissement', 'A1'],
  'P@A2': ['pA', 'etablissement', 'A2'],
  'PV@societe': ['pB', 'societe', null],
  'PV@B1': ['pB', 'etablissement', 'B1'],
  'AT@societe': ['adminTousA', 'societe', null],
  'AT@A1': ['adminTousA', 'etablissement', 'A1'],
  'AT@A2': ['adminTousA', 'etablissement', 'A2'],
  'AS@societe': ['adminSelA', 'societe', null],
  'AS@A1': ['adminSelA', 'etablissement', 'A1'],
  'R@A1': ['respA1', 'etablissement', 'A1'],
  'V@A1': ['vendA1', 'etablissement', 'A1'],
  'O@A1': ['obsA1', 'etablissement', 'A1'],
  'V2@A2': ['vendA2', 'etablissement', 'A2'],
  'VB@B1': ['vendB1', 'etablissement', 'B1'],
  'EC@societe': ['ecA', 'societe', null],
  'CP@cabinet': ['pC', 'cabinet', null],
  'CP@C1': ['pC', 'etablissement', 'C1'],
  'MC@cabinet': ['mcC', 'cabinet', null],
  'MC@C1': ['mcC', 'etablissement', 'C1'],
  'MC@C2': ['mcC', 'etablissement', 'C2'],
  public: null,
});

/**
 * Un SIRET à la clé juste : les 13 premiers chiffres, puis celui qui fait passer la clé de Luhn aux 14. Sur le SIREN
 * fictif d'une société du monde (qui ne passe pas la clé), il reste fictif : aucun vrai SIRET n'a un SIREN faux.
 */
function siretAvecCle(debut) {
  if (!/^[0-9]{13}$/u.test(debut)) {
    throw new Error(`13 chiffres attendus : ${debut}`);
  }
  const chiffre = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].find((candidat) => passeLuhn(`${debut}${candidat}`));
  return `${debut}${chiffre}`;
}

/**
 * L'entrée d'un établissement au répertoire Sirene simulé du monde, sauf ce que chaque scénario y change. Les sociétés
 * du monde sont des personnes morales (catégorie juridique 5710, SAS) : en diffusion partielle, le répertoire en cache
 * la voie, le complément et le code postal, jamais l'enseigne ni le nom commercial (services-simules.js).
 */
const ENTREE_DU_MONDE = Object.freeze({
  categorie_juridique: '5710', enseigne: 'CAVE DU MONDE', nom_commercial: null, adresse: '5 place des Terreaux', complement_adresse: null, code_postal: '69001', code_commune: '69381', ville: 'Lyon',
  code_activite: '47.25Z', nomenclature_activite: 'naf_rev2', etat: 'actif', diffusion_partielle: false,
});
/**
 * Le répertoire Sirene simulé du monde des tests (Services.insee), que ouvrirUnePage donne à la page à son chargement :
 * les SIRET de la société A que les scénarios créent, chacun avec ses 4 premiers chiffres de NIC et ce que son entrée
 * change à ENTREE_DU_MONDE. Les valeurs mal formées sont celles d'un répertoire que le geste contrôle comme une saisie.
 */
const ENTREES_DU_MONDE = Object.freeze({
  A3: ['0003', {}],
  A4: ['0004', { adresse: '2 rue de la République', code_postal: '69002', code_commune: '69382' }],
  ferme: ['0005', { etat: 'ferme' }],
  partielle: ['0006', { adresse: null, code_postal: null, code_activite: '47.29Z', diffusion_partielle: true }],
  naf2025: ['0007', { code_activite: '47.71Y', nomenclature_activite: 'naf_2025' }],
  villeVide: ['0008', { ville: ' ' }],
  ville100: ['0009', { ville: 'v'.repeat(100) }],
  ville101: ['0010', { ville: 'v'.repeat(101) }],
  postalA4Chiffres: ['0011', { code_postal: '6900' }],
  postal00100: ['0012', { code_postal: '00100' }],
  postal01000: ['0013', { code_postal: '01000', code_commune: '01053', ville: 'Bourg-en-Bresse' }],
  communeInvalide: ['0014', { code_commune: '2C001' }],
  communeEtPostalDifferents: ['0015', { code_postal: '75001', code_commune: '97801' }],
  communeDeCorsePostalDeMetropole: ['0016', { code_postal: '69001', code_commune: '2A004' }],
  postalInvalideAvecCommune: ['0017', { code_postal: 'abcde', code_commune: '69381' }],
  sansCommune: ['0018', { code_commune: null }],
  communeDeCorse: ['0019', { code_postal: '20000', code_commune: '2A004', ville: 'Ajaccio' }],
  postalDeCorse: ['0020', { code_postal: '20200', code_commune: null, ville: 'Bastia' }],
  monaco: ['0021', { code_postal: '98000', code_commune: null, ville: 'Monaco' }],
  nouvelleCaledonie: ['0022', { code_postal: '98800', code_commune: null, ville: 'Nouméa' }],
  polynesie: ['0023', { code_postal: '98714', code_commune: '98735', ville: 'Papeete' }],
  saintMartin: ['0024', { code_postal: '97150', code_commune: null, ville: 'Marigot' }],
  saintBarthelemy: ['0025', { code_postal: '97133', code_commune: null, ville: 'Gustavia' }],
  saintPierreEtMiquelon: ['0026', { code_postal: '97500', code_commune: null, ville: 'Saint-Pierre' }],
  communeDeSaintMartin: ['0027', { code_postal: '97150', code_commune: '97801', ville: 'Marigot' }],
  guadeloupe: ['0028', { code_postal: '97100', code_commune: null, ville: 'Basse-Terre' }],
  martinique: ['0029', { code_postal: '97200', code_commune: null, ville: 'Fort-de-France' }],
  reunion: ['0030', { code_postal: '97400', code_commune: null, ville: 'Saint-Denis' }],
  guyane: ['0031', { code_postal: '97300', code_commune: null, ville: 'Cayenne' }],
  mayotte: ['0032', { code_postal: '97600', code_commune: null, ville: 'Mamoudzou' }],
  partielleDeSaintMartin: ['0033', { adresse: null, code_postal: null, code_commune: '97801', ville: 'Marigot', diffusion_partielle: true }],
  inconnu: ['0099', null],
});
/** Le SIRET (clé juste) de chaque entrée du monde, par son nom ; « inconnu » n'est pas au répertoire. */
const REPERTOIRE = Object.freeze(Object.fromEntries(Object.entries(ENTREES_DU_MONDE).map(([nom, [nic]]) => [nom, siretAvecCle(`${SIRENS.A}${nic}`)])));
/**
 * Les établissements du monde eux-mêmes (A1, A2, B1, C1 et C2, que le plateau ajoute), actifs au répertoire Sirene,
 * chacun sous le SIREN de sa société : leur réouverture les y relit.
 */
const ETABLISSEMENTS_DU_MONDE_AU_REPERTOIRE = Object.freeze([
  ['A1', SIRETS.A1, SIRENS.A], ['A2', SIRETS.A2, SIRENS.A], ['B1', SIRETS.B1, SIRENS.B], ['C1', SIRETS.C1, SIRENS.C], ['C2', '10000000300021', SIRENS.C],
]);
/** Les entrées du monde au format de numeros-fictifs.json, que chargerLaPage ajoute au répertoire de la page. */
const REPERTOIRE_DU_MONDE = Object.freeze([
  ...ETABLISSEMENTS_DU_MONDE_AU_REPERTOIRE.map(([nom, siret, siren]) => ({ valeur: siret, societe: `Société ${siren}`, etablissement: nom, repertoire: { ...ENTREE_DU_MONDE } })),
  ...Object.entries(ENTREES_DU_MONDE).filter(([, [, entree]]) => entree !== null)
    .map(([nom, [, entree]]) => ({ valeur: REPERTOIRE[nom], societe: `Société ${SIRENS.A}`, etablissement: nom, repertoire: { ...ENTREE_DU_MONDE, ...entree } })),
]);

/** Une valeur de la page en objets simples de ce processus (les objets d'un contexte vm ont un autre prototype). */
function simple(valeur) {
  return valeur === undefined ? undefined : JSON.parse(JSON.stringify(valeur));
}

/**
 * La fabrique des moteurs d'une page, comme demonstration.js : fabrique(secret) rend un moteur neuf, vide, à l'horloge
 * donnée, dont les tirages viennent du secret de la page (espace « moteur »).
 */
function fabrique(page, horloge) {
  return (secret) => page.Moteur.creer(page.SCHEMA, [...TABLES_DU_MODULE_1], {
    maintenant: horloge.maintenant, tirage: (n) => page.Empreinte.tirage(secret, 'moteur', n),
  });
}

let leMondeComplete = null;
/** Le monde complété, écrit une fois par processus : ses lignes par table, ses identifiants et leurs uuid. */
function leMonde() {
  if (leMondeComplete === null) {
    const { journal, compteurs, ids } = leModele();
    const page = chargerLaPage();
    const moteur = creerMoteur(page, horlogeDeTest());
    moteur.appliquer(journal);
    moteur.fixerCompteurs(compteurs);
    const tous = { ...ids };
    moteur.transaction((tx) => {
      const maintenant = tx.maintenant();
      COMPTES.filter((nom) => nom !== 'vendA2' && nom !== 'adminDeuxA').forEach((nom) => {
        tx.modifier('users', ids[nom], { password: page.Empreinte.motDePasse(motDePasse(nom)) });
      });
      [['idAdminTousA', '10000005', 'adminTousA'], ['idAdminSelA', '10000006', 'adminSelA'], ['idEcA', '10000007', 'ecA']].forEach(([nom, numero, compte]) => {
        tous[nom] = tx.inserer('identifiants', { identifiant: numero, societe_id: ids.A, user_id: ids[compte], etablissement_id: null, created_at: maintenant }).id;
      });
      tous.vendA2 = tx.inserer('users', {
        societe_id: ids.A, role_societe: 'membre', name: 'Valentin Vend', password: page.Empreinte.motDePasse(motDePasse('vendA2')), cree_par: ids.pA,
      }).id;
      tous.idVendA2 = tx.inserer('identifiants', { identifiant: '10000008', societe_id: ids.A, user_id: tous.vendA2, etablissement_id: ids.A2, created_at: maintenant }).id;
      tous.affVendA2 = tx.inserer('affectations', {
        societe_id: ids.A, user_id: tous.vendA2, etablissement_id: ids.A2, role: 'vendeur', nomme_par: ids.pA, created_at: maintenant,
      }).id;
      tx.inserer('autorisations_affectations', { affectation_id: tous.affVendA2, autorisation: 'client.view' });
      tous.C2 = tx.inserer('etablissements', etablissement(ids.C, 'C2', '10000000300021')).id;
      tous.adminDeuxA = tx.inserer('users', {
        societe_id: ids.A, role_societe: 'administrateur', name: 'Denis Deux', password: page.Empreinte.motDePasse(motDePasse('adminDeuxA')), cree_par: ids.pA,
      }).id;
      tous.idAdminDeuxA = tx.inserer('identifiants', { identifiant: '10000009', societe_id: ids.A, user_id: tous.adminDeuxA, etablissement_id: null, created_at: maintenant }).id;
      ['A1', 'A2'].forEach((code) => {
        tous[`affAdminDeuxA${code.slice(1)}`] = tx.inserer('affectations', {
          societe_id: ids.A, user_id: tous.adminDeuxA, etablissement_id: ids[code], role: null, created_at: maintenant,
        }).id;
        tx.inserer('autorisations_affectations', { affectation_id: tous[`affAdminDeuxA${code.slice(1)}`], autorisation: 'client.view' });
      });
      tx.modifier('etablissements', ids.B1, { proprietaire_vend: true });
      const tetes = tx.lire('tetes_journal_audit');
      const chaines = new Map();
      tx.lire('journal_audit').forEach((entree) => {
        const cle = `${entree.societe_id}:${entree.etablissement_id}:${entree.categorie}`;
        if (!chaines.has(cle) || chaines.get(cle).sequence < entree.sequence) {
          chaines.set(cle, entree);
        }
      });
      chaines.forEach((derniere) => {
        const tete = tetes.find((ligne) => ligne.societe_id === derniere.societe_id && ligne.etablissement_id === derniere.etablissement_id && ligne.categorie === derniere.categorie);
        if (tete === undefined) {
          tx.inserer('tetes_journal_audit', {
            societe_id: derniere.societe_id, etablissement_id: derniere.etablissement_id, categorie: derniere.categorie, sequence: derniere.sequence,
            empreinte: derniere.empreinte, created_at: maintenant, updated_at: maintenant,
          });
        } else if (tete.sequence !== derniere.sequence || tete.empreinte !== derniere.empreinte) {
          tx.modifier('tetes_journal_audit', tete.id, { sequence: derniere.sequence, empreinte: derniere.empreinte, updated_at: maintenant });
        }
      });
    });
    const uuids = {};
    Object.entries(TABLES_DES_NOMS).forEach(([nom, table]) => {
      const ligne = moteur.un(table, tous[nom]);
      uuids[nom] = table === 'notifications' ? ligne.id : ligne.uuid;
    });
    leMondeComplete = Object.freeze({
      lignes: Object.freeze(TABLES_DU_MODULE_1.map((table) => Object.freeze([table, moteur.lignes(table)]))),
      ids: Object.freeze(tous),
      uuids: Object.freeze(uuids),
      noms: Object.freeze(Object.fromEntries(Object.entries(uuids).map(([nom, uuid]) => [uuid, nom]))),
    });
  }
  return leMondeComplete;
}

/** Un stockage d'onglet en mémoire (sessionStorage). */
function stockageEnMemoire() {
  const valeurs = new Map();
  return {
    getItem: (cle) => (valeurs.has(cle) ? valeurs.get(cle) : null),
    setItem: (cle, valeur) => {
      valeurs.set(cle, String(valeur));
    },
    removeItem: (cle) => {
      valeurs.delete(cle);
    },
    valeurs,
  };
}

/**
 * Une page ouverte sur le monde complété, comme un onglet : { page, ids, uuids, noms (le nom de chaque uuid du
 * monde), horloge, stockage, consignes, ouverture, … }. Options : session (un type de compte de SESSIONS), indexedDB et IDBKeyRange (sinon mémoire seule),
 * horloge, versionSchema et empreinteDonnees (pour une remise à zéro), stockage (celui d'un onglet rechargé), secret
 * (celui que la page tire quand IndexedDB n'en garde pas ; SECRET_DES_PAGES par défaut), avantLeScellement (les gestes
 * d'essai d'un test, déclarés avant que le catalogue se scelle, comme dans la page construite).
 */
async function ouvrirUnePage(options = {}) {
  const {
    session = null, indexedDB = null, IDBKeyRange = null, horloge = horlogeDeTest(), versionSchema = null,
    empreinteDonnees = EMPREINTE_DES_DONNEES, stockage = stockageEnMemoire(), secret = SECRET_DES_PAGES, avantLeScellement = null,
  } = options;
  const { lignes, ids, uuids, noms } = leMonde();
  const consignes = [];
  const page = chargerLaPage({ console: { error: (...elements) => consignes.push(elements) }, avantLeScellement, repertoire: REPERTOIRE_DU_MONDE });
  page.Session.brancherStockage(stockage);
  const ouverture = await page.Persistance.ouvrir({
    indexedDB,
    IDBKeyRange,
    fabrique: fabrique(page, horloge),
    secretNeuf: () => secret,
    fictives: () => lignes,
    versionSchema: versionSchema === null ? page.SCHEMA.version : versionSchema,
    empreinteDonnees,
    jourAncre: JOUR_DU_MONDE,
    ancreHorloge: INSTANT_DU_MONDE,
  });
  const plateau = {
    page,
    ids,
    uuids,
    noms,
    horloge,
    stockage,
    consignes,
    ouverture: simple(ouverture),
    moteur: () => page.__base.moteur(),
    /** L'id interne de la ligne que désigne un uuid : seule la base le connaît ; un test le lit pour contrôler ses tables. */
    idDe(table, uuid) {
      const colonne = page.SCHEMA.tables[table].colonnes.uuid === undefined ? 'id' : 'uuid';
      const lignes = page.__base.moteur().lire(table, { [colonne]: uuid });
      if (lignes.length !== 1) {
        throw new Error(`aucune ligne de ${table} n'a l'uuid ${uuid}`);
      }
      return lignes[0].id;
    },
    /** Écrit la session d'un type de compte, comme après sa connexion (null : aucune session). */
    connecter(type) {
      if (!Object.prototype.hasOwnProperty.call(SESSIONS, type)) {
        throw new Error(`type de compte inconnu : ${type}`);
      }
      const definition = SESSIONS[type];
      if (definition === null) {
        stockage.removeItem('piliqi-session');
        return;
      }
      const [nom, espace, etablissement] = definition;
      const compte = page.__base.moteur().un('users', ids[nom]);
      const ecrite = page.__base.sessions.nouvelle(compte, {
        espace, etablissementId: etablissement === null ? null : ids[etablissement], deuxFacteursLe: INSTANT_DU_MONDE, connecteLe: INSTANT_DU_MONDE,
      });
      stockage.setItem('piliqi-session', JSON.stringify(ecrite));
    },
    /** Un geste par le serveur de la page ; la réponse en objets simples. */
    async appeler(geste, donnees = {}, optionsDuGeste = {}) {
      return simple(await page.serveur(geste, donnees, optionsDuGeste));
    },
    /** Le texte d'un refus ou d'une confirmation, par le catalogue de la page. */
    texte(message) {
      return page.Messages.texte(message.cle_message, message.parametres);
    },
    /** Toutes les lignes de toutes les tables en service, en texte. */
    photo() {
      return JSON.stringify(TABLES_DU_MODULE_1.map((table) => [table, page.__base.moteur().lignes(table)]));
    },
    /** Les appels inscrits au compteur du serveur. */
    appels() {
      return simple(page.serveur.appels());
    },
  };
  if (session !== null) {
    plateau.connecter(session);
  }
  return plateau;
}

module.exports = {
  COMPTES, SESSIONS, JOUR_DU_MONDE, EMPREINTE_DES_DONNEES, INSTANT_DU_MONDE, SECRET_DES_PAGES, TABLES_DES_NOMS,
  motDePasse, siretAvecCle, simple, fabrique, leMonde, stockageEnMemoire, ouvrirUnePage, REPERTOIRE, REPERTOIRE_DU_MONDE,
};
