'use strict';
/* ===================================================================
   Maquette unique (1/2) : coque Piliqi, « Qui regarde », rôles de la
   société, menu « Mon cabinet » (banque comprise), dossier vu par le
   cabinet en miroir, pages de la société.
   =================================================================== */
SRCL.cabinet = ['Saisie par le cabinet', 'pen'];
REQ_TY.chg = 'Charge renvoyée';
const RULES_V = '2027.4', RULES_DT = '2027-12-01';
Object.assign(LMD, { '0633': { s27: '2027-01-08' }, '0641': { s27: '2027-01-05' }, '0655': { s27: '2027-02-01' }, '0702': { s27: '2027-01-04' } });
Object.assign(TSPLIT, { '0633': { ines: 62, paul: 26, claire: 7, marc: 5 }, '0641': { ines: 60, paul: 28, claire: 7, marc: 5 }, '0655': { ines: 64, paul: 27, claire: 9 }, '0702': { ines: 58, paul: 30, claire: 7, marc: 5 } });
Object.assign(ACPT, { '0633': 168000, '0641': 285000, '0655': 61000, '0702': 190000 });
Object.assign(JUR, {
  '0633': { forme: 'SAS', cap: '15 000 €', dir: 'N. Lebrun, président', ass: 'N. Lebrun (100 %)', ag: '2027-06-21', aff: 'Bénéfice 2026 de 41 200 € affecté en réserves', dep: '2027-07-12', mode: 'Décisions de l’associé unique' },
  '0641': { forme: 'SAS', cap: '30 000 €', dir: 'S. Haddad, président', ass: 'S. Haddad (70 %) et L. Fontaine (30 %)', ag: '2027-06-25', aff: 'Bénéfice 2026 de 96 400 € : 66 400 € en réserves, 30 000 € de dividendes', dep: '2027-07-20', mode: 'Décisions des associés' },
  '0655': { forme: 'SARL', cap: '8 000 €', dir: 'J. Masson, gérant', ass: 'J. Masson (100 %)', ag: '2027-06-28', aff: 'Bénéfice 2026 de 22 900 € affecté en réserves', dep: '2027-07-26', mode: 'Décisions de l’associé unique' },
  '0702': { forme: 'SAS', cap: '50 000 €', dir: 'C. Ferrand, président', ass: 'C. Ferrand (60 %) et L. Ferrand (40 %)', ag: '2027-06-24', aff: 'Bénéfice 2026 de 74 800 € : 54 800 € en réserves, 20 000 € de dividendes', dep: '2027-07-19', mode: 'Décisions des associés' },
});
Object.assign(WHO, {
  '0633': [['Comptabilité : Z de caisse, factures, banque', 'Contrôle mensuel du registre des téléphones et du livre de police', 'TVA trimestrielle (CA3), déposée après votre accord', 'Comptes annuels, liasse fiscale, impôt sur les sociétés', 'Décisions de l’associé unique et dépôt au greffe'],
    ['Clôturer la caisse chaque soir : les Z arrivent seuls au cabinet', 'Inscrire chaque rachat au livre de police, pièce d’identité comprise', 'Déposer les tickets et factures papier dans « Charges »', 'Répondre aux demandes du cabinet', 'Donner votre accord sur chaque déclaration de TVA']],
  '0641': [['Comptabilité des 3 boutiques : Z, factures, banque, recharges', 'Contrôle mensuel du registre des téléphones et du livre de police', 'TVA mensuelle (CA3), déposée après votre accord', 'Comptes annuels, liasse fiscale, impôt sur les sociétés', 'Décisions des associés et dépôt au greffe'],
    ['Clôturer chaque caisse le soir', 'Indiquer l’établissement de chaque dépense déposée', 'Inscrire les rachats au livre de police', 'Répondre aux demandes du cabinet', 'Donner votre accord sur chaque déclaration de TVA']],
  '0655': [['Comptabilité : Z, rachats, dépôt-vente, banque', 'Contrôle du livre de police et du registre des dépôts', 'TVA trimestrielle (CA3), déposée après votre accord', 'Comptes annuels, liasse fiscale, impôt sur les sociétés'],
    ['Inscrire chaque rachat au livre de police', 'Tenir le registre des dépôts et reverser les déposants', 'Déposer les factures papier dans « Charges »', 'Répondre aux demandes du cabinet']],
  '0702': [['Comptabilité des 2 établissements (Lyon et Fort-de-France)', 'TVA mensuelle aux taux de métropole et des DOM', 'Déclarations OSS des ventes à distance dans l’Union', 'Comptes annuels, liasse fiscale, impôt sur les sociétés', 'Décisions des associés et dépôt au greffe'],
    ['Clôturer chaque caisse le soir', 'Conserver les preuves de sortie des envois vers les DOM et hors de l’Union', 'Déposer les factures papier dans « Charges »', 'Répondre aux demandes du cabinet', 'Donner votre accord sur chaque déclaration de TVA']],
});
Object.assign(INV_NAT, {
  '0633': [['707300', 'Téléphones neufs', 20], ['706400', 'Réparations', 20], ['707500', 'Accessoires', 20]],
  '0641': [['707300', 'Téléphones neufs', 20], ['706400', 'Réparations', 20], ['707500', 'Accessoires', 20]],
  '0655': [['707500', 'Accessoires et pièces', 20], ['706800', 'Commissions de dépôt-vente', 20]],
  '0702': [['707010', 'Épicerie fine · Lyon', 5.5, 'LYO'], ['707020', 'Vins et spiritueux · Lyon', 20, 'LYO'], ['706210', 'Ateliers et dégustations · Lyon', 20, 'LYO'], ['707010', 'Épicerie fine · Fort-de-France', 2.1, 'FDF'], ['707020', 'Rhums et spiritueux · Fort-de-France', 8.5, 'FDF'], ['707010', 'Envoi vers La Réunion ou la métropole (exportation, preuve de sortie à garder)', 0, 'FDF']],
});
const WHOG = [
  ['Cabinet Exemple · espace du cabinet', ['claire', 'paul', 'ines', 'sarah', 'marc']],
  ['SAS Atelier Morel · menuiserie', ['jmorel']], ['SARL Hôtel des Tilleuls · hôtel-restaurant', ['srenaud']], ['Dr A. K. · médecin', ['drak']],
  ['SAS Lebrun Mobile · téléphonie, Lyon', ['nlebrun']], ['SAS Mobile Express · 3 boutiques de téléphonie', ['shaddad', 'lfontaine', 'hperrin', 'tgirard']],
  ['SARL Troc Multimédia · occasion et dépôt-vente', ['jmasson']], ['SAS Maison Ferrand · épicerie fine, Lyon et Martinique', ['cferrand', 'lferrand', 'mjoseph']],
];
const sub = o => { const r = Object.assign({}, route(), o); Object.keys(r).forEach(k => { if (r[k] == null || r[k] === '') delete r[k]; }); return r; };
const rateL = r => r ? String(r).replace('.', ',') + ' %' : 'Sans TVA';
const ng = (t, x = '') => `<div class="ng">${t}${x}</div>`;
function socLock(tx) { return `<div class="lockbox">${ic('lock', 22)}<div><b>Réservé à d’autres rôles</b><p>${tx || 'Votre rôle dans la société ne donne pas accès à cet écran.'} Les rôles se règlent dans « La société › Comptes et rôles ».</p></div></div>`; }

