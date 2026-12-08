/* Interprète des prédicats SQL du dossier cahier/2-base-de-donnees/ : contrôles et unicités partielles (plan, 1.4).

   La grammaire est fermée : exactement ce qu'écrivent les prédicats de cahier/2, avec la précédence de PostgreSQL
   (du plus lâche au plus serré : OR, AND, NOT, IS, comparaisons, IN et BETWEEN, ~, + et -).
   - littéraux : entiers, chaînes entre apostrophes ('' pour une apostrophe), TRUE, FALSE, NULL ;
   - noms de colonnes de la table (minuscules), parenthèses ;
   - comparaisons =, <>, <, >, <=, >=, jamais enchaînées ;
   - AND, OR, NOT, en logique à trois valeurs ;
   - IS NULL, IS NOT NULL, IS DISTINCT FROM, IS NOT DISTINCT FROM ;
   - IN (…), NOT IN (…), sur une liste de littéraux ; BETWEEN … AND … ;
   - ~ (expression régulière, recherche comme dans PostgreSQL, écrite telle quelle, ancres comprises), faite de lettres,
     de chiffres, de ^ $ [ ] ( ) | { } , ? * + - et de la seule classe \S hors des crochets (un caractère qui n'est pas un
     espace : un texte fait seulement d'espaces ne la trouve pas) ;
   - + et - sur des entiers ;
   - les fonctions num_nonnulls(…), jsonb_typeof(…) et substr(texte, début, longueur).
   Tout autre mot, opérateur ou fonction fait échouer SqlPredicat.compiler, donc la génération du schéma.

   Le compilateur reçoit aussi les colonnes de la table (forme de SCHEMA.tables.<table>.colonnes) : un nom qui n'est
   pas une colonne, ou une comparaison de deux types que PostgreSQL refuserait, est refusé, comme à la création de la
   table. SqlPredicat.evaluer rend true, false ou null (inconnu) : le moteur décide qu'un contrôle passe sur tout sauf
   false et qu'une unicité partielle ne couvre une ligne que sur true.

   Ce fichier n'utilise ni le DOM ni window : il se charge aussi dans Node (tests, generer_schema.py). */
