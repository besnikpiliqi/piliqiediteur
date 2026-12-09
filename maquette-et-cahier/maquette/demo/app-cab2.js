'use strict';
/* ===================================================================
   Espace cabinet (2/2) : écritures, comptes, TVA, contrôles, paie,
   juridique, conseil, 2035, mission, échanges
   =================================================================== */

/* ------------------------------------------------------------------ écritures */
const JRN = [['all', 'Tous les journaux'], ['VT', 'Ventes'], ['AC', 'Achats'], ['BQ', 'Banque'], ['PA', 'Paie'], ['OD', 'Opérations diverses'], ['AN', 'À-nouveaux']];
const idn = e => +String(e.id).replace(/\D/g, '') || 0;
function tEcr(d, r) {
  const j = r.j || 'all', m = r.m || 'all', q = (r.q || '').toLowerCase().trim(), n = r.n || 40;
  const L = S.E.filter(e => e.d === d && (j === 'all' || e.j === j) && (m === 'all' || e.dt.slice(5, 7) === m) &&
    (!q || (e.lib + ' ' + e.p + ' ' + e.l.map(l => l.a + ' ' + (l.t ? tiLab(d, l.t) : '')).join(' ')).toLowerCase().includes(q)))
    .sort((a, b) => b.dt.localeCompare(a.dt) || (b.at || '').localeCompare(a.at || '') || idn(b) - idn(a));
  const tot = L.reduce((s, e) => s + entryTotal(e), 0);
  const bar = `<form class="bar wrap" data-f="ecrf"><input type="hidden" name="d" value="${d}">
    <label class="fl inl"><span>Journal</span><select name="j" data-c="autosub">${JRN.map(([k, l]) => `<option value="${k}"${k === j ? ' selected' : ''}>${l}</option>`).join('')}</select></label>
    <label class="fl inl"><span>Mois</span><select name="m" data-c="autosub"><option value="all">Toute l’année 2027</option>${MOIS.map((x, i) => { const v = String(i + 1).padStart(2, '0'); return `<option value="${v}"${v === m ? ' selected' : ''}>${x}</option>`; }).join('')}</select></label>
    <label class="fl inl grow"><span>Rechercher</span><input name="q" type="search" value="${esc(r.q || '')}" placeholder="Libellé, pièce, compte, tiers…"></label>
    <button class="b q" type="submit">${ic('search', 16)}Filtrer</button><span class="sp"></span>${can('prod') ? btn(ic('plus', 16) + 'Nouvelle écriture', 'newE', { d }, 'p') : ''}</form>`;
  const rows = L.slice(0, n).map(e => `<details class="er"><summary><span class="erd">${fds(e.dt)}</span><span class="erj">${e.j}</span><span class="erl"><b>${esc(e.lib)}</b><small>${esc(e.p)} · ${esc(srcLab(e))}</small></span><span class="amt">${eur(entryTotal(e))}</span></summary>${entryLines(e)}</details>`).join('');
  return card('Écritures', bar + `<p class="muted small">${plural(L.length, 'écriture')} · ${eur(tot)} au débit${q || j !== 'all' || m !== 'all' ? ' (filtre actif)' : ''}. Cliquez sur une écriture pour voir ses lignes.</p>` +
    (rows ? `<div class="erl-list">${rows}</div>` : empty('Aucune écriture pour ce filtre', 'search')) + (L.length > n ? `<div class="acts">${goBtn('Afficher ' + Math.min(40, L.length - n) + ' de plus', Object.assign({}, r, { n: n + 40 }), 'q')}</div>` : ''));
}
CH.autosub = affichage(el => el.form.requestSubmit());
const dosOrMir = d => (S.route[S.per] || {}).v === 'mir' ? { v: 'mir' } : { v: 'dos', d };
F.ecrf = affichage(fd => go(Object.assign(dosOrMir(fd.get('d')), { t: 'ecr', j: fd.get('j'), m: fd.get('m'), q: fd.get('q') })));
function neBal(td, tc) { return td === tc && td ? `<span class="okline">${ic('check', 14)} Équilibrée : ${eur(td)}</span>` : `<span class="badline">${ic('warn', 14)} Débit ${eur(td)} · crédit ${eur(tc)} · écart ${eur(td - tc)}</span>`; }
A.newE = affichage(ds => {
  const d = ds.d, opts = Object.keys(ACC).map(a => `<option value="${a}">${a} · ${esc(ACC[a])}</option>`).join('');
  const line = i => `<div class="ne-row"><select name="a${i}" aria-label="Compte, ligne ${i + 1}"><option value="">Compte…</option>${opts}</select><input name="dd${i}" inputmode="decimal" placeholder="Débit" aria-label="Débit, ligne ${i + 1}" data-i="necalc" autocomplete="off"><input name="cc${i}" inputmode="decimal" placeholder="Crédit" aria-label="Crédit, ligne ${i + 1}" data-i="necalc" autocomplete="off"></div>`;
  openModal('Nouvelle écriture', `<form data-f="newE" id="f-newE"><input type="hidden" name="d" value="${d}">
    <div class="fgrid"><label class="fl"><span>Journal</span><select name="j"><option value="OD">Opérations diverses</option><option value="AC">Achats</option><option value="VT">Ventes</option><option value="BQ">Banque</option></select></label>
    <label class="fl"><span>Date</span><input type="date" name="dt" value="2027-11-30" min="2027-01-01" max="2027-12-31" required></label>
    <label class="fl"><span>N° de pièce</span><input name="p" value="OD-${String(S.nid).padStart(3, '0')}"></label>
    <label class="fl wide"><span>Libellé</span><input name="lib" required placeholder="Ex. : provision pour congés payés de novembre"></label></div>
    <div class="ne-h"><span>Compte</span><span>Débit</span><span>Crédit</span></div>${[0, 1, 2, 3].map(line).join('')}<div class="ne-bal">${neBal(0, 0)}</div></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-newE">Enregistrer l’écriture</button>`, 'wide');
});
I.necalc = affichage(el => { const f = el.closest('form'); let td = 0, tc = 0; for (let i = 0; i < 4; i++) { td += pc2(f.querySelector(`[name=dd${i}]`).value); tc += pc2(f.querySelector(`[name=cc${i}]`).value); } f.querySelector('.ne-bal').innerHTML = neBal(td, tc); });
F.newE = ecrit('transition.e', fd => {
  if (!can('prod')) return toast('Votre rôle ne permet pas de saisir.', 'warn');
  const d = fd.get('d'), lines = [];
  for (let i = 0; i < 4; i++) {
    const a = fd.get('a' + i), dv = pc2(fd.get('dd' + i)), cv = pc2(fd.get('cc' + i));
    if (!dv && !cv) continue;
    if (!a) return toast('Choisissez le compte de la ligne ' + (i + 1) + '.', 'warn');
    if (dv && cv) return toast('Une ligne porte soit un débit, soit un crédit.', 'warn');
    lines.push(dv ? { a, d: dv } : { a, c: cv });
  }
  const td = lines.reduce((s, l) => s + (l.d || 0), 0), tc = lines.reduce((s, l) => s + (l.c || 0), 0);
  if (lines.length < 2 || td !== tc) return toast('L’écriture doit être équilibrée : total débit = total crédit.', 'warn');
  const e = addEntry(d, fd.get('j'), fd.get('dt'), fd.get('p') || 'OD', fd.get('lib'), lines);
  logA(d, 'a saisi l’écriture « ' + e.lib + ' »'); tick(2); closeModal(); toast('Écriture enregistrée : balance, TVA et contrôles sont à jour', 'ok');
  go({ v: 'dos', d, t: 'ecr' });
});

