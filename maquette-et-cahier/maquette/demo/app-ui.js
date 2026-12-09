'use strict';
/* ===================================================================
   Interface : composants, coquille, navigation, parcours guidé
   =================================================================== */
const ICONS = {
  home: '<path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 10v9.5h13V10"/>',
  folder: '<path d="M3 6.5A1.5 1.5 0 0 1 4.5 5h4l2 2h9A1.5 1.5 0 0 1 21 8.5v9a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 17.5z"/>',
  inbox: '<path d="M3 13h5l1.5 2.5h5L16 13h5"/><path d="M5 5h14l2 8v5.5a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5V13z"/>',
  bank: '<path d="M3 9.5 12 4l9 5.5"/><path d="M5 10v7M9.5 10v7M14.5 10v7M19 10v7"/><path d="M3 20h18"/>',
  book: '<path d="M5 4.5h11a3 3 0 0 1 3 3V20H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11"/>',
  scale: '<path d="M12 4v16M6 20h12M6 7h12"/><path d="m6 7-3 6a3 3 0 0 0 6 0zM18 7l-3 6a3 3 0 0 0 6 0z"/>',
  receipt: '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
  check: '<path d="m5 12.5 4.5 4.5L19 7"/>',
  shield: '<path d="M12 3 4.5 6v5.5c0 4.5 3.2 8.2 7.5 9.5 4.3-1.3 7.5-5 7.5-9.5V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
  users: '<circle cx="9" cy="8.5" r="3.2"/><path d="M3.5 19.5c.8-3.2 3-5 5.5-5s4.7 1.8 5.5 5"/><circle cx="17" cy="9.5" r="2.5"/><path d="M15.8 14.6c2.4.2 4 1.8 4.7 4.9"/>',
  cal: '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
  chat: '<path d="M4 5.5h16v10.5H9l-5 4z"/>',
  gear: '<circle cx="12" cy="12" r="3"/><path d="M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M5.5 18.5l1.7-1.7M16.8 7.2l1.7-1.7"/>',
  bell: '<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>',
  search: '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
  file: '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/>',
  upload: '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v4h16v-4"/>',
  pen: '<path d="M4 20h4L19.5 8.5a2.1 2.1 0 0 0-3-3L5 17z"/><path d="M14 7l3 3"/>',
  link: '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1.2 1.2"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1.2-1.2"/>',
  chart: '<path d="M4 20V4M4 20h16"/><path d="M8 16v-5M12 16V8M16 16v-3"/>',
  menu: '<path d="M4 7h16M4 12h16M4 17h16"/>',
  x: '<path d="m6 6 12 12M18 6 6 18"/>',
  arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  eye: '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
  lock: '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
  brief: '<rect x="3.5" y="7" width="17" height="12.5" rx="2"/><path d="M9 7V5h6v2M3.5 12.5h17"/>',
  pay: '<rect x="3.5" y="6" width="17" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6.5 9v6M17.5 9v6"/>',
  gavel: '<path d="m14 5 5 5M11.5 7.5l5 5M12.5 6.5l-6 6 5 5 6-6"/><path d="M8.5 15.5 3 21"/>',
  moon: '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
  play: '<circle cx="12" cy="12" r="9"/><path d="m10 8.5 5.5 3.5-5.5 3.5z"/>',
  refresh: '<path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 4.5V11h-6.5"/>',
  clip: '<path d="m20 11.5-8 8a5 5 0 0 1-7-7l8.5-8.5a3.3 3.3 0 0 1 4.7 4.7L9.8 17a1.7 1.7 0 0 1-2.4-2.4l7.4-7.4"/>',
  send: '<path d="M4 12 20 4l-6 16-3-7z"/>',
  warn: '<path d="M12 4 2.5 20h19z"/><path d="M12 10v4.5M12 17.5v.5"/>',
  info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  chev: '<path d="m9 6 6 6-6 6"/>',
  down: '<path d="m6 9 6 6 6-6"/>',
  mobile: '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
  bolt: '<path d="M13 3 5 13.5h6L10 21l8-10.5h-6z"/>',
  mail: '<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
  spark: '<path d="M12 3.5 13.8 9l5.7 1.8-5.7 1.9L12 18.5l-1.8-5.8-5.7-1.9L10.2 9z"/>',
  cart: '<path d="M3.5 4.5h2l2.2 10.5h10.6l2-7.5H7"/><circle cx="9.5" cy="19" r="1.4"/><circle cx="17" cy="19" r="1.4"/>',
  tag: '<path d="M3.5 12.5V4.5h8l9 9-8 8z"/><circle cx="8" cy="9" r="1.4"/>',
};
const ic = (n, s = 18) => `<svg class="i" width="${s}" height="${s}" viewBox="0 0 24 24" aria-hidden="true">${ICONS[n] || ''}</svg>`;
const chip = (t, k = '') => `<span class="chip ${k}">${t}</span>`;
const dataAttrs = o => Object.entries(o).map(([k, v]) => `data-${k}="${esc(typeof v === 'object' ? JSON.stringify(v) : v)}"`).join(' ');
const btn = (lab, a, data = {}, cls = '', dis = false, title = '') => `<button type="button" class="b ${cls}" data-a="${a}" ${dataAttrs(data)}${dis ? ' disabled' : ''}${title ? ` title="${esc(title)}"` : ''}>${lab}</button>`;
const goBtn = (lab, r, cls = '') => `<button type="button" class="b ${cls}" data-a="go" data-r="${esc(JSON.stringify(r))}">${lab}</button>`;
const goLink = (lab, r, cls = '') => `<button type="button" class="lnk ${cls}" data-a="go" data-r="${esc(JSON.stringify(r))}">${lab}</button>`;
const tile = (lab, val, sub = '', k = '') => `<div class="tile ${k}"><div class="tl">${lab}</div><div class="tv">${val}</div>${sub ? `<div class="ts">${sub}</div>` : ''}</div>`;
const card = (ti, body, extra = '', cls = '') => `<section class="card ${cls}">${ti ? `<div class="ch"><h3>${ti}</h3>${extra ? `<div class="cx">${extra}</div>` : ''}</div>` : ''}${body}</section>`;
const empty = (t, i = 'check') => `<div class="empty">${ic(i, 20)}<span>${t}</span></div>`;
const clair = t => `<div class="clair"><span class="clair-k">En clair</span><span>${t}</span></div>`;
const av = (per, sz = '') => { const p = personne(per); return `<span class="av av-${p ? p.sp : 'x'} ${sz}" title="${esc(p ? p.n + ' · ' + p.r : per)}">${p ? p.ini : '?'}</span>`; };
const pname = per => (personne(per) ? personne(per).n : per);
const meter = (v, k = '') => `<span class="meter ${k}" role="meter" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${Math.round(v)}"><i style="width:${Math.max(0, Math.min(100, v))}%"></i></span>`;
const stIcon = st => st === 'ok' ? `<span class="sti ok">${ic('check', 14)}</span>` : st === 'bad' ? `<span class="sti bad">${ic('warn', 14)}</span>` : `<span class="sti warn">${ic('info', 14)}</span>`;
function table(cols, rows, opt = {}) {
  if (!rows.length) return empty(opt.empty || 'Rien à afficher');
  return `<div class="tw ${opt.cls || ''}"><table class="t"><thead><tr>${cols.map(c => `<th class="${c.c || ''}">${c.h}</th>`).join('')}</tr></thead><tbody>${rows.map((r, i) => `<tr class="${opt.rc ? opt.rc(r, i) : ''}">${cols.map(c => `<td class="${c.c || ''}" ${c.lab !== false ? `data-l="${esc(c.h.replace(/<[^>]+>/g, ''))}"` : ''}>${c.k(r, i)}</td>`).join('')}</tr>`).join('')}</tbody>${opt.foot ? `<tfoot>${opt.foot}</tfoot>` : ''}</table></div>`;
}
function noRight(what) { return `<div class="lockbox">${ic('lock', 22)}<div><b>Accès réservé</b><p>${what || 'Votre rôle ne donne pas accès à cet écran.'} Les droits se règlent dans « Équipe et droits ».</p></div></div>`; }
/* graphique en colonnes (une série) : CA mensuel ; N-1 dans l’info-bulle et le tableau */
function barChart(id, vals, prev, opt = {}) {
  const max0 = Math.max(1, ...vals.map(v => v || 0), ...(prev || []).map(v => v || 0));
  const step = [1e5, 2e5, 5e5, 1e6, 2e6, 5e6, 1e7, 2e7, 5e7].find(s => max0 / s <= 4) || 1e8;
  const max = Math.ceil(max0 / step) * step, ticks = [];
  for (let v = 0; v <= max; v += step) ticks.push(v);
  const last = vals.reduce((k, v, i) => (v ? i : k), -1);
  const cols = vals.map((v, i) => {
    const h = v ? Math.max(1.5, v / max * 100) : 0;
    const tip = `${MOIS[i]} 2027 : ${v ? eur0(v) : 'pas encore de données'}${prev ? ' · ' + MOIS[i] + ' 2026 : ' + eur0(prev[i]) : ''}`;
    return `<div class="bc${v ? '' : ' nil'}" tabindex="0" data-tip="${esc(tip)}"><div class="bt">${i === last ? `<span class="bl">${keur(v)}</span>` : ''}<i style="height:${h}%"></i></div><span class="bx"><span class="lg">${MC[i]}</span><span class="sh" aria-hidden="true">${MC[i][0].toUpperCase()}</span></span></div>`;
  }).join('');
  const grid = ticks.map(t => `<div class="gl" style="bottom:${t / max * 100}%"><span>${t ? keur(t) : '0'}</span></div>`).join('');
  const tbl = `<details class="tbl"><summary>Voir le tableau</summary>${table([{ h: 'Mois', k: r => MOIS[r.i] }, { h: '2027', c: 'num', k: r => r.v ? eur(r.v) : '—' }].concat(prev ? [{ h: '2026', c: 'num', k: r => eur(r.p) }] : []), vals.map((v, i) => ({ i, v, p: prev ? prev[i] : 0 })))}</details>`;
  return `<div class="chart" id="${id}"><div class="plot">${grid}<div class="bars">${cols}</div></div><div class="tip" hidden></div></div>${tbl}`;
}

