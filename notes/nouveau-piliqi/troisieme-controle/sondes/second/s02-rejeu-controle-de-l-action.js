/* F1 · Un contrôle d'autorisation qui reste dans l'action (au_dela_des_siennes) n'est pas refait au rejeu. */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, simple } = require('./commun.js');
(async () => {
  const p = await ouvrirUnePage({ session: 'R@A1' });
  const casesDeR = simple(p.page.Autorisations.dans());
  montrer('cases du responsable respA1 qui sont « du propriétaire »', casesDeR.filter((c) => ['documents.telecharger', 'tableau_de_bord.graphiques', 'charges.ajouter'].includes(c)));
  const modele = simple(p.page.__base.droits.modele(p.moteur(), 'vendeur', p.moteur().un('etablissements', p.ids.A1)));
  const J = jetonNeuf();
  const donnees = { role: 'vendeur', etablissement: p.uuids.A1, nom: 'Vera Vend', autorisations: [...modele, 'documents.telecharger'] };
  const premiere = await p.appeler('compte.creer', donnees, { jeton: J });
  montrer('R crée un vendeur avec « documents.telecharger »', { ok: premiere.ok, refus: premiere.refus });
  const sessionR = p.stockage.getItem('piliqi-session');
  p.connecter('P@societe');
  const affR = simple(p.moteur().lire('affectations', { user_id: p.ids.respA1 }))[0];
  const casesR = simple(p.page.__base.droits.casesDe(p.moteur(), affR.id)).filter((c) => c !== 'documents.telecharger');
  const decoche = await p.appeler('autorisations.cocher', { compte: p.uuids.respA1, autorisations: casesR });
  montrer('P décoche « documents.telecharger » à respA1', { ok: decoche.ok, refus: decoche.refus });
  p.stockage.setItem('piliqi-session', sessionR);
  const photo = p.photo();
  const neuve = await p.appeler('compte.creer', donnees, { jeton: jetonNeuf() });
  p.stockage.setItem('piliqi-session', sessionR);
  const rejeu = await p.appeler('compte.creer', donnees, { jeton: J });
  montrer('demande neuve', neuve);
  montrer('rejeu', rejeu);
  verifier('rien n\'est écrit', p.photo() === photo);
  verifier('le rejeu rend exactement la réponse de la demande neuve (« n\'a plus le droit »)', JSON.stringify(rejeu) === JSON.stringify(neuve));
  bilan();
})();
