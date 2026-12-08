/* Adaptée par la correction du troisième contrôle (seule adaptation, jamais les attentes) : chaque geste d'essai à jeton
   déclare la forme de sa réponse (E2, plan 1.9 : un geste à jeton sans forme ne se déclare plus) ; ici aucune, ils ne
   rendent que type et id.
   Point 3 · La portée de la session est relue à chaque appel (Lire, LP, Autorisations, serveur) ; et le serveur, lui,
   ne vérifie pas que la ligne rendue par un rejeu est encore visible : c'est à chaque `rejouer` de le faire. */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, simple } = require('./commun.js');
const CLE = 'piliqi-session';
(async () => {
  const p = await ouvrirUnePage({ session: 'R@A1' });
  const sessionR = p.stockage.getItem(CLE);
  const avant = { identifiants: simple(p.page.Lire.ici('identifiants')).length, users: simple(p.page.Lire.ici('users')).length, aut: simple(p.page.Autorisations.dans()).length };
  /* Le propriétaire, dans un autre onglet (même base), fait de respA1 un vendeur : la session de R tient, son rôle change. */
  p.connecter('P@societe');
  await p.appeler('compte.modifier', { compte: p.uuids.respA1, role: 'vendeur' });
  p.stockage.setItem(CLE, sessionR);
  const apres = { identifiants: simple(p.page.Lire.ici('identifiants')).length, users: simple(p.page.Lire.ici('users')).length, aut: simple(p.page.Autorisations.dans()).length };
  montrer('respA1 avant → après être devenu vendeur (identifiants, users, autorisations lus)', [avant, apres]);
  verifier('Lire et Autorisations suivent le nouveau rôle sans reconnexion', apres.identifiants === 1 && apres.users === 1 && apres.aut < avant.aut);
  /* Suspension : tout se ferme aussitôt */
  p.connecter('P@societe');
  await p.appeler('compte.suspendre', { compte: p.uuids.respA1 });
  p.stockage.setItem(CLE, sessionR);
  const suspendu = { users: simple(p.page.Lire.ici('users')).length, aut: simple(p.page.Autorisations.dans()).length, session: simple(p.page.Session.courante()).espace };
  let lp = null;
  try { p.page.LP.destinatairesNotifications({ evenement: 'premiere_connexion' }); lp = 'rendu'; } catch (e) { lp = e.constructor.name; }
  montrer('respA1 suspendu : Lire users, Autorisations.dans, espace, LP-16', [suspendu, lp]);
  verifier('suspendu : plus rien ne se lit', suspendu.users === 0 && suspendu.aut === 0 && suspendu.session === 'public' && lp === 'Introuvable');
  /* AS : sa sélection passe de {A1} à {A2} ; sa session du panneau de A1 ne tient plus */
  const q = await ouvrirUnePage({ session: 'AS@A1' });
  const sessionAS = q.stockage.getItem(CLE);
  q.connecter('P@societe');
  await q.appeler('administrateur.portee', { compte: q.uuids.adminSelA, tous: false, etablissements: [q.uuids.A2] });
  q.stockage.setItem(CLE, sessionAS);
  const vue = { etablissements: simple(q.page.Lire.ici('etablissements')), espace: simple(q.page.Session.courante()).espace };
  montrer('AS@A1 après le retrait de A1 de sa sélection', vue);
  verifier('AS@A1 : la session ne tient plus, rien de A1 ne se lit', vue.etablissements.length === 0 && vue.espace === 'public');

  /* Le cadre : un geste à jeton dont `cible` ne contrôle rien et dont `rejouer` rend l'id de la trace, sans lecture
     dans la portée. Le serveur publie l'uuid de la ligne sans vérifier que l'auteur la voit encore. */
  let idVendA2 = null;
  const r = await ouvrirUnePage({ session: 'P@societe', avantLeScellement: (page) => {
    page.GESTES.declarer('essai.rejeu_sans_controle', {
      espace: ['societe', 'etablissement'],
      jeton: 'societe',
      reponse: {},
      cible: () => null,
      action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.lire.parUuid('users', donnees.compte).id }),
      rejouer: (trace) => ({ type: 'users', id: trace.resultat_id }),
    });
    page.GESTES.declarer('essai.rejeu_autre_ligne', {
      espace: ['societe', 'etablissement'],
      jeton: 'societe',
      reponse: {},
      cible: () => null,
      action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id }),
      rejouer: () => ({ type: 'users', id: idVendA2 }),
    });
  } });
  idVendA2 = r.ids.vendA2;
  const J = jetonNeuf();
  r.connecter('R@A1');
  const premiere = await r.appeler('essai.rejeu_sans_controle', { compte: r.uuids.vendA1 }, { jeton: J });
  r.connecter('P@societe');
  await r.appeler('compte.modifier', { compte: r.uuids.respA1, role: 'vendeur' });
  r.connecter('R@A1');
  const visible = r.page.Lire.parUuid('users', r.uuids.vendA1);
  const rejeu = await r.appeler('essai.rejeu_sans_controle', { compte: r.uuids.vendA1 }, { jeton: J });
  montrer('cadre : première réponse, ligne encore visible ?, rejeu', [premiere.ok, visible !== null, rejeu]);
  verifier('cadre : le serveur refuse de rendre par un rejeu une ligne que l\'auteur ne voit plus', !rejeu.ok && rejeu.refus.cle_message === 'page.introuvable' && !JSON.stringify(rejeu).includes(r.uuids.vendA1), rejeu);
  const J2 = jetonNeuf();
  await r.appeler('essai.rejeu_autre_ligne', {}, { jeton: J2 });
  const autre = await r.appeler('essai.rejeu_autre_ligne', {}, { jeton: J2 });
  verifier('cadre : un rejeu qui rend une autre ligne, invisible (vendA2), est introuvable', !autre.ok && autre.refus.cle_message === 'page.introuvable' && !JSON.stringify(autre).includes(r.uuids.vendA2), autre);
  bilan();
})();
