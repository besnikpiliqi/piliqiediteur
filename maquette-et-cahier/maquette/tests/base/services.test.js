/* Les services simulés (plan, 1.11 ; base/services-simules.js) : le répertoire Sirene de l'INSEE, lu par
   etablissement.creer au SIRET saisi et par etablissement.rouvrir au SIRET de l'établissement. Ses entrées se
   contrôlent au chargement de la page (une entrée mal formée arrête la page, ErreurTechnique, motif services) ; il rend
   l'entrée d'un SIRET, ou null, et la liste des établissements actifs d'un SIREN, et compte ses lectures ; en
   diffusion partielle, il cache la voie, le complément et le code postal, et l'enseigne et le nom commercial d'un
   entrepreneur individuel (catégorie juridique 1000) et d'une unité de catégorie 2, seulement
   (insee.fr/fr/information/7456564). Les écrans n'en lisent que la liste des
   établissements de la société de leur session, sans argument, et seulement pour le compte qui peut créer un
   établissement. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { chargerLaPage } = require('./charger.js');
const { REPERTOIRE, REPERTOIRE_DU_MONDE, SESSIONS, siretAvecCle, simple, ouvrirUnePage } = require('./plateau.js');
const { SIRENS } = require('./contexte.js');

/** Une entrée valide d'un SIRET de A hors du monde (NIC 0098), en diffusion, que chaque cas abîme d'un seul point. */
const SIRET_D_ESSAI = siretAvecCle(`${SIRENS.A}0098`);
const ENTREE_VALIDE = Object.freeze({
  categorie_juridique: '5710', enseigne: 'ESSAI', nom_commercial: 'ESSAI COMMERCIAL', adresse: '1 rue de l\'Essai', complement_adresse: null, code_postal: '69001', code_commune: '69381', ville: 'Lyon',
  code_activite: '47.25Z', nomenclature_activite: 'naf_rev2', etat: 'actif', diffusion_partielle: false,
});
const essai = (repertoire, valeur = SIRET_D_ESSAI) => ({ valeur, usage: 'essai du répertoire Sirene simulé', repertoire });

/**
 * Le chargement de la page avec cette entrée en plus (après le répertoire du monde des tests, avec { monde: true })
 * s'arrête sur une ErreurTechnique de motif services, au détail attendu.
 */
function verifierLeRefusAuChargement(numero, detail, { monde = false } = {}) {
  assert.throws(() => chargerLaPage({ repertoire: [...(monde ? REPERTOIRE_DU_MONDE : []), numero] }), (erreur) => {
    assert.equal(erreur.name, 'ErreurTechnique');
    assert.equal(erreur.detail.motif, 'services');
    assert.match(erreur.message, detail);
    return true;
  });
}

test('répertoire Sirene simulé : la page se charge avec le répertoire des données fictives et celui du monde des tests', () => {
  const page = chargerLaPage({ repertoire: REPERTOIRE_DU_MONDE });
  assert.equal(page.Services.insee.etablissement(REPERTOIRE.A3).siret, REPERTOIRE.A3);
  assert.equal(page.Services.insee.etablissement(siretAvecCle(`${SIRENS.A}0003`)).siret, REPERTOIRE.A3);
});

test('répertoire Sirene simulé : une entrée dont le code d\'activité n\'a pas sa nomenclature, ou dont la nomenclature est inconnue, arrête le chargement', () => {
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, nomenclature_activite: null }), /un code d'activité va avec sa nomenclature/u);
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, code_activite: null }), /un code d'activité va avec sa nomenclature/u);
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, nomenclature_activite: 'naf_rev1' }), /un code d'activité va avec sa nomenclature/u);
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, nomenclature_activite: 'NAF_REV2' }), /un code d'activité va avec sa nomenclature/u);
  const sansActivite = chargerLaPage({ repertoire: [essai({ ...ENTREE_VALIDE, code_activite: null, nomenclature_activite: null })] });
  assert.deepEqual([sansActivite.Services.insee.etablissement(SIRET_D_ESSAI).code_activite, sansActivite.Services.insee.etablissement(SIRET_D_ESSAI).nomenclature_activite], [null, null]);
  const naf2025 = chargerLaPage({ repertoire: [essai({ ...ENTREE_VALIDE, code_activite: '47.71Y', nomenclature_activite: 'naf_2025' })] });
  assert.equal(naf2025.Services.insee.etablissement(SIRET_D_ESSAI).nomenclature_activite, 'naf_2025');
});

