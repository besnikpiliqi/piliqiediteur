/* F1 · Le rejeu par un administrateur qui a toujours la portée et le droit (rien n'a changé). */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, simple } = require('./commun.js');
(async () => {
  const p = await ouvrirUnePage({ session: 'P@societe' });
  const cocher = await p.appeler('autorisations.cocher', {
    compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: ['societe.etablissements.gerer', 'societe.responsables.nommer'],
  });
  verifier('P coche « nommer les responsables » à AT', cocher.ok, cocher);
  p.connecter('AT@societe');
  const J = jetonNeuf();
  const donnees = { role: 'responsable', etablissement: p.uuids.A2, nom: 'Rita Resp' };
  const premiere = await p.appeler('compte.creer', donnees, { jeton: J });
  montrer('création par AT', premiere);
  const photo = p.photo();
  const rejeu = await p.appeler('compte.creer', donnees, { jeton: J });
  montrer('rejeu immédiat par AT, rien n\'a changé', rejeu);
  verifier('rejeu immédiat : rien n\'est écrit', p.photo() === photo);
  verifier('rejeu immédiat : rend le résultat enregistré (paiements-et-avoirs.md, « Demandes répétées »)', rejeu.ok === true && rejeu.rejoue === true, rejeu);
  const neuve = await p.appeler('compte.creer', donnees, { jeton: jetonNeuf() });
  montrer('demande neuve par AT (jeton neuf, même contenu)', { ok: neuve.ok, rejoue: neuve.rejoue, cle: neuve.ok ? neuve.confirmation.cle_message : neuve.refus.cle_message });
  const comptes = simple(p.moteur().lire('users', { name: 'Rita Resp' }));
  montrer('comptes « Rita Resp » après rejeu + demande neuve', comptes.length);
  /* La même chose dans le panneau de A1 (AT@A1) */
  p.connecter('AT@A1');
  const J2 = jetonNeuf();
  const d2 = { role: 'responsable', etablissement: p.uuids.A1, nom: 'Rémi Resp' };
  const c2 = await p.appeler('compte.creer', d2, { jeton: J2 });
  const r2 = await p.appeler('compte.creer', d2, { jeton: J2 });
  montrer('panneau A1 : création', { ok: c2.ok, identifiant: c2.ok ? c2.resultat.identifiant : null });
  montrer('panneau A1 : rejeu immédiat', r2);
  verifier('panneau A1 : rejeu immédiat rend le résultat', r2.ok === true, r2);
  bilan();
})();