/* ------------------------------------------------------------------ navigation */
let lastRK = '';
function home(per) { const p = personne(per); if (p.sp === 'soc') return { v: 'mc', t: 'over' }; if (per === 'sarah') return { v: 'dos', d: '0427', t: 'paie' }; if (per === 'marc') return { v: 'jur' }; return { v: 'home' }; }
function route() { return S.route[S.per] || home(S.per); }
function go(r) { S.route[S.per] = Object.assign({}, r); closePop(); closeNav(); save(); render(); }
function markSeen(r) { const k = [S.per, r.v, r.d || '', r.t || ''].join(':'); S.seen[k] = 1; if (k === 'jmorel:mc::docs' && S.PC.some(p => p.d === '0427' && p.demo && p.st === 'ok')) S.seen['tour1:docs-ok'] = 1; }

/**
 * Le texte de la page d'une erreur du code d'un écran, lu au catalogue des messages (page.ecran_indisponible ;
 * ecrans.md). La copie COPIE_DE_L_ECRAN_INDISPONIBLE ne sert que quand le catalogue ne se lit pas : Messages absent,
 * catalogue manquant ou clé inconnue (Messages.texte lève alors ErreurTechnique).
 */
const COPIE_DE_L_ECRAN_INDISPONIBLE = 'Écran indisponible';
function texteDeLEcranIndisponible() {
  try {
    return Messages.texte('page.ecran_indisponible', {});
  } catch (erreurDuCatalogue) {
    console.error(erreurDuCatalogue);
    return COPIE_DE_L_ECRAN_INDISPONIBLE;
  }
}
/**
 * Le repli du rendu, pour une erreur du code d'un écran (jamais un refus, qui a sa page ou son alerte) : l'erreur
 * s'inscrit à la console, et l'écran dit « Écran indisponible » (texteDeLEcranIndisponible), sans jamais le texte de
 * l'erreur (ecrans.md : aucune erreur technique à l'écran).
 */
