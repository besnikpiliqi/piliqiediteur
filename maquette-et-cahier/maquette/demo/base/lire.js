/* Les lectures dans la portée de la session (plan, 1.6), comme EtablissementScope et SocieteScope dans PILIQI.

   Chaque table en service a sa politique de lecture, déclarée une fois ici (POLITIQUES) : elle dit, pour la portée de
   la session, quelles lignes se montrent. Une table sans politique ne montre rien. Une ligne hors de la portée, ou qu'une
   politique cache, reçoit exactement la même réponse qu'une ligne qui n'existe pas : null pour Lire.un et
   Lire.parUuid, absente des listes et des comptes. Une clé ou un filtre d'un mauvais type (saisie forgée) ne vise rien.

   Les politiques suivent les règles (.claude/rules/), et, où elles ne disent rien, montrent le moins :
   - societes : la société de la session ;
   - regimes_tva_societe : dans le panneau d'un établissement, à tout compte ; dans l'espace de la société, au
     propriétaire et à l'administrateur de tous les établissements ; dans l'espace du cabinet, au propriétaire ;
   - etablissements, sirets_etablissements : dans le panneau, l'établissement de la session ; dans l'espace de la
     société, ceux qu'administre le compte (propriétaire : tous ; administrateur : sa portée ; expert-comptable de la
     société : aucun) ; dans l'espace du cabinet, tous au propriétaire, ceux de ses affectations au membre du cabinet ;
   - periodes_activite : celles de l'établissement de la session, dans son panneau ;
   - users : soi-même ; dans le panneau, le propriétaire voit les comptes qui ouvrent l'établissement, un responsable
     ou un administrateur les comptes de membre de l'établissement ; dans l'espace de la société, le propriétaire voit
     tous les comptes, un administrateur les comptes de membre des établissements de sa portée ; dans l'espace du
     cabinet, le propriétaire voit tous les comptes du cabinet ;
   - identifiants : le sien ; le propriétaire, ceux des comptes qu'il voit ; le responsable, ceux des vendeurs et des
     observateurs de son établissement ; jamais à un administrateur par une lecture (seulement par un geste inscrit au
     journal d'audit) ;
   - affectations : celles des comptes visibles (dans le panneau, celles qui valent pour cet établissement) ;
     autorisations_affectations : celles des affectations visibles ; autorisations_societe : les siennes, et toutes
     au propriétaire dans l'espace de la société ;
   - journal_audit, traces_audit : au propriétaire, dans l'espace de la société ou du cabinet ;
   - notifications : les siennes ;
   - référentiels : à tout compte connecté ;
   - tetes_journal_audit, sequences_documents, actions_traitees, actions_traitees_de_la_societe : jamais par une
     lecture (le moteur seul les lit, dans les gestes).

   Deux lecteurs (isolation-et-lectures.md : aucun id ne sort de la base) : __base.lectures.creer, celui de la base
   (gestes, lectures permises), rend les lignes entières, avec leurs id ; __base.lectures.publique, celui des écrans
   (Lire), rend chaque ligne projetée : sans id ni colonne *_id ni colonne secrète, chaque référence vers une autre
   ligne sous le nom de sa colonne sans « _id », avec l'uuid de la ligne visée quand la session la voit (sinon null),
   omise quand la table visée n'a pas d'uuid ; chaque référence qu'une valeur json déclare (cahier/2, « références
   json ») de même : l'uuid quand la session voit la ligne, sinon null (une liste d'uuid ne garde que ceux qu'elle
   voit, sans dire combien manquent) ; une colonne « vue de la société », qui dit quelque chose des autres
   établissements (est_etablissement_principal), ne sort qu'au propriétaire et à l'administrateur de tous les
   établissements, null pour tout autre compte ; une colonne « vue de l'équipe » d'un compte
   (mot_de_passe_est_l_identifiant) ne sort qu'au compte lui-même, au propriétaire et, dans le panneau d'un
   établissement, au responsable pour un vendeur ou un observateur de cet établissement, null pour tout autre compte.
   Une ligne s'y désigne par son uuid (parUuid), jamais par son id. */