/* ------------------------------------------------------------------ comptes */
const CL = { 1: 'Capitaux', 2: 'Immobilisations', 3: 'Stocks et en-cours', 4: 'Tiers', 5: 'Financier', 6: 'Charges', 7: 'Produits' };
function tComptes(d, r) {
  const x = r.x || 'bal';
  const h = `<div class="bar">${fchips(x, [['bal', 'Balance'], ['gl', 'Grand livre'], ['cli', 'Clients'], ['fou', 'Fournisseurs']], k => ({ v: 'dos', d, t: 'comptes', x: k }))}</div>`;
  if (x === 'gl') return h + glView(d, r.acc || '512000');
  if (x === 'cli' || x === 'fou') return h + agedView(d, x);
  return h + balView(d);
}
function balView(d) {
  const b = balances(d), accs = Object.keys(b).filter(a => b[a].d || b[a].c).sort();
  let TD = 0, TC = 0, rows = '';
  for (const k of '1234567') {
    const A_ = accs.filter(a => a[0] === k); if (!A_.length) continue;
    rows += `<tr class="grp"><td colspan="6">Classe ${k} · ${CL[k]}</td></tr>`;
    for (const a of A_) {
      const o = b[a], s = o.d - o.c; TD += o.d; TC += o.c;
      rows += `<tr><td><button class="lnk mono" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d, t: 'comptes', x: 'gl', acc: a }))}">${a}</button></td><td>${esc(accLab(a))}</td><td class="num">${eur(o.d)}</td><td class="num">${eur(o.c)}</td><td class="num">${s > 0 ? eur(s) : ''}</td><td class="num">${s < 0 ? eur(-s) : ''}</td></tr>`;
    }
  }
  return card('Balance générale au ' + fd(TODAY), `<div class="tw"><table class="t bal"><thead><tr><th>Compte</th><th>Intitulé</th><th class="num">Total débit</th><th class="num">Total crédit</th><th class="num">Solde débiteur</th><th class="num">Solde créditeur</th></tr></thead><tbody>${rows}</tbody><tfoot><tr><td colspan="2">Total</td><td class="num">${eur(TD)}</td><td class="num">${eur(TC)}</td><td colspan="2" class="num">${TD === TC ? `<span class="okline">${ic('check', 14)} Balance équilibrée</span>` : `<span class="badline">Déséquilibre de ${eur(TD - TC)}</span>`}</td></tr></tfoot></table></div>`);
}
function glView(d, acc) {
  const used = Object.keys(balances(d)).sort();
  const L = [];
  S.E.filter(e => e.d === d).sort((a, b) => a.dt.localeCompare(b.dt) || (a.s === 'an' ? -1 : b.s === 'an' ? 1 : 0)).forEach(e => e.l.forEach(l => { if (l.a === acc) L.push({ e, l }); }));
  let run = 0;
  const rows = L.map(({ e, l }) => { run += (l.d || 0) - (l.c || 0); return `<tr><td>${fds(e.dt)}</td><td>${e.j}</td><td class="mono">${esc(e.p)}</td><td>${esc(e.lib)}${l.t ? ` <span class="muted">· ${esc(tiLab(d, l.t))}</span>` : ''}</td><td class="num">${l.d ? eur(l.d) : ''}</td><td class="num">${l.c ? eur(l.c) : ''}</td><td class="num">${eur(run)}</td><td>${l.x ? chip(l.x, 'ok s') : ''}</td></tr>`; }).join('');
  return card(acc + ' · ' + esc(accLab(acc)), `<div class="bar"><label class="fl inl grow"><span>Compte</span><select data-c="glacc" data-d="${d}">${used.map(a => `<option value="${a}"${a === acc ? ' selected' : ''}>${a} · ${esc(accLab(a))}</option>`).join('')}</select></label></div>
    <div class="tw"><table class="t gl"><thead><tr><th>Date</th><th>Jnl</th><th>Pièce</th><th>Libellé</th><th class="num">Débit</th><th class="num">Crédit</th><th class="num">Solde</th><th>Lettrage</th></tr></thead><tbody>${rows || '<tr><td colspan="8">Aucun mouvement</td></tr>'}</tbody></table></div>`);
}
CH.glacc = affichage(el => go(Object.assign(dosOrMir(el.dataset.d), { t: 'comptes', x: 'gl', acc: el.value })));
function agedView(d, x) {
  const cli = x === 'cli';
  const items = cli ? openItems(d, '411000') : openItems(d, '401000').concat(openItems(d, '404000'));
  const amt = o => cli ? o.amt : -o.amt;
  const late = o => days(o.ech, TODAY);
  const B = [['Non échu', o => late(o) <= 0], ['Retard de 1 à 30 jours', o => late(o) > 0 && late(o) <= 30], ['31 à 60 jours', o => late(o) > 30 && late(o) <= 60], ['Plus de 60 jours', o => late(o) > 60]];
  const pos = items.filter(o => amt(o) > 0);
  const tiles = `<div class="tiles">${B.map(([l, f], i) => { const g = pos.filter(f), s = g.reduce((t, o) => t + amt(o), 0); return tile(l, eur0(s), plural(g.length, 'facture'), i === 3 && s ? 'warn' : ''); }).join('')}</div>`;
  const rows = items.slice().sort((a, b) => a.ech.localeCompare(b.ech)).map(o => ({ o }));
  const tb = table([
    { h: cli ? 'Client' : 'Fournisseur', k: r => `<b>${esc(tiLab(d, r.o.t))}</b><small class="blk muted">${r.o.t}</small>` },
    { h: 'Pièce', k: r => `<span class="mono">${esc(r.o.e.p)}</span><small class="blk muted">${fd(r.o.e.dt)}</small>` },
    { h: 'Échéance', k: r => fd(r.o.ech) },
    { h: 'Montant', c: 'num', k: r => eur(amt(r.o)) },
    { h: 'Situation', k: r => { const a = amt(r.o), n = late(r.o); if (a < 0) return cli ? chip('Règlement à lettrer', 'info') : chip('Payé sans facture', 'bad'); return n > 0 ? chip('En retard de ' + plural(n, 'jour'), n > 30 ? 'warn' : '') : chip('À échoir', ''); } },
    { h: '', k: r => { if (!cli || amt(r.o) <= 0 || late(r.o) <= 0) return ''; const q = S.req.find(z => z.d === d && z.ty === 'relance' && z.inv === r.o.e.p); return q ? chip(q.st === 'done' ? 'Relance envoyée' : 'Relance proposée', q.st === 'done' ? 'ok' : 'info') : btn('Proposer une relance', 'relance', { d, p: r.o.e.p }, 'q s', !can('prod')); } },
  ], rows, { empty: 'Aucune pièce ouverte' });
  return tiles + card(cli ? 'Factures clients non réglées' : 'Factures fournisseurs non réglées', tb + (cli ? clair('« Proposer une relance » prépare le courriel : le client le relit et l’envoie lui-même depuis son espace, en un clic.') : ''));
}
A.relance = ecrit('transition.req', ds => {
  const d = ds.d, o = openItems(d, '411000').find(x => x.e.p === ds.p); if (!o) return;
  const n = days(o.ech, TODAY), cl = tiLab(d, o.t);
  S.req.unshift({ id: uid('q'), d, ty: 'relance', inv: o.e.p, tt: o.t, amt: o.amt, by: S.per, at: stamp(), st: 'open', due: '2027-12-10',
    ti: 'Relancer ' + cl + ' : facture ' + o.e.p + ' (' + eur(o.amt) + ', échue depuis ' + n + ' jours)',
    tx: 'Cette facture est échue depuis ' + n + ' jours. Nous avons préparé un courriel de relance : relisez-le et envoyez-le en un clic.',
    draft: 'Bonjour,\n\nSauf erreur de notre part, la facture ' + o.e.p + ' du ' + fd(o.e.dt) + ', d’un montant de ' + eur(o.amt) + ', reste impayée à ce jour (échéance du ' + fd(o.ech) + ').\nPourriez-vous procéder à son règlement ?\n\nCordialement,\n' + DOS[d].nom });
  notify('soc:' + d, qui().n + ' vous propose de relancer ' + cl + ' (' + eur(o.amt) + ')', { v: 'mc', t: 'todo' });
  logA(d, 'a proposé une relance pour la facture ' + o.e.p + ' (' + cl + ')'); tick(1); toast('Relance proposée au client', 'ok'); render();
});

