/* Données fictives du module 1 (plan, 1.15 et « Module 1 · Socle ») : les lignes des tables du socle.

   - les référentiels des autorisations (lignes de REFERENTIELS) ;
   - neuf sociétés : les sept dossiers de la maquette (0427, 0512, 0388, 0633, 0641, 0655, 0702), la boulangère
     micro-entrepreneuse (« Je vends moi-même ici ») et la société du cabinet, avec son établissement (TA 5) ; ses
     comptes viennent au module 13 ;
   - leurs établissements : ceux de SEED.ETABS, LYN, un pour chacun de 0427, 0512 et 0388 (TA 7.1), un au moins pour
     chacune des six activités, Marigot, Gustavia (fermé temporairement) et Saint-Pierre pour Maison Ferrand ;
   - les comptes des types P, PV, AT, AS, R, V et O de 1.15, leurs identifiants de connexion, affectations et autorisations
     d'après les modèles du référentiel ;
   - un régime de TVA pour chaque société validée qui a un établissement d'un territoire de la TVA ;
   - le journal d'audit chaîné par HMAC (clé publique de la démonstration, comme base/gestes.js), ses têtes et ses
     traces ; quelques notifications.

   Rien n'est tiré au hasard et rien ne lit l'heure réelle : les dates se calculent depuis le jour d'ancrage, les uuid
   viennent de outils.uuid() (tirés du secret du jeu de données, jamais de l'id), les identifiants de connexion neufs
   de Empreinte.sha256 de la graine du compte. Une ligne en cite une autre, hors de ses clés, par son uuid
   (avant_la_nomination, valeurs du journal) ; le journal et les notifications nomment leurs cibles par leur nom
   polymorphe (cahier/2, « Références polymorphes »). Chaque
   SIREN et chaque SIRET passe sa clé par Numeros.* à l'entrée de sa ligne ; tous sont dans numeros-fictifs.json.
   Les lignes se chargent en bloc, sans déclencheurs, à l'ouverture de la page ; tests/base/donnees-fictives.test.js
   les charge par le moteur complet, déclencheurs compris. */
