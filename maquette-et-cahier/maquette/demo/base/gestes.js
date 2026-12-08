/* Le catalogue fermé des gestes qui écrivent (plan, 1.9) et les outils de leurs actions.

   Chaque geste se déclare une fois, par GESTES.declarer(nom, definition) :
   - espace : l'espace, ou la liste des espaces, que la session doit avoir (public, lien, etablissement, societe,
     cabinet) ;
   - autorisation : la clé d'un référentiel que le compte doit avoir dans l'établissement de la session (ou dans la
     société), une fonction (session, donnees, tx) => clé manquante ou null, ou null quand l'action contrôle elle-même
     l'autorisation, après avoir trouvé sa cible dans la portée ;
   - jeton : 'etablissement' (actions_traitees), 'societe' (actions_traitees_de_la_societe) ou null ;
   - avant(donnees, session, enLectureSeule) : appel asynchrone à un service simulé, fait avant la transaction
     (facultatif). Il fait d'abord les contrôles du geste qui ne dépendent pas du service, par enLectureSeule(controle)
     : le serveur appelle controle(tx, outils) dans une transaction en lecture seule sur la base de l'onglet (outils :
     lire, la portée de la session ; moi, son compte), jetée ensuite, et rend ce qu'il rend, des données seulement ; un
     refus y arrête le geste sans appeler le service. Son résultat va à l'action dans outils.service, jamais dans les
     données : une clé que l'écran enverrait sous ce nom reste une saisie, que l'action refuse comme toute saisie
     inconnue. L'action refait les mêmes contrôles dans sa transaction ;
   - session : vrai pour les seuls gestes qui changent la session (connexion.*, espace.ouvrir, deconnexion), jamais
     pour un geste à jeton (son rejeu n'écrit rien, la session non plus) : leur résultat porte la nouvelle session (null
     pour l'effacer) ;
   - action(tx, donnees, session, outils) : l'écriture, synchrone, dans la transaction du moteur ; rend le résultat ;
   - cible(tx, donnees, session, outils) : pour un geste à jeton (obligatoire), et pour lui seul, tout contrôle qui porte
     sur l'auteur : la recherche de la cible dans la portée de la session, ses autorisations et les cases qu'il peut
     donner, qui lèvent Introuvable, RefusAutorisation ou le refus d'une action ; le serveur l'appelle avant l'action
     comme avant le rejeu, dans la transaction en lecture seule, et l'action comme le rejeu reçoivent son résultat dans
     outils.cible, qui n'est que des données (ni fonction, ni transaction, ni lecteur : le serveur le vérifie) : un
     jeton rejoué ne rend son résultat qu'après les mêmes contrôles qu'une demande neuve. Aucun contrôle qui porte sur
     l'auteur ne va dans l'action, que le rejeu ne refait pas (plan, 1.9) : C9 refuse dans l'action d'un geste à jeton
     tout appel d'un contrôle de l'auteur, et le serveur y lève quand l'action lit un droit de son auteur (son
     affectation, une case de son affectation, une autorisation de société) ;
   - rejouer(trace, donnees, session, outils) : pour un geste à jeton (obligatoire), et pour lui seul, le résultat d'une
     demande déjà traitée, sans la transaction : il ne lit que par outils.lire (la portée de la session), par
     outils.resultat (la ligne de la trace, que le serveur a relue dans la portée : il répond Introuvable avant le rejeu
     quand l'auteur ne la voit plus) et par outils.ecritsParLaDemande(table) (les lignes que cette demande a créées, par
     le jeton et l'empreinte qu'elles gardent, dans la portée du jeton) ; il n'écrit rien, et le serveur refuse de
     publier une ligne que l'auteur ne voit pas. Le serveur l'appelle dans la transaction en lecture seule : une
     écriture, même par une transaction qu'il aurait reçue, lève et annule tout. Aucun fichier des gestes ne nomme le
     moteur, même par __base (C7) : la cible et l'action lisent par tx, le rejeu par ses outils ;
   - reponse : pour un geste à jeton (obligatoire), et pour lui seul, la forme de son résultat, champ par champ, hors de
     type, id et session :
     - 'valeur' : des données, ni fonction ni objet qui en porte, et aucun uuid, ni dans un texte ni dans une clé, à
       aucune profondeur (une ligne se désigne par { reference }) ; jamais un texte libre tapé par un utilisateur, qui
       peut porter n'importe quoi : il sort par { colonne }, ou l'écran le relit par { reference } ;
     - { reference: '<table>' } : l'uuid d'une ligne de cette table, ou null ;
     - { colonne: '<colonne>' } : une colonne de la ligne même du résultat, de la table `resultat`, que le serveur lit
       lui-même sur cette ligne relue dans la portée de la session, telle que Lire la montre (une colonne « vue de la
       société » ou « vue de l'équipe » sort null au lecteur qu'elle ne nomme pas) ; ni l'action ni le rejeu ne la
       rendent ; jamais id, uuid, *_id, une référence vers une autre ligne (qui passe par { reference }) ni une colonne
       secrète.
     Le serveur la tient pour la demande neuve comme pour le rejeu : seuls ses champs sortent, dans son ordre ; un champ
     non déclaré, un champ { colonne } rendu par l'action ou le rejeu, une clé symbole ou un uuid dans un champ 'valeur'
     est une erreur du code ; chaque référence se relit dans la portée de la session, et une ligne que l'auteur ne voit
     pas, ou une ligne du résultat qu'il ne voit pas quand la forme en lit une colonne, rend Introuvable, sans rien
     rendre ;
   - resultat : pour un geste à jeton dont la forme lit une colonne ({ colonne }), et pour lui seul, la table de la ligne
     de son résultat (une table désignée par un uuid, qui a une politique de lecture) ; le serveur refuse un résultat
     d'une autre table ;
   - confirmation : la clé et les paramètres du message de confirmation (facultatif), calculés dans la transaction,
     avant sa validation ; confirmation(reponse) pour un geste à jeton, sur la réponse mise en forme (exactement ce qui
     sort : type public, uuid, champs de la forme, colonnes lues comme Lire les montre), jamais sur le résultat brut ;
     confirmation(resultat, donnees) pour un geste sans jeton, sur le résultat publié et les données de la demande.

   Le catalogue se scelle après le chargement de la page (GESTES.sceller, appelé par build.py et par
   tests/base/charger.js) : plus aucun geste ne s'y déclare ensuite.

   Les outils d'une action (__base.outils) : lectures dans la portée de la session sur la transaction, contrôles des
   saisies, mot de passe, tirage d'un identifiant, journal d'audit chaîné, notifications. */
