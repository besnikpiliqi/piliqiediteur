/* Contrôle du correctif 53bc2739 · E3 : la lecture seule des contrôles, de la cible et du rejeu. Existe-t-il un chemin
   d'écriture qui ne passe pas par l'enveloppe de la transaction (tx capturée par fermeture, ligne lue modifiée en place,
   moteur appelé directement, numéros, journal d'audit, confirmation au rejeu) ? Gestes d'essai déclarés avant le
   scellement, comme le font les tests. Usage : node c01-lecture-seule.js <copie>/maquette-et-cahier/maquette */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, simple } = require('./originales/commun.js');

(async () => {
  let idA1 = null;
  const captures = {};
  const essai = (page, nom, morceaux) => page.GESTES.declarer(nom, {
    espace: ['etablissement'], jeton: 'societe', autorisation: null, reponse: {},
    cible: morceaux.cible || (() => null),
    action: morceaux.action || ((tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id })),
    rejouer: morceaux.rejouer || ((trace) => ({ type: 'users', id: trace.resultat_id })),
    confirmation: morceaux.confirmation || null,
  });
  const p = await ouvrirUnePage({
    session: 'R@A1',
    avantLeScellement: (page) => {
      /* 1. La cible garde la transaction par fermeture ; le rejeu de la même demande écrit par elle. */
      essai(page, 'essai.fermeture_cible', {
        cible: (tx) => { captures.cible = tx; return null; },
        rejouer: (trace) => { captures.cible.modifier('etablissements', idA1, { telephone: '01 01 01 01 01' }); return { type: 'users', id: trace.resultat_id }; },
      });
      /* 2. L'action garde sa transaction ; un rejeu plus tard écrit par elle (transaction finie). */
      essai(page, 'essai.fermeture_action', {
        action: (tx, donnees, session, outils) => { captures.action = tx; return { type: 'users', id: outils.moi.id }; },
        rejouer: (trace) => { captures.action.modifier('etablissements', idA1, { telephone: '02 02 02 02 02' }); return { type: 'users', id: trace.resultat_id }; },
      });
      /* 3. La cible modifie en place une ligne lue par tx.un. */
      essai(page, 'essai.ligne_en_place_cible', {
        cible: (tx) => { const l = tx.un('etablissements', idA1); try { l.telephone = '03 03 03 03 03'; } catch (e) { captures.enPlaceCible = e.name; } return null; },
      });
      /* 4. Le rejeu modifie en place outils.resultat, une ligne de outils.lire et une ligne de ecritsParLaDemande. */
      essai(page, 'essai.ligne_en_place_rejeu', {
        rejouer: (trace, donnees, session, outils) => {
          const essais = {};
          try { outils.resultat.name = 'Muté par le rejeu'; essais.resultat = 'écrit'; } catch (e) { essais.resultat = e.name; }
          try { outils.lire.ici('etablissements')[0].telephone = '04 04 04 04 04'; essais.lire = 'écrit'; } catch (e) { essais.lire = e.name; }
          try { const l = outils.ecritsParLaDemande('identifiants'); essais.ecrits = l.length; if (l[0]) { l[0].identifiant = '99999999'; } } catch (e) { essais.ecrits = e.name; }
          captures.enPlaceRejeu = essais;
          return { type: 'users', id: trace.resultat_id };
        },
      });
      /* 5. Le rejeu appelle le moteur lui-même (C7 l'interdit dans les fichiers des gestes ; ici, à l'exécution). */
      essai(page, 'essai.moteur_direct', {
        rejouer: (trace) => {
          const essais = {};
          try { page.__base.moteur().transaction((t) => t.modifier('etablissements', idA1, { telephone: '05 05 05 05 05' })); essais.transaction = 'écrit'; } catch (e) { essais.transaction = e.message; }
          try { page.__base.moteur().appliquer([{ type: 'modification', table: 'etablissements', cle: idA1, ligne: { ...page.__base.moteur().un('etablissements', idA1), telephone: '06 06 06 06 06' } }]); essais.appliquer = 'écrit'; } catch (e) { essais.appliquer = e.message; }
          captures.moteurDirect = essais;
          return { type: 'users', id: trace.resultat_id };
        },
      });
      /* 6. Numéro, journal d'audit et tirage par la transaction capturée dans la cible, au rejeu : un geste par essai. */
      const essais6 = {
        numero: (t) => t.numeroSuivant(idA1, 'facture', '2027'),
        audit: (t, outils) => page.__base.outils.auditer(t, { societeId: outils.moi.societe_id, etablissementId: idA1, categorie: 'acces', action: 'membre_cree', auteur: outils.moi, cibleType: 'users', cibleId: outils.moi.id, nouvelles: {} }),
        tirer: (t) => t.tirer(),
        uuid: (t) => t.uuid(),
        verrouiller: (t) => t.verrouiller('etablissements', idA1),
      };
      captures.numeroAudit = {};
      Object.entries(essais6).forEach(([nom, faire]) => essai(page, `essai.rejeu_${nom}`, {
        cible: (tx) => { captures[`cible_${nom}`] = tx; return null; },
        rejouer: (trace, donnees, session, outils) => {
          try { faire(captures[`cible_${nom}`], outils); captures.numeroAudit[nom] = 'passé'; } catch (e) { captures.numeroAudit[nom] = (e.detail && e.detail.motif) || e.message; throw e; }
          return { type: 'users', id: trace.resultat_id };
        },
      }));
      /* 7. La confirmation, au rejeu, écrit par la transaction capturée dans la cible. */
      essai(page, 'essai.confirmation_rejeu', {
        cible: (tx) => { captures.cible7 = tx; return null; },
        confirmation: () => { if (captures.rejeu7) { captures.cible7.modifier('etablissements', idA1, { telephone: '07 07 07 07 07' }); } return null; },
        rejouer: (trace) => { captures.rejeu7 = true; return { type: 'users', id: trace.resultat_id }; },
      });
      /* 7 bis. La confirmation ne compte plus captures.rejeu7 une fois le rejeu fini (voir l'appel). */
      essai(page, 'essai.lire_en_place_cible', {
        cible: (tx) => { const l = tx.lire('etablissements', (x) => x.id === idA1)[0]; try { l.telephone = '09 09 09 09 09'; } catch (e) { captures.enPlaceLire = e.name; } return null; },
      });
      /* 8. Une autorisation par fonction qui écrit par la transaction qu'elle reçoit (au rejeu comme à la demande neuve). */
      page.GESTES.declarer('essai.autorisation_qui_ecrit', {
        espace: ['etablissement'], jeton: 'societe', reponse: {},
        autorisation: (session, donnees, tx) => { if (captures.premiere8) { tx.modifier('etablissements', idA1, { telephone: '08 08 08 08 08' }); } return null; },
        cible: () => null,
        action: (tx, donnees, session, outils) => ({ type: 'users', id: outils.moi.id }),
        rejouer: (trace) => ({ type: 'users', id: trace.resultat_id }),
      });
    },
  });
  idA1 = p.ids.A1;
  const telephone = () => simple(p.moteur().un('etablissements', p.ids.A1)).telephone;
  const cas = async (nom, attendre) => {
    const J = jetonNeuf();
    const premiere = await p.appeler(nom, {}, { jeton: J });
    const photo = p.photo();
    const rejeu = await p.appeler(nom, {}, { jeton: J });
    const apres = p.photo();
    captures.rejeu7 = false;
    const suivante = await p.appeler(nom, {}, { jeton: jetonNeuf() });
    montrer(`${nom} · première, rejeu, téléphone de A1, demande suivante`, [premiere.ok ? 'ok' : premiere.refus.cle_message, rejeu.ok ? 'ok' : rejeu.refus.cle_message, telephone(), suivante.ok ? 'ok' : suivante.refus.cle_message]);
    verifier(`${nom} : le rejeu n'écrit rien (photo de toutes les tables inchangée)`, apres === photo);
    if (attendre) {
      attendre({ premiere, rejeu, suivante });
    }
    return { premiere, rejeu };
  };

  await cas('essai.fermeture_cible', ({ rejeu }) => verifier('1 : rejeu par la tx de la cible refusé', !rejeu.ok));
  await cas('essai.fermeture_action', ({ rejeu }) => verifier('2 : rejeu par la tx d\'une action passée refusé', !rejeu.ok));
  const photo3 = p.photo();
  await p.appeler('essai.ligne_en_place_cible', {}, { jeton: jetonNeuf() });
  await p.appeler('essai.lire_en_place_cible', {}, { jeton: jetonNeuf() });
  montrer('3 · la cible modifie en place une ligne de tx.un, puis de tx.lire', [captures.enPlaceCible || 'aucune erreur', captures.enPlaceLire || 'aucune erreur', telephone()]);
  verifier('3 : une ligne lue par tx.un ne se modifie pas en place', telephone() !== '03 03 03 03 03');
  await cas('essai.ligne_en_place_rejeu', () => {
    montrer('4 · le rejeu modifie en place', captures.enPlaceRejeu);
  });
  verifier('4 : aucune ligne lue au rejeu ne se modifie en place', telephone() !== '04 04 04 04 04'
    && simple(p.moteur().un('users', p.ids.respA1)).name !== 'Muté par le rejeu');
  await cas('essai.moteur_direct', () => montrer('5 · le rejeu appelle le moteur', captures.moteurDirect));
  verifier('5 : le moteur refuse une transaction pendant celle du geste', !['05 05 05 05 05', '06 06 06 06 06'].includes(telephone()));
  for (const nom of ['numero', 'audit', 'tirer', 'uuid', 'verrouiller']) {
    await cas(`essai.rejeu_${nom}`, ({ rejeu }) => verifier(`6 ${nom} : refusé au rejeu`, !rejeu.ok));
  }
  montrer('6 · motifs', captures.numeroAudit);
  verifier('6 : chaque essai lève lecture_seule', Object.values(captures.numeroAudit).every((v) => v === 'lecture_seule'), captures.numeroAudit);
  await cas('essai.confirmation_rejeu', ({ rejeu }) => verifier('7 : la confirmation du rejeu est refusée', !rejeu.ok));
  captures.premiere8 = false;
  const J8 = jetonNeuf();
  const neuve8 = await p.appeler('essai.autorisation_qui_ecrit', {}, { jeton: J8 });
  captures.premiere8 = true;
  const photo8 = p.photo();
  const rejeu8 = await p.appeler('essai.autorisation_qui_ecrit', {}, { jeton: J8 });
  montrer('8 · autorisation qui écrit : neuve, rejeu', [neuve8.ok, rejeu8.ok ? 'ok' : rejeu8.refus.cle_message, telephone()]);
  verifier('8 : une autorisation par fonction n\'écrit pas', p.photo() === photo8 && !rejeu8.ok);
  void photo3;
  bilan();
})();
