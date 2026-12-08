/* Mineur · Une colonne json lue par Lire peut porter l'uuid d'une ligne que le lecteur ne voit pas (Lire met null pour
   une référence invisible, mais ne regarde pas dans les json). */
'use strict';
const { ouvrirUnePage, montrer, verifier, bilan, simple } = require('./commun.js');
(async () => {
  const p = await ouvrirUnePage({ session: 'P@societe' });
  await p.appeler('autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: ['societe.responsables.nommer'] });
  p.connecter('AT@societe');
  const n = await p.appeler('compte.nommer_responsable', { compte: p.uuids.vendA1 });
  montrer('AT nomme vendA1 responsable', n.ok ? n.ok : n.refus);
  p.connecter('R@A1');
  const aff = simple(p.page.Lire.ici('affectations')).find((a) => a.avant_la_nomination !== null);
  montrer('R@A1 lit l\'affectation nommée : avant_la_nomination', aff && aff.avant_la_nomination);
  const cite = aff && aff.avant_la_nomination.nomme_par;
  verifier('R@A1 ne lit aucun uuid d\'un compte qu\'il ne voit pas', cite === null || p.page.Lire.parUuid('users', cite) !== null,
    { nomme_par: cite, compte: p.noms[cite], visible: cite ? p.page.Lire.parUuid('users', cite) !== null : null });
  bilan();
})();