function repliDuRendu(err) {
  console.error(err);
  return `<div class="lockbox" data-page="indisponible" role="alert">${ic('warn', 22)}<div><b>${esc(texteDeLEcranIndisponible())}</b></div></div>`;
}
function render() {
  const p = qui();
  document.body.dataset.sp = p.sp;
  const r = route(), rk = JSON.stringify([S.per, r]), same = rk === lastRK, y = window.scrollY;
  lastRK = rk; markSeen(r);
  let body;
  try { body = p.sp === 'cab' ? viewCab(r) : viewSoc(r); }
  catch (err) { body = repliDuRendu(err); }
  $('#app').innerHTML = band() + topbar() + `<div class="shell"><nav class="side" id="side" aria-label="Menu principal">${sidebar(r)}</nav><div class="scrim" data-a="navclose"></div><main class="main" id="main">${body}</main></div>`;
  renderTour();
  document.body.classList.toggle('tour-open', !!S.tourOpen);
  if (same) window.scrollTo(0, y); else window.scrollTo(0, 0);
  save();
}
function band() {
  const { done, total } = tourProgress();
  return `<div class="band"><span class="bdot"></span><b>Démonstration interactive</b><span class="bt">${fdl(TODAY)}, ${clock()} · données fictives · règles 2027</span><span class="sp"></span>
  <button class="bb" data-a="tour">${ic('play', 16)}<span>Parcours guidé</span><span class="pill">${done}/${total}</span></button>
  <button class="bb" data-a="reset">${ic('refresh', 16)}<span class="hide-s">Réinitialiser</span></button></div>`;
}
function topbar() {
  const p = qui(), n = unread().length;
  return `<header class="top">
  <button class="ib ham" data-a="nav" aria-label="Ouvrir le menu">${ic('menu')}</button>
  <div class="brand"><span class="logo" aria-hidden="true">p</span><span class="bn">Piliqi</span><span class="bctx">${p.sp === 'cab' ? 'Espace cabinet · Cabinet Exemple' : esc(DOS[p.d].nom)}</span></div>
  <button class="srch" data-a="palette">${ic('search', 16)}<span>Rechercher, aller à…</span><kbd>Ctrl K</kbd></button>
  <span class="sp"></span>
  <button class="ib" data-a="theme" aria-label="Changer de thème" title="Thème clair ou sombre">${ic('moon')}</button>
  <button class="ib bell" data-a="notifs" aria-label="Notifications">${ic('bell')}${n ? `<span class="badge">${n}</span>` : ''}</button>
  <button class="who" data-a="who" aria-label="Voir comme une autre personne"><span class="who-k">Voir comme</span>${av(S.per)}<span class="who-t"><b>${p.n}</b><small>${p.r}</small></span>${ic('down', 14)}</button>
  </header>`;
}
function navItem(lab, icn, r, cur, badge = 0, extra = '') {
  const on = cur.v === r.v && (r.d == null || cur.d === r.d) && (r.t == null || cur.t === r.t || (r.v === 'dos' && r.t === 'syn' && cur.d === r.d && cur.v === 'dos' && !['paie', 'juridique'].includes(cur.t) && false));
  return `<button class="ni${on ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify(r))}">${ic(icn)}<span class="nl">${lab}</span>${extra}</button>`;
}
function sidebar(r) {
  const p = qui();
  if (p.sp === 'cab') {
    let h = '';
    if (S.per === 'sarah') {
      h += navItem('Paie · Atelier Morel', 'pay', { v: 'dos', d: '0427', t: 'paie' }, r, tasks().filter(t => t.r.t === 'paie').length);
      h += navItem('Échéancier social', 'cal', { v: 'ech' }, r);
      h += navItem('Messagerie', 'chat', { v: 'msgs' }, r);
      h += `<div class="ng">Information</div>` + navItem('Équipe et droits', 'users', { v: 'team' }, r) + navItem('Règles 2027', 'gear', { v: 'params' }, r);
      return h + sideFoot();
    }
    if (S.per === 'marc') {
      h += navItem('Juridique', 'gavel', { v: 'jur' }, r, tasks().length);
      h += navItem('Échéancier', 'cal', { v: 'ech' }, r);
      h += navItem('Messagerie', 'chat', { v: 'msgs' }, r);
      h += `<div class="ng">Dossiers</div>` + DLIST.filter(d => DOS[d].kind === 'is').map(d => navItem(DOS[d].court, 'folder', { v: 'dos', d, t: 'juridique' }, r)).join('');
      h += `<div class="ng">Information</div>` + navItem('Équipe et droits', 'users', { v: 'team' }, r) + navItem('Règles 2027', 'gear', { v: 'params' }, r);
      return h + sideFoot();
    }
    const T = tasks();
    h += navItem('Tableau de bord', 'home', { v: 'home' }, r);
    h += navItem('À traiter', 'inbox', { v: 'queue' }, r, T.length);
    h += navItem('Échéancier', 'cal', { v: 'ech' }, r);
    h += navItem('Messagerie', 'chat', { v: 'msgs' }, r);
    h += `<div class="ng">Dossiers clients</div>`;
    for (const d of DLIST) {
      const n = T.filter(t => t.d === d).length, L = S.L[d];
      const dot = L.st === 'liee' ? '<span class="ld on" title="Espace relié"></span>' : L.st === 'inv' ? '<span class="ld inv" title="Invitation envoyée"></span>' : '<span class="ld" title="Non relié"></span>';
      const on = r.v === 'dos' && r.d === d;
      h += `<button class="ni${on ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d, t: (r.v === 'dos' && r.d === d) ? r.t : 'syn' }))}">${ic('folder')}<span class="nl"><span class="nd">${d}</span> ${DOS[d].court}</span>${dot}${n ? `<span class="nb">${n}</span>` : ''}</button>`;
    }
    h += `<div class="ng">Cabinet</div>` + navItem('Équipe et droits', 'users', { v: 'team' }, r) + navItem('Règles 2027', 'gear', { v: 'params' }, r);
    return h + sideFoot();
  }
  const d = p.d, L = S.L[d], linked = L.st === 'liee';
  const todo = S.req.filter(q => q.d === d && q.st === 'open').length;
  const unreadMsg = S.msg.filter(m => m.d === d && personne(m.by).sp === 'cab' && !(S.rd['msg:' + S.per] || []).includes(m.id)).length;
  const bk = DOS[d].kind === 'bnc';
  let h = navItem('Accueil', 'home', { v: 'acc' }, r) + navItem(bk ? 'Recettes' : 'Ventes', 'tag', { v: 'ventes' }, r) + navItem(bk ? 'Dépenses' : 'Achats et dépenses', 'cart', { v: 'achats' }, r) + navItem('Banque', 'bank', { v: 'banque' }, r);
  h += `<div class="ng mc-h">${ic('brief', 16)} Mon cabinet${linked ? '' : L.st === 'inv' ? ' <span class="chip info s">1 invitation</span>' : ''}</div>`;
  h += navItem('Vue d’ensemble', 'eye', { v: 'mc', t: 'over' }, r);
  if (linked) {
    h += navItem('À faire', 'check', { v: 'mc', t: 'todo' }, r, todo);
    h += navItem('Messages', 'chat', { v: 'mc', t: 'msg' }, r, unreadMsg);
    h += navItem('Documents', 'file', { v: 'mc', t: 'docs' }, r);
    h += navItem(DOS[d].kind === 'bnc' ? 'Recettes et dépenses' : 'Comptabilité', 'book', { v: 'mc', t: 'compta' }, r);
    h += navItem('Déclarations', 'receipt', { v: 'mc', t: 'decl' }, r);
    if (d === '0427') h += navItem('Paie', 'pay', { v: 'mc', t: 'paie' }, r);
    if (DOS[d].kind === 'is') h += navItem('Juridique', 'gavel', { v: 'mc', t: 'jur' }, r);
    h += navItem('Mission et honoraires', 'brief', { v: 'mc', t: 'mission' }, r);
  }
  h += navItem('Liaison et partage', 'link', { v: 'mc', t: 'liaison' }, r);
  return h + sideFoot();
}
function sideFoot() {
  const p = qui();
  return `<div class="sfoot">${p.sp === 'cab' ? 'Vous êtes dans l’espace du cabinet. Utilisez « Voir comme » pour passer côté client.' : (DOS[p.d] && DOS[p.d].kind === 'bnc' ? 'Ceci est l’espace Piliqi du ' + esc(p.n) + ', profession libérale. Une fois relié, le menu « Mon cabinet » montre tout le travail de l’expert-comptable sur le dossier.' : 'Ceci est l’espace Piliqi de la société. Le menu « Mon cabinet » montre tout le travail du cabinet sur le dossier.')}</div>`;
}

