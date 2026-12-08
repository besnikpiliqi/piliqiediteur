'use strict';
/* ==================================================================
   Clients de l’établissement (ClientResource de PILIQI) : liste, fiche, création, modification.
   Les champs, les règles, les messages et les droits sont ceux de PILIQI. La présentation
   est proposée : compteurs qui filtrent, colonnes « À encaisser » et « Dernier achat »,
   fiche en onglets avec l'activité du client, contrôles en direct, aperçu sur la facture,
   doublon signalé.
   ================================================================== */
const TVA_UE = ['AT', 'BE', 'BG', 'CY', 'CZ', 'DE', 'DK', 'EE', 'EL', 'ES', 'FI', 'FR', 'HR', 'HU', 'IE', 'IT', 'LT', 'LU', 'LV', 'MT', 'NL', 'PL', 'PT', 'RO', 'SE', 'SI', 'SK', 'XI'];
const PAYS_FRANCE = ['FR', 'GP', 'MQ', 'GF', 'RE', 'YT', 'BL', 'MF', 'PM'];
const clTva = s => String(s || '').replace(/[\s.\-]+/g, '').toUpperCase();
const clEnFrance = p => PAYS_FRANCE.includes(String(p || '').trim().toUpperCase());
const clVerifiable = c => !!c && c.type === 'pro' && TVA_UE.includes(clTva(c.numtva).slice(0, 2));
/* « Clients : modifier » : ni le vendeur, ni le cabinet ; un client archivé se restaure avant de se modifier */
const clPeutModifier = (D, c) => !!(D && !D.cab && (D.prop || D.resp || D.admin) && (!c || !c.arch));
const clPeutArchiver = D => !!(D && !D.cab && D.archive);
const clPeutVendre = D => !!(D && !D.cab && D.vente);
const CL_MSG = {
  propre: 'Ce SIREN est celui de votre propre entreprise : une opération entre établissements d’une même société n’est pas une vente.',
  propreTva: 'Ce n° de TVA est celui de votre propre entreprise : une opération entre établissements d’une même société n’est pas une vente.',
  tva: 'Le n° de TVA commence par les deux lettres du pays (FR...), suivies de 2 à 13 chiffres ou lettres ; les espaces, points et tirets ne comptent pas.',
  frOui: 'Son adresse est en France : il y est établi, et son SIREN l’identifie.',
  frNon: 'Cochez pour une entreprise étrangère qui a un établissement en France : son SIREN remplace alors son n° de TVA ou un autre identifiant.',
  archive: 'Client archivé : il n’est plus proposé pour une nouvelle vente. Restaurez-le depuis la liste des clients archivés pour le modifier.',
  vies: 'Le service de la Commission européenne qui dit si un n° de TVA de l’Union est valide. Chaque vérification est conservée comme preuve.',
};
const CL_MODES = ['virement', 'cheque', 'especes', 'carte_bancaire', 'prelevement'];
const clSirenFmt = s => String(s || '').replace(/^(\d{3})(\d{3})(\d{3})$/, '$1 $2 $3');
const clQuand = at => at ? fd(at.slice(0, 10)) + (at.length > 10 ? ' à ' + at.slice(11, 16) : '') : '';
const clJours = iso => Math.round((new Date(TODAY + 'T12:00:00') - new Date(iso.slice(0, 10) + 'T12:00:00')) / 864e5);