test('répertoire Sirene simulé : une entrée sans son SIRET de 14 chiffres, sans entrée, avec un champ en moins ou en plus, ou d\'un mauvais type, arrête le chargement', () => {
  verifierLeRefusAuChargement(essai(ENTREE_VALIDE, SIRET_D_ESSAI.slice(0, 13)), /un SIRET a 14 chiffres/u);
  verifierLeRefusAuChargement(essai(ENTREE_VALIDE, 12345678901234), /un SIRET a 14 chiffres/u);
  verifierLeRefusAuChargement(essai(null), /sans entrée au répertoire/u);
  verifierLeRefusAuChargement(essai([]), /sans entrée au répertoire/u);
  const { ville, ...sansVille } = ENTREE_VALIDE;
  assert.equal(ville, 'Lyon');
  verifierLeRefusAuChargement(essai(sansVille), /les champs sont/u);
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, territoire: 'metropole' }), /les champs sont/u);
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, code_postal: 69001 }), /code_postal est un texte ou null/u);
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, diffusion_partielle: 'non' }), /diffusion_partielle est un booléen/u);
  const { categorie_juridique: categorie, ...sansCategorie } = ENTREE_VALIDE;
  assert.equal(categorie, '5710');
  verifierLeRefusAuChargement(essai(sansCategorie), /les champs sont/u);
  for (const valeur of [5710, '571', '57100', 'SAS1', null]) {
    verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, categorie_juridique: valeur }), /categorie_juridique a quatre chiffres/u);
  }
});

test('répertoire Sirene simulé : tous les SIRET d\'un SIREN ont la catégorie juridique de leur unité légale ; une autre arrête le chargement', () => {
  const autre = siretAvecCle(`${SIRENS.A}0097`);
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, categorie_juridique: '1000' }), new RegExp(`${SIRET_D_ESSAI} : une autre catégorie juridique que les autres SIRET du SIREN ${SIRENS.A}`, 'u'), { monde: true });
  assert.throws(() => chargerLaPage({ repertoire: [essai(ENTREE_VALIDE), essai({ ...ENTREE_VALIDE, categorie_juridique: '5499' }, autre)] }), /une autre catégorie juridique/u);
  const page = chargerLaPage({ repertoire: [essai(ENTREE_VALIDE), essai(ENTREE_VALIDE, autre)] });
  assert.deepEqual([page.Services.insee.etablissement(SIRET_D_ESSAI).categorie_juridique, page.Services.insee.etablissement(autre).categorie_juridique], ['5710', '5710']);
});

test('répertoire Sirene simulé : la catégorie juridique de chaque SIRET des données fictives est celle de sa société', () => {
  const page = chargerLaPage();
  const societes = page.FICTIF.generer('2027-12-03', page.FICTIF.SECRET_DE_REFERENCE).find(([table]) => table === 'societes')[1];
  assert.ok(societes.length > 0);
  for (const societe of societes) {
    const entrees = page.Services.insee.etablissements(societe.siren);
    assert.ok(entrees.length > 0, societe.siren);
    entrees.forEach((entree) => assert.equal(entree.categorie_juridique, societe.categorie_juridique_insee, `${entree.siret} : catégorie de ${societe.raison_sociale}`));
  }
});

test('répertoire Sirene simulé : un état hors de la liste arrête le chargement ; actif et fermé se chargent', () => {
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, etat: 'cesse' }), /état inconnu : cesse/u);
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, etat: 'ACTIF' }), /état inconnu : ACTIF/u);
  for (const etat of ['actif', 'ferme']) {
    const page = chargerLaPage({ repertoire: [essai({ ...ENTREE_VALIDE, etat })] });
    assert.equal(page.Services.insee.etablissement(SIRET_D_ESSAI).etat, etat);
  }
});

