/* Le catalogue des messages (plan, 1.10) : demo/messages-fr.json, intégré à la page comme constante MESSAGES_FR (par
   build.py, et par tests/base/charger.js dans Node). Un objet plat, clés en points, valeurs en français, paramètres
   au format de Laravel (:nom), que PILIQI copie dans lang/fr.json hors des clés demonstration.*. Aucun texte de refus,
   de confirmation ou d'avertissement n'est écrit ailleurs. */
const Messages = (() => {
  'use strict';

  function catalogue() {
    if (typeof MESSAGES_FR === 'undefined' || MESSAGES_FR === null || typeof MESSAGES_FR !== 'object') {
      throw new ErreurTechnique('le catalogue des messages n\'est pas chargé', { motif: 'messages' });
    }
    return MESSAGES_FR;
  }

  /** Vrai quand la clé est au catalogue. */
  function existe(cle) {
    return typeof cle === 'string' && Object.prototype.hasOwnProperty.call(catalogue(), cle);
  }

  /**
   * Le texte d'une clé, ses paramètres remplacés (:nom, les noms les plus longs d'abord, comme Laravel). Une clé absente
   * est un défaut de la maquette : ErreurTechnique.
   */
  function texte(cle, parametres = {}) {
    if (!existe(cle)) {
      throw new ErreurTechnique(`clé absente du catalogue : ${cle}`, { motif: 'messages', cle });
    }
    if (parametres === null || typeof parametres !== 'object' || Array.isArray(parametres)) {
      throw new ErreurTechnique('Messages.texte : les paramètres sont un objet', { motif: 'messages', cle });
    }
    let resultat = catalogue()[cle];
    Object.keys(parametres).sort((a, b) => b.length - a.length || (a < b ? -1 : 1)).forEach((nom) => {
      resultat = resultat.split(`:${nom}`).join(String(parametres[nom]));
    });
    return resultat;
  }

  /** Les clés du catalogue, triées (pour les contrôles de la construction et les tests). */
  function cles() {
    return Object.freeze(Object.keys(catalogue()).sort());
  }

  return Object.freeze({ existe, texte, cles });
})();
