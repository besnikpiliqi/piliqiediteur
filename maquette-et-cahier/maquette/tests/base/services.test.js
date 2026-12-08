/* Les services simulés (plan, 1.11 ; base/services-simules.js) : le répertoire Sirene de l'INSEE, lu par
   etablissement.creer au SIRET saisi. Ses entrées se contrôlent au chargement de la page (une entrée mal formée arrête
   la page, ErreurTechnique, motif services) ; il rend l'entrée d'un SIRET, ou null, et la liste des établissements
   actifs d'un SIREN ; les écrans n'en lisent que cette liste. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { chargerLaPage } = require('./charger.js');
const { REPERTOIRE, REPERTOIRE_DU_MONDE, siretAvecCle } = require('./plateau.js');
const { SIRENS } = require('./contexte.js');

/** Une entrée valide d'un SIRET de A hors du monde (NIC 0098), en diffusion, que chaque cas abîme d'un seul point. */
const SIRET_D_ESSAI = siretAvecCle(`${SIRENS.A}0098`);
const ENTREE_VALIDE = Object.freeze({
  enseigne: 'ESSAI', adresse: '1 rue de l\'Essai', complement_adresse: null, code_postal: '69001', code_commune: '69381', ville: 'Lyon',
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
});

test('répertoire Sirene simulé : un état hors de la liste arrête le chargement ; actif et fermé se chargent', () => {
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, etat: 'cesse' }), /état inconnu : cesse/u);
  verifierLeRefusAuChargement(essai({ ...ENTREE_VALIDE, etat: 'ACTIF' }), /état inconnu : ACTIF/u);
  for (const etat of ['actif', 'ferme']) {
    const page = chargerLaPage({ repertoire: [essai({ ...ENTREE_VALIDE, etat })] });
    assert.equal(page.Services.insee.etablissement(SIRET_D_ESSAI).etat, etat);
  }
});

test('répertoire Sirene simulé : en diffusion partielle, une entrée qui donne l\'enseigne, la voie, le complément ou le code postal arrête le chargement', () => {
  const partielle = { ...ENTREE_VALIDE, enseigne: null, adresse: null, complement_adresse: null, code_postal: null, diffusion_partielle: true };
  for (const [champ, valeur] of [['enseigne', 'ESSAI'], ['adresse', '1 rue de l\'Essai'], ['complement_adresse', 'Bâtiment B'], ['code_postal', '69001']]) {
    verifierLeRefusAuChargement(essai({ ...partielle, [champ]: valeur }), /en diffusion partielle, le répertoire ne diffuse pas/u);
  }
  const page = chargerLaPage({ repertoire: [essai(partielle)] });
  const entree = page.Services.insee.etablissement(SIRET_D_ESSAI);
  assert.deepEqual([entree.code_commune, entree.ville, entree.code_activite, entree.diffusion_partielle], ['69381', 'Lyon', '47.25Z', true]);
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
    siret: REPERTOIRE.A3, enseigne: 'CAVE DU MONDE', adresse: '5 place des Terreaux', complement_adresse: null, code_postal: '69001', code_commune: '69381', ville: 'Lyon',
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

test('répertoire Sirene simulé : les écrans n\'en lisent que la liste des établissements actifs d\'un SIREN', () => {
  const page = chargerLaPage({ repertoire: REPERTOIRE_DU_MONDE });
  assert.deepEqual(Object.keys(page.SERVICES_DES_ECRANS), ['insee']);
  assert.deepEqual(Object.keys(page.SERVICES_DES_ECRANS.insee), ['etablissements']);
  assert.equal(Object.isFrozen(page.SERVICES_DES_ECRANS) && Object.isFrozen(page.SERVICES_DES_ECRANS.insee), true);
  assert.equal(page.SERVICES_DES_ECRANS.insee.etablissements, page.Services.insee.etablissements);
});