/* ------------------------------------------------------------------ TVA */
const TSTEPS = [['todo', 'À préparer'], ['prep', 'Préparée'], ['sent', 'Envoyée au client'], ['okc', 'Accord du client'], ['edi', 'Télétransmise'], ['acc', 'Accusé DGFiP']];
function ca3Rows(d, c) {
  const immo = S.E.filter(e => e.d === d && e.dt.startsWith('2027-11') && !e.liq && e.l.some(l => l.a === '445620')).map(e => e.lib.split(' · ').pop());
  const R = [{ k: 'A1', l: 'Ventes et prestations de services', b: c.A1, x: 'Le total hors taxes de ce que vous avez facturé ou encaissé en novembre.' }];
  if (c.b20) R.push({ k: '08', l: 'Opérations au taux normal de 20 %', b: c.b20, t: c.t20, x: d === '0512' ? 'Boissons alcoolisées et locations de salles.' : 'Vos ventes de mobilier et vos travaux d’agencement.' });
  if (c.b10) R.push({ k: '9B', l: 'Opérations au taux réduit de 10 %', b: c.b10, t: c.t10, x: 'Hébergement, restauration et boissons sans alcool.' });
  if (c.b55) R.push({ k: '09', l: 'Opérations au taux réduit de 5,5 %', b: c.b55, t: c.t55, x: '' });
  R.push({ k: '16', l: 'Total de la TVA brute due', t: c.L16, sub: 1, x: 'La TVA que vous avez facturée à vos clients : elle appartient à l’État.' });
  R.push({ k: '19', l: 'TVA déductible sur immobilisations', t: c.L19, x: immo.length ? 'Investissements du mois : ' + immo.join(', ') + '.' : 'Aucun investissement ce mois-ci.' });
  R.push({ k: '20', l: 'TVA déductible sur autres biens et services', t: c.L20, x: 'La TVA payée sur les achats et frais du mois : matières, loyer, énergie, honoraires…' });
  R.push({ k: '22', l: 'Report du crédit de TVA du mois précédent', t: c.L22, x: 'Pas de crédit en octobre.' });
  R.push({ k: '23', l: 'Total de la TVA déductible', t: c.L23, sub: 1 });
  if (c.L25) R.push({ k: '25', l: 'Crédit de TVA', t: c.L25, x: 'Plus de TVA payée que facturée : le crédit est reporté sur décembre ou remboursé sur demande.' });
  R.push({ k: '28', l: 'TVA nette due', t: c.L28, sub: 1 });
  R.push({ k: '32', l: 'Total à payer', t: c.L32, tot: 1, x: 'Prélevé sur le compte de la société à l’échéance.' });
  return R;
}
function ca3Table(d, c) {
  return `<div class="tw"><table class="t ca3"><thead><tr><th>Ligne</th><th>Libellé, et ce qu’elle veut dire</th><th class="num">Base HT</th><th class="num">TVA</th></tr></thead><tbody>${ca3Rows(d, c).map(x => `<tr class="${x.sub ? 'sub' : ''}${x.tot ? ' tot' : ''}"><td class="mono">${x.k}</td><td><b>${x.l}</b>${x.x ? `<small class="blk ex">${esc(x.x)}</small>` : ''}</td><td class="num">${x.b != null ? eur(x.b) : ''}</td><td class="num">${x.t != null ? eur(x.t) : ''}</td></tr>`).join('')}</tbody></table></div>`;
}
function tvaHist(d) {
  const rows = [];
  for (let m = 10; m >= 1; m--) {
    const k = '2027-' + String(m).padStart(2, '0');
    if (d === '0427') { const h = SEED.TVAH['0427'][k]; rows.push({ k, base: h.base, coll: h.coll, ded: h.ded + h.immo, net: h.net }); }
    else { const c = ca3(d, k); rows.push({ k, base: c.A1, coll: c.L16, ded: c.L23, net: c.L32 }); }
  }
  return table([{ h: 'Mois', k: r => MOIS[+r.k.slice(5) - 1] }, { h: 'Ventes HT', c: 'num', k: r => eur0(r.base) }, { h: 'Collectée', c: 'num', k: r => eur0(r.coll) }, { h: 'Déductible', c: 'num', k: r => eur0(r.ded) }, { h: 'Payée', c: 'num', k: r => eur0(r.net) }, { h: '<span class="sr">État</span>', k: () => `<span title="Déposée et payée">${stIcon('ok')}<span class="sr">Déposée et payée</span></span>` }], rows, { cls: 'compact' });
}
function tTva(d) {
  const D = DOS[d], T = S.tva[d]['2027-11'] || { st: 'todo' }, st = T.st;
  const cur = ca3(d, '2027-11'), snap = T.snap || cur;
  const changed = T.snap && T.snap.L32 !== cur.L32 && st !== 'acc' && st !== 'edi';
  const pend = S.PC.filter(p => p.d === d && p.st === 'todo' && pieceVisible(p));
  const due = '2027-12-' + D.tvaDay;
  let h = `<div class="ph2"><div><h2>TVA de novembre 2027 · CA3</h2><p class="sub">${esc(D.regime)} · échéance le ${fdl(due)}</p></div><div class="big-amt"><small>${snap.L25 ? 'Crédit de TVA' : 'Montant à payer'}</small><b>${eur(snap.L32 || snap.L25)}</b></div></div>` + steps(st === 'acc' ? '*' : st, TSTEPS);
  if (st === 'todo' && pend.length) h += callout('warn', plural(pend.length, 'pièce') + ' de novembre pas encore comptabilisée' + (pend.length > 1 ? 's' : ''), 'Comptabilisez-les avant de préparer : sinon la TVA déductible sera incomplète. Vous pouvez aussi préparer maintenant et recalculer ensuite.', goBtn('Voir les pièces', { v: 'dos', d, t: 'pieces' }, 'q s'));
  if (d === '0512' && !bankOn(d) && st === 'todo') h += callout('info', 'Banque de novembre non rapprochée', 'Les paiements par carte (fournitures, petites dépenses) ne sont pas encore connus : leur TVA ne sera déductible que lorsqu’ils seront comptabilisés.');
  if (changed) h += callout('warn', 'Le montant a changé depuis la préparation', `Des écritures ont été ajoutées : nouveau montant ${eur(cur.L32)} au lieu de ${eur(T.snap.L32)}.${st === 'sent' || st === 'okc' ? ' Le client devra redonner son accord.' : ''}`, can('prod') ? btn('Recalculer', 'tvarecalc', { d }, 'p s') : '');
  let act = '';
  if (st === 'todo') act = can('prod') ? btn(ic('receipt', 16) + 'Préparer la déclaration', 'tvaprep', { d }, 'p') : '';
  else if (st === 'prep') act = can('prod') ? btn(ic('send', 16) + 'Envoyer au client pour accord', 'tvasend', { d }, 'p', changed) + `<span class="muted small">Le client reçoit le montant et une explication en clair.</span>` : '';
  else if (st === 'sent') act = `<span class="muted">${ic('info', 14)} En attente de l’accord de ${personne(D.dir).n} (envoyée ${ftime(T.sentAt)})</span>`;
  else if (st === 'okc') act = can('edi', 1) ? btn(ic('send', 16) + 'Télétransmettre à la DGFiP', 'tvaedi', { d }, 'p', changed) : `<span class="muted">${ic('lock', 14)} Télétransmission réservée à Paul R. et Claire D.</span>` + btn('Prévenir Paul R.', 'tvaping', { d }, 'q s', !!T.ping);
  else if (st === 'edi') act = `<span class="muted spin">${ic('refresh', 14)} Transmission EDI-TVA en cours…</span>`;
  else act = `${chip('Accusé de réception n° ' + T.acc, 'ok')}<span class="muted small">Déposée ${ftime(T.ediAt)} par ${esc(pname(T.ediBy))} · prélèvement le ${fd(due)} · écriture de liquidation passée</span>`;
  h += `<div class="acts">${act}</div>`;
  if (T.okAt) h += `<p class="muted small">${ic('check', 14)} Accord donné par ${esc(pname(T.okBy))} ${ftime(T.okAt)}</p>`;
  if (T.ping && st === 'okc') h += `<p class="muted small">${ic('bell', 14)} Paul R. a été prévenu ${ftime(T.ping)}</p>`;
  h += grid('g2w', card('Déclaration CA3 · ' + (st === 'todo' ? 'calculée en direct depuis la comptabilité' : 'montants figés ' + ftime(T.at)), ca3Table(d, snap)),
    col(card('Comment ce montant est calculé', clair(`Ventes de novembre : ${eur0(snap.A1)} HT. La TVA facturée (${eur0(snap.L16)}) moins la TVA payée sur les dépenses (${eur0(snap.L20)}) et les investissements (${eur0(snap.L19)}) donne ${eur0(snap.L32)} à reverser.`) + `<p class="muted small">${ic('shield', 14)} Contrôle : chiffre d’affaires déclaré = chiffre d’affaires comptabilisé, chaque mois.</p>`), card('Historique 2027', tvaHist(d))));
  return h;
}
A.tvaprep = ecrit('transition.tva', ds => {
  if (!can('prod')) return;
  const d = ds.d; S.tva[d]['2027-11'] = { st: 'prep', snap: ca3(d, '2027-11'), at: stamp(), by: S.per };
  logA(d, 'a préparé la TVA de novembre (' + eur(S.tva[d]['2027-11'].snap.L32) + ')'); tick(2); toast('Déclaration préparée : vérifiez-la puis envoyez-la au client', 'ok'); render();
});
A.tvarecalc = ecrit('transition.req', ds => {
  const d = ds.d, T = S.tva[d]['2027-11']; T.snap = ca3(d, '2027-11'); T.at = stamp();
  if (T.st === 'sent' || T.st === 'okc') { T.st = 'prep'; delete T.okAt; S.req.filter(q => q.d === d && q.ty === 'tva' && (q.st === 'open' || q.st === 'done')).forEach(q => { if (q.st === 'open') q.st = 'cancel'; }); }
  logA(d, 'a recalculé la TVA de novembre (' + eur(T.snap.L32) + ')'); tick(1); toast('Montant recalculé', 'ok'); render();
});
A.tvasend = ecrit('transition.req', ds => {
  const d = ds.d, T = S.tva[d]['2027-11'], D = DOS[d];
  T.st = 'sent'; T.sentAt = stamp(); T.sentBy = S.per;
  S.req.unshift({ id: uid('q'), d, ty: 'tva', ym: '2027-11', by: S.per, at: stamp(), st: 'open', due: '2027-12-' + String(D.tvaDay - 4).padStart(2, '0'), ti: 'TVA de novembre à approuver : ' + eur(T.snap.L32), amt: T.snap.L32,
    tx: 'Votre déclaration de TVA de novembre est prête. Vérifiez l’explication ci-dessous et donnez votre accord : nous la télétransmettrons aussitôt.' });
  notify('soc:' + d, qui().n + ' vous demande votre accord sur la TVA de novembre (' + eur(T.snap.L32) + ')', { v: 'mc', t: 'todo' });
  logA(d, 'a envoyé la TVA de novembre au client pour accord'); tick(2); toast('Envoyée à ' + personne(D.dir).n + ' pour accord', 'ok'); render();
});
A.tvaedi = ecrit('transition.e', ds => {
  if (!can('edi', 1)) return toast('Télétransmission réservée à Paul R. et Claire D.', 'warn');
  const d = ds.d, T = S.tva[d]['2027-11']; T.st = 'edi'; T.ediAt = stamp(); T.ediBy = S.per; save(); render();
  const numero = numeroDeSessionDeLEcran();
  setTimeout(() => finishEdi(d, numero), 1500);
});
/** L'accusé de réception de la DGFiP : la déclaration est déposée ; son message ne s'affiche que si la session de l'écran qui l'a envoyée regarde encore (numero). */
function finishEdi(d, numero) {
  const T = S.tva[d]['2027-11']; if (!T || T.st !== 'edi') return;
  T.st = 'acc'; T.acc = 'TVA-' + d + '-1127-' + String(4100 + S.nid);
  liquidate(d, '2027-11');
  S.docs.unshift({ id: uid('d'), d, dt: TODAY, ti: 'TVA de novembre 2027 (CA3) · accusé de réception de la DGFiP', k: 'Déclaration' });
  notify('soc:' + d, 'Votre TVA de novembre est déposée : ' + eur(T.snap.L32) + ' seront prélevés le ' + fd('2027-12-' + DOS[d].tvaDay), { v: 'mc', t: 'decl' });
  logA(d, 'a télétransmis la TVA de novembre (' + eur(T.snap.L32) + ') : acceptée par la DGFiP', T.ediBy);
  tick(1); save(); render(); if (memeSessionDeLEcran(numero)) toast('Accusé de réception de la DGFiP reçu', 'ok');
}
A.tvaping = ecrit('transition.tva', ds => {
  const d = ds.d, T = S.tva[d]['2027-11']; T.ping = stamp();
  notify('per:paul', qui().n + ' : la TVA de novembre de ' + DOS[d].court + ' a l’accord du client, elle est prête à télétransmettre', { v: 'dos', d, t: 'tva' }, 'edi');
  toast('Paul R. a été prévenu', 'ok'); render();
});

