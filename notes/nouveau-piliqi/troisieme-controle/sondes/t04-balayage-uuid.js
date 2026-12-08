/* N3, N1 et fuites nouvelles · Balayage générique : pour chaque session de SESSIONS, toute chaîne au format uuid lue par
   Lire (chaque table qui a une politique), LP-01, LP-16, Session et Autorisations, et toute réponse du serveur du
   scénario, doit désigner une ligne que Lire.parUuid de la même session rend (une table au moins). Le scénario écrit du
   json : nomination par AS puis par AT (avant_la_nomination.nomme_par = AS), portée changée, établissement créé, compte
   retiré, compte créé par un administrateur. Les références json se vérifient aussi dans le moteur (la valeur brute). */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, simple, SESSIONS } = require('./commun.js');
const UUID = /[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/gu;
const CLE = 'piliqi-session';
(async () => {
  const p = await ouvrirUnePage({ session: 'P@societe' });
  const reponses = [];
  const faire = async (session, geste, donnees, jeton) => {
    p.connecter(session);
    const r = await p.appeler(geste, donnees, jeton ? { jeton } : {});
    reponses.push({ session, geste, r });
    if (!r.ok) console.log('refus', session, geste, JSON.stringify(r.refus));
    return r;
  };
  await faire('P@societe', 'autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: ['societe.responsables.nommer'] });
  await faire('P@societe', 'autorisations.cocher', { compte: p.uuids.adminSelA, etablissement: p.uuids.A1, autorisations: ['livre_police.inscrire'], autorisations_societe: ['societe.responsables.nommer'] });
  await faire('AS@societe', 'compte.nommer_responsable', { compte: p.uuids.obsA1 });
  await faire('P@societe', 'compte.garder_nomination', { compte: p.uuids.obsA1 });
  await faire('P@societe', 'compte.modifier', { compte: p.uuids.obsA1, role: 'observateur' });
  await faire('AT@societe', 'compte.nommer_responsable', { compte: p.uuids.obsA1 });
  const aff = simple(p.moteur().lire('affectations', { user_id: p.ids.obsA1 }))[0];
  montrer('brut moteur : avant_la_nomination de obsA1', aff.avant_la_nomination);
  await faire('AT@societe', 'compte.creer', { role: 'responsable', etablissement: p.uuids.A2, nom: 'Rita Resp' }, jetonNeuf());
  await faire('P@societe', 'administrateur.portee', { compte: p.uuids.adminSelA, tous: false, etablissements: [p.uuids.A1, p.uuids.A2] });
  await faire('P@societe', 'administrateur.portee', { compte: p.uuids.adminSelA, tous: false, etablissements: [p.uuids.A1] });
  await faire('P@societe', 'compte.retirer', { compte: p.uuids.vendA2 });

  const tables = [...p.page.__base.lectures.TABLES_AVEC_POLITIQUE];
  const avecUuid = tables.filter((t) => p.page.__base.lectures.designation(t) !== null);
  const evenements = [...p.page.__base.lp.EVENEMENTS_DES_NOTIFICATIONS];
  let total = 0;
  const principal = {};
  const nommes = {};
  for (const session of Object.keys(SESSIONS)) {
    if (session === 'public') continue;
    p.connecter(session);
    const sorties = [];
    const essayer = (nom, f) => { try { sorties.push([nom, simple(f())]); } catch (e) { sorties.push([nom, `lève ${e.constructor.name}`]); } };
    tables.forEach((t) => essayer(`Lire.${t}`, () => p.page.Lire.ici(t)));
    essayer('LP-01', () => p.page.LP.adminEtablissementsEtMembres());
    evenements.forEach((ev) => essayer(`LP-16 ${ev}`, () => p.page.LP.destinatairesNotifications({ evenement: ev })));
    essayer('Session.courante', () => p.page.Session.courante());
    essayer('Session.portee', () => p.page.Session.portee());
    essayer('Autorisations.dans', () => p.page.Autorisations.dans());
    essayer('Autorisations.deLaSociete', () => p.page.Autorisations.deLaSociete());
    reponses.filter((x) => x.session === session).forEach((x) => sorties.push([`réponse ${x.geste}`, x.r]));
    const invisibles = [];
    sorties.forEach(([nom, valeur]) => {
      const texte = JSON.stringify(valeur);
      (texte.match(UUID) || []).forEach((u) => {
        total += 1;
        if (!avecUuid.some((t) => p.page.Lire.parUuid(t, u) !== null)) {
          const noms = Object.entries(p.uuids).filter(([, v]) => v === u).map(([k]) => k);
          invisibles.push(`${nom}: ${u}${noms.length ? ` (${noms.join(',')})` : ''}`);
        }
      });
    });
    verifier(`${session} : chaque uuid lu désigne une ligne qu'il voit`, invisibles.length === 0, invisibles.slice(0, 6));
    const lus = simple(p.page.Lire.ici('etablissements')).map((e) => `${e.code}:${e.est_etablissement_principal}`);
    let lp01 = null;
    try { lp01 = simple(p.page.LP.adminEtablissementsEtMembres()).etablissements.map((e) => `${e.code}:${e.est_etablissement_principal}`); } catch (e) { lp01 = e.constructor.name; }
    principal[session] = { lire: lus, lp01 };
    const vueNomme = simple(p.page.Lire.ici('affectations')).filter((a) => a.avant_la_nomination !== null).map((a) => a.avant_la_nomination.nomme_par);
    nommes[session] = vueNomme.map((u) => (u === null ? 'null' : u === p.uuids.adminSelA ? 'uuid de AS' : u));
  }
  console.log(`uuid examinés : ${total}`);
  Object.entries(nommes).forEach(([s, v]) => montrer(`avant_la_nomination.nomme_par lu par ${s}`, v));
  verifier('N3 : nomme_par (AS) sort en uuid à qui voit AS (P@societe, AS@societe, AS@A1), null aux autres qui lisent l\'affectation',
    ['P@societe', 'AS@societe', 'AS@A1'].every((s) => nommes[s].length > 0 && nommes[s].every((x) => x === 'uuid de AS'))
    && Object.entries(nommes).filter(([s]) => !['P@societe', 'AS@societe', 'AS@A1', 'P@A1'].includes(s)).every(([, v]) => v.every((x) => x === 'null')), nommes);
  /* N1 : la colonne principale */
  Object.entries(principal).forEach(([s, v]) => montrer(`principal · ${s}`, v));
  const toutVoir = ['P@societe', 'P@A1', 'P@A2', 'PV@societe', 'PV@B1', 'AT@societe', 'AT@A1', 'AT@A2', 'CP@cabinet', 'CP@C1'];
  Object.entries(principal).forEach(([s, v]) => {
    const valeurs = [...v.lire, ...(Array.isArray(v.lp01) ? v.lp01 : [])].map((x) => x.split(':')[1]);
    if (toutVoir.includes(s)) {
      verifier(`N1 ${s} : voit toute la société, lit un booléen`, valeurs.every((x) => x === 'true' || x === 'false'), v);
    } else {
      verifier(`N1 ${s} : ne voit pas toute la société, lit null partout`, valeurs.every((x) => x === 'null'), v);
    }
  });
  bilan();
})();