/**
 * Les catégories juridiques que la diffusion partielle traite comme un entrepreneur individuel (l'enseigne et le nom
 * commercial cachés aussi) : 1000, et toute la catégorie 2 (indivision, société créée de fait, société en participation,
 * fiducie, paroisse hors zone concordataire, autre groupement de droit privé non doté de la personnalité morale) ;
 * insee.fr/fr/information/7456564 : « le droit d'opposition s'applique de la même façon que pour les entreprises
 * individuelles ». Les autres, de part et d'autre (une personne morale), gardent l'enseigne et le nom commercial.
 */
const CATEGORIES_SANS_LE_NOM = Object.freeze(['1000', '2110', '2120', '2210', '2220', '2310', '2320', '2385', '2400', '2700', '2900']);
const CATEGORIES_AVEC_LE_NOM = Object.freeze(['3110', '3120', '4110', '5499', '5710', '6540', '7210', '8110', '9220', '9900']);

test('répertoire Sirene simulé : en diffusion partielle, une entrée qui donne la voie, le complément ou le code postal, ou l\'enseigne ou le nom commercial d\'un entrepreneur individuel ou d\'une unité de catégorie 2, ou qui ne donne pas la commune, arrête le chargement ; l\'enseigne et le nom commercial d\'une personne morale restent diffusés', () => {
  const partielle = { ...ENTREE_VALIDE, adresse: null, complement_adresse: null, code_postal: null, diffusion_partielle: true };
  for (const categorie of CATEGORIES_SANS_LE_NOM) {
    const personne = { ...partielle, categorie_juridique: categorie, enseigne: null, nom_commercial: null };
    for (const [champ, valeur] of [['adresse', '1 rue de l\'Essai'], ['complement_adresse', 'Bâtiment B'], ['code_postal', '69001']]) {
      verifierLeRefusAuChargement(essai({ ...personne, [champ]: valeur }), /en diffusion partielle, le répertoire ne diffuse pas enseigne, nom_commercial, adresse, complement_adresse, code_postal$/u);
    }
    verifierLeRefusAuChargement(essai({ ...personne, enseigne: 'ESSAI' }), /en diffusion partielle, le répertoire ne diffuse pas enseigne, nom_commercial/u);
    verifierLeRefusAuChargement(essai({ ...personne, nom_commercial: 'ESSAI COMMERCIAL' }), /en diffusion partielle, le répertoire ne diffuse pas enseigne, nom_commercial/u);
    verifierLeRefusAuChargement(essai({ ...personne, code_commune: null }), /en diffusion partielle, le répertoire diffuse la commune/u);
    const cachee = chargerLaPage({ repertoire: [essai(personne)] }).Services.insee.etablissement(SIRET_D_ESSAI);
    assert.deepEqual([cachee.categorie_juridique, cachee.enseigne, cachee.nom_commercial, cachee.adresse, cachee.code_postal, cachee.code_commune, cachee.code_activite, cachee.diffusion_partielle],
      [categorie, null, null, null, null, '69381', '47.25Z', true], categorie);
    const enDiffusion = chargerLaPage({ repertoire: [essai({ ...ENTREE_VALIDE, categorie_juridique: categorie })] }).Services.insee.etablissement(SIRET_D_ESSAI);
    assert.deepEqual([enDiffusion.enseigne, enDiffusion.nom_commercial, enDiffusion.adresse, enDiffusion.code_postal], ['ESSAI', 'ESSAI COMMERCIAL', '1 rue de l\'Essai', '69001'],
      `${categorie} : hors diffusion partielle, tout est diffusé`);
  }
  for (const categorie of CATEGORIES_AVEC_LE_NOM) {
    const morale = { ...partielle, categorie_juridique: categorie };
    for (const [champ, valeur] of [['adresse', '1 rue de l\'Essai'], ['complement_adresse', 'Bâtiment B'], ['code_postal', '69001']]) {
      verifierLeRefusAuChargement(essai({ ...morale, [champ]: valeur }), /en diffusion partielle, le répertoire ne diffuse pas adresse, complement_adresse, code_postal$/u);
    }
    verifierLeRefusAuChargement(essai({ ...morale, code_commune: null }), /en diffusion partielle, le répertoire diffuse la commune/u);
    const lue = chargerLaPage({ repertoire: [essai(morale)] }).Services.insee.etablissement(SIRET_D_ESSAI);
    assert.deepEqual([lue.categorie_juridique, lue.enseigne, lue.nom_commercial, lue.adresse, lue.code_postal, lue.code_commune, lue.ville, lue.code_activite, lue.diffusion_partielle],
      [categorie, 'ESSAI', 'ESSAI COMMERCIAL', null, null, '69381', 'Lyon', '47.25Z', true], categorie);
  }
  const sansEnseigne = chargerLaPage({ repertoire: [essai({ ...partielle, enseigne: null, nom_commercial: null })] }).Services.insee.etablissement(SIRET_D_ESSAI);
  assert.deepEqual([sansEnseigne.enseigne, sansEnseigne.nom_commercial], [null, null], 'une personne morale sans enseigne ni nom commercial n\'en a pas au répertoire');
});