/* ------------------------------------------------------------------ contrôles */
function tCtrl(d) {
  const C = controls(d), n = k => C.filter(c => c.st === k).length;
  const cyc = [...new Set(C.map(c => c.cyc))];
  return `<div class="tiles s3">${tile('Satisfaisants', n('ok'), '', 'ok')}${tile('À surveiller', n('warn'), '', n('warn') ? 'warn' : '')}${tile('Anomalies', n('bad'), '', n('bad') ? 'bad' : 'ok')}</div>` +
    clair('Piliqi relance ces contrôles à chaque nouvelle écriture : une anomalie corrigée disparaît aussitôt, sans attendre la clôture.') +
    cyc.map(cy => card(cy, `<ul class="ctl">${C.filter(c => c.cyc === cy).map(c => `<li class="${c.st}">${stIcon(c.st)}<div><b>${esc(c.ti)}</b><p>${esc(c.tx)}</p></div>${c.r && c.st !== 'ok' ? goBtn('Corriger', c.r, 'q s') : ''}</li>`).join('')}</ul>`)).join('');
}

/* ------------------------------------------------------------------ paie */
const empOf = id => SEED.EMP.find(e => e.id === id);
function bulTable(B, extra) {
  const T = paieTot(B);
  return `<div class="tw"><table class="t"><thead><tr><th>Salarié</th>${extra ? '<th>Variables</th>' : ''}<th class="num">Brut</th><th class="num">Cotisations salariales</th><th class="num">Prélèvement à la source</th><th class="num">Net versé</th></tr></thead><tbody>${B.map(b => { const e = empOf(b.e); return `<tr><td><b>${esc(e.n)}</b><small class="blk muted">${esc(e.poste)}</small></td>${extra ? `<td class="small">${[b.prime ? 'Prime ' + eur0(b.prime) : '', b.hsH ? b.hsH + ' h sup.' : '', b.absJ ? b.absJ + ' j d’absence' : ''].filter(Boolean).join(' · ') || '<span class="muted">—</span>'}</td>` : ''}<td class="num">${eur(b.brut)}</td><td class="num">${eur(b.sal)}</td><td class="num">${eur(b.pas)}</td><td class="num"><b>${eur(b.net)}</b></td></tr>`; }).join('')}</tbody><tfoot><tr><td${extra ? ' colspan="2"' : ''}>Total</td><td class="num">${eur(T.brut)}</td><td class="num">${eur(T.sal)}</td><td class="num">${eur(T.pas)}</td><td class="num">${eur(T.net)}</td></tr></tfoot></table></div>`;
}
function decBuls(vars) {
  return SEED.EMP.map(e => {
    const v = (vars.e || {})[e.id] || {};
    const th = e.brut / 151.67, prime = v.prime || 0, hs = rnd((v.hs || 0) * th * 1.25), abs = rnd((v.abs || 0) * e.brut / 21.67);
    return Object.assign({ e: e.id, prime, hsH: v.hs || 0, absJ: v.abs || 0 }, bulletin(e.cat, e.pas, e.brut + prime + hs - abs));
  });
}
function varsTable(V) {
  return table([{ h: 'Salarié', k: e => `<b>${esc(e.n)}</b>` }, { h: 'Prime', c: 'num', k: e => V.e[e.id].prime ? eur(V.e[e.id].prime) : '—' }, { h: 'Heures sup.', c: 'num', k: e => V.e[e.id].hs || '—' }, { h: 'Absences (jours)', c: 'num', k: e => V.e[e.id].abs || '—' }], SEED.EMP, { cls: 'compact' });
}
function tPaie(d) {
  const P = S.paie[d], NB = SEED.NOVB, T = paieTot(NB), w = can('paie'), dec = P.dec;
  let h = `<div class="tiles">${tile('Salariés', '7', '6 salariés et le président assimilé salarié')}${tile('Brut de novembre', eur0(T.brut))}${tile('Net versé le 29/11', eur0(T.net))}${tile('Charges patronales', eur0(T.pat))}</div>`;
  const dsn = P.nov.dsn;
  h += grid('g2', card('DSN de novembre · échéance le 15/12', steps(dsn === 'dep' ? '*' : 'prete', [['pub', 'Bulletins publiés le 26/11'], ['prete', 'DSN contrôlée, prête'], ['dep', 'Déposée sur net-entreprises']]) +
    `<ul class="kv"><li><span>Cotisations Urssaf</span><b>${eur(T.urssaf)}</b></li><li><span>Retraite complémentaire et prévoyance</span><b>${eur(T.retraite)}</b></li><li><span>Prélèvement à la source</span><b>${eur(T.pas)}</b></li><li class="tot"><span>Prélevé le 15/12</span><b>${eur(T.urssaf + T.retraite + T.pas)}</b></li></ul>` +
    (dsn === 'dep' ? `<p>${chip('Déposée ' + ftime(P.nov.at) + ' · accusé ' + P.nov.acc, 'ok')}</p>` : w ? `<div class="acts">${btn(ic('send', 16) + 'Déposer la DSN', 'dsn', { d }, 'p')}</div>` : `<p class="muted">${ic('lock', 14)} Dépôt réservé à Sarah V. et Claire D.</p>`)),
    card('Décembre 2027', paieDec(d, dec, w)));
  h += card('Bulletins de novembre 2027 · publiés le 26/11', bulTable(NB));
  return h;
}
function paieDec(d, dec, w) {
  if (dec.st === 'pub') return callout('ok', 'Bulletins de décembre publiés', 'Publiés ' + ftime(dec.pubAt) + ' : les salariés les reçoivent dans leur coffre-fort numérique, J. Morel les retrouve dans « Mon cabinet › Paie ». Écriture de paie passée au 31/12.') + bulTable(dec.buls, true);
  if (dec.st === 'calc') return callout('info', 'Bulletins calculés : contrôlez, puis publiez', '') + `<ul class="ctl sm"><li class="ok">${stIcon('ok')}<div><b>Net au moins égal au minimum légal</b><p>7 bulletins sur 7</p></div></li><li class="ok">${stIcon('ok')}<div><b>Taux de prélèvement à la source à jour</b><p>Taux transmis par la DGFiP en retour de DSN</p></div></li><li class="ok">${stIcon('ok')}<div><b>Écart avec novembre expliqué</b><p>Par les variables saisies par J. Morel</p></div></li></ul>` + bulTable(dec.buls, true) + (w ? `<div class="acts">${btn(ic('check', 16) + 'Publier les 7 bulletins', 'paiepub', { d }, 'p')}</div>` : '');
  if (dec.vars) return callout('info', 'Variables reçues de J. Morel ' + ftime(dec.vars.at), dec.vars.note ? '« ' + esc(dec.vars.note) + ' »' : '') + varsTable(dec.vars) + (w ? `<div class="acts">${btn(ic('bolt', 16) + 'Calculer les bulletins', 'paiecalc', { d }, 'p')}</div>` : '');
  return callout('warn', 'En attente des variables de décembre', 'J. Morel indique primes, heures supplémentaires et absences dans « Mon cabinet › Paie » (ou envoie un document). Date limite : 20/12, bulletins prêts le 23/12, virements le 29/12.', (w ? btn('Relancer J. Morel', 'paierel', { d }, 'q s', !!dec.rel) : '')) + (dec.rel ? `<p class="muted small">${ic('bell', 14)} Relancé ${ftime(dec.rel)}</p>` : '');
}
A.dsn = ecrit('transition.paie', ds => {
  if (!can('paie')) return;
  const d = ds.d, P = S.paie[d], T = paieTot(SEED.NOVB);
  P.nov.dsn = 'dep'; P.nov.at = stamp(); P.nov.acc = 'DSN-' + (88412000 + S.nid);
  S.docs.unshift({ id: uid('d'), d, dt: TODAY, ti: 'DSN de novembre 2027 · accusé de dépôt net-entreprises', k: 'Paie' });
  notify('soc:' + d, 'DSN de novembre déposée : ' + eur(T.urssaf + T.retraite + T.pas) + ' seront prélevés le 15/12', { v: 'mc', t: 'paie' });
  logA(d, 'a déposé la DSN de novembre'); tick(2); toast('DSN déposée : accusé reçu de net-entreprises', 'ok'); render();
});
A.paiecalc = ecrit('transition.paie', ds => { const dec = S.paie[ds.d].dec; dec.buls = decBuls(dec.vars); dec.st = 'calc'; logA(ds.d, 'a calculé les bulletins de décembre'); tick(3); toast('7 bulletins calculés', 'ok'); render(); });
A.paiepub = ecrit('transition.paie', ds => {
  const d = ds.d, dec = S.paie[d].dec;
  addEntry(d, 'PA', '2027-12-31', 'PA-12', 'Paie de décembre 2027 · 7 bulletins', paieLines(dec.buls));
  dec.st = 'pub'; dec.pubAt = stamp();
  S.docs.unshift({ id: uid('d'), d, dt: TODAY, ti: 'Bulletins de paie de décembre 2027 (7)', k: 'Paie' });
  notify('soc:' + d, 'Vos 7 bulletins de décembre sont disponibles (net à verser : ' + eur(paieTot(dec.buls).net) + ')', { v: 'mc', t: 'paie' });
  logA(d, 'a publié les 7 bulletins de paie de décembre'); tick(2); toast('Bulletins publiés et écriture de paie passée', 'ok'); render();
});
A.paierel = ecrit('transition.paie', ds => { S.paie[ds.d].dec.rel = stamp(); notify('soc:' + ds.d, qui().n + ' vous rappelle d’envoyer les variables de paie de décembre (avant le 20/12)', { v: 'mc', t: 'paie' }); logA(ds.d, 'a relancé le client pour les variables de paie de décembre'); tick(1); toast('Rappel envoyé à ' + personne(DOS[ds.d].dir).n, 'ok'); render(); });