/* ------------------------------------------------------------------ coque */
function home(per) { const p = PER[per]; if (p.sp === 'soc') return { v: 'acc' }; if (per === 'sarah') return { v: 'dos', d: '0427', t: 'paie' }; if (per === 'marc') return { v: 'jur' }; return { v: 'home' }; }
function render() {
  regNew();
  const p = PER[S.per];
  document.body.dataset.sp = p.sp;
  const r = route(), rk = JSON.stringify([S.per, r]), same = rk === lastRK, y = window.scrollY;
  lastRK = rk; markSeen(r);
  let body;
  try { body = p.sp === 'cab' ? viewCab(r) : viewSoc(r); }
  catch (err) { console.error(err); body = `<div class="lockbox">${ic('warn', 22)}<div><b>Écran indisponible</b><p>${esc(err.message)}</p></div></div>`; }
  $('#app').innerHTML = band() + topbar() + `<div class="shell"><nav class="side" id="side" aria-label="Menu principal">${sidebar(r)}</nav><div class="scrim" data-a="navclose"></div><main class="main" id="main">${body}</main></div>`;
  renderTour();
  document.querySelectorAll('.gcw').forEach(w => { const on = w.querySelector('th.on'); if (on && on.offsetLeft + on.offsetWidth > w.clientWidth) w.scrollLeft = on.offsetLeft - 170; });
  document.body.classList.toggle('tour-open', !!S.tourOpen);
  if (same) window.scrollTo(0, y); else window.scrollTo(0, 0);
  save();
}
function whoOptions() { return WHOG.map(([lab, ks]) => `<optgroup label="${esc(lab)}">${ks.map(k => `<option value="${k}"${k === S.per ? ' selected' : ''}>${esc(PER[k].n + ' · ' + PER[k].r)}</option>`).join('')}</optgroup>`).join(''); }
function band() {
  const { done, total } = tourProgress();
  return `<div class="band"><span class="bdot"></span><b class="hide-s">Démonstration</b><span class="bt hide-s">${fdl(TODAY)}, ${clock()} · données fictives</span>
  <label class="qr"><span>Qui regarde</span><select data-c="whosel" aria-label="Qui regarde l’écran">${whoOptions()}</select></label><span class="sp"></span>
  <button class="bb rv hide-s" data-a="go" data-r="${esc(JSON.stringify(PER[S.per].sp === 'cab' ? { v: 'params' } : { v: 'soc', t: 'id' }))}" title="Règles fiscales et sociales tenues à jour automatiquement">${ic('shield', 15)}<span>Règles à jour · ${RULES_V}</span></button>
  <button class="bb" data-a="tour">${ic('play', 16)}<span class="hide-s">Parcours guidé</span><span class="pill">${done}/${total}</span></button>
  <button class="bb" data-a="reset" aria-label="Réinitialiser la démonstration">${ic('refresh', 16)}<span class="hide-s">Réinitialiser</span></button></div>`;
}
CH.whosel = ecrit('transition.per', el => A.as({ p: el.value }));
function topbar() {
  const p = PER[S.per], n = unread().length, soc = p.sp === 'soc';
  return `<header class="top">
  <button class="ib ham" data-a="nav" aria-label="Ouvrir le menu">${ic('menu')}</button>
  <div class="brand"><span class="logo" aria-hidden="true">P</span><span class="bn">PILIQI</span><span class="bctx">${soc ? 'Espace de la société · <b>' + esc(DOS[p.d].nom) + '</b>' : 'Espace du cabinet · <b>Cabinet Exemple</b>'}</span></div>
  <button class="srch" data-a="palette">${ic('search', 16)}<span>Rechercher</span><kbd>Ctrl K</kbd></button>
  <span class="sp"></span>
  <button class="ib" data-a="theme" aria-label="Changer de thème" title="Thème clair ou sombre">${ic('moon')}</button>
  <button class="ib bell" data-a="notifs" aria-label="Notifications">${ic('bell')}${n ? `<span class="badge">${n}</span>` : ''}</button>
  <button class="who" data-a="who" aria-label="Changer de personne">${av(S.per)}<span class="who-t"><b>${esc(p.n)}</b><small>${esc(p.r)}</small></span>${ic('down', 14)}</button>
  </header>`;
}
A.who = affichage((ds, el) => {
  const g = ks => ks.map(k => `<button class="pi${k === S.per ? ' on' : ''}" data-a="as" data-p="${k}">${av(k)}<span><b>${esc(PER[k].n)}</b><small>${esc(PER[k].r)}</small></span>${k === S.per ? ic('check', 16) : ''}</button>`).join('');
  openPop(`<div class="pop-h">Qui regarde ?</div>${WHOG.map(([lab, ks]) => `<div class="pop-g">${esc(lab)}</div>${g(ks)}`).join('')}`, el, 'wide scroll');
});
function myNotifs() {
  const p = PER[S.per];
  return S.nt.filter(n => {
    if (n.to === 'per:' + S.per) return true;
    if (p.sp === 'soc') {
      if (n.to !== 'soc:' + p.d) return false;
      const sc = scope(); if (sc.cab) return true;
      return !!(n.r && n.r.v === 'fin' && ['charges', 'stock'].includes(n.r.t) && (sc.chg === 'all' || (n.mg && (sc.mgs || []).includes(n.mg))));
    }
    if (!n.to.startsWith('cab:')) return false;
    if (S.per === 'sarah') return n.tag === 'paie';
    if (S.per === 'marc') return n.tag === 'jur';
    if (S.per === 'ines') return n.tag !== 'edi';
    return !!RIGHTS[S.per];
  });
}
function sidebar(r) { return PER[S.per].sp === 'cab' ? sideCab(r) : sideSoc(r); }
function sideCab(r) {
  let h = '';
  if (S.per === 'sarah') {
    h += navItem('Paie · Atelier Morel', 'pay', { v: 'dos', d: '0427', t: 'paie' }, r);
    h += navItem('Échéancier social', 'cal', { v: 'ech' }, r) + navItem('Messagerie', 'chat', { v: 'msgs' }, r);
    return h + ng('Cabinet') + navItem('Collaborateurs et droits', 'users', { v: 'team' }, r) + navItem('Veille et mises à jour', 'refresh', { v: 'params' }, r) + sideFoot();
  }
  if (S.per === 'marc') {
    h += navItem('Juridique', 'gavel', { v: 'jur' }, r) + navItem('Échéancier', 'cal', { v: 'ech' }, r) + navItem('Messagerie', 'chat', { v: 'msgs' }, r);
    h += ng('Clients') + DLIST.filter(d => DOS[d].kind === 'is' && dosVisible(d)).map(d => navItem(`<span class="nd">${d}</span> ${DOS[d].court}`, 'folder', { v: 'dos', d, t: 'juridique' }, r)).join('');
    return h + ng('Cabinet') + navItem('Collaborateurs et droits', 'users', { v: 'team' }, r) + navItem('Veille et mises à jour', 'refresh', { v: 'params' }, r) + sideFoot();
  }
  const T = tasks();
  h += navItem('Tableau de bord', 'home', { v: 'home' }, r) + navItem('À traiter', 'inbox', { v: 'queue' }, r) + navItem('Échéancier', 'cal', { v: 'ech' }, r) + navItem('Messagerie', 'chat', { v: 'msgs' }, r);
  h += ng('Clients');
  for (const d of DLIST.filter(dosVisible)) {
    const L = S.L[d];
    const dot = L.st === 'liee' ? '<span class="ld on" title="Espace relié"></span>' : L.st === 'inv' ? '<span class="ld inv" title="Invitation envoyée"></span>' : '<span class="ld" title="Non relié"></span>';
    const on = r.v === 'dos' && r.d === d;
    h += `<button class="ni${on ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d, t: on ? r.t : 'syn' }))}"><span class="dsq c-${DOS[d].color}" aria-hidden="true"></span><span class="nl"><span class="nd">${d}</span> ${DOS[d].court}</span>${dot}</button>`;
  }
  h += sideNew(r);
  h += ng('Cabinet') + navItem('Collaborateurs et droits', 'users', { v: 'team' }, r) + navItem('Veille et mises à jour', 'refresh', { v: 'params' }, r) + navItem('Journal d’audit', 'shield', { v: 'audit' }, r);
  return h + sideFoot();
}
function sideSocProp(r) {
  const p = PER[S.per], d = p.d, D = DOS[d], L = S.L[d], linked = L.st === 'liee', sc = scope(), bk = D.kind === 'bnc';
  const todo = S.req.filter(q => q.d === d && q.st === 'open').length;
  const unreadMsg = S.msg.filter(m => m.d === d && PER[m.by] && PER[m.by].sp === 'cab' && !(S.rd['msg:' + S.per] || []).includes(m.id)).length;
  const chg = chScope(d, chargesOf(d), 'soc'), nch = chg.filter(x => x.st === 'renv' || (x.st === 'sc' && x.p && (x.p.by === p.n || sc.chg === 'all'))).length;
  let h = navItem('Tableau de bord', 'home', { v: 'acc' }, r);
  h += ng('Finances');
  if (D.kind === 'is') h += navItem('Charges', 'receipt', { v: 'fin', t: 'charges' }, r, nch);
  if (D.kind === 'is' && sc.tva) h += navItem('TVA', 'scale', { v: 'fin', t: 'tva' }, r, ((S.tva[d] || {})[curPer(d)] || {}).st === 'sent' && sc.accord ? 1 : 0);
  if (sc.fin) {
    h += navItem('Trésorerie', 'chart', { v: 'fin', t: 'treso' }, r) + navItem('Impôts et taxes', 'cal', { v: 'fin', t: 'impots' }, r);
    if (D.kind === 'is') h += navItem('Rémunérations', 'pay', { v: 'fin', t: 'remu' }, r) + navItem('Associés et dividendes', 'users', { v: 'fin', t: 'assoc' }, r);
  }
  const shopStock = (SEED.REG[d] || []).length > 0;
  if (sc.fin || D.shop) {
    h += ng('Activité');
    if (sc.fin || D.shop) h += navItem(bk ? 'Recettes' : D.shop ? 'Ventes et caisses' : 'Ventes', 'tag', { v: 'ventes' }, r);
    if (sc.fin && !D.shop) h += navItem(bk ? 'Dépenses' : 'Achats et dépenses', 'cart', { v: 'achats' }, r);
    if (shopStock && sc.stock) h += navItem('Stock et occasions', 'brief', { v: 'fin', t: 'stock' }, r);
    else if (shopStock && vendeurAutorise(d)) h += navItem('Livre de police', 'book', { v: 'fin', t: 'stock' }, r);
  }
  h += `<div class="ng mc-h">${ic('brief', 15)} Mon cabinet${linked ? '' : L.st === 'inv' ? ' <span class="chip info s">1 invitation</span>' : ''}</div>`;
  if (!sc.cab) h += `<p class="ng-note">${ic('lock', 13)} Réservé au propriétaire et aux administrateurs de toute la société. Vos dépôts de charges arrivent quand même au cabinet.</p>`;
  else {
    h += navItem('Vue d’ensemble', 'eye', { v: 'mc', t: 'over' }, r);
    if (linked) {
      h += navItem('À faire', 'check', { v: 'mc', t: 'todo' }, r, todo) + navItem('Messages', 'chat', { v: 'mc', t: 'msg' }, r, unreadMsg) + navItem('Documents', 'file', { v: 'mc', t: 'docs' }, r);
      h += navItem('Banque', 'bank', { v: 'mc', t: 'banque' }, r);
      h += navItem(bk ? 'Recettes et dépenses' : 'Comptabilité', 'book', { v: 'mc', t: 'compta' }, r) + navItem('Déclarations', 'receipt', { v: 'mc', t: 'decl' }, r);
      if (d === '0427') h += navItem('Paie', 'pay', { v: 'mc', t: 'paie' }, r);
      if (D.kind === 'is') h += navItem('Juridique', 'gavel', { v: 'mc', t: 'jur' }, r);
      h += navItem('Mission et honoraires', 'brief', { v: 'mc', t: 'mission' }, r);
      h += navItem('Le dossier vu par le cabinet', 'eye', { v: 'mir' }, r);
    }
    h += navItem('Liaison et partage', 'link', { v: 'mc', t: 'liaison' }, r);
  }
  h += ng('La société');
  if (D.shop) h += navItem((ETABS[d] || []).length > 1 ? 'Établissements' : 'Établissement', 'home', { v: 'soc', t: 'etabs' }, r);
  h += navItem('Identité et paramètres fiscaux', 'gear', { v: 'soc', t: 'id' }, r);
  if (sc.role === 'prop' || sc.role === 'admin') h += navItem('Comptes et rôles', 'users', { v: 'soc', t: 'roles' }, r) + navItem('Journal d’audit', 'shield', { v: 'soc', t: 'audit' }, r);
  return h + sideFoot();
}
function sideFoot() {
  const p = PER[S.per];
  if (p.sp === 'cab') return `<div class="sfoot">Espace du cabinet. Le sélecteur « Qui regarde », en haut, fait passer côté société : chaque action apparaît aussitôt de l’autre côté.</div>`;
  const sc = scope();
  return `<div class="sfoot"><b>${esc(CROLE[sc.role].lab)}</b>${sc.mgs ? ' · ' + sc.mgs.map(g => esc(etabLab(p.d, g))).join(', ') : ''}<br>${sc.cab ? '« Mon cabinet » réunit tout le travail du cabinet, banque comprise. « Le dossier vu par le cabinet » montre les mêmes écrans que votre comptable, en lecture.' : 'Vous voyez les écrans de votre périmètre. Le cabinet ne peut jamais toucher à la vente, à la caisse, aux comptes ni aux réglages de la société.'}</div>`;
}
function viewCab(r) {
  switch (r.v) {
    case 'queue': return cabQueue(r);
    case 'ech': return cabEch(r);
    case 'msgs': return cabMsgs(r);
    case 'team': return cabTeam();
    case 'params': return cabVeille();
    case 'audit': return cabAudit();
    case 'jur': return cabJur();
    case 'dos': if (!dosVisible(r.d)) return `<div class="lockbox" data-hors-equipe>${ic('lock', 22)}<div><b>Accès réservé</b><p>Ce client n’est pas dans votre équipe : le propriétaire du cabinet compose l’équipe de chaque client, depuis son dossier.</p></div></div>`; return DOS[r.d] && DOS[r.d].onb ? onbDos(r.d, r) : cabDos(r);
    default: return cabHome2();
  }
}
function cabAudit() {
  const L = S.log.slice().sort((a, b) => b.at.localeCompare(a.at)).slice(0, 60);
  return pageHead('Journal d’audit', 'Chaque action faite sur un dossier, par le cabinet comme par le client, horodatée et conservée. Rien ne s’efface : une correction est une nouvelle ligne.') + card('Dernières actions', logList(L, true));
}

