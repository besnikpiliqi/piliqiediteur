'use strict';
/* ------------------------------------------------------------------ les listes de l’établissement, sur le modèle de « Clients »
   Produits, services, devis, factures, avoirs, paiements, fournisseurs, factures d'achat et avoirs fournisseur :
   des compteurs qui filtrent, la recherche, le tri d'un clic sur l'en-tête, les colonnes au choix, une vraie
   pagination et le total de la sélection. Les colonnes, les statuts, les filtres et les droits restent ceux de PILIQI. */
const lxRech = {}, lxCols = {};
let lxDerniere = null; // la liste dessinée : la recherche redessine son seul tableau, le champ garde le curseur

const lxRoute = o => { const r = Object.assign({}, route(), o); Object.keys(o).forEach(k => { if (o[k] === '' || o[k] == null) delete r[k]; }); return r; };
const lxVal = (r, k) => (r[k] == null ? '' : String(r[k]));
const lxPh = (t = '—') => `<span class="cx-ph">${t}</span>`;
const lxJours = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5);
const PERIODES = [['', 'Toutes les dates'], ['jour', 'Aujourd’hui'], ['7j', '7 derniers jours'], ['mois', 'Ce mois-ci'], ['moisp', 'Le mois dernier'], ['annee', 'Cette année']];
function dansLaPeriode(iso, v) {
  if (!v) return true;
  if (!iso) return false;
  if (v === 'jour') return iso === TODAY;
  if (v === '7j') return iso >= addDays(TODAY, -6) && iso <= TODAY;
  if (v === 'mois') return iso.slice(0, 7) === TODAY.slice(0, 7);
  if (v === 'moisp') return iso.slice(0, 7) === addDays(TODAY.slice(0, 8) + '01', -1).slice(0, 7);
  if (v === 'annee') return iso.slice(0, 4) === TODAY.slice(0, 4);
  return true;
}
const lxPeriode = { k: 'per', lab: 'Période', opts: PERIODES };
/* le numéro d'un document, son type ou sa date en dessous */
const lxDoc = (num, vide, sous) => `<div class="lx-doc"><span class="lx-num">${num ? esc(num) : lxPh(vide)}</span>${sous ? `<div class="cx-sub">${sous}</div>` : ''}</div>`;

/* ------------------------------------------------------------------ le moteur */
function lxFiltrer(o, r, sauf) {
  let L = o.rows;
  (o.filtres || []).forEach(f => { const v = lxVal(r, f.k); if (f.k !== sauf && v) L = L.filter(x => f.test(x, v)); });
  const q = pnorm((lxRech[o.id] || '').trim());
  if (q) L = L.filter(x => pnorm(o.texte(x) || '').includes(q));
  return L;
}
const lxCmp = (a, b) => (a == null || a === '' ? (b == null || b === '' ? 0 : 1) : b == null || b === '' ? -1 : typeof a === 'number' && typeof b === 'number' ? a - b : String(a).localeCompare(String(b), 'fr', { numeric: true, sensitivity: 'base' }));
function lxTrier(o, r, L) {
  const k = r.tri || o.tri, c = k && o.cols.find(x => x.k === k && x.sort);
  if (!c) return L;
  const sens = (r.tri ? r.sens : o.sens) === 'desc' ? -1 : 1;
  return L.slice().sort((a, b) => { const va = c.sort(a), vb = c.sort(b); if (va == null || va === '' || vb == null || vb === '') return lxCmp(va, vb); return lxCmp(va, vb) * sens; });
}
const lxVue = (o, c) => !c.opt || ((lxCols[o.id] || {})[c.k] != null ? lxCols[o.id][c.k] : !c.off);
const lxFiltre = (o, r) => !!(lxRech[o.id] || '').trim() || (o.filtres || []).some(f => lxVal(r, f.k));