const SqlPredicat = (() => {
  'use strict';

  class ErreurDePredicat extends Error {
    constructor(message) {
      super(message);
      this.name = 'ErreurDePredicat';
    }
  }

  const MOTS = new Set(['AND', 'OR', 'NOT', 'IS', 'NULL', 'IN', 'BETWEEN', 'DISTINCT', 'FROM', 'TRUE', 'FALSE']);
  const COMPARAISONS = new Set(['=', '<>', '<', '>', '<=', '>=']);
  const OPERATEURS = ['<>', '<=', '>=', '=', '<', '>', '~', '+', '-', '(', ')', ','];
  const FONCTIONS = new Set(['num_nonnulls', 'jsonb_typeof', 'substr']);
  const TYPES_DES_COLONNES = {
    identite: 'entier', bigint: 'entier', integer: 'entier', smallint: 'entier',
    varchar: 'texte', char: 'texte', text: 'texte',
    boolean: 'booleen', date: 'date', timestamptz: 'instant', uuid: 'uuid', json: 'json', jsonb: 'jsonb',
  };
  const LARGEURS_DES_COLONNES = { identite: 'bigint', bigint: 'bigint', integer: 'integer', smallint: 'smallint' };
  const BORNES = {
    smallint: [-32768, 32767],
    integer: [-2147483648, 2147483647],
    bigint: [-Number.MAX_SAFE_INTEGER, Number.MAX_SAFE_INTEGER],
  };
  const RANG_DES_LARGEURS = { smallint: 0, integer: 1, bigint: 2 };
  const CARACTERES_DES_EXPRESSIONS = /^[A-Za-z0-9^$[\]()|{},?*+-]*$/;
  /**
   * La seule séquence d'échappement permise dans une expression régulière : \S, un caractère qui n'est pas un espace,
   * hors des crochets (PostgreSQL refuse \S dans une classe entre crochets).
   */
  const ECHAPPEMENT_PERMIS = 'S';
  const EXPRESSIONS = new WeakMap();

  /**
   * L'expression régulière sans ses \S ; une autre séquence d'échappement, ou \S entre crochets, laisse sa barre
   * oblique inverse, que CARACTERES_DES_EXPRESSIONS refuse ensuite.
   */
  function sansEchappements(expression) {
    let reste = '';
    let dansLesCrochets = false;
    for (let i = 0; i < expression.length; i += 1) {
      const c = expression[i];
      if (c === '\\' && expression[i + 1] === ECHAPPEMENT_PERMIS && !dansLesCrochets) {
        i += 1;
        continue;
      }
      if (c === '[') {
        dansLesCrochets = true;
      } else if (c === ']') {
        dansLesCrochets = false;
      }
      reste += c;
    }
    return reste;
  }

  /* ---------- Découpage en jetons ---------- */

  function decouper(texte) {
    const jetons = [];
    let i = 0;
    while (i < texte.length) {
      const c = texte[i];
      if (c === ' ' || c === '\t' || c === '\n' || c === '\r') {
        i += 1;
        continue;
      }
      if (c === "'") {
        let j = i + 1;
        let valeur = '';
        for (;;) {
          if (j >= texte.length) {
            throw new ErreurDePredicat(`chaîne non fermée, à la position ${i + 1}`);
          }
          if (texte[j] === "'") {
            if (texte[j + 1] === "'") {
              valeur += "'";
              j += 2;
              continue;
            }
            break;
          }
          valeur += texte[j];
          j += 1;
        }
        jetons.push({ sorte: 'chaine', valeur, position: i + 1 });
        i = j + 1;
        continue;
      }
      if (c >= '0' && c <= '9') {
        let j = i;
        while (j < texte.length && texte[j] >= '0' && texte[j] <= '9') {
          j += 1;
        }
        if (j < texte.length && /[A-Za-z_]/.test(texte[j])) {
          throw new ErreurDePredicat(`« ${texte.slice(i, j + 1)} » n'est ni un entier ni un nom, à la position ${i + 1}`);
        }
        jetons.push({ sorte: 'entier', valeur: texte.slice(i, j), position: i + 1 });
        i = j;
        continue;
      }
      if (/[a-z_]/.test(c)) {
        let j = i;
        while (j < texte.length && /[a-z0-9_]/.test(texte[j])) {
          j += 1;
        }
        if (j < texte.length && /[A-Z]/.test(texte[j])) {
          throw new ErreurDePredicat(`« ${texte.slice(i, j + 1)} » mêle minuscules et majuscules, à la position ${i + 1}`);
        }
        jetons.push({ sorte: 'nom', valeur: texte.slice(i, j), position: i + 1 });
        i = j;
        continue;
      }
      if (/[A-Z]/.test(c)) {
        let j = i;
        while (j < texte.length && /[A-Za-z0-9_]/.test(texte[j])) {
          j += 1;
        }
        const mot = texte.slice(i, j);
        if (!MOTS.has(mot)) {
          throw new ErreurDePredicat(`« ${mot} » n'est pas un mot de la grammaire, à la position ${i + 1}`);
        }
        jetons.push({ sorte: 'mot', valeur: mot, position: i + 1 });
        i = j;
        continue;
      }
      const operateur = OPERATEURS.find((o) => texte.startsWith(o, i));
      if (operateur === undefined) {
        throw new ErreurDePredicat(`« ${c} » n'est pas un opérateur de la grammaire, à la position ${i + 1}`);
      }
      jetons.push({ sorte: 'operateur', valeur: operateur, position: i + 1 });
      i += operateur.length;
    }
    return jetons;
  }

  /* ---------- Types ---------- */

  function typeEntier(largeur) {
    return { type: 'entier', largeur };
  }

  function nommerType(noeud) {
    return {
      entier: 'entier', texte: 'texte', booleen: 'booléen', date: 'date', instant: 'instant', uuid: 'uuid',
      json: 'json', jsonb: 'jsonb', inconnu: 'chaîne', nul: 'NULL',
    }[noeud.type];
  }

  /** Construit la date UTC de ces composants, ou null s'ils ne forment pas une date réelle (31 février, 24 h, an 0…). */
  function dateUtc(annee, mois, jour, heure, minute, seconde, milliseconde) {
    if (annee < 1) {
      return null;
    }
    const date = new Date(0);
    date.setUTCFullYear(annee, mois - 1, jour);
    date.setUTCHours(heure, minute, seconde, milliseconde);
    if (date.getUTCFullYear() !== annee || date.getUTCMonth() !== mois - 1 || date.getUTCDate() !== jour
      || date.getUTCHours() !== heure || date.getUTCMinutes() !== minute || date.getUTCSeconds() !== seconde) {
      return null;
    }
    return date;
  }

  /** Une date « AAAA-MM-JJ » réelle. Format partagé avec le moteur (colonnes date). */
  function dateValide(texte) {
    const m = typeof texte === 'string' ? /^([0-9]{4})-([0-9]{2})-([0-9]{2})$/.exec(texte) : null;
    return m !== null && dateUtc(Number(m[1]), Number(m[2]), Number(m[3]), 0, 0, 0, 0) !== null;
  }

  /**
   * Un instant ISO 8601 en UTC (« AAAA-MM-JJTHH:MM[:SS[.mmm]]Z »), rendu sous sa forme unique (toISOString, trois
   * chiffres de millisecondes), ou null. Format partagé avec le moteur (colonnes timestamptz) : deux instants égaux ont
   * le même texte, et l'ordre des textes est celui des instants.
   */
  function instantCanonique(texte) {
    const m = typeof texte === 'string'
      ? /^([0-9]{4})-([0-9]{2})-([0-9]{2})T([0-9]{2}):([0-9]{2})(?::([0-9]{2})(?:\.([0-9]{1,3}))?)?Z$/.exec(texte)
      : null;
    if (m === null) {
      return null;
    }
    const date = dateUtc(Number(m[1]), Number(m[2]), Number(m[3]), Number(m[4]), Number(m[5]), Number(m[6] || 0),
      Number(((m[7] || '') + '000').slice(0, 3)));
    return date === null ? null : date.toISOString();
  }

  /**
   * Donne à un littéral de chaîne (type « inconnu » de PostgreSQL) le type de l'autre côté. Face à une colonne char,
   * le littéral perd ses espaces de fin, comme le type bpchar de PostgreSQL, pour qui ils ne comptent pas.
   */
  function convertirLitteral(litteral, type, rembourre = false) {
    if (type === 'texte') {
      return { ...litteral, type: 'texte', valeur: rembourre ? litteral.valeur.replace(/ +$/u, '') : litteral.valeur };
    }
    if (type === 'date') {
      if (!dateValide(litteral.valeur)) {
        throw new ErreurDePredicat(`« ${litteral.valeur} » n'est pas une date AAAA-MM-JJ`);
      }
      return { ...litteral, type: 'date' };
    }
    if (type === 'instant') {
      const canonique = instantCanonique(litteral.valeur);
      if (canonique === null) {
        throw new ErreurDePredicat(`« ${litteral.valeur} » n'est pas un instant ISO 8601 en UTC`);
      }
      return { ...litteral, type: 'instant', valeur: canonique };
    }
    if (type === 'uuid') {
      if (!/^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$/.test(litteral.valeur)) {
        throw new ErreurDePredicat(`« ${litteral.valeur} » n'est pas un uuid`);
      }
      return { ...litteral, type: 'uuid', valeur: litteral.valeur.toLowerCase() };
    }
    throw new ErreurDePredicat(`la chaîne « ${litteral.valeur} » ne se compare pas à une valeur de type ${type}`);
  }

  /** Rend les deux côtés d'une comparaison avec un même type, ou refuse, comme PostgreSQL. */
  function unifier(gauche, droite, quoi) {
    if (gauche.type === 'nul' || droite.type === 'nul') {
      return [
        gauche.type === 'inconnu' ? convertirLitteral(gauche, 'texte') : gauche,
        droite.type === 'inconnu' ? convertirLitteral(droite, 'texte') : droite,
      ];
    }
    if (gauche.type === 'inconnu' && droite.type === 'inconnu') {
      return [convertirLitteral(gauche, 'texte'), convertirLitteral(droite, 'texte')];
    }
    if (gauche.type === 'inconnu') {
      return [convertirLitteral(gauche, droite.type, droite.rembourre === true), droite];
    }
    if (droite.type === 'inconnu') {
      return [gauche, convertirLitteral(droite, gauche.type, gauche.rembourre === true)];
    }
    if (gauche.type === 'json' || gauche.type === 'jsonb' || droite.type === 'json' || droite.type === 'jsonb') {
      throw new ErreurDePredicat(`${quoi} : une valeur JSON ne se compare pas, hors jsonb_typeof`);
    }
    if (gauche.type !== droite.type) {
      throw new ErreurDePredicat(`${quoi} entre un ${nommerType(gauche)} et un ${nommerType(droite)}`);
    }
    return [gauche, droite];
  }

  function attendreBooleen(noeud, quoi) {
    if (noeud.type !== 'booleen' && noeud.type !== 'nul') {
      throw new ErreurDePredicat(`${quoi} attend une condition, pas un ${nommerType(noeud)}`);
    }
  }

  function attendreEntier(noeud, quoi) {
    if (noeud.type !== 'entier' && noeud.type !== 'nul') {
      throw new ErreurDePredicat(`${quoi} attend un entier, pas un ${nommerType(noeud)}`);
    }
  }

  function largeurCommune(...noeuds) {
    let largeur = 'smallint';
    noeuds.forEach((n) => {
      if (n.type === 'entier' && RANG_DES_LARGEURS[n.largeur] > RANG_DES_LARGEURS[largeur]) {
        largeur = n.largeur;
      }
    });
    return largeur;
  }

  /* ---------- Analyse ---------- */

  function analyser(texte, colonnes) {
    const jetons = decouper(texte);
    let rang = 0;

    const courant = () => jetons[rang];
    const decrire = (jeton) => (jeton === undefined ? 'la fin du prédicat' : `« ${jeton.sorte === 'chaine' ? `'${jeton.valeur}'` : jeton.valeur} », à la position ${jeton.position}`);
    const estMot = (mot, decalage = 0) => {
      const j = jetons[rang + decalage];
      return j !== undefined && j.sorte === 'mot' && j.valeur === mot;
    };
    const estOperateur = (operateur) => {
      const j = courant();
      return j !== undefined && j.sorte === 'operateur' && j.valeur === operateur;
    };
    const exigerMot = (mot) => {
      if (!estMot(mot)) {
        throw new ErreurDePredicat(`« ${mot} » attendu, et non ${decrire(courant())}`);
      }
      rang += 1;
    };
    const exigerOperateur = (operateur) => {
      if (!estOperateur(operateur)) {
        throw new ErreurDePredicat(`« ${operateur} » attendu, et non ${decrire(courant())}`);
      }
      rang += 1;
    };

    function ou() {
      let noeud = et();
      while (estMot('OR')) {
        rang += 1;
        const droite = et();
        attendreBooleen(noeud, 'OR');
        attendreBooleen(droite, 'OR');
        noeud = { sorte: 'ou', gauche: noeud, droite, type: 'booleen' };
      }
      return noeud;
    }

    function et() {
      let noeud = non();
      while (estMot('AND')) {
        rang += 1;
        const droite = non();
        attendreBooleen(noeud, 'AND');
        attendreBooleen(droite, 'AND');
        noeud = { sorte: 'et', gauche: noeud, droite, type: 'booleen' };
      }
      return noeud;
    }

    function non() {
      if (estMot('NOT')) {
        rang += 1;
        const operande = non();
        attendreBooleen(operande, 'NOT');
        return { sorte: 'non', operande, type: 'booleen' };
      }
      return est();
    }

    function est() {
      const operande = comparaison();
      if (!estMot('IS')) {
        return operande;
      }
      rang += 1;
      let negation = false;
      if (estMot('NOT')) {
        negation = true;
        rang += 1;
      }
      if (estMot('NULL')) {
        rang += 1;
        return { sorte: 'est_nul', operande: operande.type === 'inconnu' ? convertirLitteral(operande, 'texte') : operande, negation, type: 'booleen' };
      }
      if (estMot('DISTINCT')) {
        rang += 1;
        exigerMot('FROM');
        const [gauche, droite] = unifier(operande, comparaison(), 'IS DISTINCT FROM');
        return { sorte: 'distinct', gauche, droite, negation, type: 'booleen' };
      }
      throw new ErreurDePredicat(`« IS » est suivi de NULL, NOT NULL, DISTINCT FROM ou NOT DISTINCT FROM, et non de ${decrire(courant())}`);
    }

    function comparaison() {
      const gauche = dans();
      const j = courant();
      if (j === undefined || j.sorte !== 'operateur' || !COMPARAISONS.has(j.valeur)) {
        return gauche;
      }
      rang += 1;
      const droite = dans();
      const suivant = courant();
      if (suivant !== undefined && suivant.sorte === 'operateur' && COMPARAISONS.has(suivant.valeur)) {
        throw new ErreurDePredicat(`deux comparaisons à la suite, à la position ${suivant.position} : il faut des parenthèses`);
      }
      const [g, d] = unifier(gauche, droite, `la comparaison « ${j.valeur} »`);
      return { sorte: 'comparaison', operateur: j.valeur, gauche: g, droite: d, type: 'booleen' };
    }

    function dans() {
      const operande = regex();
      if (estMot('NOT') && estMot('IN', 1)) {
        rang += 2;
        return liste(operande, true);
      }
      if (estMot('IN')) {
        rang += 1;
        return liste(operande, false);
      }
      if (estMot('BETWEEN')) {
        rang += 1;
        const bas = regex();
        exigerMot('AND');
        const haut = regex();
        const [o1, b] = unifier(operande, bas, 'BETWEEN');
        const [o2, h] = unifier(o1, haut, 'BETWEEN');
        return { sorte: 'entre', operande: o2, bas: b, haut: h, type: 'booleen' };
      }
      return operande;
    }

    function liste(operande, negation) {
      exigerOperateur('(');
      const litteraux = [];
      for (;;) {
        litteraux.push(litteral());
        if (estOperateur(',')) {
          rang += 1;
          continue;
        }
        break;
      }
      exigerOperateur(')');
      let o = operande;
      litteraux.forEach((element) => {
        [o] = unifier(o, element, 'IN');
      });
      const elements = litteraux.map((element) => unifier(o, element, 'IN')[1]);
      return { sorte: 'dans', operande: o, elements, negation, type: 'booleen' };
    }

    function litteral() {
      const j = courant();
      if (j !== undefined && (j.sorte === 'entier' || j.sorte === 'chaine')) {
        return primaire();
      }
      if (estMot('TRUE') || estMot('FALSE') || estMot('NULL')) {
        return primaire();
      }
      throw new ErreurDePredicat(`une liste IN ne contient que des littéraux, et non ${decrire(j)}`);
    }

    function regex() {
      const operande = additif();
      if (!estOperateur('~')) {
        return operande;
      }
      const position = courant().position;
      rang += 1;
      const motif = additif();
      if (motif.sorte !== 'litteral' || motif.type !== 'inconnu') {
        throw new ErreurDePredicat(`« ~ » attend une expression régulière écrite entre apostrophes, à la position ${position}`);
      }
      if (!CARACTERES_DES_EXPRESSIONS.test(sansEchappements(motif.valeur))) {
        throw new ErreurDePredicat(`l'expression régulière « ${motif.valeur} » sort des caractères permis (lettres, chiffres, ^ $ [ ] ( ) | { } , ? * + - et \\S hors des crochets)`);
      }
      let expression;
      try {
        expression = new RegExp(motif.valeur, 'u');
      } catch (erreur) {
        throw new ErreurDePredicat(`l'expression régulière « ${motif.valeur} » est illisible`);
      }
      const texteOperande = operande.type === 'inconnu' ? convertirLitteral(operande, 'texte') : operande;
      if (texteOperande.type !== 'texte' && texteOperande.type !== 'nul') {
        throw new ErreurDePredicat(`« ~ » s'applique à un texte, pas à un ${nommerType(operande)}`);
      }
      const noeud = { sorte: 'regex', operande: texteOperande, motif: motif.valeur, type: 'booleen' };
      EXPRESSIONS.set(noeud, expression);
      if (estOperateur('~')) {
        throw new ErreurDePredicat(`deux « ~ » à la suite, à la position ${courant().position} : il faut des parenthèses`);
      }
      return noeud;
    }

    function additif() {
      let noeud = primaire();
      while (estOperateur('+') || estOperateur('-')) {
        const operateur = courant().valeur;
        rang += 1;
        const droite = primaire();
        attendreEntier(noeud, `« ${operateur} »`);
        attendreEntier(droite, `« ${operateur} »`);
        noeud = { sorte: 'arithmetique', operateur, gauche: noeud, droite, ...typeEntier(largeurCommune(noeud, droite)) };
      }
      return noeud;
    }

    function primaire() {
      const j = courant();
      if (j === undefined) {
        throw new ErreurDePredicat('le prédicat s\'arrête au milieu d\'une expression');
      }
      if (j.sorte === 'entier') {
        rang += 1;
        const valeur = Number(j.valeur);
        if (!Number.isSafeInteger(valeur)) {
          throw new ErreurDePredicat(`l'entier ${j.valeur} est hors des bornes du type bigint de la maquette`);
        }
        return { sorte: 'litteral', valeur, ...typeEntier(valeur <= BORNES.integer[1] ? 'integer' : 'bigint') };
      }
      if (j.sorte === 'chaine') {
        rang += 1;
        return { sorte: 'litteral', valeur: j.valeur, type: 'inconnu' };
      }
      if (j.sorte === 'mot') {
        if (j.valeur === 'TRUE' || j.valeur === 'FALSE') {
          rang += 1;
          return { sorte: 'litteral', valeur: j.valeur === 'TRUE', type: 'booleen' };
        }
        if (j.valeur === 'NULL') {
          rang += 1;
          return { sorte: 'litteral', valeur: null, type: 'nul' };
        }
        throw new ErreurDePredicat(`${decrire(j)} n'est pas à sa place`);
      }
      if (j.sorte === 'nom') {
        rang += 1;
        if (estOperateur('(')) {
          return fonction(j);
        }
        const colonne = Object.prototype.hasOwnProperty.call(colonnes, j.valeur) ? colonnes[j.valeur] : undefined;
        if (colonne === undefined) {
          throw new ErreurDePredicat(`« ${j.valeur} » n'est ni un mot de la grammaire ni une colonne de la table`);
        }
        const type = TYPES_DES_COLONNES[colonne.type];
        if (type === undefined) {
          throw new ErreurDePredicat(`la colonne « ${j.valeur} » a un type inconnu du compilateur : ${colonne.type}`);
        }
        const noeud = { sorte: 'colonne', nom: j.valeur, type };
        if (type === 'entier') {
          noeud.largeur = LARGEURS_DES_COLONNES[colonne.type];
        }
        if (colonne.type === 'char') {
          noeud.rembourre = true;
        }
        return noeud;
      }
      if (j.sorte === 'operateur' && j.valeur === '(') {
        rang += 1;
        const noeud = ou();
        exigerOperateur(')');
        return noeud;
      }
      throw new ErreurDePredicat(`${decrire(j)} n'est pas à sa place`);
    }

    function fonction(nomDeFonction) {
      if (!FONCTIONS.has(nomDeFonction.valeur)) {
        throw new ErreurDePredicat(`la fonction « ${nomDeFonction.valeur} » n'est pas dans la grammaire (num_nonnulls, jsonb_typeof, substr)`);
      }
      exigerOperateur('(');
      const argumentsDeFonction = [];
      if (!estOperateur(')')) {
        for (;;) {
          argumentsDeFonction.push(ou());
          if (estOperateur(',')) {
            rang += 1;
            continue;
          }
          break;
        }
      }
      exigerOperateur(')');
      const nom = nomDeFonction.valeur;
      if (nom === 'num_nonnulls') {
        if (argumentsDeFonction.length === 0) {
          throw new ErreurDePredicat('num_nonnulls attend au moins un argument');
        }
        return { sorte: 'fonction', nom, arguments: argumentsDeFonction, ...typeEntier('integer') };
      }
      if (nom === 'jsonb_typeof') {
        if (argumentsDeFonction.length !== 1) {
          throw new ErreurDePredicat('jsonb_typeof attend un seul argument');
        }
        if (argumentsDeFonction[0].type !== 'jsonb' && argumentsDeFonction[0].type !== 'nul') {
          throw new ErreurDePredicat(`jsonb_typeof attend une colonne jsonb, pas un ${nommerType(argumentsDeFonction[0])}`);
        }
        return { sorte: 'fonction', nom, arguments: argumentsDeFonction, type: 'texte' };
      }
      if (argumentsDeFonction.length !== 3) {
        throw new ErreurDePredicat('substr attend trois arguments : texte, début, longueur');
      }
      const texteSource = argumentsDeFonction[0].type === 'inconnu' ? convertirLitteral(argumentsDeFonction[0], 'texte') : argumentsDeFonction[0];
      if (texteSource.type !== 'texte' && texteSource.type !== 'nul') {
        throw new ErreurDePredicat(`substr attend un texte, pas un ${nommerType(argumentsDeFonction[0])}`);
      }
      attendreEntier(argumentsDeFonction[1], 'substr');
      attendreEntier(argumentsDeFonction[2], 'substr');
      return { sorte: 'fonction', nom, arguments: [texteSource, argumentsDeFonction[1], argumentsDeFonction[2]], type: 'texte' };
    }

    if (jetons.length === 0) {
      throw new ErreurDePredicat('prédicat vide');
    }
    const arbre = ou();
    if (rang < jetons.length) {
      throw new ErreurDePredicat(`${decrire(courant())} est en trop`);
    }
    if (arbre.type !== 'booleen') {
      throw new ErreurDePredicat(`le prédicat doit être une condition, pas un ${nommerType(arbre)}`);
    }
    return arbre;
  }

  function figer(noeud) {
    Object.values(noeud).forEach((valeur) => {
      if (Array.isArray(valeur)) {
        valeur.forEach(figer);
        Object.freeze(valeur);
      } else if (valeur !== null && typeof valeur === 'object') {
        figer(valeur);
      }
    });
    return Object.freeze(noeud);
  }

  /**
   * Compile un prédicat de cahier/2 pour une table dont `colonnes` donne les colonnes et leur type.
   * Rend un arbre gelé, ou lève ErreurDePredicat avec la raison.
   */
  function compiler(texte, colonnes) {
    if (typeof texte !== 'string') {
      throw new ErreurDePredicat('le prédicat est un texte');
    }
    if (colonnes === null || typeof colonnes !== 'object') {
      throw new ErreurDePredicat('le compilateur reçoit les colonnes de la table');
    }
    return figer(analyser(texte, colonnes));
  }

  /* ---------- Évaluation ---------- */

  function comparerTextes(a, b) {
    if (a === b) {
      return 0;
    }
    const ia = a[Symbol.iterator]();
    const ib = b[Symbol.iterator]();
    for (;;) {
      const x = ia.next();
      const y = ib.next();
      if (x.done) {
        return y.done ? 0 : -1;
      }
      if (y.done) {
        return 1;
      }
      if (x.value !== y.value) {
        return x.value.codePointAt(0) < y.value.codePointAt(0) ? -1 : 1;
      }
    }
  }

  function comparer(a, b) {
    if (typeof a === 'number' && typeof b === 'number') {
      return a < b ? -1 : (a > b ? 1 : 0);
    }
    if (typeof a === 'boolean' && typeof b === 'boolean') {
      return a === b ? 0 : (a ? 1 : -1);
    }
    if (typeof a === 'string' && typeof b === 'string') {
      return comparerTextes(a, b);
    }
    throw new ErreurDePredicat(`comparaison de deux valeurs de types différents : ${typeof a} et ${typeof b}`);
  }

  function verifierValeurDeColonne(noeud, valeur) {
    if (valeur === undefined) {
      throw new ErreurDePredicat(`la ligne n'a pas de colonne « ${noeud.nom} »`);
    }
    if (valeur === null) {
      return null;
    }
    const attendu = {
      entier: 'number', texte: 'string', booleen: 'boolean', date: 'string', instant: 'string', uuid: 'string',
    }[noeud.type];
    if (attendu !== undefined && typeof valeur !== attendu) {
      throw new ErreurDePredicat(`la colonne « ${noeud.nom} » a une valeur de type inattendu`);
    }
    return valeur;
  }

  function et3(a, b) {
    if (a === false || b === false) {
      return false;
    }
    if (a === null || b === null) {
      return null;
    }
    return true;
  }

  function ou3(a, b) {
    if (a === true || b === true) {
      return true;
    }
    if (a === null || b === null) {
      return null;
    }
    return false;
  }

  function non3(a) {
    return a === null ? null : !a;
  }

  function substr(texte, debut, longueur) {
    if (longueur < 0) {
      throw new ErreurDePredicat('substr : longueur négative');
    }
    const caracteres = Array.from(texte);
    const de = Math.max(debut, 1);
    const fin = debut + longueur;
    if (fin <= de) {
      return '';
    }
    return caracteres.slice(de - 1, fin - 1).join('');
  }

  function typeJson(valeur) {
    if (Array.isArray(valeur)) {
      return 'array';
    }
    if (typeof valeur === 'object') {
      return 'object';
    }
    if (typeof valeur === 'string') {
      return 'string';
    }
    if (typeof valeur === 'number') {
      return 'number';
    }
    if (typeof valeur === 'boolean') {
      return 'boolean';
    }
    throw new ErreurDePredicat('valeur JSON illisible');
  }

  function evaluerNoeud(noeud, ligne) {
    switch (noeud.sorte) {
      case 'litteral':
        return noeud.valeur;
      case 'colonne':
        return verifierValeurDeColonne(noeud, ligne[noeud.nom]);
      case 'et':
        return et3(evaluerNoeud(noeud.gauche, ligne), evaluerNoeud(noeud.droite, ligne));
      case 'ou':
        return ou3(evaluerNoeud(noeud.gauche, ligne), evaluerNoeud(noeud.droite, ligne));
      case 'non':
        return non3(evaluerNoeud(noeud.operande, ligne));
      case 'comparaison': {
        const a = evaluerNoeud(noeud.gauche, ligne);
        const b = evaluerNoeud(noeud.droite, ligne);
        if (a === null || b === null) {
          return null;
        }
        const c = comparer(a, b);
        return {
          '=': c === 0, '<>': c !== 0, '<': c < 0, '>': c > 0, '<=': c <= 0, '>=': c >= 0,
        }[noeud.operateur];
      }
      case 'est_nul': {
        const estNul = evaluerNoeud(noeud.operande, ligne) === null;
        return noeud.negation ? !estNul : estNul;
      }
      case 'distinct': {
        const a = evaluerNoeud(noeud.gauche, ligne);
        const b = evaluerNoeud(noeud.droite, ligne);
        let distincts;
        if (a === null || b === null) {
          distincts = !(a === null && b === null);
        } else {
          distincts = comparer(a, b) !== 0;
        }
        return noeud.negation ? !distincts : distincts;
      }
      case 'dans': {
        const a = evaluerNoeud(noeud.operande, ligne);
        let resultat;
        if (a === null) {
          resultat = null;
        } else {
          resultat = false;
          for (const element of noeud.elements) {
            const b = evaluerNoeud(element, ligne);
            resultat = ou3(resultat, b === null ? null : comparer(a, b) === 0);
            if (resultat === true) {
              break;
            }
          }
        }
        return noeud.negation ? non3(resultat) : resultat;
      }
      case 'entre': {
        const a = evaluerNoeud(noeud.operande, ligne);
        const bas = evaluerNoeud(noeud.bas, ligne);
        const haut = evaluerNoeud(noeud.haut, ligne);
        const auDessus = a === null || bas === null ? null : comparer(a, bas) >= 0;
        const auDessous = a === null || haut === null ? null : comparer(a, haut) <= 0;
        return et3(auDessus, auDessous);
      }
      case 'regex': {
        const a = evaluerNoeud(noeud.operande, ligne);
        if (a === null) {
          return null;
        }
        return EXPRESSIONS.get(noeud).test(a);
      }
      case 'arithmetique': {
        const a = evaluerNoeud(noeud.gauche, ligne);
        const b = evaluerNoeud(noeud.droite, ligne);
        if (a === null || b === null) {
          return null;
        }
        const resultat = noeud.operateur === '+' ? a + b : a - b;
        const [minimum, maximum] = BORNES[noeud.largeur];
        if (!Number.isSafeInteger(resultat) || resultat < minimum || resultat > maximum) {
          throw new ErreurDePredicat(`dépassement du type ${noeud.largeur} dans « ${noeud.operateur} »`);
        }
        return resultat;
      }
      case 'fonction': {
        if (noeud.nom === 'num_nonnulls') {
          return noeud.arguments.reduce((n, argument) => n + (evaluerNoeud(argument, ligne) === null ? 0 : 1), 0);
        }
        if (noeud.nom === 'jsonb_typeof') {
          const valeur = evaluerNoeud(noeud.arguments[0], ligne);
          return valeur === null ? null : typeJson(valeur);
        }
        const texte = evaluerNoeud(noeud.arguments[0], ligne);
        const debut = evaluerNoeud(noeud.arguments[1], ligne);
        const longueur = evaluerNoeud(noeud.arguments[2], ligne);
        if (texte === null || debut === null || longueur === null) {
          return null;
        }
        return substr(texte, debut, longueur);
      }
      default:
        throw new ErreurDePredicat(`nœud inconnu : ${noeud.sorte}`);
    }
  }

  /** Évalue un arbre de `compiler` sur une ligne : rend true, false ou null (inconnu). */
  function evaluer(arbre, ligne) {
    const resultat = evaluerNoeud(arbre, ligne);
    if (resultat !== true && resultat !== false && resultat !== null) {
      throw new ErreurDePredicat('le prédicat ne rend pas une condition');
    }
    return resultat;
  }

  return Object.freeze({ compiler, evaluer, dateValide, instantCanonique, ErreurDePredicat });
})();