/* ------------------------------------------------------------------ dossier (cabinet) : onglets Charges et Stock, bouton miroir */
function dosTabs(d) {
  const T = dosTabsBase(d), D = DOS[d];
  T.splice(1, 0, { k: 'fiche', l: 'Fiche' });
  const i = T.findIndex(x => x.k === 'pieces');
  if (i >= 0 && D.kind === 'is') T.splice(i + 1, 0, { k: 'charges', l: 'Charges', n: chargesOf(d).filter(x => x.st === 'av' || x.st === 'sc').length });
  const j = T.findIndex(x => x.k === 'ctrl');
  if (j >= 0 && (SEED.REG[d] || []).length) T.splice(j, 0, { k: 'stock', l: 'Stock et occasions', n: stockAlerts(d, 'cab') });
  const tv = T.find(x => x.k === 'tva'); if (tv && S.cred[d] && S.cred[d].st === 'a_verifier') tv.w = 1;
  return T;
}
const DOSV = () => ({ syn: tSyn, fiche: d => pgFiche(d), pieces: tPieces, charges: (d, r) => pgCharges(d, r, 'cab'), banque: tBanque, ecr: tEcr, comptes: tComptes, tva: (d, r) => pgTva(d, r, 'cab'),
  stock: (d, r) => pgStock(d, r, 'cab'), ctrl: tCtrl, paie: tPaie, juridique: tJurD, conseil: tConseil, bnc: tBnc, mission: tMission, echanges: tEch });
function cabDos(r) {
  const d = r.d; if (!DOS[d]) return cabHome();
  const tabs = dosTabs(d); let t = r.t || 'syn';
  if (!tabs.some(x => x.k === t)) t = 'syn';
  return dosHead(d, tabs, t) + `<div class="tabp">${DOSV()[t](d, r)}</div>`;
}
const MIR_T = ['syn', 'fiche', 'pieces', 'charges', 'banque', 'ecr', 'comptes', 'tva', 'stock', 'ctrl', 'paie', 'juridique', 'bnc', 'echanges'];
function dosHead(d, tabs, t) {
  const D = DOS[d], L = S.L[d];
  const lk = L.st === 'liee' ? chip(ic('link', 13) + 'Espace relié depuis le ' + fd(L.since), 'ok') + (D.kind === 'is' && !L.sh.banque ? chip('Banque non partagée', 'warn') : '')
    : L.st === 'inv' ? chip('Invitation envoyée ' + ftime(L.invAt), 'info') : chip('Espace client non relié', 'bad');
  return `<div class="dhead">
    <div class="crumb">${goLink('Clients', { v: 'c', t: 'clients' })}<span aria-hidden="true">›</span><span>Dossier ${d}</span></div>
    <div class="dtop"><span class="dcode c-${D.color}">${d}</span><div class="dtt"><h1>${esc(D.nom)}</h1><p class="sub">${esc(D.act)} · ${D.kind === 'is' ? 'IS · TVA ' + (D.tvaPer === 'T' ? 'trimestrielle' : 'mensuelle') + ' (CA3)' : 'BNC (2035) · exonéré de TVA'}</p></div>
</div>
    <div class="dmeta">${lk}<span class="team">${equipeDuDossier(d).map(m => avMembre(m, 'sm')).join('')}</span></div>
    <nav class="tabs" aria-label="Onglets du dossier">${tabs.map(x => `<button class="tab${x.k === t ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d, t: x.k }))}"${x.k === t ? ' aria-current="page"' : ''}>${x.l}</button>`).join('')}</nav>
  </div>`;
}

/* ------------------------------------------------------------------ miroir : le dossier vu par le cabinet */
const MIR_A = new Set(['go', 'docview', 'ask', 'tvaok', 'chfix', 'chsc', 'chdel', 'chview', 'chadd', 'lpid', 'mirask', 'answerq']);
const MIR_F = new Set(['msg', 'ecrf']);
const MIR_C = new Set(['autosub', 'glacc']);
function sanitize(html, d) {
  const t = document.createElement('template'); t.innerHTML = html;
  const R = t.content;
  R.querySelectorAll('[data-a]').forEach(el => {
    const a = el.dataset.a;
    if (a === 'go') {
      let r; try { r = JSON.parse(el.dataset.r); } catch (e) { el.remove(); return; }
      if (r.v === 'dos') {
        if (r.d && r.d !== d) { el.remove(); return; }
        if (r.t && !MIR_T.includes(r.t)) { el.remove(); return; }
        const nr = Object.assign({}, r, { v: 'mir' }); delete nr.d; el.dataset.r = JSON.stringify(nr);
        if (/^\s*Corriger\s*$/.test(el.textContent)) el.textContent = 'Voir';
      } else if (['home', 'queue', 'ech', 'msgs', 'team', 'params', 'jur', 'audit'].includes(r.v)) el.remove();
      return;
    }
    if (!MIR_A.has(a)) el.remove();
  });
  R.querySelectorAll('form').forEach(f => {
    if (MIR_F.has(f.dataset.f)) return;
    f.querySelectorAll('input,select,textarea').forEach(x => { x.disabled = true; });
    f.querySelectorAll('button').forEach(b => b.remove());
    f.removeAttribute('data-f');
  });
  R.querySelectorAll('[data-c]').forEach(x => { if (!MIR_C.has(x.dataset.c)) { x.removeAttribute('data-c'); x.disabled = true; } });
  R.querySelectorAll('[data-i]').forEach(x => x.removeAttribute('data-i'));
  R.querySelectorAll('svg.i').forEach(s => { if (s.innerHTML.includes('M8 10.5V8')) { const p = s.closest('p,span,small'); if (p) p.remove(); } });
  R.querySelectorAll('.acts').forEach(a => { if (!a.querySelector('button,a,.chip') && !a.textContent.trim()) a.remove(); });
  return t.innerHTML;
}
function mirTabs(d) {
  MIRV = true; let T;
  try { T = dosTabs(d).filter(x => MIR_T.includes(x.k)); } finally { MIRV = false; }
  return T;
}
function mirView(d, r) {
  const sc = scope();
  if (!sc.cab) return socLock('Le dossier tenu par le cabinet est réservé au propriétaire et aux administrateurs de toute la société.');
  if (S.L[d].st !== 'liee') return mcHead('Le dossier vu par le cabinet', 'Disponible dès que votre espace est relié au cabinet.') + mcNotLinked(d);
  const tabs = mirTabs(d); let t = r.t || 'syn';
  if (!tabs.some(x => x.k === t)) t = 'syn';
  const V = DOSV(), rr = Object.assign({}, r, { v: 'mir', t });
  let inner;
  if (t === 'charges') inner = pgCharges(d, rr, 'soc');
  else if (t === 'tva') inner = pgTva(d, rr, 'soc');
  else if (t === 'stock') inner = pgStock(d, rr, 'soc');
  else { MIRV = true; try { inner = sanitize(V[t](d, rr), d); } finally { MIRV = false; } }
  const D = DOS[d];
  return `<div class="dhead mirh">
    <div class="crumb"><span>Mon cabinet</span><span aria-hidden="true">›</span><span>Le dossier vu par le cabinet</span></div>
    <div class="dtop"><span class="dcode c-${D.color}">${d}</span><div class="dtt"><h1>${esc(D.nom)}</h1><p class="sub">Les écrans de votre comptable, à l’identique. Vous lisez tout ; vous agissez seulement là où le cabinet attend une réponse.</p></div>
    <div class="pha">${btn(ic('chat', 16) + '<span>Poser une question sur cet écran</span>', 'mirask', { t }, 'p')}</div></div>
    <div class="mirbar">${ic('eye', 15)}<span><b>Lecture seule</b> · même dossier, mêmes chiffres, au même instant que ${esc(PER[D.team.cm].n)} et ${esc(PER[D.team.col].n)}.</span></div>
    <nav class="tabs" aria-label="Onglets du dossier">${tabs.map(x => `<button class="tab${x.k === t ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify({ v: 'mir', t: x.k }))}"${x.k === t ? ' aria-current="page"' : ''}>${x.l}${x.n ? `<span class="tn${x.bad ? ' bad' : ''}">${x.n}</span>` : ''}</button>`).join('')}</nav>
  </div><div class="tabp mir">${inner}</div>`;
}
const TABN = { syn: 'Synthèse', fiche: 'Fiche du dossier', pieces: 'Pièces', charges: 'Charges', banque: 'Banque', ecr: 'Écritures', comptes: 'Comptes', tva: 'TVA', stock: 'Stock et occasions', ctrl: 'Contrôles', paie: 'Paie', juridique: 'Juridique', bnc: 'Déclaration 2035', echanges: 'Échanges' };
A.mirask = affichage(ds => askModal('Écran « ' + (TABN[ds.t] || 'Synthèse') + ' » du dossier', ''));
A.ask = affichage(ds => askModal(ds.ctx || 'Votre dossier', ds.tx || ''));
function askModal(ctx, tx) {
  const d = PER[S.per].d, D = DOS[d];
  openModal('Poser une question au cabinet', `<form data-f="ask" id="f-ask"><input type="hidden" name="ctx" value="${esc(ctx)}"><p class="muted small">${ic('info', 14)} À propos de : <b>${esc(ctx)}</b> · la question arrive chez ${esc(PER[D.team.cm].n)} et ${esc(PER[D.team.col].n)}, dans la messagerie du dossier.</p>
    <label class="fl"><span>Votre question</span><textarea name="tx" rows="4" required>${esc(tx)}</textarea></label></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-ask">${ic('send', 16)}Envoyer</button>`);
}
F.ask = ecrit('transition.msg', f => {
  const d = PER[S.per].d, tx = (f.get('tx') || '').trim(); if (!tx) return;
  const full = '[' + f.get('ctx') + '] ' + tx;
  S.msg.push({ id: uid('m'), d, by: S.per, at: stamp(), tx: full });
  notify('cab:' + d, PER[S.per].n + ' pose une question : « ' + (full.length > 80 ? full.slice(0, 80) + '…' : full) + ' »', { v: 'dos', d, t: 'echanges' });
  logA(d, 'a posé une question au cabinet (' + f.get('ctx') + ')'); tick(1); closeModal(); toast('Question envoyée : le cabinet la retrouve dans le dossier', 'ok'); render();
});

