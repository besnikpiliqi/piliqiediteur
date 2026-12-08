/* Point 3 · Matrice du rejeu de compte.creer et administrateur.creer.
   - Sans changement : le rejeu rend exactement la première réponse (rejoue: true), identifiant compris, rien d'écrit.
   - L'auteur a perdu la portée, le droit, une case, son rôle ou son statut : le rejeu rend exactement la réponse d'une
     demande neuve (faite avec un jeton neuf, après le rejeu), et le rejeu n'écrit rien.
   - Ce que la demande a rendu n'est plus visible de l'auteur : le rejeu répond comme une donnée absente
     (page.introuvable), sans rien rendre, sans rien écrire. */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, simple } = require('./commun.js');
const CLE = 'piliqi-session';

const NOMMER = {
  AT: (u) => ({ compte: u.adminTousA, autorisations: ['client.view', 'produit.view'], autorisations_societe: ['societe.responsables.nommer'] }),
  AS: (u) => ({ compte: u.adminSelA, etablissement: u.A1, autorisations: ['livre_police.inscrire'], autorisations_societe: ['societe.responsables.nommer'] }),
};

async function page(droits = []) {
  const p = await ouvrirUnePage({ session: 'P@societe' });
  for (const d of droits) {
    const r = await p.appeler('autorisations.cocher', NOMMER[d](p.uuids));
    if (!r.ok) throw new Error(`droit ${d} : ${JSON.stringify(r)}`);
  }
  return p;
}

/** Fait le changement en propriétaire, puis remet la session brute de l'auteur. */
async function changer(p, sessionAuteur, geste, donnees) {
  p.connecter('P@societe');
  const r = await p.appeler(geste, donnees);
  p.stockage.setItem(CLE, sessionAuteur);
  return r;
}

async function sansChangement(nom, { droits = [], auteur, rejoueur = auteur, geste = 'compte.creer', donnees, identifiantAttendu = true }) {
  const p = await page(droits);
  p.connecter(auteur);
  const d = donnees(p.uuids);
  const J = jetonNeuf();
  const premiere = await p.appeler(geste, d, { jeton: J });
  if (!premiere.ok) { verifier(`${nom} : création`, false, premiere); return; }
  p.connecter(rejoueur);
  const photo = p.photo();
  const rejeu = await p.appeler(geste, d, { jeton: J });
  const egal = JSON.stringify(rejeu) === JSON.stringify({ ...premiere, rejoue: true });
  verifier(`${nom} : rejeu = résultat enregistré (rejoue: true)${identifiantAttendu ? ', identifiant compris' : ''}, rien d'écrit`,
    egal && p.photo() === photo && (!identifiantAttendu || (rejeu.resultat && rejeu.resultat.identifiant === premiere.resultat.identifiant)),
    egal ? undefined : { premiere, rejeu });
  return { p, premiere, d, J };
}

async function commeNeuve(nom, { droits = [], auteur, rejoueur, geste = 'compte.creer', donnees, changement, attendu }) {
  const p = await page(droits);
  p.connecter(auteur);
  const d = donnees(p.uuids);
  const J = jetonNeuf();
  const premiere = await p.appeler(geste, d, { jeton: J });
  if (!premiere.ok) { verifier(`${nom} : création`, false, premiere); return; }
  if (rejoueur !== undefined) p.connecter(rejoueur);
  const sessionAuteur = p.stockage.getItem(CLE);
  if (changement) {
    const [g, dd] = changement(p);
    const r = await changer(p, sessionAuteur, g, dd);
    if (!r.ok) { verifier(`${nom} : changement ${g}`, false, r); return; }
  }
  const photo = p.photo();
  p.stockage.setItem(CLE, sessionAuteur);
  const rejeu = await p.appeler(geste, d, { jeton: J });
  const photoApresRejeu = p.photo();
  p.stockage.setItem(CLE, sessionAuteur);
  const neuve = await p.appeler(geste, d, { jeton: jetonNeuf() });
  const texte = JSON.stringify(rejeu);
  const rienDeLaDemande = !texte.includes(premiere.resultat.uuid) && !texte.includes(premiere.resultat.identifiant);
  if (attendu === 'absente') {
    verifier(`${nom} : rejeu = donnée absente (page.introuvable), rien d'écrit, rien de la demande`,
      !rejeu.ok && rejeu.refus.cle_message === 'page.introuvable' && photo === photoApresRejeu && rienDeLaDemande, { rejeu, neuve: neuve.ok ? 'ok' : neuve.refus });
  } else {
    verifier(`${nom} : rejeu = demande neuve (${neuve.ok ? 'ok !' : neuve.refus.cle_message}), rien d'écrit, rien de la demande`,
      !neuve.ok && texte === JSON.stringify(neuve) && photo === photoApresRejeu && rienDeLaDemande && (attendu === undefined || neuve.refus.cle_message === attendu),
      { rejeu, neuve });
  }
}