FICTIF.ajouter('m01', (jourAncre, graine, deja, outils) => {
  'use strict';

  const CLE_DU_JOURNAL = 'piliqi-demonstration';
  const CLE_ID_DU_JOURNAL = 'demonstration';
  const DUREES_EN_ANNEES = Object.freeze({ operations: 10, acces: 5 });
  const IDENTIFIANTS_TRIVIAUX = Object.freeze(['12345678', '23456789', '98765432', '87654321', '76543210']);
  const MENTIONS = Object.freeze({
    penalites: 'Pénalités de retard : trois fois le taux d\'intérêt légal.',
    indemnite: 'Indemnité forfaitaire pour frais de recouvrement : 40 €.',
    escompte: 'Pas d\'escompte pour paiement anticipé.',
  });
  const ACTIVITES = Object.freeze(['revente_articles', 'objets_occasion', 'restauration', 'hebergement', 'chantiers', 'location']);
  const CASES_DE_SOCIETE_DE_L_ADMINISTRATEUR_TOUS = Object.freeze([
    'societe.etablissements.gerer', 'societe.responsables.nommer', 'societe.parametres.gerer', 'societe.acces.redonner',
  ]);

  /** Le nom polymorphe de chaque table que le journal et les notifications citent (SCHEMA.nomsPolymorphes). */
  const NOMS_POLYMORPHES = Object.freeze(Object.fromEntries(Object.entries(SCHEMA.nomsPolymorphes).map(([nom, table]) => [table, nom])));

  const instant = (jours, heure) => FICTIF.instantAvant(jourAncre, jours, heure);
  const jour = (jours) => FICTIF.jourAvant(jourAncre, jours);

  /* ---------- Les sociétés ---------- */

  /* age : le nombre de jours depuis la validation de la société ; capital en centimes. */
  const SOCIETES = Object.freeze([
    {
      cle: '0427', siren: '001122332', raison: 'ATELIER MOREL', forme: 'sas', insee: '5710', capital: 2000000, immatriculation: 'RCS Lyon', code: '43.32A',
      adresse: 'ZA des Grands Champs, lot 12', cp: '69800', ville: 'Saint-Priest', representant: 'J. Morel', age: 335, regime: 'reel_normal', rythme: 'mensuel', avecTva: true,
    },
    {
      cle: '0512', siren: '002233443', raison: 'HOTEL DES TILLEULS', forme: 'sarl', insee: '5499', capital: 5000000, immatriculation: 'RCS Dijon', code: '55.10Z',
      adresse: '3 place des Tilleuls', cp: '21200', ville: 'Beaune', representant: 'S. Renaud', age: 300, regime: 'reel_normal', rythme: 'mensuel', avecTva: true,
    },
    {
      cle: '0388', siren: '003344553', raison: 'DR A. K.', forme: 'ei', insee: '1000', capital: null, immatriculation: null, code: '86.21Z',
      adresse: 'Cabinet médical, 14 rue Pasteur', cp: '81000', ville: 'Albi', representant: 'Dr A. K.', age: 320, regime: 'activite_exoneree', rythme: null, avecTva: false,
    },
    {
      cle: '0633', siren: '004459954', raison: 'LEBRUN MOBILE', forme: 'sas', insee: '5710', capital: 1500000, immatriculation: 'RCS Lyon', code: '47.42Z',
      adresse: '48 cours Gambetta', cp: '69003', ville: 'Lyon', representant: 'N. Lebrun', age: 325, regime: 'reel_normal', rythme: 'trimestriel', avecTva: true,
    },
    {
      cle: '0641', siren: '005569900', raison: 'MOBILE EXPRESS', forme: 'sas', insee: '5710', capital: 3000000, immatriculation: 'RCS Paris', code: '47.42Z',
      adresse: '112 rue Oberkampf', cp: '75011', ville: 'Paris', representant: 'S. Haddad', age: 329, regime: 'reel_normal', rythme: 'mensuel', avecTva: true,
    },
    {
      cle: '0655', siren: '006679310', raison: 'TROC MULTIMEDIA', forme: 'sarl', insee: '5499', capital: 800000, immatriculation: 'RCS Nantes', code: '47.79Z',
      adresse: '7 rue Talensac', cp: '44000', ville: 'Nantes', representant: 'J. Masson', age: 303, regime: 'reel_normal', rythme: 'trimestriel', avecTva: true,
    },
    {
      cle: '0702', siren: '007788995', raison: 'MAISON FERRAND', forme: 'sas', insee: '5710', capital: 5000000, immatriculation: 'RCS Lyon', code: '47.29Z',
      adresse: '102 cours Lafayette', cp: '69003', ville: 'Lyon', representant: 'C. Ferrand', age: 331, regime: 'reel_normal', rythme: 'mensuel', avecTva: true,
    },
    {
      cle: 'BOU', siren: '008899007', raison: 'L. MARCHAND, BOULANGERE', forme: 'ei', insee: '1000', capital: null, immatriculation: null, code: '10.71C',
      adresse: '5 rue des Fours', cp: '37000', ville: 'Tours', representant: 'L. Marchand', age: 200, regime: 'franchise_en_base', rythme: null, avecTva: false,
    },
    {
      cle: 'CAB', siren: '009900119', raison: 'CABINET EXEMPLE', forme: 'sas', insee: '5710', capital: 4000000, immatriculation: 'RCS Lyon', code: '69.20Z',
      adresse: '18 rue de la République', cp: '69002', ville: 'Lyon', representant: null, age: 340, regime: null, rythme: null, avecTva: true, type: 'cabinet',
    },
  ]);

  /* ---------- Les établissements ---------- */

  const ETABLISSEMENTS = Object.freeze([
    { soc: '0427', code: 'ATM', nom: 'Atelier Morel · Grands Champs', siret: '00112233200016', adresse: 'ZA des Grands Champs, lot 12', cp: '69800', ville: 'Saint-Priest', terr: 'metropole', pays: 'FR', activite: '43.32A', activites: ['chantiers'], principal: true, email: 'contact@atelier-morel.example', tel: '04 65 71 00 01' },
    { soc: '0512', code: 'HTL', nom: 'Hôtel des Tilleuls', siret: '00223344300015', adresse: '3 place des Tilleuls', cp: '21200', ville: 'Beaune', terr: 'metropole', pays: 'FR', activite: '55.10Z', activites: ['hebergement', 'restauration'], principal: true, email: 'accueil@hotel-des-tilleuls.example', tel: '03 53 01 00 02' },
    { soc: '0388', code: 'DRK', nom: 'Cabinet médical du Dr A. K.', siret: '00334455300015', adresse: 'Cabinet médical, 14 rue Pasteur', cp: '81000', ville: 'Albi', terr: 'metropole', pays: 'FR', activite: '86.21Z', activites: [], principal: true, email: 'secretariat@cabinet-ak.example', tel: '05 36 49 00 03' },
    { soc: '0633', code: 'LYN', nom: 'Lyon 3e · Guillotière', siret: '00445995400014', adresse: '48 cours Gambetta', cp: '69003', ville: 'Lyon', terr: 'metropole', pays: 'FR', activite: '47.42Z', activites: ['revente_articles'], principal: true, email: 'gambetta@lebrun-mobile.example', tel: '04 65 71 00 04' },
    { soc: '0641', code: 'PAR', nom: 'Paris 11e · Oberkampf', siret: '00556990000011', adresse: '112 rue Oberkampf', cp: '75011', ville: 'Paris', terr: 'metropole', pays: 'FR', activite: '47.42Z', activites: ['revente_articles'], principal: true, email: 'oberkampf@mobile-express.example', tel: '01 99 00 00 05' },
    { soc: '0641', code: 'MTR', nom: 'Montreuil · Croix-de-Chavaux', siret: '00556990000029', adresse: '4 place de la Croix-de-Chavaux', cp: '93100', ville: 'Montreuil', terr: 'metropole', pays: 'FR', activite: '47.42Z', activites: ['revente_articles'], principal: false, email: 'montreuil@mobile-express.example', tel: '01 99 00 00 06' },
    { soc: '0641', code: 'VIN', nom: 'Vincennes · Château', siret: '00556990000037', adresse: '18 avenue du Château', cp: '94300', ville: 'Vincennes', terr: 'metropole', pays: 'FR', activite: '47.79Z', activites: ['revente_articles', 'objets_occasion'], principal: false, email: 'vincennes@mobile-express.example', tel: '01 99 00 00 07' },
    { soc: '0655', code: 'NTE', nom: 'Nantes · Talensac', siret: '00667931000018', adresse: '7 rue Talensac', cp: '44000', ville: 'Nantes', terr: 'metropole', pays: 'FR', activite: '47.79Z', activites: ['revente_articles', 'objets_occasion'], principal: true, email: 'talensac@troc-multimedia.example', tel: '02 61 91 00 08' },
    { soc: '0702', code: 'LYO', nom: 'Lyon · Les Halles', siret: '00778899500012', adresse: '102 cours Lafayette', cp: '69003', ville: 'Lyon', terr: 'metropole', pays: 'FR', activite: '47.29Z', activites: ['revente_articles'], principal: true, email: 'halles@maison-ferrand.example', tel: '04 65 71 00 09' },
    { soc: '0702', code: 'FDF', nom: 'Fort-de-France · Martinique', siret: '00778899500020', adresse: '12 rue Victor Hugo', cp: '97200', ville: 'Fort-de-France', terr: 'martinique', pays: 'FR', activite: '47.29Z', activites: ['revente_articles'], principal: false, email: 'fortdefrance@maison-ferrand.example', tel: '05 36 49 00 10' },
    { soc: '0702', code: 'MAR', nom: 'Marigot · Boutique et location de voitures', siret: '00778899500046', adresse: '8 rue de la République', cp: '97150', ville: 'Marigot', terr: 'saint_martin', pays: 'MF', activite: '47.19B', activites: ['revente_articles', 'location'], principal: false, email: 'marigot@maison-ferrand.example', tel: '05 36 49 00 11' },
    { soc: '0702', code: 'GUS', nom: 'Gustavia · Hôtel', siret: '00778899500061', adresse: '12 rue du Roi Oscar II', cp: '97133', ville: 'Gustavia', terr: 'saint_barthelemy', pays: 'BL', activite: '55.10Z', activites: ['hebergement'], principal: false, email: 'gustavia@maison-ferrand.example', tel: '05 36 49 00 12', ferme: 'temporaire' },
    { soc: '0702', code: 'SPM', nom: 'Saint-Pierre · Gîte', siret: '00778899500079', adresse: '4 rue du Docteur Dunan', cp: '97500', ville: 'Saint-Pierre', terr: 'saint_pierre_et_miquelon', pays: 'PM', activite: '55.20Z', activites: ['hebergement'], principal: false, email: 'saintpierre@maison-ferrand.example', tel: '05 36 49 00 13', hebergeur: '9750000000013' },
    { soc: 'BOU', code: 'BOU', nom: 'Boulangerie Marchand', siret: '00889900700010', adresse: '5 rue des Fours', cp: '37000', ville: 'Tours', terr: 'metropole', pays: 'FR', activite: '10.71C', activites: ['revente_articles'], principal: true, email: 'boulangerie@marchand.example', tel: '02 61 91 00 14', vend: true },
    { soc: 'CAB', code: 'CAB', nom: 'Cabinet Exemple · Lyon 2e', siret: '00990011900018', adresse: '18 rue de la République', cp: '69002', ville: 'Lyon', terr: 'metropole', pays: 'FR', activite: '69.20Z', activites: [], principal: true, email: 'contact@cabinet-exemple.example', tel: '04 65 71 00 15' },
  ]);

  /* ---------- Les comptes ---------- */

  /* Chaque compte : cle, soc, nom, role (de société), email, ident (8 chiffres, ou null : tiré de la graine),
     etab (code de son établissement) ou tous (administrateur de tous) ou selection ; roleEtab ; statut ; derniere
     [jours, heure UTC] ou null ; mdpId ; par (clé du compte qui l'a créé) ; nommePar ; avant (état avant la nomination
     d'un administrateur) ; extra (cases ajoutées au modèle) ; casesDeSociete. */
  const COMPTES = Object.freeze([
    { cle: 'jmorel', soc: '0427', nom: 'J. Morel', role: 'proprietaire', email: 'j.morel@atelier-morel.example', ident: null, derniere: [1, '16:20:00'] },
    { cle: 'srenaud', soc: '0512', nom: 'S. Renaud', role: 'proprietaire', email: 's.renaud@hotel-des-tilleuls.example', ident: null, derniere: [1, '17:05:00'] },
    { cle: 'drak', soc: '0388', nom: 'Dr A. K.', role: 'proprietaire', email: 'a.k@cabinet-ak.example', ident: null, derniere: [2, '12:40:00'] },
    { cle: 'nlebrun', soc: '0633', nom: 'N. Lebrun', role: 'proprietaire', email: 'n.lebrun@lebrun-mobile.example', ident: '52048617', derniere: [0, '07:12:00'] },
    { cle: 'ybernard', soc: '0633', nom: 'Y. Bernard', role: 'membre', ident: '78310264', etab: 'LYN', roleEtab: 'responsable', par: 'nlebrun', derniere: [1, '18:05:00'] },
    { cle: 'spetit', soc: '0633', nom: 'S. Petit', role: 'membre', ident: '14692073', etab: 'LYN', roleEtab: 'vendeur', par: 'nlebrun', derniere: [1, '17:47:00'] },
    { cle: 'shaddad', soc: '0641', nom: 'S. Haddad', role: 'proprietaire', email: 's.haddad@mobile-express.example', ident: '48207913', derniere: [0, '07:58:00'] },
    { cle: 'lfontaine', soc: '0641', nom: 'L. Fontaine', role: 'administrateur', email: 'l.fontaine@mobile-express.example', ident: '73019482', tous: true, par: 'shaddad', derniere: [1, '17:20:00'], casesDeSociete: CASES_DE_SOCIETE_DE_L_ADMINISTRATEUR_TOUS },
    { cle: 'hperrin', soc: '0641', nom: 'H. Perrin', role: 'membre', ident: '26581430', etab: 'MTR', roleEtab: 'responsable', par: 'shaddad', derniere: [0, '08:02:00'] },
    { cle: 'tgirard', soc: '0641', nom: 'T. Girard', role: 'membre', ident: '90437215', etab: 'VIN', roleEtab: 'vendeur', par: 'shaddad', derniere: [0, '08:05:00'], extra: ['livre_police.inscrire'] },
    { cle: 'kbenali', soc: '0641', nom: 'K. Benali', role: 'membre', ident: '57360928', etab: 'PAR', roleEtab: 'responsable', par: 'shaddad', nommePar: 'lfontaine', avantRole: 'vendeur', derniere: [1, '09:11:00'] },
    { cle: 'amorin', soc: '0641', nom: 'A. Morin', role: 'membre', ident: '31872064', etab: 'PAR', roleEtab: 'vendeur', par: 'shaddad', mdpId: true, derniere: null },
    { cle: 'rdiallo', soc: '0641', nom: 'R. Diallo', role: 'membre', ident: '84126537', etab: 'MTR', roleEtab: 'vendeur', par: 'shaddad', derniere: [1, '18:31:00'] },
    { cle: 'ecaron', soc: '0641', nom: 'E. Caron', role: 'membre', ident: '62905318', etab: 'VIN', roleEtab: 'observateur', par: 'shaddad', statut: 'suspendu', derniere: [50, '15:40:00'] },
    { cle: 'blemaire', soc: '0641', nom: 'B. Lemaire', role: 'membre', ident: '19573640', etab: 'PAR', roleEtab: 'vendeur', par: 'shaddad', statut: 'retire', derniere: [156, '18:02:00'] },
    { cle: 'jmasson', soc: '0655', nom: 'J. Masson', role: 'proprietaire', email: 'j.masson@troc-multimedia.example', ident: '60471398', derniere: [1, '20:10:00'] },
    { cle: 'cguerin', soc: '0655', nom: 'C. Guérin', role: 'membre', ident: '38926401', etab: 'NTE', roleEtab: 'vendeur', par: 'jmasson', derniere: [1, '18:20:00'] },
    { cle: 'lrobin', soc: '0655', nom: 'L. Robin', role: 'membre', ident: '72150843', etab: 'NTE', roleEtab: 'observateur', par: 'jmasson', mdpId: true, derniere: null },
    { cle: 'cferrand', soc: '0702', nom: 'C. Ferrand', role: 'proprietaire', email: 'c.ferrand@maison-ferrand.example', ident: '35719046', derniere: [0, '06:44:00'] },
    { cle: 'lferrand', soc: '0702', nom: 'L. Ferrand', role: 'administrateur', ident: '80264137', selection: ['FDF'], par: 'cferrand', derniere: [1, '13:05:00'], casesDeSociete: ['societe.acces.redonner'] },
    { cle: 'mjoseph', soc: '0702', nom: 'M. Joseph', role: 'membre', ident: '46091825', etab: 'LYO', roleEtab: 'responsable', par: 'cferrand', derniere: [0, '07:31:00'], extra: ['documents.telecharger'] },
    { cle: 'plucien', soc: '0702', nom: 'P. Lucien', role: 'membre', ident: '23758019', etab: 'FDF', roleEtab: 'responsable', par: 'cferrand', derniere: [1, '16:55:00'] },
    { cle: 'jmarierose', soc: '0702', nom: 'J. Marie-Rose', role: 'membre', ident: '67402981', etab: 'FDF', roleEtab: 'vendeur', par: 'cferrand', derniere: [1, '17:12:00'] },
    { cle: 'droux', soc: '0702', nom: 'D. Roux', role: 'membre', ident: '91836240', etab: 'LYO', roleEtab: 'vendeur', par: 'cferrand', mdpId: true, derniere: [4, '09:02:00'] },
    { cle: 'avidal', soc: '0702', nom: 'A. Vidal', role: 'membre', ident: null, etab: 'LYO', roleEtab: 'observateur', par: 'cferrand', derniere: [2, '14:10:00'] },
    { cle: 'lmarchand', soc: 'BOU', nom: 'L. Marchand', role: 'proprietaire', email: 'l.marchand@boulangerie-marchand.example', ident: null, derniere: [0, '06:55:00'] },
    { cle: 'claire', soc: 'CAB', nom: 'Claire D.', role: 'proprietaire', email: 'claire.d@cabinet-exemple.example', ident: null, derniere: [0, '07:10:00'] },
    { cle: 'paul', soc: 'CAB', nom: 'Paul R.', role: 'membre_cabinet', etab: 'CAB', ident: null, par: 'claire', derniere: [0, '07:20:00'] },
    { cle: 'ines', soc: 'CAB', nom: 'Inès B.', role: 'membre_cabinet', etab: 'CAB', ident: null, par: 'claire', derniere: [0, '07:25:00'] },
    { cle: 'sarah', soc: 'CAB', nom: 'Sarah V.', role: 'membre_cabinet', etab: 'CAB', ident: null, par: 'claire', derniere: [1, '16:40:00'] },
    { cle: 'marc', soc: 'CAB', nom: 'Marc L.', role: 'membre_cabinet', etab: 'CAB', ident: null, par: 'claire', derniere: [1, '15:50:00'] },
  ]);

  /* ---------- Contrôles à l'entrée des numéros ---------- */

  SOCIETES.forEach((societe) => {
    if (!Numeros.sirenValide(societe.siren)) {
      throw new ErreurTechnique(`fictif m01 : SIREN faux ${societe.siren}`, { motif: 'fictif' });
    }
  });
  ETABLISSEMENTS.forEach((etablissement) => {
    const societe = SOCIETES.find((candidate) => candidate.cle === etablissement.soc);
    if (!Numeros.siretValide(etablissement.siret) || !etablissement.siret.startsWith(societe.siren)) {
      throw new ErreurTechnique(`fictif m01 : SIRET faux ${etablissement.siret}`, { motif: 'fictif' });
    }
  });

  /* ---------- Les compteurs ---------- */

  const compteurs = {};
  function prochain(table) {
    if (compteurs[table] === undefined) {
      compteurs[table] = FICTIF.dernierId(deja, table);
    }
    compteurs[table] += 1;
    return compteurs[table];
  }

  const lignes = {
    referentiel_autorisations_etablissement: REFERENTIELS.referentiel_autorisations_etablissement.map((ligne) => ({ ...ligne })),
    referentiel_autorisations_societe: REFERENTIELS.referentiel_autorisations_societe.map((ligne) => ({ ...ligne })),
    societes: [],
    etablissements: [],
    users: [],
    regimes_tva_societe: [],
    identifiants: [],
    sirets_etablissements: [],
    periodes_activite: [],
    affectations: [],
    autorisations_affectations: [],
    autorisations_societe: [],
    sequences_documents: [],
    journal_audit: [],
    tetes_journal_audit: [],
    traces_audit: [],
    notifications: [],
  };

  /* ---------- Sociétés et établissements ---------- */

  const societeId = {};
  SOCIETES.forEach((societe) => {
    const id = prochain('societes');
    societeId[societe.cle] = id;
    lignes.societes.push({
      id,
      uuid: outils.uuid(),
      siren: societe.siren,
      type_activite: societe.type === 'cabinet' ? 'cabinet' : 'entreprise',
      code_activite: societe.code,
      nomenclature_activite: 'naf_rev2',
      raison_sociale: societe.raison,
      forme_juridique: societe.forme,
      societe_commerciale: societe.forme !== 'ei',
      categorie_juridique_insee: societe.insee,
      capital_social: societe.capital,
      immatriculation: societe.immatriculation,
      numero_tva: societe.avecTva ? Numeros.tvaDuSiren(societe.siren) : null,
      siege_adresse: societe.adresse,
      siege_code_postal: societe.cp,
      siege_ville: societe.ville,
      representant_legal: societe.representant,
      mois_fin_exercice: 12,
      validee_le: instant(societe.age),
      created_at: instant(societe.age + 2),
      updated_at: instant(societe.age),
    });
  });

  const etablissementId = {};
  const etablissementDe = {};
  /* Les codes officiels de commune (INSEE) des communes des établissements fictifs. */
  const CODES_DE_COMMUNE = Object.freeze({
    ATM: '69290', HTL: '21054', DRK: '81004', LYN: '69383', PAR: '75111', MTR: '93048', VIN: '94080', NTE: '44109', LYO: '69383',
    FDF: '97209', MAR: '97801', GUS: '97701', SPM: '97502', BOU: '37261', CAB: '69382',
  });
  ETABLISSEMENTS.forEach((etablissement) => {
    const id = prochain('etablissements');
    etablissementId[`${etablissement.soc}:${etablissement.code}`] = id;
    const societe = SOCIETES.find((candidate) => candidate.cle === etablissement.soc);
    const creation = instant(societe.age - 1);
    etablissementDe[etablissement.code] = { id, ...etablissement };
    const ferme = etablissement.ferme !== undefined;
    lignes.etablissements.push({
      id,
      uuid: outils.uuid(),
      societe_id: societeId[etablissement.soc],
      nom: etablissement.nom,
      code: etablissement.code,
      siret: etablissement.siret,
      etablissement_verifie_le: creation,
      adresse: etablissement.adresse,
      code_postal: etablissement.cp,
      code_commune: CODES_DE_COMMUNE[etablissement.code],
      ville: etablissement.ville,
      pays: etablissement.pays,
      territoire: etablissement.terr,
      code_activite: etablissement.activite,
      nomenclature_activite: 'naf_rev2',
      ...Object.fromEntries(ACTIVITES.map((activite) => [activite, etablissement.activites.includes(activite)])),
      proprietaire_vend: etablissement.vend === true,
      numero_enregistrement_hebergeur: etablissement.hebergeur === undefined ? null : etablissement.hebergeur,
      email: etablissement.email,
      telephone: etablissement.tel,
      est_etablissement_principal: etablissement.principal,
      statut: ferme ? 'ferme' : 'actif',
      motif_fermeture: ferme ? etablissement.ferme : null,
      bareme_prix_vente: [],
      delais_relance: [15, 30, 45],
      mention_penalites_retard: MENTIONS.penalites,
      mention_indemnite_recouvrement: MENTIONS.indemnite,
      mention_escompte: MENTIONS.escompte,
      created_at: creation,
      updated_at: creation,
    });
  });

  /* ---------- Les comptes, leurs identifiants et leurs affectations ---------- */

  const motDePasseCommun = Empreinte.motDePasse(FICTIF.MOT_DE_PASSE_DE_DEMONSTRATION);
  const identifiantsPris = new Set(COMPTES.filter((compte) => compte.ident !== null).map((compte) => compte.ident));

  /** L'identifiant d'un compte sans identifiant donné : tiré de la graine du compte, jamais trivial ni déjà pris. */
  function tirerIdentifiant(compte) {
    for (let essai = 0; essai < 1000; essai += 1) {
      const valeur = String(10000000 + (parseInt(Empreinte.sha256(`identifiant:${graine}:${compte.soc}:${compte.cle}:${essai}`).slice(0, 12), 16) % 90000000));
      if (!/^(\d)\1{7}$/u.test(valeur) && !IDENTIFIANTS_TRIVIAUX.includes(valeur) && !identifiantsPris.has(valeur)) {
        identifiantsPris.add(valeur);
        return valeur;
      }
    }
    throw new ErreurTechnique(`fictif m01 : aucun identifiant libre pour ${compte.cle}`, { motif: 'fictif' });
  }

  const compteId = {};
  const compteUuid = {};
  const compteDe = {};
  const affectationId = {};
  COMPTES.forEach((compte) => {
    const societe = SOCIETES.find((candidate) => candidate.cle === compte.soc);
    const id = prochain('users');
    compteId[compte.cle] = id;
    compteUuid[compte.cle] = outils.uuid();
    compteDe[compte.cle] = compte;
    const identifiant = compte.ident === null ? tirerIdentifiant(compte) : compte.ident;
    const creation = instant(societe.age - 1);
    const statut = compte.statut === undefined ? 'actif' : compte.statut;
    const decideParLeProprietaire = statut !== 'actif';
    const proprietaire = COMPTES.find((candidate) => candidate.soc === compte.soc && candidate.role === 'proprietaire');
    lignes.users.push({
      id,
      uuid: compteUuid[compte.cle],
      societe_id: societeId[compte.soc],
      role_societe: compte.role,
      statut,
      statut_change_par: statut === 'actif' ? null : compteId[proprietaire.cle],
      statut_decide_par_le_proprietaire: decideParLeProprietaire,
      name: compte.nom,
      email: compte.email === undefined ? null : compte.email,
      email_verified_at: compte.email !== undefined && compte.role === 'proprietaire' ? creation : null,
      password: compte.mdpId === true ? Empreinte.motDePasse(identifiant) : motDePasseCommun,
      mot_de_passe_est_l_identifiant: compte.mdpId === true,
      cree_par: compte.par === undefined ? null : compteId[compte.par],
      premiere_connexion_le: compte.derniere === null ? null : instant(Math.max(compte.derniere[0], societe.age - 20), '09:30:00'),
      derniere_connexion_le: compte.derniere === null ? null : instant(compte.derniere[0], compte.derniere[1]),
      numero_des_sessions: statut === 'actif' ? 0 : 1,
      created_at: creation,
      updated_at: creation,
    });
    const etablissementDuCompte = compte.etab === undefined ? null : etablissementId[`${compte.soc}:${compte.etab}`];
    lignes.identifiants.push({
      id: prochain('identifiants'),
      identifiant,
      societe_id: societeId[compte.soc],
      user_id: id,
      etablissement_id: etablissementDuCompte,
      created_at: creation,
    });
    compte.identifiantDuCompte = identifiant;
  });

  /* ---------- Les affectations et leurs cases ---------- */

  const referentiel = lignes.referentiel_autorisations_etablissement;
  const articlesDansLaSociete = (soc) => ETABLISSEMENTS.some((etablissement) => etablissement.soc === soc && etablissement.activites.includes('revente_articles'));
  const occasionDansLaSociete = (soc) => ETABLISSEMENTS.some((etablissement) => etablissement.soc === soc && etablissement.activites.includes('objets_occasion'));

  /** Les cases de référentiel qu'un établissement permet : celles des articles seulement avec « Revente d'articles ». */
  function casesPermises(soc, activites) {
    return referentiel.filter((ligne) => {
      if (ligne.cle === 'livre_police.inscrire') {
        return activites === null ? occasionDansLaSociete(soc) : activites.includes('objets_occasion');
      }
      if (ligne.famille === 'articles') {
        return activites === null ? articlesDansLaSociete(soc) : activites.includes('revente_articles');
      }
      return true;
    });
  }

  function ajouterLAffectation(compte, valeurs, cases) {
    const id = prochain('affectations');
    const societe = SOCIETES.find((candidate) => candidate.cle === compte.soc);
    const creation = instant(societe.age - 1);
    lignes.affectations.push({
      id,
      uuid: outils.uuid(),
      societe_id: societeId[compte.soc],
      user_id: compteId[compte.cle],
      etablissement_id: valeurs.etablissement_id,
      role: valeurs.role,
      nomme_par: valeurs.nomme_par === undefined ? null : valeurs.nomme_par,
      avant_la_nomination: valeurs.avant_la_nomination === undefined ? null : valeurs.avant_la_nomination,
      created_at: creation,
      updated_at: creation,
    });
    [...new Set(cases)].sort().forEach((autorisation) => lignes.autorisations_affectations.push({ affectation_id: id, autorisation }));
    affectationId[`${compte.cle}:${valeurs.etablissement_id}`] = id;
    return id;
  }

  COMPTES.forEach((compte) => {
    if (compte.role === 'administrateur') {
      const cibles = compte.tous === true ? [null] : compte.selection.map((code) => etablissementId[`${compte.soc}:${code}`]);
      cibles.forEach((cible) => {
        const activites = cible === null ? null : etablissementDe[compte.selection[cibles.indexOf(cible)]].activites;
        const permises = casesPermises(compte.soc, activites);
        const cases = compte.tous === true
          ? permises.map((ligne) => ligne.cle)
          : permises.filter((ligne) => ligne.modele_vendeur).map((ligne) => ligne.cle).concat(['documents.telecharger', 'parametres.gerer']);
        ajouterLAffectation(compte, { etablissement_id: cible, role: null }, cases);
      });
      (compte.casesDeSociete || []).forEach((autorisation) => {
        lignes.autorisations_societe.push({ societe_id: societeId[compte.soc], user_id: compteId[compte.cle], autorisation });
      });
    } else if (compte.role === 'membre') {
      const etablissement = etablissementDe[compte.etab];
      const permises = casesPermises(compte.soc, etablissement.activites);
      const modele = compte.roleEtab === 'vendeur'
        ? permises.filter((ligne) => ligne.modele_vendeur).map((ligne) => ligne.cle)
        : compte.roleEtab === 'observateur' ? permises.filter((ligne) => ligne.modele_observateur).map((ligne) => ligne.cle) : [];
      const cases = [...modele, ...(compte.extra || [])];
      const nommePar = compte.nommePar === undefined ? (compte.roleEtab === 'responsable' ? compteId[compte.par] : compteId[compte.par]) : compteId[compte.nommePar];
      const avant = compte.avantRole === undefined ? undefined : {
        role: compte.avantRole,
        nomme_par: compteUuid[compte.par],
        autorisations: permises.filter((ligne) => ligne.modele_vendeur).map((ligne) => ligne.cle).sort(),
      };
      ajouterLAffectation(compte, { etablissement_id: etablissement.id, role: compte.roleEtab, nomme_par: nommePar, avant_la_nomination: avant }, cases);
    } else if (compte.role === 'membre_cabinet') {
      ajouterLAffectation(compte, { etablissement_id: etablissementDe[compte.etab].id, role: null }, []);
    }
  });

  /* ---------- Régimes de TVA, SIRET réservés, périodes d'activité, séquences ---------- */

  SOCIETES.forEach((societe) => {
    const proprietaire = COMPTES.find((candidate) => candidate.soc === societe.cle && candidate.role === 'proprietaire');
    const dansLeTerritoireDeLaTva = ETABLISSEMENTS.some((etablissement) => etablissement.soc === societe.cle
      && ['metropole', 'corse', 'guadeloupe', 'martinique', 'reunion'].includes(etablissement.terr));
    if (societe.regime !== null && proprietaire !== undefined && dansLeTerritoireDeLaTva) {
      lignes.regimes_tva_societe.push({
        id: prochain('regimes_tva_societe'),
        societe_id: societeId[societe.cle],
        regime: societe.regime,
        rythme_ca3: societe.rythme,
        option_debits: false,
        date_effet: jour(societe.age),
        motif: null,
        saisi_par: compteId[proprietaire.cle],
        saisi_par_nom: proprietaire.nom,
        created_at: instant(societe.age),
      });
    }
  });

  ETABLISSEMENTS.forEach((etablissement) => {
    const societe = SOCIETES.find((candidate) => candidate.cle === etablissement.soc);
    const id = etablissementId[`${etablissement.soc}:${etablissement.code}`];
    const creation = instant(societe.age - 1);
    lignes.sirets_etablissements.push({
      id: prochain('sirets_etablissements'),
      societe_id: societeId[etablissement.soc],
      etablissement_id: id,
      siret: etablissement.siret,
      reserve_le: creation,
      created_at: creation,
      updated_at: creation,
    });
    const proprietaire = COMPTES.find((candidate) => candidate.soc === etablissement.soc && candidate.role === 'proprietaire');
    const ferme = etablissement.ferme !== undefined;
    lignes.periodes_activite.push({
      id: prochain('periodes_activite'),
      societe_id: societeId[etablissement.soc],
      etablissement_id: id,
      debut: creation,
      fin: ferme ? instant(40) : null,
      motif_fin: ferme ? etablissement.ferme : null,
      ouverte_par: proprietaire === undefined ? null : compteId[proprietaire.cle],
      ouverte_par_nom: proprietaire === undefined ? null : proprietaire.nom,
      fermee_par: ferme ? compteId[proprietaire.cle] : null,
      fermee_par_nom: ferme ? proprietaire.nom : null,
      created_at: creation,
      updated_at: ferme ? instant(40) : creation,
    });
    if (etablissement.activites.includes('revente_articles')) {
      lignes.sequences_documents.push({
        id: prochain('sequences_documents'),
        etablissement_id: id,
        type_document: 'produit',
        period_key: '',
        prefixe: '',
        prochain_numero: 1,
        rembourrage: 6,
        created_at: creation,
        updated_at: creation,
      });
    }
  });

  /* ---------- Le journal d'audit, chaîné comme base/gestes.js ---------- */

  const chaines = new Map();

  function ajouterDesAnnees(valeur, annees) {
    const date = new Date(valeur);
    date.setUTCFullYear(date.getUTCFullYear() + annees);
    return date.toISOString();
  }

  /** Une entrée du journal, dans sa chaîne (société, établissement ou null, catégorie), à `jours` jours avant l'ancrage. */
  function auditer({ soc, etab = null, categorie, action, auteur, cibleType = null, cibleId = null, anciennes = null, nouvelles = null, jours, heure }) {
    const idDeLaSociete = societeId[soc];
    const idDeLEtablissement = etab === null ? null : etablissementId[`${soc}:${etab}`];
    const cle = `${idDeLaSociete}:${idDeLEtablissement}:${categorie}`;
    const tete = chaines.get(cle) || { sequence: 0, empreinte: null, premier: instant(jours, heure), dernier: null };
    const creation = instant(jours, heure);
    const contenu = {
      uuid: outils.uuid(),
      societe_id: idDeLaSociete,
      etablissement_id: idDeLEtablissement,
      categorie,
      sequence: tete.sequence + 1,
      origine: 'membre',
      auteur_id: compteId[auteur.cle],
      auteur_libelle: auteur.nom,
      action,
      cible_type: cibleType === null ? null : NOMS_POLYMORPHES[cibleType],
      cible_id: cibleId,
      anciennes_valeurs: anciennes === null ? null : JSON.parse(Empreinte.json(anciennes)),
      nouvelles_valeurs: nouvelles === null ? null : JSON.parse(Empreinte.json(nouvelles)),
      justification: null,
      operateur: null,
      cle_id: CLE_ID_DU_JOURNAL,
      expire_le: ajouterDesAnnees(creation, DUREES_EN_ANNEES[categorie]),
      created_at: creation,
    };
    const empreinte = Empreinte.hmac(CLE_DU_JOURNAL, `${tete.empreinte === null ? '' : tete.empreinte}\n${Empreinte.json(contenu)}`);
    const id = prochain('journal_audit');
    lignes.journal_audit.push({ id, ...contenu, empreinte });
    chaines.set(cle, { ...tete, sequence: contenu.sequence, empreinte, dernier: creation });
    return id;
  }

  COMPTES.filter((compte) => compte.role === 'proprietaire').forEach((proprietaire) => {
    const societe = SOCIETES.find((candidate) => candidate.cle === proprietaire.soc);
    const premiere = auditer({
      soc: proprietaire.soc, categorie: 'acces', action: 'premiere_connexion', auteur: proprietaire, cibleType: 'users', cibleId: compteId[proprietaire.cle],
      jours: societe.age - 1, heure: '09:30:00',
    });
    ETABLISSEMENTS.filter((etablissement) => etablissement.soc === proprietaire.soc).forEach((etablissement) => {
      auditer({
        soc: proprietaire.soc, etab: etablissement.code, categorie: 'operations', action: 'etablissement_cree', auteur: proprietaire, cibleType: 'etablissements',
        cibleId: etablissementId[`${proprietaire.soc}:${etablissement.code}`], nouvelles: { code: etablissement.code, nom: etablissement.nom },
        jours: societe.age - 1, heure: '10:00:00',
      });
    });
    COMPTES.filter((compte) => compte.soc === proprietaire.soc && compte.par === proprietaire.cle).slice(0, 3).forEach((compte, rang) => {
      auditer({
        soc: proprietaire.soc, etab: compte.etab === undefined ? null : compte.etab, categorie: 'acces', action: 'membre_cree', auteur: proprietaire, cibleType: 'users',
        cibleId: compteId[compte.cle], nouvelles: { role: compte.roleEtab === undefined ? compte.role : compte.roleEtab },
        jours: societe.age - 5 - rang, heure: '11:00:00',
      });
    });
    const connexion = auditer({
      soc: proprietaire.soc, categorie: 'acces', action: 'connexion_depuis_le_bandeau', auteur: proprietaire, cibleType: 'users', cibleId: compteId[proprietaire.cle],
      jours: proprietaire.derniere[0], heure: proprietaire.derniere[1],
    });
    lignes.traces_audit.push({
      entree_audit_id: premiere,
      societe_id: societeId[proprietaire.soc],
      ip: '192.0.2.10',
      agent_utilisateur: 'Navigateur de démonstration',
      expire_le: ajouterDesAnnees(instant(societe.age - 1, '09:30:00'), 1),
      created_at: instant(societe.age - 1, '09:30:00'),
    });
    lignes.traces_audit.push({
      entree_audit_id: connexion,
      societe_id: societeId[proprietaire.soc],
      ip: '192.0.2.11',
      agent_utilisateur: 'Navigateur de démonstration',
      expire_le: ajouterDesAnnees(instant(proprietaire.derniere[0], proprietaire.derniere[1]), 1),
      created_at: instant(proprietaire.derniere[0], proprietaire.derniere[1]),
    });
  });

  [...chaines.entries()].forEach(([cle, tete]) => {
    const [idSociete, idEtablissement, categorie] = cle.split(':');
    lignes.tetes_journal_audit.push({
      id: prochain('tetes_journal_audit'),
      societe_id: Number(idSociete),
      etablissement_id: idEtablissement === 'null' ? null : Number(idEtablissement),
      categorie,
      sequence: tete.sequence,
      empreinte: tete.empreinte,
      created_at: tete.premier,
      updated_at: tete.dernier,
    });
  });

  /* ---------- Les notifications (LP-16) ---------- */

  [
    { destinataire: 'shaddad', evenement: 'premiere_connexion', nom: 'T. Girard', jours: 0, heure: '08:05:00', lue: false },
    { destinataire: 'shaddad', evenement: 'premiere_connexion', nom: 'H. Perrin', jours: 5, heure: '08:30:00', lue: true },
    { destinataire: 'cferrand', evenement: 'premiere_connexion', nom: 'M. Joseph', jours: 0, heure: '07:31:00', lue: false },
  ].forEach((notification) => {
    const creation = instant(notification.jours, notification.heure);
    lignes.notifications.push({
      id: outils.uuid(),
      type: `notification.${notification.evenement}`,
      notifiable_type: NOMS_POLYMORPHES.users,
      notifiable_id: compteId[notification.destinataire],
      data: { cle_message: `notification.${notification.evenement}`, parametres: { nom: notification.nom } },
      read_at: notification.lue ? instant(notification.jours, '09:00:00') : null,
      created_at: creation,
      updated_at: creation,
    });
  });

  return lignes;
});