/* ------------------------------------------------------------------ routeur de la société */
function viewSocProp(r) {
  const d = PER[S.per].d, sc = scope(), D = DOS[d];
  switch (r.v) {
    case 'acc': return socDash(d, r);
    case 'fin': return finView(d, r);
    case 'mir': return mirView(d, r);
    case 'soc': return socAdmin(d, r);
    case 'ventes': return (sc.fin || D.shop) ? (D.shop ? socVentesShop(d, r) : socVentes(d, r)) : socLock();
    case 'achats': return sc.fin ? socAchats(d, r) : socLock();
    case 'banque': return sc.cab ? mcBank(d, r) : socLock('La banque est réservée au propriétaire et aux administrateurs de toute la société.');
    default: return sc.cab ? mcView(d, r) : socLock('Le menu « Mon cabinet » est réservé au propriétaire et aux administrateurs de toute la société.');
  }
}
function mcView(d, r) {
  const L = S.L[d], t = r.t || 'over';
  if (t === 'liaison') return mcLiaison(d);
  if (L.st !== 'liee') return mcHead('Vue d’ensemble', L.st === 'inv' ? 'Une invitation de votre expert-comptable vous attend.' : 'Aucun cabinet n’est encore relié à votre espace Piliqi.') + mcNotLinked(d);
  if (t === 'banque') return mcBank(d, r);
  const V = { over: mcOver, todo: mcTodo, msg: mcMsg, docs: mcDocs, compta: mcCompta, decl: mcDecl, paie: mcPaie, jur: mcJur, mission: mcMission };
  const ok = V[t] && (t !== 'paie' || d === '0427') && (t !== 'jur' || DOS[d].kind === 'is');
  return (ok ? V[t] : mcOver)(d, r);
}
function mcBank(d, r) { return `<div class="eyebrow">${ic('brief', 14)} Mon cabinet · Cabinet Exemple</div>` + socBanque(d, r); }
function finView(d, r) {
  const sc = scope(), D = DOS[d];
  switch (r.t) {
    case 'charges': return D.kind === 'is' ? pgCharges(d, r, 'soc') : socLock();
    case 'tva': return sc.tva ? pgTva(d, r, 'soc') : socLock('La TVA est réservée au propriétaire et aux administrateurs de toute la société.');
    case 'stock': return sc.stock ? pgStock(d, r, 'soc') : vendeurAutorise(d) ? pgLivreSeul(d, r) : socLock();
    case 'treso': return sc.fin ? pgTreso(d) : socLock();
    case 'impots': return sc.fin ? pgImpots(d) : socLock();
    case 'remu': return sc.fin ? pgRemu(d) : socLock();
    case 'assoc': return sc.fin ? pgAssoc(d) : socLock();
    default: return socDash(d, r);
  }
}

