'use strict';
/* ==================================================================
   ESPACE DU CABINET : les écrans réels du panneau « cabinet » de PILIQI
   (CabinetPanelProvider, dépôt en lecture seule) : tableau de bord,
   collaborateurs, vérification, identité, clients (fiche, graphiques,
   charges), invitations et demandes, téléchargement des documents,
   journal d'audit ; et l'ouverture d'un établissement d'un client, en
   consultation, selon les autorisations que ce client accorde.
   Les écrans du cahier des charges restent dans le groupe « Proposé ».
   ================================================================== */

/* ------------------------------------------------------------------ le cabinet */
const SIREN_CAB = '009900119';
const cleTvaDe = s => 'FR' + String((12 + 3 * (Number(s) % 97)) % 97).padStart(2, '0') + s;
const CABINET0 = { rs: NOM_CABINET, forme: 'sas', autre: '', cap: 40000, capv: false, imm: 'RCS Lyon', tva: cleTvaDe(SIREN_CAB), adr: '18 rue de la République', comp: '', cp: '69002', ville: 'Lyon' };
const VERIF_CAB = { valide: '2026-12-14', code: '69.20Z', nomenc: 'NAFRev2', activiteLe: '2026-12-15', ordre: '14-0042871', conseil: 'Auvergne-Rhône-Alpes', ordreLe: '2026-12-15', voie: 'par l’annuaire de l’Ordre' };
const PROPRIETAIRE_CAB = 'claire';
const estProprietaireCab = () => S.per === PROPRIETAIRE_CAB;
const estCab = () => (PER[S.per] || {}).sp === 'cab';
const routeBrute = () => (S && S.route && S.route[S.per]) || {};
const TEXTE_NON_VERIFIE = 'Votre cabinet doit être validé, contrôlé 69.20Z et vérifié à l’Ordre avant d’inviter ou de lier un client.';
const CONFIRMATION_DE_LA_FIN = 'L’accès à ce client s’arrête aussitôt pour tout le cabinet, vous compris ; ses collaborateurs en sont prévenus, et le client aussi.';
const SANS_ETABLISSEMENT = 'Ce client n’a encore aucun établissement dans PILIQI : ses chiffres clés et ses graphiques s’afficheront avec son premier établissement.';
const PROCHAINES_ETAPES = 'Les écritures, l’export comptable, l’état de TVA et les rapports de chaque client s’afficheront ici avec les prochaines étapes de PILIQI.';
const ORIGINE_DU_LIEN = { inv: 'Invitation du cabinet acceptée', dem: 'Demande de rattachement du cabinet', desig: 'Désignation par le client', decl: 'Expert-comptable déclaré par le client' };
const AUTEUR_CAB = () => PER[S.per].n + ' (' + NOM_CABINET + ')';

/* les collaborateurs (CollaborateurResource) : un compte par personne, qui ne voit que les clients confiés */
const colb = (id, per, n, ident, o = {}) => Object.assign({ id, per, n, ident, st: 'actif', email: '', last: '2027-12-02T18:30', mdpId: false, creeLe: '2027-01-04' }, o);
const COLLABS0 = [
  colb('k1', 'paul', 'Paul R.', '40718263', { email: 'paul.r@cabinet-exemple.example', last: '2027-12-03T08:41' }),
  colb('k2', 'ines', 'Inès B.', '61937205', { email: 'ines.b@cabinet-exemple.example', last: '2027-12-03T08:55' }),
  colb('k3', 'sarah', 'Sarah V.', '25849031', { email: 'sarah.v@cabinet-exemple.example', last: '2027-12-02T17:12' }),
  colb('k4', 'marc', 'Marc L.', '87160342', { email: 'marc.l@cabinet-exemple.example', last: '2027-12-01T15:40' }),
  colb('k5', null, 'L. Garnier', '28406157', { mdpId: true, last: null, creeLe: '2027-12-01' }),
  colb('k6', null, 'R. Blanc', '93051746', { st: 'retire', email: 'r.blanc@cabinet-exemple.example', last: '2027-09-30T17:10', retireLe: '2027-09-30' }),
];
const INVITATIONS0 = [
  { id: 'iv1', siren: '498127653', email: 'contact@boulangerie-des-quais.example', at: '2027-11-29', par: 'Claire D.', exp: '2027-12-06', etat: 'Ouverte' },
  { id: 'iv2', siren: '527340918', email: 'gerance@atelier-velo.example', at: '2027-11-18', par: 'Claire D.', exp: '2027-11-25', etat: 'Refusée', fin: '2027-11-27' },
];
const DEMANDES0 = [
  { id: 'de1', siren: '531902774', at: '2027-11-30', exp: '2027-12-07', etat: 'En cours' },
  { id: 'de2', siren: '402118539', at: '2027-11-20', exp: '2027-11-27', etat: 'Refusée', fin: '2027-11-30' },
];
const RECUES0 = [{ id: 'dr1', d: '0388', at: '2027-12-01', exp: '2027-12-08', st: 'envoyee' }];
const TELECHARGEMENTS_ACCORDES = ['0641'];

