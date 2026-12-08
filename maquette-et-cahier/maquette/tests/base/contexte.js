/* Le monde des tests de la base (plan, 1.17) : trois sociétés et un cabinet, leurs établissements, leurs comptes et
   une ligne de chaque table du module 1, écrits une fois par le moteur, déclencheurs compris, puis rejoués par
   appliquer() sur un moteur neuf pour chaque cas. Données fictives aux formats réels : SIREN et SIRET de 9 et
   14 chiffres qui ne passent pas la clé de Luhn, identifiants de 8 chiffres. Heure fixe ; uuid et tirages déterministes,
   tirés d'un secret fixe (SECRET_DU_MONDE) dans l'espace « monde », que les moteurs des pages (espace « moteur ») ne
   recroisent jamais : aucun test ne dépend du hasard ni de l'heure réelle. Ce fichier n'est pas un test. */
'use strict';

const { chargerLaBase, lignesDuReferentiel, TABLES_DU_MODULE_1 } = require('./charger.js');

const INSTANT_DU_MONDE = '2027-12-03T08:12:00.000Z';
const HACHAGE_FICTIF = `$2y$12$${'a'.repeat(53)}`;
/** Le secret fixe des tirages du monde (64 chiffres hexadécimaux), jamais celui d'une page. */
const SECRET_DU_MONDE = '6d6f6e64652d6465732d74657374732d64652d6c612d626173652d2d2d2d2d01';

/** Une empreinte fictive de 64 caractères hexadécimaux, différente pour chaque n. */
function empreinte(n) {
  return n.toString(16).padStart(64, '0');
}

/** Un uuid fictif, différent pour chaque n (jetons des demandes, notifications). */
function uuidFictif(n) {
  return `00000000-0000-4000-9000-${n.toString(16).padStart(12, '0')}`;
}

/** La clé de Luhn d'un SIREN ou d'un SIRET : les numéros fictifs ne la passent jamais. */
function passeLuhn(numero) {
  let total = 0;
  Array.from(numero).reverse().forEach((chiffre, rang) => {
    let valeur = Number(chiffre);
    if (rang % 2 === 1) {
      valeur *= 2;
      if (valeur > 9) {
        valeur -= 9;
      }
    }
    total += valeur;
  });
  return total % 10 === 0;
}

const SIRENS = Object.freeze({ A: '100000001', B: '100000002', C: '100000003', libre1: '100000004', libre2: '100000005' });
const SIRETS = Object.freeze({
  A1: '10000000100011', A2: '10000000100021', B1: '10000000200011', C1: '10000000300011',
  libreA1: '10000000100031', libreA2: '10000000100041', libreA3: '10000000100051',
});

/** Une horloge réglable : chaque cas a la sienne, remise à l'heure du monde. */
function horlogeDeTest(instant = INSTANT_DU_MONDE) {
  const horloge = { instant, maintenant: () => horloge.instant };
  return horloge;
}

/** Les tirages du monde (options.tirage du moteur) : le secret fixe du monde, espace « monde ». */
function tirageDuMonde(base) {
  return (n) => base.Empreinte.tirage(SECRET_DU_MONDE, 'monde', n);
}

/** Un moteur du monde, sur les tables données (celles du module 1 par défaut) et le schéma donné (SCHEMA par défaut). */
function creerMoteur(base, horloge, tables = TABLES_DU_MODULE_1, schema = base.SCHEMA) {
  return base.Moteur.creer(schema, [...tables], { maintenant: horloge.maintenant, tirage: tirageDuMonde(base) });
}

/* ---------- Lignes valides ---------- */

function societe(siren, typeActivite, surcharges = {}) {
  return { siren, type_activite: typeActivite, raison_sociale: `Société ${siren}`, ...surcharges };
}

function etablissement(societeId, code, siret, surcharges = {}) {
  return {
    societe_id: societeId,
    nom: `Établissement ${code}`,
    code,
    siret,
    territoire: 'metropole',
    bareme_prix_vente: [],
    delais_relance: [15, 30, 45],
    mention_penalites_retard: 'Pénalités de retard : trois fois le taux d\'intérêt légal.',
    mention_indemnite_recouvrement: 'Indemnité forfaitaire pour frais de recouvrement : 40 €.',
    mention_escompte: 'Pas d\'escompte pour paiement anticipé.',
    ...surcharges,
  };
}

