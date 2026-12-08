/* Contrôle du correctif 53bc2739 · E2 : la forme de la réponse d'un geste à jeton.
   a. compte.creer et administrateur.creer : la réponse neuve et la réponse rejouée ont exactement la même forme (mêmes
      clés, dans le même ordre, mêmes valeurs), pour plusieurs auteurs.
   b. Un champ « valeur » porte-t-il au rejeu une donnée d'une ligne que l'auteur ne voit pas (uuid, nom) ?
   c. Un champ à clé symbole échappe-t-il à la forme ?
   d. Une erreur de forme à la demande neuve : base, jeton, compteurs et session cohérents après coup.
   Usage : node c02-forme-de-la-reponse.js <copie>/maquette-et-cahier/maquette */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, simple } = require('./originales/commun.js');

(async () => {
  let idVendA2 = null;
  const SYMBOLE = Symbol.for('piliqi.essai.autre');
  const essai = (page, nom, reponse, rejouer, action) => page.GESTES.declarer(nom, {
    espace: ['etablissement'], jeton: 'societe', autorisation: null, reponse,
    cible: (tx) => ({ autre: tx.un('users', idVendA2) }),
    action: action || ((tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id })),
    rejouer,
  });
  const p = await ouvrirUnePage({
    session: 'P@societe',
    avantLeScellement: (page) => {
      essai(page, 'essai.valeur_uuid', { autre: 'valeur' }, (trace, d, s, outils) => ({ type: 'users', id: trace.resultat_id, autre: outils.cible.autre.uuid }));
      essai(page, 'essai.valeur_nom', { nom_autre: 'valeur' }, (trace, d, s, outils) => ({ type: 'users', id: trace.resultat_id, nom_autre: outils.cible.autre.name }));
      essai(page, 'essai.symbole', {}, (trace, d, s, outils) => ({ type: 'users', id: trace.resultat_id, [SYMBOLE]: outils.cible.autre.uuid }));
      essai(page, 'essai.erreur_de_forme', {}, (trace) => ({ type: 'users', id: trace.resultat_id }), (tx, donnees, session, outils) => {
        tx.modifier('users', outils.moi.id, { name: 'Changé par une demande refusée' });
        return { type: 'users', id: outils.moi.id, hors_forme: 1 };
      });
      page.GESTES.declarer('essai.erreur_de_forme_rejeu_vide', {
        espace: ['etablissement'], jeton: 'societe', autorisation: null, reponse: {}, cible: () => null,
        action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id, hors_forme: 1 }),
        rejouer: (trace) => ({ type: 'users', id: trace.resultat_id }),
      });
    },
  });
  idVendA2 = p.ids.vendA2;

  /* a. Neuve et rejouée : même forme. */
  const creations = [
    ['P@societe', 'compte.creer', { nom: 'Forme Vendeur P', role: 'vendeur', etablissement: p.uuids.A1 }],
    ['P@A1', 'compte.creer', { nom: 'Forme Obs P', role: 'observateur', etablissement: p.uuids.A1 }],
    ['R@A1', 'compte.creer', { nom: 'Forme Vendeur R', role: 'vendeur', etablissement: p.uuids.A1 }],
    ['P@societe', 'compte.creer', { nom: 'Forme Resp P', role: 'responsable', etablissement: p.uuids.A2 }],
    ['P@societe', 'administrateur.creer', { nom: 'Forme Admin', tous: true }],
  ];
  for (const [session, geste, donnees] of creations) {
    p.connecter(session);
    const J = jetonNeuf();
    const neuve = await p.appeler(geste, donnees, { jeton: J });
    const rejeu = await p.appeler(geste, donnees, { jeton: J });
    if (!neuve.ok) {
      montrer(`a · ${session} ${geste} neuve refusée`, neuve.refus);
      continue;
    }
    const sansRejoue = (r) => JSON.stringify({ ...r, rejoue: null });
    montrer(`a · ${session} ${geste} clés neuve / rejeu`, [Object.keys(neuve.resultat), Object.keys(rejeu.resultat || {}), neuve.rejoue, rejeu.rejoue]);
    verifier(`a · ${session} ${geste} : réponse rejouée = réponse neuve (hors rejoue)`, rejeu.ok && rejeu.rejoue === true && sansRejoue(neuve) === sansRejoue(rejeu), { neuve, rejeu });
  }

  /* b. Un champ « valeur » au rejeu. */
  p.connecter('R@A1');
  const voitVendA2 = p.page.Lire.parUuid('users', p.uuids.vendA2) !== null;
  for (const nom of ['essai.valeur_uuid', 'essai.valeur_nom']) {
    const J = jetonNeuf();
    const neuve = await p.appeler(nom, {}, { jeton: J });
    const rejeu = await p.appeler(nom, {}, { jeton: J });
    const texte = JSON.stringify(rejeu);
    montrer(`b · ${nom} (R voit vendA2 : ${voitVendA2})`, { neuve: neuve.ok ? neuve.resultat : neuve.refus, rejeu: rejeu.ok ? rejeu.resultat : rejeu.refus });
    verifier(`b · ${nom} : rien de vendA2 (invisible de R) ne sort au rejeu par un champ « valeur »`, !texte.includes(p.uuids.vendA2) && !texte.includes('Valentin'), texte);
  }

  /* c. Un champ à clé symbole. */
  const Jc = jetonNeuf();
  await p.page.serveur('essai.symbole', {}, { jeton: Jc });
  const brut = await p.page.serveur('essai.symbole', {}, { jeton: Jc });
  const parSymbole = brut.ok ? brut.resultat[SYMBOLE] : undefined;
  montrer('c · rejeu, champ à clé symbole', { ok: brut.ok, symbole: parSymbole === undefined ? 'absent' : parSymbole, symboles: brut.ok ? Object.getOwnPropertySymbols(brut.resultat).length : null });
  verifier('c · un champ à clé symbole ne sort pas hors de la forme', parSymbole === undefined, parSymbole);

  /* d. Erreur de forme à la demande neuve : rien n'est écrit, le jeton reste libre, la session et la file tiennent. */
  const photo = p.photo();
  const compteurs = JSON.stringify(p.moteur().compteurs());
  const Jd = jetonNeuf();
  const d1 = await p.appeler('essai.erreur_de_forme', {}, { jeton: Jd });
  const d2 = await p.appeler('essai.erreur_de_forme', {}, { jeton: Jd });
  const compteursApres = JSON.stringify(p.moteur().compteurs());
  const nom = simple(p.moteur().un('users', p.ids.respA1)).name;
  montrer('d · deux demandes au même jeton, une erreur de forme', [d1.ok ? 'ok' : d1.refus.cle_message, d2.ok ? 'ok' : d2.refus.cle_message, nom]);
  montrer('d · compteurs avant / après', [JSON.parse(compteurs), JSON.parse(compteursApres)]);
  verifier('d · rien n\'est écrit, et la même demande est encore neuve', p.photo() === photo && !d1.ok && JSON.stringify(d1) === JSON.stringify(d2));
  const traces = p.moteur().lire('actions_traitees_de_la_societe', (l) => l.jeton === Jd).length;
  verifier('d · aucune trace du jeton', traces === 0, traces);
  const suite = await p.appeler('espace.ouvrir', { espace: 'etablissement', etablissement: p.uuids.A1 });
  verifier('d · le geste suivant (session) passe', suite.ok, suite);
  const sessionLue = simple(p.page.Session.courante());
  verifier('d · la session de R tient', sessionLue.compte === p.uuids.respA1, sessionLue);
  bilan();
})();