const GESTES = (() => {
  'use strict';

  const ESPACES = Object.freeze(['public', 'lien', 'etablissement', 'societe', 'cabinet']);
  const CHAMPS = Object.freeze(['espace', 'autorisation', 'jeton', 'avant', 'session', 'cible', 'action', 'rejouer', 'reponse', 'resultat', 'confirmation']);
  /** Les champs du résultat que le serveur lit lui-même, hors de la forme de la réponse. */
  const CHAMPS_DU_SERVEUR = Object.freeze(['type', 'id', 'uuid', 'session']);
  const catalogue = new Map();
  let scelle = false;

  function erreur(texte) {
    return new ErreurTechnique(`GESTES : ${texte}`, { motif: 'gestes' });
  }

  /** Vrai pour une table du schéma qui désigne ses lignes par un uuid (sa colonne uuid, ou son id quand il en est un). */
  function aUnUuid(table) {
    if (typeof table !== 'string' || !Object.prototype.hasOwnProperty.call(SCHEMA.tables, table)) {
      return false;
    }
    const colonnes = SCHEMA.tables[table].colonnes;
    return (colonnes.uuid !== undefined && colonnes.uuid.type === 'uuid') || (colonnes.id !== undefined && colonnes.id.type === 'uuid');
  }

  /** Vrai pour un objet simple dont la seule clé est `cle` : { reference: … } ou { colonne: … }. */
  function sorteA(sorte, cle) {
    return sorte !== null && typeof sorte === 'object' && !Array.isArray(sorte) && Object.keys(sorte).join(',') === cle;
  }

  /**
   * La table de la ligne du résultat d'un geste à jeton (resultat), qu'il déclare quand la forme de sa réponse lit une
   * colonne de cette ligne ({ colonne }), et alors seulement : une table du schéma désignée par un uuid, qui a une
   * politique de lecture ; null sinon.
   */
  function tableDuResultat(nom, definition, reponse) {
    const resultat = definition.resultat === undefined ? null : definition.resultat;
    const litUneColonne = reponse !== null && typeof reponse === 'object'
      && Object.values(reponse).some((sorte) => sorte !== null && typeof sorte === 'object' && Object.prototype.hasOwnProperty.call(sorte, 'colonne'));
    if (resultat === null && litUneColonne) {
      throw erreur(`${nom} : la forme de la réponse lit une colonne de la ligne du résultat : le geste déclare la table de cette ligne (resultat)`);
    }
    if (resultat !== null && !litUneColonne) {
      throw erreur(`${nom} : resultat n'existe que pour un geste dont la forme de la réponse lit une colonne de la ligne du résultat ({ colonne })`);
    }
    if (resultat !== null && (!aUnUuid(resultat) || !__base.lectures.TABLES_AVEC_POLITIQUE.includes(resultat))) {
      throw erreur(`${nom} : resultat est une table du schéma désignée par un uuid, qui a une politique de lecture`);
    }
    return resultat;
  }

  /**
   * La forme de la réponse d'un geste à jeton, contrôlée et gelée : un objet simple, champ → 'valeur',
   * { reference: '<table>' } ou { colonne: '<colonne>' } ; aucun champ que le serveur lit lui-même (type, id, uuid,
   * session) ni qui finit par « _id » ; une référence vise une table du schéma désignée par un uuid ; une colonne est
   * une valeur que Lire montre de la ligne même du résultat, dans la table `resultat` (tableDuResultat) :
   * __base.lectures.valeurDeLaLigne, ni id, ni uuid, ni *_id, ni référence vers une autre ligne, ni colonne secrète.
   */
  function formeDeLaReponse(nom, reponse, resultat) {
    if (reponse === null || typeof reponse !== 'object' || Array.isArray(reponse)) {
      throw erreur(`${nom} : reponse est un objet champ → 'valeur', { reference: '<table>' } ou { colonne: '<colonne>' }`);
    }
    return Object.freeze(Object.fromEntries(Object.keys(reponse).map((champ) => {
      if (!/^[a-z][a-z0-9_]*$/u.test(champ) || CHAMPS_DU_SERVEUR.includes(champ) || champ.endsWith('_id')) {
        throw erreur(`${nom} : reponse ne déclare pas le champ ${champ} (type, id, uuid et session sont au serveur ; aucun *_id ne sort)`);
      }
      const sorte = reponse[champ];
      if (sorte === 'valeur') {
        return [champ, 'valeur'];
      }
      if (sorteA(sorte, 'reference') && aUnUuid(sorte.reference)) {
        return [champ, Object.freeze({ reference: sorte.reference })];
      }
      if (sorteA(sorte, 'colonne')) {
        if (!__base.lectures.valeurDeLaLigne(resultat, sorte.colonne)) {
          throw erreur(`${nom} : le champ ${champ} de reponse lit ${String(sorte.colonne)}, qui n'est pas une valeur de la ligne de ${resultat} que Lire montre (ni id, ni uuid, ni *_id, ni référence vers une autre ligne, ni colonne secrète, ni colonne d'une autre table)`);
        }
        return [champ, Object.freeze({ colonne: sorte.colonne })];
      }
      throw erreur(`${nom} : le champ ${champ} de reponse vaut 'valeur' ou { reference: '<table du schéma désignée par un uuid>' }, ou { colonne: '<colonne de la ligne du résultat>' }`);
    })));
  }

  /** Déclare un geste, une seule fois, avant le scellement du catalogue ; sa définition est gelée. */
  function declarer(nom, definition) {
    if (scelle) {
      throw new ErreurTechnique(`GESTES : le catalogue est scellé, ${String(nom)} ne s'y déclare plus après le chargement de la page`, { motif: 'gestes_scelles' });
    }
    if (typeof nom !== 'string' || !/^[a-z_]+(\.[a-z_]+)*$/u.test(nom) || nom.length > 40) {
      throw erreur(`nom de geste invalide : ${nom}`);
    }
    if (catalogue.has(nom)) {
      throw erreur(`geste déjà déclaré : ${nom}`);
    }
    if (definition === null || typeof definition !== 'object') {
      throw erreur(`${nom} : la définition est un objet`);
    }
    Object.keys(definition).forEach((champ) => {
      if (!CHAMPS.includes(champ)) {
        throw erreur(`${nom} : champ inconnu ${champ}`);
      }
    });
    const espaces = Array.isArray(definition.espace) ? definition.espace : [definition.espace];
    if (espaces.length === 0 || espaces.some((espace) => !ESPACES.includes(espace))) {
      throw erreur(`${nom} : espace inconnu`);
    }
    const autorisation = definition.autorisation === undefined ? null : definition.autorisation;
    if (autorisation !== null && typeof autorisation !== 'string' && typeof autorisation !== 'function') {
      throw erreur(`${nom} : autorisation est une clé, une fonction ou null`);
    }
    const jeton = definition.jeton === undefined ? null : definition.jeton;
    if (![null, 'etablissement', 'societe'].includes(jeton)) {
      throw erreur(`${nom} : jeton vaut etablissement, societe ou null`);
    }
    if (jeton === 'etablissement' && espaces.some((espace) => espace !== 'etablissement')) {
      throw erreur(`${nom} : un jeton d'établissement n'existe que dans le panneau d'un établissement`);
    }
    if (typeof definition.action !== 'function') {
      throw erreur(`${nom} : action est une fonction`);
    }
    ['avant', 'cible', 'rejouer', 'confirmation'].forEach((champ) => {
      if (definition[champ] !== undefined && definition[champ] !== null && typeof definition[champ] !== 'function') {
        throw erreur(`${nom} : ${champ} est une fonction ou null`);
      }
    });
    ['cible', 'rejouer'].forEach((champ) => {
      const present = typeof definition[champ] === 'function';
      if (jeton !== null && !present) {
        throw erreur(`${nom} : un geste à jeton déclare ${champ}, pour que le rejeu se contrôle comme une demande neuve`);
      }
      if (jeton === null && present) {
        throw erreur(`${nom} : ${champ} n'existe que pour un geste à jeton`);
      }
    });
    if (typeof definition.rejouer === 'function' && definition.rejouer.length > 4) {
      throw erreur(`${nom} : rejouer(trace, donnees, session, outils) ne reçoit pas la transaction`);
    }
    const reponse = definition.reponse === undefined ? null : definition.reponse;
    if (jeton !== null && reponse === null) {
      throw erreur(`${nom} : un geste à jeton déclare la forme de sa réponse (reponse), que le serveur tient au rejeu comme à la demande neuve`);
    }
    if (jeton === null && reponse !== null) {
      throw erreur(`${nom} : reponse n'existe que pour un geste à jeton`);
    }
    const resultat = tableDuResultat(nom, definition, reponse);
    const forme = reponse === null ? null : formeDeLaReponse(nom, reponse, resultat);
    if (definition.session !== undefined && typeof definition.session !== 'boolean') {
      throw erreur(`${nom} : session est un booléen`);
    }
    if (jeton !== null && definition.session === true) {
      throw erreur(`${nom} : un geste à jeton ne change jamais la session (son rejeu n'écrit rien, la session non plus)`);
    }
    catalogue.set(nom, Object.freeze({
      nom,
      espaces: Object.freeze([...espaces]),
      autorisation,
      jeton,
      avant: definition.avant || null,
      session: definition.session === true,
      cible: definition.cible || null,
      action: definition.action,
      rejouer: definition.rejouer || null,
      reponse: forme,
      resultat,
      confirmation: definition.confirmation || null,
    }));
  }

  /** La définition d'un geste, ou null s'il n'est pas au catalogue. */
  function definition(nom) {
    return typeof nom === 'string' && catalogue.has(nom) ? catalogue.get(nom) : null;
  }

  /** Les noms des gestes du catalogue, triés. */
  function noms() {
    return Object.freeze([...catalogue.keys()].sort());
  }

  /** Scelle le catalogue, une fois la page chargée : GESTES.declarer lève ensuite, pour tout geste. */
  function sceller() {
    scelle = true;
  }

  /** Vrai une fois le catalogue scellé. */
  function estScelle() {
    return scelle;
  }

  return Object.freeze({ ESPACES, declarer, definition, noms, sceller, estScelle });
})();