function lxTuiles(o, r) {
  const cles = [...new Set(o.tuiles.filter(t => t.k).map(t => t.k))];
  return `<div class="cx-tiles">${o.tuiles.map(t => {
    const corps = `<span class="k"><span class="ic">${hi(t.icon, 18)}</span>${t.l}</span><span class="v">${t.n}</span><span class="s">${t.s || ''}</span>`;
    if (t.ro) return `<div class="cx-tile ro ${t.cls || ''}">${corps}</div>`;
    const on = t.k ? lxVal(r, t.k) === t.val : !cles.some(k => lxVal(r, k));
    return `<button type="button" class="cx-tile ${t.cls || ''}${on ? ' on' : ''}" data-a="lxt" data-k="${t.k || ''}" data-v="${t.val || ''}" aria-pressed="${on}">${corps}</button>`;
  }).join('')}</div>`;
}
function lxBarre(o, r) {
  let h = '';
  if (o.segs) {
    const f = o.filtres.find(x => x.k === o.segs.k), base = lxFiltrer(o, r, o.segs.k);
    h += `<div class="cx-seg" role="group" aria-label="${esc(o.segs.lab)}">${o.segs.items.map(([v, l]) => { const on = lxVal(r, o.segs.k) === v; return `<button type="button" class="${on ? 'on' : ''}" data-a="lxf" data-k="${o.segs.k}" data-v="${v}" aria-pressed="${on}">${l}<span class="n">${v ? base.filter(x => f.test(x, v)).length : base.length}</span></button>`; }).join('')}</div>`;
  }
  (o.selects || []).forEach(s => { h += `<label class="cx-lab">${s.lab}<select class="cx-sel" data-c="lxs" data-k="${s.k}">${s.opts.map(([v, l]) => `<option value="${esc(v)}"${lxVal(r, s.k) === v ? ' selected' : ''}>${esc(l)}</option>`).join('')}</select></label>`; });
  h += `<label class="cx-srch">${hi('search', 18)}<input type="search" value="${esc(lxRech[o.id] || '')}" placeholder="${esc(o.ph)}" aria-label="${esc(o.phLab || 'Rechercher')}" aria-keyshortcuts="/" data-i="lxq" data-id="${o.id}" autocomplete="off"><kbd class="rf-kbd" aria-hidden="true">/</kbd></label>`;
  if (o.cols.some(c => c.opt)) h += `<button type="button" class="fi-btn gray sm" data-a="lxcols" aria-haspopup="true">${hi('funnel', 18)}Colonnes</button>`;
  return `<div class="cx-tb">${h}</div>`;
}
function lxPages(p, pages) {
  if (pages <= 1) return '';
  const b = (i, l, cls = '') => `<button type="button" class="${cls}" data-a="lxpage" data-p="${i}"${cls === 'on' ? ' aria-current="page"' : ''}>${l}</button>`;
  const L = [...new Set([1, p - 1, p, p + 1, pages])].filter(i => i >= 1 && i <= pages).sort((a, c) => a - c);
  let h = p > 1 ? b(p - 1, 'Précédent') : '', avant = 0;
  L.forEach(i => { if (i - avant > 1) h += '<span class="lx-gap" aria-hidden="true">…</span>'; h += b(i, i, i === p ? 'on' : ''); avant = i; });
  if (p < pages) h += b(p + 1, 'Suivant');
  return `<nav class="cx-pg" aria-label="Pages">${h}</nav>`;
}
function lxTableau(o, r) {
  const L = lxTrier(o, r, lxFiltrer(o, r));
  if (!L.length) {
    const f = lxFiltre(o, r), v = o.vide;
    return `<div class="cx-empty"><span class="ico">${hi(v.icon, 24)}</span><h3>${f ? v.hf || 'Aucun résultat ne correspond' : v.h}</h3><p>${f ? 'Changez la recherche ou les filtres.' : v.p || ''}</p>${f ? fiBtn('Effacer la recherche et les filtres', 'lxvide', {}, { c: 'gray', sz: 'sm' }) : v.act || ''}</div>`;
  }
  const per = +r.n || o.per || 25, pages = Math.max(1, Math.ceil(L.length / per)), p = Math.min(Math.max(1, +r.p || 1), pages), vus = L.slice((p - 1) * per, p * per);
  const C = o.cols.filter(c => lxVue(o, c)), tri = r.tri || o.tri, desc = (r.tri ? r.sens : o.sens) === 'desc';
  const th = c => {
    if (!c.sort) return `<th class="${c.c || ''}">${c.h}</th>`;
    const on = tri === c.k;
    return `<th class="${c.c || ''}" aria-sort="${on ? (desc ? 'descending' : 'ascending') : 'none'}"><button type="button" class="${on ? 'on' : ''}" data-a="lxtri" data-k="${c.k}">${c.h}<span aria-hidden="true">${on ? (desc ? '↓' : '↑') : '↕'}</span></button></th>`;
  };
  const actions = !!(o.ouvrir || o.modifier);
  const lignes = vus.map(x => {
    const ouv = o.ouvrir && o.ouvrir(x), mod = o.modifier && o.modifier(x), nom = o.nom ? o.nom(x) : '', cible = ouv || mod;
    const ra = actions ? `<td class="lx-ra"><div class="cx-ra">${ouv ? `<button type="button" class="cx-ib" data-a="go" data-r="${esc(ouv)}" title="Voir" aria-label="Voir ${esc(nom)}">${hi('eye', 18)}</button>` : ''}${mod ? `<button type="button" class="cx-ib" data-a="go" data-r="${esc(mod)}" title="Modifier" aria-label="Modifier ${esc(nom)}">${hi('pencil', 18)}</button>` : ''}</div></td>` : '';
    return `<tr data-id="${esc(x.id)}"${cible ? ` data-r="${esc(cible)}" class="lx-clic${o.ligne ? ' ' + (o.ligne(x) || '') : ''}"` : o.ligne ? ` class="${o.ligne(x) || ''}"` : ''}>${C.map(c => `<td class="${c.c || ''}" data-l="${esc(String(c.h).replace(/<[^>]+>/g, ''))}"><div class="lx-v">${c.cell(x)}</div></td>`).join('')}${ra}</tr>`;
  }).join('');
  const somme = o.somme ? L.reduce((s, x) => s + (o.somme(x) || 0), 0) : null;
  return `<div class="cx-tw"><table class="cx-t lx-t"><thead><tr>${C.map(th).join('')}${actions ? '<th class="lx-ra"><span class="sr">Actions</span></th>' : ''}</tr></thead><tbody>${lignes}</tbody></table></div>
    <div class="cx-ft"><span>Affichage de ${(p - 1) * per + 1} à ${(p - 1) * per + vus.length} sur ${L.length} résultat${L.length > 1 ? 's' : ''}</span>${somme != null ? `<span class="lx-somme">${o.sommeLab || 'Total TTC'} : <b>${enEuros(somme)}</b></span>` : ''}<span class="sp"></span>${lxPages(p, pages)}<label class="cx-lab">Par page<select class="cx-sel" data-c="lxper">${[10, 25, 50, 100].map(n => `<option${n === per ? ' selected' : ''}>${n}</option>`).join('')}</select></label></div>`;
}
function lxPage(o, r) {
  lxDerniere = o;
  let h = o.tuiles ? lxTuiles(o, r) : '';
  if (o.info) h += `<p class="lx-info">${hi('info', 16)}<span>${o.info}</span></p>`;
  h += `<section class="cx-panel lx" id="lx-${o.id}" aria-label="${esc(o.titre)}">${lxBarre(o, r)}<div id="liste-${o.id}" class="lx-liste">${lxTableau(o, r)}</div></section>`;
  if (o.prop) h += fiProp(o.prop);
  return `<div class="lx-page">${h}</div>`;
}
function lxMaj(page1 = true) { const o = lxDerniere, box = o && document.getElementById('liste-' + o.id); if (!box) return render(); box.innerHTML = lxTableau(o, page1 ? Object.assign({}, route(), { p: 1 }) : route()); }
const lxCles = o => [...new Set([...(o.filtres || []).map(f => f.k), ...(o.tuiles || []).filter(t => t.k).map(t => t.k)])];
A.lxt = affichage(ds => { const o = lxDerniere; if (!o) return; if (!ds.k) return go(lxRoute(Object.fromEntries([...o.tuiles.filter(t => t.k).map(t => [t.k, '']), ['p', '']]))); go(lxRoute({ [ds.k]: lxVal(route(), ds.k) === ds.v ? '' : ds.v, p: '' })); });
A.lxf = affichage(ds => go(lxRoute({ [ds.k]: ds.v, p: '' })));
A.lxtri = affichage(ds => {
  const o = lxDerniere, r = route(), c = o && o.cols.find(x => x.k === ds.k); if (!c) return;
  const on = (r.tri || o.tri) === ds.k, sens = r.tri ? r.sens : o.sens;
  go(lxRoute({ tri: ds.k, sens: on ? (sens === 'desc' ? 'asc' : 'desc') : (c.desc ? 'desc' : 'asc'), p: '' }));
});
A.lxpage = affichage(ds => go(lxRoute({ p: ds.p })));
A.lxvide = affichage(() => { const o = lxDerniere; if (!o) return; lxRech[o.id] = ''; go(lxRoute(Object.fromEntries([...lxCles(o).map(k => [k, '']), ['p', '']]))); });
A.lxcols = affichage((ds, el) => {
  const o = lxDerniere; if (!o) return;
  openPop(`<div class="cx-menu"><p class="cx-mh">Colonnes affichées</p>${o.cols.filter(c => c.opt).map(c => `<label class="fi-chk"><input type="checkbox" data-c="lxcol" data-k="${c.k}"${lxVue(o, c) ? ' checked' : ''}><span>${c.h}</span></label>`).join('')}</div>`, el, 'cx-popm');
  const p = $('#pop'), b = el.getBoundingClientRect(); p.style.width = '240px'; p.style.left = Math.max(12, Math.min(window.innerWidth - 252, b.right - 240)) + 'px';
});
CH.lxcol = affichage(el => { const o = lxDerniere; if (!o) return; (lxCols[o.id] = lxCols[o.id] || {})[el.dataset.k] = el.checked; lxMaj(false); });
CH.lxs = affichage(el => go(lxRoute({ [el.dataset.k]: el.value, p: '' })));
CH.lxper = affichage(el => go(lxRoute({ n: el.value, p: '' })));
I.lxq = affichage(el => { lxRech[el.dataset.id] = el.value; lxMaj(); });
/* une ligne s'ouvre d'un clic n'importe où, sauf sur un bouton, un lien ou un champ */
ecouter(document, 'click', aiguillage(e => {
  if (e.defaultPrevented || e.button !== 0) return;
  const tr = e.target.closest('.lx-t tbody tr[data-r]');
  if (!tr || e.target.closest('button, a, input, select, textarea, label, [data-a], [data-c]')) return;
  if (window.getSelection && String(getSelection()).length) return;
  A.go({ r: tr.dataset.r });
}));
const LX_PROP = quoi => `<b>Proposé</b> : ${quoi} n’existent pas encore dans PILIQI. Les colonnes, les statuts, les filtres et les droits sont ceux de PILIQI.`;
const lxTag = (t, cls = '') => `<span class="cx-tag ${cls}">${t}</span>`;

