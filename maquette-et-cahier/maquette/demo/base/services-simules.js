/* Les services simulés (plan, 1.11) : aucun appel réseau ; chacun rend ce que rendrait le vrai service.
   Au module 1, le répertoire Sirene de l'INSEE seulement, avancé du module 2 pour la création d'un établissement (revue
   du rebranchement, F2) : etablissement.creer lit le SIRET saisi au répertoire avant sa transaction, comme PILIQI
   l'interroge avant la sienne, et en prend l'adresse, la commune, le territoire et le code d'activité.
   - Services.insee.etablissement(siret) : l'entrée du SIRET, ou null s'il est inconnu au répertoire ;
   - Services.insee.etablissements(siren) : les entrées actives du SIREN, dans l'ordre de leur SIRET.
   Le répertoire est celui de fictif/numeros-fictifs.json (constante NUMEROS_FICTIFS) : chaque SIRET de la liste porte
   son entrée (« repertoire ») ; tout autre numéro est inconnu. Une entrée : son SIRET, son enseigne, sa ligne
   d'adresse (adresse, complement_adresse), son code postal, son code officiel de commune et sa ville, son code
   d'activité et sa nomenclature (naf_rev2 ou naf_2025), son état (actif ou ferme) et sa diffusion partielle. En
   diffusion partielle, le répertoire ne diffuse ni l'enseigne, ni la voie, ni le complément, ni le code postal ; la
   commune et le code d'activité restent diffusés (insee.fr, « Diffusion partielle des données »). Les valeurs sont
   celles du répertoire, telles quelles : le geste qui les écrit les contrôle comme une saisie, PILIQI ne faisant pas
   confiance à un service extérieur. Les entrées se lisent une fois, au chargement ; une entrée mal formée arrête la
   page (ErreurTechnique, motif services). Les écrans n'en reçoivent que la liste d'un SIREN (SERVICES_DES_ECRANS,
   build.py). */
const Services = (() => {
  'use strict';

  const ETATS = Object.freeze(['actif', 'ferme']);
  const NOMENCLATURES = Object.freeze(['naf_rev2', 'naf_2025']);
  const CHAMPS_TEXTE = Object.freeze(['enseigne', 'adresse', 'complement_adresse', 'code_postal', 'code_commune', 'ville', 'code_activite', 'nomenclature_activite']);
  const CHAMPS = Object.freeze([...CHAMPS_TEXTE, 'etat', 'diffusion_partielle']);
  const CACHES_EN_DIFFUSION_PARTIELLE = Object.freeze(['enseigne', 'adresse', 'complement_adresse', 'code_postal']);

  /** L'entrée d'un SIRET de la liste, contrôlée et gelée. */
  function entreeDuRepertoire(numero) {
    const siret = numero.valeur;
    const erreur = (detail) => new ErreurTechnique(`répertoire Sirene simulé, ${siret} : ${detail}`, { motif: 'services' });
    if (typeof siret !== 'string' || !/^[0-9]{14}$/u.test(siret)) {
      throw erreur('un SIRET a 14 chiffres');
    }
    const repertoire = numero.repertoire;
    if (repertoire === null || typeof repertoire !== 'object' || Array.isArray(repertoire)) {
      throw erreur('sans entrée au répertoire');
    }
    const cles = Object.keys(repertoire).sort();
    if (cles.join() !== [...CHAMPS].sort().join()) {
      throw erreur(`les champs sont ${CHAMPS.join(', ')}`);
    }
    CHAMPS_TEXTE.forEach((champ) => {
      if (repertoire[champ] !== null && typeof repertoire[champ] !== 'string') {
        throw erreur(`${champ} est un texte ou null`);
      }
    });
    if (!ETATS.includes(repertoire.etat)) {
      throw erreur(`état inconnu : ${repertoire.etat}`);
    }
    if ((repertoire.code_activite === null) !== (repertoire.nomenclature_activite === null)
      || (repertoire.nomenclature_activite !== null && !NOMENCLATURES.includes(repertoire.nomenclature_activite))) {
      throw erreur('un code d\'activité va avec sa nomenclature, naf_rev2 ou naf_2025');
    }
    if (typeof repertoire.diffusion_partielle !== 'boolean') {
      throw erreur('diffusion_partielle est un booléen');
    }
    if (repertoire.diffusion_partielle && CACHES_EN_DIFFUSION_PARTIELLE.some((champ) => repertoire[champ] !== null)) {
      throw erreur(`en diffusion partielle, le répertoire ne diffuse pas ${CACHES_EN_DIFFUSION_PARTIELLE.join(', ')}`);
    }
    return Object.freeze({ siret, ...Object.fromEntries(CHAMPS.map((champ) => [champ, repertoire[champ]])) });
  }

  const REPERTOIRE = new Map();
  NUMEROS_FICTIFS.siret.forEach((numero) => {
    const entree = entreeDuRepertoire(numero);
    if (REPERTOIRE.has(entree.siret)) {
      throw new ErreurTechnique(`répertoire Sirene simulé, ${entree.siret} : deux entrées`, { motif: 'services' });
    }
    REPERTOIRE.set(entree.siret, entree);
  });

  /** L'entrée du répertoire d'un SIRET (14 chiffres), ou null quand il y est inconnu. */
  function etablissement(siret) {
    return typeof siret === 'string' && REPERTOIRE.has(siret) ? REPERTOIRE.get(siret) : null;
  }

  /** Les entrées actives d'un SIREN (9 chiffres), dans l'ordre de leur SIRET ; aucune pour un autre numéro. */
  function etablissements(siren) {
    if (typeof siren !== 'string' || !/^[0-9]{9}$/u.test(siren)) {
      return Object.freeze([]);
    }
    return Object.freeze([...REPERTOIRE.values()]
      .filter((entree) => entree.siret.startsWith(siren) && entree.etat === 'actif')
      .sort((une, autre) => (une.siret < autre.siret ? -1 : 1)));
  }

  return Object.freeze({ insee: Object.freeze({ etablissement, etablissements }) });
})();

/** Ce que les écrans lisent des services : la liste des établissements actifs d'un SIREN, rien d'autre. */
const SERVICES_DES_ECRANS = Object.freeze({ insee: Object.freeze({ etablissements: Services.insee.etablissements }) });