/* les clients confiés au départ : chacun ne suit qu'une partie du portefeuille */
const CONFIES0 = { k1: ['0427', '0512', '0641', '0655'], k2: ['0427', '0512', '0633', '0702'], k3: ['0427'], k4: ['0427', '0641', '0702'], k5: [] };
function etatCab() {
  if (!S.cab) {
    const conf = {};
    for (const c of COLLABS0) if (c.st !== 'retire') conf[c.id] = (CONFIES0[c.id] || []).filter(d => liensActifs().includes(d));
    S.cab = { id: clone(CABINET0), col: clone(COLLABS0), conf, inv: clone(INVITATIONS0), dem: clone(DEMANDES0), recues: clone(RECUES0), transm: null };
  }
  return S.cab;
}

/* ------------------------------------------------------------------ les liens actifs et ceux qu'ouvre chaque compte (AccesDesCabinets) */
const liensActifs = () => [...DLIST, ...NLIST()].filter(d => DOS[d] && S.L[d] && S.L[d].st === 'liee');
const leCollaborateur = per => etatCab().col.find(c => c.per === per) || null;
function liensOuverts(per = S.per) {
  if (per === PROPRIETAIRE_CAB) return liensActifs();
  const c = leCollaborateur(per);
  if (!c || c.st !== 'actif') return [];
  return liensActifs().filter(d => (etatCab().conf[c.id] || []).includes(d));
}
const lienOuvert = d => liensOuverts().includes(d);
const collaborateursConfies = d => etatCab().col.filter(c => (etatCab().conf[c.id] || []).includes(d)).map(c => c.n).sort((a, b) => a.localeCompare(b));