/* l'avatar : deux initiales, une teinte tirée du nom, lisible en thème clair comme sombre */
const CL_TEINTES = ['#4F46E5', '#0891B2', '#DB2777', '#D97706', '#059669', '#7C3AED', '#DC2626', '#2563EB'];
function clInitiales(nom) {
  const m = String(nom || '?').replace(/\(.*?\)/g, ' ').replace(/\b(SAS|SASU|SARL|SRL|SA|EURL|SCI|SNC)\b/g, ' ').trim().split(/[\s\-']+/).filter(Boolean);
  return ((m[0] || '?')[0] + (m[1] ? m[1][0] : (m[0] || '').slice(1, 2))).toUpperCase();
}
function clAvatar(c, s = 36) {
  const h = [...(c.nom || '')].reduce((a, ch) => a + ch.charCodeAt(0), 0) % CL_TEINTES.length;
  return `<span class="cx-av" style="--h:${CL_TEINTES[h]};--s:${s}px" aria-hidden="true">${esc(clInitiales(c.nom))}</span>`;
}
const clTypeTag = c => c.type === 'pro' ? '<span class="cx-tag pro">Professionnel</span>' : '<span class="cx-tag part">Particulier</span>';
const clIdent = c => c.type !== 'pro' ? '' : c.siret ? 'SIRET ' + esc(c.siret) : c.siren ? 'SIREN ' + esc(clSirenFmt(c.siren)) : c.numtva ? esc(clTva(c.numtva)) : c.autreid ? esc(c.autreid) : '';

/* les ventes de chaque client, lues une fois : facturé, à encaisser, en retard, dernier achat */
function chiffresDesClients(M) {
  const R = new Map(), z = id => { let o = R.get(id); if (!o) R.set(id, o = { ca: 0, nf: 0, du: 0, nDu: 0, retard: 0, nRet: 0, dernier: null }); return o; };
  M.docs.forEach(x => {
    if (x.cl == null || x.st === 'brouillon') return;
    const o = z(x.cl), e = etatFact(M, x);
    o.nf++; if (x.at >= '2027-01-01') o.ca += x.ttc;
    if (e.reste > 0) { o.du += e.reste; o.nDu++; }
    if (e.st === 'retard') { o.retard += e.reste; o.nRet++; }
    if (!o.dernier || x.at > o.dernier) o.dernier = x.at;
  });
  return id => R.get(id) || z(id);
}

/* ------------------------------------------------------------------ la liste */
let clRech = '', clFlash = null;
const clSel = new Set();
const clCols = { contact: true, du: true, solde: true, dernier: true, cree: false };
const CL_COLS = [['contact', 'Contact'], ['du', 'À encaisser'], ['solde', 'Solde créditeur'], ['dernier', 'Dernier achat'], ['cree', 'Créé le']];

function clientsDeLaListe(M, r, ch) {
  const q = pnorm(clRech.trim());
  let L = M.clients.filter(c => r.arch === 'seul' ? c.arch : r.arch === 'avec' ? true : !c.arch);
  if (q) L = L.filter(c => pnorm([c.nom, c.siren, c.siret, c.numtva, clTva(c.numtva), c.email, c.tel, c.ville, c.cp].filter(Boolean).join(' ')).includes(q));
  const base = L;
  if (r.f) L = L.filter(c => c.type === r.f);
  if (r.vue === 'du') L = L.filter(c => ch(c.id).du > 0);
  if (r.vue === 'retard') L = L.filter(c => ch(c.id).retard > 0);
  if (r.vue === 'credit') L = L.filter(c => soldeCrediteur(M, c.id) > 0);
  const tri = r.tri || 'nom', s = r.sens === 'desc' ? -1 : 1;
  const cle = { nom: c => pnorm(c.nom), du: c => ch(c.id).du, solde: c => soldeCrediteur(M, c.id), dernier: c => ch(c.id).dernier || '', cree: c => c.cree || '' }[tri] || (c => pnorm(c.nom));
  L = L.slice().sort((a, b) => { const x = cle(a), y = cle(b); return (x < y ? -1 : x > y ? 1 : pnorm(a.nom).localeCompare(pnorm(b.nom))) * s; });
  return { base, L };
}
function pgClients(d, g, D, M, r) {
  const ch = chiffresDesClients(M), actifs = M.clients.filter(c => !c.arch);
  const tot = actifs.reduce((o, c) => { const x = ch(c.id), s = soldeCrediteur(M, c.id); o.du += x.du; if (x.du > 0) o.nDu++; o.ret += x.retard; o.nRet += x.nRet; if (x.retard > 0) o.cRet++; o.cred += s; if (s > 0) o.nCred++; return o; }, { du: 0, nDu: 0, ret: 0, nRet: 0, cRet: 0, cred: 0, nCred: 0 });
  const nPro = actifs.filter(c => c.type === 'pro').length;
  const tuile = (vue, cls, icon, k, v, s) => `<button type="button" class="cx-tile ${cls}${(r.vue || '') === vue ? ' on' : ''}" data-a="clf" data-k="vue" data-v="${vue}" aria-pressed="${(r.vue || '') === vue}"><span class="k"><span class="ic">${hi(icon, 18)}</span>${k}</span><span class="v">${v}</span><span class="s">${s}</span></button>`;
  let h = `<div class="cx-tiles">${tuile('', '', 'users', 'Clients', actifs.length, nPro + ' professionnel' + (nPro > 1 ? 's' : '') + ' · ' + (actifs.length - nPro) + ' particulier' + (actifs.length - nPro > 1 ? 's' : ''))}${tuile('du', '', 'banknotes', 'À encaisser', enEuros(tot.du), tot.nDu ? tot.nDu + ' client' + (tot.nDu > 1 ? 's' : '') + ' ont une facture ouverte' : 'Toutes les factures sont réglées')}${tuile('retard', tot.ret ? 'bad' : '', 'warn', 'En retard', enEuros(tot.ret), tot.nRet ? tot.nRet + ' facture' + (tot.nRet > 1 ? 's' : '') + ' échue' + (tot.nRet > 1 ? 's' : '') + ' · ' + tot.cRet + ' client' + (tot.cRet > 1 ? 's' : '') : 'Aucune facture échue')}${tuile('credit', tot.cred ? 'warn' : '', 'refund', 'Crédit d’avoir', enEuros(tot.cred), tot.nCred ? 'S’impute sur leur prochaine facture' : 'Aucun crédit en attente')}</div>`;
  h += `<section class="cx-panel" id="cx-clients">${clBarre(M, r)}<div id="cx-liste">${clTableau(d, g, D, M, r)}</div></section>`;
  h += fiProp('<b>Proposé</b> : les compteurs qui filtrent, les colonnes « À encaisser » et « Dernier achat », la fiche en onglets et l’alerte de doublon n’existent pas encore dans PILIQI. Les champs, les contrôles, les messages et les droits sont ceux de PILIQI ; le client comptoir des ventes anonymes n’apparaît pas ici, comme dans PILIQI.');
  return fiPage('Clients', h, { bc: [['Clients', null], ['Liste', null]], acts: peutCreerUnClient(D) ? fiBtn('Nouveau client', 'clnew', {}, { icon: 'plus' }) : '' });
}
function clBarre(M, r) {
  const B = M.clients.filter(c => r.arch === 'seul' ? c.arch : r.arch === 'avec' ? true : !c.arch), n = t => B.filter(c => !t || c.type === t).length;
  const seg = (v, l) => `<button type="button" class="${(r.f || '') === v ? 'on' : ''}" data-a="clf" data-k="f" data-v="${v}" aria-pressed="${(r.f || '') === v}">${l}<span class="n">${n(v)}</span></button>`;
  const vues = { du: 'À encaisser', retard: 'En retard', credit: 'Avec un crédit d’avoir' };
  return `<div class="cx-tb"><div class="cx-seg" role="group" aria-label="Type">${seg('', 'Tous')}${seg('part', 'Particuliers')}${seg('pro', 'Professionnels')}</div>
    ${r.vue && vues[r.vue] ? `<span class="cx-chip">${vues[r.vue]}<button type="button" data-a="clf" data-k="vue" data-v="" aria-label="Retirer le filtre ${vues[r.vue]}">${hi('x', 14)}</button></span>` : ''}
    <label class="cx-lab">Archivés<select class="cx-sel" data-c="clarchf" aria-label="Archivés"><option value="">Sans les archivés</option><option value="avec"${r.arch === 'avec' ? ' selected' : ''}>Avec les archivés</option><option value="seul"${r.arch === 'seul' ? ' selected' : ''}>Seulement les archivés</option></select></label>
    <label class="cx-srch">${hi('search', 18)}<input type="search" value="${esc(clRech)}" placeholder="Nom, SIREN, n° de TVA, e-mail, téléphone, ville…" aria-label="Rechercher un client" data-i="clq" autocomplete="off"></label>
    <button type="button" class="fi-btn gray sm" data-a="clcols" aria-haspopup="true">${hi('funnel', 18)}Colonnes</button></div>`;
}
function clTableau(d, g, D, M, r) {
  const ch = chiffresDesClients(M), { L } = clientsDeLaListe(M, r, ch), bulk = clPeutArchiver(D);
  [...clSel].forEach(id => { if (!L.some(c => c.id === id)) clSel.delete(id); });
  if (!L.length) {
    const filtre = clRech || r.f || r.vue || r.arch;
    return `<div class="cx-empty"><span class="ico">${hi('users', 24)}</span><h3>${filtre ? 'Aucun client ne correspond' : 'Aucun client'}</h3><p>${filtre ? 'Changez la recherche ou les filtres.' : 'Créez votre premier client : il sera proposé dans la caisse, les devis et les factures.'}</p>${filtre ? fiBtn('Effacer la recherche et les filtres', 'clvide', {}, { c: 'gray', sz: 'sm' }) : peutCreerUnClient(D) ? fiBtn('Nouveau client', 'clnew', {}, { icon: 'plus', sz: 'sm' }) : ''}</div>`;
  }
  const per = +r.n || 25, pages = Math.max(1, Math.ceil(L.length / per)), p = Math.min(Math.max(1, +r.p || 1), pages), vus = L.slice((p - 1) * per, p * per);
  const th = (k, l, cls = '') => { const on = (r.tri || 'nom') === k, desc = on && r.sens === 'desc'; return `<th class="${cls}" aria-sort="${on ? (desc ? 'descending' : 'ascending') : 'none'}"><button type="button" class="${on ? 'on' : ''}" data-a="cltri" data-k="${k}">${l}<span aria-hidden="true">${on ? (desc ? '↓' : '↑') : '↕'}</span></button></th>`; };
  const tousCoches = vus.length && vus.every(c => clSel.has(c.id));
  let h = '';
  if (bulk && clSel.size) h += `<div class="cx-bulk"><b>${clSel.size} client${clSel.size > 1 ? 's' : ''} sélectionné${clSel.size > 1 ? 's' : ''}</b>${clSel.size < L.length ? `<button type="button" class="fi-lk" data-a="clselall">Sélectionner les ${L.length}</button>` : ''}<button type="button" class="fi-lk gray" data-a="clselnone">Désélectionner</button><span class="sp"></span>${fiBtn('Archiver', 'clbarch', {}, { c: 'gray', sz: 'sm', icon: 'archive' })}</div>`;
  h += `<div class="cx-tw"><table class="cx-t"><thead><tr>${bulk ? `<th class="cx-ck"><input type="checkbox" data-c="clselp" aria-label="Sélectionner les clients de la page"${tousCoches ? ' checked' : ''}></th>` : ''}${th('nom', 'Client')}${clCols.contact ? '<th>Contact</th>' : ''}${clCols.du ? th('du', 'À encaisser', 'r') : ''}${clCols.solde ? th('solde', 'Solde créditeur', 'r') : ''}${clCols.dernier ? th('dernier', 'Dernier achat') : ''}${clCols.cree ? th('cree', 'Créé le') : ''}<th><span class="sr">Actions</span></th></tr></thead><tbody>`;
  h += vus.map(c => {
    const x = ch(c.id), s = soldeCrediteur(M, c.id), fiche = esc(RM('clients', { x: c.id })), id = clIdent(c);
    return `<tr class="${clSel.has(c.id) ? 'on' : ''}${c.arch ? ' arch' : ''}${clFlash === c.id ? ' flash' : ''}" data-id="${c.id}">${bulk ? `<td class="cx-ck"><input type="checkbox" data-c="clsel" data-id="${c.id}" aria-label="Sélectionner ${esc(c.nom)}"${clSel.has(c.id) ? ' checked' : ''}></td>` : ''}
      <td><div class="cx-who">${clAvatar(c)}<div style="min-width:0"><button type="button" class="cx-nm" data-a="go" data-r="${fiche}">${esc(c.nom)}</button><div class="cx-sub">${clTypeTag(c)}${c.arch ? '<span class="cx-tag arch">Archivé</span>' : ''}${id ? `<span>${id}</span>` : ''}${c.ville ? `<span>${esc(c.ville)}${c.pays && !clEnFrance(c.pays) ? ' · ' + esc(c.pays) : ''}</span>` : ''}</div></div></div></td>
      ${clCols.contact ? `<td class="cx-ct">${c.email ? `<a href="mailto:${esc(c.email)}">${esc(c.email)}</a>` : '<span class="cx-ph">Sans e-mail</span>'}<small>${esc(c.tel || '—')}</small></td>` : ''}
      ${clCols.du ? `<td class="r">${x.du ? `<b>${enEuros(x.du)}</b>${x.retard ? `<small class="bad">dont ${enEuros(x.retard)} en retard</small>` : `<small>${x.nDu} facture${x.nDu > 1 ? 's' : ''}</small>`}` : '<span class="cx-ph">—</span>'}</td>` : ''}
      ${clCols.solde ? `<td class="r">${s ? `<span class="cx-tag warn">${enEuros(s)}</span>` : '<span class="cx-ph">0,00 €</span>'}</td>` : ''}
      ${clCols.dernier ? `<td>${x.dernier ? fd(x.dernier) + `<small>${clJours(x.dernier) === 0 ? 'aujourd’hui' : 'il y a ' + clJours(x.dernier) + ' j'}</small>` : '<span class="cx-ph">Aucun achat</span>'}</td>` : ''}
      ${clCols.cree ? `<td>${fd(c.cree)}</td>` : ''}
      <td><div class="cx-ra"><button type="button" class="cx-ib" data-a="go" data-r="${fiche}" title="Voir" aria-label="Voir ${esc(c.nom)}">${hi('eye', 18)}</button>${clPeutModifier(D, c) ? `<button type="button" class="cx-ib" data-a="go" data-r="${esc(RM('clients', { x: c.id, e: 1 }))}" title="Modifier" aria-label="Modifier ${esc(c.nom)}">${hi('pencil', 18)}</button>` : ''}${clGestes(D, c).length ? `<button type="button" class="cx-ib" data-a="clmenu" data-id="${c.id}" title="Autres actions" aria-label="Autres actions pour ${esc(c.nom)}" aria-haspopup="true">⋯</button>` : ''}</div></td></tr>`;
  }).join('');
  h += `</tbody></table></div><div class="cx-ft"><span>Affichage de ${(p - 1) * per + 1} à ${(p - 1) * per + vus.length} sur ${L.length} résultat${L.length > 1 ? 's' : ''}</span><span class="sp"></span>${pages > 1 ? `<span class="cx-pg">${p > 1 ? `<button type="button" data-a="clpage" data-p="${p - 1}">Précédent</button>` : ''}${Array.from({ length: pages }, (_, i) => `<button type="button" class="${i + 1 === p ? 'on' : ''}" data-a="clpage" data-p="${i + 1}"${i + 1 === p ? ' aria-current="page"' : ''}>${i + 1}</button>`).join('')}${p < pages ? `<button type="button" data-a="clpage" data-p="${p + 1}">Suivant</button>` : ''}</span>` : ''}<label class="cx-lab">Par page<select class="cx-sel" data-c="clper" aria-label="Par page">${[10, 25, 50].map(n => `<option${n === per ? ' selected' : ''}>${n}</option>`).join('')}</select></label></div>`;
  return h;
}
/* les gestes du menu « ⋯ » d'un client, selon les droits */
function clGestes(D, c) {
  const L = [];
  if (!c.arch && clPeutVendre(D)) L.push(['clvente', 'Nouvelle facture', 'doc', { id: c.id, k: 'facture' }], ['clvente', 'Nouveau devis', 'doc-text', { id: c.id, k: 'devis' }]);
  if (clVerifiable(c) && clPeutModifier(D, c)) L.push(['clvies', 'Vérifier sur VIES', 'shield', { id: c.id }]);
  if (clPeutArchiver(D)) L.push(['clarch', c.arch ? 'Restaurer' : 'Archiver', c.arch ? 'uturn' : 'archive', { id: c.id }, c.arch ? '' : 'danger']);
  return L;
}
function clOuvrirMenu(el, L) {
  openPop(`<div class="cx-menu" role="menu">${L.map(([a, l, icon, data, c]) => `<button type="button" role="menuitem" class="${c || ''}" data-a="${a}" ${dataAttrs(data)}>${hi(icon, 18)}${l}</button>`).join('')}</div>`, el, 'cx-popm');
  const p = $('#pop'), r = el.getBoundingClientRect(); p.style.width = '240px'; p.style.left = Math.max(12, Math.min(window.innerWidth - 252, r.right - 240)) + 'px';
}
A.clmenu = ecrit('transition.md', (ds, el) => { const { M, d, g } = ctxEtab(), c = M.clients.find(x => x.id === ds.id); if (c) clOuvrirMenu(el, clGestes(droitsEtab(d, g), c)); });
A.clcols = affichage((ds, el) => {
  openPop(`<div class="cx-menu"><p class="cx-mh">Colonnes affichées</p>${CL_COLS.map(([k, l]) => `<label class="fi-chk"><input type="checkbox" data-c="clcol" data-k="${k}"${clCols[k] ? ' checked' : ''}><span>${l}</span></label>`).join('')}</div>`, el, 'cx-popm');
  const p = $('#pop'), r = el.getBoundingClientRect(); p.style.width = '240px'; p.style.left = Math.max(12, Math.min(window.innerWidth - 252, r.right - 240)) + 'px';
});
CH.clcol = ecrit('transition.md', el => { clCols[el.dataset.k] = el.checked; clMajListe(); });
const clRoute = o => { const r = Object.assign({}, route(), o); Object.keys(o).forEach(k => { if (o[k] === '' || o[k] == null) delete r[k]; }); return r; };
A.clf = affichage(ds => { clSel.clear(); go(clRoute({ [ds.k]: ds.v, p: '' })); });
A.cltri = affichage(ds => { const r = route(), on = (r.tri || 'nom') === ds.k; go(clRoute({ tri: ds.k, sens: on && r.sens !== 'desc' ? 'desc' : '', p: '' })); });
A.clpage = affichage(ds => go(clRoute({ p: ds.p })));
CH.clper = affichage(el => go(clRoute({ n: el.value, p: '' })));
CH.clarchf = affichage(el => { clSel.clear(); go(clRoute({ arch: el.value, p: '' })); });
A.clvide = affichage(() => { clRech = ''; clSel.clear(); go(clRoute({ f: '', vue: '', arch: '', p: '' })); });
/* la recherche ne redessine que le tableau : le champ garde le curseur */
function clMajListe() { const box = document.getElementById('cx-liste'); if (!box) return render(); const { M, d, g, r } = ctxEtab(); box.innerHTML = clTableau(d, g, droitsEtab(d, g), M, r); }
I.clq = ecrit('transition.md', el => { clRech = el.value; clMajListe(); });
CH.clsel = ecrit('transition.md', el => { if (el.checked) clSel.add(el.dataset.id); else clSel.delete(el.dataset.id); clMajListe(); });
CH.clselp = ecrit('transition.md', el => { const box = document.getElementById('cx-liste'); box.querySelectorAll('input[data-c="clsel"]').forEach(x => { if (el.checked) clSel.add(x.dataset.id); else clSel.delete(x.dataset.id); }); clMajListe(); });
A.clselall = ecrit('transition.md', () => { const { M, r } = ctxEtab(); clientsDeLaListe(M, r, chiffresDesClients(M)).L.forEach(c => clSel.add(c.id)); clMajListe(); });
A.clselnone = ecrit('transition.md', () => { clSel.clear(); clMajListe(); });
A.clbarch = ecrit('transition.md', () => {
  const { M } = ctxEtab(), L = M.clients.filter(c => clSel.has(c.id));
  if (!L.length) return;
  fiConfirm({ f: 'clbarch', h: 'Archiver les clients sélectionnés', icon: 'h-archive', ic: 'danger', sc: 'danger', submit: 'Archiver', body: `<p class="fi-desc">Ils ne seront plus proposés pour un nouveau document, restent lisibles sur les anciens, et se restaurent depuis la liste des archivés.</p><p class="fi-desc">${L.map(c => esc(c.nom)).join(', ')}.</p>` });
});
F.clbarch = ecrit('transition.md', () => {
  const { M, d, g } = ctxEtab(); if (!clPeutArchiver(droitsEtab(d, g))) return fiRefuse('Vous ne pouvez pas les archiver.');
  M.clients.forEach(c => { if (clSel.has(c.id)) c.arch = true; });
  clSel.clear(); closeModal(); render(); fiNotify('Archivés');
});

/* ------------------------------------------------------------------ la fiche (ViewClient), en onglets */
function pgClient(d, g, D, M, r) {
  if (r.x === 'new') return peutCreerUnClient(D) ? pgClientForm(d, g, D, M, null) : fi403();
  const c = M.clients.find(x => x.id === r.x);
  if (!c) return fiPage('Client', fiSec('', '<p>Ce client n’existe pas dans cet établissement.</p>'), { bc: [['Clients', JSON.parse(RM('clients'))], ['Introuvable', null]] });
  /* un client archivé ne se modifie pas : sa fiche s'affiche, avec le bandeau et « Restaurer » */
  if (r.e && !c.arch) return clPeutModifier(D, c) ? pgClientForm(d, g, D, M, c) : fi403();
  const x = chiffresDesClients(M)(c.id), s = soldeCrediteur(M, c.id), vies = clVerifiable(c) || (c.vies && c.vies.length);
  const docs = { factures: M.docs.filter(y => y.cl === c.id && voitLeDoc(D, y)), devis: M.devis.filter(y => y.cl === c.id), avoirs: M.avoirs.filter(y => y.cl === c.id), paiements: M.pays.filter(y => y.cl === c.id) };
  const nDocs = docs.factures.length + docs.devis.length + docs.avoirs.length + docs.paiements.length;
  const onglet = ['syn', 'fiche', 'docs', 'vies'].includes(r.s) && (r.s !== 'vies' || vies) ? r.s : 'syn';
  const acts = [];
  if (!c.arch && clPeutVendre(D)) acts.push(fiBtn('Nouvelle facture', 'clvente', { id: c.id, k: 'facture' }, { icon: 'plus' }), fiBtn('Nouveau devis', 'clvente', { id: c.id, k: 'devis' }, { c: 'gray' }));
  if (clPeutModifier(D, c)) acts.push(fiBtn('Modifier', 'go', { r: RM('clients', { x: c.id, e: 1 }) }, { c: 'gray', icon: 'pencil' }));
  const autres = clGestes(D, c).filter(([a]) => a !== 'clvente');
  if (autres.length) acts.push(`<button type="button" class="fi-btn gray" data-a="clmenu2" data-id="${c.id}" aria-haspopup="true" aria-label="Autres actions">⋯</button>`);
  const meta = [clTypeTag(c), c.arch ? '<span class="cx-tag arch">Archivé</span>' : '', c.type === 'pro' && c.siren ? 'SIREN ' + esc(clSirenFmt(c.siren)) : '', c.type === 'pro' && c.numtva ? 'TVA ' + esc(clTva(c.numtva)) : '', c.ville ? esc(c.ville) + (c.pays && !clEnFrance(c.pays) ? ' · ' + esc(c.pays) : '') : '', c.cree ? 'Client depuis le ' + fd(c.cree) : ''].filter(Boolean);
  let h = `<div class="cx-hero">${clAvatar(c, 56)}<div class="tt"><nav class="fi-bc" aria-label="Fil d’Ariane"><button data-a="go" data-r="${esc(RM('clients'))}">Clients</button>${hi('chev', 16)}<span>Afficher</span></nav><h1>${esc(c.nom)}</h1><div class="cx-meta">${meta.map(m => `<span>${m}</span>`).join('')}</div></div><div class="acts">${acts.join('')}</div></div>`;
  if (c.arch) h += `<div class="cx-ban">${hi('archive', 20)}<div>${CL_MSG.archive}</div>${clPeutArchiver(D) ? fiBtn('Restaurer', 'clarch', { id: c.id }, { c: 'gray', sz: 'sm' }) : ''}</div>`;
  const t = (k, l, v, sub, cls = '') => `<div class="cx-tile ro ${cls}"><span class="k">${l}</span><span class="v">${v}</span><span class="s">${sub}</span></div>`;
  h += `<div class="cx-tiles">${t('ca', 'Facturé en 2027', enEuros(x.ca), x.nf + ' facture' + (x.nf > 1 ? 's' : '') + ' émise' + (x.nf > 1 ? 's' : ''))}${t('du', 'À encaisser', enEuros(x.du), x.retard ? `<span class="bad">dont ${enEuros(x.retard)} en retard</span>` : x.du ? x.nDu + ' facture' + (x.nDu > 1 ? 's' : '') + ' ouverte' + (x.nDu > 1 ? 's' : '') : 'Tout est réglé', x.retard ? 'bad' : '')}${t('cred', 'Crédit d’avoir', enEuros(s), s ? 'S’impute sur sa prochaine facture' : 'Aucun crédit en attente', s ? 'warn' : '')}${t('der', 'Dernier achat', x.dernier ? fd(x.dernier) : '—', x.dernier ? (clJours(x.dernier) === 0 ? 'Aujourd’hui' : 'Il y a ' + clJours(x.dernier) + ' jours') : 'Aucune facture pour l’instant')}</div>`;
  const tab = (k, l, n) => `<button type="button" role="tab" aria-selected="${onglet === k}" class="${onglet === k ? 'on' : ''}" data-a="go" data-r="${esc(RM('clients', { x: c.id, s: k }))}">${l}${n != null ? `<span class="n">${n}</span>` : ''}</button>`;
  h += `<div class="cx-tabs" role="tablist">${tab('syn', 'Synthèse')}${tab('fiche', 'Fiche')}${tab('docs', 'Documents', nDocs)}${vies ? tab('vies', 'VIES', (c.vies || []).length) : ''}</div>`;
  h += onglet === 'fiche' ? clOngletFiche(M, D, c) : onglet === 'docs' ? clOngletDocs(M, c, docs, r) : onglet === 'vies' ? clSectionVies(D, c) : clOngletSynthese(M, D, c, docs);
  return `<div class="cx-page">${h}</div>`;
}
A.clmenu2 = ecrit('transition.md', (ds, el) => { const { M, d, g } = ctxEtab(), c = M.clients.find(x => x.id === ds.id); if (c) clOuvrirMenu(el, clGestes(droitsEtab(d, g), c).filter(([a]) => a !== 'clvente')); });
function clCarte(h, body, o = {}) { return `<section class="cx-card${o.cls ? ' ' + o.cls : ''}"><header>${o.icon ? `<span class="ic">${hi(o.icon, 18)}</span>` : ''}<h2>${h}</h2>${o.acts ? `<span class="sp"></span>${o.acts}` : ''}</header><div class="cx-cb">${body}</div></section>`; }
function clDl(items, cols = 1) { return `<dl class="cx-dl" style="--cols:${cols}">${items.filter(Boolean).map(([l, v, full]) => `<div${full ? ' class="full"' : ''}><dt>${l}</dt><dd>${v == null || v === '' ? '<span class="cx-ph">—</span>' : v}</dd></div>`).join('')}</dl>`; }
const clAdresse = c => [c.adr, c.comp, [c.cp, c.ville].filter(Boolean).join(' ')].filter(x => x && String(x).trim()).map(esc).join('<br>');
function clOngletSynthese(M, D, c, docs) {
  const ouvertes = docs.factures.filter(y => y.st !== 'brouillon' && etatFact(M, y).reste > 0).sort((a, b) => (a.ech || a.at).localeCompare(b.ech || b.at));
  const du = ouvertes.length ? `<ul class="cx-due">${ouvertes.map(y => { const e = etatFact(M, y), ret = e.st === 'retard'; return `<li><span class="cx-dot ${ret ? 'bad' : ''}">${hi(ret ? 'warn' : 'doc', 16)}</span><div class="tt"><button type="button" class="fi-lk" data-a="go" data-r="${esc(RM('factures', { x: y.id }))}">${esc(y.num)}</button><small>Émise le ${fd(y.at)}${y.ech ? ' · échéance ' + fd(y.ech) : ''}${ret ? ` · <b class="bad">${clJours(y.ech)} j de retard</b>` : ''}</small></div><b class="m">${enEuros(e.reste)}</b>${ret && !D.cab ? fiBtn('Relancer', 'frel', { id: y.id }, { c: 'gray', sz: 'sm', icon: 'bell' }) : fiBadge(...ST_FACT[e.st])}</li>`; }).join('')}</ul>` : `<p class="cx-vide">${hi('ok', 20)}Rien à encaisser : toutes ses factures sont réglées.</p>`;
  const ev = [];
  docs.factures.filter(y => y.st !== 'brouillon').forEach(y => ev.push({ at: y.at, h: y.h, icon: 'doc', t: (y.ty === 'ticket' ? 'Ticket ' : 'Facture ') + esc(y.num), m: y.ttc, b: badgeFact(M, y), r: RM('factures', { x: y.id }) }));
  docs.devis.forEach(y => ev.push({ at: y.at || y.cree, icon: 'doc-text', t: 'Devis ' + esc(y.num || 'brouillon'), m: y.ttc, b: fiBadge(...ST_DEVIS[etatDevis(y)]), r: RM('devis', { x: y.id }) }));
  docs.avoirs.forEach(y => ev.push({ at: y.at, icon: 'refund', t: 'Avoir ' + esc(y.num || ''), m: -y.ttc, b: '', r: RM('avoirs', { x: y.id }) }));
  docs.paiements.forEach(y => ev.push({ at: y.at, icon: 'banknotes', t: 'Paiement ' + esc((MODES_PAIEMENT[y.mode] || [y.mode])[0].toLowerCase()), m: y.m, b: '<span class="cx-tag ok">Reçu</span>', r: RM('paiements', { x: y.id }), ok: 1 }));
  ev.sort((a, b) => (b.at + (b.h || '')).localeCompare(a.at + (a.h || '')));
  const act = ev.length ? `<ul class="cx-tl">${ev.slice(0, 8).map(e => `<li><span class="cx-dot ${e.ok ? 'ok' : ''}">${hi(e.icon, 16)}</span><div class="tt"><button type="button" class="fi-lk gray" data-a="go" data-r="${esc(e.r)}">${e.t}</button><small>${fd(e.at)}</small></div><span class="m">${enEuros(e.m)}</span>${e.b}</li>`).join('')}</ul>${ev.length > 8 ? `<p class="cx-plus"><button type="button" class="fi-lk" data-a="go" data-r="${esc(RM('clients', { x: c.id, s: 'docs' }))}">Voir les ${ev.length} opérations</button></p>` : ''}` : `<p class="cx-vide">${hi('info', 20)}Aucune opération : ses factures, devis, avoirs et paiements apparaîtront ici.</p>`;
  const coord = clDl([['E-mail', c.email ? `<a href="mailto:${esc(c.email)}">${esc(c.email)}</a>` : null], ['Téléphone', c.tel ? esc(c.tel) : null], ['Adresse', clAdresse(c) || null], ['Pays', esc(c.pays || 'FR')]]);
  const pay = clDl([['Délai de paiement', c.delai == null ? 'Délai par défaut de l’établissement (' + (M.params.delai || 30) + ' jours)' : c.delai + ' jours'], ['Mode de paiement préféré', MODES_PAIEMENT[c.mode] ? MODES_PAIEMENT[c.mode][0] : null]]);
  const ids = c.type === 'pro' ? clCarte('Identifiants', clDl([['Établi en France', clEnFrance(c.pays) || c.fr ? 'Oui' : 'Non'], ['SIREN', c.siren ? esc(clSirenFmt(c.siren)) : null], ['SIRET', c.siret ? esc(c.siret) : null], ['N° TVA intracommunautaire', c.numtva ? esc(clTva(c.numtva)) + (c.vies && c.vies.length ? ' ' + (c.vies[c.vies.length - 1].valide ? '<span class="cx-tag ok">Valide sur VIES</span>' : '<span class="cx-tag bad">Inconnu de VIES</span>') : '') : null], !clEnFrance(c.pays) && !c.fr ? ['Autre identifiant', c.autreid ? esc(c.autreid) : null] : null]), { icon: 'id' }) : '';
  return `<div class="cx-cols"><div class="cx-colm">${clCarte('À encaisser', du, { icon: 'banknotes' })}${clCarte('Activité récente', act, { icon: 'clipboard' })}</div><div class="cx-cols2">${clCarte('Coordonnées', coord, { icon: 'mail' })}${ids}${clCarte('Paiement', pay, { icon: 'card' })}${c.notes ? clCarte('Notes', `<p class="cx-notes">${esc(c.notes)}</p>`, { icon: 'pencil' }) : ''}</div></div>`;
}
function clOngletFiche(M, D, c) {
  const pro = c.type === 'pro';
  let h = clCarte('Identité', clDl([['Nom', esc(c.nom), 1], ['Type de client', c.type === 'pro' ? 'Professionnel' : 'Particulier'], ['Pays', esc(c.pays || 'FR')], pro ? ['Établi en France', clEnFrance(c.pays) || c.fr ? 'Oui' : 'Non'] : null, pro ? ['SIREN', c.siren ? esc(clSirenFmt(c.siren)) : null] : null, pro ? ['SIRET', c.siret ? esc(c.siret) : null] : null, pro ? ['N° TVA intracommunautaire', c.numtva ? esc(clTva(c.numtva)) : null] : null, pro && !clEnFrance(c.pays) && !c.fr ? ['Autre identifiant (entreprise étrangère)', c.autreid ? esc(c.autreid) : null] : null], 2), { icon: 'user', acts: clPeutModifier(D, c) ? fiBtn('Modifier', 'go', { r: RM('clients', { x: c.id, e: 1 }) }, { c: 'gray', sz: 'sm', icon: 'pencil' }) : '' });
  h += clCarte('Coordonnées', clDl([['Adresse', c.adr ? esc(c.adr) : null, 1], ['Complément d’adresse', c.comp ? esc(c.comp) : null, 1], ['Code postal', c.cp ? esc(c.cp) : null], ['Ville', c.ville ? esc(c.ville) : null], ['Téléphone', c.tel ? esc(c.tel) : null], ['E-mail', c.email ? esc(c.email) : null]], 2), { icon: 'mail' });
  h += clCarte('Paiement et notes', clDl([['Délai de paiement (jours)', c.delai == null ? `<span class="cx-ph">Vide : délai par défaut de l’établissement (${M.params.delai || 30} jours)</span>` : String(c.delai)], ['Mode de paiement préféré', MODES_PAIEMENT[c.mode] ? MODES_PAIEMENT[c.mode][0] : null], ['Notes', c.notes ? esc(c.notes) : null, 1]], 2), { icon: 'card' });
  if (clVerifiable(c) || (c.vies && c.vies.length)) h += clSectionVies(D, c);
  return `<div class="cx-stack">${h}</div>`;
}
function clOngletDocs(M, c, docs, r) {
  const k = ['factures', 'devis', 'avoirs', 'paiements'].includes(r.k) ? r.k : 'factures';
  const seg = (v, l) => `<button type="button" class="${k === v ? 'on' : ''}" data-a="go" data-r="${esc(RM('clients', { x: c.id, s: 'docs', k: v }))}" aria-pressed="${k === v}">${l}<span class="n">${docs[v].length}</span></button>`;
  const L = docs[k].slice().sort((a, b) => ((b.at || b.cree || '') + (b.h || '')).localeCompare((a.at || a.cree || '') + (a.h || '')));
  const voir = (t, id) => `<button type="button" class="cx-ib" data-a="go" data-r="${esc(RM(t, { x: id }))}" title="Voir" aria-label="Voir">${hi('eye', 18)}</button>`;
  const T = {
    factures: [['Numéro', 'Statut', 'Émise le', 'Échéance', 'TTC|r', 'Restant dû|r', ''], y => { const e = etatFact(M, y); return [y.num ? esc(y.num) : '<span class="cx-ph">Brouillon</span>', badgeFact(M, y), y.st === 'brouillon' ? '—' : fd(y.at), y.ech ? fd(y.ech) : '—', enEuros(y.ttc), e.reste ? `<b>${enEuros(e.reste)}</b>` : enEuros(0), voir('factures', y.id)]; }],
    devis: [['Numéro', 'Statut', 'Créé le', 'Valide jusqu’au', 'TTC|r', ''], y => [y.num ? esc(y.num) : '<span class="cx-ph">Brouillon</span>', fiBadge(...ST_DEVIS[etatDevis(y)]), fd(y.cree), y.val ? fd(y.val) : '—', enEuros(y.ttc), voir('devis', y.id)]],
    avoirs: [['Numéro', 'Émis le', 'TTC|r', 'Imputé|r', 'Reste à imputer|r', ''], y => { const imp = (y.al || []).reduce((s, a) => s + a.m, 0); return [esc(y.num || '—'), fd(y.at), enEuros(y.ttc), enEuros(imp), y.ttc - imp ? `<span class="cx-tag warn">${enEuros(y.ttc - imp)}</span>` : enEuros(0), voir('avoirs', y.id)]; }],
    paiements: [['Date', 'Mode', 'Référence', 'Montant|r', ''], y => [fd(y.at), esc((MODES_PAIEMENT[y.mode] || [y.mode])[0]), esc(y.ref || '—'), `<b>${enEuros(y.m)}</b>`, voir('paiements', y.id)]],
  }[k];
  const tete = T[0].map(x => { const [l, cl] = x.split('|'); return `<th class="${cl || ''}">${l || '<span class="sr">Voir</span>'}</th>`; }).join('');
  const corps = L.length ? L.map(y => `<tr>${T[1](y).map((v, i) => `<td class="${(T[0][i].split('|')[1]) || ''}">${v}</td>`).join('')}</tr>`).join('') : `<tr><td colspan="${T[0].length}" class="cx-vide-t">Aucun document de ce type pour ce client.</td></tr>`;
  return `<section class="cx-panel"><div class="cx-tb"><div class="cx-seg" role="group" aria-label="Documents">${seg('factures', 'Factures')}${seg('devis', 'Devis')}${seg('avoirs', 'Avoirs')}${seg('paiements', 'Paiements')}</div></div><div class="cx-tw"><table class="cx-t"><thead><tr>${tete}</tr></thead><tbody>${corps}</tbody></table></div></section>`;
}
/* les vérifications VIES : ce que dit la dernière pour son n° actuel, puis toutes, de la plus récente à la plus ancienne */
function clSectionVies(D, c) {
  const num = clTva(c.numtva), L = (c.vies || []).slice().reverse(), der = L.find(v => v.num === num);
  const phrase = der ? `Le n° ${esc(num)} est <b>${der.valide ? 'valide sur VIES' : 'inconnu de VIES'}</b> selon la consultation ${esc(der.ref)} du ${clQuand(der.at)}.` : num ? `Le n° ${esc(num)} n’a pas encore été vérifié sur VIES.` : 'Ce client n’a plus de n° de TVA.';
  const tb = L.length ? `<div class="cx-tw"><table class="cx-t"><thead><tr><th>Date</th><th>N° de TVA</th><th>Résultat</th><th>N° de consultation</th><th>Nom renvoyé</th></tr></thead><tbody>${L.map(v => `<tr><td>${clQuand(v.at)}</td><td>${esc(v.num)}</td><td>${v.valide ? '<span class="cx-tag ok">Valide</span>' : '<span class="cx-tag bad">Inconnu</span>'}</td><td>${esc(v.ref || '—')}</td><td>${esc(v.nom || '—')}</td></tr>`).join('')}</tbody></table></div>` : '';
  const btn = clVerifiable(c) && clPeutModifier(D, c) ? fiBtn('Vérifier sur VIES', 'clvies', { id: c.id }, { c: 'gray', sz: 'sm', icon: 'shield' }) : '';
  return clCarte('Vérifications VIES', `<p class="cx-desc">${CL_MSG.vies}</p><p class="cx-vies ${der ? (der.valide ? 'ok' : 'bad') : ''}">${hi(der ? (der.valide ? 'ok' : 'warn') : 'info', 20)}<span>${phrase}</span></p>${tb}`, { icon: 'shield', acts: btn });
}

/* ------------------------------------------------------------------ créer et modifier (CreateClient, EditClient) */
let clForm = null;
const CL_CHAMPS = ['nom', 'type', 'pays', 'fr', 'siren', 'siret', 'numtva', 'autreid', 'adr', 'comp', 'cp', 'ville', 'tel', 'email', 'delai', 'mode', 'notes'];
const CL_SECTIONS = [['cx-s1', 'Identité', ['nom', 'type', 'pays', 'fr', 'siren', 'siret', 'numtva', 'autreid']], ['cx-s2', 'Coordonnées', ['adr', 'comp', 'cp', 'ville', 'tel', 'email']], ['cx-s3', 'Paiement et notes', ['delai', 'mode', 'notes']]];
function clValeursDe(c) {
  if (!c) return { nom: '', type: 'part', pays: 'FR', fr: true, siren: '', siret: '', numtva: '', autreid: '', adr: '', comp: '', cp: '', ville: '', tel: '', email: '', delai: '', mode: '', notes: '' };
  return { nom: c.nom || '', type: c.type || 'part', pays: c.pays || 'FR', fr: clEnFrance(c.pays) || c.fr !== false, siren: c.siren || '', siret: c.siret || '', numtva: c.numtva || '', autreid: c.autreid || '', adr: c.adr || '', comp: c.comp || '', cp: c.cp || '', ville: c.ville || '', tel: c.tel || '', email: c.email || '', delai: c.delai == null ? '' : String(c.delai), mode: c.mode || '', notes: c.notes || '' };
}
/* les règles de ClientResource : mêmes champs, mêmes messages */
function clErreurs(v, d) {
  const E = {}, t = s => String(s == null ? '' : s).trim();
  const nom = t(v.nom), pays = t(v.pays), pro = v.type === 'pro', paysFr = clEnFrance(pays), etabli = paysFr || !!v.fr;
  const propre = String((DOS[d] && DOS[d].siren) || '').replace(/\D/g, '');
  if (!nom) E.nom = 'Le champ nom est obligatoire.'; else if (nom.length > 150) E.nom = 'Le champ nom ne doit pas dépasser 150 caractères.';
  if (!pays) E.pays = 'Le champ pays est obligatoire.'; else if (!/^[A-Za-z]{2}$/.test(pays)) E.pays = 'Le code du pays compte deux lettres : FR, BE, CH...';
  if (pro) {
    const siren = t(v.siren), siret = t(v.siret), tva = clTva(v.numtva);
    if (siren && !/^\d{9}$/.test(siren)) E.siren = 'Le SIREN compte 9 chiffres, sans espace.';
    else if (etabli && !siren && !siret) E.siren = 'Le SIREN (ou le SIRET) est obligatoire pour un client professionnel établi en France.';
    else if (siren && siren === propre) E.siren = CL_MSG.propre;
    if (siret && !/^\d{14}$/.test(siret)) E.siret = 'Le SIRET compte 14 chiffres, sans espace.';
    else if (siret && siren && !siret.startsWith(siren)) E.siret = 'Le SIRET commence par les 9 chiffres du SIREN.';
    else if (siret && siret.slice(0, 9) === propre) E.siret = CL_MSG.propre;
    if (tva && !/^[A-Z]{2}[0-9A-Z]{2,13}$/.test(tva)) E.numtva = CL_MSG.tva;
    else if (tva && propre && tva.startsWith('FR') && tva.slice(4) === propre) E.numtva = CL_MSG.propreTva;
    if (!etabli && !tva && !t(v.autreid)) E.autreid = 'Indiquez le n° de TVA ou un autre identifiant de ce client établi hors de France.';
  }
  const email = t(v.email);
  if (email && !/^[^@\s"(),:;<>[\]\\]+@[^@\s"(),:;<>[\]\\]+\.[^@\s"(),:;<>[\]\\]+$/.test(email)) E.email = 'Cette adresse e-mail n’est pas valide.';
  const delai = t(v.delai);
  if (delai) { if (!/^-?\d+$/.test(delai)) E.delai = 'Le champ délai de paiement (jours) doit être un nombre entier.'; else if (+delai < 0) E.delai = 'Le champ délai de paiement (jours) doit être supérieur ou égal à 0.'; else if (+delai > 365) E.delai = 'Le champ délai de paiement (jours) doit être inférieur ou égal à 365.'; }
  return E;
}
/* un client qui existe peut-être déjà : même SIREN, même n° de TVA, même e-mail ou même nom */
function clDoublon(M, v, selfId) {
  const nom = pnorm(String(v.nom || '').trim()), siren = String(v.siren || '').trim(), tva = clTva(v.numtva), email = String(v.email || '').trim().toLowerCase(), pro = v.type === 'pro';
  for (const c of M.clients) {
    if (c.id === selfId) continue;
    if (pro && siren && c.siren === siren) return [c, 'même SIREN'];
    if (pro && tva && clTva(c.numtva) === tva) return [c, 'même n° de TVA'];
    if (email && (c.email || '').toLowerCase() === email) return [c, 'même e-mail'];
    if (nom && pnorm(c.nom) === nom) return [c, 'même nom'];
  }
  return null;
}
function pgClientForm(d, g, D, M, c) {
  const k = c ? c.id : 'new';
  if (!clForm || clForm.k !== k) clForm = { k, v: clValeursDe(c), vu: new Set(), tente: false };
  const v = clForm.v, nouveau = !c, pro = v.type === 'pro', etabli = clEnFrance(v.pays) || !!v.fr, hPro = pro ? '' : ' hidden', hEtr = pro && !etabli ? '' : ' hidden';
  const champ = (n, lab, o = {}) => `<div class="cx-f${o.full ? ' full' : ''}"${o.attr || ''}><label class="lb" for="cx-${n}">${lab}${o.req ? ` <span class="req"${o.reqAttr || ''}>*</span>` : ''}</label><span class="fi-in"><input id="cx-${n}" name="${n}" value="${esc(v[n])}"${o.max ? ` maxlength="${o.max}"` : ''}${o.mode ? ` inputmode="${o.mode}"` : ''}${o.type ? ` type="${o.type}"` : ''}${o.ph ? ` placeholder="${esc(o.ph)}"` : ''}${o.up ? ' style="text-transform:uppercase"' : ''}${o.mono ? ' class="mono"' : ''} autocomplete="off" data-i="clfv" data-c="clchk"></span>${o.help ? `<span class="hp">${o.help}</span>` : ''}<span class="er" data-er="${n}" role="alert"></span></div>`;
  const type = `<fieldset class="cx-f full"><legend class="lb">Type de client <span class="req">*</span></legend><div class="cx-types">${[['part', 'Particulier', 'Nom, téléphone et e-mail suffisent.'], ['pro', 'Professionnel', 'Ses identifiants et son adresse dès la création.']].map(([val, l, s]) => `<label class="cx-type${v.type === val ? ' on' : ''}"><input type="radio" name="type" value="${val}"${v.type === val ? ' checked' : ''} data-c="clchk"><span><b>${l}</b><small>${s}</small></span></label>`).join('')}</div></fieldset>`;
  const fr = `<div class="cx-f" data-pro${hPro}><span class="lb" id="cx-fr-lb">Établi en France</span><label class="fi-tg"><input type="checkbox" name="fr" value="1" aria-labelledby="cx-fr-lb" data-c="clchk"><span class="sw" aria-hidden="true"></span><span id="cx-fr-oui"></span></label><span class="hp" id="cx-fr-hp"></span></div>`;
  const s1 = champ('nom', 'Nom', { req: 1, full: 1, max: 150 }) + type + champ('pays', 'Pays', { req: 1, max: 2, up: 1, help: 'Code du pays à deux lettres : FR, BE, CH...' }) + fr
    + champ('siren', 'SIREN', { req: 1, reqAttr: ' data-req="siren"', max: 9, mode: 'numeric', mono: 1, attr: ' data-pro' + hPro, help: '9 chiffres, sans espace. Ou un SIRET à la place.' })
    + champ('siret', 'SIRET', { max: 14, mode: 'numeric', mono: 1, attr: ' data-pro' + hPro })
    + champ('numtva', 'N° TVA intracommunautaire', { max: 20, mono: 1, attr: ' data-pro' + hPro, help: 'Saisi avec ou sans séparateurs : il s’enregistre sans eux.' })
    + champ('autreid', 'Autre identifiant (entreprise étrangère)', { req: 1, max: 50, attr: ' data-pro data-etr' + hEtr });
  const s2 = champ('adr', 'Adresse', { full: 1, max: 255 }) + champ('comp', 'Complément d’adresse', { full: 1, max: 255, ph: 'Bâtiment, étage…' }) + champ('cp', 'Code postal', { max: 10 }) + champ('ville', 'Ville', { max: 100 }) + champ('tel', 'Téléphone', { max: 30, type: 'tel' }) + champ('email', 'E-mail', { max: 150, type: 'email', help: 'Ses factures et ses relances partent à cette adresse.' });
  const s3 = champ('delai', 'Délai de paiement (jours)', { mode: 'numeric', help: 'Vide : délai par défaut de l’établissement (Paramètres > Factures et devis).' })
    + `<div class="cx-f"><label class="lb" for="cx-mode">Mode de paiement préféré</label><span class="fi-in"><select id="cx-mode" name="mode" data-c="clchk"><option value="">Sélectionnez une option</option>${CL_MODES.map(m => `<option value="${m}"${v.mode === m ? ' selected' : ''}>${MODES_PAIEMENT[m][0]}</option>`).join('')}</select></span><span class="er" data-er="mode" role="alert"></span></div>`
    + `<div class="cx-f full"><label class="lb" for="cx-notes">Notes</label><span class="fi-in"><textarea id="cx-notes" name="notes" rows="3" data-i="clfv" data-c="clchk">${esc(v.notes)}</textarea></span><span class="er" data-er="notes" role="alert"></span></div>`;
  const sec = (i, h, body) => `<section class="cx-card cx-fsec" id="${CL_SECTIONS[i][0]}"><header><span class="num">${i + 1}</span><h2>${h}</h2></header><div class="cx-sb">${body}</div></section>`;
  const vies = c && (clVerifiable(c) || (c.vies && c.vies.length)) ? clSectionVies(D, c) : '';
  const boutons = nouveau
    ? `<button type="submit" class="fi-btn">Créer</button><button type="button" class="fi-btn gray" data-a="clencore">Créer &amp; Ajouter un autre</button><button type="button" class="fi-btn gray cx-ghost" data-a="clann">Annuler</button>`
    : `<button type="submit" class="fi-btn">Sauvegarder les modifications</button><button type="button" class="fi-btn gray cx-ghost" data-a="clann" data-id="${c.id}">Annuler</button>`;
  const aside = `<aside class="cx-fside"><section class="cx-card"><div class="cx-cb"><nav class="cx-som" id="cx-som" aria-label="Sections du formulaire"></nav><div class="cx-btns">${boutons}</div></div></section>
    <section class="cx-card cx-apercu"><header><span class="ic">${hi('doc', 18)}</span><h2>Sur vos factures et devis</h2></header><div class="cx-cb"><div class="cx-pap" id="cx-apercu"></div><p class="cx-desc">Le bloc du client, tel qu’il s’imprime.</p></div></section>
    <section class="cx-card cx-help"><header><span class="ic">${hi('shield', 18)}</span><h2>Ce que PILIQI contrôle</h2></header><div class="cx-cb"><ul><li>Établi en France : un SIREN, ou un SIRET qui commence par lui.</li><li>Établi ailleurs : un n° de TVA ou un autre identifiant.</li><li>Ni le SIREN, ni le SIRET, ni le n° de TVA de votre propre entreprise.</li><li>Le format seul : aucune clé de contrôle n’est calculée.</li></ul></div></section></aside>`;
  const head = nouveau ? '' : `<div class="cx-hero sm">${clAvatar(c, 44)}<div class="tt"><nav class="fi-bc" aria-label="Fil d’Ariane"><button data-a="go" data-r="${esc(RM('clients'))}">Clients</button>${hi('chev', 16)}<button data-a="go" data-r="${esc(RM('clients', { x: c.id }))}">${esc(c.nom)}</button>${hi('chev', 16)}<span>Modifier</span></nav><h1>Modifier ${esc(c.nom)}</h1></div><div class="acts">${clVerifiable(c) ? fiBtn('Vérifier sur VIES', 'clvies', { id: c.id, edit: 1 }, { c: 'gray', icon: 'shield' }) : ''}${clPeutArchiver(D) ? fiBtn('Archiver', 'clarch', { id: c.id, edit: 1 }, { c: 'danger', icon: 'archive' }) : ''}</div></div>`;
  const form = `<form data-f="clsave" class="cx-form" novalidate>${fx.hid('id', c ? c.id : '')}${fx.hid('ensuite', '')}<div class="cx-fgrid"><div class="cx-fmain"><div id="cx-doublon" aria-live="polite"></div>${sec(0, 'Identité', s1)}${sec(1, 'Coordonnées', s2)}${sec(2, 'Paiement et notes', s3)}${vies}</div>${aside}</div></form>`;
  setTimeout(clAppliquer, 0);
  return nouveau ? fiPage('Créer Client', form, { bc: [['Clients', JSON.parse(RM('clients'))], ['Créer', null]] }) : `<div class="cx-page">${head}${form}</div>`;
}
/* l'état du formulaire à l'écran : champs visibles, interrupteur, erreurs, sommaire, aperçu, doublon */
function clAppliquer() {
  const f = document.querySelector('form[data-f="clsave"]'); if (!f || !clForm) return;
  const { M, d } = ctxEtab(), v = clForm.v, pro = v.type === 'pro', paysFr = clEnFrance(v.pays), etabli = paysFr || !!v.fr;
  f.querySelectorAll('[data-pro]').forEach(el => { el.hidden = !pro; });
  f.querySelectorAll('[data-etr]').forEach(el => { el.hidden = !(pro && !etabli); });
  const t = f.elements.fr; if (t) { t.disabled = paysFr; t.checked = etabli; }
  const oui = document.getElementById('cx-fr-oui'); if (oui) oui.textContent = etabli ? 'Oui' : 'Non';
  const hp = document.getElementById('cx-fr-hp'); if (hp) hp.textContent = paysFr ? CL_MSG.frOui : CL_MSG.frNon;
  const rq = f.querySelector('[data-req="siren"]'); if (rq) rq.hidden = !(etabli && !String(v.siret || '').trim());
  f.querySelectorAll('.cx-type').forEach(l => l.classList.toggle('on', l.querySelector('input').checked));
  const E = clErreurs(v, d), montre = k => clForm.tente || clForm.vu.has(k);
  f.querySelectorAll('[data-er]').forEach(s => {
    const k = s.dataset.er, m = montre(k) && E[k] ? E[k] : '', box = s.parentElement.querySelector('.fi-in'), inp = f.elements[k];
    s.textContent = m; if (box) box.classList.toggle('bad', !!m); if (inp && inp.setAttribute) inp.setAttribute('aria-invalid', m ? 'true' : 'false');
  });
  const som = document.getElementById('cx-som');
  if (som) som.innerHTML = CL_SECTIONS.map(([id, l, ks], i) => { const n = ks.filter(k => montre(k) && E[k]).length; return `<button type="button" data-a="clsom" data-id="${id}"><span class="num">${i + 1}</span>${l}${n ? `<span class="e">${n} erreur${n > 1 ? 's' : ''}</span>` : ''}</button>`; }).join('');
  const ap = document.getElementById('cx-apercu');
  if (ap) {
    const L = [`<b>${esc(String(v.nom || '').trim() || 'Nom du client')}</b>`];
    [v.adr, v.comp, [v.cp, v.ville].filter(x => String(x || '').trim()).join(' ')].forEach(x => { if (String(x || '').trim()) L.push(esc(x)); });
    if (v.pays && !paysFr) L.push(esc(String(v.pays).toUpperCase()));
    if (pro && String(v.siret || '').trim()) L.push('SIRET ' + esc(v.siret)); else if (pro && String(v.siren || '').trim()) L.push('SIREN ' + esc(clSirenFmt(String(v.siren).trim())));
    if (pro && clTva(v.numtva)) L.push('N° TVA ' + esc(clTva(v.numtva)));
    if (pro && !etabli && !clTva(v.numtva) && String(v.autreid || '').trim()) L.push('Identifiant ' + esc(v.autreid));
    ap.innerHTML = L.join('<br>');
  }
  const db = document.getElementById('cx-doublon');
  if (db) { const x = clDoublon(M, v, clForm.k === 'new' ? null : clForm.k); db.innerHTML = x ? `<div class="cx-dbl">${hi('warn', 20)}<div><b>Ce client existe peut-être déjà</b> : ${esc(x[0].nom)}${x[0].arch ? ' (archivé)' : ''}, ${x[1]}. Vérifiez avant de créer un doublon.</div><button type="button" class="fi-lk" data-a="go" data-r="${esc(RM('clients', { x: x[0].id }))}">Ouvrir sa fiche</button></div>` : ''; }
}
function clLire(el) {
  const n = el.name; if (!n || !clForm || !CL_CHAMPS.includes(n)) return null;
  if (n === 'type') { if (!el.checked) return null; clForm.v.type = el.value; clForm.v.fr = clEnFrance(clForm.v.pays); }
  else if (n === 'fr') clForm.v.fr = el.checked;
  else { clForm.v[n] = el.value; if (n === 'pays') clForm.v.fr = clEnFrance(el.value); }
  return n;
}
/* en tapant : la valeur est gardée ; une erreur déjà affichée disparaît dès que le champ est juste */
I.clfv = ecrit('transition.md', el => { if (clLire(el)) clAppliquer(); });
/* en quittant le champ : il est contrôlé */
CH.clchk = ecrit('transition.md', el => { const n = clLire(el); if (!n) return; clForm.vu.add(n); if (n === 'type' || n === 'pays' || n === 'fr') ['siren', 'siret', 'autreid'].forEach(k => clForm.vu.delete(k)); clAppliquer(); });
A.clsom = affichage(ds => { const s = document.getElementById(ds.id); if (s) s.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
A.clencore = ecrit('transition.md', () => { const f = document.querySelector('form[data-f="clsave"]'); if (!f) return; f.elements.ensuite.value = '1'; f.requestSubmit(); });
A.clann = affichage(ds => { clForm = null; go(JSON.parse(ds.id ? RM('clients', { x: ds.id }) : RM('clients'))); });
F.clsave = ecrit('transition.md', (fd, f) => {
  const { M, d, g } = ctxEtab(), D = droitsEtab(d, g), id = fval(fd, 'id'), c = id ? M.clients.find(x => x.id === id) : null, encore = fval(fd, 'ensuite') === '1';
  f.elements.ensuite.value = '';
  if (c ? !clPeutModifier(D, c) : !peutCreerUnClient(D)) return fiRefuse(c && c.arch ? 'Ce client est archivé : restaurez-le avant de le modifier.' : 'Votre compte ne peut pas faire cela.');
  [...f.elements].forEach(el => clLire(el));
  const v = clForm.v, E = clErreurs(v, d);
  if (Object.keys(E).length) {
    clForm.tente = true; clAppliquer();
    const k = CL_CHAMPS.find(n => E[n]), el = f.elements[k]; if (el && el.focus) { el.focus(); if (el.scrollIntoView) el.scrollIntoView({ block: 'center' }); }
    return;
  }
  const t = s => String(s == null ? '' : s).trim(), pro = v.type === 'pro', etabli = clEnFrance(v.pays) || !!v.fr;
  const o = { nom: t(v.nom), type: pro ? 'pro' : 'part', pays: t(v.pays).toUpperCase(), fr: pro ? etabli : true, siren: pro ? (t(v.siren) || (t(v.siret) ? t(v.siret).slice(0, 9) : null)) : null, siret: pro ? t(v.siret) || null : null, numtva: pro ? clTva(v.numtva) || '' : '', autreid: pro && !etabli ? t(v.autreid) : '', adr: t(v.adr), comp: t(v.comp), cp: t(v.cp), ville: t(v.ville), tel: t(v.tel), email: t(v.email), delai: t(v.delai) === '' ? null : +t(v.delai), mode: v.mode || '', notes: t(v.notes) };
  if (c) { Object.assign(c, o); clForm = null; clFlash = c.id; go(JSON.parse(RM('clients'))); fiNotify('Sauvegardé'); return; }
  const n = Object.assign({ id: 'cl' + uid('n'), cree: TODAY, arch: false, vies: [] }, o);
  M.clients.push(n); clForm = null; fiNotify('Créé');
  if (encore) { render(); setTimeout(() => { const x = document.getElementById('cx-nom'); if (x) x.focus(); }, 30); return; }
  clFlash = n.id; go(JSON.parse(RM('clients')));
});

/* ------------------------------------------------------------------ gestes */
A.clnew = ecrit('transition.md', ds => {
  const { d, g } = ctxEtab(); if (!peutCreerUnClient(droitsEtab(d, g))) return fiRefuse('Créer un client demande l’autorisation « Clients : créer ».');
  /* à la caisse, la création rapide (creationRapideSchema) dans une fenêtre ; ailleurs, la page « Créer Client » */
  if (ds.from === 'caisse') return fiModal({ f: 'clnew', h: 'Nouveau client', w: 'w3', submit: 'Créer', hid: { from: 'caisse' }, body: champsCreationRapide({}).replace(/data-c="pvcltype"/g, 'data-c="clrtype"') });
  clForm = null; go(JSON.parse(RM('clients', { x: 'new' })));
});
CH.clrtype = affichage(el => { const f = el.form, v = {}; ['nom', 'pays', 'siren', 'siret', 'numtva', 'autreid', 'adr', 'comp', 'cp', 'ville', 'tel', 'email'].forEach(k => { if (f.elements[k]) v[k] = f.elements[k].value; }); const t = f.querySelector('input[name="type"]:checked'); v.type = t ? t.value : 'part'; const body = f.querySelector('.fi-grid'); if (body) body.outerHTML = champsCreationRapide(v).replace(/data-c="pvcltype"/g, 'data-c="clrtype"'); });
/* la création rapide, à la caisse comme dans un devis ou une facture : les règles de la fiche, la première erreur en notification */
function clCreationRapide(f) {
  const { M, d } = ctxEtab(), type = fval(f, 'type') || 'part', pays = (fval(f, 'pays') || 'FR').toUpperCase();
  const v = { nom: fval(f, 'nom'), type, pays, fr: clEnFrance(pays) || !!f.get('fr'), siren: fval(f, 'siren').replace(/\s/g, ''), siret: fval(f, 'siret').replace(/\s/g, ''), numtva: fval(f, 'numtva'), autreid: fval(f, 'autreid'), adr: fval(f, 'adr'), comp: fval(f, 'comp'), cp: fval(f, 'cp'), ville: fval(f, 'ville'), tel: fval(f, 'tel'), email: fval(f, 'email'), delai: '' };
  const E = clErreurs(v, d), k = CL_CHAMPS.find(n => E[n]);
  if (k) { fiRefuse(E[k]); return null; }
  const pro = type === 'pro', c = { id: 'cl' + uid('n'), nom: v.nom, type, pays: pro ? pays : 'FR', fr: pro ? v.fr : true, siren: pro ? (v.siren || (v.siret ? v.siret.slice(0, 9) : null)) : null, siret: pro ? v.siret || null : null, numtva: pro ? clTva(v.numtva) : '', autreid: pro && !v.fr ? v.autreid : '', email: v.email, tel: v.tel, adr: v.adr, comp: v.comp, cp: v.cp, ville: v.ville, delai: null, mode: '', notes: '', cree: TODAY, arch: false, vies: [] };
  M.clients.push(c);
  return c;
}
F.clnew = ecrit('transition.md', f => { const c = clCreationRapide(f); if (!c) return; const { M } = ctxEtab(); closeModal(); panier(M).cl = c.id; render(); fiNotify('Créé'); });
F.pvclnew = ecrit('transition.md', f => { const c = clCreationRapide(f); if (!c) return; closeModal(); avecLaVente(fval(f, 'cle'), (B, M_, D, d) => { B.cl = c.id; delete B.err.cl; ajusterLaNatureAuClient(B, M_, d); }); });
/* une facture ou un devis pour ce client : le formulaire s'ouvre avec lui */
A.clvente = ecrit('transition.md', ds => {
  closePop(); const { M, d, g } = ctxEtab(); if (!clPeutVendre(droitsEtab(d, g))) return fiRefuse('Votre compte ne peut pas créer de vente dans cet établissement.');
  const c = M.clients.find(x => x.id === ds.id); if (!c || c.arch) return;
  const kind = ds.k === 'devis' ? 'devis' : 'facture', B = etatVente(M, kind); B.cl = c.id; delete B.err.cl; ajusterLaNatureAuClient(B, M, d);
  go(JSON.parse(RM(kind === 'devis' ? 'devis' : 'factures', { x: 'new' })));
});
/* Vérifier sur VIES : c'est le n° enregistré qui se vérifie ; la vérification se conserve */
A.clvies = ecrit('transition.md', ds => {
  closePop(); const { M, d, g } = ctxEtab(), c = M.clients.find(x => x.id === ds.id); if (!c) return;
  if (!clPeutModifier(droitsEtab(d, g), c)) return fiRefuse('Vérifier sur VIES demande de pouvoir modifier ce client.');
  if (!clVerifiable(c)) return fiRefuse('VIES ne vérifie que les n° de TVA de l’Union européenne et d’Irlande du Nord.');
  if (ds.edit && clForm && clForm.k === c.id && clTva(clForm.v.numtva) !== clTva(c.numtva)) return fiNotify(`Enregistrez d’abord le n° de TVA modifié : VIES vérifie le n° enregistré sur la fiche, ${esc(clTva(c.numtva))}.`, 'warning');
  const at = stamp(), num = clTva(c.numtva);
  (c.vies = c.vies || []).push({ at, num, valide: true, ref: 'WAPIAAAAW0SEMIS' });
  render(); fiNotify(`N° de TVA ${esc(num)} valide sur VIES (consultation WAPIAAAAW0SEMIS du ${clQuand(at)}).`);
});
/* Archiver (et Restaurer) : depuis la liste, la fiche ou la page de modification */
A.clarch = ecrit('transition.md', ds => {
  closePop(); const { M } = ctxEtab(), c = M.clients.find(x => x.id === ds.id); if (!c) return;
  if (c.arch) return fiConfirm({ f: 'clarch', h: 'Restaurer client', icon: 'h-uturn', submit: 'Restaurer', hid: { id: c.id }, body: `<p class="fi-desc">${esc(c.nom)} sera de nouveau proposé pour une vente, et pourra se modifier.</p>` });
  fiConfirm({ f: 'clarch', h: 'Archiver ce client', icon: 'h-archive', ic: 'danger', sc: 'danger', submit: 'Archiver', hid: { id: c.id, edit: ds.edit || '' }, body: `<p class="fi-desc">Ce client ne sera plus proposé pour une nouvelle vente. Ses devis, factures, avoirs et paiements restent lisibles, et vous pourrez le restaurer depuis les clients archivés.</p>` });
});
F.clarch = ecrit('transition.md', f => {
  const { M, d, g } = ctxEtab(), c = M.clients.find(x => x.id === fval(f, 'id')); if (!c) return;
  if (!clPeutArchiver(droitsEtab(d, g))) return fiRefuse('Vous ne pouvez pas l’archiver.');
  c.arch = !c.arch; closeModal(); clSel.delete(c.id);
  if (c.arch && fval(f, 'edit')) { clForm = null; go(JSON.parse(RM('clients'))); } else render();
  fiNotify(c.arch ? 'Client archivé' : 'Restauré');
});
/* le cabinet consulte : il lit, trie, cherche et filtre, sans rien changer */
const GESTES_CLIENTS_LECTURE = { A: ['clf', 'cltri', 'clpage', 'clvide', 'clcols', 'clmenu', 'clmenu2'], CH: ['clarchf', 'clper', 'clcol'], I: ['clq'] };
