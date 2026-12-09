/* Les services simulés (plan, 1.11) : aucun appel réseau ; chacun rend ce que rendrait le vrai service.
   Au module 1, le répertoire Sirene de l'INSEE seulement, avancé du module 2 pour la création et la réouverture d'un
   établissement (revue du rebranchement, F2 ; correction du second contrôle, points 3 et 4) : etablissement.creer lit
   le SIRET saisi au répertoire, et etablissement.rouvrir le SIRET de l'établissement, avant leur transaction et après
   leurs contrôles, comme PILIQI l'interroge avant la sienne ; la création en prend l'adresse, la commune, le
   territoire et le code d'activité.
   - Services.insee.etablissement(siret) : l'entrée du SIRET, ou null s'il est inconnu au répertoire ;
   - Services.insee.etablissements(siren) : les entrées actives du SIREN, dans l'ordre de leur SIRET ;
   - Services.insee.lectures() : le nombre de lectures du répertoire depuis le chargement de la page (les deux
     fonctions ci-dessus), que lisent les tests : un geste refusé avant la lecture ne le fait pas avancer ;
   - Services.insee.panne(muet) : en mode test seulement (Services.autoriserLeModeTest, appelé par le démarrage de la
     page en mode test, jamais par la page publique), rend le répertoire muet (true) ou le fait répondre de nouveau
     (false). Muet, chaque lecture compte et lève une ErreurTechnique de motif service_muet, comme une API Sirene qui ne
     répond pas : le geste qui le lisait la rend en refus du catalogue, sans rien écrire.
   Le répertoire est celui de fictif/numeros-fictifs.json (constante NUMEROS_FICTIFS) : chaque SIRET de la liste porte
   son entrée (« repertoire ») ; tout autre numéro est inconnu. Une entrée : son SIRET, la catégorie juridique de son
   unité légale (quatre chiffres, comme la réponse de l'API Sirene pour un SIRET, qui porte les données de son unité
   légale ; la même pour tous les SIRET d'un SIREN), son enseigne, son nom commercial (la dénomination usuelle de
   l'établissement), sa ligne d'adresse (adresse, complement_adresse), son code postal, son code officiel de commune et
   sa ville, son code d'activité et sa nomenclature (naf_rev2 ou naf_2025), son état (actif ou ferme) et sa diffusion
   partielle. En diffusion partielle, le répertoire ne diffuse ni la voie, ni le complément, ni le code postal, et, pour
   un entrepreneur individuel (catégorie juridique 1000) comme pour une unité de la catégorie 2 (groupement de droit
   privé non doté de la personnalité morale : indivision, société créée de fait, société en participation, fiducie…,
   dont « le droit d'opposition s'applique de la même façon que pour les entreprises individuelles »), ni l'enseigne ni
   le nom commercial ; la commune et le code d'activité restent diffusés, et l'enseigne et le nom commercial d'une
   personne morale aussi (insee.fr, « Diffusion partielle des données », https://www.insee.fr/fr/information/7456564 ;
   API Entreprise, « Adresse établissement en open data » : code postal « [ND] » en diffusion partielle). Les valeurs sont celles du
   répertoire, telles quelles : le geste qui les écrit les contrôle comme une saisie, PILIQI ne faisant pas confiance à
   un service extérieur. Les entrées se lisent une fois, au chargement ; une entrée mal formée arrête la page
   (ErreurTechnique, motif services). Les écrans n'en reçoivent que la liste des établissements actifs du SIREN de la
   société de la session (SERVICES_DES_ECRANS, ci-dessous ; build.py). */