/* ------------------------------------------------------------------ tableau de bord de la société */
function salesBy(d, from, to, mg) {
  let ht = 0, occ = 0, n = 0;
  for (const e of S.E) {
    if (e.d !== d || e.j !== 'VT' || e.dt < from || e.dt > to || (mg && e.mg !== mg)) continue;
    for (const l of e.l) { const v = (l.c || 0) - (l.d || 0); if (l.a.startsWith('70')) ht += v; if (MARGE_ACC.includes(l.a)) occ += v; }
    n++;
  }
  return { ht, occ, n };
}
function socDash(d, r) {
  const D = DOS[d];
  if (!D.shop) return socAcc(d);
  const p = PER[S.per], sc = scope(), etabs = (ETABS[d] || []).filter(m => !sc.mgs || sc.mgs.includes(m[0]));
  let h = pageHead('Tableau de bord', fdl(TODAY) + ' · ' + esc(D.nom) + (sc.mgs ? ' · ' + sc.mgs.map(g => esc(etabLab(d, g))).join(', ') : ''));
  const chg = chScope(d, chargesOf(d), 'soc'), me = p.n;
  const mine = chg.filter(x => x.st !== 'ok' && x.p && x.p.by === me);
  const ren = chg.filter(x => x.st === 'renv'), scl = chg.filter(x => x.st === 'sc'), av_ = chg.filter(x => x.st === 'av');
  if (ren.length) h += callout('bad', plural(ren.length, 'charge renvoyée', 'charges renvoyées') + ' par le cabinet', ren.map(x => esc(x.four || 'Justificatif') + ' : « ' + esc(x.p.renv ? x.p.renv.motif : '') + ' »').join(' · '), goBtn('Ouvrir les charges', { v: 'fin', t: 'charges' }, 'p s'));
  if (sc.role === 'vend') {
    h += `<div class="tiles s3">${tile('Mes dépôts en cours', mine.length, 'En attente du cabinet')}${tile('À compléter', scl.filter(x => x.p.by === me).length, 'Photos sans chiffres', scl.length ? 'warn' : '')}${tile('Renvoyées', ren.length, 'À corriger', ren.length ? 'bad' : '')}</div>`;
    h += grid('g2', card('Déposer une dépense', `<p>Un ticket de parking, un achat de fournitures pour l’établissement ? Photographiez-le : le cabinet le reçoit aussitôt et vous dit s’il manque quelque chose.</p><div class="acts">${btn(ic('upload', 16) + 'Ajouter une charge', 'chadd', { d }, 'p')}</div>`),
      card('Ce que vous voyez', `<ul class="ticks"><li>Vos propres dépôts de charges, et leur état au cabinet.</li><li>Les caisses de votre établissement.</li></ul><ul class="ticks no"><li>Les chiffres de la société, la TVA, la banque et le cabinet : réservés aux administrateurs.</li></ul>`));
    return h;
  }
  const nov = salesBy(d, '2027-11-01', '2027-11-30');
  const pend = S.PC.filter(x => x.d === d && x.kind === 'zt' && x.st === 'todo' && (!sc.mgs || sc.mgs.includes(x.mg || x.z.mg)));
  const pendHT = pend.reduce((s, x) => { const z = zNorm(x.z); return s + z.ht + z.occ.reduce((t, o) => t + o.ttc - o.tva, 0); }, 0);
  if (sc.fin) {
    const K = kpis(d), est = tvaEst(d);
    h += `<div class="tiles">${tile('Ventes de novembre', eur0(nov.ht + pendHT), 'Hors taxes · ' + plural(pend.length, 'Z') + ' en cours de comptabilisation')}${(SEED.REG[d] || []).length ? tile('Occasions (marge)', eur0(margeMois(d, '2027-11').mb), 'Marge HT des objets vendus en novembre') : tile('Trésorerie', eur0(K.treso), 'Banque et caisses')}${tile('TVA ' + perNom(d), eur0(Math.abs(est.v)), (est.v < 0 ? 'Crédit · ' : est.snap ? 'Déclarée · ' : 'Estimation · ') + (perOpen(d) ? 'période en cours' : TVA_ST[tvaSt(d)][0].toLowerCase()))}${tile('Charges à valider au cabinet', av_.length + scl.length, scl.length ? plural(scl.length, 'photo') + ' sans chiffres' : 'Déposées par l’équipe', scl.length ? 'warn' : '')}</div>`;
  } else {
    const mg = sc.mgs[0], s = salesBy(d, '2027-11-01', '2027-11-30', mg);
    const pm = pend.filter(x => (x.mg || x.z.mg) === mg).reduce((t, x) => t + zNorm(x.z).ht + zNorm(x.z).occ.reduce((u, o) => u + o.ttc - o.tva, 0), 0);
    h += `<div class="tiles s3">${tile('Ventes de l’établissement en novembre', eur0(s.ht + pm), 'Hors taxes')}${tile('Charges de l’établissement à valider', av_.length + scl.length, 'Au cabinet')}${tile('Renvoyées', ren.length, 'À corriger', ren.length ? 'bad' : '')}</div>`;
  }
  const open = openReqs(d);
  const left = sc.cab ? card('Ce que le cabinet attend de vous', open.length ? reqMini(open.slice(0, 4)) : empty('Rien à faire : le cabinet a tout ce qu’il lui faut.'), open.length ? chip(open.length + ' en attente', 'warn') : '')
    : card('Vos charges', `<ul class="kv"><li><span>À valider par le cabinet</span><b>${av_.length}</b></li><li><span>Photos sans chiffres</span><b>${scl.length}</b></li><li><span>Renvoyées</span><b>${ren.length}</b></li></ul><div class="acts">${btn(ic('upload', 16) + 'Ajouter une charge', 'chadd', { d }, 'p s')}${goBtn('Toutes les charges', { v: 'fin', t: 'charges' }, 'q s')}</div>`);
  const etabRows = etabs.map(m => { const s = salesBy(d, '2027-11-01', '2027-11-30', m[0]), pz = pend.filter(x => (x.mg || x.z.mg) === m[0]); return { m, ht: s.ht + pz.reduce((t, x) => t + zNorm(x.z).ht + zNorm(x.z).occ.reduce((u, o) => u + o.ttc - o.tva, 0), 0), pz: pz.length, ch: chg.filter(x => x.mg === m[0] && x.ym === '2027-11').reduce((t, x) => t + x.ht, 0) }; });
  const right = card(etabs.length > 1 ? 'Vos établissements en novembre' : 'Votre établissement en novembre', table([{ h: 'Établissement', k: x => `<b>${esc(x.m[1])}</b>` }, { h: 'Ventes HT', c: 'num', k: x => eur0(x.ht) }, { h: 'Charges HT', c: 'num', k: x => eur0(x.ch) }, { h: 'Caisse', k: x => x.pz ? chip(plural(x.pz, 'Z') + ' au cabinet', 'info s') : chip('À jour', 'ok s') }], etabRows, { cls: 'compact' }));
  h += grid('g2', left, right);
  if (sc.fin) h += grid('g2w', card('Chiffre d’affaires par mois', barChart('dash-' + d, caSeries(d), null) + (pend.length ? `<p class="muted small">${ic('info', 14)} Hors taxes, y compris les ${plural(pend.length, 'Z')} de caisse en cours de comptabilisation.</p>` : '')), card('Prochaines échéances', echList(echeances(d).filter(e => e.st !== 'done').slice(0, 5), false), sc.cab ? goLink('Mes déclarations', { v: 'mc', t: 'decl' }) : ''));
  return h;
}
function tvaEst(d) {
  const p = curPer(d), c = ca3(d, p), pd = pendingVat(d, p), t = (S.tva[d] || {})[p];
  if (t && t.snap) return { v: t.snap.L32 || -(t.snap.L27 || 0), c, pd, snap: 1 };
  return { v: c.L16 - c.L19 - c.L20 - c.L22 + pd.coll - pd.ded, c, pd };
}
function tvaDue(d) { const v = tvaEst(d).v; return v > 0 ? Math.round(v) : 0; }
/* chiffre d'affaires par mois : écritures + Z encore au cabinet (mêmes chiffres que les tuiles) */
function caSeries(d) {
  const v = monthly(d, '70', -1);
  for (const x of S.PC) if (x.d === d && x.kind === 'zt' && x.st === 'todo' && x.dt && x.dt.startsWith('2027')) { const z = zNorm(x.z); v[+x.dt.slice(5, 7) - 1] += z.ht + z.occ.reduce((t, o) => t + o.ttc - o.tva, 0); }
  return v;
}

/* ------------------------------------------------------------------ ventes et caisses (boutiques) */
function socVentesShop(d, r) {
  const D = DOS[d], sc = scope(), etabs = (ETABS[d] || [['', D.court]]).filter(m => !sc.mgs || sc.mgs.includes(m[0]));
  const m = r.m || '2027-11', from = m + '-01', to = m + '-31';
  const acc = {}, by = (a, g, v) => { const o = acc[a] || (acc[a] = {}); o[g] = (o[g] || 0) + v; };
  for (const e of S.E) {
    if (e.d !== d || e.j !== 'VT' || e.dt < from || e.dt > to) continue;
    const g = e.mg || (sc.mgs ? '' : (etabs[0] || [''])[0]); if (sc.mgs && !sc.mgs.includes(g)) continue;
    for (const l of e.l) if (l.a.startsWith('70')) by(l.a, g, (l.c || 0) - (l.d || 0));
  }
  const pend = S.PC.filter(x => x.d === d && x.kind === 'zt' && x.st === 'todo' && x.dt >= from && x.dt <= to);
  for (const x of pend) { const z = zNorm(x.z), g = x.mg || z.mg || (sc.mgs ? '' : (etabs[0] || [''])[0]); if (sc.mgs && !sc.mgs.includes(g)) continue; z.l.forEach(l => by(l.a, g, l.ht)); z.occ.forEach(o => by(o.acc, g, o.ttc - o.tva)); }
  const rows = Object.keys(acc).sort().map(a => ({ a, v: acc[a] }));
  const tot = g => rows.reduce((s, x) => s + (x.v[g] || 0), 0);
  let h = pageHead('Ventes et caisses', 'Les ventes des caisses certifiées et de la boutique en ligne, par nature et par établissement. Les Z arrivent seuls au cabinet chaque soir.', sc.fin ? btn(ic('plus', 16) + 'Facture à un professionnel', 'newinv', {}, 'q') : '');
  h += card('Ventes hors taxes de ' + mlab(m) + ' par nature', table([{ h: 'Nature', k: x => `<b>${esc(accLab(x.a))}</b>${MARGE_ACC.includes(x.a) ? `<small class="blk ex">Régime de la marge : prix de vente moins TVA sur marge</small>` : x.a === '706700' ? `<small class="blk ex">Commission sur les recharges vendues pour l’opérateur</small>` : ''}` }]
    .concat(etabs.map(g => ({ h: esc(g[1]), c: 'num', k: x => x.v[g[0]] ? eur0(x.v[g[0]]) : '—' }))).concat(etabs.length > 1 ? [{ h: 'Total', c: 'num', k: x => `<b>${eur0(Object.values(x.v).reduce((s, v) => s + v, 0))}</b>` }] : []), rows,
    { foot: `<tr class="tot"><td><b>Total</b></td>${etabs.map(g => `<td class="num"><b>${eur0(tot(g[0]))}</b></td>`).join('')}${etabs.length > 1 ? `<td class="num"><b>${eur0(etabs.reduce((s, g) => s + tot(g[0]), 0))}</b></td>` : ''}</tr>` }) +
    (pend.length ? `<p class="muted small">${ic('info', 14)} Dont ${plural(pend.length, 'Z')} de fin de mois transmis et en cours de comptabilisation au cabinet.</p>` : ''));
  const zs = S.E.filter(e => e.d === d && e.j === 'VT' && e.src === 'z' && e.s === 'd' && (!sc.mgs || sc.mgs.includes(e.mg))).map(e => ({ num: e.p, dt: e.dt, mg: e.mg, tot: e.l.filter(l => /^(530|5115|4673)/.test(l.a)).reduce((s, l) => s + (l.d || 0), 0), st: 'ok' }))
    .concat(pend.filter(x => !sc.mgs || sc.mgs.includes(x.mg || x.z.mg)).map(x => ({ num: x.num, dt: x.dt, mg: x.mg || x.z.mg, tot: x.z.tot, st: 'todo', per: x.z.per }))).sort((a, b) => b.dt.localeCompare(a.dt) || (a.mg || '').localeCompare(b.mg || ''));
  h += card('Z de caisse de novembre', table([{ h: 'Z', k: x => `<span class="mono">${esc(x.num)}</span>` }, { h: 'Date', k: x => fd(x.dt) }].concat(etabs.length > 1 ? [{ h: 'Établissement', k: x => esc(etabLab(d, x.mg)) }] : []).concat([
    { h: 'Total TTC', c: 'num', k: x => eur(x.tot) }, { h: 'E-reporting', k: () => chip('Transmis', 'ok s') }, { h: 'Au cabinet', k: x => x.st === 'ok' ? chip('Comptabilisé', 'ok s') : chip('Reçu · en cours', 'info s') }]), zs, { cls: 'compact' }) +
    clair('Chaque soir, la caisse certifiée envoie son Z au cabinet sous forme de données : ventes par taux, occasions au régime de la marge' + (D.feats.mandat ? ', recharges vendues pour l’opérateur' : '') + (D.feats.depot ? ', ventes des déposants' : '') + '. Le e-reporting des ventes aux particuliers part automatiquement par la plateforme agréée.'));
  return h;
}

