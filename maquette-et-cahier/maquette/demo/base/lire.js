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
     lecture (le moteur seul les lit, dans les gestes). */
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
    notifications: (c) => (ligne) => ligne.notifiable_type === 'users' && ligne.notifiable_id === c.portee.user_id,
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

  return Object.freeze({ creer, tablesSansPolitique, TABLES_AVEC_POLITIQUE: Object.freeze(Object.keys(POLITIQUES).sort()) });
})());

/** Les lectures des écrans : le moteur de la page et la session de l'onglet, relus à chaque appel. */
const Lire = __base.lectures.creer(() => ({ lecteur: __base.moteur(), portee: Session.portee() }));