/* Les noms polymorphes (NomsPolymorphes, cahier/2, « Références polymorphes ») : la seule liste, lue dans SCHEMA. */
__base.definir('polymorphes', (() => {
  'use strict';

  const TABLES = SCHEMA.nomsPolymorphes;
  const NOMS = new Map(Object.entries(TABLES).map(([nom, table]) => [table, nom]));

  /** Le nom polymorphe d'une table ; une table sans nom est une erreur du code. */
  function nomDe(table) {
    if (!NOMS.has(table)) {
      throw new ErreurTechnique(`${table} n'a pas de nom polymorphe (cahier/2, « Références polymorphes »)`, { motif: 'polymorphe' });
    }
    return NOMS.get(table);
  }

  /** La table d'un nom polymorphe, ou null pour un nom hors de la liste. */
  function tableDe(nom) {
    return typeof nom === 'string' && Object.prototype.hasOwnProperty.call(TABLES, nom) ? TABLES[nom] : null;
  }

  return Object.freeze({ nomDe, tableDe, NOMS: Object.freeze(Object.keys(TABLES)) });
})());

/* Ce qui ne sort jamais vers un écran : une clé « id » ou qui finit par « _id », une colonne secrète (cahier/2), une clé
   symbole (Object.keys, Object.entries et JSON ne la voient pas : elle échapperait à toute vérification). */
__base.definir('sortie', (() => {
  'use strict';

  const SECRETES = new Set(Object.values(SCHEMA.tables).flatMap((definition) => Object.entries(definition.colonnes)
    .filter(([, colonne]) => colonne.secret === true).map(([nom]) => nom)));

  function interdite(cle) {
    return cle === 'id' || cle.endsWith('_id') || SECRETES.has(cle);
  }

  /** Lève une ErreurTechnique si une clé interdite ou une clé symbole apparaît, à toute profondeur ; rend la valeur. */
  function verifier(valeur, ou) {
    const parcourir = (element, chemin) => {
      if (element === null || typeof element !== 'object') {
        return;
      }
      const [symbole] = Object.getOwnPropertySymbols(element);
      if (symbole !== undefined) {
        throw new ErreurTechnique(`${ou} : la clé symbole ${chemin}[${String(symbole)}] ne sort jamais de la base (aucune vérification ne la verrait)`, { motif: 'sortie' });
      }
      if (Array.isArray(element)) {
        element.forEach((sous, rang) => parcourir(sous, `${chemin}[${rang}]`));
        return;
      }
      Object.keys(element).forEach((cle) => {
        if (interdite(cle)) {
          throw new ErreurTechnique(`${ou} : la clé ${chemin}.${cle} ne sort jamais de la base (id, *_id ou colonne secrète)`, { motif: 'sortie' });
        }
        parcourir(element[cle], `${chemin}.${cle}`);
      });
    };
    parcourir(valeur, '');
    return valeur;
  }

  return Object.freeze({ SECRETES: Object.freeze([...SECRETES].sort()), interdite, verifier });
})());