/* ------------------------------------------------------------------ pages « La société » */
function socAdmin(d, r) {
  const D = DOS[d], sc = scope(), t = r.t || 'id';
  if (t === 'etabs' && D.shop) {
    const etabs = (ETABS[d] || []).filter(m => !sc.mgs || sc.mgs.includes(m[0]));
    const team = g => Object.keys(PER).filter(k => PER[k].d === d && (!PER[k].mgs || PER[k].mgs.includes(g)));
    return pageHead(etabs.length > 1 ? 'Établissements' : 'Établissement', 'Les points de vente de la société, leurs caisses et leur équipe.') + etabs.map(m => card(esc(m[1]), `<ul class="kv"><li><span>Ville</span><span>${esc(m[2] || m[1])}</span></li><li><span>Caisse</span><span>Logiciel de caisse certifié · Z transmis chaque soir</span></li><li><span>TVA</span><span>${m[0] === 'FDF' ? 'Taux des DOM : 8,5 % et 2,1 %' : 'Taux de métropole'}</span></li></ul><div class="who-l">${team(m[0]).map(k => `<span class="who2">${av(k, 'sm')}<span><b>${esc(PER[k].n)}</b><small class="blk muted">${esc(CROLE[PER[k].role || 'prop'].lab)}</small></span></span>`).join('')}</div>`)).join('');
  }
  if (t === 'roles' && (sc.role === 'prop' || sc.role === 'admin')) {
    const ppl = Object.keys(PER).filter(k => PER[k].d === d);
    const yes = b => b ? chip('Oui', 'ok s') : chip('Non', 's');
    return pageHead('Comptes et rôles', 'Qui voit quoi dans l’espace de la société. Le cabinet lié n’est pas un utilisateur de la société : il voit ce que vous partagez.') +
      card('Les personnes de la société', table([{ h: 'Personne', k: k => `<span class="who2">${av(k, 'sm')}<span><b>${esc(PER[k].n)}</b><small class="blk muted">${esc(PER[k].r)}</small></span></span>` },
        { h: 'Rôle', k: k => esc(CROLE[PER[k].role || 'prop'].lab) }, { h: 'Établissements', k: k => PER[k].mgs ? PER[k].mgs.map(g => esc(etabLab(d, g))).join(', ') : 'Tous' },
        { h: 'Charges', k: k => ({ all: 'Toutes', etab: 'De ses établissements', own: 'Ses dépôts' })[CROLE[PER[k].role || 'prop'].chg] }, { h: 'TVA', k: k => yes(CROLE[PER[k].role || 'prop'].tva) },
        { h: 'Mon cabinet', k: k => yes(CROLE[PER[k].role || 'prop'].cab) }, { h: 'Accord sur la TVA', k: k => yes(CROLE[PER[k].role || 'prop'].accord) }], ppl)) +
      (S.L[d].st !== 'liee' ? card('Le cabinet', `<p>Aucun cabinet n’est encore relié à votre espace Piliqi.</p>`) : card('Le cabinet lié', `<div class="who2">${av('paul')}<span><b>Cabinet Exemple</b><small class="blk muted">Relié depuis le ${fd(S.L[d].since || '2027-01-01')} · expert-comptable : Claire D.</small></span></div>` + callout('info', 'Ce que le cabinet ne peut jamais faire', 'Il ne voit ni vos clients, ni vos fournisseurs, ni vos produits ; jamais la vente, l’encaissement, la caisse, les comptes ni les réglages de la société. Il prépare, il valide les charges et les déclarations, il vous pose des questions : c’est tout.')));
  }
  if (t === 'audit' && (sc.role === 'prop' || sc.role === 'admin')) return pageHead('Journal d’audit', 'Toutes les actions sur la société et son dossier comptable, y compris celles du cabinet.') + card('Dernières actions', logList(S.log.filter(x => x.d === d).slice(0, 40)) + clair('Une charge validée n’est jamais supprimée : une correction ajoute une ligne, avec son motif.'));
  const cr = S.cred[d];
  return pageHead('Identité et paramètres fiscaux', 'Les informations de la société, utilisées par Piliqi et par le cabinet.') + grid('g2',
    card('Identité', `<ul class="kv"><li><span>Raison sociale</span><b>${esc(D.nom)}</b></li><li><span>Forme</span><span>${esc(D.forme)}</span></li><li><span>SIREN</span><span class="mono">${D.siren}</span></li><li><span>Activité</span><span>${esc(D.ape)}</span></li><li><span>Siège</span><span>${esc(D.adr)}</span></li><li><span>Exercice</span><span>${esc(D.ex)}</span></li></ul>`),
    card('Paramètres fiscaux', `<ul class="kv"><li><span>Régime</span><span>${esc(D.regime)}</span></li>${D.kind === 'is' ? `<li><span>Déclaration de TVA</span><span>CA3 ${D.tvaPer === 'T' ? 'trimestrielle' : 'mensuelle'} · échéance le ${D.tvaDay} du mois</span></li>` : ''}${cr && sc.tva ? `<li><span>Crédit de TVA de départ</span><span>${eur(cr.st === 'a_verifier' ? cr.decl : cr.cabinet)} · ${({ a_verifier: 'à vérifier par le cabinet', verifie: 'vérifié', corrige: 'corrigé par le cabinet' })[cr.st]}</span></li>` : ''}</ul>${D.feats ? `<div class="chips">${[D.feats.marge && 'Régime de la marge', D.feats.mandat && 'Recharges en mandat', D.feats.depot && 'Dépôt-vente', D.feats.dom && 'Taux des DOM', D.feats.oss && 'Guichet unique OSS', D.feats.aic && 'Achats dans l’Union', D.feats.exp && 'Exportations'].filter(Boolean).map(x => chip(x, 'info s')).join('')}</div>` : ''}` +
      `<p class="muted small">${ic('shield', 14)} Règles fiscales ${RULES_V}, mises à jour automatiquement le ${fd(RULES_DT)}.</p>`));
}

/* ------------------------------------------------------------------ finances de la société */
function pgTreso(d) {
  const b = balances(d), bank = bankBal(d), cash = sold(b, '530000'), cb = sold(b, '511500'), K = kpis(d), est = tvaEst(d), P = SEED.PAIEX[d] || {};
  const E = echeances(d).filter(e => e.st !== 'done' && days(TODAY, e.dt) <= 45);
  const out = E.reduce((s, e) => s + (e.amt || 0), 0);
  return pageHead('Trésorerie', 'Ce que la société a, ce qu’elle doit encaisser et payer, et les grosses sorties à venir.') +
    `<div class="tiles">${tile('Banque', eur0(bank), 'Solde au ' + fd(TODAY))}${tile('Caisses', eur0(cash), 'Espèces à déposer')}${tile('Cartes en cours', eur0(cb), 'Remises de carte bancaire non encore créditées')}${tile('Sorties prévues sous 45 jours', eur0(out), plural(E.filter(e => e.amt).length, 'échéance'), out > bank ? 'warn' : '')}</div>` +
    grid('g2', card('À encaisser et à payer', `<ul class="kv"><li><span>Clients professionnels à encaisser</span><b>${eur(K.cli)}</b></li><li><span>Fournisseurs à payer</span><b>${eur(K.fou)}</b></li><li><span>TVA ${perNom(d)} (estimation)</span><b>${eur(Math.max(0, est.v))}</b></li>${P.brut ? `<li><span>Salaires et cotisations du mois</span><b>${eur(P.net + P.urssaf + P.retraite + P.pas)}</b></li>` : ''}${D_feats(d).depot ? `<li><span>À reverser aux déposants</span><b>${eur(-sold(b, '467500'))}</b></li>` : ''}${D_feats(d).mandat ? `<li><span>Recharges à reverser à l’opérateur</span><b>${eur(-sold(b, '467400'))}</b></li>` : ''}</ul>`),
      card('Les grosses sorties à venir', echList(E, false))) + clair('Les montants viennent de la comptabilité tenue par le cabinet et des échéances calculées par Piliqi : ils se mettent à jour à chaque écriture.');
}
const D_feats = d => DOS[d].feats || {};
function pgImpots(d) {
  const D = DOS[d], E = echeances(d).filter(e => e.k === 'Fiscal'), I = D.kind === 'is' ? isEst(d) : null;
  return pageHead('Impôts et taxes', 'Les impôts de la société, leurs échéances et leur estimation.') +
    grid('g2', card('Impôt sur les sociétés 2027', I ? `<div class="big-amt"><small>Estimation au 30/11</small><b>${eur0(I.is)}</b></div><ul class="kv"><li><span>Bénéfice fiscal estimé</span><b>${eur0(I.base)}</b></li><li><span>Acomptes déjà versés</span><b>${eur0(I.paid)}</b></li><li><span>4e acompte du 15/12</span><b>${I.dispense ? 'Dispense possible' : eur0(I.a4)}</b></li></ul>` + clair('Taux réduit de 15 % jusqu’à 42 500 € de bénéfice pour les PME qui remplissent les conditions, 25 % au-delà. Le cabinet affine l’estimation avant chaque acompte.') : empty('Pas d’impôt sur les sociétés')),
      card('Échéances fiscales', echList(E, false))) + (D.feats && D.feats.multi ? callout('info', 'CFE : un avis par commune', 'La cotisation foncière des entreprises est due dans chaque commune où la société a un établissement. Les avis sont dans votre espace professionnel des impôts.') : '');
}
function pgRemu(d) {
  const P = SEED.PAIEX[d], D = DOS[d];
  if (d === '0427') return pageHead('Rémunérations', 'La paie est faite par le cabinet.') + callout('info', 'Paie faite par le cabinet', 'Bulletins, DSN et variables du mois sont dans « Mon cabinet › Paie ».', goBtn('Ouvrir la paie', { v: 'mc', t: 'paie' }, 'p s'));
  if (!P) return pageHead('Rémunérations', '') + empty('Aucun salarié');
  return pageHead('Rémunérations', esc(D.act.split('·').pop().trim()) + ' · paie confiée à un prestataire, comptabilisée chaque mois par le cabinet.') +
    `<div class="tiles">${tile('Salaires bruts de novembre', eur0(P.brut))}${tile('Cotisations patronales', eur0(P.pat))}${tile('Net versé aux salariés', eur0(P.net))}${tile('Prélèvement à la source', eur0(P.pas), 'Reversé avec la DSN')}</div>` +
    grid('g2', card('Ce que coûte la paie', `<ul class="kv"><li><span>Salaires bruts</span><b>${eur(P.brut)}</b></li><li><span>+ Cotisations patronales</span><b>${eur(P.pat)}</b></li><li class="tot"><span>= Coût total pour la société</span><b>${eur(P.brut + P.pat)}</b></li></ul>`),
      card('Déclarations sociales', echList(echeances(d).filter(e => e.k === 'Social'), false) + `<p class="muted small">${ic('info', 14)} La DSN est déposée par votre prestataire de paie ; le cabinet contrôle et comptabilise le journal de paie.</p>`));
}
function pgAssoc(d) {
  const J = JUR[d], b = balances(d), cc = -sold(b, '455100');
  if (!J) return pageHead('Associés et dividendes', '') + empty('Pas d’associés');
  return pageHead('Associés et dividendes', 'Le capital, les comptes courants et les distributions.') + grid('g2',
    card('Capital et associés', `<ul class="kv"><li><span>Forme</span><span>${J.forme} au capital de ${J.cap}</span></li><li><span>Associés</span><span>${esc(J.ass)}</span></li><li><span>Dirigeant</span><span>${esc(J.dir)}</span></li><li><span>Comptes courants d’associés</span><b>${eur(cc)}</b></li></ul>`),
    card('Dividendes', `<ul class="kv"><li><span>Résultat 2026</span><span>${esc(J.aff)}</span></li><li><span>Résultat 2027</span><span>Distribution possible après l’approbation des comptes (avant le 30/06/2028)</span></li></ul>` + clair('Les dividendes sont soumis au prélèvement forfaitaire unique (impôt et prélèvements sociaux), sauf option pour le barème progressif. Le cabinet compare avec vous rémunération et dividendes une fois le résultat connu.')));
}

