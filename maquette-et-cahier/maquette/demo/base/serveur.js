/* La seule fonction qui écrit (plan, 1.9) : serveur(geste, donnees, { jeton, origine }) rend une promesse. Dans un
   onglet, les appels passent un par un, dans une file : un appel ne commence qu'après la fin du précédent. Chaque appel,
   à son tour dans la file :
   1. s'inscrit au compteur (__appelsServeur : { geste, origine }), même s'il est refusé ensuite ;
   2. contrôle l'origine (geste, systeme ou onglet), le geste (déclaré au catalogue), les données (un objet simple) et,
      quand le geste en porte un, la forme du jeton (un uuid) : sinon refus.base.structure ;
   3. contrôle la session (espace exigé ; sans session, introuvable ; un autre espace, page pas ouverte), puis
      l'autorisation quand le geste en nomme une par sa clé ;
   4. calcule l'empreinte de la demande ;
   5. appelle `avant` s'il existe (service simulé), dont le résultat s'ajoute aux données ;
   6. passe par la porte de l'enregistrement (persistance.js : une transaction IndexedDB qui rattrape les autres
      onglets, prépare la transaction du moteur, écrit ses changements et ne la valide qu'une fois écrits ; en mémoire
      seule, tout de suite) ; dans la transaction du moteur : la session de nouveau, sur les tables à jour, puis
      l'autorisation (par sa clé ou par la fonction du geste), la cible d'un geste à jeton (portée et autorisation,
      les mêmes contrôles pour une demande neuve et pour un rejeu), le jeton (même jeton, même compte, même geste,
      même empreinte : le résultat déjà enregistré, sans rien écrire ; sinon refus.jeton.autre_demande), l'action,
      l'inscription du jeton (le résultat sous son nom polymorphe) ;
   7. écrit ou efface la session, pour les seuls gestes qui la changent ;
   8. annonce le numéro de la transaction aux autres onglets ;
   9. rend { ok: true, resultat, rejoue, confirmation } ou { ok: false, refus: { cle_message, parametres, regle } } ;
      le résultat, sans la session, désigne sa ligne par { type (son nom polymorphe, ou le nom de sa table quand elle
      n'en a pas), uuid }, jamais par son id, et aucune réponse ne porte une clé « id », une clé qui finit par « _id » ni
      une colonne secrète (cahier/2, « Désignation d'une ligne ») : le résultat se vérifie dans la transaction, qu'une
      telle clé annule, puis la réponse entière ; une erreur du code, rendue en refus.base.structure.

   Chaque refus passe par le catalogue des messages, en français : refus d'une règle de la base (refus.<table>.<règle>),
   refus d'une action (refus.<domaine>.<motif>), autorisation manquante (refus.autorisation, avec le libellé de
   l'autorisation), page introuvable, page pas ouverte. Une erreur technique, ou une clé absente du catalogue, rend
   refus.base.structure ; son détail va à la console, jamais à l'écran.

   L'empreinte de la demande est Empreinte.sha256(Empreinte.json({ geste, donnees })), sans le jeton. */
