/* Tests de base/declencheurs.js et des parties (plan, 1.17) : chaque famille sur une table qui la porte ; les familles
   pas encore codées refusent de démarrer ; le registre et ses refus ; les branches des déclencheurs nommés que les
   tables du module 1 ne peuvent pas atteindre seules (déclaration de l'expert-comptable, documents d'une activité, auteur
   d'un cabinet lié dans le journal d'audit) ; les déclencheurs différés au registre. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { chargerLaBase, TABLES_DU_MODULE_1 } = require('./charger.js');
const { monde, photo, horlogeDeTest, creerMoteur, ecrireLeMonde, empreinte, INSTANT_DU_MONDE } = require('./contexte.js');

function refus(regle, motif, table) {
  return (erreur) => {
    assert.equal(erreur.name, 'RefusBase', erreur.stack);
    assert.equal(erreur.regle, regle);
    assert.equal(erreur.parametres.motif, motif);
    assert.equal(erreur.cle_message, `refus.${erreur.table}.${regle}`);
    if (table !== undefined) {
      assert.equal(erreur.table, table);
    }
    return true;
  };
}

function plusUneMilliseconde(instant) {
  return new Date(Date.parse(instant) + 1).toISOString();
}

/* ---------- Familles ---------- */

test('famille() reconnaît les huit familles à leur nom, et rien d\'autre', () => {
  const { DECLENCHEURS } = chargerLaBase({ parties: false });
  const attendus = [
    ['regimes_tva_societe', 'regimes_tva_societe_ajout_seul_update', 'ajoutSeul'],
    ['regimes_tva_societe', 'regimes_tva_societe_ajout_seul_delete', 'ajoutSeul'],
    ['regimes_tva_societe', 'regimes_tva_societe_ajout_seul_truncate', 'ajoutSeul'],
    ['societes', 'societes_sans_suppression_delete', 'sansSuppression'],
    ['societes', 'societes_sans_suppression_truncate', 'sansSuppression'],
    ['etablissements', 'etablissements_territoire_figee', 'figee'],
    ['traces_audit', 'traces_audit_effacement_apres_expiration_update', 'effacementApresExpiration'],
    ['codes_confirmation', 'codes_confirmation_suppression_apres_conservation_delete', 'suppressionApresConservation'],
    ['factures', 'garde_documents_emis_factures', 'gardeDocumentsEmis'],
    ['paiements', 'garde_vente_paiements', 'gardeVente'],
    ['devis', 'garde_regime_tva_devis', 'gardeRegimeTva'],
    ['identifiants', 'garde_identifiants', null],
    ['users', 'users_role_coherent_avec_les_droits', null],
    ['societes', 'etablissements_territoire_figee', null],
  ];
  attendus.forEach(([table, nom, famille]) => assert.equal(DECLENCHEURS.famille(table, nom), famille, nom));
});

test('ajoutSeul : la modification, la suppression et le vidage sont refusés ; l\'insertion passe', () => {
  const { moteur, ids } = monde();
  const avant = photo(moteur);
  assert.throws(() => moteur.transaction((tx) => tx.modifier('regimes_tva_societe', ids.regimeA, { motif: 'x' })), refus('regimes_tva_societe_ajout_seul_update', 'modification'));
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('regimes_tva_societe', ids.regimeA)), refus('regimes_tva_societe_ajout_seul_delete', 'suppression'));
  assert.throws(() => moteur.transaction((tx) => tx.vider('regimes_tva_societe')), refus('regimes_tva_societe_ajout_seul_truncate', 'vidage'));
  assert.equal(photo(moteur), avant);
  moteur.transaction((tx) => tx.inserer('regimes_tva_societe', {
    societe_id: ids.A, regime: 'franchise_en_base', date_effet: '2028-01-01', saisi_par: ids.pA, saisi_par_nom: 'Paule Ardent', created_at: tx.maintenant(),
  }));
});

test('sansSuppression : la suppression et le vidage sont refusés ; la modification passe', () => {
  const { moteur, ids } = monde();
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('tetes_journal_audit', ids.teteSocA)), refus('tetes_journal_audit_sans_suppression_delete', 'suppression'));
  assert.throws(() => moteur.transaction((tx) => tx.vider('tetes_journal_audit')), refus('tetes_journal_audit_sans_suppression_truncate', 'vidage'));
  assert.equal(moteur.transaction((tx) => tx.modifier('tetes_journal_audit', ids.teteSocA, { sequence: 3 })).resultat.sequence, 3);
});