/* ------------------------------------------------------------------ juridique */
function tJurD(d) {
  const J = JUR[d], ag = S.jur[d].ag, w = can('jur');
  const res = kpis(d, '2027-11-30').res;
  return grid('g2', card('Vie sociale', table([{ h: 'Événement', k: r => `<b>${r[0]}</b>` }, { h: 'Date', k: r => r[1] }, { h: '', k: r => r[2] }], [
    ['Approbation des comptes 2026 · ' + J.mode.toLowerCase(), fd(J.ag), chip('Fait', 'ok')], ['Affectation du résultat 2026', esc(J.aff), ''], ['Dépôt des comptes 2026 au greffe', fd(J.dep), chip('Fait', 'ok')],
    ['Approbation des comptes 2027', ag ? fd(ag) : 'Avant le 30/06/2028', ag ? chip('Programmée', 'ok') : chip('À programmer', 'warn')],
  ]) + (ag ? `<p class="muted small">${ic('check', 14)} ${esc(S.jur[d].mode)} prévue le ${fd(ag)} · la société a été prévenue</p>` : w ? `<div class="acts">${btn(ic('cal', 16) + 'Programmer l’approbation des comptes 2027', 'agprog', { d }, 'p')}</div>` : `<p class="muted">${ic('lock', 14)} Programmation réservée à Marc L. et Claire D.</p>`)),
    card('Fiche juridique', `<ul class="kv"><li><span>Forme</span><span>${J.forme} au capital de ${J.cap}</span></li><li><span>Dirigeant</span><span>${esc(J.dir)}</span></li><li><span>Associés</span><span>${esc(J.ass)}</span></li><li><span>SIREN</span><span>${DOS[d].siren}</span></li><li><span>Siège</span><span>${esc(DOS[d].adr)}</span></li><li><span>Clôture</span><span>31 décembre</span></li><li><span>Résultat 2027 provisoire</span><span>${eur0(res)} au 30/11</span></li></ul>`));
}
A.agprog = affichage(ds => {
  const d = ds.d, J = JUR[d];
  openModal('Programmer l’approbation des comptes 2027', `<form data-f="agprog" id="f-ag"><input type="hidden" name="d" value="${d}">
    <label class="fl"><span>Date</span><input type="date" name="dt" value="2028-06-15" min="2028-03-01" max="2028-06-30" required></label>
    <label class="fl"><span>Forme</span><select name="mode"><option>${J.mode}</option><option>Consultation écrite des associés</option></select></label>
    <p class="muted small">${ic('info', 14)} Ordre du jour préparé automatiquement : approbation des comptes 2027, affectation du résultat${d === '0512' ? ', rémunération du gérant' : ''}. Dépôt au greffe dans le mois suivant (deux mois en ligne).</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-ag">Programmer</button>`);
});
F.agprog = ecrit('transition.jur', fd => {
  const d = fd.get('d'); S.jur[d].ag = fd.get('dt'); S.jur[d].mode = fd.get('mode');
  notify('soc:' + d, qui().n + ' a programmé l’approbation de vos comptes 2027 le ' + fd_(fd.get('dt')), { v: 'mc', t: 'jur' }, 'jur');
  logA(d, 'a programmé l’approbation des comptes 2027 le ' + fd_(fd.get('dt'))); tick(2); closeModal(); toast('Approbation programmée : la société est prévenue', 'ok'); render();
});
const fd_ = iso => fd(iso);

