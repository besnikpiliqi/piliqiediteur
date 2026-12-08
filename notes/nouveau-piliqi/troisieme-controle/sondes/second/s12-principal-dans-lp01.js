/* N1, suite · Le même indice dans l'espace de la société : un administrateur dont la sélection est {A2} lit, par LP-01
   et par Lire, que A2 n'est pas l'établissement principal, donc qu'un établissement hors de sa portée existe. */
'use strict';
const { ouvrirUnePage, montrer, verifier, bilan, simple } = require('./commun.js');
(async () => {
  const p = await ouvrirUnePage({ session: 'P@societe' });
  const r = await p.appeler('administrateur.portee', { compte: p.uuids.adminSelA, tous: false, etablissements: [p.uuids.A2] });
  montrer('P : la sélection de AS devient {A2}', r.ok);
  p.connecter('AS@societe');
  const lp = simple(p.page.LP.adminEtablissementsEtMembres()).etablissements.map((e) => ({ code: e.code, principal: e.est_etablissement_principal }));
  const lire = simple(p.page.Lire.ici('etablissements')).map((e) => ({ code: e.code, principal: e.est_etablissement_principal }));
  montrer('AS (sélection {A2}) · LP-01', lp);
  montrer('AS (sélection {A2}) · Lire.ici(etablissements)', lire);
  verifier('AS ne lit rien qui dise qu\'un établissement existe hors de sa portée', lp.some((e) => e.principal) || lp.length === 0);
  bilan();
})();