/* ------------------------------------------------------------------ Factures (FactureResource) : factures et tickets */
function pgFactures(d, g, D, M, r) {
  if (r.x === 'new') return pgFactureForm(d, g, D, M, r);
  const vus = M.docs.filter(x => voitLeDoc(D, x)).slice().reverse(), E = new Map(vus.map(x => [x.id, etatFact(M, x)])), e = x => E.get(x.id);
  const nf = vus.filter(x => x.ty === 'facture').length, br = vus.filter(x => x.st === 'brouillon');
  const enc = vus.filter(x => x.st === 'emise' && e(x).reste > 0), ret = vus.filter(x => e(x).st === 'retard'), reste = L => L.reduce((s, x) => s + e(x).reste, 0);
  const vendeurs = [...new Set(vus.map(x => x.par))].sort();
  const aFaire = x => x.st === 'brouillon' ? lxTag('À émettre', 'warn') : e(x).st === 'retard' ? lxTag('En retard', 'bad') : e(x).reste > 0 && x.ty === 'facture' ? lxTag('À encaisser', 'pro') : '';
  const o = {
    id: 'factures', titre: 'Factures', rows: vus, ph: 'Numéro, client, vendeur, montant…', phLab: 'Rechercher une facture ou un ticket',
    texte: x => [x.num, nomClient(M, x.cl), x.par, enEuros(x.ttc), x.ty === 'ticket' ? 'ticket' : 'facture'].join(' '),
    tuiles: [
      { l: 'Ventes', icon: 'doc', n: vus.length, s: plur(nf, 'facture', 'factures') + ' · ' + plur(vus.length - nf, 'ticket', 'tickets') },
      { k: 'f', val: 'brouillon', l: 'À émettre', icon: 'pencil', n: br.length, s: br.length ? plur(br.length, 'brouillon', 'brouillons') + ' pas encore émis' : 'Aucun brouillon', cls: br.length ? 'warn' : '' },
      { k: 'f', val: 'encaisser', l: 'À encaisser', icon: 'banknotes', n: enEuros(reste(enc)), s: enc.length ? plur(enc.length, 'facture ouverte', 'factures ouvertes') : 'Tout est encaissé' },
      { k: 'f', val: 'retard', l: 'En retard', icon: 'warn', n: enEuros(reste(ret)), s: ret.length ? plur(ret.length, 'facture échue', 'factures échues') : 'Aucune facture échue', cls: ret.length ? 'bad' : '' },
    ],
    segs: { k: 'ty', lab: 'Type', items: [['', 'Tout'], ['facture', 'Factures'], ['ticket', 'Tickets']] },
    selects: [{ k: 'f', lab: 'Statut', opts: FILTRES_FACT }, lxPeriode].concat(D.toutes && vendeurs.length > 1 ? [{ k: 'par', lab: 'Vendeur', opts: [['', 'Tous']].concat(vendeurs.map(n => [n, n])) }] : []),
    filtres: [
      { k: 'f', test: (x, v) => v === 'encaisser' ? x.st === 'emise' && e(x).reste > 0 : e(x).st === v },
      { k: 'ty', test: (x, v) => x.ty === v },
      { k: 'per', test: (x, v) => dansLaPeriode(x.at, v) },
      { k: 'par', test: (x, v) => x.par === v },
    ],
    cols: [
      { k: 'num', h: 'Numéro', sort: x => x.num || '', cell: x => lxDoc(x.num, 'Brouillon', lxTag(x.ty === 'ticket' ? 'Ticket' : 'Facture', x.ty === 'ticket' ? 'part' : 'pro') + (x.at && x.st !== 'brouillon' ? `<span>${fd(x.at)}${x.ty === 'ticket' ? ' à ' + heureDe(x) : ''}</span>` : '')) },
      { k: 'cl', h: 'Client', sort: x => nomClient(M, x.cl), cell: x => x.cl == null ? lxPh('Client comptoir') : esc(nomClient(M, x.cl)) },
      { k: 'st', h: 'Statut', sort: x => ST_FACT[e(x).st][0], cell: x => badgeFact(M, x) },
      { k: 'ttc', h: 'TTC', c: 'r', desc: 1, sort: x => x.ttc, cell: x => `<b>${enEuros(x.ttc)}</b>` },
      { k: 'paye', h: 'Payé', c: 'r', desc: 1, opt: 1, off: 1, sort: x => e(x).paye, cell: x => enEuros(e(x).paye) },
      { k: 'reste', h: 'Reste dû', c: 'r', desc: 1, opt: 1, sort: x => (x.st === 'brouillon' ? 0 : e(x).reste), cell: x => x.st === 'brouillon' ? lxPh() : e(x).reste ? `<b class="${e(x).st === 'retard' ? 'lx-bad' : ''}">${enEuros(e(x).reste)}</b>` : lxPh('0,00 €') },
      { k: 'ech', h: 'Échéance', opt: 1, sort: x => x.ech || '', cell: x => !x.ech ? lxPh() : fd(x.ech) + (x.st !== 'brouillon' && e(x).reste > 0 ? `<small class="${x.ech < TODAY ? 'bad' : ''}">${x.ech < TODAY ? 'depuis ' + lxJours(x.ech, TODAY) + ' j' : x.ech === TODAY ? 'aujourd’hui' : 'dans ' + lxJours(TODAY, x.ech) + ' j'}</small>` : '') },
      { k: 'par', h: 'Créée par', opt: 1, off: !D.toutes, sort: x => x.par, cell: x => esc(x.par) },
      { k: 'faire', h: 'À faire', cell: aFaire },
    ],
    ouvrir: x => RM('factures', { x: x.id }), nom: x => x.num || 'le brouillon', somme: x => x.ttc,
    vide: { icon: 'doc', h: 'Aucune facture', hf: 'Aucune facture ne correspond', p: D.vente ? 'Vos ventes de la caisse et vos factures apparaîtront ici.' : '' },
    info: D.toutes ? '' : 'Vous voyez vos factures et vos tickets : ceux de l’équipe ne s’ouvrent qu’avec « voir celles de toute l’équipe ».',
    prop: LX_PROP('les compteurs qui filtrent, le type, la période, le vendeur, la colonne « Reste dû » et le total de la sélection'),
  };
  return fiPage('Factures', lxPage(o, r), { acts: D.vente ? fiBtn('Nouvelle facture', 'go', { r: RM('factures', { x: 'new' }) }, { icon: 'plus' }) : '' });
}

/* ------------------------------------------------------------------ Devis (DevisResource) */
function pgDevisListe(d, g, D, M, r) {
  if (r.x === 'new') return pgDevisForm(d, g, D, M, r);
  const rows = M.devis.slice().reverse(), expirent = x => x.st === 'envoye' && x.val >= TODAY && x.val <= addDays(TODAY, 7);
  const br = rows.filter(x => x.st === 'brouillon'), ex = rows.filter(expirent), tr = rows.filter(x => x.st === 'accepte'), att = rows.filter(x => etatDevis(x) === 'envoye');
  const ttc = L => L.reduce((s, x) => s + x.ttc, 0);
  const aFaire = x => x.st === 'accepte' ? lxTag('À transformer en facture', 'ok') : expirent(x) ? lxTag('Expire le ' + fd(x.val), 'warn') : x.st === 'brouillon' ? lxTag('À envoyer', 'warn') : '';
  const o = {
    id: 'devis', titre: 'Devis', rows, ph: 'Numéro, client, montant…', phLab: 'Rechercher un devis',
    texte: x => [x.num, nomClient(M, x.cl), x.par, enEuros(x.ttc)].join(' '),
    tuiles: [
      { l: 'Devis', icon: 'doc-text', n: rows.length, s: att.length ? plur(att.length, 'devis attend', 'devis attendent') + ' une réponse' : 'Aucun devis en attente' },
      { k: 'f', val: 'brouillon', l: 'À envoyer', icon: 'send', n: br.length, s: br.length ? plur(br.length, 'brouillon', 'brouillons') : 'Aucun brouillon', cls: br.length ? 'warn' : '' },
      { k: 'f', val: 'expirent', l: 'Expirent sous 7 jours', icon: 'warn', n: ex.length, s: ex.length ? enEuros(ttc(ex)) + ' à relancer' : 'Rien ne presse', cls: ex.length ? 'warn' : '' },
      { k: 'f', val: 'transformer', l: 'À transformer en facture', icon: 'check', n: tr.length, s: tr.length ? enEuros(ttc(tr)) + ' acceptés' : 'Aucun devis accepté en attente' },
    ],
    selects: [{ k: 'f', lab: 'Statut', opts: [['', 'Tous']].concat(Object.entries(ST_DEVIS).map(([k, [l]]) => [k, l]), [['expirent', 'Expirent dans les 7 jours'], ['transformer', 'À transformer en facture']]) }, lxPeriode],
    filtres: [
      { k: 'f', test: (x, v) => v === 'expirent' ? expirent(x) : v === 'transformer' ? x.st === 'accepte' : etatDevis(x) === v },
      { k: 'per', test: (x, v) => dansLaPeriode(x.cree, v) },
    ],
    cols: [
      { k: 'num', h: 'Numéro', sort: x => x.num || '', cell: x => lxDoc(x.num, 'Brouillon', `<span>Créé le ${fd(x.cree)}</span>`) },
      { k: 'cl', h: 'Client', sort: x => nomClient(M, x.cl), cell: x => esc(nomClient(M, x.cl)) },
      { k: 'st', h: 'Statut', sort: x => ST_DEVIS[etatDevis(x)][0], cell: x => fiBadge(...ST_DEVIS[etatDevis(x)]) },
      { k: 'ttc', h: 'TTC', c: 'r', desc: 1, sort: x => x.ttc, cell: x => `<b>${enEuros(x.ttc)}</b>` },
      { k: 'val', h: 'Validité', sort: x => x.val || '', cell: x => !x.val ? lxPh() : fd(x.val) + (x.st === 'envoye' ? `<small class="${x.val < TODAY ? 'bad' : ''}">${x.val < TODAY ? 'expiré depuis ' + lxJours(x.val, TODAY) + ' j' : x.val === TODAY ? 'expire aujourd’hui' : 'encore ' + lxJours(TODAY, x.val) + ' j'}</small>` : '') },
      { k: 'cree', h: 'Créé le', opt: 1, off: 1, sort: x => x.cree, cell: x => fd(x.cree) },
      { k: 'par', h: 'Créé par', opt: 1, off: 1, sort: x => x.par || '', cell: x => esc(x.par || '—') },
      { k: 'faire', h: 'À faire', cell: aFaire },
    ],
    ouvrir: x => RM('devis', { x: x.id }), nom: x => x.num || 'le brouillon', somme: x => x.ttc,
    vide: { icon: 'doc-text', h: 'Aucun devis', hf: 'Aucun devis ne correspond', p: 'Un devis accepté se transforme en facture d’un clic.' },
    prop: LX_PROP('les compteurs qui filtrent, la période, le délai de validité restant et le total de la sélection'),
  };
  return fiPage('Devis', lxPage(o, r), { acts: fiBtn('Nouveau devis', 'go', { r: RM('devis', { x: 'new' }) }, { icon: 'plus' }) });
}