test('répertoire Sirene simulé : dans les données fictives, l\'établissement en diffusion partielle d\'une personne morale garde son enseigne ; celui d\'une unité de catégorie 2 ne diffuse ni son enseigne ni son nom commercial', () => {
  const page = chargerLaPage();
  const partielles = page.NUMEROS_FICTIFS.siret.filter((numero) => numero.repertoire.diffusion_partielle);
  assert.ok(partielles.length > 0);
  partielles.forEach((numero) => {
    const entree = page.Services.insee.etablissement(numero.valeur);
    assert.deepEqual([entree.adresse, entree.complement_adresse, entree.code_postal], [null, null, null], numero.valeur);
    assert.notEqual(entree.code_commune, null, numero.valeur);
    const sansLeNom = CATEGORIES_SANS_LE_NOM.includes(entree.categorie_juridique);
    assert.ok(sansLeNom || CATEGORIES_AVEC_LE_NOM.includes(entree.categorie_juridique), `${numero.valeur} : catégorie ${entree.categorie_juridique} rangée dans ce test`);
    assert.equal(entree.enseigne === null, sansLeNom, `${numero.valeur} : l'enseigne n'est cachée que pour un entrepreneur individuel ou une unité de catégorie 2`);
    if (sansLeNom) {
      assert.equal(entree.nom_commercial, null, `${numero.valeur} : le nom commercial est caché`);
    }
  });
  const categorie2 = partielles.map((numero) => page.Services.insee.etablissement(numero.valeur)).filter((entree) => entree.categorie_juridique.startsWith('2'));
  assert.deepEqual(simple(categorie2.map((entree) => [entree.siret, entree.categorie_juridique, entree.enseigne, entree.nom_commercial, entree.etat])),
    [['00102938800012', '2110', null, null, 'actif']], 'une unité fictive de catégorie 2 en diffusion partielle');
});

test('répertoire Sirene simulé : un SIRET en deux entrées arrête le chargement', () => {
  verifierLeRefusAuChargement(essai(ENTREE_VALIDE, REPERTOIRE.A3), /deux entrées/u, { monde: true });
  assert.throws(() => chargerLaPage({ repertoire: [essai(ENTREE_VALIDE), essai({ ...ENTREE_VALIDE, etat: 'ferme' })] }), (erreur) => {
    assert.deepEqual([erreur.name, erreur.detail.motif], ['ErreurTechnique', 'services']);
    assert.match(erreur.message, new RegExp(`${SIRET_D_ESSAI} : deux entrées`, 'u'));
    return true;
  });
});

