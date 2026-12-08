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
   uuid déterministes, jetons fictifs : aucun test ne dépend du hasard ni de l'heure réelle. Ce fichier n'est pas un
   test. */
'use strict';

const { chargerLaPage, TABLES_DU_MODULE_1 } = require('./charger.js');
const { leModele, horlogeDeTest, uuidDesLignes, passeLuhn, INSTANT_DU_MONDE } = require('./contexte.js');

const JOUR_DU_MONDE = '2027-12-03';
const EMPREINTE_DES_DONNEES = 'monde-des-tests-de-la-base';

/** Les comptes du monde complété. */
const COMPTES = Object.freeze(['pA', 'adminTousA', 'adminSelA', 'respA1', 'vendA1', 'obsA1', 'ecA', 'pB', 'vendB1', 'pC', 'mcC', 'vendA2']);

/** Le mot de passe de démonstration d'un compte ; vendA1 a encore son identifiant pour mot de passe. */
function motDePasse(nom) {
  return nom === 'vendA1' ? '10000003' : `Demonstration-${nom}`;
}

/**
 * Les types de compte des matrices (plan, 1.17), chacun avec sa session : [compte, espace, établissement].
 * P : propriétaire ; PV : propriétaire d'une autre société qui vend lui-même dans son établissement ; AT :
 * administrateur de tous les établissements ; AS : administrateur d'une sélection (A1) ; R, V, O : responsable,
 * vendeur, observateur de A1 ; V2 : vendeur de A2 ; VB : vendeur d'une autre société ; EC : expert-comptable de la
 * société ; CP : propriétaire du cabinet ; MC : membre du cabinet ; public : aucune session.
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

/** Une valeur de la page en objets simples de ce processus (les objets d'un contexte vm ont un autre prototype). */
function simple(valeur) {
  return valeur === undefined ? undefined : JSON.parse(JSON.stringify(valeur));
}

/** La fabrique des moteurs d'une page : un moteur neuf, vide, à l'horloge donnée. */
function fabrique(page, horloge) {
  return () => page.Moteur.creer(page.SCHEMA, [...TABLES_DU_MODULE_1], { maintenant: horloge.maintenant, uuid: uuidDesLignes(page.SCHEMA) });
}

let leMondeComplete = null;
/** Le monde complété, écrit une fois par processus : ses lignes par table, ses identifiants. */
function leMonde() {
  if (leMondeComplete === null) {
    const { journal, compteurs, ids } = leModele();
    const page = chargerLaPage();
    const moteur = fabrique(page, horlogeDeTest())();
    moteur.appliquer(journal);
    moteur.fixerCompteurs(compteurs);
    const tous = { ...ids };
    moteur.transaction((tx) => {
      const maintenant = tx.maintenant();
      COMPTES.filter((nom) => nom !== 'vendA2').forEach((nom) => {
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
    leMondeComplete = Object.freeze({
      lignes: Object.freeze(TABLES_DU_MODULE_1.map((table) => Object.freeze([table, moteur.lignes(table)]))),
      ids: Object.freeze(tous),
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
 * Une page ouverte sur le monde complété, comme un onglet : { page, ids, horloge, stockage, consignes, ouverture, … }.
 * Options : session (un type de compte de SESSIONS), indexedDB et IDBKeyRange (sinon mémoire seule), horloge,
 * versionSchema et empreinteDonnees (pour une remise à zéro), stockage (celui d'un onglet rechargé).
 */
async function ouvrirUnePage(options = {}) {
  const {
    session = null, indexedDB = null, IDBKeyRange = null, horloge = horlogeDeTest(), versionSchema = null,
    empreinteDonnees = EMPREINTE_DES_DONNEES, stockage = stockageEnMemoire(),
  } = options;
  const { lignes, ids } = leMonde();
  const consignes = [];
  const page = chargerLaPage({ console: { error: (...elements) => consignes.push(elements) } });
  page.Session.brancherStockage(stockage);
  const ouverture = await page.Persistance.ouvrir({
    indexedDB,
    IDBKeyRange,
    fabrique: fabrique(page, horloge),
    lignesFictives: lignes,
    versionSchema: versionSchema === null ? page.SCHEMA.version : versionSchema,
    empreinteDonnees,
    jourAncre: JOUR_DU_MONDE,
    ancreHorloge: INSTANT_DU_MONDE,
  });
  const plateau = {
    page,
    ids,
    horloge,
    stockage,
    consignes,
    ouverture: simple(ouverture),
    moteur: () => page.__base.moteur(),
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
  COMPTES, SESSIONS, JOUR_DU_MONDE, EMPREINTE_DES_DONNEES, INSTANT_DU_MONDE,
  motDePasse, siretAvecCle, simple, fabrique, leMonde, stockageEnMemoire, ouvrirUnePage,
};