(async () => {
  const creerVendeurA1 = (u) => ({ role: 'vendeur', etablissement: u.A1, nom: 'Nina Nouvelle' });
  const creerObsA1 = (u) => ({ role: 'observateur', etablissement: u.A1, nom: 'Oscar Obs' });
  const creerRespA1 = (u) => ({ role: 'responsable', etablissement: u.A1, nom: 'Rita Resp' });
  const creerRespA2 = (u) => ({ role: 'responsable', etablissement: u.A2, nom: 'Rita Resp' });

  console.log('# A · sans changement');
  await sansChangement('A1 P@societe, vendeur de A1', { auteur: 'P@societe', donnees: creerVendeurA1 });
  await sansChangement('A2 P@A1, vendeur de A1', { auteur: 'P@A1', donnees: creerVendeurA1 });
  await sansChangement('A3 R@A1, vendeur', { auteur: 'R@A1', donnees: creerVendeurA1 });
  await sansChangement('A4 R@A1, observateur', { auteur: 'R@A1', donnees: creerObsA1 });
  await sansChangement('A5 AT@societe, responsable de A2', { droits: ['AT'], auteur: 'AT@societe', donnees: creerRespA2 });
  await sansChangement('A6 AT@A1, responsable de A1', { droits: ['AT'], auteur: 'AT@A1', donnees: creerRespA1 });
  await sansChangement('A7 AT@A2, responsable de A2', { droits: ['AT'], auteur: 'AT@A2', donnees: creerRespA2 });
  await sansChangement('A8 AS@societe, responsable de A1', { droits: ['AS'], auteur: 'AS@societe', donnees: creerRespA1 });
  await sansChangement('A9 AS@A1, responsable de A1', { droits: ['AS'], auteur: 'AS@A1', donnees: creerRespA1 });
  await sansChangement('A10 P@societe, administrateur.creer', { auteur: 'P@societe', geste: 'administrateur.creer', donnees: () => ({ nom: 'Ada Admin', tous: true }) });
  await sansChangement('A11 créé en AT@A1, rejoué en AT@societe', { droits: ['AT'], auteur: 'AT@A1', rejoueur: 'AT@societe', donnees: creerRespA1 });
  await sansChangement('A12 créé en P@societe, rejoué en P@A1', { auteur: 'P@societe', rejoueur: 'P@A1', donnees: creerVendeurA1 });
  await commeNeuve('A13 créé en AT@A1 pour A1, rejoué en AT@A2', { droits: ['AT'], auteur: 'AT@A1', rejoueur: 'AT@A2', donnees: creerRespA1, attendu: 'page.introuvable' });
  await commeNeuve('A14 créé en R@A1, rejoué par V@A1 (autre compte)', { auteur: 'R@A1', rejoueur: 'V@A1', donnees: creerVendeurA1 });

  console.log('# B · perte de la portée, du droit, d\'une case, du rôle, du statut');
  await commeNeuve('B1 AT passe de tous à {A1} après une création dans A2', { droits: ['AT'], auteur: 'AT@societe', donnees: creerRespA2, attendu: 'page.introuvable',
    changement: (p) => ['administrateur.portee', { compte: p.uuids.adminTousA, tous: false, etablissements: [p.uuids.A1] }] });
  await commeNeuve('B1b idem, rejeu en AT@A2', { droits: ['AT'], auteur: 'AT@A2', donnees: creerRespA2,
    changement: (p) => ['administrateur.portee', { compte: p.uuids.adminTousA, tous: false, etablissements: [p.uuids.A1] }] });
  await commeNeuve('B2 AS passe de {A1} à {A2}', { droits: ['AS'], auteur: 'AS@societe', donnees: creerRespA1, attendu: 'page.introuvable',
    changement: (p) => ['administrateur.portee', { compte: p.uuids.adminSelA, tous: false, etablissements: [p.uuids.A2] }] });
  await commeNeuve('B3 AT privé de « nommer les responsables »', { droits: ['AT'], auteur: 'AT@societe', donnees: creerRespA2, attendu: 'refus.autorisation',
    changement: (p) => ['autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: [] }] });
  await commeNeuve('B3b AS privé de « nommer » (panneau A1)', { droits: ['AS'], auteur: 'AS@A1', donnees: creerRespA1, attendu: 'refus.autorisation',
    changement: (p) => ['autorisations.cocher', { compte: p.uuids.adminSelA, etablissement: p.uuids.A1, autorisations: ['livre_police.inscrire'], autorisations_societe: [] }] });
  /* B4 à part : les cases du modèle viennent de la base */
  {
    const p = await page();
    p.connecter('R@A1');
    const modele = simple(p.page.__base.droits.modele(p.moteur(), 'vendeur', p.moteur().un('etablissements', p.ids.A1)));
    const d = { role: 'vendeur', etablissement: p.uuids.A1, nom: 'Vera Vend', autorisations: [...modele, 'documents.telecharger'] };
    const J = jetonNeuf();
    const premiere = await p.appeler('compte.creer', d, { jeton: J });
    const s = p.stockage.getItem(CLE);
    const aff = simple(p.moteur().lire('affectations', { user_id: p.ids.respA1 }))[0];
    const cases = simple(p.page.__base.droits.casesDe(p.moteur(), aff.id)).filter((c) => c !== 'documents.telecharger');
    await changer(p, s, 'autorisations.cocher', { compte: p.uuids.respA1, autorisations: cases });
    const photo = p.photo();
    const rejeu = await p.appeler('compte.creer', d, { jeton: J });
    const photo2 = p.photo();
    p.stockage.setItem(CLE, s);
    const neuve = await p.appeler('compte.creer', d, { jeton: jetonNeuf() });
    verifier('B4 R privé d\'une case qu\'il a donnée : rejeu = demande neuve, rien d\'écrit, rien de la demande',
      premiere.ok && !neuve.ok && JSON.stringify(rejeu) === JSON.stringify(neuve) && photo === photo2 && !JSON.stringify(rejeu).includes(premiere.resultat.identifiant), { rejeu, neuve });
  }
  await commeNeuve('B5 R devenu vendeur', { auteur: 'R@A1', donnees: creerVendeurA1, attendu: 'refus.autorisation',
    changement: (p) => ['compte.modifier', { compte: p.uuids.respA1, role: 'vendeur' }] });
  await commeNeuve('B6 AT devenu vendeur de A1 (rejeu en AT@societe)', { droits: ['AT'], auteur: 'AT@societe', donnees: creerRespA2,
    changement: (p) => ['compte.modifier', { compte: p.uuids.adminTousA, role: 'vendeur', etablissement: p.uuids.A1 }] });
  await commeNeuve('B6b AT devenu vendeur de A1 (rejeu en AT@A1)', { droits: ['AT'], auteur: 'AT@A1', donnees: creerRespA1,
    changement: (p) => ['compte.modifier', { compte: p.uuids.adminTousA, role: 'vendeur', etablissement: p.uuids.A1 }] });
  await commeNeuve('B7 R suspendu', { auteur: 'R@A1', donnees: creerVendeurA1, attendu: 'page.introuvable', changement: (p) => ['compte.suspendre', { compte: p.uuids.respA1 }] });
  await commeNeuve('B8 R retiré', { auteur: 'R@A1', donnees: creerVendeurA1, attendu: 'page.introuvable', changement: (p) => ['compte.retirer', { compte: p.uuids.respA1 }] });
  await commeNeuve('B9 AT suspendu', { droits: ['AT'], auteur: 'AT@societe', donnees: creerRespA2, attendu: 'page.introuvable', changement: (p) => ['compte.suspendre', { compte: p.uuids.adminTousA }] });
  await commeNeuve('B10 AT retiré', { droits: ['AT'], auteur: 'AT@A2', donnees: creerRespA2, attendu: 'page.introuvable', changement: (p) => ['compte.retirer', { compte: p.uuids.adminTousA }] });
  await commeNeuve('B11 AS@A1 sorti de A1', { droits: ['AS'], auteur: 'AS@A1', donnees: creerRespA1, attendu: 'page.introuvable',
    changement: (p) => ['administrateur.portee', { compte: p.uuids.adminSelA, tous: false, etablissements: [p.uuids.A2] }] });
  await commeNeuve('B12 R devenu administrateur de A1 (session du panneau)', { auteur: 'R@A1', donnees: creerVendeurA1, attendu: 'refus.autorisation',
    changement: (p) => ['compte.modifier', { compte: p.uuids.respA1, role: 'administrateur', tous: false, etablissements: [p.uuids.A1] }] });

  console.log('# C · ce que la demande a rendu n\'est plus visible de l\'auteur');
  await commeNeuve('C1 R : son vendeur nommé responsable depuis', { auteur: 'R@A1', donnees: creerVendeurA1, attendu: 'absente',
    changement: (p) => { const u = simple(p.moteur().lire('users', { name: 'Nina Nouvelle' }))[0]; return ['compte.nommer_responsable', { compte: u.uuid }]; } });
  await commeNeuve('C2 AT : son responsable devenu administrateur', { droits: ['AT'], auteur: 'AT@societe', donnees: creerRespA2, attendu: 'absente',
    changement: (p) => { const u = simple(p.moteur().lire('users', { name: 'Rita Resp' }))[0]; return ['compte.modifier', { compte: u.uuid, role: 'administrateur', tous: true }]; } });
  /* C3-C5 · AT crée un responsable de A2, puis P le suspend, le retire ou le rétrograde vendeur : le compte reste-t-il dans
     la portée d'AT (LP-01), et le rejeu suit-il LP-01 ? */
  for (const [nom, changement] of [
    ['C3 suspendu', (u, x) => ['compte.suspendre', { compte: x }]],
    ['C4 retiré', (u, x) => ['compte.retirer', { compte: x }]],
    ['C5 rétrogradé vendeur de A2', (u, x) => ['compte.modifier', { compte: x, role: 'vendeur' }]],
  ]) {
    const p = await page(['AT']);
    p.connecter('AT@societe');
    const d = creerRespA2(p.uuids);
    const J = jetonNeuf();
    const premiere = await p.appeler('compte.creer', d, { jeton: J });
    const s = p.stockage.getItem(CLE);
    const [g, dd] = changement(p.uuids, premiere.resultat.uuid);
    const c = await changer(p, s, g, dd);
    const lp01 = simple(p.page.LP.adminEtablissementsEtMembres()).membres.map((x) => x.uuid);
    const lu = p.page.Lire.parUuid('users', premiere.resultat.uuid) !== null;
    const photo = p.photo();
    const rejeu = await p.appeler('compte.creer', d, { jeton: J });
    montrer(`${nom} · changement ok, LP-01 liste le compte, Lire le rend, rejeu`, [c.ok, lp01.includes(premiere.resultat.uuid), lu, rejeu.ok ? { ok: true, identifiant: rejeu.resultat.identifiant === premiere.resultat.identifiant, role: rejeu.resultat.role } : rejeu.refus]);
    verifier(`${nom} : le rejeu d'AT suit ce qu'AT voit (LP-01 et Lire), rien d'écrit`, c.ok && p.photo() === photo && (lp01.includes(premiere.resultat.uuid) === rejeu.ok) && (lu === rejeu.ok));
  }
  bilan();
})();
