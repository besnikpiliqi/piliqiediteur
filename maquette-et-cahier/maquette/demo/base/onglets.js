/* Deux onglets, deux postes (plan, 1.14).

   Deux onglets du même navigateur partagent IndexedDB ; chacun a sa session (sessionStorage), donc son compte et son
   établissement. La transaction IndexedDB de chaque geste les sérialise (base/persistance.js, D4) ; ce fichier ne fait
   que l'annonce et le rattrapage :
   - après chaque transaction écrite (et après « Réinitialiser »), Onglets.annoncer(n) publie n sur
     BroadcastChannel('piliqi-demonstration') ;
   - l'autre onglet, à l'annonce, rattrape dans la file de son serveur (le journal après son propre n, ou tout, après
     une remise à zéro ; origine « onglet » au compteur), puis prévient ceux qui l'écoutent (la page se rend de nouveau,
     en gardant la saisie en cours) ;
   - sans BroadcastChannel, il rattrape au retour sur l'onglet (visibilitychange) et au début de chaque geste, dans la
     transaction du geste.
   Un rattrapage qui échoue ne laisse aucune promesse rejetée : l'erreur est gardée (Onglets.erreur(), jusqu'au
   prochain rattrapage réussi) et écrite à la console ; le rattrapage suivant (annonce, retour, geste) repart du journal.

   BroadcastChannel et document lui sont donnés par le démarrage de la page (ou par un test). */
const Onglets = (() => {
  'use strict';

  const CANAL = 'piliqi-demonstration';

  let branche = false;
  let canal = null;
  let derniereErreur = null;
  const ecouteurs = [];

  function prevenir(n) {
    ecouteurs.forEach((ecouteur) => {
      try {
        ecouteur(n);
      } catch (erreur) {
        if (typeof console !== 'undefined' && typeof console.error === 'function') {
          console.error('PILIQI (démonstration) : un écouteur des onglets a échoué', erreur);
        }
      }
    });
  }

  /**
   * Rattrape les autres onglets dans la file du serveur, puis prévient les écouteurs si quelque chose a changé ; rend
   * le numéro atteint, ou null quand le rattrapage a échoué (l'erreur reste dans Onglets.erreur()).
   */
  function rattraper() {
    const avant = Persistance.numero();
    const generationAvant = Persistance.generation();
    return __base.serveur.rattraper().then((atteint) => {
      derniereErreur = null;
      if (atteint !== null && (atteint !== avant || Persistance.generation() !== generationAvant)) {
        prevenir(atteint);
      }
      return atteint;
    }).catch((erreur) => {
      derniereErreur = Object.freeze({ message: erreur !== null && typeof erreur === 'object' && typeof erreur.message === 'string' ? erreur.message : String(erreur) });
      if (typeof console !== 'undefined' && typeof console.error === 'function') {
        console.error('PILIQI (démonstration) : le rattrapage des onglets a échoué', derniereErreur);
      }
      return null;
    });
  }

  /** L'erreur du dernier rattrapage, { message }, ou null quand il a réussi (ou qu'aucun n'a encore échoué). */
  function erreur() {
    return derniereErreur;
  }

  /** Publie n aux autres onglets (après chaque transaction écrite, et 0 après « Réinitialiser »). */
  function annoncer(n) {
    if (!Number.isSafeInteger(n) || n < 0) {
      throw new ErreurTechnique('Onglets.annoncer(n) : un entier positif ou nul', { motif: 'onglets' });
    }
    if (canal === null) {
      return;
    }
    try {
      canal.postMessage({ n });
    } catch (erreur) {
      canal = null;
    }
  }

  /** Inscrit une fonction appelée avec n chaque fois que cet onglet a rattrapé un autre onglet. */
  function ecouter(fonction) {
    if (typeof fonction !== 'function') {
      throw new ErreurTechnique('Onglets.ecouter(fn) : une fonction', { motif: 'onglets' });
    }
    ecouteurs.push(fonction);
    return () => {
      const rang = ecouteurs.indexOf(fonction);
      if (rang >= 0) {
        ecouteurs.splice(rang, 1);
      }
    };
  }

  /**
   * Branche l'onglet, une seule fois, après Persistance.ouvrir : { BroadcastChannel, document }, l'un ou l'autre
   * pouvant manquer. Rend 'canal' quand l'annonce passe par BroadcastChannel, 'retour' quand l'onglet ne rattrape
   * qu'au retour et au début de chaque geste.
   */
  function brancher({ BroadcastChannel = null, document = null } = {}) {
    if (branche) {
      throw new ErreurTechnique('les onglets sont déjà branchés', { motif: 'onglets' });
    }
    branche = true;
    if (typeof BroadcastChannel === 'function') {
      try {
        canal = new BroadcastChannel(CANAL);
        canal.onmessage = (evenement) => {
          const donnees = evenement && evenement.data;
          if (donnees !== null && typeof donnees === 'object' && Number.isSafeInteger(donnees.n)) {
            rattraper();
          }
        };
      } catch (erreur) {
        canal = null;
      }
    }
    if (document !== null && typeof document.addEventListener === 'function') {
      document.addEventListener('visibilitychange', () => {
        if (document.visibilityState === 'visible') {
          rattraper();
        }
      });
    }
    __base.serveur.brancherAnnonce(annoncer);
    __base.persistance.brancherAnnonce(annoncer);
    return canal === null ? 'retour' : 'canal';
  }

  return Object.freeze({ brancher, annoncer, ecouter, rattraper, erreur });
})();
