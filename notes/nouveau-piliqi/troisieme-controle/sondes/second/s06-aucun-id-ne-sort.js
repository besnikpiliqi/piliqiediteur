/* F5 et point 3 · Aucune clé « id », « *_id » ni colonne secrète ne sort de Lire, LP, Session, Autorisations ni des
   réponses du serveur, pour chaque type de session ; les uuid et identifiants ne suivent ni l'id ni la demande. */
'use strict';
const { ouvrirUnePage, SESSIONS, montrer, verifier, bilan, simple, jetonNeuf } = require('./commun.js');
function clesInterdites(valeur, secretes, chemin = '') {
  const trouvees = [];
  if (Array.isArray(valeur)) {
    valeur.forEach((v, i) => trouvees.push(...clesInterdites(v, secretes, `${chemin}[${i}]`)));
  } else if (valeur !== null && typeof valeur === 'object') {
    Object.entries(valeur).forEach(([cle, v]) => {
      if (cle === 'id' || cle.endsWith('_id') || secretes.includes(cle)) {
        trouvees.push(`${chemin}.${cle}`);
      }
      trouvees.push(...clesInterdites(v, secretes, `${chemin}.${cle}`));
    });
  }
  return trouvees;
}
function essai(f) {
  try {
    return { ok: true, valeur: JSON.parse(JSON.stringify(f())) };
  } catch (e) {
    return { ok: false, erreur: e.constructor.name, motif: e.detail && e.detail.motif };
  }
}
(async () => {
  const p = await ouvrirUnePage();
  const secretes = simple(p.page.__base.sortie.SECRETES);
  const tables = simple(p.page.__base.lectures.TABLES_AVEC_POLITIQUE);
  let lectures = 0;
  const fuites = [];
  const erreurs = [];
  for (const session of Object.keys(SESSIONS)) {
    p.connecter(session);
    const sorties = {
      session: essai(() => p.page.Session.courante()),
      portee: essai(() => p.page.Session.portee()),
      autorisationsDans: essai(() => p.page.Autorisations.dans()),
      autorisationsSociete: essai(() => p.page.Autorisations.deLaSociete()),
      lp01: essai(() => p.page.LP.adminEtablissementsEtMembres()),
      lp16: essai(() => p.page.LP.destinatairesNotifications({ evenement: 'premiere_connexion' })),
    };
    tables.forEach((table) => {
      sorties[`Lire.${table}`] = essai(() => p.page.Lire.ici(table));
    });
    Object.entries(sorties).forEach(([nom, r]) => {
      lectures += 1;
      if (r.ok) {
        clesInterdites(r.valeur, secretes).forEach((cle) => fuites.push(`${session} ${nom} ${cle}`));
      } else if (r.erreur !== 'Introuvable' && r.erreur !== 'RefusAutorisation') {
        erreurs.push(`${session} ${nom} ${r.erreur} ${r.motif}`);
      }
    });
  }
  montrer('lectures essayées', lectures);
  verifier('aucune clé interdite dans Lire, LP, Session, Autorisations', fuites.length === 0, fuites.slice(0, 20));
  verifier('aucune lecture ne lève une erreur technique', erreurs.length === 0, erreurs.slice(0, 20));

  /* Réponses du serveur : une série de gestes pour chaque session ; une clé interdite deviendrait refus.base.structure,
     avec une consigne de motif « sortie » : on les compte. */
  const gestes = (u) => [
    ['compte.creer', { role: 'vendeur', etablissement: u.A1, nom: 'Sonde Vend' }, true],
    ['compte.creer', { role: 'responsable', etablissement: u.A1, nom: 'Sonde Resp' }, true],
    ['administrateur.creer', { nom: 'Sonde Admin', tous: false, etablissements: [u.A1] }, true],
    ['compte.suspendre', { compte: u.obsA1 }],
    ['compte.reactiver', { compte: u.obsA1 }],
    ['compte.redonner_acces', { compte: u.vendA1, present: false }],
    ['compte.nommer_responsable', { compte: u.obsA1 }],
    ['compte.annuler_nomination', { compte: u.obsA1 }],
    ['autorisations.cocher', { compte: u.vendA1, autorisations: ['client.view'] }],
    ['etablissement.modifier', { etablissement: u.A1, email: 'sonde@exemple.example' }],
    ['etablissement.proprietaire_vend', { etablissement: u.A1, coche: false, mot_de_passe: 'Demonstration-pA' }],
    ['espace.ouvrir', { espace: 'etablissement', etablissement: u.A1 }],
    ['notification.lue', { notification: u.notificationPA }],
  ];
  let reponses = 0;
  let structures = 0;
  const fuitesServeur = [];
  for (const session of Object.keys(SESSIONS)) {
    const q = await ouvrirUnePage({ session });
    for (const [geste, donnees, avecJeton] of gestes(q.uuids)) {
      q.connecter(session);
      const r = await q.appeler(geste, donnees, avecJeton ? { jeton: jetonNeuf() } : {});
      reponses += 1;
      clesInterdites(r, secretes).forEach((cle) => fuitesServeur.push(`${session} ${geste} ${cle}`));
      if (!r.ok && r.refus.cle_message === 'refus.base.structure') {
        structures += 1;
      }
    }
    const sorties = q.consignes.filter((c) => JSON.stringify(c).includes('sortie'));
    if (sorties.length > 0) {
      fuitesServeur.push(`${session} consigne sortie ${JSON.stringify(sorties[0]).slice(0, 200)}`);
    }
  }
  montrer('réponses du serveur essayées', reponses);
  montrer('dont refus.base.structure', structures);
  verifier('aucune clé interdite ni consigne « sortie » dans les réponses du serveur', fuitesServeur.length === 0, fuitesServeur.slice(0, 20));

  /* Uuid et identifiant : deux pages de secrets différents, la même création avec le même id interne */
  const A = await ouvrirUnePage({ session: 'P@societe' });
  const B = await ouvrirUnePage({ session: 'P@societe', secret: 'cd'.repeat(32) });
  const J = jetonNeuf();
  const ra = await A.appeler('compte.creer', { role: 'vendeur', etablissement: A.uuids.A1, nom: 'Même' }, { jeton: J });
  const rb = await B.appeler('compte.creer', { role: 'vendeur', etablissement: B.uuids.A1, nom: 'Même' }, { jeton: J });
  const ida = A.idDe('users', ra.resultat.uuid);
  const idb = B.idDe('users', rb.resultat.uuid);
  montrer('même id interne, deux secrets : id, uuid, identifiant', [[ida, ra.resultat.uuid, ra.resultat.identifiant], [idb, rb.resultat.uuid, rb.resultat.identifiant]]);
  verifier('même id, autre secret : autre uuid et autre identifiant', ida === idb && ra.resultat.uuid !== rb.resultat.uuid && ra.resultat.identifiant !== rb.resultat.identifiant);
  /* Vingt créations alternées A et B : identifiants ni croissants ni à pas constant */
  const C = await ouvrirUnePage();
  const suite = [];
  for (let i = 0; i < 10; i += 1) {
    C.connecter('P@societe');
    suite.push((await C.appeler('compte.creer', { role: 'vendeur', etablissement: C.uuids.A1, nom: `A${i}` }, { jeton: jetonNeuf() })).resultat.identifiant);
    C.connecter('PV@societe');
    suite.push((await C.appeler('compte.creer', { role: 'vendeur', etablissement: C.uuids.B1, nom: `B${i}` }, { jeton: jetonNeuf() })).resultat.identifiant);
  }
  const pas = suite.slice(1).map((v, i) => Number(v) - Number(suite[i]));
  montrer('vingt identifiants tirés (A, B alternés)', suite);
  verifier('les identifiants ne se suivent pas (pas tous de même signe ni de même valeur)', new Set(pas).size === pas.length && pas.some((d) => d > 0) && pas.some((d) => d < 0));
  bilan();
})();