/* ------------------------------------------------------------------ conseil et IS */
function isEst(d, o = {}) {
  const K = kpis(d, '2027-11-30');
  const dec = o.dec != null ? o.dec : rnd(K.res / 11);
  const dot = o.dot != null ? o.dot : (d === '0427' ? dotEstim(d) : (DOTX[d] != null ? DOTX[d] : 4800000));
  const rei = o.rei || 0, base = Math.round((K.res + dec - dot + rei) / 100) * 100, is = Math.round(isCalc(base) / 100) * 100, paid = ACPT[d] * 3, a4n = ACPT[d];
  const a4 = Math.max(0, Math.min(a4n, is - paid));
  return { res: K.res, dec, dot, rei, base, is, paid, a4n, a4, mod: a4 < a4n, dispense: a4 === 0, solde: is - paid - a4 };
}
function isTxt(d, E) {
  const pl = d === '0427' && S.E.some(e => e.d === d && e.p === 'OPL-77812');
  const risk = ' Si l’impôt définitif dépasse cette estimation, une majoration de 5 % et l’intérêt de retard s’appliquent sur la différence : nous l’affinerons avec vous avant le 15 décembre.';
  return (E.dispense
    ? `Votre impôt sur les sociétés 2027 est estimé à ${eur0(E.is)}. Les trois acomptes déjà versés (${eur0(E.paid)}) le couvrent : vous pouvez vous dispenser du 4e acompte du 15 décembre (nous cochons la case « minoration » du relevé d’acompte).${E.solde < 0 ? ' L’excédent d’environ ' + eur0(-E.solde) + ' vous sera remboursé après le relevé de solde, en mai 2028.' : ''}` + risk
    : E.mod
    ? `Votre impôt sur les sociétés 2027 est estimé à ${eur0(E.is)}, pour un bénéfice d’environ ${eur0(E.base)}. Vous avez déjà versé ${eur0(E.paid)} d’acomptes : le 4e acompte du 15 décembre peut être limité à ${eur0(E.a4)} au lieu de ${eur0(E.a4n)}, soit ${eur0(E.a4n - E.a4)} de trésorerie conservée. Nous cochons la case « minoration » du relevé d’acompte.` + risk
    : `Votre impôt sur les sociétés 2027 est estimé à ${eur0(E.is)}, pour un bénéfice d’environ ${eur0(E.base)}. Vous avez déjà versé ${eur0(E.paid)} : le 4e acompte de ${eur0(E.a4)} reste à payer le 15 décembre, puis un solde d’environ ${eur0(Math.max(0, E.solde))} le 15 mai 2028. Gardez cette somme de côté.`) +
    (pl ? ' La plaqueuse de chants achetée en novembre est amortie sur 7 ans : elle ne réduit le bénéfice 2027 que d’environ ' + eur0(rnd(648000 / 7 * 32 / 360)) + '.' : '');
}
function isRes(d, E) {
  return `<ul class="kv"><li><span>Résultat comptable au 30/11</span><b>${eur(E.res)}</b></li><li><span>+ Résultat estimé de décembre</span><b>${eur(E.dec)}</b></li><li><span>− Amortissements de l’année</span><b>${eur(E.dot)}</b></li><li><span>+ Réintégrations fiscales</span><b>${eur(E.rei)}</b></li><li class="tot"><span>Bénéfice fiscal estimé</span><b>${eur(E.base)}</b></li>
    <li><span>Impôt : 15 % jusqu’à 42 500 €, 25 % au-delà</span><b>${eur(E.is)}</b></li><li><span>Acomptes déjà versés (mars, juin, septembre)</span><b>${eur(E.paid)}</b></li><li><span>4e acompte du 15/12${E.mod ? ' (limité)' : ''}</span><b>${E.dispense ? 'Dispense possible' : eur(E.a4)}${E.mod && !E.dispense ? ` <small class="muted">au lieu de ${eur(E.a4n)}</small>` : ''}</b></li><li class="tot"><span>${E.solde >= 0 ? 'Solde estimé au 15/05/2028' : 'Excédent remboursable'}</span><b>${eur(Math.abs(E.solde))}</b></li></ul>`;
}
function tConseil(d) {
  const E = isEst(d), A_ = S.adv[d], w = can('valid', 1);
  const f = (n, l, v, help) => `<label class="fl"><span>${l}</span><input name="${n}" inputmode="decimal" value="${inEur(v)}" data-i="iscalc" autocomplete="off">${help ? `<small class="muted">${help}</small>` : ''}</label>`;
  return (A_ ? callout('ok', 'Conseil publié dans l’espace du client', `Publié ${ftime(A_.pub)} par ${esc(pname(A_.by))} : impôt estimé ${eur0(A_.is)}. ${personne(DOS[d].dir).n} le voit en haut de « Mon cabinet ».`) : '') +
    grid('g2', card('Estimation de l’impôt sur les sociétés 2027', `<form class="stack" data-f="ispub" data-d="${d}"><input type="hidden" name="d" value="${d}">
      <div class="fgrid">${f('dec', 'Résultat estimé de décembre (€)', E.dec, 'Par défaut : moyenne des 11 premiers mois')}${f('dot', 'Amortissements de l’année (€)', E.dot, d === '0427' ? 'Calculés à partir du tableau des immobilisations' : 'Repris du plan d’amortissement')}${f('rei', 'Réintégrations fiscales (€)', 0, 'Amendes, part non déductible…')}</div>
      <div class="isres">${isRes(d, E)}</div>
      <label class="fl"><span>Message au client</span><textarea name="tx" rows="5" data-gen="${esc(isTxt(d, E))}">${esc(isTxt(d, E))}</textarea></label>
      <div class="acts"><button class="b p" type="submit"${w ? '' : ' disabled'}>${ic('send', 16)}${A_ ? 'Mettre à jour le conseil' : 'Publier dans l’espace du client'}</button>${w ? '' : `<span class="muted small">${ic('lock', 14)} Publication réservée à Claire D. et Paul R.</span>`}</div></form>`),
      card('Pistes pour 2028', `<ul class="ticks"><li>Constituer une réserve de trésorerie pour le solde d’IS du 15/05/2028.</li><li>Comparer rémunération et dividendes pour le dirigeant, une fois le résultat connu.</li><li>Suivre le chantier en cours : la mise en service déclenche l’amortissement.</li></ul>` + clair('Le conseil est une estimation : il est recalculé à la clôture avec les écritures d’inventaire (stocks, provisions, charges à payer).')));
}
I.iscalc = affichage(el => {
  const f = el.closest('form'), d = f.dataset.d;
  const E = isEst(d, { dec: pc2(f.querySelector('[name=dec]').value), dot: pc2(f.querySelector('[name=dot]').value), rei: pc2(f.querySelector('[name=rei]').value) });
  f.querySelector('.isres').innerHTML = isRes(d, E);
  const ta = f.querySelector('[name=tx]'), nt = isTxt(d, E);
  if (ta && ta.value === ta.dataset.gen) { ta.value = nt; ta.dataset.gen = nt; }
});
F.ispub = ecrit('transition.adv', fd => {
  if (!can('valid', 1)) return toast('Publication réservée à Claire D. et Paul R.', 'warn');
  const d = fd.get('d'), E = isEst(d, { dec: pc2(fd.get('dec')), dot: pc2(fd.get('dot')), rei: pc2(fd.get('rei')) });
  S.adv[d] = Object.assign({ pub: stamp(), by: S.per, tx: (fd.get('tx') || '').trim() || isTxt(d, E) }, E);
  notify('soc:' + d, qui().n + ' a publié un conseil : votre impôt 2027 est estimé à ' + eur0(E.is), { v: 'mc', t: 'over' });
  logA(d, 'a publié l’estimation de l’impôt 2027 et le conseil sur le 4e acompte'); tick(2); toast('Conseil publié dans l’espace du client', 'ok'); render();
});