test('figee sans option : la pose passe ; ensuite ni changement ni effacement, la même valeur passe', () => {
  const { moteur, ids } = monde();
  moteur.transaction((tx) => tx.modifier('etablissements', ids.A2, { siret_libere_le: '2027-12-02T10:00:00.000Z' }));
  assert.throws(() => moteur.transaction((tx) => tx.modifier('etablissements', ids.A2, { siret_libere_le: '2027-12-02T10:00:00.001Z' })),
    (erreur) => refus('etablissements_siret_libere_le_figee', 'changement')(erreur) && erreur.parametres.colonne === 'siret_libere_le');
  assert.throws(() => moteur.transaction((tx) => tx.modifier('etablissements', ids.A2, { siret_libere_le: null })), refus('etablissements_siret_libere_le_figee', 'effacement'));
  moteur.transaction((tx) => tx.modifier('etablissements', ids.A2, { siret_libere_le: '2027-12-02T10:00Z', nom: 'Même instant, autre écriture' }));
});

test('figee, option poseeSeulementSi : la pose n\'est permise que si l\'option le dit, à l\'insertion comme à la modification', () => {
  const { moteur, ids } = monde();
  assert.throws(() => moteur.transaction((tx) => tx.modifier('societes', ids.A, { verification_conservee_jusqu_au: '2032-12-03T00:00:00.000Z' })),
    refus('societes_verification_conservee_jusqu_au_figee', 'pose'));
  assert.throws(() => moteur.transaction((tx) => tx.inserer('societes', { siren: '100000004', type_activite: 'entreprise', verification_conservee_jusqu_au: '2032-12-03T00:00:00.000Z' })),
    refus('societes_verification_conservee_jusqu_au_figee', 'pose'));
  moteur.transaction((tx) => tx.modifier('societes', ids.A, { statut: 'resiliee', verification_conservee_jusqu_au: '2032-12-03T00:00:00.000Z' }));
  assert.throws(() => moteur.transaction((tx) => tx.modifier('societes', ids.A, { verification_conservee_jusqu_au: '2033-12-03T00:00:00.000Z' })),
    refus('societes_verification_conservee_jusqu_au_figee', 'changement'));
});

test('figee, option remplacableTantQue : remplaçable tant que l\'option le dit, jamais effacée', () => {
  const { moteur, ids } = monde();
  moteur.transaction((tx) => tx.modifier('etablissements', ids.A2, { territoire: 'martinique' }));
  assert.throws(() => moteur.transaction((tx) => tx.modifier('etablissements', ids.A2, { territoire: null })), refus('etablissements_territoire_figee', 'effacement'));
  assert.throws(() => moteur.transaction((tx) => tx.modifier('etablissements', ids.A1, { territoire: 'martinique' })), refus('etablissements_territoire_figee', 'changement'));
  moteur.transaction((tx) => {
    tx.numeroSuivant(ids.A2, 'facture', '2027');
  });
  assert.throws(() => moteur.transaction((tx) => tx.modifier('etablissements', ids.A2, { territoire: 'guadeloupe' })), refus('etablissements_territoire_figee', 'changement'));
});

test('effacementApresExpiration : suppression à expire_le atteinte, pas une milliseconde avant ; ni modification ni vidage', () => {
  const { moteur, ids, horloge } = monde();
  moteur.transaction((tx) => tx.inserer('traces_audit', {
    entree_audit_id: ids.jA1, societe_id: ids.A, expire_le: plusUneMilliseconde(INSTANT_DU_MONDE), created_at: tx.maintenant(),
  }));
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('traces_audit', ids.jA1)), refus('traces_audit_effacement_apres_expiration_delete', 'avant_expiration'));
  assert.throws(() => moteur.transaction((tx) => tx.modifier('traces_audit', ids.jA1, { ip: '192.0.2.1' })), refus('traces_audit_effacement_apres_expiration_update', 'modification'));
  assert.throws(() => moteur.transaction((tx) => tx.vider('traces_audit')), refus('traces_audit_effacement_apres_expiration_truncate', 'vidage'));
  horloge.instant = plusUneMilliseconde(INSTANT_DU_MONDE);
  moteur.transaction((tx) => tx.supprimer('traces_audit', ids.jA1));
  assert.equal(moteur.un('traces_audit', ids.jA1), null);
});