test('répertoire Sirene simulé : etablissement(siret) rend l\'entrée gelée d\'un SIRET connu, null pour un SIRET inconnu ou une autre valeur', () => {
  const page = chargerLaPage({ repertoire: REPERTOIRE_DU_MONDE });
  const { insee } = page.Services;
  const entree = insee.etablissement(REPERTOIRE.A3);
  assert.equal(Object.isFrozen(entree), true);
  assert.deepEqual({ ...entree }, {
    siret: REPERTOIRE.A3, categorie_juridique: '5710', enseigne: 'CAVE DU MONDE', nom_commercial: null, adresse: '5 place des Terreaux', complement_adresse: null, code_postal: '69001', code_commune: '69381', ville: 'Lyon',
    code_activite: '47.25Z', nomenclature_activite: 'naf_rev2', etat: 'actif', diffusion_partielle: false,
  });
  assert.equal(insee.etablissement(REPERTOIRE.ferme).etat, 'ferme');
  for (const valeur of [REPERTOIRE.inconnu, `${REPERTOIRE.A3.slice(0, 3)} ${REPERTOIRE.A3.slice(3)}`, REPERTOIRE.A3.slice(0, 13), null, undefined, Number(REPERTOIRE.A3), {}]) {
    assert.equal(insee.etablissement(valeur), null, String(valeur));
  }
});

test('répertoire Sirene simulé : etablissements(siren) rend les seuls établissements actifs du SIREN, diffusion partielle comprise, dans l\'ordre de leur SIRET', () => {
  const page = chargerLaPage({ repertoire: REPERTOIRE_DU_MONDE });
  const { insee } = page.Services;
  const liste = insee.etablissements(SIRENS.A);
  assert.equal(Object.isFrozen(liste), true);
  const sirets = [...liste.map((entree) => entree.siret)];
  assert.deepEqual(sirets, [...sirets].sort());
  assert.equal(liste.every((entree) => entree.siret.startsWith(SIRENS.A) && entree.etat === 'actif'), true);
  assert.equal(sirets.includes(REPERTOIRE.ferme), false, 'un établissement fermé au répertoire n\'est pas dans la liste');
  assert.equal(sirets.includes(REPERTOIRE.partielle), true, 'un établissement en diffusion partielle est dans la liste');
  assert.equal(sirets.includes(REPERTOIRE.A3), true);
  assert.equal(liste.some((entree) => !entree.siret.startsWith(SIRENS.A)), false);
  for (const valeur of [SIRENS.A.slice(0, 8), `${SIRENS.A}0`, Number(SIRENS.A), null, undefined]) {
    assert.deepEqual([...insee.etablissements(valeur)], [], String(valeur));
  }
});

test('répertoire Sirene simulé : lectures() compte chaque lecture du répertoire, par etablissement(siret) comme par etablissements(siren)', () => {
  const page = chargerLaPage({ repertoire: REPERTOIRE_DU_MONDE });
  const { insee } = page.Services;
  assert.equal(insee.lectures(), 0, 'le chargement ne lit rien');
  insee.etablissement(REPERTOIRE.A3);
  insee.etablissement(REPERTOIRE.inconnu);
  insee.etablissement(null);
  assert.equal(insee.lectures(), 3);
  insee.etablissements(SIRENS.A);
  insee.etablissements('pas un SIREN');
  assert.equal(insee.lectures(), 5);
});

test('répertoire Sirene simulé : la panne (le répertoire muet) n\'est permise qu\'en mode test ; muet, chaque lecture compte et lève une ErreurTechnique de motif service_muet ; il répond de nouveau ensuite', () => {
  const page = chargerLaPage({ repertoire: REPERTOIRE_DU_MONDE });
  const { insee } = page.Services;
  for (const etat of [true, false]) {
    assert.throws(() => insee.panne(etat), (erreur) => {
      assert.deepEqual([erreur.name, erreur.detail.motif], ['ErreurTechnique', 'services']);
      assert.match(erreur.message, /la panne n'est permise qu'en mode test/u);
      return true;
    }, 'hors du mode test, la panne est refusée');
  }
  assert.equal(insee.etablissement(REPERTOIRE.A3).siret, REPERTOIRE.A3, 'hors du mode test, le répertoire répond');
  page.Services.autoriserLeModeTest();
  for (const etat of ['oui', 1, null, undefined]) {
    assert.throws(() => insee.panne(etat), /la panne reçoit true ou false/u);
  }
  insee.panne(true);
  const avant = insee.lectures();
  for (const lecture of [() => insee.etablissement(REPERTOIRE.A3), () => insee.etablissement(REPERTOIRE.inconnu), () => insee.etablissements(SIRENS.A)]) {
    assert.throws(lecture, (erreur) => {
      assert.deepEqual([erreur.name, erreur.detail.motif], ['ErreurTechnique', 'service_muet']);
      return true;
    });
  }
  assert.equal(insee.lectures() - avant, 3, 'muet, chaque lecture compte');
  insee.panne(false);
  assert.equal(insee.etablissement(REPERTOIRE.A3).siret, REPERTOIRE.A3, 'la panne finie, il répond');
  assert.ok(insee.etablissements(SIRENS.A).length > 0);
});

