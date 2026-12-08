/* Nouvelle fuite possible · Les colonnes qu'un panneau d'établissement lit par Lire laissent-elles deviner qu'il existe
   d'autres établissements ? On compare A2 (société A, deux établissements) et B1 (société B, un seul). */
'use strict';
const { ouvrirUnePage, montrer, verifier, bilan, simple } = require('./commun.js');
(async () => {
  const p = await ouvrirUnePage();
  const vues = {};
  for (const session of ['V2@A2', 'VB@B1', 'V@A1', 'R@A1', 'P@A2']) {
    p.connecter(session);
    const [e] = simple(p.page.Lire.ici('etablissements'));
    vues[session] = e;
    montrer(`${session} · etablissements`, { code: e.code, est_etablissement_principal: e.est_etablissement_principal, nb: simple(p.page.Lire.ici('etablissements')).length });
  }
  verifier('V2@A2 et VB@B1 lisent la même valeur de est_etablissement_principal (rien ne dit qu\'un autre établissement existe)',
    vues['V2@A2'].est_etablissement_principal === vues['VB@B1'].est_etablissement_principal,
    { A2: vues['V2@A2'].est_etablissement_principal, B1: vues['VB@B1'].est_etablissement_principal });
  /* Les colonnes de la société lues du panneau */
  p.connecter('V2@A2');
  const [s] = simple(p.page.Lire.ici('societes'));
  montrer('V2@A2 · societes (colonnes non nulles)', Object.fromEntries(Object.entries(s).filter(([, v]) => v !== null)));
  /* Les références des lignes que V2 lit : jamais l'uuid d'une ligne qu'il ne voit pas */
  for (const table of ['users', 'identifiants', 'affectations', 'autorisations_affectations', 'periodes_activite', 'sirets_etablissements', 'regimes_tva_societe', 'notifications']) {
    montrer(`V2@A2 · ${table}`, simple(p.page.Lire.ici(table)));
  }
  bilan();
})();