/* ------------------------------------------------------------------ Avoirs des clients (AvoirResource) */
function pgAvoirs(d, g, D, M, r) {
  if (r.x === 'new') return pgAvoirForm(d, g, D, M, r);
  const rows = M.avoirs.filter(a => D.toutes || a.par === D.nom).slice().reverse(), ouverts = rows.filter(a => resteAvoir(a) > 0), mois = rows.filter(a => dansLaPeriode(a.at, 'mois'));
  const ttc = L => L.reduce((s, a) => s + a.ttc, 0);
  const o = {
    id: 'avoirs', titre: 'Avoirs', rows, ph: 'Numéro, document crédité, client, motif…', phLab: 'Rechercher un avoir',
    texte: a => [a.num, a.docs.map(id => numDoc(M, id)).join(' '), nomClient(M, a.cl), a.motif, a.par, enEuros(a.ttc)].join(' '),
    tuiles: [
      { l: 'Avoirs', icon: 'refund', n: rows.length, s: enEuros(ttc(rows)) + ' crédités' },
      { k: 'f', val: 'ouverts', l: 'Crédit restant', icon: 'banknotes', n: enEuros(ouverts.reduce((s, a) => s + resteAvoir(a), 0)), s: ouverts.length ? plur(ouverts.length, 'avoir pas encore utilisé', 'avoirs pas encore utilisés') : 'Tous les avoirs sont soldés', cls: ouverts.length ? 'warn' : '' },
      { k: 'per', val: 'mois', l: 'Ce mois-ci', icon: 'receipt', n: mois.length, s: enEuros(ttc(mois)) + ' crédités' },
    ],
    selects: [{ k: 'f', lab: 'Crédit', opts: [['', 'Tous'], ['ouverts', 'Avec un crédit restant'], ['soldes', 'Soldés']] }, lxPeriode],
    filtres: [
      { k: 'f', test: (a, v) => (v === 'ouverts' ? resteAvoir(a) > 0 : resteAvoir(a) <= 0) },
      { k: 'per', test: (a, v) => dansLaPeriode(a.at, v) },
    ],
    cols: [
      { k: 'num', h: 'Numéro', sort: a => a.num, cell: a => lxDoc(a.num, '', `<span>${fd(a.at)}</span>`) },
      { k: 'docs', h: 'Documents crédités', cell: a => a.docs.map(id => `<span class="lx-num n">${esc(numDoc(M, id))}</span>`).join(' ') || lxPh() },
      { k: 'cl', h: 'Client', opt: 1, sort: a => nomClient(M, a.cl), cell: a => a.cl == null ? lxPh('Client comptoir') : esc(nomClient(M, a.cl)) },
      { k: 'ttc', h: 'TTC', c: 'r', desc: 1, sort: a => a.ttc, cell: a => `<b>${enEuros(a.ttc)}</b>` },
      { k: 'reste', h: 'Reste à utiliser', c: 'r', desc: 1, opt: 1, sort: a => resteAvoir(a), cell: a => resteAvoir(a) > 0 ? lxTag(enEuros(resteAvoir(a)), 'warn') : lxPh('Soldé') },
      { k: 'motif', h: 'Motif', sort: a => a.motif, cell: a => esc(a.motif) },
      { k: 'par', h: 'Émis par', opt: 1, off: !D.toutes, sort: a => a.par, cell: a => esc(a.par) },
    ],
    ouvrir: a => RM('avoirs', { x: a.id }), nom: a => a.num, somme: a => a.ttc,
    vide: { icon: 'refund', h: 'Aucun avoir', hf: 'Aucun avoir ne correspond', p: 'Une facture se corrige par un avoir : il se crée depuis la facture ou le ticket qu’il crédite.' },
    prop: LX_PROP('les compteurs qui filtrent, la période, les colonnes « Client » et « Reste à utiliser » et le total de la sélection'),
  };
  return fiPage('Avoirs', lxPage(o, r), { acts: fiBtn('Nouvel avoir', 'go', { r: RM('avoirs', { x: 'new' }) }, { icon: 'plus' }) });
}