function compte(societeId, role, nom, surcharges = {}) {
  return { societe_id: societeId, role_societe: role, name: nom, password: HACHAGE_FICTIF, ...surcharges };
}

function proprietaire(societeId, nom, adresse) {
  return compte(societeId, 'proprietaire', nom, { email: adresse, email_verified_at: '2027-11-02T09:00:00.000Z' });
}

/**
 * Écrit le monde dans `moteur` et rend ses identifiants. Société A : A1 (revente d'articles et objets d'occasion),
 * A2 (aucune activité) ; société B : B1 (revente d'articles) ; cabinet C : C1.
 */
function ecrireLeMonde(moteur) {
  moteur.charger([
    ['referentiel_autorisations_etablissement', lignesDuReferentiel('referentiel_autorisations_etablissement')],
    ['referentiel_autorisations_societe', lignesDuReferentiel('referentiel_autorisations_societe')],
  ]);
  const ids = {};
  moteur.transaction((tx) => {
    const maintenant = tx.maintenant();
    ids.A = tx.inserer('societes', societe(SIRENS.A, 'entreprise')).id;
    ids.B = tx.inserer('societes', societe(SIRENS.B, 'entreprise')).id;
    ids.C = tx.inserer('societes', societe(SIRENS.C, 'cabinet')).id;
    ids.A1 = tx.inserer('etablissements', etablissement(ids.A, 'A1', SIRETS.A1, { revente_articles: true, objets_occasion: true, est_etablissement_principal: true })).id;
    ids.A2 = tx.inserer('etablissements', etablissement(ids.A, 'A2', SIRETS.A2)).id;
    ids.B1 = tx.inserer('etablissements', etablissement(ids.B, 'B1', SIRETS.B1, { revente_articles: true, est_etablissement_principal: true })).id;
    ids.C1 = tx.inserer('etablissements', etablissement(ids.C, 'C1', SIRETS.C1, { est_etablissement_principal: true })).id;

    ids.pA = tx.inserer('users', proprietaire(ids.A, 'Paule Ardent', 'paule.ardent@exemple.fr')).id;
    ids.adminTousA = tx.inserer('users', compte(ids.A, 'administrateur', 'Alain Tous', { cree_par: ids.pA })).id;
    ids.adminSelA = tx.inserer('users', compte(ids.A, 'administrateur', 'Agnès Choix', { cree_par: ids.pA })).id;
    ids.respA1 = tx.inserer('users', compte(ids.A, 'membre', 'Rémi Responsable', { cree_par: ids.pA })).id;
    ids.vendA1 = tx.inserer('users', compte(ids.A, 'membre', 'Vera Vendeuse', { cree_par: ids.pA, mot_de_passe_est_l_identifiant: true })).id;
    ids.obsA1 = tx.inserer('users', compte(ids.A, 'membre', 'Omar Observateur', { cree_par: ids.pA })).id;
    ids.ecA = tx.inserer('users', compte(ids.A, 'expert_comptable', 'Élise Comptable', { email: 'elise.comptable@exemple.fr' })).id;
    ids.pB = tx.inserer('users', proprietaire(ids.B, 'Bruno Bel', 'bruno.bel@exemple.fr')).id;
    ids.vendB1 = tx.inserer('users', compte(ids.B, 'membre', 'Victor Vend', { cree_par: ids.pB })).id;
    ids.pC = tx.inserer('users', proprietaire(ids.C, 'Claire Cabinet', 'claire.cabinet@exemple.fr')).id;
    ids.mcC = tx.inserer('users', compte(ids.C, 'membre_cabinet', 'Marc Collaborateur', { cree_par: ids.pC })).id;

    const identifiant = (nom, numero, userId, societeId, etablissementId) => {
      ids[nom] = tx.inserer('identifiants', {
        identifiant: numero, societe_id: societeId, user_id: userId, etablissement_id: etablissementId, created_at: maintenant,
      }).id;
    };
    identifiant('idPA', '10000001', ids.pA, ids.A, null);
    identifiant('idRespA1', '10000002', ids.respA1, ids.A, ids.A1);
    identifiant('idVendA1', '10000003', ids.vendA1, ids.A, ids.A1);
    identifiant('idObsA1', '10000004', ids.obsA1, ids.A, ids.A1);
    identifiant('idPB', '20000001', ids.pB, ids.B, null);
    identifiant('idVendB1', '20000002', ids.vendB1, ids.B, ids.B1);
    identifiant('idPC', '30000001', ids.pC, ids.C, null);
    identifiant('idMcC', '30000002', ids.mcC, ids.C, null);

    const affectation = (nom, valeurs) => {
      ids[nom] = tx.inserer('affectations', { created_at: maintenant, ...valeurs }).id;
    };
    affectation('affAdminTousA', { societe_id: ids.A, user_id: ids.adminTousA, etablissement_id: null, role: null });
    affectation('affAdminSelA', { societe_id: ids.A, user_id: ids.adminSelA, etablissement_id: ids.A1, role: null });
    affectation('affRespA1', { societe_id: ids.A, user_id: ids.respA1, etablissement_id: ids.A1, role: 'responsable', nomme_par: ids.pA });
    affectation('affVendA1', { societe_id: ids.A, user_id: ids.vendA1, etablissement_id: ids.A1, role: 'vendeur', nomme_par: ids.pA });
    affectation('affObsA1', { societe_id: ids.A, user_id: ids.obsA1, etablissement_id: ids.A1, role: 'observateur', nomme_par: ids.pA });
    affectation('affVendB1', { societe_id: ids.B, user_id: ids.vendB1, etablissement_id: ids.B1, role: 'vendeur', nomme_par: ids.pB });
    affectation('affMcC1', { societe_id: ids.C, user_id: ids.mcC, etablissement_id: ids.C1, role: null });

    [
      [ids.affAdminTousA, 'client.view'],
      [ids.affAdminTousA, 'produit.view'],
      [ids.affAdminSelA, 'livre_police.inscrire'],
      [ids.affRespA1, 'documents.telecharger'],
      [ids.affVendA1, 'client.view'],
      [ids.affVendA1, 'produit.view'],
      [ids.affObsA1, 'client.view'],
      [ids.affVendB1, 'client.view'],
    ].forEach(([affectationId, autorisation]) => tx.inserer('autorisations_affectations', { affectation_id: affectationId, autorisation }));
    tx.inserer('autorisations_societe', { societe_id: ids.A, user_id: ids.adminTousA, autorisation: 'societe.etablissements.gerer' });

    ids.regimeA = tx.inserer('regimes_tva_societe', {
      societe_id: ids.A, regime: 'reel_normal', rythme_ca3: 'mensuel', date_effet: '2027-01-01', saisi_par: ids.pA,
      saisi_par_nom: 'Paule Ardent', created_at: maintenant,
    }).id;
    ids.siretA1 = tx.inserer('sirets_etablissements', { societe_id: ids.A, etablissement_id: ids.A1, siret: SIRETS.A1, reserve_le: maintenant }).id;
    ids.siretB1 = tx.inserer('sirets_etablissements', { societe_id: ids.B, etablissement_id: ids.B1, siret: SIRETS.B1, reserve_le: maintenant }).id;
    ids.periodeA1 = tx.inserer('periodes_activite', { societe_id: ids.A, etablissement_id: ids.A1, debut: '2027-01-01T00:00:00.000Z', ouverte_par: ids.pA, ouverte_par_nom: 'Paule Ardent' }).id;
    ids.sequenceA1 = tx.inserer('sequences_documents', { etablissement_id: ids.A1, type_document: 'facture', period_key: '2027', prefixe: 'F2027-' }).id;
    ids.sequenceProduitA2 = tx.inserer('sequences_documents', { etablissement_id: ids.A2, type_document: 'produit' }).id;

    const entree = (nom, valeurs) => {
      ids[nom] = tx.inserer('journal_audit', {
        origine: 'membre', action: 'connexion', cle_id: 'journal-1', empreinte: empreinte(Object.keys(ids).length), created_at: maintenant, ...valeurs,
      }).id;
    };
    entree('jSocA', { societe_id: ids.A, etablissement_id: null, categorie: 'acces', sequence: 1, auteur_id: ids.pA });
    entree('jA1', { societe_id: ids.A, etablissement_id: ids.A1, categorie: 'operations', sequence: 1, auteur_id: ids.vendA1 });
    entree('jExpireA', { societe_id: ids.A, etablissement_id: null, categorie: 'acces', sequence: 2, expire_le: '2027-12-01T00:00:00.000Z' });
    entree('jVerifA', { societe_id: ids.A, etablissement_id: null, categorie: 'verification', sequence: 1, origine: 'editeur' });
    entree('jSocB', { societe_id: ids.B, etablissement_id: null, categorie: 'acces', sequence: 1, auteur_id: ids.pB });
    tx.inserer('traces_audit', { entree_audit_id: ids.jSocA, societe_id: ids.A, ip: '192.0.2.10', agent_utilisateur: 'Navigateur', expire_le: '2028-12-03T08:12:00.000Z', created_at: maintenant });
    ids.teteSocA = tx.inserer('tetes_journal_audit', { societe_id: ids.A, etablissement_id: null, categorie: 'acces', sequence: 2, empreinte: empreinte(1) }).id;
    ids.teteA1 = tx.inserer('tetes_journal_audit', { societe_id: ids.A, etablissement_id: ids.A1, categorie: 'operations', sequence: 1, empreinte: empreinte(2) }).id;
    ids.actionA1 = tx.inserer('actions_traitees', {
      societe_id: ids.A, etablissement_id: ids.A1, jeton: uuidFictif(1), action: 'vente', user_id: ids.vendA1, empreinte_demande: empreinte(10), created_at: maintenant,
    }).id;
    ids.actionSocA = tx.inserer('actions_traitees_de_la_societe', {
      societe_id: ids.A, jeton: uuidFictif(2), action: 'equipe.inviter', user_id: ids.pA, empreinte_demande: empreinte(11), created_at: maintenant,
    }).id;
    ids.notificationPA = tx.inserer('notifications', {
      id: uuidFictif(3), type: 'App\\Notifications\\Bienvenue', notifiable_type: 'utilisateur', notifiable_id: ids.pA, data: { titre: 'Bienvenue' },
    }).id;
  });
  return Object.freeze(ids);
}