/* ------------------------------------------------------------------ calques : menus, fenêtres, messages */
function closePop() { const p = $('#pop'); if (p) { p.innerHTML = ''; p.className = ''; delete p.dataset.de; } document.querySelectorAll('.fi-bulle[aria-expanded="true"]').forEach(b => b.setAttribute('aria-expanded', 'false')); }
function openPop(html, anchor, cls = '') {
  const p = $('#pop'); p.className = 'pop ' + cls; p.innerHTML = html;
  const r = anchor.getBoundingClientRect(), W = window.innerWidth;
  const w = Math.min(360, W - 24);
  p.style.width = w + 'px';
  p.style.top = (r.bottom + 6) + 'px';
  p.style.left = Math.max(12, Math.min(W - w - 12, r.right - w)) + 'px';
}
/* la bulle d'information : un « i » à côté du libellé ; le texte s'affiche quand on appuie, se ferme au second appui, à Échap, au clic ailleurs ou au défilement */
const bulleInfo = (texte, lab, cls = '') => texte ? `<button type="button" class="fi-bulle${cls ? ' ' + cls : ''}" data-a="bulle" data-t="${esc(texte)}" aria-expanded="false" aria-label="${esc('En savoir plus : ' + lab)}">${hi('info', 16)}</button>` : '';
function openModal(title, body, foot = '', cls = '') {
  $('#modal').innerHTML = `<div class="ov" data-a="mclose-bg"><div class="mod ${cls}" role="dialog" aria-modal="true" aria-label="${esc(title)}"><div class="mh"><h2>${title}</h2><button class="ib" data-a="mclose" aria-label="Fermer">${ic('x')}</button></div><div class="mb">${body}</div>${foot ? `<div class="mf">${foot}</div>` : ''}</div></div>`;
}
function closeModal() { $('#modal').innerHTML = ''; }
/* ------------------------------------------------------------------ les fenêtres au clavier
   Une seule règle pour toute fenêtre de #modal, quel que soit l'écran qui l'écrit (openModal, fiModal, fenetreSimple,
   fenetreDeMotDePasse, la fenêtre des droits…) : à son ouverture, le focus va au premier champ, sinon au premier bouton ;
   Tab et Maj+Tab tournent dans la fenêtre sans en sortir ; Échap la ferme par son bouton « Annuler » ou « Fermer », sauf
   pendant l'envoi d'un geste (la demande en cours se termine d'abord) ; à sa fermeture, le focus revient au bouton qui l'a
   ouverte, ou, quand celui-ci n'existe plus (la page s'est affichée de nouveau), au titre de la page. Le résumé d'un
   « details » (son premier enfant « summary », comme la bulle « i ») est un arrêt : il s'ouvre et se ferme par Entrée. */
const FOCALISABLES_D_UNE_FENETRE = 'a[href], button:not([disabled]), input:not([type="hidden"]):not([disabled]), select:not([disabled]), textarea:not([disabled]), details > summary:first-of-type, [tabindex]:not([tabindex="-1"])';
const CHAMPS_D_UNE_FENETRE = 'input:not([type="hidden"]):not([type="checkbox"]):not([type="radio"]):not([type="file"]):not([disabled]), select:not([disabled]), textarea:not([disabled])';
let dernierFocusHorsDeLaFenetre = null;
let fenetreActive = false;
let ouvreurDeLaFenetre = null;
const fenetreEstOuverte = () => $('#modal').childElementCount > 0;
const estVisible = e => e.getClientRects().length > 0 && !e.closest('[hidden]');
/** Les éléments où Tab s'arrête dans la fenêtre, dans l'ordre : un groupe de boutons radio n'en compte qu'un (le coché, sinon le premier). */
function arretsDeLaFenetre() {
  return [...$('#modal').querySelectorAll(FOCALISABLES_D_UNE_FENETRE)].filter(e => {
    if (!estVisible(e)) return false;
    if (e.type !== 'radio') return true;
    const groupe = [...$('#modal').querySelectorAll('input[type="radio"]')].filter(r => r.name === e.name && r.form === e.form && !r.disabled);
    const coche = groupe.find(r => r.checked);
    return coche ? coche === e : groupe[0] === e;
  });
}
function focaliserLaFenetre() {
  const fenetre = $('#modal [role="dialog"], #modal [role="alertdialog"]') || $('#modal');
  const depart = fenetre.querySelector('[autofocus]') || [...fenetre.querySelectorAll(CHAMPS_D_UNE_FENETRE)].find(estVisible) || arretsDeLaFenetre().find(e => e.tagName === 'BUTTON');
  if (depart) depart.focus({ preventScroll: true });
}
function rendreLeFocusALaPage() {
  const ouvreur = ouvreurDeLaFenetre;
  ouvreurDeLaFenetre = null;
  if (ouvreur && ouvreur.isConnected && estVisible(ouvreur)) { ouvreur.focus({ preventScroll: true }); return; }
  const titre = document.querySelector('main h1');
  if (titre) { titre.setAttribute('tabindex', '-1'); titre.focus({ preventScroll: true }); }
}
/** Échap : la fenêtre se ferme comme par son bouton de fermeture, sauf pendant l'envoi d'un geste. */
function fermerLaFenetreAuClavier() {
  if (gestesEnCours > 0) return;
  const bouton = $('#modal [data-a="m1fermerfenetre"], #modal [data-a="mclose"]');
  if (bouton) bouton.click(); else closeModal();
}
function tournerDansLaFenetre(e) {
  const arrets = arretsDeLaFenetre();
  e.preventDefault();
  if (arrets.length === 0) return;
  const actif = document.activeElement, rang = arrets.indexOf(actif);
  if (rang === -1) arrets[e.shiftKey ? arrets.length - 1 : 0].focus();
  else arrets[(rang + (e.shiftKey ? arrets.length - 1 : 1)) % arrets.length].focus();
}
new MutationObserver(() => {
  const ouverte = fenetreEstOuverte();
  if (ouverte && !fenetreActive) { fenetreActive = true; ouvreurDeLaFenetre = dernierFocusHorsDeLaFenetre; }
  if (ouverte) { if (!$('#modal').contains(document.activeElement)) focaliserLaFenetre(); } else if (fenetreActive) { fenetreActive = false; rendreLeFocusALaPage(); }
}).observe($('#modal'), { childList: true });
/* Le numéro de session de l'écran (D8 du second contrôle ; défaut 2 du contrôle de la correction 3), la seule garde des
   messages : il avance à chaque nouvelle session de l'onglet, et #toasts se vide alors, si bien que les messages du
   compte d'avant ne restent jamais.
   - Une nouvelle session : une connexion a réussi (connexion.demonstration, par « Qui regarde », « Voir comme », une
     étape du parcours guidé ou « Réinitialiser », même vers le compte déjà connecté), ou la session lue n'est plus la
     même (autre compte, autre espace ou autre établissement, par espace.ouvrir ; déconnexion ; session qui ne tient
     plus).
   - Un affichage différé (un minuteur) lit le numéro quand il se prépare (numeroDeSessionDeLEcran) et ne s'affiche que
     si c'est encore le même (memeSessionDeLEcran).
   render(), toast() et fiNotify() le relisent d'abord (messagesDuCompteQuiRegarde) ; il ne change que l'affichage. */
