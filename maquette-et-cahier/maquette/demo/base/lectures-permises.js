/* Les lectures permises hors de la portée (plan, 1.7) : une fonction par entrée feuille de la section « Seules
   lectures permises » de isolation-et-lectures.md, marquée du numéro que lui donne la table 1.7 du plan (/* LP-NN *\/).
   Chacune vérifie d'abord la session (espace, compte, rôle), sinon lève Introuvable, ou RefusAutorisation quand l'écran
   est de l'espace courant ; puis lit les tables par le moteur, filtrées par société et par établissement ; et ne rend
   que les champs que la règle nomme, dans des objets construits champ par champ, jamais une ligne entière. Une ligne y
   est désignée par son uuid, jamais par son id, et aucune clé « id », « *_id » ni colonne secrète ne sort de
   l'enveloppe LP des écrans (cahier/2, « Désignation d'une ligne »).

   Les modules suivants ajoutent leurs lectures ici, chacune avec son test d'isolation (lectures-permises.test.js). */
__base.definir('lp', (() => {
  'use strict';

  const ROLES_DE_MEMBRE = Object.freeze(['responsable', 'vendeur', 'observateur']);
  const ACTIVITES = Object.freeze(['revente_articles', 'objets_occasion', 'restauration', 'hebergement', 'chantiers', 'location']);

  /**
   * Les événements dont le propriétaire de la société est prévenu (comptes-et-equipe.md) : un compte créé par un
   * administrateur, une nomination de responsable faite par un administrateur, un accès redonné par un autre que lui,
   * la première connexion d'un compte, l'identifiant d'un compte dont le mot de passe est encore l'identifiant affiché
   * à un administrateur (compte.afficher_identifiant).
   */
  const EVENEMENTS_DES_NOTIFICATIONS = Object.freeze([
    'compte_cree_par_un_administrateur', 'nomination_par_un_administrateur', 'acces_redonne', 'premiere_connexion', 'identifiant_affiche',
  ]);

  /**
   * Corps de LP-01. Espace d'administration, pour le propriétaire et, dans sa portée, un administrateur : la liste et le tableau de bord
   * des établissements et des membres, limités à la portée de la personne. Les établissements de sa portée, avec leurs
   * activités, leur période d'activité ouverte, le jour de leur fermeture (ferme_le, au calendrier de leur territoire) et
   * le nombre de leurs responsables, vendeurs et observateurs actifs ;
   * est_etablissement_principal, qui dit quelque chose des autres établissements (cahier/2, « vue de la société »),
   * seulement au propriétaire et à l'administrateur de tous les établissements, null pour un administrateur d'une
   * sélection, comme Lire ; les comptes qu'il gère : pour le propriétaire, les administrateurs (avec leur portée) et
   * les comptes de membre, jamais lui-même ni l'expert-comptable de la société ; pour un administrateur, les comptes de
   * membre de sa portée. mot_de_passe_est_l_identifiant (cahier/2, « vue de l'équipe » ; comptes-et-equipe.md, « Premier
   * mot de passe ») seulement au propriétaire, null pour un administrateur : la liste de l'équipe ne l'indique qu'au
   * propriétaire et, dans le panneau de son établissement, au responsable d'un vendeur ou d'un observateur (Lire).
   * Hors de l'espace de la société : Introuvable ; un autre compte de l'espace de la société : RefusAutorisation.
   */
  /**
   * Le jour de la fermeture d'un établissement fermé : la fin de la dernière de ses périodes d'activité, au calendrier de
   * son territoire (Calendrier.jour : « AAAA-MM-JJ », jamais l'instant) ; null pour un établissement ouvert, pour un
   * établissement fermé sans aucune période d'activité, et pour un établissement sans territoire (aucun calendrier).
   */
  function fermeLe(lecteur, etablissement) {
    if (etablissement.statut === 'actif' || etablissement.territoire === null) {
      return null;
    }
    const fins = lecteur.lire('periodes_activite', (ligne) => ligne.societe_id === etablissement.societe_id
      && ligne.etablissement_id === etablissement.id && ligne.fin !== null).map((ligne) => ligne.fin).sort();
    return fins.length === 0 ? null : Calendrier.jour(etablissement, fins[fins.length - 1]);
  }

  function adminEtablissementsEtMembres(lecteur, session) {
    if (session.user_id === null || session.espace !== 'societe') {
      throw new Introuvable();
    }
    const moi = lecteur.un('users', session.user_id);
    if (moi.role_societe !== 'proprietaire' && moi.role_societe !== 'administrateur') {
      throw new RefusAutorisation({ autorisation: 'page.pas_ouverte' });
    }
    const portee = __base.comptes.porteeAdministration(lecteur, moi);
    const dansLaPortee = new Set(portee);
    const voitTouteLaSociete = __base.comptes.accesATous(lecteur, moi);
    const voitLEquipe = moi.role_societe === 'proprietaire';
    const comptes = lecteur.lire('users', (ligne) => ligne.societe_id === moi.societe_id);
    const membres = comptes.filter((compte) => compte.role_societe === 'membre');
    const affectationDuMembre = (compte) => lecteur.lire('affectations', (ligne) => ligne.user_id === compte.id
      && ligne.societe_id === moi.societe_id && ROLES_DE_MEMBRE.includes(ligne.role))[0] || null;

    const uuidDe = (etablissementId) => lecteur.un('etablissements', etablissementId).uuid;
    const etablissements = portee.map((id) => lecteur.un('etablissements', id)).map((etablissement) => {
      const compterLeRole = (role) => membres.filter((compte) => {
        const affectation = affectationDuMembre(compte);
        return compte.statut === 'actif' && affectation !== null && affectation.etablissement_id === etablissement.id && affectation.role === role;
      }).length;
      const fiche = {
        uuid: etablissement.uuid,
        code: etablissement.code,
        nom: etablissement.nom,
        ville: etablissement.ville,
        territoire: etablissement.territoire,
        statut: etablissement.statut,
        motif_fermeture: etablissement.motif_fermeture,
        est_etablissement_principal: voitTouteLaSociete ? etablissement.est_etablissement_principal : null,
        proprietaire_vend: etablissement.proprietaire_vend,
        periode_ouverte: lecteur.lire('periodes_activite', (ligne) => ligne.etablissement_id === etablissement.id && ligne.fin === null).length > 0,
        ferme_le: fermeLe(lecteur, etablissement),
        nombre_responsables: compterLeRole('responsable'),
        nombre_vendeurs: compterLeRole('vendeur'),
        nombre_observateurs: compterLeRole('observateur'),
      };
      ACTIVITES.forEach((activite) => {
        fiche[activite] = etablissement[activite];
      });
      return Object.freeze(fiche);
    });

    const lesMembres = [];
    if (moi.role_societe === 'proprietaire') {
      comptes.filter((compte) => compte.role_societe === 'administrateur').forEach((compte) => {
        const affectations = lecteur.lire('affectations', (ligne) => ligne.user_id === compte.id && ligne.societe_id === moi.societe_id);
        const tous = affectations.some((affectation) => affectation.etablissement_id === null);
        lesMembres.push(Object.freeze({
          uuid: compte.uuid,
          name: compte.name,
          role_societe: compte.role_societe,
          role: null,
          etablissement: null,
          etablissements: tous ? null : Object.freeze(affectations.map((affectation) => affectation.etablissement_id).sort((a, b) => a - b).map(uuidDe)),
          statut: compte.statut,
          derniere_connexion_le: compte.derniere_connexion_le,
          mot_de_passe_est_l_identifiant: voitLEquipe ? compte.mot_de_passe_est_l_identifiant : null,
        }));
      });
    }
    membres.forEach((compte) => {
      const affectation = affectationDuMembre(compte);
      if (affectation === null || !dansLaPortee.has(affectation.etablissement_id)) {
        return;
      }
      lesMembres.push(Object.freeze({
        uuid: compte.uuid,
        name: compte.name,
        role_societe: compte.role_societe,
        role: affectation.role,
        etablissement: uuidDe(affectation.etablissement_id),
        etablissements: null,
        statut: compte.statut,
        derniere_connexion_le: compte.derniere_connexion_le,
        mot_de_passe_est_l_identifiant: voitLEquipe ? compte.mot_de_passe_est_l_identifiant : null,
      }));
    });
    return Object.freeze({ etablissements: Object.freeze(etablissements), membres: Object.freeze(lesMembres) });
  }

  /**
   * Corps de LP-16. Société : les destinataires des notifications. Pour un événement de la liste, le propriétaire actif de la société
   * de l'acteur, sauf quand il est l'acteur lui-même ; seul son user_id (lecture interne, pour `prevenir`, qui ne sort
   * pas de la base). L'acteur est un compte connecté de la société, et l'établissement nommé, s'il y en a un, est de sa
   * société ; sinon Introuvable. L'enveloppe des écrans (LP.destinatairesNotifications) cherche cet établissement dans
   * la portée de la session avant de l'appeler.
   */
  function destinatairesNotifications(lecteur, acteur, { evenement, etablissement_id: etablissementId = null } = {}) {
    if (acteur === null || typeof acteur !== 'object' || !Number.isSafeInteger(acteur.user_id) || !Number.isSafeInteger(acteur.societe_id)) {
      throw new Introuvable();
    }
    const auteur = lecteur.un('users', acteur.user_id);
    if (auteur === null || auteur.societe_id !== acteur.societe_id || !EVENEMENTS_DES_NOTIFICATIONS.includes(evenement)) {
      throw new Introuvable();
    }
    if (etablissementId !== null) {
      const etablissement = Number.isSafeInteger(etablissementId) ? lecteur.un('etablissements', etablissementId) : null;
      if (etablissement === null || etablissement.societe_id !== acteur.societe_id) {
        throw new Introuvable();
      }
    }
    return Object.freeze(lecteur.lire('users', (ligne) => ligne.societe_id === acteur.societe_id && ligne.role_societe === 'proprietaire'
      && ligne.statut === 'actif' && ligne.id !== acteur.user_id).map((ligne) => Object.freeze({ user_id: ligne.id })));
  }

  return Object.freeze({ EVENEMENTS_DES_NOTIFICATIONS, adminEtablissementsEtMembres, destinatairesNotifications });
})());

