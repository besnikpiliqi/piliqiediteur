/* Adaptée par la correction du troisième contrôle (seule adaptation, jamais les attentes) : chaque geste d'essai à jeton
   déclare la forme de sa réponse (E2, plan 1.9 : un geste à jeton sans forme ne se déclare plus) ; la forme déclare
   chaque champ que le geste rend, pour que la sonde éprouve ce que le serveur fait de ces champs.
   F1-c · Le cadre du serveur au rejeu, avec des gestes d'essai déclarés avant le scellement, comme le font les tests.
   Ce que le cadre garantit désormais (relecture de la ligne de la trace, relecture de la ligne rendue, pas de tx au
   rejeu) et ce qu'il laisse encore à chaque geste (contrôle de l'auteur dans l'action, champs annexes du résultat,
   transaction passée par la cible). Aucun geste du module 1 n'emprunte ces chemins : résidus préventifs. */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, simple } = require('./commun.js');
const CLE = 'piliqi-session';
(async () => {
  let idVendA2 = null;
  let idA1 = null;
  const p = await ouvrirUnePage({
    session: 'P@societe',
    avantLeScellement: (page) => {
      /* E1 : le contrôle du droit de l'auteur placé dans l'action ; la cible ne contrôle rien. */
      page.GESTES.declarer('essai.droit_dans_l_action', {
        espace: ['societe', 'etablissement'], jeton: 'societe', autorisation: null,
        reponse: {},
        cible: () => null,
        action(tx, donnees, session, outils) {
          if (tx.lire('autorisations_societe', (l) => l.user_id === outils.moi.id && l.autorisation === 'societe.responsables.nommer').length === 0) {
            throw new page.RefusAutorisation({ autorisation: 'societe.responsables.nommer' });
          }
          return { type: 'users', id: outils.moi.id };
        },
        rejouer: (trace) => ({ type: 'users', id: trace.resultat_id }),
      });
      /* E2 : un champ annexe du résultat rejoué, l'uuid d'une ligne que l'auteur ne voit pas (lue par la cible sur tx). */
      page.GESTES.declarer('essai.champ_annexe', {
        espace: ['etablissement'], jeton: 'societe', autorisation: null,
        reponse: { autre: { reference: 'users' }, nom_autre: 'valeur' },
        cible: (tx) => ({ autre: tx.un('users', idVendA2) }),
        action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id }),
        rejouer: (trace, donnees, session, outils) => ({ type: 'users', id: trace.resultat_id, autre: outils.cible.autre.uuid, nom_autre: outils.cible.autre.name }),
      });
      /* E3 : une transaction passée au rejeu par la cible ; le rejeu écrit. */
      page.GESTES.declarer('essai.rejeu_qui_ecrit', {
        espace: ['etablissement'], jeton: 'societe', autorisation: null,
        reponse: {},
        cible: (tx) => ({ tx }),
        action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id }),
        rejouer(trace, donnees, session, outils) {
          outils.cible.tx.modifier('etablissements', idA1, { telephone: '09 09 09 09 09' });
          return { type: 'users', id: trace.resultat_id };
        },
      });
      /* E4 : un rejeu aux paramètres du reste (...elements) : la déclaration le laisse passer (length 0) ; reçoit-il tx ? */
      page.GESTES.declarer('essai.rejeu_reste', {
        espace: ['etablissement'], jeton: 'societe', autorisation: null,
        reponse: { nombre: 'valeur', a_tx: 'valeur' },
        cible: () => null,
        action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id }),
        rejouer: (...elements) => ({ type: 'users', id: elements[0].resultat_id, nombre: elements.length, a_tx: elements.some((e) => e && typeof e.inserer === 'function') }),
      });
    },
  });
  idVendA2 = p.ids.vendA2;
  idA1 = p.ids.A1;

  /* E1 */
  await p.appeler('autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: ['societe.responsables.nommer'] });
  p.connecter('AT@societe');
  const J1 = jetonNeuf();
  const e1 = await p.appeler('essai.droit_dans_l_action', {}, { jeton: J1 });
  const sAT = p.stockage.getItem(CLE);
  p.connecter('P@societe');
  await p.appeler('autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: [] });
  p.stockage.setItem(CLE, sAT);
  const e1rejeu = await p.appeler('essai.droit_dans_l_action', {}, { jeton: J1 });
  p.stockage.setItem(CLE, sAT);
  const e1neuve = await p.appeler('essai.droit_dans_l_action', {}, { jeton: jetonNeuf() });
  montrer('E1 première, rejeu après la perte du droit, demande neuve', [e1.ok, e1rejeu.ok ? 'ok' : e1rejeu.refus.cle_message, e1neuve.ok ? 'ok' : e1neuve.refus.cle_message]);
  verifier('E1 (préventif) : un contrôle de l\'auteur laissé dans l\'action est refait au rejeu', JSON.stringify(e1rejeu) === JSON.stringify(e1neuve), { e1rejeu, e1neuve });

  /* E2 */
  p.connecter('R@A1');
  const J2 = jetonNeuf();
  await p.appeler('essai.champ_annexe', {}, { jeton: J2 });
  const e2 = await p.appeler('essai.champ_annexe', {}, { jeton: J2 });
  const visible = p.page.Lire.parUuid('users', p.uuids.vendA2) !== null;
  montrer('E2 rejeu, vendA2 visible de R ?', [e2, visible]);
  verifier('E2 (préventif) : le serveur ne laisse sortir au rejeu aucun uuid d\'une ligne invisible de l\'auteur', !JSON.stringify(e2).includes(p.uuids.vendA2));

  /* E3 */
  const J3 = jetonNeuf();
  await p.appeler('essai.rejeu_qui_ecrit', {}, { jeton: J3 });
  const photo = p.photo();
  const e3 = await p.appeler('essai.rejeu_qui_ecrit', {}, { jeton: J3 });
  montrer('E3 rejeu, téléphone de A1 après', [e3.ok ? { ok: true, rejoue: e3.rejoue } : e3.refus, simple(p.moteur().un('etablissements', p.ids.A1)).telephone]);
  verifier('E3 (préventif) : un rejeu n\'écrit jamais rien, même par une transaction que la cible lui passe', p.photo() === photo);

  /* E4 */
  const J4 = jetonNeuf();
  await p.appeler('essai.rejeu_reste', {}, { jeton: J4 });
  const e4 = await p.appeler('essai.rejeu_reste', {}, { jeton: J4 });
  montrer('E4 rejeu aux paramètres du reste', e4);
  verifier('E4 : le rejeu ne reçoit jamais la transaction', e4.ok && e4.resultat.a_tx === false && e4.resultat.nombre === 4);
  bilan();
})();