/* ------------------------------------------------------------------ 2035 */
const R2035 = [
  ['Recettes encaissées (honoraires)', ['REC_AM', 'REC_AMC', 'REC_PAT'], 'rec'],
  ['Achats de fournitures et consommables', ['FOUR'], 'dep'],
  ['Loyer et charges locatives', ['LOY'], 'dep'],
  ['Petit outillage et matériel', ['PMAT'], 'dep'],
  ['Cotisations sociales personnelles obligatoires', ['URS', 'CARMF'], 'dep'],
  ['Autres impôts (CFE)', ['CFE'], 'dep'],
  ['Frais de formation et de congrès', ['FORM'], 'dep'],
  ['Cotisations professionnelles', ['ORD'], 'dep'],
  ['Frais divers de gestion', ['ASS', 'LOG', 'TEL', 'DOC'], 'dep'],
  ['Frais financiers', ['BANQ'], 'dep'],
];
function r2035Table(d, forCab = true) {
  const B = bnc(d, forCab), v = cs => cs.reduce((s, c) => s + (B.by[c] || 0), 0);
  return `<div class="tw"><table class="t"><thead><tr><th>Rubrique de la déclaration</th><th class="num">Au 30/11/2027</th></tr></thead><tbody>${R2035.map(([l, cs, k]) => { const x = v(cs); return `<tr class="${k === 'rec' ? 'tot' : ''}"><td><b>${l}</b><small class="blk ex">${cs.map(c => esc(CATS[c][0])).join(' · ')}</small></td><td class="num">${eur(k === 'rec' ? x : -x)}</td></tr>`; }).join('')}<tr class="tot"><td><b>Bénéfice estimé</b><small class="blk ex">Recettes moins dépenses professionnelles</small></td><td class="num">${eur(B.res)}</td></tr><tr><td>Hors déclaration : prélèvements personnels</td><td class="num">${eur(B.perso)}</td></tr></tbody></table></div>`;
}
function tBnc(d) {
  const L = S.L[d];
  if (!(L.st === 'liee' && L.sh.banque)) return inviteBlock(d);
  const B = bnc(d);
  return grid('g2w', card('Déclaration 2035 · aperçu en continu', r2035Table(d) + (B.todo ? callout('warn', plural(B.todo, 'opération') + ' à catégoriser', 'Elle n’est pas encore prise en compte.', goBtn('Catégoriser', { v: 'dos', d, t: 'banque' }, 'q s')) : '')),
    col(card('Restera à faire à la clôture', `<ul class="ticks"><li>Frais de véhicule : barème kilométrique selon les kilomètres déclarés.</li><li>CSG non déductible et CRDS : réintégration de la part non déductible.</li><li>Comparaison des recettes avec le relevé de l’Assurance maladie.</li><li>Télétransmission de la 2035 au plus tard le 18/05/2028.</li></ul>`),
      card('En clair', clair('Chaque opération bancaire catégorisée alimente une rubrique de la 2035. Le bénéfice estimé se met à jour à chaque nouvelle opération : le Dr A. K. sait où il en est toute l’année.'))));
}