const LP = (() => {
  'use strict';

  /* LP-01 */
  function adminEtablissementsEtMembres() {
    return __base.sortie.verifier(__base.lp.adminEtablissementsEtMembres(__base.moteur(), __base.session.courante()), 'LP-01');
  }

  /**
   * LP-16 pour les écrans : demande { evenement, etablissement? (uuid) } ; rend [{ destinataire: 'proprietaire' }], ou
   * une liste vide quand personne n'est prévenu. Le seul destinataire est le propriétaire : l'enveloppe le dit par ce
   * mot, jamais par l'uuid de son compte, que la session ne voit pas toujours (cahier/2, « Désignation d'une ligne ») ;
   * un autre destinataire est une erreur du code. L'établissement nommé est cherché dans la portée de la session : un
   * établissement de la société hors de la portée répond comme un établissement absent ou d'une autre société
   * (Introuvable), sans oracle d'existence.
   */
  /* LP-16 */
  function destinatairesNotifications(demande) {
    const session = __base.session.courante();
    if (session.user_id === null || demande === null || typeof demande !== 'object' || Array.isArray(demande)) {
      throw new Introuvable();
    }
    const lecteur = __base.moteur();
    let etablissementId = null;
    if (Object.prototype.hasOwnProperty.call(demande, 'etablissement') && demande.etablissement !== null) {
      const visible = typeof demande.etablissement === 'string'
        ? __base.lectures.creer(() => ({ lecteur, portee: __base.session.portee() })).parUuid('etablissements', demande.etablissement)
        : null;
      if (visible === null) {
        throw new Introuvable();
      }
      etablissementId = visible.id;
    }
    const destinataires = __base.lp.destinatairesNotifications(lecteur, { user_id: session.user_id, societe_id: session.societe_id }, {
      evenement: demande.evenement, etablissement_id: etablissementId,
    });
    return __base.sortie.verifier(Object.freeze(destinataires.map((destinataire) => {
      if (lecteur.un('users', destinataire.user_id).role_societe !== 'proprietaire') {
        throw new ErreurTechnique('LP-16 : un destinataire qui n\'est pas le propriétaire', { motif: 'lp' });
      }
      return Object.freeze({ destinataire: 'proprietaire' });
    })), 'LP-16');
  }

  return Object.freeze({ adminEtablissementsEtMembres, destinatairesNotifications });
})();
