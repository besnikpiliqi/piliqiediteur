/* Les gestes de transition (plan, 1.9 et « Module 1 ») : un geste « transition.<clé> » par clé de S qui écrit encore dans
   la page. Les écrans pas encore rebranchés sur la base marquent ainsi leurs gestionnaires qui écrivent
   (ecrit('transition.<clé>', corps), app-ui.js) ; le corps garde son écriture dans S, que le module de cette clé
   remplace par le vrai geste et sa préparation des données (plan, 1.18). Un geste de transition n'écrit aucune table :
   le serveur ne le reçoit jamais tant que son écran n'est pas rebranché, et son action ne fait que dire de quelle clé
   il s'agit. Chaque clé porte le module qui la remplace : outils/verifier.py (C9) refuse un geste de transition d'un
   module dont les écrans sont rebranchés, et tous, au-delà du module 18. */
(() => {
  'use strict';

  /** La clé de S, et le module qui la remplace (plan, 1.18). */
  const CLES = Object.freeze({
    adv: 18,
    aud: 1,
    b: 16,
    cab: 13,
    cred: 10,
    cred_d: 10,
    ctypes: 10,
    decl: 12,
    dem_cab: 13,
    demo: 1,
    dlh: 11,
    e: 16,
    etab_new: 1,
    etabst: 1,
    fiche_soc: 3,
    fisc: 3,
    ident: 1,
    jur: 18,
    l: 13,
    lauth: 13,
    livres: 12,
    log: 1,
    lpx: 12,
    md: 12,
    mem: 1,
    msg: 15,
    nt: 1,
    onb: 2,
    paie: 18,
    pc: 16,
    per: 1,
    rachat_ok: 12,
    rd: 15,
    req: 15,
    rights: 1,
    sign: 17,
    tout: 18,
    tva: 10,
  });
  const ESPACES = Object.freeze(['public', 'lien', 'etablissement', 'societe', 'cabinet']);

  Object.keys(CLES).forEach((cle) => {
    GESTES.declarer(`transition.${cle}`, {
      espace: ESPACES,
      autorisation: null,
      jeton: null,
      action: () => ({ type: 'transition', cle, module: CLES[cle] }),
    });
  });
})();