const Services = (() => {
  'use strict';

  const ETATS = Object.freeze(['actif', 'ferme']);
  const NOMENCLATURES = Object.freeze(['naf_rev2', 'naf_2025']);
  const CHAMPS_TEXTE = Object.freeze(['enseigne', 'nom_commercial', 'adresse', 'complement_adresse', 'code_postal', 'code_commune', 'ville', 'code_activite', 'nomenclature_activite']);
  const CHAMPS = Object.freeze(['categorie_juridique', ...CHAMPS_TEXTE, 'etat', 'diffusion_partielle']);
  /** Ce que le répertoire ne diffuse jamais d'un établissement en diffusion partielle. */
  const CACHES_EN_DIFFUSION_PARTIELLE = Object.freeze(['adresse', 'complement_adresse', 'code_postal']);
  /** Ce que la diffusion partielle cache en plus pour une unité qui se traite comme un entrepreneur individuel. */
  const CACHES_POUR_UNE_PERSONNE = Object.freeze(['enseigne', 'nom_commercial']);
  /** La catégorie juridique de l'entrepreneur individuel. */
  const ENTREPRENEUR_INDIVIDUEL = '1000';
  /**
   * Vrai pour une unité dont la diffusion partielle cache aussi l'enseigne et le nom commercial : l'entrepreneur
   * individuel (1000), et toute unité de la catégorie 2 (son code commence par 2), traitée comme lui par l'INSEE.
   */
  const cacheAussiLeNom = (categorie) => categorie === ENTREPRENEUR_INDIVIDUEL || categorie.startsWith('2');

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
    if (typeof repertoire.categorie_juridique !== 'string' || !/^[0-9]{4}$/u.test(repertoire.categorie_juridique)) {
      throw erreur('categorie_juridique a quatre chiffres');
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
    if (repertoire.diffusion_partielle) {
      const caches = cacheAussiLeNom(repertoire.categorie_juridique) ? [...CACHES_POUR_UNE_PERSONNE, ...CACHES_EN_DIFFUSION_PARTIELLE] : CACHES_EN_DIFFUSION_PARTIELLE;
      if (caches.some((champ) => repertoire[champ] !== null)) {
        throw erreur(`en diffusion partielle, le répertoire ne diffuse pas ${caches.join(', ')}`);
      }
      if (repertoire.code_commune === null) {
        throw erreur('en diffusion partielle, le répertoire diffuse la commune');
      }
    }
    return Object.freeze({ siret, ...Object.fromEntries(CHAMPS.map((champ) => [champ, repertoire[champ]])) });
  }

  const REPERTOIRE = new Map();
  /** La catégorie juridique de chaque SIREN du répertoire : celle de son unité légale, la même pour tous ses SIRET. */
  const CATEGORIES = new Map();
  NUMEROS_FICTIFS.siret.forEach((numero) => {
    const entree = entreeDuRepertoire(numero);
    if (REPERTOIRE.has(entree.siret)) {
      throw new ErreurTechnique(`répertoire Sirene simulé, ${entree.siret} : deux entrées`, { motif: 'services' });
    }
    const siren = entree.siret.slice(0, 9);
    if (CATEGORIES.has(siren) && CATEGORIES.get(siren) !== entree.categorie_juridique) {
      throw new ErreurTechnique(`répertoire Sirene simulé, ${entree.siret} : une autre catégorie juridique que les autres SIRET du SIREN ${siren}`, { motif: 'services' });
    }
    CATEGORIES.set(siren, entree.categorie_juridique);
    REPERTOIRE.set(entree.siret, entree);
  });
  let lues = 0;
  let modeTest = false;
  let muet = false;

  /** Une lecture du répertoire : elle compte ; le répertoire muet (panne simulée), elle lève ErreurTechnique, motif service_muet. */
  function lire() {
    lues += 1;
    if (muet) {
      throw new ErreurTechnique('répertoire Sirene simulé : il ne répond pas', { motif: 'service_muet' });
    }
  }

  /** L'entrée du répertoire d'un SIRET (14 chiffres), ou null quand il y est inconnu. */
  function etablissement(siret) {
    lire();
    return typeof siret === 'string' && REPERTOIRE.has(siret) ? REPERTOIRE.get(siret) : null;
  }

  /** Les entrées actives d'un SIREN (9 chiffres), dans l'ordre de leur SIRET ; aucune pour un autre numéro. */
  function etablissements(siren) {
    lire();
    if (typeof siren !== 'string' || !/^[0-9]{9}$/u.test(siren)) {
      return Object.freeze([]);
    }
    return Object.freeze([...REPERTOIRE.values()]
      .filter((entree) => entree.siret.startsWith(siren) && entree.etat === 'actif')
      .sort((une, autre) => (une.siret < autre.siret ? -1 : 1)));
  }

  /** Le nombre de lectures du répertoire depuis le chargement de la page. */
  function lectures() {
    return lues;
  }

  /** Autorise Services.insee.panne : le démarrage de la page le fait seulement en mode test. */
  function autoriserLeModeTest() {
    modeTest = true;
  }

  /** Rend le répertoire muet (true) ou le fait répondre de nouveau (false), en mode test seulement. */
  function panne(etat) {
    if (!modeTest) {
      throw new ErreurTechnique('répertoire Sirene simulé : la panne n\'est permise qu\'en mode test', { motif: 'services' });
    }
    if (typeof etat !== 'boolean') {
      throw new ErreurTechnique('répertoire Sirene simulé : la panne reçoit true ou false', { motif: 'services' });
    }
    muet = etat;
  }

  return Object.freeze({ autoriserLeModeTest, insee: Object.freeze({ etablissement, etablissements, lectures, panne }) });
})();

/**
 * Ce que les écrans lisent des services : la liste des établissements actifs du SIREN de la société de la session,
 * sans argument, rien d'autre (correction du second contrôle, D3), pour l'assistant de création d'un établissement :
 * seulement au compte que la garde de etablissement.creer laisse passer dans l'espace de sa session
 * (Autorisations.gestesDeLaSociete), si bien que le panneau d'un établissement n'y lit jamais les autres
 * établissements de la société. Sans session, avec un argument, ou pour un autre compte, une liste vide ; le répertoire
 * muet aussi (l'assistant propose alors de saisir le NIC, et la création dit la panne). La session se lit à l'appel,
 * dans la base.
 */
const SERVICES_DES_ECRANS = Object.freeze({
  insee: Object.freeze({
    etablissements: (...valeurs) => {
      const session = __base.session.courante();
      if (valeurs.length > 0 || session.user_id === null || !Autorisations.gestesDeLaSociete().includes('etablissement.creer')) {
        return Object.freeze([]);
      }
      const societe = __base.lecteurSansEcriture(__base.moteur()).un('societes', session.societe_id);
      if (societe === null) {
        return Object.freeze([]);
      }
      try {
        return Services.insee.etablissements(societe.siren);
      } catch (erreur) {
        if (erreur instanceof ErreurTechnique && erreur.detail.motif === 'service_muet') {
          return Object.freeze([]);
        }
        throw erreur;
      }
    },
  }),
});