/**
 * Le catalogue des gestes que reçoivent les écrans (build.py, façade de GESTES ; correction du second contrôle, D2) :
 * d'un geste, seulement son nom et ses espaces, jamais ses fonctions (avant, qui lit le répertoire Sirene, cible,
 * action, rejouer, confirmation) ni le reste de sa définition ; la même vue gelée à chaque appel, null pour un geste
 * absent du catalogue. declarer y reste pour que la page publique montre le catalogue scellé : il lève une fois la page
 * chargée (C7 refuse de plus aux écrans de le nommer).
 */
const GESTES_DES_ECRANS = (() => {
  'use strict';

  const vues = new Map();

  function definition(nom) {
    const complete = GESTES.definition(nom);
    if (complete === null) {
      return null;
    }
    if (!vues.has(nom)) {
      vues.set(nom, Object.freeze({ nom: complete.nom, espaces: complete.espaces }));
    }
    return vues.get(nom);
  }

  return Object.freeze({ ESPACES: GESTES.ESPACES, declarer: GESTES.declarer, definition, noms: GESTES.noms, estScelle: GESTES.estScelle });
})();

__base.definir('outils', (() => {
  'use strict';

  const CLE_DU_JOURNAL = 'piliqi-demonstration';
  const CLE_ID_DU_JOURNAL = 'demonstration';
  const DUREES_DE_CONSERVATION_EN_ANNEES = Object.freeze({ operations: 10, acces: 5, verification: null });
  const IDENTIFIANTS_TRIVIAUX = Object.freeze(['12345678', '23456789', '98765432', '87654321', '76543210']);
  const ESSAIS_D_IDENTIFIANT = 1000;

  function refus(cle, parametres = {}) {
    return new RefusMetier({ cle_message: cle, parametres });
  }

  const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/u;

  /** L'uuid d'une ligne d'une saisie ; une autre valeur ne vise rien : la cible est introuvable (comme un uuid absent). */
  function uuid(valeur) {
    if (typeof valeur !== 'string' || !UUID.test(valeur)) {
      throw new Introuvable();
    }
    return valeur;
  }

  /** La ligne d'uuid donné, lue sans portée (connexion, espace du compte) ; null quand la valeur ne vise rien. */
  function ligneParUuid(tx, table, valeur) {
    if (typeof valeur !== 'string' || !UUID.test(valeur)) {
      return null;
    }
    return tx.lire(table, { uuid: valeur })[0] || null;
  }

  /** L'uuid de la ligne d'id donné (null pour null), pour l'écrire là où une ligne se cite (journal d'audit, json). */
  function uuidDe(tx, table, id) {
    return id === null ? null : tx.un(table, id).uuid;
  }

  /** Un booléen d'une saisie ; un autre type est un défaut de l'écran. */
  function booleen(valeur, nom) {
    if (typeof valeur !== 'boolean') {
      throw new ErreurTechnique(`saisie : ${nom} est un booléen`, { motif: 'saisie' });
    }
    return valeur;
  }

  /** Une liste de textes d'une saisie, sans doublon ; un autre type est un défaut de l'écran. */
  function listeDeTextes(valeur, nom) {
    if (!Array.isArray(valeur) || valeur.some((element) => typeof element !== 'string')) {
      throw new ErreurTechnique(`saisie : ${nom} est une liste de textes`, { motif: 'saisie' });
    }
    return [...new Set(valeur)].sort();
  }

  /** Un texte obligatoire, sans espaces autour, d'au plus `maximum` caractères ; sinon le refus `cle`. */
  function texteObligatoire(valeur, maximum, cle) {
    if (typeof valeur !== 'string') {
      throw refus(cle);
    }
    const nettoye = valeur.trim();
    if (nettoye === '' || Array.from(nettoye).length > maximum) {
      throw refus(cle);
    }
    return nettoye;
  }

  /** Un texte facultatif : null quand il est vide ; sinon comme texteObligatoire. */
  function texteFacultatif(valeur, maximum, cle) {
    if (valeur === undefined || valeur === null || (typeof valeur === 'string' && valeur.trim() === '')) {
      return null;
    }
    return texteObligatoire(valeur, maximum, cle);
  }

  /** Refuse un mot de passe qui n'est pas celui du compte (geste qui le redemande). */
  function exigerLeMotDePasse(compte, motDePasse) {
    if (!Empreinte.verifierMotDePasse(typeof motDePasse === 'string' ? motDePasse : '', compte.password)) {
      throw refus('refus.mot_de_passe.incorrect');
    }
  }

  /**
   * La règle d'un mot de passe choisi par la personne (comptes-et-equipe.md) : au moins 8 caractères ; ni l'identifiant
   * du compte, ni une chaîne qui le contient ; ni un seul caractère répété ; ni une suite de chiffres croissante ou
   * décroissante. Le premier reproche refuse le geste.
   */
  function exigerLaRegleDuMotDePasse(motDePasse, identifiant) {
    if (typeof motDePasse !== 'string' || Array.from(motDePasse).length < 8) {
      throw refus('refus.mot_de_passe.trop_court');
    }
    if (identifiant !== null && identifiant !== '' && motDePasse.includes(identifiant)) {
      throw refus('refus.mot_de_passe.identifiant');
    }
    if (/^(.)\1*$/su.test(motDePasse)) {
      throw refus('refus.mot_de_passe.repete');
    }
    if (/^[0-9]{2,}$/u.test(motDePasse)) {
      const pas = Number(motDePasse[1]) - Number(motDePasse[0]);
      if (Math.abs(pas) === 1 && Array.from(motDePasse).every((chiffre, rang) => rang === 0 || Number(chiffre) - Number(motDePasse[rang - 1]) === pas)) {
        throw refus('refus.mot_de_passe.suite');
      }
    }
  }

  /**
   * Tire l'identifiant de connexion d'un nouveau compte, de 10 000 000 à 99 999 999, par les tirages du moteur (la
   * graine secrète du jeu de données, jamais rien de la demande : comptes-et-equipe.md ; PILIQI tire par random_int) :
   * jamais une valeur triviale, jamais une valeur déjà prise. Le contrôle de l'unicité, qui dans PILIQI se fait par
   * l'index unique dans un point de sauvegarde, se fait ici par le moteur avant l'insertion : il ne rend qu'un oui ou
   * un non et ne se montre jamais, et le tirage suivant ne se prédit pas.
   */
  function tirerIdentifiant(tx) {
    for (let essai = 0; essai < ESSAIS_D_IDENTIFIANT; essai += 1) {
      const valeur = String(10000000 + (parseInt(tx.tirer().slice(0, 12), 16) % 90000000));
      const trivial = /^(\d)\1{7}$/u.test(valeur) || IDENTIFIANTS_TRIVIAUX.includes(valeur);
      if (!trivial && tx.lire('identifiants', { identifiant: valeur }).length === 0) {
        return valeur;
      }
    }
    throw new ErreurTechnique('aucun identifiant libre n\'a pu être tiré', { motif: 'identifiant' });
  }

  /** L'instant `n` années plus tard, au même jour et à la même heure UTC (un 29 février passe au 1er mars). */
  function ajouterDesAnnees(instant, annees) {
    const date = new Date(instant);
    date.setUTCFullYear(date.getUTCFullYear() + annees);
    return date.toISOString();
  }

  function sansValeurIndefinie(valeurs) {
    return valeurs === null ? null : JSON.parse(Empreinte.json(valeurs));
  }

  /**
   * Inscrit une entrée au journal d'audit, chaînée dans sa chaîne (l'établissement, ou la société quand
   * etablissement_id est null) et sa catégorie : séquence suivante de la tête, empreinte HMAC-SHA256 de l'empreinte
   * précédente, d'un saut de ligne et du contenu canonique (comme JournalAudit de PILIQI, avec la clé publique de la
   * démonstration ; la vraie signature est vérifiée à l'étape 15). L'uuid de l'entrée, tiré, est dans son contenu ;
   * la cible s'écrit sous son nom polymorphe (cibleType est sa table). Jamais un identifiant, un id ni un mot de passe
   * dans les valeurs : une ligne s'y cite par son uuid. Rend l'entrée.
   */
  function auditer(tx, { societeId, etablissementId = null, categorie, action, auteur = null, origine = 'membre', cibleType = null, cibleId = null, anciennes = null, nouvelles = null }) {
    if (!Object.prototype.hasOwnProperty.call(DUREES_DE_CONSERVATION_EN_ANNEES, categorie)) {
      throw new ErreurTechnique(`catégorie d'audit inconnue : ${categorie}`, { motif: 'audit' });
    }
    const maintenant = tx.maintenant();
    const chaine = (ligne) => ligne.societe_id === societeId && ligne.categorie === categorie
      && (etablissementId === null ? ligne.etablissement_id === null : ligne.etablissement_id === etablissementId);
    let tete = tx.lire('tetes_journal_audit', chaine)[0] || null;
    if (tete === null) {
      tete = tx.inserer('tetes_journal_audit', {
        societe_id: societeId, etablissement_id: etablissementId, categorie, sequence: 0, empreinte: null, created_at: maintenant, updated_at: maintenant,
      });
    }
    const duree = DUREES_DE_CONSERVATION_EN_ANNEES[categorie];
    const contenu = {
      uuid: tx.uuid(),
      societe_id: societeId,
      etablissement_id: etablissementId,
      categorie,
      sequence: tete.sequence + 1,
      origine,
      auteur_id: auteur === null ? null : auteur.id,
      auteur_libelle: auteur === null ? null : auteur.name,
      action,
      cible_type: cibleType === null ? null : __base.polymorphes.nomDe(cibleType),
      cible_id: cibleId,
      anciennes_valeurs: sansValeurIndefinie(anciennes),
      nouvelles_valeurs: sansValeurIndefinie(nouvelles),
      justification: null,
      operateur: null,
      cle_id: CLE_ID_DU_JOURNAL,
      expire_le: duree === null ? null : ajouterDesAnnees(maintenant, duree),
      created_at: maintenant,
    };
    const empreinte = Empreinte.hmac(CLE_DU_JOURNAL, `${tete.empreinte === null ? '' : tete.empreinte}\n${Empreinte.json(contenu)}`);
    const entree = tx.inserer('journal_audit', { ...contenu, empreinte });
    tx.modifier('tetes_journal_audit', tete.id, { sequence: entree.sequence, empreinte, updated_at: maintenant });
    return entree;
  }

  /**
   * Prévient les destinataires d'un événement (LP-16) : une notification par destinataire, de type
   * notification.<événement>, dont les données sont la clé du message et ses paramètres (jamais un identifiant ni un
   * id). L'identifiant de la notification, un uuid, se tire par le moteur.
   */
  function prevenir(tx, acteur, evenement, { etablissementId = null, parametres = {} } = {}) {
    const destinataires = __base.lp.destinatairesNotifications(tx, acteur, { evenement, etablissement_id: etablissementId });
    const maintenant = tx.maintenant();
    return destinataires.map(({ user_id: destinataire }) => {
      return tx.inserer('notifications', {
        id: tx.uuid(),
        type: `notification.${evenement}`,
        notifiable_type: __base.polymorphes.nomDe('users'),
        notifiable_id: destinataire,
        data: { cle_message: `notification.${evenement}`, parametres },
        read_at: null,
        created_at: maintenant,
        updated_at: maintenant,
      });
    });
  }

  /** Les lectures dans la portée de la session, sur la transaction en cours (les écritures de l'action comprises). */
  function lirePour(tx, session) {
    return __base.lectures.creer(() => ({ lecteur: tx, portee: __base.sessions.porteeDe(tx, session) }));
  }

  return Object.freeze({
    refus, uuid, ligneParUuid, uuidDe, booleen, listeDeTextes, texteObligatoire, texteFacultatif, exigerLeMotDePasse, exigerLaRegleDuMotDePasse,
    tirerIdentifiant, ajouterDesAnnees, auditer, prevenir, lirePour,
  });
})());