let numeroDeSession = 0;
let sessionVueParLEcran;
const sessionLueParLEcran = () => { const s = Session.courante(); return s.compte === null ? null : JSON.stringify([s.compte, s.espace, s.etablissement]); };
/** Une nouvelle session de l'onglet : le numéro avance, les messages d'avant s'effacent. */
function nouvelleSessionDeLEcran() {
  numeroDeSession += 1;
  sessionVueParLEcran = sessionLueParLEcran();
  $('#toasts').replaceChildren();
}
/** Le numéro de session de l'écran, après avoir relu la session de l'onglet. */
function numeroDeSessionDeLEcran() {
  if (sessionLueParLEcran() !== sessionVueParLEcran) nouvelleSessionDeLEcran();
  return numeroDeSession;
}
const memeSessionDeLEcran = numero => numeroDeSessionDeLEcran() === numero;
function messagesDuCompteQuiRegarde() {
  numeroDeSessionDeLEcran();
}
function toast(t, k = '') {
  messagesDuCompteQuiRegarde();
  const el = document.createElement('div'); el.className = 'toast ' + k; el.innerHTML = t;
  $('#toasts').appendChild(el);
  setTimeout(() => el.classList.add('out'), 3600); setTimeout(() => el.remove(), 4100);
}
function closeNav() { const s = $('#side'); if (s) s.classList.remove('open'); document.body.classList.remove('nav-open'); }