/* ------------------------------------------------------------------ Paiements (PaiementResource) */
function pgPaiements(d, g, D, M, r) {
  if (r.x === 'new') return pgPaiementForm(d, g, D, M, r);
  const rows = M.pays.filter(p => D.toutes || p.par === D.nom).slice().reverse(), contre = new Set(M.pays.filter(q => q.cp).map(q => q.cp));
  const corrige = p => !!p.cp || contre.has(p.id), som = L => L.reduce((s, p) => s + p.m, 0);
  const auj = rows.filter(p => p.at === TODAY), esp = rows.filter(p => p.mode === 'especes'), corr = rows.filter(corrige);
  const o = {
    id: 'paiements', titre: 'Paiements', rows, ph: 'Client, document réglé, référence, montant…', phLab: 'Rechercher un paiement',
    texte: p => [nomClient(M, p.cl), MODES_PAIEMENT[p.mode][0], p.al.map(a => numDoc(M, a.f)).join(' '), p.ref, p.par, enEuros(p.m)].join(' '),
    tuiles: [
      { l: 'Paiements', icon: 'banknotes', n: rows.length, s: enEuros(som(rows)) + ' reçus' },
      { k: 'per', val: 'jour', l: 'Aujourd’hui', icon: 'cash', n: enEuros(som(auj)), s: auj.length ? plur(auj.length, 'paiement', 'paiements') : 'Aucun paiement' },
      { k: 'f', val: 'especes', l: 'Espèces', icon: 'cash', n: enEuros(som(esp)), s: plur(esp.length, 'paiement', 'paiements') },
      { k: 'corr', val: '1', l: 'Contre-passations', icon: 'uturn', n: corr.length, s: corr.length ? 'Paiements corrigés et leurs corrections' : 'Aucune correction', cls: corr.length ? 'warn' : '' },
    ],
    selects: [{ k: 'f', lab: 'Mode', opts: [['', 'Tous']].concat(Object.entries(MODES_PAIEMENT).map(([k, [l]]) => [k, l])) }, lxPeriode],
    filtres: [
      { k: 'f', test: (p, v) => p.mode === v },
      { k: 'per', test: (p, v) => dansLaPeriode(p.at, v) },
      { k: 'corr', test: p => corrige(p) },
    ],
    cols: [
      { k: 'at', h: 'Reçu le', desc: 1, sort: p => p.at, cell: p => fd(p.at) },
      { k: 'cl', h: 'Client', sort: p => nomClient(M, p.cl), cell: p => p.cl == null ? lxPh('Client comptoir') : esc(nomClient(M, p.cl)) },
      { k: 'mode', h: 'Mode', sort: p => MODES_PAIEMENT[p.mode][0], cell: p => `<span class="lx-mode">${hi(p.mode === 'especes' ? 'cash' : p.mode === 'carte_bancaire' ? 'card' : p.mode === 'cheque' ? 'paper' : 'banknotes', 16)}${MODES_PAIEMENT[p.mode][0]}</span>` },
      { k: 'm', h: 'Montant', c: 'r', desc: 1, sort: p => p.m, cell: p => `<b class="${p.m < 0 ? 'lx-bad' : ''}">${enEuros(p.m)}</b>` },
      { k: 'docs', h: 'Documents réglés', cell: p => p.al.map(a => `<span class="lx-num n">${esc(numDoc(M, a.f))}</span>`).join(' ') || lxPh() },
      { k: 'ref', h: 'Référence', opt: 1, sort: p => p.ref || '', cell: p => p.ref ? esc(p.ref) : lxPh() },
      { k: 'corr', h: 'Correction', cell: p => p.cp ? lxTag('Contre-passation', 'bad') : contre.has(p.id) ? lxTag('Contre-passé', 'warn') : '' },
      { k: 'par', h: 'Enregistré par', opt: 1, off: !D.toutes, sort: p => p.par, cell: p => esc(p.par) },
    ],
    tri: 'at', sens: 'desc',
    ouvrir: p => RM('paiements', { x: p.id }), nom: p => 'le paiement du ' + fd(p.at), somme: p => p.m, sommeLab: 'Total',
    vide: { icon: 'banknotes', h: 'Aucun paiement', hf: 'Aucun paiement ne correspond', p: 'Un paiement se corrige par une contre-passation, jamais en le modifiant.' },
    prop: LX_PROP('les compteurs qui filtrent, la période et le total de la sélection'),
  };
  return fiPage('Paiements', lxPage(o, r), { acts: D.vente ? fiBtn('Nouveau paiement', 'go', { r: RM('paiements', { x: 'new' }) }, { icon: 'plus' }) : '' });
}

/* ------------------------------------------------------------------ Produits (ProduitResource) */
function pgProduits(d, g, D, M, r) {
  if (r.x === 'new') return pgProduitForm(d, g, D, M, {});
  /* un objet d'occasion vendu sort des produits à vendre : il reste au registre des objets */
  const rows = M.produits.filter(p => !p.arch && !(p.occ && p.stock <= 0)).slice().sort((a, b) => a.nom.localeCompare(b.nom, 'fr')), aFixer = rows.filter(p => p.occ && p.pu == null);
  const suivis = rows.filter(p => p.suivi), bas = rows.filter(p => ['bas', 'rupture'].includes(etatStock(p))), rup = rows.filter(p => etatStock(p) === 'rupture');
  const valeur = M.produits.filter(p => p.suivi && p.stock > 0).reduce((s, p) => s + p.stock * p.cmup, 0);
  const ht = p => (p.pu == null ? 0 : Math.round(p.pu / (1 + p.t / 100))), marge = voitLaMarge(D);
  const stock = p => {
    if (!p.suivi) return lxPh('Non suivi');
    const e = etatStock(p);
    return `<span class="lx-stock ${e}"><b>${p.stock}</b>${e === 'ok' ? '' : lxTag(ST_STOCK[e][0], e === 'rupture' ? 'bad' : 'warn')}</span><small>seuil d’alerte : ${p.seuil}</small>`;
  };
  const o = {
    id: 'produits', titre: 'Produits', rows, ph: 'Nom, référence, code-barres…', phLab: 'Rechercher un produit',
    texte: p => [p.nom, p.ref, p.cb].join(' '),
    tuiles: [
      { l: 'Produits', icon: 'cube', n: rows.length, s: plur(suivis.length, 'suivi', 'suivis') + ' en stock' },
      { k: 'f', val: 'bas', l: 'À réapprovisionner', icon: 'warn', n: bas.length, s: bas.length ? 'Au seuil d’alerte ou en dessous' : 'Aucun stock bas', cls: bas.length ? 'warn' : '' },
      { k: 'f', val: 'rupture', l: 'En rupture', icon: 'x', n: rup.length, s: rup.length ? 'Plus aucun dans l’établissement' : 'Aucune rupture', cls: rup.length ? 'bad' : '' },
    ].concat(aFixer.length ? [{ k: 'f', val: 'prix', l: 'Prix à fixer', icon: 'pencil', n: aFixer.length, s: 'Objets d’occasion entrés par le livre de police', cls: 'warn' }] : []).concat(D.achats ? [{ ro: 1, l: 'Valeur du stock', icon: 'chart', n: enEuros(valeur), s: 'HT, au coût moyen pondéré' }] : []),
    selects: [{ k: 'f', lab: 'Statut du stock', opts: [['', 'Tous']].concat(Object.entries(ST_STOCK).map(([k, [l]]) => [k, l])) }].concat(D.achats ? [{ k: 'fo', lab: 'Fournisseur', opts: [['', 'Tous']].concat(M.fours.map(x => [x.id, x.nom])) }] : []),
    filtres: [
      { k: 'f', test: (p, v) => (v === 'prix' ? !!(p.occ && p.pu == null) : etatStock(p) === v || (v === 'bas' && etatStock(p) === 'rupture')) },
      { k: 'fo', test: (p, v) => p.four === v },
    ],
    cols: [
      { k: 'nom', h: 'Produit', sort: p => p.nom, cell: p => `<div class="lx-doc"><span class="lx-nom">${esc(p.nom)}</span><div class="cx-sub"><span class="lx-ref">${esc(p.ref)}</span>${p.cb ? `<span>${esc(p.cb)}</span>` : ''}${p.occ ? lxTag('Occasion · livre de police', 'pro') : ''}</div></div>` },
      { k: 'stock', h: 'Stock', c: 'r', sort: p => (p.suivi ? p.stock : null), cell: stock },
      { k: 'pu', h: 'PV TTC', c: 'r', desc: 1, sort: p => p.pu, cell: p => (p.pu == null ? lxTag('Prix à fixer', 'warn') : `<b>${enEuros(p.pu)}</b>`) },
      { k: 'ht', h: 'PV HT', c: 'r', desc: 1, opt: 1, off: 1, sort: ht, cell: p => enEuros(ht(p)) },
      { k: 't', h: 'TVA', c: 'r', sort: p => p.t, cell: p => (p.occ && p.occ.reg === 'marge' ? 'Marge' : tauxTxt(p.t)) },
    ].concat(marge ? [{ k: 'marge', h: 'Marge HT', c: 'r', desc: 1, opt: 1, sort: p => ht(p) - p.cmup, cell: p => `${enEuros(ht(p) - p.cmup)}<small>${ht(p) ? Math.round((ht(p) - p.cmup) / ht(p) * 100) : 0} % du prix HT</small>` }] : [])
      .concat(D.achats ? [{ k: 'val', h: 'Valeur du stock', c: 'r', desc: 1, opt: 1, off: 1, sort: p => (p.suivi ? Math.max(0, p.stock) * p.cmup : 0), cell: p => p.suivi ? enEuros(Math.max(0, p.stock) * p.cmup) : lxPh() }, { k: 'four', h: 'Fournisseur', opt: 1, off: 1, sort: p => nomFour(M, p.four), cell: p => esc(nomFour(M, p.four)) }] : []),
    tri: 'nom', sens: 'asc',
    ouvrir: p => RM('produits', { x: p.id }), modifier: D.achats ? p => RM('produits', { x: p.id, e: 1 }) : null, nom: p => p.nom,
    ligne: p => (etatStock(p) === 'rupture' ? 'lx-gris' : ''),
    vide: { icon: 'cube', h: 'Aucun produit', hf: 'Aucun produit ne correspond', p: D.achats ? 'Créez vos produits : ils seront proposés dans la caisse, les devis et les factures.' : '' },
    prop: LX_PROP('les compteurs qui filtrent, les colonnes « PV HT », « Marge HT » et « Valeur du stock » et le tri par colonne'),
  };
  return fiPage('Produits', lxPage(o, r), { acts: D.achats ? fiBtn('Nouveau produit', 'go', { r: RM('produits', { x: 'new' }) }, { icon: 'plus' }) : '' });
}