let modele = null;
/** Le monde, écrit une seule fois par processus : ses changements, ses compteurs et ses identifiants. */
function leModele() {
  if (modele === null) {
    const base = chargerLaBase();
    const moteur = creerMoteur(base, horlogeDeTest());
    /* Chaque table numérote à partir de son propre millier : un identifiant pris pour un autre ne vise jamais une
       ligne par hasard. */
    moteur.fixerCompteurs(Object.fromEntries(Object.keys(moteur.compteurs()).map((table, rang) => [table, (rang + 1) * 1000])));
    const journal = [];
    const ids = ecrireLeMondeEnNotant(moteur, journal);
    modele = Object.freeze({ base, ids, journal: Object.freeze(journal), compteurs: moteur.compteurs() });
  }
  return modele;
}

/** Écrit le monde en gardant ses changements, dans l'ordre, pour les rejouer. */
function ecrireLeMondeEnNotant(moteur, journal) {
  const enregistreur = {
    charger: (paires) => {
      const { changements } = moteur.charger(paires);
      journal.push(...changements);
      return { changements };
    },
    transaction: (fn) => {
      const resultat = moteur.transaction(fn);
      journal.push(...resultat.changements);
      return resultat;
    },
  };
  return ecrireLeMonde(enregistreur);
}

/**
 * Un monde neuf pour un cas : un moteur qui rejoue le monde, son horloge (remise à l'heure du monde), les identifiants,
 * les fabriques de lignes valides et la photo des tables.
 */
function monde() {
  const { base, ids, journal, compteurs } = leModele();
  const horloge = horlogeDeTest();
  const moteur = creerMoteur(base, horloge);
  moteur.appliquer(journal);
  moteur.fixerCompteurs(compteurs);
  return { base, moteur, ids, horloge, SIRENS, SIRETS, empreinte, uuidFictif, societe, etablissement, compte, proprietaire };
}

/** Toutes les lignes de toutes les tables en service, en texte : deux photos égales, rien n'a changé. */
function photo(moteur) {
  return JSON.stringify(TABLES_DU_MODULE_1.map((table) => [table, moteur.lignes(table)]));
}

module.exports = {
  INSTANT_DU_MONDE, SIRENS, SIRETS, HACHAGE_FICTIF, TABLES_DU_MODULE_1, SECRET_DU_MONDE,
  monde, photo, horlogeDeTest, tirageDuMonde, creerMoteur, ecrireLeMonde, leModele, passeLuhn, empreinte, uuidFictif,
  societe, etablissement, compte, proprietaire,
};