/* ------------------------------------------------------------------ chaque client, tel que le cabinet le lit */
function rsClient(d) { return FICHE_SOC[d] ? identite(d).rs : (DOS[d].nom || 'Sans dénomination'); }
function villeClient(d) { return FICHE_SOC[d] ? identite(d).ville : (DOS[d].ville || null); }
const sirenClient = d => (DOS[d].siren || '').replace(/\s/g, '');
/* les autorisations : par défaut, tout ce qu'un client accorde à son cabinet (charges comprises), jamais le téléchargement ; une maquette l'accorde chez Mobile Express */
const autorisationsCabSoc = autorisationsCab;
autorisationsCab = function (d) {
  S.Lauth = S.Lauth || {};
  if (!S.Lauth[d]) {
    const services = DOS[d] && !DOS[d].shop;
    S.Lauth[d] = { portee: 'tous', etabs: [], cons: services ? CONSULTATIONS_CAB.filter(x => !/^(Produits|Fournisseurs|Factures d’achat|Avoirs fournisseur)/.test(x) && !(DOS[d].kind !== 'is' && /^Charges/.test(x))) : CONSULTATIONS_CAB.slice(), achats: [], dl: TELECHARGEMENTS_ACCORDES.includes(d) ? DL_CAB.slice() : [] };
  }
  /* une autorisation retirée de la page (clients, fournisseurs, produits, saisie des achats…) ne compte plus, même enregistrée avant */
  const A_ = autorisationsCabSoc(d);
  A_.cons = A_.cons.filter(x => CONSULTATIONS_CAB.includes(x)); A_.achats = []; A_.dl = A_.dl.filter(x => DL_CAB.includes(x));
  return A_;
};
const autorisationsListe = d => { const A_ = autorisationsCab(d); return [...A_.cons, ...A_.achats, ...A_.dl].sort((a, b) => a.localeCompare(b)); };
const accordeLesCharges = d => DOS[d].kind === 'is' && autorisationsCab(d).cons.includes('Charges : voir, ajouter, saisir et valider');
const accorde = (d, k) => autorisationsCab(d).cons.includes(k);
function etablissementsOuverts(d) {
  const A_ = autorisationsCab(d), L = ETABS[d] || [];
  return A_.portee === 'selection' ? L.filter(m => A_.etabs.includes(m[0])) : L;
}
function regimeClient(d) {
  if (FICHE_SOC[d]) { const F = fiscal(d); return (REGIMES.find(x => x[0] === F.reg) || [, 'Non choisi'])[1] + (F.debits ? ' · option pour les débits' : ''); }
  const D = DOS[d];
  if (D.kind === 'bnc') return 'Franchise en base de TVA';
  return D.tvaPer === 'T' ? 'Réel normal, déclaration trimestrielle (CA3)' : 'Réel normal, déclaration mensuelle (CA3)';
}
const finExercice = d => FICHE_SOC[d] ? MOIS[(fiscal(d).fin || 12) - 1] : 'décembre';
const typeActivite = d => DOS[d].shop ? 'Commerce ou atelier' : 'Services, sans vente d’articles';
function origineDuLien(d) {
  const L = S.L[d] || {};
  if (L.orig) return L;
  if (DOS[d].shop) { const p = membres(d).find(m => m.role === 'prop'); return { orig: 'desig', par: p ? p.n : null, rep: 'Claire D.' }; }
  return { orig: 'inv', par: 'Claire D.', rep: DOS[d].dir && PER[DOS[d].dir] ? PER[DOS[d].dir].n : null };
}

/* les factures à encaisser et les charges à valider de chaque client (TableauDeBordDesClients) */
function facturesAEncaisser(d) {
  if (!accorde(d, 'Factures : voir toutes celles de l’établissement')) return null;
  const etabs = etablissementsOuverts(d);
  if (!etabs.length) return null;
  const r = { nombre: 0, du: 0, nr: 0, dr: 0 };
  for (const [g] of etabs) {
    const M = etabData(d, g);
    for (const x of M.docs) {
      if (x.st === 'brouillon') continue;
      const e = etatFact(M, x);
      if (e.reste <= 0) continue;
      r.nombre++; r.du += e.reste;
      if (e.st === 'retard') { r.nr++; r.dr += e.reste; }
    }
  }
  return r;
}
const chargesAValider = d => accordeLesCharges(d) ? chargesCh(d).filter(x => x.st === 'av' || x.st === 'sc').length : 0;
function creditAVerifier(d) {
  if (!accordeLesCharges(d) || sansTvaCh(d)) return false;
  const anc = ancreCh(d);
  return !!anc && etatCredit(d, anc) === 'a_verifier';
}

/* ------------------------------------------------------------------ le client dont un écran d’établissement ou de téléchargement est ouvert */
/* les écrans d’établissement, repris tels quels, lisent la société par PER[S.per].d : pour un compte du cabinet, c'est le client ouvert */
for (const per of Object.keys(PER)) {
  if (PER[per].sp !== 'cab') continue;
  Object.defineProperty(PER[per], 'd', { configurable: true, enumerable: false, get() {
    if (!S || S.per !== per) return undefined;
    const r = routeBrute();
    if (r.v === 'm' || (r.v === 'c' && r.t === 'dl')) return (S.cabCtx || {})[per];
    if (r.v === 'c' && r.t === 'dash') return 'cab';
    return undefined;
  } });
}
const clientOuvert = () => (S.cabCtx || {})[S.per];
function ouvrirLeClient(d) { S.cabCtx = S.cabCtx || {}; S.cabCtx[S.per] = d; }
const cabConsulteUnEtablissement = () => estCab() && routeBrute().v === 'm';