__base.definir('lectures', (() => {
  'use strict';

  const ROLES_DE_MEMBRE = Object.freeze(['responsable', 'vendeur', 'observateur']);

  /** Le contexte d'une lecture : la portée, le lecteur et des calculs gardés le temps d'un seul appel. */
  function contexte(lecteur, portee) {
    const memo = new Map();
    const garder = (nom, calcul) => {
      if (!memo.has(nom)) {
        memo.set(nom, calcul());
      }
      return memo.get(nom);
    };
    const c = {
      portee,
      lecteur,
      connecte: portee.user_id !== null,
      moi: () => garder('moi', () => lecteur.un('users', portee.user_id)),
      ouvrables: () => garder('ouvrables', () => new Set(__base.comptes.etablissementsOuvrables(lecteur, c.moi()))),
      administres: () => garder('administres', () => new Set(__base.comptes.porteeAdministration(lecteur, c.moi()))),
      roleIci: () => garder('roleIci', () => __base.comptes.roleDans(lecteur, c.moi(), portee.etablissement_id)),
      accesATous: () => garder('accesATous', () => __base.comptes.accesATous(lecteur, c.moi())),
      comptesDeLaSociete: () => garder('comptes', () => lecteur.lire('users', (ligne) => ligne.societe_id === portee.societe_id)),
      usersVisibles: () => garder('usersVisibles', () => usersVisibles(c)),
      etablissementsVisibles: () => garder('etablissementsVisibles', () => etablissementsVisibles(c)),
      affectationsVisibles: () => garder('affectationsVisibles', () => affectationsVisibles(c)),
    };
    return c;
  }

  function estProprietaire(c) {
    return c.portee.role_societe === 'proprietaire';
  }

  function dansLEspace(c, ...espaces) {
    return espaces.includes(c.portee.espace);
  }

  /** Le rôle d'un autre compte de la société dans l'établissement de la session. */
  function roleIciDe(c, compte) {
    return __base.comptes.roleDans(c.lecteur, compte, c.portee.etablissement_id);
  }

  function usersVisibles(c) {
    const visibles = new Set([c.portee.user_id]);
    const comptes = c.comptesDeLaSociete();
    const ajouter = (filtre) => comptes.filter(filtre).forEach((compte) => visibles.add(compte.id));
    if (dansLEspace(c, 'etablissement')) {
      const role = c.roleIci();
      if (role === 'proprietaire') {
        ajouter((compte) => compte.role_societe !== 'proprietaire' && compte.role_societe !== 'expert_comptable' && roleIciDe(c, compte) !== null);
      } else if (role === 'responsable' || role === 'administrateur') {
        ajouter((compte) => compte.role_societe === 'membre' && ROLES_DE_MEMBRE.includes(roleIciDe(c, compte)));
      }
    } else if (dansLEspace(c, 'societe', 'cabinet')) {
      if (estProprietaire(c)) {
        ajouter(() => true);
      } else if (c.portee.role_societe === 'administrateur') {
        const administres = c.administres();
        ajouter((compte) => compte.role_societe === 'membre'
          && __base.comptes.etablissementsOuvrables(c.lecteur, compte).some((id) => administres.has(id)));
      }
    }
    return visibles;
  }

  function etablissementsVisibles(c) {
    if (dansLEspace(c, 'etablissement')) {
      return new Set([c.portee.etablissement_id]);
    }
    if (dansLEspace(c, 'societe')) {
      return c.administres();
    }
    if (dansLEspace(c, 'cabinet')) {
      return estProprietaire(c) ? new Set(__base.comptes.etablissementsDeLaSociete(c.lecteur, c.portee.societe_id)) : c.ouvrables();
    }
    return new Set();
  }

  function affectationsVisibles(c) {
    const users = c.usersVisibles();
    const ici = c.portee.etablissement_id;
    return new Set(c.lecteur.lire('affectations', (ligne) => ligne.societe_id === c.portee.societe_id && users.has(ligne.user_id)
      && (!dansLEspace(c, 'etablissement') || ligne.etablissement_id === ici || ligne.etablissement_id === null)).map((ligne) => ligne.id));
  }

  /* Chaque politique reçoit le contexte d'un appel et rend le prédicat de ses lignes visibles. */
  const POLITIQUES = Object.freeze({
    societes: (c) => (ligne) => ligne.id === c.portee.societe_id,
    regimes_tva_societe: (c) => {
      const permis = dansLEspace(c, 'etablissement')
        || (dansLEspace(c, 'societe') && (estProprietaire(c) || (c.portee.role_societe === 'administrateur' && c.accesATous())))
        || (dansLEspace(c, 'cabinet') && estProprietaire(c));
      return (ligne) => permis && ligne.societe_id === c.portee.societe_id;
    },
    etablissements: (c) => (ligne) => ligne.societe_id === c.portee.societe_id && c.etablissementsVisibles().has(ligne.id),
    sirets_etablissements: (c) => (ligne) => ligne.societe_id === c.portee.societe_id && c.etablissementsVisibles().has(ligne.etablissement_id),
    periodes_activite: (c) => (ligne) => dansLEspace(c, 'etablissement') && ligne.etablissement_id === c.portee.etablissement_id,
    users: (c) => (ligne) => ligne.societe_id === c.portee.societe_id && c.usersVisibles().has(ligne.id),
    identifiants: (c) => {
      let autres = new Set();
      if (estProprietaire(c)) {
        autres = c.usersVisibles();
      } else if (dansLEspace(c, 'etablissement') && c.roleIci() === 'responsable') {
        autres = new Set(c.comptesDeLaSociete().filter((compte) => compte.role_societe === 'membre'
          && ['vendeur', 'observateur'].includes(roleIciDe(c, compte))).map((compte) => compte.id));
      }
      return (ligne) => ligne.societe_id === c.portee.societe_id && (ligne.user_id === c.portee.user_id || autres.has(ligne.user_id));
    },
    affectations: (c) => (ligne) => c.affectationsVisibles().has(ligne.id),
    autorisations_affectations: (c) => (ligne) => c.affectationsVisibles().has(ligne.affectation_id),
    autorisations_societe: (c) => (ligne) => ligne.societe_id === c.portee.societe_id
      && (ligne.user_id === c.portee.user_id || (estProprietaire(c) && dansLEspace(c, 'societe', 'cabinet'))),
    journal_audit: (c) => (ligne) => estProprietaire(c) && dansLEspace(c, 'societe', 'cabinet') && ligne.societe_id === c.portee.societe_id,
    traces_audit: (c) => (ligne) => estProprietaire(c) && dansLEspace(c, 'societe', 'cabinet') && ligne.societe_id === c.portee.societe_id,
    notifications: (c) => (ligne) => ligne.notifiable_type === __base.polymorphes.nomDe('users') && ligne.notifiable_id === c.portee.user_id,
    referentiel_autorisations_etablissement: () => () => true,
    referentiel_autorisations_societe: () => () => true,
  });

  function politique(table, c) {
    if (!c.connecte || !Object.prototype.hasOwnProperty.call(POLITIQUES, table)) {
      return () => false;
    }
    return POLITIQUES[table](c);
  }

  function definitionDe(table) {
    const definition = SCHEMA.tables[table];
    if (definition === undefined) {
      throw new ErreurTechnique(`Lire : table inconnue ${table}`, { motif: 'table_inconnue' });
    }
    return definition;
  }

  function colonnesDeLaCle(table) {
    const cle = definitionDe(table).unicites.find((unicite) => unicite.nom === `${table}_pkey`);
    return cle.colonnes.map((colonne) => (typeof colonne === 'string' ? colonne : colonne.colonne));
  }

  const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/u;
  /** La clé du mémo d'un appel qui garde le contexte de la session (aucune table ne porte ce nom). */
  const CONTEXTE_DE_L_APPEL = ' contexte de l\'appel';
  /** Les rôles d'un compte dont le responsable de son établissement lit une colonne « vue de l'équipe ». */
  const ROLES_VUS_PAR_LE_RESPONSABLE = Object.freeze(['vendeur', 'observateur']);

  /** Vrai quand la valeur a le type de la colonne de clé (une clé forgée d'un autre type ne vise rien). */
  function valeurDeCle(definition, valeur) {
    switch (definition.type) {
      case 'identite':
      case 'bigint':
      case 'integer':
      case 'smallint':
        return Number.isSafeInteger(valeur) && valeur > 0;
      case 'uuid':
        return typeof valeur === 'string' && UUID.test(valeur);
      case 'varchar':
      case 'char':
      case 'text':
        return typeof valeur === 'string' && valeur !== '' && (definition.longueur === undefined || Array.from(valeur).length <= definition.longueur);
      default:
        return false;
    }
  }

  function cleValide(table, cle) {
    const colonnes = colonnesDeLaCle(table);
    const definition = definitionDe(table);
    if (colonnes.length === 1) {
      return valeurDeCle(definition.colonnes[colonnes[0]], cle);
    }
    if (cle === null || typeof cle !== 'object' || Array.isArray(cle) || Object.keys(cle).length !== colonnes.length) {
      return false;
    }
    return colonnes.every((colonne) => Object.prototype.hasOwnProperty.call(cle, colonne) && valeurDeCle(definition.colonnes[colonne], cle[colonne]));
  }

  /** Les lignes du lecteur pour un filtre ; un filtre dont une valeur n'a pas le type de sa colonne ne vise rien. */
  function lignesDuLecteur(lecteur, table, filtre) {
    const definition = definitionDe(table);
    if (filtre !== undefined) {
      if (filtre === null || typeof filtre !== 'object' || Array.isArray(filtre)) {
        throw new ErreurTechnique(`Lire : le filtre de ${table} est un objet colonne → valeur`, { motif: 'filtre' });
      }
      Object.keys(filtre).forEach((colonne) => {
        if (definition.colonnes[colonne] === undefined) {
          throw new ErreurTechnique(`Lire : colonne inconnue dans le filtre de ${table} : ${colonne}`, { motif: 'filtre' });
        }
      });
    }
    try {
      return lecteur.lire(table, filtre);
    } catch (erreur) {
      if (erreur instanceof ErreurTechnique && ['type', 'longueur', 'indefinie'].includes(erreur.detail.motif)) {
        return [];
      }
      throw erreur;
    }
  }

  /** Un objet Lire pour un fournisseur de { lecteur, portee }, appelé à chaque lecture. */
  function creer(fournisseur) {
    function ici(table, filtre) {
      const { lecteur, portee } = fournisseur();
      const c = contexte(lecteur, portee);
      const visible = politique(table, c);
      return Object.freeze(lignesDuLecteur(lecteur, table, filtre).filter((ligne) => visible(ligne) === true).map((ligne) => Object.freeze(ligne)));
    }

    function un(table, cle) {
      if (!cleValide(table, cle)) {
        return null;
      }
      const { lecteur, portee } = fournisseur();
      const ligne = lecteur.un(table, cle);
      if (ligne === null) {
        return null;
      }
      return politique(table, contexte(lecteur, portee))(ligne) === true ? Object.freeze(ligne) : null;
    }

    function parUuid(table, uuid) {
      const definition = definitionDe(table);
      if (definition.colonnes.uuid === undefined || definition.colonnes.uuid.type !== 'uuid') {
        throw new ErreurTechnique(`Lire.parUuid : ${table} n'a pas de colonne uuid`, { motif: 'uuid' });
      }
      if (typeof uuid !== 'string' || !UUID.test(uuid)) {
        return null;
      }
      const lignes = ici(table, { uuid });
      return lignes.length === 1 ? lignes[0] : null;
    }

    function ou(table, predicat) {
      if (typeof predicat !== 'function') {
        throw new ErreurTechnique('Lire.ou(table, predicat) : predicat est une fonction', { motif: 'filtre' });
      }
      return Object.freeze(ici(table).filter((ligne) => predicat(ligne) === true));
    }

    function compter(table, filtre) {
      return ici(table, filtre).length;
    }

    return Object.freeze({ ici, un, parUuid, ou, compter });
  }

  /** Les tables en service qui n'ont pas de politique de lecture (elles ne montrent rien ; un test les liste). */
  function tablesSansPolitique(tables) {
    return tables.filter((table) => !Object.prototype.hasOwnProperty.call(POLITIQUES, table));
  }

  /* ---------- Projection des lignes pour les écrans ---------- */

  /** La colonne qui désigne une ligne de la table : uuid, ou la clé primaire id quand elle est un uuid ; sinon null. */
  function designation(table) {
    const colonnes = definitionDe(table).colonnes;
    if (colonnes.uuid !== undefined && colonnes.uuid.type === 'uuid') {
      return 'uuid';
    }
    return colonnes.id !== undefined && colonnes.id.type === 'uuid' ? 'id' : null;
  }

  const projections = new Map();
  /**
   * Comment une ligne de la table se projette : la liste de ses colonnes, chacune { colonne, cle, sorte, table?, type?,
   * references? } ; sorte : valeur (recopiée), designation (l'uuid de la ligne), reference (vers `table`), polymorphe
   * (vers la table du nom de la colonne `type`), json (une valeur json et ses `references` déclarées),
   * vue_de_la_societe (recopiée pour qui voit toute la société, null sinon) ou vue_de_l_equipe (recopiée pour le
   * compte lui-même, le propriétaire et le responsable d'un vendeur ou d'un observateur, null sinon). Les colonnes
   * omises n'y sont pas.
   */
  function projectionDe(table) {
    if (!projections.has(table)) {
      const definition = definitionDe(table);
      const references = new Map();
      definition.cles.forEach((cle) => cle.colonnes.forEach((colonne, rang) => {
        if (cle.vers[rang] === 'id' && !references.has(colonne)) {
          references.set(colonne, cle.table);
        }
      }));
      const sortie = [];
      Object.entries(definition.colonnes).forEach(([colonne, def]) => {
        if (def.secret === true) {
          return;
        }
        if (colonne === 'id') {
          if (def.type === 'uuid') {
            sortie.push({ colonne, cle: 'uuid', sorte: 'designation' });
          }
          return;
        }
        const nom = colonne.endsWith('_id') ? colonne.slice(0, -3) : colonne;
        if (references.has(colonne)) {
          if (designation(references.get(colonne)) !== null) {
            sortie.push({ colonne, cle: nom, sorte: 'reference', table: references.get(colonne) });
          }
          return;
        }
        if (colonne.endsWith('_id')) {
          if (definition.colonnes[`${nom}_type`] !== undefined) {
            sortie.push({ colonne, cle: nom, sorte: 'polymorphe', type: `${nom}_type` });
          }
          return;
        }
        if (def.vue_de_la_societe === true) {
          sortie.push({ colonne, cle: colonne, sorte: 'vue_de_la_societe' });
          return;
        }
        if (def.vue_de_l_equipe === true) {
          sortie.push({ colonne, cle: colonne, sorte: 'vue_de_l_equipe' });
          return;
        }
        if (Array.isArray(def.references)) {
          sortie.push({
            colonne,
            cle: colonne,
            sorte: 'json',
            references: Object.freeze(def.references.map((reference) => Object.freeze({
              chemin: Object.freeze(reference.chemin.split('.')), liste: reference.liste, table: reference.table,
            }))),
          });
          return;
        }
        sortie.push({ colonne, cle: colonne, sorte: 'valeur' });
      });
      const cles = sortie.map((element) => element.cle);
      if (new Set(cles).size !== cles.length) {
        throw new ErreurTechnique(`Lire : la projection de ${table} donne deux fois la même clé`, { motif: 'projection' });
      }
      projections.set(table, Object.freeze(sortie.map((element) => Object.freeze(element))));
    }
    return projections.get(table);
  }

  /** Les sortes d'une colonne qui sont une valeur de la ligne même (projectionDe), et non une ligne désignée. */
  const SORTES_D_UNE_VALEUR_DE_LA_LIGNE = Object.freeze(['valeur', 'vue_de_la_societe', 'vue_de_l_equipe']);

  /**
   * Vrai quand Lire montre `colonne` comme une valeur de la ligne même de `table` : la table a une politique de lecture,
   * et la colonne est dans sa projection, recopiée ou « vue de la société » ou « vue de l'équipe », et n'est pas de type
   * uuid. C'est ce qu'un champ { colonne } de la forme de la réponse d'un geste à jeton peut lire (gestes.js). Jamais
   * donc : id (une désignation, ou omise), une colonne *_id ou toute autre référence vers une autre ligne (comme
   * cree_par), une valeur json qui déclare des références, uuid ni une autre colonne de type uuid, une colonne secrète
   * (omise), ni une colonne d'une autre table ou d'une table sans politique.
   */
  function valeurDeLaLigne(table, colonne) {
    if (!Object.prototype.hasOwnProperty.call(POLITIQUES, table)) {
      return false;
    }
    const element = projectionDe(table).find((candidat) => candidat.colonne === colonne);
    return element !== undefined && SORTES_D_UNE_VALEUR_DE_LA_LIGNE.includes(element.sorte) && definitionDe(table).colonnes[colonne].type !== 'uuid';
  }

  /**
   * Le lecteur des écrans (Lire) pour un fournisseur de { lecteur, portee } : les lignes visibles, projetées ; une
   * référence vers une ligne que la session ne voit pas vaut null, comme une référence vide.
   */
  function publique(fournisseur) {
    const interne = creer(fournisseur);

    /** Les uuid des lignes visibles d'une table, par id, calculés une fois par appel. */
    function visiblesPar(memo, table) {
      if (!memo.has(table)) {
        const colonne = designation(table);
        memo.set(table, new Map(interne.ici(table).map((ligne) => [ligne[colonnesDeLaCle(table)[0]], ligne[colonne]])));
      }
      return memo.get(table);
    }

    /** Les uuid des lignes visibles d'une table, calculés une fois par appel. */
    function uuidsVisibles(memo, table) {
      return new Set(visiblesPar(memo, table).values());
    }

    /** Le contexte de la session, construit une fois par appel. */
    function contexteDe(memo) {
      if (!memo.has(CONTEXTE_DE_L_APPEL)) {
        const { lecteur, portee } = fournisseur();
        memo.set(CONTEXTE_DE_L_APPEL, contexte(lecteur, portee));
      }
      return memo.get(CONTEXTE_DE_L_APPEL);
    }

    /** Vrai quand la session voit toute la société : le propriétaire, ou l'administrateur de tous les établissements. */
    function voitTouteLaSociete(memo) {
      return contexteDe(memo).accesATous() === true;
    }

    /**
     * Vrai quand la session lit une colonne « vue de l'équipe » du compte `compte` (cahier/2 ; comptes-et-equipe.md,
     * « Premier mot de passe ») : le compte lui-même (son profil), le propriétaire, et, dans le panneau d'un
     * établissement, son responsable pour un compte qui y est vendeur ou observateur ; aucun autre compte.
     */
    function voitLEquipe(memo, compte) {
      const c = contexteDe(memo);
      if (compte.id === c.portee.user_id || estProprietaire(c)) {
        return true;
      }
      return dansLEspace(c, 'etablissement') && c.roleIci() === 'responsable' && ROLES_VUS_PAR_LE_RESPONSABLE.includes(roleIciDe(c, compte));
    }

    /** Une référence déclarée dans une valeur json : l'uuid quand la session voit la ligne, sinon null. */
    function projeterLaReference(memo, valeur, reference) {
      const visibles = uuidsVisibles(memo, reference.table);
      if (reference.liste) {
        if (!Array.isArray(valeur)) {
          return valeur;
        }
        return Object.freeze(valeur.filter((element) => typeof element === 'string' && visibles.has(element)));
      }
      return typeof valeur === 'string' && visibles.has(valeur) ? valeur : null;
    }

    /** La valeur json projetée le long du chemin d'une référence ; un chemin absent de la valeur la laisse telle quelle. */
    function projeterLeChemin(memo, valeur, reference, rang) {
      if (valeur === null || typeof valeur !== 'object' || Array.isArray(valeur)) {
        return valeur;
      }
      const cle = reference.chemin[rang];
      if (!Object.prototype.hasOwnProperty.call(valeur, cle)) {
        return valeur;
      }
      const suite = rang === reference.chemin.length - 1
        ? projeterLaReference(memo, valeur[cle], reference)
        : projeterLeChemin(memo, valeur[cle], reference, rang + 1);
      return Object.freeze({ ...valeur, [cle]: suite });
    }

    function projeter(memo, table, ligne) {
      const projetee = {};
      projectionDe(table).forEach((element) => {
        const valeur = ligne[element.colonne];
        if (element.sorte === 'valeur' || element.sorte === 'designation') {
          projetee[element.cle] = valeur;
          return;
        }
        if (element.sorte === 'vue_de_la_societe') {
          projetee[element.cle] = voitTouteLaSociete(memo) ? valeur : null;
          return;
        }
        if (element.sorte === 'vue_de_l_equipe') {
          projetee[element.cle] = voitLEquipe(memo, ligne) ? valeur : null;
          return;
        }
        if (element.sorte === 'json') {
          projetee[element.cle] = element.references.reduce((json, reference) => projeterLeChemin(memo, json, reference, 0), valeur);
          return;
        }
        const visee = element.sorte === 'reference' ? element.table : __base.polymorphes.tableDe(ligne[element.type]);
        if (valeur === null || visee === null || designation(visee) === null) {
          projetee[element.cle] = null;
          return;
        }
        const visibles = visiblesPar(memo, visee);
        projetee[element.cle] = visibles.has(valeur) ? visibles.get(valeur) : null;
      });
      return Object.freeze(__base.sortie.verifier(projetee, `Lire ${table}`));
    }

    function ici(table, filtre) {
      const memo = new Map();
      const projetees = interne.ici(table).map((ligne) => projeter(memo, table, ligne));
      if (filtre === undefined) {
        return Object.freeze(projetees);
      }
      if (filtre === null || typeof filtre !== 'object' || Array.isArray(filtre)) {
        throw new ErreurTechnique(`Lire : le filtre de ${table} est un objet clé → valeur`, { motif: 'filtre' });
      }
      const cles = new Set(projectionDe(table).map((element) => element.cle));
      Object.keys(filtre).forEach((cle) => {
        if (!cles.has(cle)) {
          throw new ErreurTechnique(`Lire : clé inconnue dans le filtre de ${table} : ${cle}`, { motif: 'filtre' });
        }
      });
      return Object.freeze(projetees.filter((ligne) => Object.entries(filtre).every(([cle, valeur]) => ligne[cle] === valeur)));
    }

    /** La ligne d'uuid donné, visible et projetée, sinon null. */
    function parUuid(table, uuid) {
      const colonne = designation(table);
      if (colonne === null) {
        throw new ErreurTechnique(`Lire.parUuid : ${table} n'a pas d'uuid`, { motif: 'uuid' });
      }
      if (typeof uuid !== 'string' || !UUID.test(uuid)) {
        return null;
      }
      const ligne = colonne === 'uuid' ? interne.parUuid(table, uuid) : interne.un(table, uuid);
      return ligne === null ? null : projeter(new Map(), table, ligne);
    }

    function ou(table, predicat) {
      if (typeof predicat !== 'function') {
        throw new ErreurTechnique('Lire.ou(table, predicat) : predicat est une fonction', { motif: 'filtre' });
      }
      return Object.freeze(ici(table).filter((ligne) => predicat(ligne) === true));
    }

    function compter(table, filtre) {
      return ici(table, filtre).length;
    }

    return Object.freeze({ ici, parUuid, ou, compter });
  }

  return Object.freeze({
    creer, publique, projectionDe, designation, valeurDeLaLigne, tablesSansPolitique, TABLES_AVEC_POLITIQUE: Object.freeze(Object.keys(POLITIQUES).sort()),
  });
})());

/** Les lectures des écrans : le moteur de la page et la session de l'onglet, relus à chaque appel, lignes projetées. */
const Lire = __base.lectures.publique(() => ({ lecteur: __base.moteur(), portee: __base.session.portee() }));