/* ------------------------------------------------------------------ parcours guidé */
const TOUR = [
  { ti: 'Une facture déposée par la société', steps: [
    { tx: 'J. Morel ajoute une charge avec sa pièce, dans « Charges » (« Ajouter une charge »).', p: 'jmorel', r: { v: 'fin', t: 'charges' }, ok: () => S.PC.some(p => p.d === '0427' && p.demo) },
    { tx: 'Inès B. la retrouve dans « Pièces », vérifie l’écriture proposée et la valide.', p: 'ines', r: { v: 'dos', d: '0427', t: 'pieces' }, ok: () => S.PC.some(p => p.d === '0427' && p.demo && p.st === 'ok') },
    { tx: 'De retour chez J. Morel : le document est « Comptabilisé », avec son écriture.', p: 'jmorel', r: { v: 'mc', t: 'docs' }, seen: 'tour1:docs-ok' } ] },
  { ti: 'Une dépense inconnue sur le compte bancaire', steps: [
    { tx: 'Inès B. demande un justificatif pour « CB Marketplace Pro, 642,50 € ».', p: 'ines', r: { v: 'dos', d: '0427', t: 'banque' }, ok: () => S.req.some(q => q.d === '0427' && q.ty === 'bank') },
    { tx: 'J. Morel répond depuis « À faire » et joint la facture.', p: 'jmorel', r: { v: 'mc', t: 'todo' }, ok: () => S.req.some(q => q.d === '0427' && q.ty === 'bank' && q.st !== 'open') },
    { tx: 'Inès B. comptabilise la facture et rapproche l’opération.', p: 'ines', r: { v: 'dos', d: '0427', t: 'banque' }, ok: () => { const b = S.B.find(x => x.lib.includes('MARKETPLACE')); return !!(b && b.st === 'ok'); } } ] },
  { ti: 'La TVA de novembre, de bout en bout', steps: [
    { tx: 'Inès B. prépare la CA3 et l’envoie au client pour accord.', p: 'ines', r: { v: 'dos', d: '0427', t: 'tva' }, ok: () => ['sent', 'okc', 'edi', 'acc'].includes(tvaSt('0427')) },
    { tx: 'J. Morel lit l’explication « En clair » et donne son accord.', p: 'jmorel', r: { v: 'mc', t: 'todo' }, ok: () => ['okc', 'edi', 'acc'].includes(tvaSt('0427')) },
    { tx: 'Paul R. télétransmet : la DGFiP renvoie un accusé de réception.', p: 'paul', r: { v: 'dos', d: '0427', t: 'tva' }, ok: () => tvaSt('0427') === 'acc' } ] },
  { ti: 'L’hôtel partage enfin sa banque', steps: [
    { tx: 'Inès B. propose au gérant de partager son compte bancaire.', p: 'ines', r: { v: 'dos', d: '0512', t: 'banque' }, ok: () => S.req.some(q => q.d === '0512' && q.ty === 'share') || !!S.L['0512'].sh.banque },
    { tx: 'S. Renaud active le partage dans « Liaison et partage ».', p: 'srenaud', r: { v: 'mc', t: 'liaison' }, ok: () => !!S.L['0512'].sh.banque },
    { tx: 'Inès B. valide les rapprochements proposés automatiquement.', p: 'ines', r: { v: 'dos', d: '0512', t: 'banque' }, ok: () => S.B.filter(b => b.d === '0512' && b.st === 'ok').length >= 10 } ] },
  { ti: 'Un nouveau client se relie : le Dr A. K.', steps: [
    { tx: 'Paul R. envoie l’invitation depuis la synthèse du dossier.', p: 'paul', r: { v: 'dos', d: '0388', t: 'syn' }, ok: () => S.L['0388'].st !== 'autonome' },
    { tx: 'Le Dr A. K. accepte et choisit ce qu’il partage.', p: 'drak', r: { v: 'mc', t: 'over' }, ok: () => S.L['0388'].st === 'liee' },
    { tx: 'Paul R. voit la déclaration 2035 se remplir toute seule.', p: 'paul', r: { v: 'dos', d: '0388', t: 'bnc' }, seen: 'paul:dos:0388:bnc' } ] },
  { ti: 'La paie : DSN et variables du mois', steps: [
    { tx: 'Sarah V. dépose la DSN de novembre.', p: 'sarah', r: { v: 'dos', d: '0427', t: 'paie' }, ok: () => S.paie['0427'].nov.dsn === 'dep' },
    { tx: 'J. Morel envoie les variables de décembre (primes, absences).', p: 'jmorel', r: { v: 'mc', t: 'paie' }, ok: () => !!S.paie['0427'].dec.vars },
    { tx: 'Sarah V. calcule, contrôle et publie les bulletins.', p: 'sarah', r: { v: 'dos', d: '0427', t: 'paie' }, ok: () => S.paie['0427'].dec.st === 'pub' } ] },
  { ti: 'Des contrôles qui se mettent à jour seuls', steps: [
    { tx: 'Inès B. rejette la facture en double de la Scierie Durand.', p: 'ines', r: { v: 'dos', d: '0427', t: 'pieces' }, ok: () => S.PC.some(p => p.dup && p.st === 'rej') },
    { tx: 'Inès B. comptabilise la facture Martel : l’anomalie « fournisseur débiteur » disparaît.', p: 'ines', r: { v: 'dos', d: '0427', t: 'ctrl' }, ok: () => { const p = S.PC.find(x => x.num === 'QM-5631'); return !!(p && p.st === 'ok'); } },
    { tx: 'Claire D. estime l’impôt 2027 et publie le conseil dans l’espace du client.', p: 'claire', r: { v: 'dos', d: '0427', t: 'conseil' }, ok: () => !!(S.adv['0427'] && S.adv['0427'].pub) } ] },
];
function stepDone(sc, i) {
  const st = sc.steps[i];
  if (st.ok) return st.ok();
  const prev = i === 0 || sc.steps.slice(0, i).every((_, j) => stepDone(sc, j));
  return prev && !!S.seen[st.seen];
}
function tourProgress() { let done = 0, total = 0; TOUR.forEach(sc => sc.steps.forEach((_, i) => { total++; if (stepDone(sc, i)) done++; })); return { done, total }; }
function renderTour() {
  const el = $('#tour'); if (!el) return;
  el.classList.toggle('open', !!S.tourOpen);
  if (!S.tourOpen) { el.innerHTML = ''; return; }
  const { done, total } = tourProgress();
  el.innerHTML = `<div class="dh"><div><b>Parcours guidé</b><div class="dsub">${done} étape${done > 1 ? 's' : ''} sur ${total}</div></div><button class="ib" data-a="tourclose" aria-label="Fermer le parcours">${ic('x')}</button></div>
  ${meter(done / total * 100)}
  ${S.tourIntro ? `<div class="intro"><p><b>Bienvenue dans la démonstration.</b> Le logiciel est en production depuis le 1er janvier 2027 : nous sommes le vendredi 3 décembre 2027.</p>
  <p>Le <b>Cabinet Exemple</b> suit trois clients très différents : une menuiserie qui partage tout (<b>SAS Atelier Morel</b>), un hôtel-restaurant qui ne partage pas encore sa banque (<b>SARL Hôtel des Tilleuls</b>) et un médecin qui n’a pas encore relié son espace (<b>Dr A. K.</b>).</p>
  <p>Le bouton <b>« Voir comme »</b>, en haut à droite, vous fait passer d’une personne à l’autre : chaque action faite d’un côté apparaît aussitôt de l’autre. Tout est enregistré dans ce navigateur ; « Réinitialiser » remet la démo à zéro.</p>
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

/* ------------------------------------------------------------------ palette de commandes */
function paletteItems() {
  const it = [];
  it.push({ l: 'Qui regarde : choisir un compte', s: 'Voir PILIQI comme une autre personne', run: () => { const b = document.querySelector('[data-a="who"]'); if (b) b.click(); } });
  if (qui().sp === 'cab') {
    DLIST.forEach(d => dosTabs(d).forEach(t => it.push({ l: DOS[d].court + ' › ' + t.l, s: 'Dossier ' + d + ' · ' + DOS[d].nom, run: () => go({ v: 'dos', d, t: t.k }) })));
    [['home', 'Tableau de bord'], ['queue', 'À traiter'], ['ech', 'Échéancier'], ['msgs', 'Messagerie'], ['team', 'Équipe et droits'], ['params', 'Règles 2027']].forEach(([v, l]) => it.push({ l, s: 'Cabinet', run: () => go({ v }) }));
  } else {
    const d = qui().d, bnc = DOS[d].kind === 'bnc';
    [['acc', 'Accueil'], ['ventes', bnc ? 'Recettes' : 'Ventes'], ['achats', bnc ? 'Dépenses' : 'Achats et dépenses'], ['banque', 'Banque']].forEach(([v, l]) => it.push({ l, s: DOS[d].nom, run: () => go({ v }) }));
    [['over', 'Vue d’ensemble'], ['todo', 'À faire'], ['msg', 'Messages'], ['docs', 'Documents'], ['compta', 'Comptabilité'], ['decl', 'Déclarations'], ['paie', 'Paie'], ['jur', 'Juridique'], ['mission', 'Mission et honoraires'], ['liaison', 'Liaison et partage']].forEach(([t, l]) => it.push({ l: 'Mon cabinet › ' + l, s: DOS[d].nom, run: () => go({ v: 'mc', t }) }));
  }
  it.push({ l: 'Ouvrir le parcours guidé', s: 'Démo', run: () => { S.tourOpen = true; render(); } });
  it.push({ l: 'Réinitialiser la démo', s: 'Démo', run: () => A.reset() });
  return it;
}
let PAL = [], PALI = 0;
/** L'unique pliage des recherches de la maquette : celui de la fonction SQL sans_casse_ni_accents de PILIQI (base/recherche.js). */
const pnorm = Recherche.sansCasseNiAccents;
function renderPal(q) {
  const toks = pnorm(q || '').split(/\s+/).filter(Boolean);
  PAL = paletteItems().filter(x => { const h = pnorm(x.l + ' ' + x.s); return toks.every(t => h.includes(t)); }).slice(0, 12); PALI = 0;
  $('#palres').innerHTML = PAL.length ? PAL.map((x, i) => `<button class="pr${i === 0 ? ' on' : ''}" data-a="palrun" data-i="${i}"><b>${esc(x.l)}</b><small>${esc(x.s)}</small></button>`).join('') : empty('Aucun résultat', 'search');
}

/* ------------------------------------------------------------------ marques des gestionnaires (plan, 1.9)
   Chaque fonction des registres A (clic), F (envoi), I (saisie) et CH (changement) se marque, au moment où elle est
   enregistrée :
   - affichage(corps) : ne change que l'affichage de données déjà présentes dans la page, n'appelle jamais le serveur ;
   - ecrit('nom.du.geste', corps) : change des données retenues, par un geste du catalogue GESTES (base/gestes.js).
     Tant qu'un écran n'est pas rebranché sur la base, le geste est « transition.<clé> » : le corps garde son écriture
     dans S, et le module qui remplace cette clé de S le remplace par le vrai geste et sa préparation des données ;
   - reprendreLaMarque(source, corps) : un gestionnaire qui en enveloppe un autre garde sa marque ;
   - aiguillage(corps) : un écouteur d'événement qui ne fait que choisir, d'après l'élément visé, le gestionnaire marqué
     d'un registre et le lui passer (en l'appelant, ou en cliquant le bouton qui le porte), et ne change par lui-même
     que l'affichage.
   Un écouteur d'événement de la page se branche par ecouter(cible, evenement, gestionnaire, options), jamais par
   addEventListener : le gestionnaire est marqué (affichage, ecrit, reprendreLaMarque ou aiguillage), sinon la page ne
   démarre pas ; C9 le vérifie aussi dans les sources. La cible est un élément, ou 'fenetre' pour la fenêtre de la
   page, qu'un écran ne nomme jamais comme une valeur (C7).
   La marque d'une fonction se lit par marqueDe(corps) : { mode, geste }. Une fonction marquée autrement une seconde
   fois, une marque sur autre chose qu'une fonction et un geste absent du catalogue sont des ErreurTechnique : la page
   ne démarre pas sur un registre mal marqué. outils/verifier.py (C9) vérifie que chaque fonction des registres l'est. */
const MARQUES = new WeakMap();
function marquer(corps, marque) {
  if (typeof corps !== 'function') {
    throw new ErreurTechnique('marque : un gestionnaire est une fonction', { motif: 'marque' });
  }
  const deja = MARQUES.get(corps);
  if (deja !== undefined && (deja.mode !== marque.mode || deja.geste !== marque.geste)) {
    throw new ErreurTechnique(`marque : ce gestionnaire est déjà marqué ${deja.mode} ${deja.geste}`, { motif: 'marque' });
  }
  MARQUES.set(corps, Object.freeze(marque));
  return corps;
}
function affichage(corps) {
  return marquer(corps, { mode: 'affichage', geste: null });
}
function ecrit(geste, corps) {
  if (GESTES.definition(geste) === null) {
    throw new ErreurTechnique(`marque : le geste ${String(geste)} n'est pas au catalogue`, { motif: 'marque' });
  }
  return marquer(corps, { mode: 'ecrit', geste });
}
function marqueDe(corps) {
  return typeof corps === 'function' && MARQUES.has(corps) ? MARQUES.get(corps) : null;
}
function reprendreLaMarque(source, corps) {
  const marque = marqueDe(source);
  if (marque === null) {
    throw new ErreurTechnique('marque : le gestionnaire enveloppé n\'est pas marqué', { motif: 'marque' });
  }
  return marquer(corps, { mode: marque.mode, geste: marque.geste });
}
function aiguillage(corps) {
  return marquer(corps, { mode: 'aiguillage', geste: null });
}
function ecouter(cible, evenement, gestionnaire, options) {
  if (marqueDe(gestionnaire) === null) {
    throw new ErreurTechnique(`ecouter : le gestionnaire de « ${String(evenement)} » n'est pas marqué`, { motif: 'marque' });
  }
  if (cible === 'fenetre') {
    addEventListener(evenement, gestionnaire, options);
    return;
  }
  cible.addEventListener(evenement, gestionnaire, options);
}

/* ------------------------------------------------------------------ actions génériques */
const A = {}, F = {}, I = {}, CH = {};
A.bulle = affichage((ds, el) => {
  const p = $('#pop'), cle = ds.t;
  if (p.dataset.de === cle && el.getAttribute('aria-expanded') === 'true') return closePop();
  closePop(); openPop(`<p role="note">${esc(ds.t)}</p>`, el, 'pop-bulle'); p.dataset.de = cle; el.setAttribute('aria-expanded', 'true');
  const r = el.getBoundingClientRect(), W = window.innerWidth, w = Math.min(300, W - 24);
  p.style.width = w + 'px'; p.style.left = Math.max(12, Math.min(W - w - 12, r.left + r.width / 2 - w / 2)) + 'px';
  if (r.bottom + 6 + p.offsetHeight > window.innerHeight - 8) p.style.top = Math.max(8, r.top - 6 - p.offsetHeight) + 'px';
  /* elle se ferme quand la page défile vraiment (le « i » bouge), pas sur le défilement qui l'amène à l'écran */
  const haut = r.top, surDefil = affichage(() => { if (p.dataset.de !== cle || !el.isConnected || Math.abs(el.getBoundingClientRect().top - haut) > 4) { removeEventListener('scroll', surDefil, true); if (p.dataset.de === cle) closePop(); } });
  ecouter('fenetre', 'scroll', surDefil, true);
});
A.go = affichage(ds => go(JSON.parse(ds.r)));
/* « Voir comme » : connecte un compte de la base (geste connexion.demonstration) ; le compte se désigne par son uuid ou,
   pour le parcours guidé et la palette, par la personne d'aujourd'hui (Pont.compteDe). */
A.as = ecrit('connexion.demonstration', ds => {
  const compte = ds.compte || Pont.compteDe(ds.p);
  if (compte === null || compte === undefined) throw new ErreurTechnique('Voir comme : personne inconnue', { motif: 'pont' });
  return { donnees: { compte }, apres: () => { closePop(); closeModal(); if (ds.r) S.route[qui().cle] = JSON.parse(ds.r); }, confirmer: () => { const p = qui(); return esc(Messages.texte('demonstration.qui_regarde.maintenant', { nom: p.n }) + ' · ' + p.r); } };
});
A.notifs = affichage((ds, el) => {
  const L = myNotifs().slice(0, 14), rd = S.rd[S.per] || [];
  openPop(`<div class="pop-h">Notifications ${L.length ? btn('Tout marquer comme lu', 'ntall', {}, 'q s') : ''}</div>${L.length ? L.map(n => `<button class="nt${rd.includes(n.id) ? '' : ' new'}" data-a="ntgo" data-id="${n.id}"><span class="ntd"></span><span><span class="ntx">${esc(n.tx)}</span><small>${ftime(n.at)}</small></span></button>`).join('') : empty('Aucune notification', 'bell')}`, el, 'wide');
});
A.ntall = ecrit('transition.rd', () => { S.rd[S.per] = myNotifs().map(n => n.id); closePop(); render(); });
A.ntgo = ecrit('transition.rd', ds => { const n = S.nt.find(x => x.id === ds.id); (S.rd[S.per] = S.rd[S.per] || []).push(ds.id); if (n && n.r) go(n.r); else { closePop(); render(); } });
A.nav = affichage(() => { const s = $('#side'); s.classList.toggle('open'); document.body.classList.toggle('nav-open', s.classList.contains('open')); });
A.navclose = affichage(() => closeNav());
A.mclose = affichage(() => closeModal());
A['mclose-bg'] = affichage((ds, el, e) => { if (e.target === el) closeModal(); });
A.theme = affichage(() => {
  const cur = document.documentElement.dataset.theme || 'auto';
  const nx = cur === 'auto' ? 'dark' : cur === 'dark' ? 'light' : 'auto';
  if (nx === 'auto') delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme = nx;
  try { localStorage.setItem(TKEY, nx); } catch (e) { /* ignoré */ }
  toast('Thème : ' + ({ auto: 'automatique', dark: 'sombre', light: 'clair' })[nx]);
});
A.tour = affichage(() => { S.tourOpen = !S.tourOpen; render(); });
A.tourclose = affichage(() => { S.tourOpen = false; render(); });
A.introok = affichage(() => { S.tourIntro = false; render(); });
A.tourgo = ecrit('connexion.demonstration', ds => {
  const st = TOUR[+ds.s].steps[+ds.i];
  return { donnees: { compte: Pont.compteDe(st.p) }, apres: () => { S.route[qui().cle] = Object.assign({}, st.r); if (window.innerWidth < 1100) S.tourOpen = false; }, confirmer: () => `Vous êtes maintenant <b>${esc(qui().n)}</b>. ${esc(st.tx)}` };
});
A.reset = affichage(() => {
  openModal('Réinitialiser la démo', '<p>Toutes les actions faites dans la démo seront effacées et les trois dossiers reviendront à leur état du vendredi 3 décembre 2027 à 9 h 12.</p>',
    btn('Annuler', 'mclose', {}, 'q') + btn('Réinitialiser', 'resetok', {}, 'p'));
});
/* « Réinitialiser » vide la base, remet les données fictives, puis reconnecte le compte d'arrivée (connexion.demonstration). */
A.resetok = ecrit('connexion.demonstration', async () => {
  closeModal();
  await Demonstration.reinitialiser();
  S = initState();
  return { donnees: { compte: Pont.compteDe('cferrand') }, confirmer: () => esc(Messages.texte('demonstration.reinitialisee', {})) };
});
A.palette = affichage(() => {
  openModal('Rechercher, aller à…', `<input class="in big" id="palq" data-i="pal" placeholder="Un dossier, un écran, une personne…" autocomplete="off" autofocus><div id="palres" class="palres"></div>`, '', 'pal');
  renderPal('');
});
I.pal = affichage(el => renderPal(el.value));
A.palrun = affichage(ds => { const x = PAL[+ds.i]; closeModal(); if (x) x.run(); });

/* ------------------------------------------------------------------ le distributeur (plan, 1.9)
   Un gestionnaire marqué d'un geste du catalogue ne parle pas au serveur lui-même : il PRÉPARE la demande et rend
   { donnees, jeton?, apres?(reponse), confirmer?(reponse) }, ou rien quand il n'y a rien à envoyer (un champ manquant qu'il
   a déjà dit). Le distributeur appelle le serveur, montre le refus en alerte claire, en français, à l'endroit du geste
   (fiRefuse), annonce la confirmation du catalogue, exécute apres puis affiche de nouveau l'écran. Les gestionnaires
   d'affichage et ceux qui écrivent encore dans S (transition.<clé>) s'exécutent tels quels, sans le serveur. */
const estUnGesteReel = marque => marque !== null && marque.mode === 'ecrit' && !marque.geste.startsWith('transition.');
let gestesEnCours = 0;
function occuper(delta) {
  gestesEnCours += delta;
  if (gestesEnCours > 0) document.body.dataset.occupe = '1'; else delete document.body.dataset.occupe;
}
async function distribuer(marque, preparation) {
  const p = await preparation;
  if (p === null || p === undefined) return null;
  const reponse = await serveur(marque.geste, p.donnees, p.jeton === undefined ? {} : { jeton: p.jeton });
  if (reponse.ok && marque.geste === 'connexion.demonstration') nouvelleSessionDeLEcran();
  if (!reponse.ok) {
    const texte = Messages.texte(reponse.refus.cle_message, reponse.refus.parametres);
    if (p.alerte) montrerLAlerte(p.alerte, texte); else fiRefuse(texte);
    return reponse;
  }
  if (p.apres) await p.apres(reponse);
  const c = reponse.confirmation;
  if (p.confirmer) toast(p.confirmer(reponse), 'ok');
  else if (c) toast(esc(Messages.texte(c.cle_message, c.parametres)), 'ok');
  lastRK = '';
  render();
  return reponse;
}
function lancer(fn, ...args) {
  const marque = marqueDe(fn);
  /* Une erreur du code (un gestionnaire qui lève, une carte périmée, un bouton forgé) ne s'affiche jamais telle quelle :
     l'écran dit la phrase générique du catalogue (refus.base.structure), le détail va à la console seulement. */
  const echec = err => { console.error('PILIQI (démonstration) : erreur d’un geste', err); toast(esc(Messages.texte('refus.base.structure', {})), 'warn'); };
  if (!estUnGesteReel(marque)) {
    try { fn(...args); } catch (err) { echec(err); }
    return;
  }
  occuper(1);
  let preparation;
  try { preparation = Promise.resolve(fn(...args)); } catch (err) { preparation = Promise.reject(err); }
  distribuer(marque, preparation).catch(echec).finally(() => occuper(-1));
}

/* ------------------------------------------------------------------ événements */
ecouter(document, 'click', aiguillage(e => {
  const t = e.target.closest('[data-a]');
  if (!t) { if (!e.target.closest('#pop')) closePop(); return; }
  if (t.tagName === 'A') e.preventDefault();
  const fn = A[t.dataset.a];
  if (!fn) return;
  if (!t.closest('#pop') && !['who', 'notifs', 'bulle'].includes(t.dataset.a)) closePop();
  lancer(fn, t.dataset, t, e);
}));
ecouter(document, 'submit', aiguillage(e => {
  const f = e.target.closest('form[data-f]'); if (!f) return;
  e.preventDefault();
  const fn = F[f.dataset.f];
  if (fn) lancer(fn, new FormData(f), f);
}));
ecouter(document, 'input', aiguillage(e => { const t = e.target.closest('[data-i]'); if (t && I[t.dataset.i]) lancer(I[t.dataset.i], t, e); }));
ecouter(document, 'change', aiguillage(e => { const t = e.target.closest('[data-c]'); if (t && CH[t.dataset.c]) lancer(CH[t.dataset.c], t, e); }));
ecouter(document, 'keydown', aiguillage(e => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); A.palette(); }
  if (e.key === 'Escape') { closePop(); closeNav(); if (fenetreEstOuverte()) { e.preventDefault(); fermerLaFenetreAuClavier(); } }
  if (e.key === 'Tab' && fenetreEstOuverte()) tournerDansLaFenetre(e);
  if (e.target.id === 'palq' && (e.key === 'ArrowDown' || e.key === 'ArrowUp') && PAL.length) {
    e.preventDefault(); PALI = (PALI + (e.key === 'ArrowDown' ? 1 : PAL.length - 1)) % PAL.length;
    document.querySelectorAll('#palres .pr').forEach((b, i) => b.classList.toggle('on', i === PALI));
    const on = document.querySelector('#palres .pr.on'); if (on) on.scrollIntoView({ block: 'nearest' });
  }
  if (e.key === 'Enter' && e.target.id === 'palq' && PAL[PALI]) { e.preventDefault(); const x = PAL[PALI]; closeModal(); x.run(); }
}));
/* info-bulles du graphique */
ecouter(document, 'pointerover', affichage(e => showTip(e.target.closest('.bc'))));
ecouter(document, 'focusin', affichage(e => showTip(e.target.closest('.bc'))));
ecouter(document, 'focusin', affichage(e => { if (!e.target.closest('#modal')) dernierFocusHorsDeLaFenetre = e.target; }));
ecouter(document, 'pointerout', affichage(e => { if (e.target.closest('.bc')) hideTip(e.target.closest('.chart')); }));
function showTip(bc) {
  if (!bc) return;
  const ch = bc.closest('.chart'), tip = ch.querySelector('.tip');
  tip.textContent = bc.dataset.tip; tip.hidden = false;
  const r = bc.getBoundingClientRect(), cr = ch.getBoundingClientRect();
  const x = Math.max(4, Math.min(cr.width - tip.offsetWidth - 4, r.left - cr.left + r.width / 2 - tip.offsetWidth / 2));
  tip.style.left = x + 'px'; tip.style.top = '0px';
}
function hideTip(ch) { if (ch) ch.querySelector('.tip').hidden = true; }