/* ------------------------------------------------------------------ la coque : page d'accueil, panneau, portée */
const homeAvantCab = home;
home = function (per) { return PER[per] && PER[per].sp === 'cab' ? { v: 'c', t: 'dash' } : homeAvantCab(per); };
const panelOfAvantCab = panelOf;
panelOf = function (per, r) { return PER[per].sp === 'cab' && r && r.v === 'm' ? 'etab' : panelOfAvantCab(per, r); };
const scopeAvantCab = scope;
scope = function () {
  const p = PER[S.per] || {};
  if (p.sp === 'cab') {
    const r = routeBrute();
    if (r.v === 'm' || r.v === 'c') { const d = clientOuvert(); return { role: 'cab', mgs: d && DOS[d] ? etablissementsOuverts(d).map(m => m[0]) : [], d: p.d, lab: 'Cabinet', fin: 0, tva: 0, cab: 0, accord: 0, chg: 'none', stock: 0 }; }
  }
  return scopeAvantCab();
};
const etabsVusAvantCab = etabsVus;
etabsVus = function (d) { return estCab() && DOS[d] ? etablissementsOuverts(d) : etabsVusAvantCab(d); };

/* ------------------------------------------------------------------ le menu du cabinet (navigation du panneau, par son ordre de tri) */
const sideCabPropose = sideCab;
sideCab = function (r) {
  const prop = estProprietaireCab(), nav = (lab, icon, t, b = 0) => fiNav(lab, icon, { v: 'c', t }, r, b);
  const I = etatCab().id;
  let h = `<button class="fi-ten" data-a="go" data-r="${esc(JSON.stringify({ v: 'c', t: 'dash' }))}"><span class="tav">${esc(I.rs.slice(0, 2).toUpperCase())}</span><span style="min-width:0"><b>${esc(I.rs)}</b><small>SIREN ${SIREN_CAB}</small></span></button>`;
  h += nav('Tableau de bord', 'home', 'dash');
  if (prop) h += nav('Collaborateurs', 'users', 'collab');
  h += nav('Vérification', 'shield', 'verif');
  if (prop) h += nav('Identité', 'id', 'id');
  h += nav('Clients', 'office', 'clients');
  if (clientsTelechargeables().length) h += nav('Télécharger les documents', 'download', 'dl');
  if (prop) h += nav('Journal d’audit', 'clipboard', 'audit');
  const ancien = sideCabPropose(r).replace('<span class="nl">Tableau de bord</span>', '<span class="nl">Portefeuille</span>').replace('<span class="nl">Journal d’audit</span>', '<span class="nl">Journal des dossiers</span>');
  return PUBLIQUE ? h : h + `<div class="ng pg-ng-prop">${hi('sparkles', 16)} Proposé · cahier des charges</div>` + ancien;
};
/* les écrans du cahier des charges portent un bandeau « proposé » */
const viewCabPropose = viewCab;
viewCab = function (r) {
  if (r.v === 'c') return viewCabReel(r);
  return fiProp('<b>Écran proposé</b> par le cahier des charges : il n’existe pas encore dans PILIQI. Les écrans réels du cabinet sont en haut du menu.') + viewCabPropose(r);
};
function viewCabReel(r) {
  const prop = estProprietaireCab(), refus = () => fi403();
  switch (r.t) {
    case 'collab': return prop ? (r.x ? pgCollaborateur(r) : pgCollaborateurs()) : refus();
    case 'verif': return pgVerifCab();
    case 'id': return prop ? pgIdentiteCab() : refus();
    case 'clients':
      if (!r.x) return pgClientsCab(r);
      return versLeDossier(r);
    case 'inv': return prop ? pgClientsCab({ inv: 1 }) : refus();
    case 'dl': return clientsTelechargeables().length ? pgTelechargerCab(r) : refus();
    case 'audit': return prop ? (r.x ? pgAuditCabView(r) : pgAuditCab()) : refus();
    default: return pgDashCab();
  }
}
const RC = (t, o = {}) => JSON.stringify(Object.assign({ v: 'c', t }, o));
const lienC = (lab, t, o = {}, cls = '') => `<button type="button" class="fi-lk ${cls}" data-a="go" data-r="${esc(RC(t, o))}">${lab}</button>`;

