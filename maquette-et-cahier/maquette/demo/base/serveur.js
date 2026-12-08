/* La seule fonction qui écrit (plan, 1.9) : serveur(geste, donnees, { jeton, origine }) rend une promesse. Dans un
   onglet, les appels passent un par un, dans une file : un appel ne commence qu'après la fin du précédent. Chaque appel,
   à son tour dans la file :
   1. s'inscrit au compteur, même s'il est refusé ensuite : { geste, origine }, gardé dans ce fichier ; serveur.appels()
      en rend une copie gelée, et seule la page de travail en mode test le remet à zéro (window.__piliqi : la page
      construite ne donne aux écrans qu'un serveur sans remise à zéro, build.py) ;
   2. contrôle l'origine (geste, systeme ou onglet), le geste (déclaré au catalogue), les données (un objet simple) et,
      quand le geste en porte un, la forme du jeton (un uuid) : sinon refus.base.structure ;
   3. contrôle la session (espace exigé ; sans session, introuvable ; un autre espace, page pas ouverte), puis
      l'autorisation quand le geste en nomme une par sa clé ;
   4. calcule l'empreinte de la demande ;
   5. appelle `avant` s'il existe (service simulé) : il fait d'abord les contrôles du geste qui ne dépendent pas du
      service, par enLectureSeule(controle), dans une transaction en lecture seule sur la base de l'onglet, jetée
      ensuite (un refus y arrête tout : le service n'est jamais appelé), puis appelle le service ; son résultat va à
      l'action dans outils.service, jamais dans les données, que l'écran ne complète donc pas ;
   6. passe par la porte de l'enregistrement (persistance.js : une transaction IndexedDB qui rattrape les autres
      onglets, prépare la transaction du moteur, écrit ses changements et ne la valide qu'une fois écrits ; en mémoire
      seule, tout de suite). Dans la transaction du moteur, toute la réponse se calcule et se vérifie avant la
      validation. D'abord, la transaction en lecture seule (une écriture ou un tirage lève et annule tout) : la session
      de nouveau, sur les tables à jour, puis l'autorisation (par sa clé ou par la fonction du geste) ; la cible d'un
      geste à jeton, qui porte tout contrôle sur l'auteur (portée, autorisations, cases qu'il peut donner), la même
      pour une demande neuve et pour un rejeu, et qui ne rend que des données (ni fonction, ni transaction, ni
      lecteur) ; la trace du jeton. Même jeton, même compte, même geste, même empreinte : la ligne de la trace
      (resultat_type, resultat_id) se relit dans la portée de la session, introuvable quand l'auteur ne la voit plus,
      puis le rejeu rend le résultat déjà enregistré sans la transaction, toujours en lecture seule, et sa réponse se
      publie de même ; un autre compte, geste ou empreinte, refus.jeton.autre_demande. Sans trace, l'action (celle d'un
      geste à jeton lève quand elle lit un droit de son auteur : ce contrôle va dans la cible, que le rejeu refait),
      puis l'inscription du jeton (le résultat sous son nom polymorphe). Enfin le résultat publié (une ligne rejouée
      que l'auteur ne voit pas est introuvable ; d'un geste à jeton, seulement les champs de la forme de sa réponse,
      dans son ordre : chaque référence relue dans la portée de la session, introuvable sinon ; chaque colonne de la
      ligne du résultat lue par le serveur sur cette ligne, relue dans la portée et projetée comme Lire la montre ;
      aucun uuid dans un champ 'valeur'), la confirmation (sur la réponse mise en forme, pour un geste à jeton) et la
      réponse entière, vérifiées : une clé interdite, une clé symbole ou une erreur du geste annule la transaction ;
   7. écrit ou efface la session, pour les seuls gestes qui la changent, une fois les contrôles différés de la
      transaction passés et avant sa validation : une écriture de la session qui échoue jette la transaction, et le
      refus dit vrai, rien n'est écrit ; jusqu'à la validation, l'onglet lit encore la session d'avant
      (Session.courante, Lire) ; une validation qui échoue ensuite (écriture IndexedDB annulée) remet la session d'avant
      (base/session.js, la plume) ;
   8. une fois la transaction validée, annonce son numéro aux autres onglets ; une erreur de l'annonce va à la
      console : rien d'après la validation ne change un succès en refus ;
   9. rend la réponse calculée à l'étape 6, { ok: true, resultat, rejoue, confirmation }, ou { ok: false, refus: {
      cle_message, parametres, regle } } ; le résultat, sans la session, désigne sa ligne par { type (son nom
      polymorphe, ou le nom de sa table quand elle n'en a pas), uuid }, jamais par son id, et aucune réponse ne porte
      une clé « id », une clé qui finit par « _id », une colonne secrète (cahier/2, « Désignation d'une ligne ») ni une
      clé symbole ; une erreur du code, rendue en refus.base.structure.

   Chaque refus passe par le catalogue des messages, en français : refus d'une règle de la base (refus.<table>.<règle>),
   refus d'une action (refus.<domaine>.<motif>), autorisation manquante (refus.autorisation, avec le libellé de
   l'autorisation), page introuvable, page pas ouverte. Une erreur technique, ou une clé absente du catalogue, rend
   refus.base.structure ; son détail va à la console, jamais à l'écran.

   L'empreinte de la demande est Empreinte.sha256(Empreinte.json({ geste, donnees })), sans le jeton. */