/* ------------------------------------------------------------------ déclarations côté client (générique) */
function tvaClient(d, c, due) {
  return `<div class="tvabox"><div class="big-amt"><small>${c.L27 ? 'Crédit de TVA' : 'À payer le ' + fd(due)}</small><b>${eur(c.L32 || c.L27)}</b></div><ul class="kv">
    <li><span>Vos ventes hors taxes (${esc(perLab(c.p || curPer(d)))})</span><b>${eur(c.A1)}</b></li><li><span>TVA collectée</span><b>${eur(c.L16)}</b></li>
    <li><span>− TVA récupérée sur vos achats et charges</span><b>${eur(c.L20)}</b></li>${c.L19 ? `<li><span>− TVA récupérée sur vos investissements</span><b>${eur(c.L19)}</b></li>` : ''}${c.L22 ? `<li><span>− Crédit reporté</span><b>${eur(c.L22)}</b></li>` : ''}
    <li class="tot"><span>${c.L27 ? '= Crédit à reporter' : '= TVA à reverser à l’État'}</span><b>${eur(c.L32 || c.L27)}</b></li></ul></div>`;
}
function mcDecl(d) {
  const D = DOS[d];
  if (D.kind === 'bnc') {
    const B = bnc(d, false);
    return mcHead('Déclarations', 'Ce que le cabinet déclare pour vous, et quand.') + grid('g2', card('Déclaration 2035 des revenus 2027', `<div class="big-amt"><small>Bénéfice estimé au 30/11</small><b>${eur0(B.res)}</b></div><ul class="kv"><li><span>Préparation</span><span>Au fil de l’eau, à partir de votre compte partagé</span></li><li><span>Dépôt par le cabinet</span><span>Au plus tard le 18/05/2028 (télétransmission)</span></li><li><span>Votre déclaration de revenus</span><span>Le bénéfice est reporté sur la 2042 C PRO</span></li></ul>`),
      card('Échéances', echList(echeances(d), false))) + clair('Vous êtes exonéré de TVA pour vos actes de soins : vous n’avez aucune déclaration de TVA à déposer.');
  }
  const p = curPer(d), T = (S.tva[d] || {})[p] || { st: 'todo' }, st = T.st, due = perDue(d), c = T.snap || ca3(d, p);
  const tv = card('TVA ' + perNom(d) + ' · ' + perLab(p), (perOpen(d) ? callout('info', 'Période en cours', 'Le cabinet préparera la déclaration début janvier, à partir de la comptabilité d’octobre à décembre. Estimation à date : ' + eur(Math.abs(tvaEst(d).v)) + '.') : steps(st === 'acc' ? '*' : st, TSTEPS) + (st === 'acc' ? callout('ok', 'Déposée et acceptée par la DGFiP', 'Accusé de réception n° ' + esc(T.acc) + ' · ' + eur(c.L32) + ' prélevés le ' + fd(due) + '.') : `<p>${TVA_CLI[st] || ''}</p>`)) +
    (st === 'sent' ? `<div class="acts">${goBtn(ic('check', 16) + 'Voir et donner mon accord', { v: 'fin', t: 'tva' }, 'p')}</div>` : '') + (T.snap ? tvaClient(d, c, due) : '') + `<div class="acts">${goBtn('Ouvrir ma page TVA', { v: 'fin', t: 'tva' }, 'q s')}</div>`);
  return mcHead('Déclarations', 'Ce que le cabinet déclare pour vous, et quand. Rien ne part sans votre accord pour la TVA.') +
    grid('g2', tv, card('Impôt sur les sociétés 2027', isClient(d))) +
    grid('g2', card('Vos déclarations de TVA 2027', tvaHist(d)), card('Autres échéances', echList(echeances(d).filter(e => !/^TVA /.test(e.ti)), false))) +
    clair('Depuis le 1er janvier 2027, le régime simplifié de TVA (CA12) n’existe plus : ' + (D.tvaPer === 'T' ? 'avec un chiffre d’affaires d’au plus 1 M€, votre CA3 est trimestrielle.' : 'votre TVA est déclarée chaque mois (CA3).'));
}
A.tvaok = ecrit('transition.req', ds => {
  const q = S.req.find(x => x.id === ds.id); if (!q) return;
  const d = q.d, T = S.tva[d][q.ym];
  if (!scope().accord) return toast('L’accord sur la TVA est donné par le propriétaire de la société.', 'warn');
  if (!T || T.st !== 'sent') { toast('Le cabinet a modifié cette déclaration : elle vous sera renvoyée.', 'warn'); return render(); }
  T.st = 'okc'; T.okAt = stamp(); T.okBy = S.per; q.st = 'done'; q.ans = { by: S.per, at: stamp(), tx: 'Accord donné pour ' + eur(T.snap.L32) + '.' };
  notify('cab:' + d, PER[S.per].n + ' a donné son accord sur la TVA ' + perNom(d) + ' (' + eur(T.snap.L32) + ') : à télétransmettre', { v: 'dos', d, t: 'tva' }, 'tva');
  logA(d, 'a donné son accord sur la TVA ' + perNom(d) + ' (' + eur(T.snap.L32) + ')'); tick(1); toast('Accord transmis : le cabinet télétransmet votre déclaration', 'ok'); render();
});

/* ------------------------------------------------------------------ demandes : charges renvoyées, livre de police, preuve de sortie */
function sampleFor(q) {
  if (q.id === 'q6') return { fn: 'connaissement-et-declaration-export-MF-RUN-11.pdf', tx: 'Voici le connaissement maritime et la déclaration d’export visée par la douane pour l’envoi MF-RUN-11.' };
  return sampleForBase(q);
}
function reqBody(q) {
  const p = q.pc && S.PC.find(x => x.id === q.pc);
  if (p && p.st === 'renv') return `${callout('bad', 'Renvoyée par ' + esc(p.renv.par || pname(p.renv.by)) + ' le ' + fd(p.renv.dt), '« ' + esc(p.renv.motif) + ' »')}<div class="acts">${btn(ic('upload', 16) + 'Déposer la facture corrigée', 'chfix', { id: p.id }, 'p')}${goBtn('Voir mes charges', { v: 'fin', t: 'charges' }, 'q')}</div>`;
  if (q.id === 'q7') { const x = ((S.lpx || {})['0633'] || []).find(y => y.n === '2027-147'); if (x && !(x.v && x.v.pid)) return lpRowMini(x) + `<div class="acts">${btn(ic('pen', 16) + 'Compléter la pièce d’identité', 'lpid', { d: '0633', n: x.n }, 'p')}${goBtn('Ouvrir le livre de police', { v: 'fin', t: 'stock', x: 'lp' }, 'q')}</div>`; }
  return reqBodyBase(q);
}
function lpRowMini(x) { return `<ul class="kv"><li><span>Rachat n° ${esc(x.n)} du ${fd(x.dt)} à ${esc(x.h)}</span><b>${eur(x.prix)}</b></li><li><span>Objet</span><span>${esc(x.obj)}${x.imei ? ' · IMEI ' + esc(x.imei) : ''}</span></li><li><span>Vendeur</span><span>${esc(x.v.nom + ' ' + x.v.pre)}</span></li>${x.v.rep ? `<li><span>Représentant présent</span><span>${esc(texteRepresentant(x.v.rep))}</span></li>` : ''}<li><span>${x.v.pro ? 'Facture du vendeur' : 'Pièce d’identité'}</span><span>${x.v.pro ? esc('n° ' + ((x.fac || {}).numF || '') + ' · ' + (x.v.nom || '')) : x.v.pid ? esc(x.v.pid.nat + ' n° ' + x.v.pid.num) : chip('Manquante', 'bad s')}</span></li></ul>`; }

