/* L'heure de la maquette (plan, 1.2 ; décisions de 1.12) : toujours en UTC, jamais lue sur l'horloge du poste.

   La démonstration vit à un instant d'ancrage (« 2027-12-03T08:12:00.000Z » par défaut ; `?horloge=` en mode test le
   change) : c'est « maintenant » pour tous les écrans et tous les gestes, et il ne bouge que par Horloge.avancer, que
   seul le mode test permet (les tests avancent le temps pour essayer les délais et les échéances). La page n'a
   aucune lecture de l'heure réelle (ni le temps du poste, ni un instant tiré sans argument) : elle ne calcule que sur un
   instant donné, et aucun test n'en dépend.

   Ce fichier n'utilise ni le DOM ni window. */
const Horloge = (() => {
  'use strict';

  const INSTANT = /^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{3}Z$/u;
  const MILLISECONDES_PAR_MINUTE = 60000;

  let courant = null;
  let modeTest = false;

  function erreur(texte) {
    return new ErreurTechnique(`Horloge : ${texte}`, { motif: 'horloge' });
  }

  function verifier(instant) {
    if (typeof instant !== 'string' || !INSTANT.test(instant) || Number.isNaN(new Date(instant).getTime()) || new Date(instant).toISOString() !== instant) {
      throw erreur(`instant illisible : ${String(instant)}`);
    }
  }

  /** Fixe l'instant de la démonstration : un instant ISO UTC à la milliseconde, « AAAA-MM-JJThh:mm:ss.mmmZ ». */
  function ancrer(instant) {
    verifier(instant);
    courant = instant;
  }

  /** L'instant de la démonstration. */
  function maintenant() {
    if (courant === null) {
      throw erreur('l\'horloge n\'est pas ancrée');
    }
    return courant;
  }

  /** Le jour « AAAA-MM-JJ » (UTC) de l'instant de la démonstration. */
  function jourUtc() {
    return maintenant().slice(0, 10);
  }

  /** Autorise Horloge.avancer : le démarrage de la page le fait seulement en mode test. */
  function autoriserLeModeTest() {
    modeTest = true;
  }

  /** Avance l'instant de `minutes` minutes entières (mode test seulement) ; rend le nouvel instant. */
  function avancer(minutes) {
    if (!modeTest) {
      throw erreur('avancer n\'est permis qu\'en mode test');
    }
    if (!Number.isSafeInteger(minutes) || minutes < 0) {
      throw erreur('avancer reçoit un nombre entier de minutes, positif ou nul');
    }
    courant = new Date(new Date(maintenant()).getTime() + minutes * MILLISECONDES_PAR_MINUTE).toISOString();
    return courant;
  }

  return Object.freeze({ ancrer, maintenant, jourUtc, avancer, autoriserLeModeTest });
})();