/* ------------------------------------------------------------------ mission */
const LMD = { '0427': { s27: '2027-01-12', next: '0427-lm2028', nl: 'Lettre de mission 2028' }, '0512': { s27: '2027-03-15' }, '0388': { s27: null, next: '0388-lm2027', nl: 'Lettre de mission 2027' } };
const TSPLIT = { '0427': { ines: 58, sarah: 17, paul: 16, claire: 5, marc: 4 }, '0512': { ines: 66, paul: 22, claire: 7, marc: 5 }, '0388': { paul: 100 } };
function signState(k) {
  const s = S.sign[k];
  return `<ul class="sig"><li class="${s.cab ? 'ok' : ''}">${s.cab ? ic('check', 14) : ic('pen', 14)}<span>Cabinet Exemple (Claire D.)</span><small>${s.cab ? 'Signée ' + ftime(s.cab) : 'À signer'}</small></li><li class="${s.cli ? 'ok' : ''}">${s.cli ? ic('check', 14) : ic('pen', 14)}<span>Le client</span><small>${s.cli ? 'Signée ' + ftime(s.cli) : s.cab ? 'En attente' : 'Après le cabinet'}</small></li></ul>`;
}
function tMission(d) {
  const D = DOS[d], M = LMD[d], T = TSPLIT[d], L = S.L[d];
  const pct = D.temps / D.budget * 100;
  let sign = '';
  if (M.next) {
    const s = S.sign[M.next];
    let act = '';
    if (!s.cab) act = L.st !== 'liee' ? `<p class="muted small">${ic('info', 14)} Elle partira à la signature dès que le client aura relié son espace.</p>` : can('sign', 1) ? `<div class="acts">${btn(ic('pen', 16) + 'Signer et envoyer au client', 'signcab', { k: M.next }, 'p')}</div>` : `<p class="muted small">${ic('lock', 14)} Signature réservée à Claire D.</p>`;
    sign = card(M.nl, signState(M.next) + act + (d === '0427' ? clair('Nouveauté 2028 : pilotage de la facturation électronique et du e-reporting, obligatoires pour les PME depuis le 1er septembre 2027. Honoraires inchangés.') : ''));
  }
  const m0 = d === '0427' ? 1 : (M.s27 && M.s27.startsWith('2027') ? +M.s27.slice(5, 7) : 1), months = d === '0388' ? [] : Array.from({ length: 11 }, (_, i) => i + 1).filter(m => m >= m0);
  return grid('g2', col(card('Lettre de mission', `<ul class="ticks">${D.mission.map(m => `<li>${esc(m)}</li>`).join('')}</ul><ul class="kv"><li><span>Honoraires</span><span>${esc(D.honTxt)}</span></li><li><span>Lettre 2027</span><span>${M.s27 ? 'Signée le ' + fd(M.s27) : 'Pas encore signée'}</span></li></ul>`), sign),
    col(card('Temps passé en 2027', `<div class="avb"><b>${NF1.format(D.temps)} h</b><span class="muted">sur ${D.budget} h budgétées</span>${meter(pct, pct > 90 ? 'warn' : '')}</div><ul class="kv">${Object.entries(T).map(([p, v]) => `<li><span class="who2">${av(p, 'xs')} ${personne(p).n}</span><span>${NF1.format(D.temps * v / 100)} h</span></li>`).join('')}</ul><p class="muted small">${ic('lock', 14)} Interne au cabinet : le client ne voit pas le temps passé.</p>`),
      months.length ? card('Honoraires facturés', `<p>${plural(months.length, 'facture')} de ${eur0(D.hon)} HT, prélevées le 25 du mois : ${eur0(D.hon * months.length)} HT depuis ${MOIS[months[0] - 1]}.</p>` + table([{ h: 'Facture', k: m => `<span class="mono">CE-2027-${String(m).padStart(2, '0')}-${d}</span>` }, { h: 'Mois', k: m => MOIS[m - 1] }, { h: 'Montant HT', c: 'num', k: () => eur(D.hon) }, { h: '', k: () => chip('Payée', 'ok s') }], months.slice(-4).reverse(), { cls: 'compact' })) : ''));
}
A.signcab = ecrit('transition.sign', ds => {
  if (!can('sign', 1)) return toast('La signature des lettres de mission est réservée à Claire D.', 'warn');
  const k = ds.k, d = k.slice(0, 4); S.sign[k].cab = stamp();
  S.req.unshift({ id: uid('q'), d, ty: 'sign', k, by: S.per, at: stamp(), st: 'open', due: '2027-12-17', ti: (LMD[d].nl || 'Lettre de mission') + ' à signer', tx: DOS[d].kind === 'bnc' ? 'Votre lettre de mission : tenue des recettes et des dépenses, déclaration 2035 et aide à la déclaration de revenus. Forfait annuel de 2 160 € HT, soit 180 € HT par mois.' : 'Votre lettre de mission : ' + DOS[d].mission.join(', ').toLowerCase() + '. Honoraires : ' + DOS[d].honTxt + '.' });
  notify('soc:' + d, qui().n + ' vous a envoyé votre lettre de mission à signer', { v: 'mc', t: 'todo' });
  logA(d, 'a signé la lettre de mission et l’a envoyée pour signature'); tick(2); toast('Lettre de mission signée et envoyée', 'ok'); render();
});

/* ------------------------------------------------------------------ échanges */
function reqCab(q) {
  const st = REQ_ST[q.st] || REQ_ST.open;
  let ans = '';
  if (q.ans) ans = `<div class="ans">${av(q.ans.by, 'xs')}<div><b>${esc(pname(q.ans.by))}</b> <small class="muted">${ftime(q.ans.at)}</small><p>${esc(q.ans.tx)}</p>${(q.ans.att || []).map(a => `<span class="att">${ic('clip', 12)} ${esc(a)}</span>`).join('')}</div></div>`;
  let act = '';
  if (q.st === 'answered' && can('prod')) {
    const p = q.ans && q.ans.pc && S.PC.find(x => x.id === q.ans.pc);
    if (p && p.st === 'todo') act += goBtn('Comptabiliser la pièce jointe', { v: 'dos', d: q.d, t: 'pieces', f: 'todo', x: p.id }, 'p s');
    else if (q.bk && DOS[q.d].kind === 'bnc') act += goBtn('Catégoriser l’opération', { v: 'dos', d: q.d, t: 'banque' }, 'p s');
    else if (q.ty === 'stmt') act += goBtn('Rapprocher la banque', { v: 'dos', d: q.d, t: 'banque' }, 'p s');
    else if (q.ans && q.ans.pcs) act += goBtn('Voir les pièces', { v: 'dos', d: q.d, t: 'pieces' }, 'q s');
    else if (q.pc) act += goBtn('Revoir la pièce', { v: 'dos', d: q.d, t: 'pieces', f: 'all', x: q.pc }, 'q s');
    act += btn('Clore', 'reqclose', { id: q.id }, 'q s');
  }
  return `<li class="rq rq-${q.st}"><div class="rqh">${chip(REQ_TY[q.ty] || 'Demande', 's')}${chip(st[0], st[1] + ' s')}<span class="muted small">${esc(pname(q.by))} · ${ftime(q.at)}${q.due && q.st === 'open' ? ' · avant le ' + fds(q.due) : ''}</span></div><b>${esc(q.ti)}</b><p>${esc(q.tx)}</p>${ans}${act ? `<div class="acts">${act}</div>` : ''}</li>`;
}
function tEch(d) {
  const L = S.L[d];
  if (L.st !== 'liee') return callout('info', 'Échanges indisponibles', 'Les demandes et la messagerie s’ouvriront dès que le client aura relié son espace Piliqi.') + (DOS[d].kind === 'bnc' ? inviteBlock(d) : '');
  const rank = { answered: 0, open: 1 };
  const Q = S.req.filter(q => q.d === d).sort((a, b) => (rank[a.st] ?? 2) - (rank[b.st] ?? 2) || b.at.localeCompare(a.at));
  const form = can('prod') ? card('Nouvelle demande au client', `<form data-f="newreq" class="stack"><input type="hidden" name="d" value="${d}"><label class="fl"><span>Objet</span><input name="ti" required placeholder="Ex. : contrat de prêt du nouvel atelier"></label><label class="fl"><span>Message</span><textarea name="tx" rows="3" required></textarea></label><div class="row"><label class="fl"><span>Réponse attendue avant le</span><input type="date" name="due" value="2027-12-10"></label><button class="b p" type="submit">${ic('send', 16)}Envoyer</button></div></form>`) : '';
  return grid('g2', col(card('Demandes au client', Q.length ? `<ul class="rql">${Q.map(reqCab).join('')}</ul>` : empty('Aucune demande')), form), card('Messages avec ' + personne(DOS[d].dir).n, thread(d)));
}
A.reqclose = ecrit('transition.req', ds => { const q = S.req.find(x => x.id === ds.id); q.st = 'closed'; logA(q.d, 'a clos la demande « ' + q.ti + ' »'); tick(1); render(); });
F.newreq = ecrit('transition.req', fd => {
  const d = fd.get('d');
  S.req.unshift({ id: uid('q'), d, ty: 'question', by: S.per, at: stamp(), st: 'open', due: fd.get('due'), ti: fd.get('ti'), tx: fd.get('tx') });
  notify('soc:' + d, qui().n + ' vous a envoyé une demande : ' + fd.get('ti'), { v: 'mc', t: 'todo' });
  logA(d, 'a envoyé une demande : « ' + fd.get('ti') + ' »'); tick(1); toast('Demande envoyée au client', 'ok'); render();
});
F.msg = ecrit('transition.msg', fd => {
  const d = fd.get('d'), texte = (fd.get('tx') || '').trim(); if (!texte) return;
  S.msg.push({ id: uid('m'), d, by: S.per, at: stamp(), tx: texte }); tick(1);
  const cab = qui().sp === 'cab';
  notify(cab ? 'soc:' + d : 'cab:' + d, qui().n + ' : « ' + (texte.length > 70 ? texte.slice(0, 70) + '…' : texte) + ' »', cab ? { v: 'mc', t: 'msg' } : { v: 'dos', d, t: 'echanges' });
  render();
  const c = document.querySelector('.chat'); if (c) c.scrollTop = c.scrollHeight;
});