/* ------------------------------------------------------------------ Services (ServiceResource) */
function pgServices(d, g, D, M, r) {
  if (r.x === 'new') return pgServiceForm(d, g, D, M, {});
  const rows = M.services.slice().sort((a, b) => a.nom.localeCompare(b.nom, 'fr')), actifs = rows.filter(s => s.actif), libres = rows.filter(s => s.pu == null);
  const o = {
    id: 'services', titre: 'Services', rows, ph: 'Nom du service…', phLab: 'Rechercher un service',
    texte: s => s.nom,
    tuiles: [
      { l: 'Services', icon: 'wrench', n: rows.length, s: plur(actifs.length, 'proposé', 'proposés') + ' à la caisse' },
      { k: 'ca', val: 'non', l: 'Retirés de la caisse', icon: 'archive', n: rows.length - actifs.length, s: 'Plus proposés à la vente' },
      { k: 'px', val: 'libre', l: 'Prix fixé à la vente', icon: 'tag', n: libres.length, s: 'Saisi par un vendeur autorisé' },
    ],
    selects: [{ k: 'ca', lab: 'À la caisse', opts: [['', 'Tous'], ['oui', 'Proposés'], ['non', 'Retirés']] }, { k: 'px', lab: 'Prix', opts: [['', 'Tous'], ['fixe', 'Prix de référence fixé'], ['libre', 'Fixé à la vente']] }],
    filtres: [
      { k: 'ca', test: (s, v) => (v === 'oui' ? s.actif : !s.actif) },
      { k: 'px', test: (s, v) => (v === 'libre' ? s.pu == null : s.pu != null) },
    ],
    cols: [
      { k: 'nom', h: 'Service', sort: s => s.nom, cell: s => `<div class="lx-doc"><span class="lx-nom">${esc(s.nom)}</span>${s.fa ? `<div class="cx-sub">${lxTag('Frais de livraison ou accessoires', 'part')}</div>` : ''}</div>` },
      { k: 'actif', h: 'Proposé à la caisse', sort: s => (s.actif ? 0 : 1), cell: s => (s.actif ? lxTag('Oui', 'ok') : lxTag('Non', 'arch')) },
      { k: 'pu', h: 'Prix de référence TTC', c: 'r', desc: 1, sort: s => s.pu, cell: s => (s.pu == null ? lxPh('Non fixé') : `<b>${enEuros(s.pu)}</b>`) },
      { k: 't', h: 'TVA %', c: 'r', sort: s => s.t, cell: s => tauxTxt(s.t) },
      { k: 'cree', h: 'Créé le', opt: 1, off: 1, sort: s => s.cree || '', cell: s => (s.cree ? fd(s.cree) : lxPh()) },
    ],
    tri: 'nom', sens: 'asc',
    modifier: D.achats ? s => RM('services', { x: s.id }) : null, nom: s => s.nom,
    ligne: s => (s.actif ? '' : 'lx-gris'),
    vide: { icon: 'wrench', h: 'Aucun service', hf: 'Aucun service ne correspond', p: 'Une réparation, une pose, une livraison : un service se vend comme un produit, sans stock.' },
    prop: LX_PROP('les compteurs qui filtrent, les filtres « À la caisse » et « Prix » et le tri par colonne'),
  };
  return fiPage('Services', lxPage(o, r), { acts: D.achats ? fiBtn('Nouveau service', 'go', { r: RM('services', { x: 'new' }) }, { icon: 'plus' }) : '' });
}

/* ------------------------------------------------------------------ Fournisseurs (FournisseurResource) */
function pgFournisseurs(d, g, D, M, r) {
  if (r.x === 'new') return pgFournisseurForm(d, g, D, M, {});
  const archives = lxVal(r, 'arch') === '1', rows = M.fours.filter(x => (archives ? x.arch : !x.arch)).slice().sort((a, b) => a.nom.localeCompare(b.nom, 'fr'));
  const an = TODAY.slice(0, 4), achats = new Map(), derniere = new Map();
  M.achats.filter(a => a.st === 'validee').forEach(a => { if ((a.date || '').slice(0, 4) === an) achats.set(a.four, (achats.get(a.four) || 0) + a.ttc); if (!derniere.has(a.four) || a.date > derniere.get(a.four)) derniere.set(a.four, a.date); });
  const actifs = M.fours.filter(x => !x.arch), etr = actifs.filter(x => (x.pays || 'FR') !== 'FR');
  const o = {
    id: 'fournisseurs', titre: 'Fournisseurs', rows, ph: 'Nom, SIRET, n° de TVA, e-mail, ville…', phLab: 'Rechercher un fournisseur',
    texte: x => [x.nom, x.siret, x.tva, x.email, x.ville, x.pays].join(' '),
    tuiles: [
      { l: 'Fournisseurs', icon: 'truck', n: actifs.length, s: enEuros([...achats.values()].reduce((s, v) => s + v, 0)) + ' d’achats en ' + an },
      { k: 'zone', val: 'etr', l: 'Hors de France', icon: 'office', n: etr.length, s: etr.length ? 'Leurs factures n’ont pas de TVA française' : 'Tous en France' },
      { k: 'arch', val: '1', l: 'Archivés', icon: 'archive', n: M.fours.length - actifs.length, s: 'Plus proposés sur un nouvel achat' },
    ],
    filtres: [{ k: 'zone', test: (x, v) => (v === 'etr' ? (x.pays || 'FR') !== 'FR' : (x.pays || 'FR') === 'FR') }, { k: 'arch', test: () => true }],
    selects: [{ k: 'zone', lab: 'Pays', opts: [['', 'Tous'], ['fr', 'France'], ['etr', 'Hors de France']] }],
    cols: [
      { k: 'nom', h: 'Fournisseur', sort: x => x.nom, cell: x => `<div class="lx-doc"><span class="lx-nom">${esc(x.nom)}</span><div class="cx-sub">${x.ville ? `<span>${esc(x.ville)}</span>` : ''}<span>${esc(x.pays || 'FR')}</span>${x.arch ? lxTag('Archivé', 'arch') : ''}</div></div>` },
      { k: 'siret', h: 'SIRET', opt: 1, sort: x => x.siret || '', cell: x => (x.siret ? `<span class="lx-ref">${esc(x.siret)}</span>` : lxPh()) },
      { k: 'tva', h: 'N° TVA', opt: 1, sort: x => x.tva || '', cell: x => (x.tva ? `<span class="lx-ref">${esc(x.tva)}</span>` : lxPh()) },
      { k: 'email', h: 'E-mail', opt: 1, sort: x => x.email || '', cell: x => (x.email ? `<a href="mailto:${esc(x.email)}">${esc(x.email)}</a>` : lxPh()) },
      { k: 'achats', h: 'Achats en ' + an, c: 'r', desc: 1, sort: x => achats.get(x.id) || 0, cell: x => (achats.get(x.id) ? `<b>${enEuros(achats.get(x.id))}</b>` : lxPh('0,00 €')) },
      { k: 'der', h: 'Dernière facture', desc: 1, sort: x => derniere.get(x.id) || '', cell: x => (derniere.get(x.id) ? fd(derniere.get(x.id)) : lxPh('Aucune')) },
    ],
    tri: 'nom', sens: 'asc',
    ouvrir: x => RM('fournisseurs', { x: x.id }), nom: x => x.nom,
    vide: { icon: 'truck', h: archives ? 'Aucun fournisseur archivé' : 'Aucun fournisseur', hf: archives && !(lxRech.fournisseurs || '').trim() && !lxVal(r, 'zone') ? 'Aucun fournisseur archivé' : 'Aucun fournisseur ne correspond', p: archives ? '' : 'Un fournisseur se crée ici ou depuis une facture d’achat.' },
    prop: LX_PROP('les compteurs qui filtrent, le filtre « Pays » et les colonnes « Achats de l’année » et « Dernière facture »'),
  };
  return fiPage('Fournisseurs', lxPage(o, r), { acts: fiBtn('Nouveau fournisseur', 'go', { r: RM('fournisseurs', { x: 'new' }) }, { icon: 'plus' }) });
}