const serveur = (() => {
  'use strict';

  const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/u;
  /** Un uuid n'importe où dans un texte, en minuscules ou en majuscules (PostgreSQL lit les deux comme le même uuid). */
  const UUID_DANS_UN_TEXTE = /[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/iu;
  const ORIGINES = Object.freeze(['geste', 'systeme', 'onglet']);
  const plume = Session.prendreLaPlume();
  /** Le compteur des appels de l'onglet, { geste, origine } gelés, que serveur.appels() copie. */
  const appels = [];
  /** Les tables des droits d'un compte : ses affectations, les cases de ses affectations, ses autorisations de société. */
  const TABLES_DES_DROITS = Object.freeze(['affectations', 'autorisations_affectations', 'autorisations_societe']);

  /** La porte de l'enregistrement en mémoire seule : la transaction préparée se valide tout de suite. */
  const PORTE_EN_MEMOIRE = Object.freeze({
    mode: 'memoire',
    ecrire(preparer) {
      try {
        const preparee = preparer(__base.moteur());
        preparee.valider();
        return Promise.resolve({ resultat: preparee.resultat, changements: preparee.changements, n: null });
      } catch (erreur) {
        return Promise.reject(erreur);
      }
    },
    rattraper() {
      return Promise.resolve(null);
    },
  });

  let porte = PORTE_EN_MEMOIRE;
  let annonce = null;
  let consigner = (texte, detail) => {
    if (typeof console !== 'undefined' && typeof console.error === 'function') {
      console.error(texte, detail);
    }
  };
  let file = Promise.resolve();

  function estObjetSimple(valeur) {
    if (valeur === null || typeof valeur !== 'object' || Array.isArray(valeur)) {
      return false;
    }
    const prototype = Object.getPrototypeOf(valeur);
    return prototype === null || (Object.getPrototypeOf(prototype) === null && Object.prototype.toString.call(valeur) === '[object Object]');
  }

  /**
   * Vrai quand la valeur n'est que des données, à toute profondeur : null, un texte, un nombre fini, un booléen, ou un
   * tableau ou un objet simple dont chaque propriété est une valeur (aucun accesseur, aucun symbole) de données, sans
   * cycle. Une fonction, ou un objet qui en porte une (une transaction, un lecteur), n'en est pas : rien ne passe par
   * elle de la cible au rejeu. Un accesseur n'a pas de valeur dans sa description : il se lit comme undefined, qui
   * n'est pas une donnée.
   */
  function donneesSeules(valeur, parents = []) {
    if (valeur === null || typeof valeur === 'string' || typeof valeur === 'boolean') {
      return true;
    }
    if (typeof valeur === 'number') {
      return Number.isFinite(valeur);
    }
    if (typeof valeur !== 'object' || parents.includes(valeur) || (!Array.isArray(valeur) && !estObjetSimple(valeur))) {
      return false;
    }
    if (Object.getOwnPropertySymbols(valeur).length > 0) {
      return false;
    }
    return Object.getOwnPropertyNames(valeur).every((cle) => {
      if (Array.isArray(valeur) && cle === 'length') {
        return true;
      }
      return donneesSeules(Object.getOwnPropertyDescriptor(valeur, cle).value, [...parents, valeur]);
    });
  }

  /** Une session sans compte n'ouvre rien : introuvable ; un autre espace que celui du geste : page pas ouverte. */
  function verifierLEspace(definition, session) {
    if (definition.espaces.includes(session.espace)) {
      return;
    }
    if (session.user_id === null) {
      throw new Introuvable();
    }
    throw new RefusAutorisation({ autorisation: 'page.pas_ouverte' });
  }

  function verifierLAutorisation(lecteur, session, cle) {
    if (session.user_id === null) {
      throw new Introuvable();
    }
    const compte = lecteur.un('users', session.user_id);
    if (!__base.droits.peut(lecteur, compte, cle, session.etablissement_id)) {
      throw new RefusAutorisation({ autorisation: cle });
    }
  }

  /** Consigne à la console sans jamais lever : une console défaillante ne change aucune réponse. */
  function consignerSansLever(texte, detail) {
    try {
      consigner(texte, detail);
      return true;
    } catch (erreur) {
      return false;
    }
  }

  function structure(detail) {
    consignerSansLever('PILIQI (démonstration) : refus.base.structure', detail);
    return Object.freeze({ cle_message: 'refus.base.structure', parametres: Object.freeze({}), regle: null });
  }

  /** Le refus d'une erreur, traduit par le catalogue. */
  function refusDe(erreur) {
    try {
      if (erreur instanceof RefusBase) {
        if (!Messages.existe(erreur.cle_message)) {
          return structure({ regle: erreur.regle, table: erreur.table, parametres: erreur.parametres });
        }
        return Object.freeze({ cle_message: erreur.cle_message, parametres: erreur.parametres, regle: erreur.regle });
      }
      if (erreur instanceof RefusMetier) {
        if (!Messages.existe(erreur.cle_message)) {
          return structure({ cle_message: erreur.cle_message });
        }
        return Object.freeze({ cle_message: erreur.cle_message, parametres: erreur.parametres, regle: null });
      }
      if (erreur instanceof RefusAutorisation) {
        if (typeof erreur.autorisation === 'string' && erreur.autorisation.startsWith('page.')) {
          if (!Messages.existe(erreur.autorisation)) {
            return structure({ autorisation: erreur.autorisation });
          }
          return Object.freeze({ cle_message: erreur.autorisation, parametres: Object.freeze({}), regle: null });
        }
        const libelle = __base.droits.libelle(__base.moteur(), erreur.autorisation);
        return Object.freeze({ cle_message: 'refus.autorisation', parametres: Object.freeze({ autorisation: libelle }), regle: null });
      }
      if (erreur instanceof Introuvable) {
        return Object.freeze({ cle_message: 'page.introuvable', parametres: Object.freeze({}), regle: null });
      }
      return structure({ message: erreur && erreur.message, detail: erreur && erreur.detail });
    } catch (autre) {
      return structure({ message: autre && autre.message, origine: erreur && erreur.message });
    }
  }

  /** Le jeton de la demande et sa trace : la table de la portée du jeton, et les colonnes qui la situent. */
  function porteeDuJeton(definition, session) {
    if (definition.jeton === 'etablissement') {
      if (session.etablissement_id === null) {
        throw new ErreurTechnique('jeton d\'établissement hors du panneau d\'un établissement', { motif: 'jeton' });
      }
      return { table: 'actions_traitees', colonne: 'etablissement_id', valeur: session.etablissement_id };
    }
    return { table: 'actions_traitees_de_la_societe', colonne: 'societe_id', valeur: session.societe_id };
  }

  /**
   * Les lignes d'une table que la demande de la trace a créées : celles qui gardent son jeton et son empreinte
   * (jeton_de_creation, empreinte_de_creation), dans la portée de son jeton. Seul le rejeu les lit, pour l'auteur même
   * de la demande (la trace porte son compte), et seulement dans une table qui garde ces deux colonnes.
   */
  function ecritsParLaDemande(tx, portee, trace, table) {
    const definition = SCHEMA.tables[table];
    const colonnes = definition === undefined ? {} : definition.colonnes;
    if (colonnes.jeton_de_creation === undefined || colonnes.empreinte_de_creation === undefined || colonnes[portee.colonne] === undefined) {
      throw new ErreurTechnique(`${table} ne garde pas le jeton de la demande qui a créé ses lignes`, { motif: 'jeton' });
    }
    return Object.freeze(tx.lire(table, (ligne) => ligne[portee.colonne] === portee.valeur
      && ligne.jeton_de_creation === trace.jeton && ligne.empreinte_de_creation === trace.empreinte_demande));
  }

  /**
   * Le rejeu d'une demande déjà traitée, appelé dans la transaction en lecture seule : la ligne de la trace
   * (resultat_type, resultat_id) se relit dans la portée de la session, et l'auteur qui ne la voit plus reçoit
   * Introuvable, la réponse d'une donnée absente, sans rien d'elle. Le rejeu du geste ne reçoit pas la transaction :
   * seulement ses lectures dans la portée (outils.lire), la ligne relue (outils.resultat) et les lignes que cette
   * demande a créées (outils.ecritsParLaDemande).
   */
  function rejouer(tx, definition, portee, trace, donnees, session, outils) {
    const table = __base.polymorphes.tableDe(trace.resultat_type);
    const ligne = table === null || trace.resultat_id === null ? null : outils.lire.un(table, trace.resultat_id);
    if (ligne === null) {
      throw new Introuvable();
    }
    return definition.rejouer(trace, donnees, session, Object.freeze({
      ...outils,
      resultat: ligne,
      ecritsParLaDemande: (nom) => ecritsParLaDemande(tx, portee, trace, nom),
    }));
  }

  /**
   * Lève quand des lignes que lit l'action d'un geste à jeton sont des droits de son auteur (son affectation, une case
   * de son affectation, une autorisation de société) : un contrôle de l'auteur va dans la cible, que le rejeu refait
   * (plan, 1.9) ; rend les lignes.
   */
  function sansLesDroitsDeLAuteur(tx, auteurId, table, lignes) {
    if (!TABLES_DES_DROITS.includes(table) || lignes.length === 0) {
      return lignes;
    }
    const affectations = table === 'autorisations_affectations'
      ? new Set(tx.lire('affectations', (ligne) => ligne.user_id === auteurId).map((ligne) => ligne.id))
      : null;
    const deLAuteur = (ligne) => (affectations === null ? ligne.user_id === auteurId : affectations.has(ligne.affectation_id));
    if (lignes.some(deLAuteur)) {
      throw new ErreurTechnique(`l'action d'un geste à jeton lit un droit de son auteur (${table}) : ce contrôle va dans la cible, que le rejeu refait`, { motif: 'gestes' });
    }
    return lignes;
  }

  /** La transaction que reçoit l'action d'un geste à jeton : la même, sauf ses lectures des droits de l'auteur. */
  function transactionDeLAction(tx, auteurId) {
    return Object.freeze({
      ...tx,
      lire: (table, filtre) => sansLesDroitsDeLAuteur(tx, auteurId, table, tx.lire(table, filtre)),
      un: (table, cle) => {
        const ligne = tx.un(table, cle);
        sansLesDroitsDeLAuteur(tx, auteurId, table, ligne === null ? [] : [ligne]);
        return ligne;
      },
    });
  }

  /** Les lectures dans la portée que reçoit l'action d'un geste à jeton : les mêmes, sauf les droits de l'auteur. */
  function lecturesDeLAction(lire, tx, auteurId) {
    const une = (ligne, table) => {
      sansLesDroitsDeLAuteur(tx, auteurId, table, ligne === null ? [] : [ligne]);
      return ligne;
    };
    return Object.freeze({
      ici: (table, filtre) => sansLesDroitsDeLAuteur(tx, auteurId, table, lire.ici(table, filtre)),
      un: (table, cle) => une(lire.un(table, cle), table),
      parUuid: (table, uuid) => une(lire.parUuid(table, uuid), table),
      ou: (table, predicat) => sansLesDroitsDeLAuteur(tx, auteurId, table, lire.ou(table, predicat)),
      compter: (table, filtre) => sansLesDroitsDeLAuteur(tx, auteurId, table, lire.ici(table, filtre)).length,
    });
  }

  /**
   * Les contrôles d'un geste avant son service (avant) : enLectureSeule(controle) appelle controle(tx, outils) dans une
   * transaction en lecture seule sur la base de l'onglet, préparée puis jetée, et rend son résultat, des données
   * seulement. Les outils : lire, les lectures dans la portée de la session ; moi, son compte. Un refus, ou une écriture
   * (qui lève), arrête le geste avant le service. L'action refait ces contrôles dans sa transaction, sur les tables à
   * jour.
   */
  function controlerEnLectureSeule(geste, session) {
    return (controle) => {
      if (typeof controle !== 'function') {
        throw new ErreurTechnique(`${geste} : enLectureSeule(controle) reçoit une fonction`, { motif: 'gestes' });
      }
      const preparee = __base.moteur().preparer((tx) => tx.enLectureSeule(() => controle(tx, Object.freeze({
        lire: __base.outils.lirePour(tx, session),
        moi: session.user_id === null ? null : tx.un('users', session.user_id),
      }))));
      preparee.jeter();
      if (!donneesSeules(preparee.resultat)) {
        throw new ErreurTechnique(`${geste} : les contrôles d'avant le service ne rendent que des données`, { motif: 'gestes' });
      }
      return preparee.resultat;
    };
  }

  /**
   * Ce qui se contrôle dans la transaction en lecture seule, avant toute écriture : la session de nouveau, sur les
   * tables à jour, l'autorisation, la cible (des données seulement) et la trace du jeton. Rend { session, base, cible,
   * portee, deja }.
   */
  function controler(tx, definition, geste, demande) {
    const { donnees, empreinte, jeton } = demande;
    const brute = plume.brute();
    const session = brute === null ? __base.sessions.PUBLIQUE : (__base.sessions.valider(tx, brute) || __base.sessions.PUBLIQUE);
    verifierLEspace(definition, session);
    if (typeof definition.autorisation === 'string') {
      verifierLAutorisation(tx, session, definition.autorisation);
    } else if (typeof definition.autorisation === 'function') {
      const manquante = definition.autorisation(session, donnees, tx);
      if (manquante !== null) {
        throw new RefusAutorisation({ autorisation: manquante });
      }
    }
    const base = {
      lire: __base.outils.lirePour(tx, session),
      moi: session.user_id === null ? null : tx.un('users', session.user_id),
      empreinte,
      jeton,
    };
    const cible = definition.cible === null ? null : definition.cible(tx, donnees, session, Object.freeze({ ...base, cible: null }));
    if (!donneesSeules(cible)) {
      throw new ErreurTechnique(`${geste} : la cible ne rend que des données (ni fonction, ni transaction, ni lecteur)`, { motif: 'gestes' });
    }
    const portee = definition.jeton === null ? null : porteeDuJeton(definition, session);
    const deja = portee === null ? null : (tx.lire(portee.table, (ligne) => ligne[portee.colonne] === portee.valeur && ligne.jeton === jeton)[0] || null);
    return { session, base, cible, portee, deja };
  }

  /**
   * Le corps de la transaction du moteur : les contrôles en lecture seule, puis le rejeu (en lecture seule, jusqu'à la
   * réponse) ou l'action et l'inscription du jeton, puis la réponse entière, confirmation comprise, vérifiée avant la
   * validation. Rend { reponse, session } : la session, que seule la plume écrit, ne sort pas dans la réponse.
   */
  function executer(tx, definition, geste, demande) {
    const { donnees, service, empreinte, jeton } = demande;
    const { session, base, cible, portee, deja } = tx.enLectureSeule(() => controler(tx, definition, geste, demande));
    const outils = Object.freeze({ ...base, cible, service });
    const lectures = lecturesDeLaReponse(tx, session, outils.lire);
    if (deja !== null) {
      if (deja.empreinte_demande !== empreinte || deja.user_id !== session.user_id || deja.action !== geste) {
        throw new RefusMetier({ cle_message: 'refus.jeton.autre_demande' });
      }
      return tx.enLectureSeule(() => repondre(tx, definition, geste, donnees, rejouer(tx, definition, portee, deja, donnees, session, outils), true, lectures));
    }
    const resultat = portee === null
      ? definition.action(tx, donnees, session, outils)
      : definition.action(transactionDeLAction(tx, session.user_id), donnees, session, Object.freeze({ ...outils, lire: lecturesDeLAction(outils.lire, tx, session.user_id) }));
    if (portee !== null) {
      tx.inserer(portee.table, {
        societe_id: session.societe_id,
        [portee.colonne]: portee.valeur,
        jeton,
        action: geste,
        user_id: session.user_id,
        empreinte_demande: empreinte,
        resultat_type: __base.polymorphes.nomDe(resultat.type),
        resultat_id: resultat.id,
        created_at: tx.maintenant(),
      });
    }
    return repondre(tx, definition, geste, donnees, resultat, false, lectures);
  }

  /**
   * Les deux lectures de la réponse, dans la portée de la session et sur la transaction (les écritures de l'action
   * comprises) : dansLaPortee, les lignes entières (outils.lire), qui relit une ligne désignée ; commeLire, les lignes
   * projetées comme Lire les montre aux écrans (sans id ; une colonne « vue de la société » ou « vue de l'équipe » null
   * au lecteur qu'elle ne nomme pas), qui lit les colonnes de la ligne du résultat ({ colonne }).
   */
  function lecturesDeLaReponse(tx, session, lire) {
    return Object.freeze({
      dansLaPortee: lire,
      commeLire: __base.lectures.publique(() => ({ lecteur: tx, portee: __base.sessions.porteeDe(tx, session) })),
    });
  }

  /**
   * La réponse d'un succès, vérifiée : le résultat publié, puis la confirmation, et la réponse entière ; rend
   * { reponse, session }. La confirmation d'un geste à jeton se calcule sur la réponse mise en forme, exactement ce qui
   * sort (confirmation(reponse)), jamais sur le résultat brut ; celle d'un geste sans jeton, sur le résultat publié et
   * les données de la demande (confirmation(resultat, donnees)).
   */
  function repondre(tx, definition, geste, donnees, resultat, rejoue, lectures) {
    const { publie, session } = publier(tx, definition, geste, resultat, rejoue, lectures);
    let confirmation = null;
    if (definition.confirmation !== null) {
      confirmation = definition.jeton === null ? definition.confirmation(publie, donnees) : definition.confirmation(publie);
    }
    const reponse = Object.freeze({
      ok: true,
      resultat: publie,
      rejoue,
      confirmation: confirmation === null ? null : Object.freeze(confirmation),
    });
    __base.sortie.verifier(reponse, 'réponse du serveur');
    return Object.freeze({ reponse, session });
  }

  /** Le type d'une table dans une réponse : son nom polymorphe (cahier/2), ou son nom quand elle n'en a pas. */
  function typePublic(table) {
    return Object.values(SCHEMA.nomsPolymorphes).includes(table) ? __base.polymorphes.nomDe(table) : table;
  }

  /**
   * Vrai quand des données (donneesSeules : sans cycle) portent un uuid, dans un texte ou dans une clé, à toute
   * profondeur.
   */
  function porteUnUuid(valeur) {
    if (typeof valeur === 'string') {
      return UUID_DANS_UN_TEXTE.test(valeur);
    }
    if (valeur === null || typeof valeur !== 'object') {
      return false;
    }
    return Object.entries(valeur).some(([cle, sous]) => UUID_DANS_UN_TEXTE.test(cle) || porteUnUuid(sous));
  }

  /** Vrai pour un champ de la forme qui lit une colonne de la ligne du résultat ({ colonne }). */
  function estUneColonne(sorte) {
    return typeof sorte === 'object' && Object.prototype.hasOwnProperty.call(sorte, 'colonne');
  }

  /**
   * La valeur d'un champ 'valeur' ou { reference } que rend l'action ou le rejeu : une valeur qui n'est pas des données,
   * ou un champ 'valeur' qui porte un uuid (une ligne se désigne par { reference }, relue dans la portée), est une erreur
   * du code ; une référence est null ou l'uuid d'une ligne de sa table que la session voit, relue dans la portée de la
   * session, sinon Introuvable, sans rien rendre.
   */
  function valeurRendue(geste, champ, sorte, valeur, lectures) {
    if (sorte === 'valeur') {
      if (!donneesSeules(valeur)) {
        throw new ErreurTechnique(`${geste} : le champ ${champ} de la réponse n'est pas une valeur de données`, { motif: 'gestes' });
      }
      if (porteUnUuid(valeur)) {
        throw new ErreurTechnique(`${geste} : le champ ${champ} de la réponse porte un uuid, que jamais un champ 'valeur' ne porte : une ligne se désigne par { reference }`, { motif: 'gestes' });
      }
      return valeur;
    }
    if (valeur === null) {
      return null;
    }
    if (typeof valeur !== 'string') {
      throw new ErreurTechnique(`${geste} : le champ ${champ} de la réponse désigne une ligne de ${sorte.reference} par son uuid`, { motif: 'gestes' });
    }
    if (lectures.dansLaPortee.parUuid(sorte.reference, valeur) === null) {
      throw new Introuvable();
    }
    return valeur;
  }

  /**
   * La ligne du résultat ({ type: table, uuid }) telle que Lire la montre à la session, pour une forme qui en lit des
   * colonnes : relue dans la portée de la session et projetée (une colonne « vue de la société » ou « vue de l'équipe »
   * vaut null au lecteur qu'elle ne nomme pas), jamais lue telle quelle dans la transaction ; Introuvable quand la
   * session ne la voit pas. Un résultat d'une autre table que celle que le geste déclare (resultat) est une erreur du
   * code.
   */
  function ligneCommeLire(definition, geste, lectures, { type, uuid }) {
    if (type !== definition.resultat) {
      throw new ErreurTechnique(`${geste} : le résultat est une ligne de ${type}, et la forme de la réponse lit les colonnes d'une ligne de ${definition.resultat}`, { motif: 'gestes' });
    }
    const ligne = lectures.commeLire.parUuid(type, uuid);
    if (ligne === null) {
      throw new Introuvable();
    }
    return ligne;
  }

  /**
   * Les champs du résultat d'un geste à jeton, tenus à la forme de sa réponse (definition.reponse), dans son ordre :
   * un champ que la forme ne déclare pas, ou un champ { colonne } que l'action ou le rejeu rend, est une erreur du code ;
   * un champ 'valeur' ou { reference } sort quand l'action ou le rejeu le rend (valeurRendue) ; un champ { colonne }
   * sort toujours, lu par le serveur sur la seule ligne du résultat (`ligne`, { type: table, uuid }), telle que Lire la
   * montre à la session (ligneCommeLire).
   */
  function champsDeLaForme(definition, geste, champs, lectures, ligne) {
    const forme = definition.reponse;
    Object.keys(champs).forEach((champ) => {
      if (!Object.prototype.hasOwnProperty.call(forme, champ)) {
        throw new ErreurTechnique(`${geste} : le champ ${champ} n'est pas dans la forme de la réponse`, { motif: 'gestes' });
      }
      if (estUneColonne(forme[champ])) {
        throw new ErreurTechnique(`${geste} : le champ ${champ} de la réponse est une colonne de la ligne du résultat, que le serveur lit lui-même : ni l'action ni le rejeu ne le rendent`, { motif: 'gestes' });
      }
    });
    const lue = definition.resultat === null ? null : ligneCommeLire(definition, geste, lectures, ligne);
    return Object.fromEntries(Object.entries(forme)
      .filter(([champ, sorte]) => estUneColonne(sorte) || Object.prototype.hasOwnProperty.call(champs, champ))
      .map(([champ, sorte]) => [champ, estUneColonne(sorte) ? lue[sorte.colonne] : valeurRendue(geste, champ, sorte, champs[champ], lectures)]));
  }

  /**
   * Le résultat d'une action tel que la réponse le porte, vérifié dans la transaction (une clé interdite annule tout) :
   * { type (table), id, ... } devient { type (typePublic), uuid, ... } ; la session, que seule la plume lit, reste à part.
   * Au rejeu, la ligne rendue se lit dans la portée de la session : une ligne que l'auteur ne voit pas est introuvable.
   * Le résultat d'un geste à jeton ne porte que les champs de la forme de sa réponse, à la demande neuve comme au rejeu.
   * Aucun résultat, à la demande neuve comme au rejeu, ne porte une clé symbole, que la forme ne lit pas et que le reste
   * de l'objet recopierait : ici, au premier niveau ; plus bas, __base.sortie.verifier la refuse.
   */
  function publier(tx, definition, geste, resultat, rejoue, lectures) {
    if (resultat === null || typeof resultat !== 'object' || Array.isArray(resultat) || typeof resultat.type !== 'string' || resultat.id === undefined) {
      throw new ErreurTechnique(`${geste} : l'action rend un objet { type, id, ... }`, { motif: 'gestes' });
    }
    if (Object.getOwnPropertySymbols(resultat).length > 0) {
      throw new ErreurTechnique(`${geste} : le résultat porte une clé symbole, que la forme de la réponse ne lirait pas`, { motif: 'gestes' });
    }
    const { type, id, session, ...autres } = resultat;
    const colonne = __base.lectures.designation(type);
    const ligne = colonne === null ? null : tx.un(type, id);
    if (ligne === null) {
      throw new ErreurTechnique(`${geste} : le résultat ${type} n'a pas d'uuid`, { motif: 'gestes' });
    }
    if (rejoue && lectures.dansLaPortee.un(type, id) === null) {
      throw new Introuvable();
    }
    const uuid = ligne[colonne];
    const champs = definition.reponse === null ? autres : champsDeLaForme(definition, geste, autres, lectures, { type, uuid });
    const publie = Object.freeze({ type: typePublic(type), uuid, ...champs });
    __base.sortie.verifier(publie, `résultat de ${geste}`);
    return { publie, session: session === undefined ? null : session };
  }

  /** Le refus, vérifié : aucune clé interdite (id, *_id, colonne secrète) n'en sort ; sinon refus.base.structure. */
  function reponseDeRefus(erreur) {
    const valeur = { ok: false, refus: refusDe(erreur) };
    try {
      return Object.freeze(__base.sortie.verifier(valeur, 'réponse du serveur'));
    } catch (autre) {
      return Object.freeze({ ok: false, refus: structure({ message: autre && autre.message }) });
    }
  }

  /** Annonce une transaction validée aux autres onglets ; une erreur de l'annonce va à la console, jamais à la réponse. */
  function annoncer(n) {
    if (n === null || annonce === null) {
      return;
    }
    try {
      annonce(n);
    } catch (erreur) {
      consignerSansLever('PILIQI (démonstration) : annonce impossible aux autres onglets', { message: erreur && erreur.message });
    }
  }

  async function traiter(geste, donnees, options) {
    const origine = options.origine === undefined ? 'geste' : options.origine;
    appels.push(Object.freeze({ geste, origine }));
    try {
      if (!ORIGINES.includes(origine)) {
        throw new ErreurTechnique(`origine inconnue : ${origine}`, { motif: 'serveur' });
      }
      const definition = GESTES.definition(geste);
      if (definition === null) {
        throw new ErreurTechnique(`geste absent du catalogue : ${geste}`, { motif: 'serveur' });
      }
      if (!estObjetSimple(donnees)) {
        throw new ErreurTechnique(`${geste} : les données sont un objet`, { motif: 'serveur' });
      }
      const jeton = definition.jeton === null ? null : options.jeton;
      if (definition.jeton !== null && (typeof jeton !== 'string' || !UUID.test(jeton))) {
        throw new ErreurTechnique(`${geste} : jeton absent ou mal formé`, { motif: 'jeton' });
      }
      const session = __base.session.courante();
      verifierLEspace(definition, session);
      if (typeof definition.autorisation === 'string') {
        verifierLAutorisation(__base.moteur(), session, definition.autorisation);
      }
      const empreinte = Empreinte.sha256(Empreinte.json({ geste, donnees }));
      const service = definition.avant === null ? null : await definition.avant(donnees, session, controlerEnLectureSeule(geste, session));
      if (!donneesSeules(service)) {
        throw new ErreurTechnique(`${geste} : avant ne rend que des données`, { motif: 'gestes' });
      }
      const demande = Object.freeze({ donnees, service, empreinte, jeton });
      let ecriture = null;
      let ecrit;
      try {
        ecrit = await porte.ecrire((moteur) => {
          const preparee = moteur.preparer((tx) => executer(tx, definition, geste, demande));
          if (!definition.session) {
            return preparee;
          }
          try {
            ecriture = plume.remplacer(preparee.resultat.session);
          } catch (erreur) {
            preparee.jeter();
            throw erreur;
          }
          /* La session écrite ne se lit qu'une fois la transaction validée ; jetée, la session d'avant revient. */
          return Object.freeze({
            resultat: preparee.resultat,
            changements: preparee.changements,
            valider() {
              preparee.valider();
              ecriture.valider();
            },
            jeter() {
              try {
                preparee.jeter();
              } finally {
                ecriture.annuler();
              }
            },
          });
        });
      } catch (erreur) {
        if (ecriture !== null) {
          ecriture.annuler();
        }
        throw erreur;
      }
      annoncer(ecrit.n);
      return ecrit.resultat.reponse;
    } catch (erreur) {
      return reponseDeRefus(erreur);
    }
  }

  /** serveur(geste, donnees, { jeton, origine }) : la promesse de la réponse, dans la file de l'onglet. */
  function appeler(geste, donnees = {}, options = {}) {
    const promesse = file.then(() => traiter(geste, donnees, options || {}));
    file = promesse.then(() => undefined, () => undefined);
    return promesse;
  }

  /**
   * Rattrape les transactions des autres onglets, dans la file, avec l'origine « onglet » ; rend le numéro atteint. Un
   * rattrapage qui échoue rejette la promesse : Onglets.rattraper, seul à l'appeler, garde l'erreur et l'écrit à la
   * console ; la file, elle, continue.
   */
  function rattraper() {
    const promesse = file.then(() => {
      appels.push(Object.freeze({ geste: 'onglet.rattraper', origine: 'onglet' }));
      return porte.rattraper();
    });
    file = promesse.then(() => undefined, () => undefined);
    return promesse;
  }

  /** Fait passer une tâche de la persistance dans la file (réinitialisation), sans l'inscrire au compteur. */
  function dansLaFile(tache) {
    const promesse = file.then(tache);
    file = promesse.then(() => undefined, () => undefined);
    return promesse;
  }

  __base.definir('serveur', Object.freeze({
    brancherPorte(nouvelle) {
      if (nouvelle === null || typeof nouvelle !== 'object' || typeof nouvelle.ecrire !== 'function' || typeof nouvelle.rattraper !== 'function') {
        throw new ErreurTechnique('la porte de l\'enregistrement a ecrire et rattraper', { motif: 'serveur' });
      }
      porte = nouvelle;
    },
    porteEnMemoire: () => {
      porte = PORTE_EN_MEMOIRE;
    },
    brancherAnnonce(fonction) {
      if (fonction !== null && typeof fonction !== 'function') {
        throw new ErreurTechnique('l\'annonce est une fonction', { motif: 'serveur' });
      }
      annonce = fonction;
    },
    brancherConsole(fonction) {
      if (typeof fonction !== 'function') {
        throw new ErreurTechnique('la console est une fonction', { motif: 'serveur' });
      }
      consigner = fonction;
    },
    rattraper,
    dansLaFile,
    mode: () => porte.mode,
  }));

  /** Les appels inscrits au compteur de l'onglet : une copie gelée, que rien ne change. */
  appeler.appels = () => Object.freeze([...appels]);
  /**
   * Remet le compteur à zéro. La page construite ne la donne pas aux écrans (build.py, SERVEUR_DES_ECRANS) : seul
   * window.__piliqi.compteur.remettre, en mode test de la page de travail, l'appelle (demonstration.js).
   */
  appeler.remettreLeCompteur = () => {
    appels.length = 0;
  };
  return Object.freeze(appeler);
})();