/* ------------------------------------------------------------------ parcours guidé : les boutiques */
TOUR.push(
  { ti: 'Une boutique, ses charges et son comptable', steps: [
    { tx: 'S. Haddad (propriétaire) écrit les chiffres du ticket de parking de Vincennes, déposé en photo sans ses chiffres.', p: 'shaddad', r: { v: 'fin', t: 'charges' }, ok: () => { const p = S.PC.find(x => x.id === 'pc35'); return !!(p && (p.l || []).length); } },
    { tx: 'Paul R. valide les charges de Mobile Express : l’hôtel du salon passe en TVA non récupérable.', p: 'paul', r: { v: 'dos', d: '0641', t: 'charges' }, ok: () => { const p = S.PC.find(x => x.id === 'pc32'); return !!(p && p.st === 'ok'); } },
    { tx: 'S. Haddad retrouve la charge validée et sa TVA de novembre recalculée.', p: 'shaddad', r: { v: 'fin', t: 'tva' }, seen: 'shaddad:fin::tva' } ] },
  { ti: 'Le crédit de TVA de départ', steps: [
    { tx: 'J. Masson (Troc Multimédia) voit que son crédit de départ de 600 € attend la vérification du cabinet.', p: 'jmasson', r: { v: 'fin', t: 'tva' }, seen: 'jmasson:fin::tva' },
    { tx: 'Paul R. le compare à la CA3 du 3e trimestre et le corrige à 613,89 €, avec son motif.', p: 'paul', r: { v: 'dos', d: '0655', t: 'tva' }, ok: () => ['verifie', 'corrige'].includes((S.cred['0655'] || {}).st) },
    { tx: 'J. Masson ouvre « Le dossier vu par le cabinet » : le même écran TVA que Paul R., en lecture.', p: 'jmasson', r: { v: 'mir', t: 'tva' }, seen: 'jmasson:mir::tva' } ] },
  { ti: 'TVA sur marge et livre de police', steps: [
    { tx: 'N. Lebrun complète la pièce d’identité manquante du rachat n° 2027-147.', p: 'nlebrun', r: { v: 'mc', t: 'todo' }, ok: () => { const x = ((S.lpx || {})['0633'] || []).find(y => y.n === '2027-147'); return !!(x && x.v && x.v.pid); } },
    { tx: 'Inès B. comptabilise les deux Z de fin novembre de Lebrun Mobile.', p: 'ines', r: { v: 'dos', d: '0633', t: 'pieces' }, ok: () => S.PC.filter(p => p.d === '0633' && p.kind === 'zt').every(p => p.st === 'ok') },
    { tx: 'Inès B. vérifie que la TVA sur marge du registre et des caisses concorde.', p: 'ines', r: { v: 'dos', d: '0633', t: 'stock', x: 'marge' }, seen: 'ines:dos:0633:stock' } ] },
  { ti: 'Une épicerie à Lyon et en Martinique', steps: [
    { tx: 'Inès B. comptabilise les Z de Lyon (5,5 %, 10 %, 20 %) et de Fort-de-France (8,5 % et 2,1 %).', p: 'ines', r: { v: 'dos', d: '0702', t: 'pieces' }, ok: () => S.PC.filter(p => p.d === '0702' && p.kind === 'zt').every(p => p.st === 'ok') },
    { tx: 'Paul R. prépare la TVA de novembre de Maison Ferrand et l’envoie pour accord.', p: 'paul', r: { v: 'dos', d: '0702', t: 'tva' }, ok: () => ['sent', 'okc', 'edi', 'acc'].includes(((S.tva['0702'] || {})['2027-11'] || {}).st) },
    { tx: 'C. Ferrand donne son accord depuis sa page TVA ; M. Joseph, responsable des Halles, ne la voit pas.', p: 'cferrand', r: { v: 'fin', t: 'tva' }, ok: () => ['okc', 'edi', 'acc'].includes(((S.tva['0702'] || {})['2027-11'] || {}).st) } ] },
);
function renderTour() {
  const el = $('#tour'); if (!el) return;
  el.classList.toggle('open', !!S.tourOpen);
  if (!S.tourOpen) { el.innerHTML = ''; return; }
  const { done, total } = tourProgress();
  el.innerHTML = `<div class="dh"><div><b>Parcours guidé</b><div class="dsub">${done} étape${done > 1 ? 's' : ''} sur ${total}</div></div><button class="ib" data-a="tourclose" aria-label="Fermer le parcours">${ic('x')}</button></div>
  ${meter(done / total * 100)}
  ${S.tourIntro ? `<div class="intro"><p><b>Bienvenue dans la maquette unique de Piliqi.</b> Nous sommes le vendredi 3 décembre 2027 : les règles 2027 s’appliquent et se mettent à jour toutes seules.</p>
  <p>Le <b>Cabinet Exemple</b> suit sept clients : une menuiserie, un hôtel, un médecin, et quatre commerces — deux boutiques de téléphonie (neuf, occasion à la TVA sur marge, pièces, accessoires, réparations), un établissement d’occasion avec dépôt-vente, une épicerie fine à Lyon et en Martinique. Le bouton <b>« Nouveau client »</b> en crée d’autres, de tout type : société, commerce, profession libérale, SCI, location meublée, association.</p>
  <p>Le sélecteur <b>« Qui regarde »</b>, en haut, fait passer d’une personne à l’autre : le comptable, le propriétaire, un administrateur, un responsable d’établissement, un vendeur. Chacun voit son périmètre ; chaque action apparaît aussitôt de l’autre côté. « Réinitialiser » remet tout à zéro.</p>
  ${btn('Commencer', 'introok', {}, 'p s')}</div>` : ''}
  ${TOUR.map((sc, k) => {
    const n = sc.steps.filter((_, i) => stepDone(sc, i)).length;
    return `<div class="sc${n === sc.steps.length ? ' fin' : ''}"><div class="sct"><span class="scn">${k + 1}</span><b>${sc.ti}</b><span class="scc">${n}/${sc.steps.length}</span></div><ol>${sc.steps.map((st, i) => {
      const ok = stepDone(sc, i), cur = !ok && sc.steps.slice(0, i).every((_, j) => stepDone(sc, j));
      return `<li class="${ok ? 'ok' : cur ? 'cur' : ''}"><span class="stc">${ok ? ic('check', 14) : ''}</span><div><span>${st.tx}</span><div class="sta">${av(st.p, 'xs')} ${btn(ok ? 'Revoir' : 'Y aller', 'tourgo', { s: k, i }, 'q s')}</div></div></li>`;
    }).join('')}</ol></div>`;
  }).join('')}
  <p class="dnote">Chaque étape se coche toute seule quand l’action est faite. Vous pouvez aussi explorer librement : tous les écrans fonctionnent.</p>`;
}
A.reset = affichage(() => {
  openModal('Réinitialiser la démo', '<p>Toutes les actions faites dans la démo seront effacées et les sept dossiers reviendront à leur état du vendredi 3 décembre 2027 à 9 h 12.</p>',
    btn('Annuler', 'mclose', {}, 'q') + btn('Réinitialiser', 'resetok', {}, 'p'));
});

/* ------------------------------------------------------------------ recherche */
function paletteItems() {
  const it = [];
  Object.keys(PER).forEach(k => it.push({ l: 'Qui regarde : ' + PER[k].n, s: PER[k].r, run: () => A.as({ p: k }) }));
  if (PER[S.per].sp === 'cab') {
    DLIST.filter(dosVisible).forEach(d => dosTabs(d).forEach(t => it.push({ l: DOS[d].court + ' › ' + t.l, s: 'Dossier ' + d + ' · ' + DOS[d].nom, run: () => go({ v: 'dos', d, t: t.k }) })));
    NLIST().filter(dosVisible).forEach(d => [['onb', 'Mise en place'], ['fiche', 'Fiche du dossier'], ['mission', 'Lettre de mission']].forEach(([t, l]) => it.push({ l: DOS[d].court + ' › ' + l, s: 'Dossier ' + d + ' · ' + DOS[d].nom, run: () => go({ v: 'dos', d, t }) })));
    if (can('invite', 1)) it.push({ l: 'Nouveau client', s: 'Créer un dossier de tout type', run: () => A.newcli() });
    [['home', 'Tableau de bord'], ['queue', 'À traiter'], ['ech', 'Échéancier'], ['msgs', 'Messagerie'], ['team', 'Collaborateurs et droits'], ['params', 'Veille et mises à jour'], ['audit', 'Journal d’audit']].forEach(([v, l]) => it.push({ l, s: 'Cabinet', run: () => go({ v }) }));
  } else {
    const d = PER[S.per].d, D = DOS[d], sc = scope();
    it.push({ l: 'Tableau de bord', s: D.nom, run: () => go({ v: 'acc' }) });
    [['charges', 'Charges', D.kind === 'is'], ['tva', 'TVA', sc.tva && D.kind === 'is'], ['stock', 'Stock et occasions', sc.stock && (SEED.REG[d] || []).length], ['treso', 'Trésorerie', sc.fin], ['impots', 'Impôts et taxes', sc.fin], ['remu', 'Rémunérations', sc.fin], ['assoc', 'Associés et dividendes', sc.fin]]
      .forEach(([t, l, ok]) => { if (ok) it.push({ l, s: 'Finances · ' + D.nom, run: () => go({ v: 'fin', t }) }); });
    if (sc.cab) [['over', 'Vue d’ensemble'], ['todo', 'À faire'], ['msg', 'Messages'], ['docs', 'Documents'], ['banque', 'Banque'], ['compta', 'Comptabilité'], ['decl', 'Déclarations'], ['mission', 'Mission et honoraires'], ['liaison', 'Liaison et partage']].forEach(([t, l]) => it.push({ l: 'Mon cabinet › ' + l, s: D.nom, run: () => go({ v: 'mc', t }) }));
    if (sc.cab) it.push({ l: 'Le dossier vu par le cabinet', s: 'Mon cabinet · lecture seule', run: () => go({ v: 'mir' }) });
  }
  it.push({ l: 'Ouvrir le parcours guidé', s: 'Démo', run: () => { S.tourOpen = true; render(); } });
  it.push({ l: 'Réinitialiser la démo', s: 'Démo', run: () => A.reset() });
  return it;
}