test('effacementApresExpiration, option du journal d\'audit : une entrée de la vérification s\'efface à la fin de la conservation de sa société', () => {
  const { moteur, ids, horloge } = monde();
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('journal_audit', ids.jVerifA)), refus('journal_audit_effacement_apres_expiration_delete', 'avant_expiration'));
  moteur.transaction((tx) => tx.modifier('societes', ids.A, { statut: 'resiliee', verification_conservee_jusqu_au: plusUneMilliseconde(INSTANT_DU_MONDE) }));
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('journal_audit', ids.jVerifA)), refus('journal_audit_effacement_apres_expiration_delete', 'avant_expiration'));
  horloge.instant = plusUneMilliseconde(INSTANT_DU_MONDE);
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('journal_audit', ids.jA1)), refus('journal_audit_effacement_apres_expiration_delete', 'avant_expiration'),
    'une entrée d\'une autre catégorie reste');
  moteur.transaction((tx) => tx.supprimer('journal_audit', ids.jVerifA));
  assert.equal(moteur.un('journal_audit', ids.jVerifA), null);
});

test('suppressionApresConservation : codes_confirmation, suppression à conserver_jusqu_au atteinte seulement ; ni vidage', () => {
  const base = chargerLaBase();
  const horloge = horlogeDeTest();
  const moteur = creerMoteur(base, horloge, ['societes', 'users', 'codes_confirmation']);
  const code = (conserverJusquAu) => moteur.transaction((tx) => {
    const societe = tx.lire('societes', {})[0] || tx.inserer('societes', { siren: '100000001', type_activite: 'entreprise' });
    return tx.inserer('codes_confirmation', {
      societe_id: societe.id, siren: '100000001', motif: `essai-${moteur.lignes('codes_confirmation').length}`, destinataire: { nom: 'Paule Ardent' },
      code_hache: 'h', envoye_le: tx.maintenant(), expire_le: tx.maintenant(), conserver_jusqu_au: conserverJusquAu,
    });
  }).resultat;
  const sansDate = code(null);
  const juste = code(INSTANT_DU_MONDE);
  const apres = code(plusUneMilliseconde(INSTANT_DU_MONDE));
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('codes_confirmation', sansDate.id)), refus('codes_confirmation_suppression_apres_conservation_delete', 'avant_fin_de_conservation'));
  assert.throws(() => moteur.transaction((tx) => tx.supprimer('codes_confirmation', apres.id)), refus('codes_confirmation_suppression_apres_conservation_delete', 'avant_fin_de_conservation'));
  moteur.transaction((tx) => tx.supprimer('codes_confirmation', juste.id));
  const vidage = base.DECLENCHEURS.resoudre('codes_confirmation', 'codes_confirmation_suppression_apres_conservation_truncate', base.SCHEMA.tables.codes_confirmation);
  assert.deepEqual([...vidage.moments], ['vidage']);
  assert.throws(() => vidage.verifier(null, null, { maintenant: () => INSTANT_DU_MONDE }), refus('codes_confirmation_suppression_apres_conservation_truncate', 'vidage'));
});