/* ------------------------------------------------------------------ Factures d'achat (AchatResource) */
function pgAchats(d, g, D, M, r) {
  if (r.x === 'new') return pgAchatForm(d, g, D, M, r);
  const rows = M.achats.slice().reverse(), sansPiece = a => a.st === 'validee' && a.src === 'manuelle' && !a.piece;
  const br = rows.filter(a => a.st === 'brouillon'), pm = rows.filter(sansPiece), mois = rows.filter(a => dansLaPeriode(a.date, 'mois')), ttc = L => L.reduce((s, a) => s + a.ttc, 0);
  const o = {
    id: 'achats', titre: 'Factures d’achat', rows, ph: 'Numéro, fournisseur, n° du fournisseur, montant…', phLab: 'Rechercher une facture d’achat',
    texte: a => [a.num, tiersAchat(M, a), a.numF, enEuros(a.ttc)].join(' '),
    tuiles: [
      { l: 'Factures d’achat', icon: 'doc', n: rows.length, s: enEuros(ttc(rows.filter(a => a.st === 'validee'))) + ' validés' },
      { k: 'f', val: 'brouillon', l: 'À valider', icon: 'pencil', n: br.length, s: br.length ? enEuros(ttc(br)) + ' en brouillon' : 'Aucun brouillon', cls: br.length ? 'warn' : '' },
      { k: 'f', val: 'piece', l: 'Pièce manquante', icon: 'paper', n: pm.length, s: pm.length ? 'La facture du fournisseur est à joindre' : 'Toutes les pièces sont jointes', cls: pm.length ? 'warn' : '' },
      { k: 'per', val: 'mois', l: 'Ce mois-ci', icon: 'receipt', n: enEuros(ttc(mois)), s: plur(mois.length, 'facture', 'factures') },
    ],
    selects: [
      { k: 'f', lab: 'Statut', opts: [['', 'Tous'], ['brouillon', 'Brouillon'], ['validee', 'Validée'], ['piece', 'Pièce du fournisseur manquante']] },
      { k: 'fo', lab: 'Fournisseur', opts: [['', 'Tous']].concat(M.fours.map(x => [x.id, x.nom])) },
      { k: 'src', lab: 'Source', opts: [['', 'Toutes']].concat(Object.entries(SRC_ACHAT)) },
      lxPeriode,
    ],
    filtres: [
      { k: 'f', test: (a, v) => (v === 'piece' ? sansPiece(a) : a.st === v) },
      { k: 'fo', test: (a, v) => a.four === v },
      { k: 'src', test: (a, v) => a.src === v },
      { k: 'per', test: (a, v) => dansLaPeriode(a.date, v) },
    ],
    cols: [
      { k: 'num', h: 'Numéro', sort: a => a.num || '', cell: a => lxDoc(a.num, 'Brouillon', a.src === 'api' ? lxTag('Récupérée par API', 'pro') : a.src === 'livre' ? lxTag('Livre de police', 'pro') : '') },
      { k: 'four', h: 'Fournisseur', sort: a => tiersAchat(M, a), cell: a => esc(tiersAchat(M, a)) },
      { k: 'numF', h: 'N° fournisseur', opt: 1, sort: a => a.numF, cell: a => `<span class="lx-ref">${esc(a.numF)}</span>` },
      { k: 'st', h: 'Statut', sort: a => a.st, cell: a => fiBadge(...ST_ACHAT[a.st]) + (sansPiece(a) ? ' ' + fiBadge('Pièce manquante', 'warning') : '') },
      { k: 'src', h: 'Source', opt: 1, off: 1, sort: a => a.src, cell: a => SRC_ACHAT[a.src] },
      { k: 'ttc', h: 'TTC', c: 'r', desc: 1, sort: a => a.ttc, cell: a => `<b>${enEuros(a.ttc)}</b>` },
      { k: 'date', h: 'Date facture', desc: 1, sort: a => a.date, cell: a => fd(a.date) },
    ],
    ouvrir: a => RM('achats', { x: a.id }), nom: a => a.num || 'le brouillon', somme: a => a.ttc,
    vide: { icon: 'doc', h: 'Aucune facture d’achat', hf: 'Aucune facture d’achat ne correspond', p: 'Les factures de vos fournisseurs entrent ici, saisies ou récupérées automatiquement.' },
    prop: LX_PROP('les compteurs qui filtrent, les filtres « Fournisseur », « Source » et « Période » et le total de la sélection'),
  };
  return fiPage('Factures d’achat', lxPage(o, r), { acts: fiBtn('Nouvelle facture d’achat', 'go', { r: RM('achats', { x: 'new' }) }, { icon: 'plus' }) });
}

/* ------------------------------------------------------------------ Avoirs fournisseur (AvoirFournisseurResource) */
function pgAvfs(d, g, D, M, r) {
  const achat = x => M.achats.find(a => a.id === x.achat) || {}, rows = M.avf.slice().reverse(), mois = rows.filter(x => dansLaPeriode(x.at, 'mois')), ttc = L => L.reduce((s, x) => s + x.ttc, 0);
  const o = {
    id: 'avf', titre: 'Avoirs fournisseur', rows, ph: 'Numéro, facture d’achat, fournisseur, motif…', phLab: 'Rechercher un avoir fournisseur',
    texte: x => [x.num, achat(x).num, nomFour(M, achat(x).four), x.numF, x.motif, enEuros(x.ttc)].join(' '),
    tuiles: [
      { l: 'Avoirs fournisseur', icon: 'refund', n: rows.length, s: enEuros(ttc(rows)) + ' à recevoir ou reçus' },
      { k: 'per', val: 'mois', l: 'Ce mois-ci', icon: 'receipt', n: mois.length, s: enEuros(ttc(mois)) },
    ],
    selects: [{ k: 'fo', lab: 'Fournisseur', opts: [['', 'Tous']].concat(M.fours.map(x => [x.id, x.nom])) }, lxPeriode],
    filtres: [{ k: 'fo', test: (x, v) => achat(x).four === v }, { k: 'per', test: (x, v) => dansLaPeriode(x.at, v) }],
    cols: [
      { k: 'num', h: 'Numéro', sort: x => x.num, cell: x => lxDoc(x.num, '', `<span>${fd(x.at)}</span>`) },
      { k: 'achat', h: 'Facture d’achat', sort: x => achat(x).num || '', cell: x => esc(achat(x).num || '—') },
      { k: 'four', h: 'Fournisseur', sort: x => nomFour(M, achat(x).four), cell: x => esc(nomFour(M, achat(x).four)) },
      { k: 'numF', h: 'N° avoir fournisseur', opt: 1, sort: x => x.numF, cell: x => `<span class="lx-ref">${esc(x.numF)}</span>` },
      { k: 'ttc', h: 'TTC', c: 'r', desc: 1, sort: x => x.ttc, cell: x => `<b>${enEuros(x.ttc)}</b>` },
      { k: 'motif', h: 'Motif', sort: x => x.motif, cell: x => esc(x.motif) },
      { k: 'src', h: 'Source', opt: 1, off: 1, sort: x => x.src, cell: x => SRC_ACHAT[x.src] },
      { k: 'par', h: 'Émis par', opt: 1, off: 1, sort: x => x.par, cell: x => esc(x.par) },
    ],
    ouvrir: x => RM('avf', { x: x.id }), nom: x => x.num, somme: x => x.ttc,
    vide: { icon: 'refund', h: 'Aucun avoir fournisseur', hf: 'Aucun avoir fournisseur ne correspond', p: 'Un avoir fournisseur s’émet depuis la facture d’achat qu’il corrige.' },
    prop: LX_PROP('les compteurs qui filtrent, les filtres « Fournisseur » et « Période » et le total de la sélection'),
  };
  return fiPage('Avoirs fournisseur', lxPage(o, r));
}

