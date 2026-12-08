/* Hors des huit points (antérieur au correctif) · LP-01 donne-t-il à un administrateur l'état du mot de passe des
   membres (comptes-et-equipe.md : la liste de l'équipe l'indique au propriétaire et, pour un vendeur ou un observateur,
   au responsable de son établissement) ? */
'use strict';
const { ouvrirUnePage, montrer, verifier, bilan, simple } = require('./commun.js');
(async () => {
  const p = await ouvrirUnePage({ session: 'AT@societe' });
  const membres = simple(p.page.LP.adminEtablissementsEtMembres()).membres.map((m) => ({ nom: m.name, role: m.role, mdp: m.mot_de_passe_est_l_identifiant }));
  montrer('AT@societe · LP-01 · membres', membres);
  verifier('un administrateur ne lit pas l\'état du mot de passe des membres', membres.every((m) => m.mdp === undefined || m.mdp === null), membres.filter((m) => m.mdp !== null && m.mdp !== undefined).length);
  bilan();
})();