/* ------------------------------------------------------------------ bienvenue (filament.bienvenue, libelleDuRoleDeSociete) */
const libelleDuRoleCab = () => (estProprietaireCab() ? 'Propriétaire du cabinet ' : 'Collaborateur du cabinet ') + etatCab().id.rs;
function bienvenueCab() {
  const p = PER[S.per];
  return fiSec('', `<div class="pg-bienvenue">${av(S.per)}<div class="t"><h2>Bonjour ${esc(p.n)}</h2><p>${esc(libelleDuRoleCab())}</p></div>${fiBtn('Déconnexion', 'umout', {}, { c: 'gray', icon: 'logout' })}</div>`);
}

/* ------------------------------------------------------------------ Tableau de bord (TableauDeBordDuCabinet) */
const ETAPES_CAB = { courrier: 'Saisir le code du courrier recommandé', activite: 'Faire contrôler votre code d’activité 69.20Z', ordre: 'Faire vérifier votre inscription au tableau de l’Ordre', collab: 'Créer vos collaborateurs', clients: 'Inviter vos clients', demo: 'Ouvrir ma démonstration' };
function etapesCab() {
  if (!estProprietaireCab()) return [];
  const nc = etatCab().col.filter(c => c.st !== 'retire').length, nl = liensActifs().length, demo = !!(S.demo || {}).cab;
  return [
    { titre: ETAPES_CAB.courrier, faite: true, etat: 'Validé le ' + fd(VERIF_CAB.valide) + '.', r: { v: 'c', t: 'verif' } },
    { titre: ETAPES_CAB.activite, faite: true, etat: 'Contrôlé : ' + VERIF_CAB.code + '.', r: { v: 'c', t: 'verif' } },
    { titre: ETAPES_CAB.ordre, faite: true, etat: 'Vérifiée le ' + fd(VERIF_CAB.ordreLe) + '.', r: { v: 'c', t: 'verif' } },
    { titre: ETAPES_CAB.collab, faite: nc > 0, etat: nc > 0 ? (nc > 1 ? nc + ' collaborateurs' : '1 collaborateur') :'Un compte par collaborateur, qui ne verra que les clients que vous lui confierez.', r: { v: 'c', t: 'collab' } },
    { titre: ETAPES_CAB.clients, faite: nl > 0, etat: nl > 0 ? (nl > 1 ? nl + ' clients liés' : '1 client lié') : 'Par leur SIREN, une fois votre cabinet vérifié : chacun accepte et règle ce que votre cabinet peut faire.', r: { v: 'c', t: 'inv' } },
    { titre: ETAPES_CAB.demo, faite: demo, etat: demo ? 'Votre démonstration est créée.' : 'Essayez un cabinet fictif, sans rien de votre vrai cabinet.', a: 'cabdemo' },
  ];
}
A.cabdemo = affichage(() => { const el = document.getElementById('ma-demonstration'); if (el) el.scrollIntoView({ block: 'start', behavior: 'smooth' }); });
function maDemonstrationCab() {
  if (!estProprietaireCab()) return '';
  S.demo = S.demo || {};
  const D = S.demo.cab, P = [], notes = [];
  let boutons;
  if (!D) { P.push('Un cabinet fictif, déjà rempli : ses collaborateurs, ses clients et ce qu’ils vous autorisent. Rien de votre vrai cabinet n’y entre.'); boutons = fiBtn('Créer ma démonstration', 'demcree'); }
  else {
    const jours = Math.max(0, Math.round((new Date(D.fin) - new Date(TODAY)) / 86400000));
    P.push('Supprimée le ' + fd(D.fin) + ', dans ' + plur(jours, 'jour', 'jours') + '. Vous pouvez donner le lien à votre équipe. Repère de votre démonstration : ' + D.repere + '.');
    if (D.renouv) notes.push('Ancien lien coupé le ' + dhm(D.renouv) + '.');
    if (D.zero) notes.push('Remise à zéro le ' + dhm(D.zero) + '.');
    boutons = fiBtn('Ouvrir ma démonstration', 'demouvre') + fiBtn('Renouveler le lien', 'demrenouv', {}, { c: 'gray' }) + fiBtn('Recommencer à zéro', 'demzero', {}, { c: 'gray' });
  }
  return `<div id="ma-demonstration">${fiSec(`${hi('play', 24)} Ma démonstration`, `<div class="pg-demo" data-carte-de-la-demonstration="${D ? 'prete' : 'a_creer'}">${P.map(t => `<p>${esc(t)}</p>`).join('')}<div class="pg-btns">${boutons}</div>${notes.map(t => `<p class="pg-note">${esc(t)}</p>`).join('')}<p class="pg-note">Chaque création, renouvellement, ouverture et nouveau départ s’inscrit au journal d’audit du cabinet, sans jamais le lien.</p></div>`)}</div>`;
}
/* la fenêtre de création dit « cabinet » pour un cabinet (CarteDeLaDemonstration::rienNEntre) */
const demcreeSoc = A.demcree;
A.demcree = affichage((ds, el) => {
  if (!estCab()) return demcreeSoc(ds, el);
  fiConfirm({ f: 'demcree', h: 'Créer ma démonstration', icon: 'h-play', submit: 'Créer ma démonstration', body: '<p class="fi-desc">Votre démonstration est la copie d’un cabinet fictif, que vous et votre équipe pouvez essayer pendant 30 jours ; elle est ensuite supprimée. Rien de votre vrai cabinet n’y entre. Le lien s’affiche une seule fois et part par e-mail à votre adresse de connexion.</p>' });
});
function ligneClientDuTableau(d) {
  const f = facturesAEncaisser(d), n = chargesAValider(d), cr = creditAVerifier(d), etabs = etablissementsOuverts(d).length;
  const fact = f === null ? '—' : `${f.nombre} · ${enEuros(f.du)}${f.nr > 0 ? `, dont ${enEuros(f.dr)} en retard` : ''}`;
  let ch = '';
  if (n > 0) ch += `<div>${fiLink(n > 1 ? n + ' charges à valider' : '1 charge à valider', 'cabcharges', { d, vue: 'a_valider' })}</div>`;
  if (cr) ch += `<div data-credit-de-tva-a-verifier>${fiLink('Crédit de TVA de départ à vérifier', 'cabtva', { d })}</div>`;
  return `<tr><td class="rt-t">${esc(rsClient(d))}</td><td data-l="SIREN">${esc(sirenClient(d))}</td><td data-l="Statut">Validée</td><td data-l="Fin d’exercice">${esc(ucf(finExercice(d)))}</td><td data-l="Établissements">${etabs}</td><td data-l="Factures à encaisser"${f && f.nr ? ' class="pg-retard"' : ''}>${fact}</td><td data-l="Charges" class="rt-w" data-charges-a-valider="${n}">${ch || '—'}</td><td data-l="Lié depuis">${fd(S.L[d].since)}</td><td class="rt-a">${fiGoLink('Ouvrir', { v: 'dos', d, t: 'syn' })}</td></tr>`;
}
function pgDashCab() {
  const I = etatCab().id, E = etapesCab(), L = liensOuverts();
  let h = bienvenueCab();
  if (E.length && E.some(e => !e.faite)) h += fiSec(`${hi('list', 24)} Vos étapes`, `<ol class="pg-etapes">${E.map(e => `<li>${e.faite ? `<span class="ok" aria-label="Faite">${hi('ok', 24)}</span>` : `<span class="no" aria-label="À faire">${hi('dots', 24)}</span>`}<div>${e.r ? `<button class="fi-lk u" data-a="go" data-r="${esc(JSON.stringify(e.r))}">${esc(e.titre)}</button>` : `<button class="fi-lk u" data-a="${e.a}">${esc(e.titre)}</button>`}<p>${esc(e.etat)}</p></div></li>`).join('')}</ol>`);
  h += maDemonstrationCab();
  h += fiSec(`${hi('shield', 24)} Vérification du cabinet`, `<p>Votre cabinet est validé, contrôlé 69.20Z et vérifié à l’Ordre : il peut inviter et lier ses clients.</p><p>SIREN : ${SIREN_CAB}</p>`);
  const table = L.length ? `<div class="pg-tw rt"><table class="pg-t" data-vos-clients><thead><tr><th>Client</th><th>SIREN</th><th>Statut</th><th>Fin d’exercice</th><th>Établissements</th><th>Factures à encaisser</th><th>Charges</th><th>Lié depuis</th><th><span class="sr">Ouvrir</span></th></tr></thead><tbody>${L.slice().sort((a, b) => rsClient(a).localeCompare(rsClient(b))).map(ligneClientDuTableau).join('')}</tbody></table></div>`
    : '<p>Aucun client lié ne vous est ouvert pour le moment.</p>';
  h += fiSec(`${hi('office', 24)} Vos clients`, table + `<p class="pg-gris pg-mt">${PROCHAINES_ETAPES}</p>`);
  return fiPage(esc(I.rs), h);
}
A.cabcharges = affichage(ds => {
  const f = filtresCh(ds.d);
  if (ds.vue === 'a_valider') { f.vue = 'a_valider'; f.ty = null; f.ym = null; }
  go({ v: 'c', t: 'clients', x: ds.d, s: 'charges' });
});
/* le crédit de TVA d'un client : sa page TVA, ouverte sur le bloc */
A.cabtva = affichage(ds => { S.scrollTo = 'credit-de-tva'; go({ v: 'c', t: 'clients', x: ds.d, s: 'tva' }); });

