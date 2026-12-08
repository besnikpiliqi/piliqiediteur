/* F8 · Complément de s14 : la trace fictive à resultat_type null, ligne entière (secrets masqués). */
'use strict';
const { ouvrirUnePage, montrer, simple } = require('./commun.js');
(async () => {
  const p = await ouvrirUnePage({ session: 'P@societe' });
  for (const table of ['actions_traitees_de_la_societe', 'actions_traitees']) {
    const ligne = simple(p.moteur().lire(table))[0];
    montrer(table, Object.fromEntries(Object.entries(ligne).map(([c, v]) => [c, /jeton|empreinte/.test(c) ? '(masqué)' : v])));
  }
})();
