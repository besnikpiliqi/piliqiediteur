/* F8 · Complément de s14 : d'où viennent les traces dont resultat_type est null, et cahier/2 le permet-il ? */
'use strict';
const { ouvrirUnePage, montrer, simple } = require('./commun.js');
(async () => {
  const p = await ouvrirUnePage({ session: 'P@societe' });
  for (const table of ['actions_traitees_de_la_societe', 'actions_traitees']) {
    const lignes = simple(p.moteur().lire(table));
    const nulles = lignes.filter((l) => l.resultat_type === null);
    montrer(`${table} : lignes, dont resultat_type null`, [lignes.length, nulles.length]);
    montrer(`${table} : gestes et resultat_id des lignes nulles`, [...new Set(nulles.map((l) => `${l.geste}|${l.resultat_id}`))].slice(0, 10));
  }
})();