/* ------------------------------------------------------------------ Vérification du cabinet (VerificationDuCabinet) */
function pgVerifCab() {
  const V = VERIF_CAB;
  const h = fiSec(`${hi('shield', 24)} Où en est votre cabinet`, `<p>Votre cabinet est validé depuis le ${fd(V.valide)}.</p><p>Votre cabinet invitera et liera ses clients une fois validé, son code d’activité contrôlé et son inscription au tableau de l’Ordre vérifiée.</p>`)
    + fiSec(`${hi('briefcase', 24)} Code d’activité`, `<p>Code lu au répertoire Sirene : ${V.code} (${V.nomenc}).</p><p>Contrôlé le ${fd(V.activiteLe)}.</p>`)
    + fiSec(`${hi('id', 24)} Inscription au tableau de l’Ordre des experts-comptables`, `<p>N° d’inscription : ${esc(V.ordre)} · conseil régional : ${esc(V.conseil)}.</p><p>Vérifiée le ${fd(V.ordreLe)} ${esc(V.voie)}.</p>`);
  return fiPage('Vérification du cabinet', h);
}

/* ------------------------------------------------------------------ Identité du cabinet (IdentiteDuCabinet, formulaire d'IdentiteSociete pour un cabinet) */
function pgIdentiteCab() {
  const I = etatCab().id, ei = I.forme === 'ei', ro = !estProprietaireCab();
  const body = fiSec('Identité légale', fx.grid(2,
    fx.ph('SIREN', SIREN_CAB),
    fx.ph('Type d’activité', 'Cabinet d’expertise comptable', { help: 'Choisi à l’inscription, il ne change jamais.' }),
    fx.text('rs', 'Raison sociale', { val: I.rs, max: 200, dis: ro }),
    fx.sel('forme', 'Forme juridique', FORMES, { val: I.forme, c: 'cabforme', dis: ro }),
    ei ? '' : fx.text('autre', 'Libellé exact de la forme', { val: I.autre, max: 100, dis: ro, help: 'Pour une variante (SELARL, SA coopérative...) ou une autre forme : le libellé imprimé sur vos documents.' }),
    ei ? '' : `<label class="fi-fld">${fLab('Capital social')}<span class="fi-in ${ro ? 'dis' : ''}"><input name="cap" inputmode="decimal" value="${esc(I.cap == null ? '' : I.cap)}"${ro ? ' disabled' : ''}><span class="sfx">€</span></span>${fHelp('Obligatoire pour toute société commerciale ; imprimé sur vos documents quand il est renseigné.')}</label>`,
    ei ? '' : fx.tg('capv', 'Capital variable', { on: I.capv, dis: ro }),
    fx.text('imm', 'Immatriculation', { val: I.imm, ph: 'RCS Lyon', max: 100, dis: ro, help: 'RCS suivi de la ville du greffe (ex. RCS Lyon), RM suivi du département pour un artisan (ex. RM 69), ou la mention de la dispense qui s’applique.' }),
    fx.text('tva', 'N° TVA intracommunautaire', { val: I.tva, max: 20, dis: ro })))
    + fiSec(ei ? 'Adresse de l’entreprise' : 'Siège social', fx.grid(2, fx.text('adr', 'Adresse', { val: I.adr, max: 255, full: 1, dis: ro }), fx.text('comp', 'Complément d’adresse', { val: I.comp, max: 255, full: 1, dis: ro }), fx.text('cp', 'Code postal', { val: I.cp, max: 10, dis: ro }), fx.text('ville', 'Ville', { val: I.ville, max: 100, dis: ro })));
  return fiPage('Identité du cabinet', `<form data-f="cabid" class="fi-form pg-stack" novalidate>${body}${ro ? '' : `<div>${fiBtn('Enregistrer', '', {}, { submit: 1 })}</div>`}</form>`);
}
CH.cabforme = ecrit('transition.cab', el => { etatCab().id.forme = el.value; render(); });
F.cabid = ecrit('transition.cab', f => {
  const I = etatCab().id, av = Object.assign({}, I);
  const cap = fval(f, 'cap'), capN = cap === '' ? null : Number(cap.replace(/\s/g, '').replace(',', '.'));
  if (cap !== '' && !(capN >= 0)) return fiRefuse('Le capital social doit être un nombre.');
  const comm = ['sarl', 'eurl', 'sas', 'sasu', 'sa', 'sca', 'se', 'snc', 'scs'].includes(fval(f, 'forme') || I.forme);
  if (comm && capN == null) return fiRefuse('Le capital social est obligatoire pour une société commerciale.');
  if (!fval(f, 'rs')) return fiRefuse('La raison sociale est obligatoire.');
  Object.assign(I, { rs: fval(f, 'rs'), forme: fval(f, 'forme') || I.forme, autre: fval(f, 'autre'), cap: capN, capv: !!f.get('capv'), imm: fval(f, 'imm'), tva: fval(f, 'tva').replace(/[\s.-]/g, '').toUpperCase(), adr: fval(f, 'adr'), comp: fval(f, 'comp'), cp: fval(f, 'cp'), ville: fval(f, 'ville') });
  const ch = Object.keys(I).filter(k => String(I[k]) !== String(av[k]));
  if (ch.length) audit('cab', 'Opérations', 'Identité de la société modifiée', { objet: 'Société', avant: Object.fromEntries(ch.map(k => [k, av[k]])), apres: Object.fromEntries(ch.map(k => [k, I[k]])) });
  render(); fiNotify('Identité de la société enregistrée');
});