const serveur = (() => {
  'use strict';

  const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/u;
  const ORIGINES = Object.freeze(['geste', 'systeme', 'onglet']);
  const plume = Session.prendreLaPlume();

  if (!Array.isArray(globalThis.__appelsServeur)) {
    globalThis.__appelsServeur = [];
  }

  /** La porte de l'enregistrement en mémoire seule : la transaction préparée se valide tout de suite. */
  const PORTE_EN_MEMOIRE = Object.freeze({
    mode: 'memoire',
    ecrire(preparer) {
      const preparee = preparer(__base.moteur());
      preparee.valider();
      return Promise.resolve({ resultat: preparee.resultat, changements: preparee.changements, n: null });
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

  function structure(detail) {
    consigner('PILIQI (démonstration) : refus.base.structure', detail);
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
   * Le corps de la transaction du moteur : la session et l'autorisation de nouveau sur les tables à jour, le jeton,
   * l'action, l'inscription du jeton. Rend { resultat, rejoue }.
   */
  function executer(tx, definition, geste, donnees, empreinte, jeton) {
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
    const outils = Object.freeze({ ...base, cible });
    let trace = null;
    if (definition.jeton !== null) {
      const portee = porteeDuJeton(definition, session);
      trace = portee;
      const deja = tx.lire(portee.table, (ligne) => ligne[portee.colonne] === portee.valeur && ligne.jeton === jeton)[0] || null;
      if (deja !== null) {
        if (deja.empreinte_demande !== empreinte || deja.user_id !== session.user_id || deja.action !== geste) {
          throw new RefusMetier({ cle_message: 'refus.jeton.autre_demande' });
        }
        return { resultat: publier(tx, geste, definition.rejouer(tx, deja, donnees, session, outils)), rejoue: true };
      }
    }
    const resultat = definition.action(tx, donnees, session, outils);
    if (trace !== null) {
      tx.inserer(trace.table, {
        [trace.colonne]: trace.valeur,
        jeton,
        action: geste,
        user_id: session.user_id,
        empreinte_demande: empreinte,
        resultat_type: __base.polymorphes.nomDe(resultat.type),
        resultat_id: resultat.id,
        created_at: tx.maintenant(),
      });
    }
    return { resultat: publier(tx, geste, resultat), rejoue: false };
  }

  /** Le type d'une table dans une réponse : son nom polymorphe (cahier/2), ou son nom quand elle n'en a pas. */
  function typePublic(table) {
    return Object.values(SCHEMA.nomsPolymorphes).includes(table) ? __base.polymorphes.nomDe(table) : table;
  }

  /**
   * Le résultat d'une action tel que la réponse le porte, vérifié dans la transaction (une clé interdite annule tout) :
   * { type (table), id, ... } devient { type (typePublic), uuid, ... } ; la session, que seule la plume lit, reste à part.
   */
  function publier(tx, geste, resultat) {
    if (resultat === null || typeof resultat !== 'object' || Array.isArray(resultat) || typeof resultat.type !== 'string' || resultat.id === undefined) {
      throw new ErreurTechnique(`${geste} : l'action rend un objet { type, id, ... }`, { motif: 'gestes' });
    }
    const { type, id, session, ...autres } = resultat;
    const colonne = __base.lectures.designation(type);
    const ligne = colonne === null ? null : tx.un(type, id);
    if (ligne === null) {
      throw new ErreurTechnique(`${geste} : le résultat ${type} n'a pas d'uuid`, { motif: 'gestes' });
    }
    const publie = Object.freeze({ type: typePublic(type), uuid: ligne[colonne], ...autres });
    __base.sortie.verifier(publie, `résultat de ${geste}`);
    return { publie, session: session === undefined ? null : session };
  }

  /** La réponse, vérifiée : aucune clé interdite (id, *_id, colonne secrète) n'en sort ; sinon refus.base.structure. */
  function reponse(valeur) {
    try {
      return Object.freeze(__base.sortie.verifier(valeur, 'réponse du serveur'));
    } catch (erreur) {
      return Object.freeze({ ok: false, refus: structure({ message: erreur && erreur.message }) });
    }
  }

  async function traiter(geste, donnees, options) {
    const origine = options.origine === undefined ? 'geste' : options.origine;
    globalThis.__appelsServeur.push(Object.freeze({ geste, origine }));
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
      let completes = donnees;
      if (definition.avant !== null) {
        const ajout = await definition.avant(donnees, session);
        completes = Object.freeze({ ...donnees, ...(ajout || {}) });
      }
      let sortie = null;
      const ecrit = await porte.ecrire((moteur) => moteur.preparer((tx) => {
        sortie = executer(tx, definition, geste, completes, empreinte, jeton);
        return sortie.resultat;
      }));
      const { publie, session: nouvelleSession } = sortie.resultat;
      if (definition.session) {
        if (nouvelleSession === null) {
          plume.effacer();
        } else {
          plume.ecrire(nouvelleSession);
        }
      }
      if (ecrit.n !== null && annonce !== null) {
        annonce(ecrit.n);
      }
      const confirmation = definition.confirmation === null ? null : definition.confirmation(publie, donnees);
      return reponse({ ok: true, resultat: publie, rejoue: sortie.rejoue, confirmation: confirmation === null ? null : Object.freeze(confirmation) });
    } catch (erreur) {
      return reponse({ ok: false, refus: refusDe(erreur) });
    }
  }

  /** serveur(geste, donnees, { jeton, origine }) : la promesse de la réponse, dans la file de l'onglet. */
  function appeler(geste, donnees = {}, options = {}) {
    const promesse = file.then(() => traiter(geste, donnees, options || {}));
    file = promesse.then(() => undefined, () => undefined);
    return promesse;
  }

  /** Rattrape les transactions des autres onglets, dans la file, avec l'origine « onglet ». */
  function rattraper() {
    const promesse = file.then(async () => {
      globalThis.__appelsServeur.push(Object.freeze({ geste: 'onglet.rattraper', origine: 'onglet' }));
      try {
        return await porte.rattraper();
      } catch (erreur) {
        consigner('PILIQI (démonstration) : rattrapage impossible', { message: erreur && erreur.message });
        return null;
      }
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

  appeler.appels = () => globalThis.__appelsServeur;
  appeler.remettreLeCompteur = () => {
    globalThis.__appelsServeur.length = 0;
  };
  return Object.freeze(appeler);
})();