test('répertoire Sirene simulé : muet, la façade des écrans rend une liste vide, sans erreur, au compte qui peut créer un établissement', async () => {
  const plateau = await ouvrirUnePage({ session: 'P@societe' });
  const { page } = plateau;
  const sirets = (liste) => simple(liste).map((entree) => entree.siret);
  const enService = sirets(page.SERVICES_DES_ECRANS.insee.etablissements());
  assert.ok(enService.length > 0);
  page.Services.autoriserLeModeTest();
  page.Services.insee.panne(true);
  const muette = page.SERVICES_DES_ECRANS.insee.etablissements();
  assert.deepEqual(sirets(muette), []);
  assert.equal(Object.isFrozen(muette), true);
  page.Services.insee.panne(false);
  assert.deepEqual(sirets(page.SERVICES_DES_ECRANS.insee.etablissements()), enService, 'la panne finie, la liste revient');
});

test('répertoire Sirene simulé : les écrans n\'en lisent que la liste des établissements actifs du SIREN de la société de leur session, sans argument, au seul compte qui peut créer un établissement', async () => {
  const plateau = await ouvrirUnePage();
  const { page } = plateau;
  const facade = page.SERVICES_DES_ECRANS;
  assert.deepEqual(Object.keys(facade), ['insee']);
  assert.deepEqual(Object.keys(facade.insee), ['etablissements']);
  assert.equal(Object.isFrozen(facade) && Object.isFrozen(facade.insee), true);
  assert.notEqual(facade.insee.etablissements, page.Services.insee.etablissements, 'la façade ne donne pas la fonction du service');
  const sirets = (liste) => simple(liste).map((entree) => entree.siret);
  const attendues = {};
  for (const type of Object.keys(SESSIONS)) {
    plateau.connecter(type);
    const session = page.__base.session.courante();
    const peutCreer = page.Autorisations.gestesDeLaSociete().includes('etablissement.creer');
    const societe = session.user_id === null ? null : plateau.moteur().un('societes', session.societe_id);
    const attendue = peutCreer ? sirets(page.Services.insee.etablissements(societe.siren)) : [];
    attendues[type] = sirets(facade.insee.etablissements());
    assert.deepEqual(attendues[type], attendue, type);
    assert.equal(Object.isFrozen(facade.insee.etablissements()), true, type);
    for (const argument of [SIRENS.A, SIRENS.B, societe === null ? SIRENS.C : societe.siren, undefined]) {
      assert.deepEqual(sirets(facade.insee.etablissements(argument)), [], `${type} : un argument ne donne rien`);
    }
  }
  assert.ok(attendues['P@societe'].length > 0 && attendues['P@societe'].every((siret) => siret.startsWith(SIRENS.A)), 'le propriétaire de A lit les établissements de A');
  assert.deepEqual(attendues['P@societe'], sirets(page.Services.insee.etablissements(SIRENS.A)));
  assert.ok(attendues['PV@societe'].length > 0 && attendues['PV@societe'].every((siret) => siret.startsWith(SIRENS.B)), 'celui de B, ceux de B seulement');
  for (const type of ['public', 'P@A1', 'R@A1', 'V@A1', 'O@A1', 'V2@A2', 'VB@B1', 'AS@societe', 'EC@societe', 'MC@cabinet', 'MC@C1']) {
    assert.deepEqual(attendues[type], [], `${type} : aucune liste (panneau d'un établissement, compte qui ne crée pas d'établissement, ou sans session)`);
  }
});