test('les familles des gardes (documents émis, vente, régime de TVA) ne sont pas encore codées : le moteur refuse de démarrer', () => {
  const base = chargerLaBase();
  [['factures', 'garde_documents_emis_factures'], ['paiements', 'garde_vente_paiements'], ['devis', 'garde_regime_tva_devis']].forEach(([table, nom]) => {
    assert.throws(() => base.DECLENCHEURS.resoudre(table, nom, base.SCHEMA.tables[table]), /n'est pas encore codée/);
    assert.throws(() => base.Moteur.creer(base.SCHEMA, [table], { maintenant: () => INSTANT_DU_MONDE }), (erreur) => erreur.name === 'ErreurTechnique' && /n'est pas encore codée/.test(erreur.message));
  });
});

/* ---------- Registre ---------- */

test('le registre refuse un nom de famille, un doublon, un moment inconnu, une option hors de sa famille', () => {
  const { DECLENCHEURS } = chargerLaBase({ parties: false });
  const verifier = () => undefined;
  assert.throws(() => DECLENCHEURS.ajouter('societes_sans_suppression_delete', { table: 'societes', moments: ['suppression'], verifier }), /de la famille sansSuppression/);
  DECLENCHEURS.ajouter('societes_essai', { table: 'societes', moments: ['insertion'], verifier });
  assert.throws(() => DECLENCHEURS.ajouter('societes_essai', { table: 'societes', moments: ['insertion'], verifier }), /déjà inscrit/);
  assert.throws(() => DECLENCHEURS.ajouter('societes_autre', { table: 'societes', moments: ['avant'], verifier }), /moments parmi/);
  assert.throws(() => DECLENCHEURS.ajouter('societes_autre', { table: 'societes', moments: ['insertion', 'insertion'], verifier }), /sans doublon/);
  assert.throws(() => DECLENCHEURS.ajouter('societes_autre', { table: 'societes', moments: ['insertion'] }), /verifier est une fonction/);
  assert.throws(() => DECLENCHEURS.ajouter('Societes-autre', { table: 'societes', moments: ['insertion'], verifier }), /nom illisible/);
  assert.throws(() => DECLENCHEURS.option('societes_sans_suppression_delete', { table: 'societes', poseeSeulementSi: verifier }), /pas d'une famille qui prend une option/);
  assert.throws(() => DECLENCHEURS.option('traces_audit_effacement_apres_expiration_update', { table: 'traces_audit', suppressionAussiPermiseSi: verifier }), /seule la suppression/);
  assert.throws(() => DECLENCHEURS.option('etablissements_territoire_figee', { table: 'etablissements', suppressionAussiPermiseSi: verifier }), /options permises/);
  DECLENCHEURS.option('etablissements_territoire_figee', { table: 'etablissements', remplacableTantQue: verifier });
  assert.throws(() => DECLENCHEURS.option('etablissements_territoire_figee', { table: 'etablissements', remplacableTantQue: verifier }), /a déjà son option/);
  assert.throws(() => DECLENCHEURS.ajouterDocumentsDUneActivite('peinture', 'factures', verifier), /activité inconnue/);
  DECLENCHEURS.ajouterDocumentsDUneActivite('location', 'contrats_location', verifier);
  assert.throws(() => DECLENCHEURS.ajouterDocumentsDUneActivite('location', 'contrats_location', verifier), /lit déjà/);
});

test('le registre : un déclencheur différé ne vise que des lignes ; differe est vrai ou faux ; resoudre le rend', () => {
  const base = chargerLaBase({ parties: false });
  const verifier = () => undefined;
  assert.throws(() => base.DECLENCHEURS.ajouter('societes_differe_vide', { table: 'societes', moments: ['suppression', 'vidage'], verifier, differe: true }), /jamais le vidage/);
  assert.throws(() => base.DECLENCHEURS.ajouter('societes_differe_texte', { table: 'societes', moments: ['insertion'], verifier, differe: 'oui' }), /differe est vrai ou faux/);
  base.DECLENCHEURS.ajouter('societes_differe', { table: 'societes', moments: ['insertion'], verifier, differe: true });
  base.DECLENCHEURS.ajouter('societes_immediat', { table: 'societes', moments: ['insertion'], verifier, differe: false });
  base.DECLENCHEURS.ajouter('societes_par_defaut', { table: 'societes', moments: ['insertion'], verifier });
  const definition = { ...base.SCHEMA.tables.societes, declencheurs: ['societes_differe', 'societes_immediat', 'societes_par_defaut'] };
  assert.equal(base.DECLENCHEURS.resoudre('societes', 'societes_differe', definition).differe, true);
  assert.equal(base.DECLENCHEURS.resoudre('societes', 'societes_immediat', definition).differe, false);
  assert.equal(base.DECLENCHEURS.resoudre('societes', 'societes_par_defaut', definition).differe, false);
  assert.equal(base.DECLENCHEURS.resoudre('societes', 'societes_sans_suppression_delete', base.SCHEMA.tables.societes).differe, false, 'une famille n\'est jamais différée');
  const parties = chargerLaBase();
  const differes = TABLES_DU_MODULE_1.flatMap((table) => parties.SCHEMA.tables[table].declencheurs
    .filter((nom) => parties.DECLENCHEURS.resoudre(table, nom, parties.SCHEMA.tables[table]).differe)
    .map((nom) => `${table}.${nom}`));
  assert.deepEqual(differes.sort(), ['affectations.affectations_portee_de_l_administrateur', 'users.users_administrateur_avec_une_portee'],
    'les deux seuls déclencheurs différés des tables en service');
});

test('resoudre : un déclencheur nommé d\'une autre table, ou sans code, est refusé ; une colonne figée doit exister', () => {
  const base = chargerLaBase();
  assert.throws(() => base.DECLENCHEURS.resoudre('users', 'garde_identifiants', base.SCHEMA.tables.users), /inscrit pour la table identifiants/);
  assert.throws(() => base.DECLENCHEURS.resoudre('produits', 'produits_nes_sans_stock', base.SCHEMA.tables.produits), /n'est inscrit dans aucun fichier/);
  assert.throws(() => base.DECLENCHEURS.resoudre('etablissements', 'etablissements_inconnue_figee', base.SCHEMA.tables.etablissements), /n'a pas de colonne inconnue/);
});

test('ecartsAuSchema : le registre des parties colle à cahier/2 ; un déclencheur inscrit hors du schéma est un écart', () => {
  const base = chargerLaBase();
  assert.deepEqual([...base.DECLENCHEURS.ecartsAuSchema(base.SCHEMA)], []);
  base.DECLENCHEURS.ajouter('societes_fantome', { table: 'societes', moments: ['insertion'], verifier: () => undefined });
  assert.equal(base.DECLENCHEURS.ecartsAuSchema(base.SCHEMA).length, 1);
});

test('memeValeur et estPasse', () => {
  const { DECLENCHEURS } = chargerLaBase({ parties: false });
  assert.equal(DECLENCHEURS.memeValeur(null, null), true);
  assert.equal(DECLENCHEURS.memeValeur(null, 0), false);
  assert.equal(DECLENCHEURS.memeValeur({ a: [1, { b: 2 }] }, { a: [1, { b: 2 }] }), true);
  assert.equal(DECLENCHEURS.memeValeur({ a: [1, { b: 2 }] }, { a: [1, { b: 3 }] }), false);
  assert.equal(DECLENCHEURS.memeValeur([1], { 0: 1 }), false);
  assert.equal(DECLENCHEURS.estPasse('timestamptz', INSTANT_DU_MONDE, INSTANT_DU_MONDE), true);
  assert.equal(DECLENCHEURS.estPasse('timestamptz', plusUneMilliseconde(INSTANT_DU_MONDE), INSTANT_DU_MONDE), false);
  assert.equal(DECLENCHEURS.estPasse('date', '2027-12-03', INSTANT_DU_MONDE), true, 'une date vaut son minuit UTC');
  assert.equal(DECLENCHEURS.estPasse('date', '2027-12-04', INSTANT_DU_MONDE), false);
  assert.equal(DECLENCHEURS.estPasse('timestamptz', null, INSTANT_DU_MONDE), false);
});

/* ---------- Branches des déclencheurs nommés hors des 19 tables ---------- */

test('etablissements_activite_gardee_par_ses_documents : une lecture inscrite par un module garde l\'activité', () => {
  const base = chargerLaBase();
  base.DECLENCHEURS.ajouterDocumentsDUneActivite('revente_articles', 'sequences_documents',
    (tx, etablissement) => tx.lire('sequences_documents', { etablissement_id: etablissement.id, type_document: 'facture' }).length > 0);
  const moteur = creerMoteur(base, horlogeDeTest());
  const ids = ecrireLeMonde(moteur);
  moteur.transaction((tx) => tx.modifier('etablissements', ids.B1, { revente_articles: false }));
  moteur.transaction((tx) => {
    tx.modifier('etablissements', ids.B1, { revente_articles: true });
    tx.numeroSuivant(ids.B1, 'facture', '2027');
  });
  assert.throws(() => moteur.transaction((tx) => tx.modifier('etablissements', ids.B1, { revente_articles: false })),
    (erreur) => refus('etablissements_activite_gardee_par_ses_documents', 'revente_articles')(erreur) && erreur.parametres.table === 'sequences_documents');
  assert.throws(() => moteur.transaction((tx) => tx.modifier('etablissements', ids.A1, { revente_articles: false, objets_occasion: false })),
    refus('etablissements_activite_gardee_par_ses_documents', 'revente_articles'), 'la garde des documents passe avant celle des autorisations (ordre alphabétique)');
});

test('users_expert_comptable_de_sa_declaration : la déclaration qui n\'est plus en attente refuse le compte', () => {
  const base = chargerLaBase();
  const schema = JSON.parse(JSON.stringify(base.SCHEMA));
  schema.tables.comptes_expert_comptable.declencheurs = [];
  schema.tables.liens_cabinet.declencheurs = [];
  const horloge = horlogeDeTest();
  const moteur = creerMoteur(base, horloge, [...TABLES_DU_MODULE_1, 'liens_cabinet', 'comptes_expert_comptable'], schema);
  const ids = moteur.transaction((tx) => {
    const societe = tx.inserer('societes', { siren: '100000001', type_activite: 'entreprise' });
    const cabinet = tx.inserer('societes', { siren: '100000003', type_activite: 'cabinet' });
    const expert = tx.inserer('users', { societe_id: societe.id, role_societe: 'expert_comptable', name: 'Élise Comptable', password: 'h', email: 'elise@exemple.fr' });
    const lien = tx.inserer('liens_cabinet', {
      uuid: '00000000-0000-4000-8000-000000000001', societe_id: societe.id, cabinet_id: cabinet.id, origine: 'declaration', etat: 'declare', demande_le: tx.maintenant(),
    });
    tx.inserer('comptes_expert_comptable', { societe_id: societe.id, lien_id: lien.id, user_id: expert.id });
    return { expert: expert.id, lien: lien.id };
  }).resultat;
  moteur.transaction((tx) => tx.modifier('users', ids.expert, { name: 'Élise Comptable-Martin' }));
  moteur.transaction((tx) => tx.modifier('liens_cabinet', ids.lien, { etat: 'actif' }));
  assert.throws(() => moteur.transaction((tx) => tx.modifier('users', ids.expert, { name: 'Élise' })), refus('users_expert_comptable_de_sa_declaration', 'declaration_plus_en_attente'));
  moteur.transaction((tx) => tx.modifier('users', ids.expert, { statut: 'retire', numero_des_sessions: 1 }));
});

test('journal_audit_auteur_de_la_societe_ou_de_son_cabinet : un compte du cabinet que liens_cabinet lie à la société signe son journal, pas un autre', () => {
  const base = chargerLaBase();
  const schema = JSON.parse(JSON.stringify(base.SCHEMA));
  schema.tables.liens_cabinet.declencheurs = [];
  const horloge = horlogeDeTest();
  const moteur = creerMoteur(base, horloge, [...TABLES_DU_MODULE_1, 'liens_cabinet'], schema);
  const ids = ecrireLeMonde(moteur);
  let sequence = 2;
  const signer = (societe, auteur) => moteur.transaction((tx) => {
    sequence += 1;
    return tx.inserer('journal_audit', {
      societe_id: societe, etablissement_id: null, categorie: 'acces', sequence, origine: 'cabinet', auteur_id: auteur, action: 'connexion',
      cle_id: 'journal-1', empreinte: empreinte(90 + sequence), created_at: horloge.instant,
    });
  });
  const lier = (societe, uuid) => moteur.transaction((tx) => tx.inserer('liens_cabinet', {
    uuid, societe_id: societe, cabinet_id: ids.C, origine: 'invitation', etat: 'actif', demande_le: tx.maintenant(), actif_depuis: tx.maintenant(),
  }));
  const refusAuteur = refus('journal_audit_auteur_de_la_societe_ou_de_son_cabinet', 'auteur_hors_de_la_societe', 'journal_audit');
  assert.throws(() => signer(ids.A, ids.mcC), refusAuteur, 'sans lien, le membre du cabinet ne signe pas le journal de A');
  sequence -= 1;
  lier(ids.B, '00000000-0000-4000-8000-0000000000b1');
  assert.throws(() => signer(ids.A, ids.mcC), refusAuteur, 'le lien du cabinet avec B n\'ouvre pas le journal de A');
  sequence -= 1;
  lier(ids.A, '00000000-0000-4000-8000-0000000000a1');
  assert.equal(signer(ids.A, ids.mcC).resultat.auteur_id, ids.mcC, 'lié à A, le membre du cabinet signe le journal de A');
  assert.throws(() => signer(ids.A, ids.pB), refusAuteur, 'le propriétaire de B ne signe jamais le journal de A');
});