/* ------------------------------------------------------------------ Clôtures de caisse (ClotureResource) */
function pgClotures(d, g, D, M, r) {
  const Z = cloturesDe(d, g, M).reverse(), cl = M.clotJour.includes(TODAY), mois = Z.filter(z => dansLaPeriode(z.jour, 'mois')), auto = Z.filter(z => !z.par);
  const o = {
    id: 'clotures', titre: 'Clôtures de caisse', rows: Z, ph: 'Numéro, journée, personne…', phLab: 'Rechercher une clôture',
    texte: z => [z.num, fd(z.jour), z.par || 'automatique'].join(' '),
    tuiles: [
      { ro: 1, l: 'Aujourd’hui', icon: cl ? 'lock' : 'cash', n: cl ? 'Clôturée' : 'Ouverte', s: cl ? 'La caisse rouvre demain' : 'Clôture automatique planifiée à minuit', cls: cl ? '' : '' },
      { l: 'Clôtures', icon: 'calc', n: Z.length, s: Z.length ? 'Dernière : ' + fd(Z[0].jour) : 'Aucune clôture' },
      { k: 'per', val: 'mois', l: 'Ce mois-ci', icon: 'receipt', n: enEuros(mois.reduce((s, z) => s + z.ttc, 0)), s: plur(mois.length, 'journée clôturée', 'journées clôturées') },
      { k: 'mode', val: 'auto', l: 'Clôtures automatiques', icon: 'lock', n: auto.length, s: 'Faites à minuit, sans personne' },
    ],
    selects: [{ k: 'mode', lab: 'Clôturée', opts: [['', 'Toutes'], ['main', 'Par une personne'], ['auto', 'Automatiquement']] }, lxPeriode],
    filtres: [{ k: 'mode', test: (z, v) => (v === 'auto' ? !z.par : !!z.par) }, { k: 'per', test: (z, v) => dansLaPeriode(z.jour, v) }],
    cols: [
      { k: 'num', h: 'Numéro', sort: z => z.num, cell: z => lxDoc(z.num, '', '') },
      { k: 'jour', h: 'Journée', desc: 1, sort: z => z.jour, cell: z => fd(z.jour) },
      { k: 'ventes', h: 'Ventes', c: 'r', desc: 1, sort: z => z.tk.n + z.fa.n, cell: z => [z.tk.n ? plur(z.tk.n, 'ticket', 'tickets') : '', z.fa.n ? plur(z.fa.n, 'facture', 'factures') : ''].filter(Boolean).join(' · ') || '—' },
      { k: 'av', h: 'Avoirs', c: 'r', desc: 1, sort: z => z.av.n, cell: z => (z.av.n ? z.av.n : lxPh('0')) },
      { k: 'ttc', h: 'Total TTC', c: 'r', desc: 1, sort: z => z.ttc, cell: z => `<b>${enEuros(z.ttc)}</b>` },
      { k: 'enc', h: 'Encaissé', c: 'r', desc: 1, opt: 1, sort: z => z.encT, cell: z => enEuros(z.encT) },
      { k: 'par', h: 'Clôturée par', sort: z => z.par || '', cell: z => (z.par ? esc(z.par) : lxTag('Automatique, à minuit', 'part')) },
      { k: 'le', h: 'Clôturée le', opt: 1, off: 1, sort: z => z.le, cell: z => dhm(z.le) },
    ],
    tri: 'jour', sens: 'desc',
    ouvrir: z => RM('clotures', { x: z.id }), nom: z => z.num, somme: z => z.ttc,
    vide: { icon: 'calc', h: 'Aucune clôture', hf: 'Aucune clôture ne correspond', p: 'Chaque journée de vente se clôture : par une personne autorisée, ou automatiquement à minuit.' },
    prop: LX_PROP('les compteurs qui filtrent, les filtres « Clôturée » et « Période », le détail des ventes et le total de la sélection'),
  };
  return fiPage('Clôtures de caisse', lxPage(o, r), { acts: D.cloture && !cl ? fiBtn('Clôturer la journée', 'zclot', {}, { icon: 'lock' }) : '' });
}

/* ------------------------------------------------------------------ E-reporting : les totaux journaliers des ventes aux particuliers */
function pgEreports(d, g, D, M, r) {
  const E = ereportsDe(d, g, M).reverse(), som = (L, k) => L.reduce((s, x) => s + x[k], 0), mois = E.filter(x => dansLaPeriode(x.jour, 'mois'));
  const o = {
    id: 'ereporting', titre: 'E-reporting', rows: E, ph: 'Journée, numéro…', phLab: 'Rechercher une journée',
    texte: x => [x.num, fd(x.jour)].join(' '),
    tuiles: [
      { l: 'Journées préparées', icon: 'send', n: E.length, s: 'Aperçus, pas encore transmis' },
      { k: 'per', val: 'mois', l: 'Ce mois-ci', icon: 'receipt', n: enEuros(som(mois, 'ht')), s: 'de base HT · ' + enEuros(som(mois, 'tva')) + ' de TVA' },
      { ro: 1, l: 'TVA déclarée', icon: 'calc', n: enEuros(som(E, 'tva')), s: 'sur ' + enEuros(som(E, 'ht')) + ' de base HT' },
    ],
    selects: [lxPeriode],
    filtres: [{ k: 'per', test: (x, v) => dansLaPeriode(x.jour, v) }],
    cols: [
      { k: 'jour', h: 'Journée', desc: 1, sort: x => x.jour, cell: x => `<b>${fd(x.jour)}</b>` },
      { k: 'num', h: 'Numéro', sort: x => x.num, cell: x => `<span class="lx-ref">${esc(x.num)}</span>` },
      { k: 'ht', h: 'Base HT déclarée', c: 'r', desc: 1, sort: x => x.ht, cell: x => enEuros(x.ht) },
      { k: 'tva', h: 'TVA déclarée', c: 'r', desc: 1, sort: x => x.tva, cell: x => enEuros(x.tva) },
      { k: 'st', h: 'Statut', cell: () => fiBadge('Aperçu, non transmis', 'gray') },
    ],
    tri: 'jour', sens: 'desc',
    ouvrir: x => RM('ereporting', { x: x.id }), nom: x => 'l’aperçu du ' + fd(x.jour), somme: x => x.ht, sommeLab: 'Base HT',
    vide: { icon: 'send', h: 'Aucune journée à déclarer', hf: 'Aucune journée ne correspond', p: 'Chaque nuit, les ventes aux particuliers de la veille sont totalisées par taux.' },
    prop: LX_PROP('les compteurs, le filtre « Période », le tri et le total de la sélection'),
  };
  return fiPage('E-reporting', `<div class="fi-banner info">${hi('info', 20)}<div>Les totaux journaliers des ventes aux particuliers, préparés chaque nuit pour la plateforme agréée. Ils ne sont <b>pas encore transmis</b> : la transmission s’ouvrira avec la plateforme, à l’étape 2.</div></div>` + `<div class="pg-mt">${lxPage(o, r)}</div>`);
}
