'use strict';
/* ===================================================================
   Maquette unique (2/2) : écrans partagés cabinet / société
   (Charges, TVA, Stock et occasions), pièces des boutiques,
   veille réglementaire. Un seul écran, deux modes : 'cab' et 'soc'.
   =================================================================== */
const n0 = v => v ? eur0(v).replace(/[\s\u00a0\u202f]*€$/, '') : '';
const YM27 = Array.from({ length: 12 }, (_, i) => '2027-' + String(i + 1).padStart(2, '0'));
const tyLab = t => CHG_TYPES[t] || (typeof socTypeLab === 'function' && socTypeLab(t)) || (t === 'nc' ? 'À classer' : t);
const tyOptions = ty => Object.entries(CHG_TYPES).map(([k, l]) => `<option value="${k}"${k === ty ? ' selected' : ''}>${esc(l)}</option>`).join('');
const ndOptions = nd => [['', 'Récupérable en totalité'], ['heb', 'Non récupérable : hébergement'], ['cad', 'Non récupérable : cadeau de plus de 73 € TTC par objet'], ['vt', 'Non récupérable : véhicule de tourisme'], ['carb80', 'Récupérable à 80 % : carburant d’un véhicule de tourisme']]
  .map(([k, l]) => `<option value="${k}"${(nd || '') === k ? ' selected' : ''}>${l}</option>`).join('');
const autoNd = ty => ty === 'hebergement' ? 'heb' : ty === 'vehicule_tourisme' ? 'vt' : null;
function rateOpts(r, d) {
  const dom = (DOS[d].feats || {}).dom || r === 8.5 || r === 2.1;
  return [0, 2.1, 5.5, 8.5, 10, 20].filter(v => dom || (v !== 2.1 && v !== 8.5)).map(v => `<option value="${v}"${v === r ? ' selected' : ''}>${v ? String(v).replace('.', ',') + ' %' + (v === 2.1 || v === 8.5 ? ' (DOM)' : '') : 'Sans TVA'}</option>`).join('');
}
const inEtab = (d, mg, mode) => { if (mode === 'cab' || !estSociete()) return true; const sc = perimetre(); return !sc.mgs || sc.mgs.includes(mg || ((ETABS[d] || [])[0] || [])[0]); };
function chScope(d, L, mode) {
  if (mode === 'cab' || !estSociete()) return L;
  const sc = perimetre(), me = qui().n;
  if (sc.chg === 'all') return L;
  if (sc.chg === 'etab') return L.filter(x => x.mg && (sc.mgs || []).includes(x.mg));
  return L.filter(x => x.by === me);
}
function declared(d, dt) {
  const p = curPer(d), ms = perMonths(p);
  if (dt < ms[0] + '-01') return true;
  return ['edi', 'acc'].includes(((S.tva[d] || {})[p] || {}).st) && ms.includes(dt.slice(0, 7));
}

/* ================================================================== CHARGES */
function pgCharges(d, r, mode) {
  const D = DOS[d], cab = mode === 'cab', mir = r.v === 'mir', sc = perimetre(), me = qui().n;
  const all = chScope(d, chargesOf(d), mode).filter(x => (x.dt || TODAY) >= '2027-01-01');
  const multi = (ETABS[d] || []).length > 1, m = r.m || '2027-11', ty = r.ty || '';
  const cnt = k => all.filter(x => x.st === k).length, val = all.filter(x => x.st === 'ok');
  const addOk = cab ? can('prod') : !mir;
  const addBtn = addOk ? btn(ic('upload', 16) + (cab ? 'Saisir une charge' : 'Ajouter une charge'), 'chadd', { d }, 'p') : '';
  let h = (!cab && !mir) ? pageHead('Charges', 'Les dépenses de fonctionnement de ' + esc(D.nom) + ' : vous déposez, le cabinet valide, corrige ou vous renvoie avec une explication. Les achats de marchandises n’en font pas partie.' + (sc.chg === 'etab' ? ' Vous voyez les charges de votre établissement.' : sc.chg === 'own' ? ' Vous voyez vos propres dépôts.' : ''), addBtn)
    : `<div class="ph2"><div><h2>Charges de la société</h2><p class="sub">${mir ? 'L’écran Charges du cabinet, à l’identique.' : 'Le même écran que le menu « Charges » de la société : ce qu’elle dépose arrive ici ; ce que vous validez, corrigez ou renvoyez y apparaît aussitôt.'}</p></div>${cab ? addBtn : ''}</div>`;
  const sHT = val.reduce((s, x) => s + x.ht, 0), sDed = val.reduce((s, x) => s + x.ded, 0), sNd = val.reduce((s, x) => s + Math.max(0, x.tva - x.ded), 0);
  h += `<div class="tiles">${tile('Charges validées en 2027', eur0(sHT), 'Hors taxes')}${tile('TVA récupérée', eur0(sDed), sNd ? eur0(sNd) + ' non récupérables (règles appliquées)' : 'Sur les charges validées')}${tile('À valider par le cabinet', cnt('av') + cnt('sc'), cnt('sc') ? plural(cnt('sc'), 'photo') + ' sans chiffres' : 'Déposées par la société', cnt('av') + cnt('sc') ? 'warn' : '')}${tile('Renvoyées à la société', cnt('renv'), cnt('renv') ? 'En attente d’une correction' : 'Aucune', cnt('renv') ? 'bad' : '')}</div>`;
  const types = [...new Set(all.map(x => x.ty))].sort((a, b) => tyLab(a).localeCompare(tyLab(b)));
  const cell = (t, ym) => { const L = all.filter(x => x.ty === t && x.ym === ym); return { ht: L.reduce((s, x) => s + x.ht, 0), pend: L.some(x => x.st !== 'ok'), n: L.length }; };
  const R = o => JSON.stringify(sub(o));
  const gridT = types.length ? `<div class="tw gcw"><table class="t gc"><thead><tr><th>Type de charge</th>${YM27.map(ym => `<th class="num${ym === m ? ' on' : ''}">${MC[+ym.slice(5) - 1]}</th>`).join('')}<th class="num">2027</th></tr></thead><tbody>${types.map(t => `<tr${t === ty ? ' class="on"' : ''}><td><button class="lnk" data-a="go" data-r="${esc(R({ ty: t === ty ? '' : t }))}">${esc(tyLab(t))}</button></td>${YM27.map(ym => { const c = cell(t, ym); return `<td class="num${ym === m ? ' on' : ''}">${c.n ? `<button class="gcb${c.pend ? ' pend' : ''}" data-a="go" data-r="${esc(R({ m: ym, ty: t }))}" title="${esc(tyLab(t) + ' · ' + mlab(ym) + (c.pend ? ' · en attente' : ''))}">${c.ht ? n0(c.ht) : ''}${c.pend ? '<i aria-hidden="true">!</i>' : ''}</button>` : '<span class="nil">·</span>'}</td>`; }).join('')}<td class="num"><b>${n0(all.filter(x => x.ty === t).reduce((s, x) => s + x.ht, 0)) || '—'}</b></td></tr>`).join('')}</tbody>
    <tfoot><tr class="tot"><td><b>Total</b></td>${YM27.map(ym => { const v = all.filter(x => x.ym === ym).reduce((s, x) => s + x.ht, 0); return `<td class="num${ym === m ? ' on' : ''}">${v ? '<b>' + n0(v) + '</b>' : '<span class="nil">·</span>'}</td>`; }).join('')}<td class="num"><b>${n0(all.reduce((s, x) => s + x.ht, 0))}</b></td></tr></tfoot></table></div>` : empty('Aucune charge pour le moment');
  const legend = `<div class="circ">${['sc', 'av', 'ok', 'renv'].map(k => `<span class="cst ${CST[k][2]}"><b aria-hidden="true">${CST[k][0]}</b>${CST[k][1]}</span>`).join('')}<span class="muted small">Montants hors taxes, en euros · <i class="pmk">!</i> pièce en attente dans la case</span></div>`;
  h += card('Charges par type et par mois · 2027', gridT + legend);
  const ord = x => ({ renv: 0, sc: 1, av: 2, ok: 3 })[x.st];
  const list = all.filter(x => x.ym === m && (!ty || x.ty === ty)).sort((a, b) => ord(a) - ord(b) || (b.dt || '').localeCompare(a.dt || ''));
  const months = YM27.filter(ym => all.some(x => x.ym === ym));
  const chips = fchips(m, months.map(ym => [ym, MC[+ym.slice(5) - 1], all.filter(x => x.ym === ym && x.st !== 'ok').length || null]), k => sub({ m: k }));
  const stc = x => `<span class="cst ${CST[x.st][2]}"><b aria-hidden="true">${CST[x.st][0]}</b>${CST[x.st][1]}</span>`;
  const orig = x => x.or === 'pa' ? COR.pa : x.or === 'client' ? (x.by ? 'Déposée par ' + x.by : COR.client) : COR.cab;
  const acts = x => {
    const id = x.p ? x.p.id : null, mine = x.by === me, B = [];
    if (cab) {
      if ((x.st === 'av' || x.st === 'sc') && can('prod')) B.push(btn(x.st === 'sc' ? 'Compléter et valider' : 'Valider', 'chval', { id }, 'p s'), btn('Renvoyer', 'chrenv', { id }, 'q s'));
      if (x.st === 'ok' && x.e && x.e.ch && can('prod')) B.push(btn('Corriger', 'chcorr', { d, k: x.k }, 'q s'));
    } else {
      if (x.st === 'sc' && (mir || mine || sc.chg === 'all')) B.push(btn('Compléter', 'chsc', { id }, 'p s'));
      if (x.st === 'renv' && (mir || mine || sc.chg !== 'own')) B.push(btn('Corriger et redéposer', 'chfix', { id }, 'p s'));
      if (x.st === 'av' && mine && !mir) B.push(btn('Retirer', 'chdel', { id }, 'q s'));
    }
    B.push(btn('Voir', 'chview', { d, k: x.k }, 'g s'));
    return `<div class="racts">${B.join('')}</div>`;
  };
  const cols = [{ h: 'État', k: stc }, { h: 'Date', k: x => x.dt ? fds(x.dt) : '—' }, { h: 'Type', k: x => esc(tyLab(x.ty)) }, { h: 'Fournisseur', k: x => `<b>${esc(x.four || 'Photo sans chiffres')}</b>${x.num ? `<small class="blk muted">${esc(x.num)}</small>` : ''}${x.corr ? `<small class="blk ex">Corrigée : ${esc(x.corr.motif)}</small>` : ''}${x.st === 'renv' && x.p.renv ? `<small class="blk bad-t clamp2" title="${esc(x.p.renv.motif)}">« ${esc(x.p.renv.motif)} »</small>` : ''}` }]
    .concat(multi ? [{ h: 'Établissement', k: x => x.mg ? esc(etabLab(d, x.mg)) : '<span class="muted">Société</span>' }] : [])
    .concat([{ h: 'TTC', c: 'num', k: x => x.st === 'sc' ? '—' : eur(x.ttc) }, { h: 'TVA récupérable', c: 'num', k: x => x.st === 'sc' ? '—' : eur(x.ded) + (x.tva - x.ded > 0 ? `<small class="blk muted">sur ${eur(x.tva)}</small>` : '') },
      { h: 'Origine', k: x => `<small>${esc(orig(x))}</small>` }, { h: '<span class="sr">Actions</span>', k: acts, lab: false }]);
  h += card('Charges de ' + mlab(m) + (ty ? ' · ' + esc(tyLab(ty)) : ''), `<div class="bar">${chips}</div>` + table(cols, list, { cls: 'compact chl', empty: 'Aucune charge ce mois-ci' + (ty ? ' pour ce type' : '') }), ty ? goLink('Tous les types', sub({ ty: '' })) : '');
  const circ = card('Le circuit d’une charge', `<ol class="circl"><li>${chip('◦', 'gray s')}<span><b>Pièce sans chiffres</b> · une photo déposée sans les montants : la société ou le cabinet les complète.</span></li><li>${chip('!', 'warn s')}<span><b>À valider</b> · le cabinet vérifie le type, l’établissement et la TVA récupérable.</span></li><li>${chip('✓', 'ok s')}<span><b>Validée</b> · comptabilisée, jamais supprimée : une correction passe une extourne et une nouvelle écriture, avec son motif.</span></li><li>${chip('↩', 'bad s')}<span><b>Renvoyée</b> · le cabinet explique ce qui manque ; la société corrige et redépose.</span></li></ol>`);
  const rules = card('Les règles appliquées automatiquement', `<ul class="rl">${Object.values(NDTXT).map(t => `<li>${esc(t)}</li>`).join('')}<li>Les achats de marchandises (téléphones, pièces, produits revendus) ne sont pas des charges : ils sont comptabilisés en achats et suivis dans le stock.</li></ul><p class="muted small">${ic('shield', 14)} Règles ${RULES_V} · mises à jour automatiquement.</p>`);
  return h + grid('g2', circ, rules);
}

/* ------------------------------------------------------------------ dépôt d’une charge */
A.chadd = affichage(ds => {
  const d = ds.d || qui().d, cab = !estSociete(), sc = perimetre(), all = ETABS[d] || [];
  const etabs = all.filter(m => cab || !sc.mgs || sc.mgs.includes(m[0]));
  openModal(cab ? 'Saisir une charge' : 'Ajouter une charge', `<form data-f="chadd" id="f-chadd" class="stack"><input type="hidden" name="d" value="${d}">
    <div class="attrow"><label class="b q s filebtn">${ic('clip', 16)}Photo ou PDF du justificatif<input type="file" name="file" accept=".pdf,image/*" data-c="upfile"></label><span class="fname muted small">Exemple joint : « ticket-fournitures-etablissement.jpg »</span></div>
    ${cab ? '' : `<label class="chk"><input type="checkbox" name="nofig" value="1"><span>Je n’ai pas les chiffres sous la main : déposer la photo seulement</span></label>`}
    <div class="fgrid">
      <label class="fl"><span>Type de charge</span><select name="ty">${tyOptions('fournitures')}</select></label>
      <label class="fl"><span>Fournisseur</span><input name="four" value="Bureau Vallée" autocomplete="off"></label>
      <label class="fl sm"><span>Date</span><input type="date" name="dt" value="${TODAY}"></label>
      <label class="fl sm"><span>Montant TTC</span><input name="ttc" inputmode="decimal" value="45,60"></label>
      <label class="fl xs"><span>TVA</span><select name="r">${rateOpts(20, d)}</select></label>
      ${all.length > 1 ? `<label class="fl"><span>Établissement</span><select name="mg">${etabs.map(m => `<option value="${m[0]}">${esc(m[1])}</option>`).join('')}</select></label>` : ''}
    </div>
    <p class="muted small">${ic('info', 14)} ${cab ? 'Saisie par le cabinet : la charge est validée aussitôt et apparaît chez la société avec l’origine « Saisie du comptable ».' : 'Le cabinet la reçoit aussitôt. S’il manque quelque chose, il vous la renvoie avec une explication.'}</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-chadd">${ic('upload', 16)}${cab ? 'Enregistrer' : 'Déposer'}</button>`);
});
F.chadd = ecrit('transition.e', f => {
  const d = f.get('d'), cab = !estSociete(), file = f.get('file'), fn = file && file.name ? file.name : 'ticket-fournitures-etablissement.jpg';
  const nofig = !!f.get('nofig') && !cab, ty = f.get('ty'), r = parseFloat(f.get('r')) || 0, ttc = pc2(f.get('ttc')), four = (f.get('four') || '').trim(), dt = f.get('dt') || TODAY;
  if (!nofig && (!ttc || !four)) return toast('Indiquez le fournisseur et le montant TTC, ou déposez la photo seule.', 'warn');
  const ht = r ? rnd(ttc / (1 + r / 100)) : ttc, multi = (ETABS[d] || []).length > 1, mg = multi ? (f.get('mg') || null) : null;
  const p = { id: uid('pc'), d, src: cab ? 'cabinet' : 'client', by: qui().n, recu: TODAY, fn, four: nofig ? null : four, t: null, num: nofig ? null : 'Ticket du ' + fds(dt), dt, ech: dt,
    l: nofig ? [] : [{ a: CHG_ACC[ty], ht, r }], ttc: nofig ? null : ttc, conf: nofig ? 0 : 92, st: 'todo', kind: 'achat', paid: 'cb', ty: nofig ? null : ty, mg, lib: nofig ? 'Photo d’un justificatif (déposée sans les chiffres)' : tyLab(ty) };
  if (nofig) p.sc = 1;
  const nd = nofig ? null : autoNd(ty, ttc); if (nd) p.nd = nd;
  S.PC.push(p);
  if (cab) {
    bookPiece(p);
    notify('soc:' + d, qui().n + ' a saisi une charge : ' + four + ' (' + eur(ttc) + ')', { v: 'fin', t: 'charges', m: dt.slice(0, 7) }); S.nt[0].mg = mg;
    logA(d, 'a saisi la charge « ' + four + ' » (' + eur(ttc) + ')');
  } else {
    notify('cab:' + d, qui().n + (nofig ? ' a déposé une photo de justificatif sans les chiffres' : ' a déposé une charge : ' + four + ' (' + eur(ttc) + ')'), { v: 'dos', d, t: 'charges', m: dt.slice(0, 7) });
    logA(d, nofig ? 'a déposé une photo de justificatif sans les chiffres' : 'a déposé la charge « ' + four + ' » (' + eur(ttc) + ')');
  }
  tick(1); closeModal(); toast(cab ? 'Charge enregistrée et validée' : 'Charge déposée : le cabinet la reçoit aussitôt', 'ok'); render();
});

/* ------------------------------------------------------------------ validation par le cabinet */
function chTot(L, nd, rc) {
  const ht = L.reduce((s, l) => s + l.ht, 0), tv = L.reduce((s, l) => s + tvr(l.ht, l.r), 0), k = NDF[nd] || 0;
  const ded = rc ? tv : L.reduce((s, l) => s + rnd(tvr(l.ht, l.r) * (1 - k)), 0);
  return `<div class="kv3"><span>Total HT</span><b>${eur(ht)}</b><span>TVA</span><b>${eur(tv)}</b><span>TVA récupérable</span><b>${eur(ded)}</b>${tv - ded ? `<span>Non récupérable, ajoutée à la charge</span><b>${eur(tv - ded)}</b>` : ''}<span>Total ${rc ? 'de la facture' : 'TTC'}</span><b>${eur(rc ? ht : ht + tv)}</b></div>` +
    (nd && NDTXT[nd] ? `<p class="muted small">${ic('shield', 14)} ${esc(NDTXT[nd])}</p>` : '') + (rc ? `<p class="muted small">${ic('info', 14)} Autoliquidation : la TVA est due et déductible du même montant.</p>` : '');
}
function lineRows(L, d, nm = 'chcalc') {
  return L.map((l, i) => `<div class="pl-row"><input type="hidden" name="a${i}" value="${l.a || ''}"><label class="fl sm"><span>Montant HT${L.length > 1 ? ' · ligne ' + (i + 1) : ''}</span><input name="ht${i}" inputmode="decimal" value="${l.ht ? inEur(l.ht) : ''}" data-i="${nm}" autocomplete="off"></label><label class="fl xs"><span>TVA</span><select name="r${i}" data-i="${nm}">${rateOpts(l.r, d)}</select></label></div>`).join('');
}
A.chval = affichage(ds => {
  const p = S.PC.find(x => x.id === ds.id); if (!p) return;
  if (!can('prod')) return toast('Votre rôle ne permet pas de valider.', 'warn');
  const d = p.d, multi = (ETABS[d] || []).length > 1, ty = p.ty || accType(((p.l || [])[0] || {}).a) || 'autres', nofig = !(p.l || []).length;
  const L = nofig ? [{ a: CHG_ACC[ty], ht: 0, r: 20 }] : p.l;
  openModal(nofig ? 'Compléter et valider la charge' : 'Valider la charge', `<div class="pgrid m"><div class="pdoc">${docPreview(p)}</div><form data-f="chval" id="f-chval" class="stack"><input type="hidden" name="id" value="${p.id}"><input type="hidden" name="n" value="${L.length}">
     <label class="fl"><span>Fournisseur</span><input name="four" value="${esc(p.four || '')}" ${nofig ? 'placeholder="Lu sur la photo"' : ''}></label>
     <label class="fl"><span>Type de charge</span><select name="ty" data-c="chty">${tyOptions(ty)}</select></label>
     ${multi ? `<label class="fl"><span>Établissement</span><select name="mg">${ETABS[d].map(m => `<option value="${m[0]}"${m[0] === p.mg ? ' selected' : ''}>${esc(m[1])}</option>`).join('')}</select></label>` : ''}
     ${lineRows(L, d)}
     ${p.rc ? '' : `<label class="fl"><span>Récupération de la TVA</span><select name="nd" data-i="chcalc">${ndOptions(p.nd)}</select></label>`}
     <div class="chtot">${chTot(L, p.nd, p.rc)}</div>${bkCheck(p)}
     <label class="fl"><span>Note pour la société (facultatif)</span><input name="note" placeholder="Visible dans le détail de la charge"></label>
   </form></div>`, btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-chval">${ic('check', 16)}Valider et comptabiliser</button>`, 'wide');
});
I.chcalc = affichage(el => {
  const f = el.closest('form'), n = +f.querySelector('[name=n]').value, p = S.PC.find(x => x.id === (f.querySelector('[name=id]') || {}).value);
  const L = Array.from({ length: n }, (_, i) => ({ ht: pc2(f.querySelector(`[name=ht${i}]`).value), r: parseFloat(f.querySelector(`[name=r${i}]`).value) || 0 }));
  const nd = f.querySelector('[name=nd]');
  f.querySelector('.chtot').innerHTML = chTot(L, nd ? nd.value : null, p ? p.rc : null);
});
CH.chty = affichage(el => { const f = el.closest('form'), nd = f.querySelector('[name=nd]'); if (!nd) return; const a = autoNd(el.value); nd.value = a || (['hebergement', 'vehicule_tourisme', 'cadeaux'].includes(el.value) ? nd.value : ''); I.chcalc(el); });
F.chval = ecrit('transition.b', f => {
  const p = S.PC.find(x => x.id === f.get('id')); if (!p || p.st !== 'todo') return;
  const d = p.d, ty = f.get('ty'), n = +f.get('n'), ty0 = p.ty || accType(((p.l || [])[0] || {}).a);
  const L = Array.from({ length: n }, (_, i) => ({ a: (ty === ty0 && f.get('a' + i)) ? f.get('a' + i) : CHG_ACC[ty], ht: pc2(f.get('ht' + i)), r: parseFloat(f.get('r' + i)) || 0 }));
  if (!L.some(l => l.ht)) return toast('Indiquez le montant hors taxes.', 'warn');
  const before = JSON.stringify([ty0, p.nd || '', (p.l || []).map(l => [l.ht, l.r])]);
  p.ty = ty; p.l = L; p.four = (f.get('four') || '').trim() || p.four || 'Fournisseur'; p.nd = f.get('nd') || null; if (f.get('mg')) p.mg = f.get('mg');
  if (p.ttc == null || p.sc) p.ttc = L.reduce((s, l) => s + l.ht + (p.rc ? 0 : tvr(l.ht, l.r)), 0);
  if (!p.num) p.num = 'Ticket du ' + fds(p.dt || TODAY);
  let e; try { e = bookPiece(p); } catch (err) { return toast(esc(err.message), 'warn'); }
  const changed = before !== JSON.stringify([ty, p.nd || '', L.map(l => [l.ht, l.r])]), note = (f.get('note') || '').trim();
  if (e.ch) { if (note) e.ch.note = note; if (changed && (p.l || []).length) e.ch.adj = 1; }
  const bid = f.get('bk'); if (bid) { const b = S.B.find(x => x.id === bid); if (b) applyBank(b); }
  S.req.filter(q => q.pc === p.id && q.st !== 'done' && q.st !== 'cancel').forEach(q => { q.st = 'closed'; });
  notify('soc:' + d, qui().n + ' a validé la charge « ' + p.four + ' » (' + eur(p.ttc) + ')' + (p.nd ? ' · TVA ' + (p.nd === 'carb80' ? 'récupérable à 80 %' : 'non récupérable') : ''), { v: 'fin', t: 'charges', m: (p.dt || TODAY).slice(0, 7) }); S.nt[0].mg = p.mg || null;
  logA(d, 'a validé la charge « ' + p.four + ' » (' + tyLab(ty).toLowerCase() + ', ' + eur(p.ttc) + ')' + (bid ? ' et rapproché le paiement' : ''));
  tick(2); closeModal(); toast('Charge validée et comptabilisée (' + esc(e.p) + ')', 'ok'); render();
});

/* ------------------------------------------------------------------ renvoi à la société, correction, retrait */
A.chrenv = affichage(ds => {
  const p = S.PC.find(x => x.id === ds.id); if (!p) return;
  const nofig = !(p.l || []).length, why = ['Facture au nom d’un particulier, pas de la société', 'Montant ou date illisible', 'Mentions obligatoires manquantes (SIREN, numéro de TVA, adresse)', 'Dépense personnelle', 'Autre motif'];
  openModal('Renvoyer la charge à la société', `<form data-f="chrenv" id="f-chrenv" class="stack"><input type="hidden" name="id" value="${p.id}"><p><b>${esc(p.four || 'Photo sans chiffres')}</b>${p.ttc ? ' · ' + eur(p.ttc) : ''} · déposée par ${esc(p.by)} le ${fd(p.recu)}</p>
    <label class="fl"><span>Motif</span><select name="why">${why.map((w, i) => `<option${(nofig ? i === 1 : i === 0) ? ' selected' : ''}>${w}</option>`).join('')}</select></label>
    <label class="fl"><span>Explication pour la société</span><textarea name="tx" rows="4" required>${nofig ? 'Pouvez-vous recopier le fournisseur, la date et le montant de ce ticket ? La photo ne permet pas de les lire.' : 'Pouvez-vous demander une facture au nom de ' + esc(DOS[p.d].nom) + ' (avec son numéro SIREN) et la déposer ici ? Sans elle, la TVA ne peut pas être récupérée.'}</textarea></label>
    <p class="muted small">${ic('info', 14)} La charge passe à « ↩ Renvoyée » chez la société, avec votre explication, et une demande apparaît dans « À faire ».</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-chrenv">${ic('send', 16)}Renvoyer</button>`);
});
F.chrenv = ecrit('transition.pc', f => {
  const p = S.PC.find(x => x.id === f.get('id')); if (!p) return;
  const d = p.d, tx = (f.get('tx') || '').trim() || f.get('why');
  p.st = 'renv'; p.renv = { par: qui().n, by: S.per, dt: TODAY, at: stamp(), why: f.get('why'), motif: tx };
  S.req.unshift({ id: uid('q'), d, ty: 'chg', pc: p.id, by: S.per, at: stamp(), st: 'open', due: addDays(TODAY, 7), ti: 'Charge renvoyée : ' + (p.four || 'photo sans chiffres') + (p.ttc ? ' (' + eur(p.ttc) + ')' : ''), tx });
  notify('soc:' + d, qui().n + ' vous a renvoyé une charge : ' + f.get('why').toLowerCase(), { v: 'fin', t: 'charges', m: (p.dt || TODAY).slice(0, 7) }); S.nt[0].mg = p.mg || null;
  logA(d, 'a renvoyé à la société la charge « ' + (p.four || 'photo sans chiffres') + ' » (' + f.get('why').toLowerCase() + ')'); tick(1); closeModal(); toast('Charge renvoyée : la société voit votre explication', 'ok'); render();
});
const FIXF = { pc36: 'facture-casque-audio-SAS-Mobile-Express.pdf' };
A.chfix = ecrit('transition.ctypes', ds => {
  const p = S.PC.find(x => x.id === ds.id); if (!p || p.st !== 'renv') return;
  if (!(p.l || []).length) return A.chsc(ds);
  openModal('Corriger et redéposer', `<form data-f="chfix" id="f-chfix" class="stack"><input type="hidden" name="id" value="${p.id}">
    ${callout('bad', 'Motif du cabinet', '« ' + esc(p.renv.motif) + ' »')}
    <div class="attrow"><label class="b q s filebtn">${ic('clip', 16)}Joindre le justificatif corrigé<input type="file" name="file" accept=".pdf,image/*" data-c="upfile"></label><span class="fname muted small"></span>
    <label class="chk"><input type="checkbox" name="sample" value="1" checked><span>Joindre l’exemple « ${esc(FIXF[p.id] || 'justificatif-corrige.pdf')} »</span></label></div>
    <label class="fl"><span>Message au cabinet (facultatif)</span><textarea name="tx" rows="2">${p.id === 'pc36' ? 'Voici la facture refaite au nom de SAS Mobile Express, avec le SIREN.' : ''}</textarea></label></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-chfix">${ic('upload', 16)}Redéposer</button>`);
});
F.chfix = ecrit('transition.pc', f => {
  const p = S.PC.find(x => x.id === f.get('id')); if (!p || p.st !== 'renv') return;
  const d = p.d, file = f.get('file'), fn = file && file.name ? file.name : f.get('sample') ? (FIXF[p.id] || 'justificatif-corrige.pdf') : '';
  if (!fn) return toast('Joignez le justificatif corrigé.', 'warn');
  const tx = (f.get('tx') || '').trim();
  p.renv.fix = { by: S.per, at: stamp(), fn, tx }; p.st = 'todo'; p.fn = fn; p.recu = TODAY; p.conf = 97;
  if (p.id === 'pc36') { p.four = 'Boutique en ligne'; p.note = 'Facture refaite au nom de SAS Mobile Express, avec son SIREN : la TVA est récupérable.'; }
  S.req.filter(q => q.pc === p.id && q.st === 'open').forEach(q => { q.st = 'answered'; q.ans = { by: S.per, at: stamp(), tx: tx || 'Justificatif corrigé redéposé.', att: [fn] }; });
  notify('cab:' + d, qui().n + ' a redéposé la charge « ' + p.four + ' » corrigée', { v: 'dos', d, t: 'charges', m: p.dt.slice(0, 7) });
  logA(d, 'a redéposé la charge « ' + p.four + ' » corrigée (' + fn + ')'); tick(1); closeModal(); toast('Charge redéposée : elle repasse « À valider » au cabinet', 'ok'); render();
});
const SCPF = { pc35: { four: 'Parking Saint-Ambroise', ttc: 1250, r: 20, ty: 'transport_personnes', dt: '2027-11-30' } };
A.chsc = affichage(ds => {
  const p = S.PC.find(x => x.id === ds.id); if (!p) return;
  const pf = SCPF[p.id] || { four: '', ttc: 0, r: 20, ty: 'autres', dt: p.dt || TODAY };
  openModal('Compléter les chiffres', `<div class="pgrid m"><div class="pdoc">${docPreview(p)}</div><form data-f="chsc" id="f-chsc" class="stack"><input type="hidden" name="id" value="${p.id}">
   ${p.st === 'renv' ? callout('bad', 'Demande du cabinet', '« ' + esc(p.renv.motif) + ' »') : `<p class="muted small">${ic('info', 14)} Recopiez ce qui est écrit sur le ticket : le cabinet vérifie ensuite et valide.</p>`}
   <label class="fl"><span>Fournisseur</span><input name="four" value="${esc(pf.four)}" required></label>
   <label class="fl"><span>Type de charge</span><select name="ty">${tyOptions(pf.ty)}</select></label>
   <div class="fgrid"><label class="fl sm"><span>Date</span><input type="date" name="dt" value="${pf.dt}"></label>
   <label class="fl sm"><span>Montant TTC</span><input name="ttc" inputmode="decimal" value="${pf.ttc ? inEur(pf.ttc) : ''}" required></label>
   <label class="fl xs"><span>TVA</span><select name="r">${rateOpts(pf.r, p.d)}</select></label></div></form></div>`,
   btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-chsc">${ic('send', 16)}Envoyer au cabinet</button>`, 'wide');
});
F.chsc = ecrit('transition.pc', f => {
  const p = S.PC.find(x => x.id === f.get('id')); if (!p) return;
  const ty = f.get('ty'), r = parseFloat(f.get('r')) || 0, ttc = pc2(f.get('ttc')), four = (f.get('four') || '').trim(), dt = f.get('dt') || p.dt || TODAY;
  if (!ttc || !four) return toast('Indiquez le fournisseur et le montant TTC.', 'warn');
  const ht = r ? rnd(ttc / (1 + r / 100)) : ttc;
  Object.assign(p, { four, ty, ttc, dt, ech: dt, num: 'Ticket du ' + fds(dt), l: [{ a: CHG_ACC[ty], ht, r }], lib: tyLab(ty) + ' · ' + four, conf: 100 });
  const nd = autoNd(ty, ttc); if (nd) p.nd = nd;
  if (p.st === 'renv') { p.st = 'todo'; p.renv.fix = { by: S.per, at: stamp(), tx: 'Chiffres complétés' }; S.req.filter(q => q.pc === p.id && q.st === 'open').forEach(q => { q.st = 'answered'; q.ans = { by: S.per, at: stamp(), tx: 'Chiffres complétés : ' + four + ', ' + eur(ttc) + '.' }; }); }
  notify('cab:' + p.d, qui().n + ' a complété les chiffres d’une charge : ' + four + ' (' + eur(ttc) + ')', { v: 'dos', d: p.d, t: 'charges', m: dt.slice(0, 7) });
  logA(p.d, 'a complété les chiffres de la charge « ' + four + ' » (' + eur(ttc) + ')'); tick(1); closeModal(); toast('Chiffres envoyés : la charge passe « À valider » au cabinet', 'ok'); render();
});
A.chdel = ecrit('transition.pc', ds => {
  const p = S.PC.find(x => x.id === ds.id); if (!p || p.st !== 'todo') return;
  p.st = 'del'; p.del = { by: S.per, at: stamp() };
  logA(p.d, 'a retiré la charge « ' + (p.four || 'photo') + ' » avant sa validation'); tick(1); toast('Charge retirée', 'ok'); render();
});
A.chcorr = affichage(ds => {
  if (!can('prod')) return toast('Votre rôle ne permet pas de corriger.', 'warn');
  const x = chargesOf(ds.d).find(y => y.k === ds.k); if (!x || !x.e || !x.e.ch) return;
  const e = x.e, c = e.ch, d = e.d, p = S.PC.find(y => y.id === e.pc);
  const rg = [20, 10, 8.5, 5.5, 2.1, 0].find(r => tvr(c.ht, r) === c.tva);
  const L = p && (p.l || []).length ? p.l : [{ a: CHG_ACC[c.ty], ht: c.ht, r: rg != null ? rg : 20 }];
  const dec = declared(d, e.dt);
  openModal('Corriger une charge validée', `<form data-f="chcorr" id="f-chcorr" class="stack"><input type="hidden" name="e" value="${e.id}"><input type="hidden" name="n" value="${L.length}">
    <p><b>${esc(c.four || x.four)}</b> · ${esc(e.p)} du ${fd(e.dt)} · validée ${c.vat ? ftime(c.vat) : ''} par ${esc(pname(c.vby || ''))}</p>
    <label class="fl"><span>Type de charge</span><select name="ty" data-c="chty">${tyOptions(c.ty)}</select></label>
    ${lineRows(L, d)}
    ${p && p.rc ? '' : `<label class="fl"><span>Récupération de la TVA</span><select name="nd" data-i="chcalc">${ndOptions(p ? p.nd : null)}</select></label>`}
    <div class="chtot">${chTot(L, p ? p.nd : null, p ? p.rc : null)}</div>
    <label class="fl"><span>Motif de la correction (obligatoire, visible par la société)</span><textarea name="motif" rows="2" required></textarea></label>
    ${callout('info', 'Comment la correction est enregistrée', 'L’écriture validée n’est pas supprimée : Piliqi passe une extourne et une nouvelle écriture' + (dec ? ', datées du ' + fd(TODAY) + ' car la TVA de la période d’origine est déjà déclarée (régularisation sur la prochaine déclaration).' : ', à la date d’origine (période pas encore déclarée).'))}</form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-chcorr">${ic('check', 16)}Corriger</button>`, 'wide');
});
F.chcorr = ecrit('transition.e', f => {
  const e = S.E.find(x => x.id === f.get('e')); if (!e || !e.ch || e.ch.annul) return;
  const motif = (f.get('motif') || '').trim(); if (!motif) return toast('Le motif de la correction est obligatoire.', 'warn');
  const d = e.d, c = e.ch, p = S.PC.find(x => x.id === e.pc), ty = f.get('ty'), n = +f.get('n');
  const L = Array.from({ length: n }, (_, i) => ({ a: (ty === c.ty && f.get('a' + i)) ? f.get('a' + i) : CHG_ACC[ty], ht: pc2(f.get('ht' + i)), r: parseFloat(f.get('r' + i)) || 0 }));
  if (!L.some(l => l.ht)) return toast('Indiquez le montant hors taxes.', 'warn');
  const dt = declared(d, e.dt) ? TODAY : e.dt;
  const xt = addEntry(d, 'OD', dt, 'EXT-' + e.p, 'Extourne · ' + e.lib, e.l.map(l => { const o = Object.assign({}, l); delete o.x; delete o.ech; const dd = o.d; o.d = o.c; o.c = dd; if (!o.d) delete o.d; if (!o.c) delete o.c; return o; }), Object.assign({ xt: 1, orig: e.id }, e.mg ? { mg: e.mg } : {}));
  const t = (e.l.find(l => l.t) || {}).t;
  const tmp = Object.assign({}, p || { id: 'c' + e.id, d, kind: 'achat', four: c.four, lib: e.lib.split(' · ').slice(1).join(' · ') || tyLab(ty), src: e.src, by: c.by, num: e.p }, { l: L, ty, nd: f.get('nd') || null, st: 'todo', mg: c.mg || e.mg || null });
  const ne = bookPiece(tmp, { motif, dt, t });
  if (ne.ch) { ne.ch.prev = e.id; ne.ch.by = c.by; ne.ch.vby = c.vby; ne.ch.vat = c.vat; }
  e.ch.annul = { by: S.per, at: stamp(), motif, ne: ne.id, xt: xt.id };
  if (p) p.e = ne.id;
  notify('soc:' + d, qui().n + ' a corrigé la charge « ' + (c.four || '') + ' » : ' + motif, { v: 'fin', t: 'charges', m: dt.slice(0, 7) }); S.nt[0].mg = c.mg || null;
  logA(d, 'a corrigé la charge « ' + (c.four || '') + ' » (' + motif + ')'); tick(2); closeModal(); toast('Correction enregistrée : extourne ' + esc(xt.p) + ' et nouvelle écriture ' + esc(ne.p), 'ok'); render();
});
A.chview = affichage(ds => {
  const x = chargesOf(ds.d).find(y => y.k === ds.k); if (!x) return;
  const p = x.p || (x.e && x.e.pc && S.PC.find(y => y.id === x.e.pc)), c = x.e && x.e.ch, H = [];
  if (p) H.push([p.recu || p.dt, (p.src === 'pa' ? 'Reçue de la plateforme agréée' : 'Déposée par ' + (p.by || 'la société')) + (p.fn ? ' · ' + p.fn : '')]);
  if (p && p.renv) { H.push([p.renv.at || p.renv.dt, 'Renvoyée par ' + (p.renv.par || pname(p.renv.by)) + ' : « ' + p.renv.motif + ' »']); if (p.renv.fix) H.push([p.renv.fix.at, 'Corrigée par ' + pname(p.renv.fix.by) + (p.renv.fix.fn ? ' · ' + p.renv.fix.fn : '')]); }
  if (c && c.vat) H.push([c.vat, 'Validée par ' + pname(c.vby) + (c.adj ? ' (type, montant ou TVA ajustés)' : '') + (c.note ? ' : « ' + c.note + ' »' : '')]);
  if (c && c.prev) { const o = S.E.find(y => y.id === c.prev); if (o && o.ch && o.ch.annul) H.push([o.ch.annul.at, 'Corrigée par ' + pname(o.ch.annul.by) + ' : « ' + o.ch.annul.motif + ' » · extourne de ' + o.p]); }
  const kv = `<ul class="kv"><li><span>État</span><span class="cst ${CST[x.st][2]}"><b aria-hidden="true">${CST[x.st][0]}</b>${CST[x.st][1]}</span></li><li><span>Type</span><span>${esc(tyLab(x.ty))}</span></li>${x.mg ? `<li><span>Établissement</span><span>${esc(etabLab(ds.d, x.mg))}</span></li>` : ''}<li><span>Date</span><span>${x.dt ? fd(x.dt) : '—'}</span></li>${x.st !== 'sc' ? `<li><span>Hors taxes</span><b>${eur(x.ht)}</b></li><li><span>TVA</span><span>${eur(x.tva)}</span></li><li><span>TVA récupérable</span><b>${eur(x.ded)}</b></li><li><span>TTC</span><b>${eur(x.ttc)}</b></li>` : ''}<li><span>Origine</span><span>${esc(x.or === 'pa' ? COR.pa : x.or === 'client' ? (x.by ? 'Déposée par ' + x.by : COR.client) : COR.cab)}</span></li></ul>`;
  const hist = H.length ? `<h3>Historique</h3><ul class="log">${H.sort((a, b) => String(a[0]).localeCompare(String(b[0]))).map(h => `<li><span>${esc(h[1])}<small>${String(h[0]).includes('T') ? ftime(h[0]) : fd(h[0])}</small></span></li>`).join('')}</ul>` : '';
  openModal(esc(x.four || 'Charge'), `<div class="pgrid m"><div class="pdoc">${p && p.kind === 'achat' ? docPreview(p) : `<div class="photo">${ic('book', 36)}<b>Écriture du cabinet</b><span>${esc(x.e ? x.e.lib : '')}</span></div>`}</div><div>${kv}${hist}${x.e ? `<h3>Écriture ${esc(x.e.p)} du ${fd(x.e.dt)}</h3>${entryLines(x.e)}` : ''}</div></div>`, btn('Fermer', 'mclose', {}, 'q'), 'wide');
});

/* ================================================================== PIÈCES DES BOUTIQUES */
function zExplain(z) {
  const P = ['Ventes ventilées par nature et par taux (' + z.tx.filter(t => t.t).map(t => rateL(t.r)).join(', ') + ')'];
  const tv = z.occ.reduce((s, o) => s + o.tva, 0), mb = z.occ.reduce((s, o) => s + o.mb, 0);
  if (z.occ.length) P.push('occasions au régime de la marge : ' + eur(tv) + ' de TVA sur une marge de ' + eur(mb) + ' HT (445713)');
  if (z.man) P.push('recharges encaissées pour l’opérateur, hors chiffre d’affaires (467400)');
  if (z.dep) P.push('part des déposants à leur reverser (467500)');
  if (z.bon) P.push('bonus réparation à recevoir de l’éco-organisme (467300)');
  if (z.oss) P.push('TVA des ventes à distance dans l’Union déclarée au guichet unique (445718)');
  return P.join(' ; ') + '.';
}
function zTicket(p) {
  const z = zNorm(p.z), d = p.d, mg = p.mg || z.mg;
  const rows = z.l.map(l => `<dt>${esc(accLab(l.a))} HT</dt><dd>${n2(l.ht)}</dd>`).join('');
  const tx = z.tx.filter(t => t.t).map(t => `<dt>TVA ${rateL(t.r)} sur ${n2(t.b)}</dt><dd>${n2(t.t)}</dd>`).join('');
  const occ = z.occ.map(o => `<dt>${esc(accLab(o.acc))} (régime de la marge) TTC</dt><dd>${n2(o.ttc)}</dd><dt class="sub">dont TVA sur marge</dt><dd class="sub">${n2(o.tva)}</dd>`).join('');
  const man = z.man ? `<dt>Recharges vendues pour l’opérateur</dt><dd>${n2(z.man)}</dd>` : '';
  const dep = z.dep ? `<dt>Ventes des déposants TTC</dt><dd>${n2(z.dep.ttc)}</dd><dt class="sub">dont à reverser aux déposants</dt><dd class="sub">${n2(z.dep.rev)}</dd>` : '';
  const oss = z.oss ? `<dt>Ventes à distance UE (OSS) HT</dt><dd>${n2(z.oss)}</dd><dt class="sub">dont TVA des pays de l’Union</dt><dd class="sub">${n2(z.osst)}</dd>` : '';
  const bon = z.bon ? `<dt>Bonus réparation (à recevoir)</dt><dd>${n2(z.bon)}</dd>` : '';
  return `<div class="ticket"><div class="tk-h"><b>${esc(DOS[d].court.toUpperCase())}</b><small>${mg ? esc(etabLab(d, mg)) + ' · ' : ''}Rapport Z n° ${z.n} · ${esc(z.per)}</small></div><dl>${rows}${tx}${occ}${man}${dep}${oss}${bon}<dt class="tt">TOTAL ENCAISSÉ</dt><dd class="tt"><mark>${n2(z.tot)}</mark></dd><dt>dont espèces</dt><dd>${n2(z.esp)}</dd><dt>dont carte bancaire</dt><dd>${n2(z.cb)}</dd></dl></div><p class="muted small">${ic('bolt', 14)} Données transmises par la caisse certifiée : rien à lire ni à ressaisir. Le e-reporting de ces ventes est parti par la plateforme agréée.</p>`;
}
function docPreview(p) {
  if (p.kind === 'zt') return zTicket(p);
  if (p.kind === 'achat' && !(p.l || []).length) return `<div class="photo">${ic('receipt', 36)}<b>${esc(p.fn)}</b><span>Photo déposée par ${esc(p.by)} le ${fd(p.recu)}</span><small>Les montants ne sont pas lisibles : ils doivent être complétés.</small></div>`;
  if (p.rc) return `<div class="einv">${ic('info', 14)} Facture d’un fournisseur établi ${p.rc === 'imp' ? 'hors de l’Union' : 'dans l’Union'}${p.vat ? ' (' + esc(p.vat) + ')' : ''} : sans TVA française</div>` + docPreviewBase(Object.assign({}, p, { l: p.l.map(l => Object.assign({}, l, { r: 0 })) }));
  return docPreviewBase(p);
}
function pcTot(p, L, nd) {
  const ht = L.reduce((s, l) => s + l.ht, 0), tv = L.reduce((s, l) => s + tvr(l.ht, l.r), 0), k = NDF[nd] || 0, ded = p.rc ? tv : L.reduce((s, l) => s + rnd(tvr(l.ht, l.r) * (1 - k)), 0), tt = p.rc ? ht : ht + tv;
  return `<div class="kv3"><span>Total HT</span><b>${eur(ht)}</b><span>${p.rc ? 'TVA autoliquidée' : 'TVA'}</span><b>${eur(tv)}</b><span>TVA déductible</span><b>${eur(ded)}</b>${tv - ded ? `<span>Non récupérable</span><b>${eur(tv - ded)}</b>` : ''}<span>Total ${p.rc ? 'de la facture' : 'TTC'}</span><b>${eur(tt)}</b></div>` +
    (p.ttc == null ? '' : tt === p.ttc ? `<p class="okline">${ic('check', 14)} Concorde avec le total du document</p>` : `<p class="badline">${ic('warn', 14)} Écart de ${eur(tt - p.ttc)} avec le total du document (${eur(p.ttc)})</p>`) +
    (nd && NDTXT[nd] ? `<p class="muted small">${ic('shield', 14)} ${esc(NDTXT[nd])}</p>` : '');
}
const RCL = { aic: ['acquisition intracommunautaire de biens', 'lignes B2 et 17'], ue: ['prestation de services d’un prestataire de l’Union', 'ligne A3'], imp: ['importation', 'base en ligne A4, TVA en lignes I1 à I6'] };
function proposal(p) {
  const d = p.d, w = can('prod');
  if (p.kind === 'zt') {
    const L = zLines(p.z), z = zNorm(p.z), ds = L.reduce((s, l) => s + (l.d || 0), 0), cs = L.reduce((s, l) => s + (l.c || 0), 0);
    return `<form class="prop" data-f="book"><input type="hidden" name="pid" value="${p.id}"><h3>Écriture proposée · journal des ventes</h3>${entryLines({ d, l: L })}
      ${ds === cs && ds === z.tot ? `<p class="okline">${ic('check', 14)} Équilibrée et conforme au total du Z (${eur(z.tot)})</p>` : `<p class="badline">${ic('warn', 14)} Écart de ${eur(ds - cs)} avec le total du Z</p>`}
      <p class="muted small">${ic('spark', 14)} ${esc(zExplain(z))}</p><div class="acts"><button class="b p" type="submit"${w ? '' : ' disabled'}>${ic('check', 16)}Valider l’écriture</button></div></form>`;
  }
  if (p.kind === 'achat' && !(p.l || []).length) return `<div class="prop">${callout('warn', 'Pièce sans chiffres', esc(p.by) + ' a déposé une photo sans montants. Complétez-la vous-même, ou renvoyez-la pour que la société recopie les chiffres.')}<div class="acts">${btn(ic('pen', 16) + 'Compléter et valider', 'chval', { id: p.id }, 'p', !w)}${btn('Renvoyer à la société', 'chrenv', { id: p.id }, 'q', !w)}</div></div>`;
  if (p.kind === 'achat' && (p.rc || p.nd || p.ty || DOS[d].shop)) {
    const isChg = (p.l || []).some(l => accType(l.a));
    const accOpts = a => (ACC_CHG.includes(a) ? ACC_CHG : [a].concat(ACC_CHG)).map(k => `<option value="${k}"${k === a ? ' selected' : ''}>${k} · ${esc(accLab(k))}</option>`).join('');
    const rows = p.l.map((l, i) => `<div class="pl-row"><label class="fl"><span>Compte</span><select name="a${i}" data-i="pcalc">${accOpts(l.a)}</select></label><label class="fl sm"><span>Montant HT</span><input name="ht${i}" inputmode="decimal" value="${inEur(l.ht)}" data-i="pcalc" autocomplete="off"></label><label class="fl xs"><span>TVA</span><select name="r${i}" data-i="pcalc">${rateOpts(l.r, d)}</select></label></div>`).join('');
    const ndSel = isChg && !p.rc ? `<label class="fl"><span>Récupération de la TVA</span><select name="nd" data-i="pcalc">${ndOptions(p.nd)}</select></label>` : '';
    const rcBox = p.rc ? `<div class="immo">${ic('info', 18)}<div><b>Autoliquidation : ${RCL[p.rc][0]}</b><p>La facture est hors taxes : la TVA française est calculée par la société, déclarée due (${RCL[p.rc][1]}) et déductible du même montant${p.rc === 'imp' ? ' (lignes 20 et 24)' : ' (ligne 20)'}. Effet nul sur le montant à payer.</p></div></div>` : '';
    const tacc = p.l.some(l => l.a.startsWith('2')) ? '404000' : '401000';
    const acts = `<div class="acts"><button class="b p" type="submit"${w ? '' : ' disabled'}>${ic('check', 16)}Valider l’écriture</button>${btn('Rejeter', 'rejpc', { id: p.id }, 'q', !w)}${isChg && p.src !== 'pa' ? btn('Renvoyer à la société', 'chrenv', { id: p.id }, 'q', !w) : ''}${p.src !== 'pa' ? btn('Poser une question', 'askpc', { id: p.id }, 'g', !w) : ''}</div>`;
    return `<form class="prop" data-f="book"><input type="hidden" name="pid" value="${p.id}"><h3>Écriture proposée · journal des achats${isChg ? ' · charge « ' + esc(tyLab(p.ty || accType(p.l[0].a))) + ' »' : ''}</h3>${rows}${ndSel}
      <div class="pl-meta"><span>Fournisseur : <b>${esc(p.t ? tiLab(d, p.t) : p.four)}</b>${p.t ? ` <span class="muted">(${p.t} · compte ${tacc})</span>` : ''}</span><span>Date ${fd(p.dt)}${p.mg ? ' · ' + esc(etabLab(d, p.mg)) : ''}</span></div>
      ${rcBox}<div class="pc-tot">${pcTot(p, p.l, p.nd)}</div>${bkCheck(p)}${p.note ? `<p class="muted small">${ic('spark', 14)} ${esc(p.note)}</p>` : ''}${acts}</form>`;
  }
  return proposalBase(p);
}
function bookedInfo(p) {
  if (p.st === 'renv') return callout('bad', 'Renvoyée à la société le ' + fd(p.renv.dt) + ' par ' + esc(p.renv.par || pname(p.renv.by)), '« ' + esc(p.renv.motif) + ' » La pièce revient ici dès que la société l’a corrigée.');
  if (p.st === 'del') return callout('', 'Retirée par la société', 'Retirée ' + ftime(p.del.at) + ' par ' + esc(pname(p.del.by)) + ', avant sa validation.');
  return bookedInfoBase(p);
}
function pieceRow(p, sel, f) {
  const s = SRCL[p.src] || SRCL.client, nofig = p.kind === 'achat' && !(p.l || []).length, mg = p.mg || (p.z && p.z.mg);
  const fl = [p.dup && p.st === 'todo' ? chip('Doublon', 'bad s') : '', nofig ? chip('Sans chiffres', 'warn s') : '', p.rc ? chip('Autoliquidation', 'info s') : '', p.nd ? chip(p.nd === 'carb80' ? 'TVA à 80 %' : 'TVA non récupérable', 'warn s') : '',
    mg && (ETABS[p.d] || []).length > 1 ? chip(esc(etabLab(p.d, mg)), 's') : '', p.immo ? chip('Immobilisation', 'info s') : '', p.conf != null && p.conf < 90 && p.src !== 'pa' && !nofig ? chip('Lecture ' + p.conf + ' %', 'warn s') : '', p.kind === 'avoir' ? chip('Avoir', 's') : '',
    p.st === 'ok' ? chip('Comptabilisée', 'ok s') : '', p.st === 'rej' ? chip('Rejetée', 's') : '', p.st === 'renv' ? chip('Renvoyée', 'bad s') : '', p.st === 'del' ? chip('Retirée', 's') : '', p.renv && p.renv.fix && p.st === 'todo' ? chip('Redéposée', 'info s') : '', p.cmt ? chip(ic('chat', 12) + 'Commentaire', 's') : ''].join('');
  return `<button class="pr2${sel && sel.id === p.id ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d: p.d, t: 'pieces', f, x: p.id }))}"><span class="srci" title="${s[0]}">${ic(s[1], 16)}</span><span class="pm"><b>${esc(p.four || 'Photo sans chiffres')}</b><small>${esc(p.num || p.fn)} · ${p.dt ? fds(p.dt) : '—'} · ${s[0]}</small><span class="fl">${fl}</span></span><span class="amt">${nofig ? '—' : eur(pieceAmt(p))}</span></button>`;
}
I.pcalc = affichage(el => {
  const f = el.closest('form'), p = S.PC.find(x => x.id === f.querySelector('[name=pid]').value); if (!p) return;
  const L = p.l.map((_, i) => ({ a: f.querySelector(`[name=a${i}]`).value, ht: pc2(f.querySelector(`[name=ht${i}]`).value), r: parseFloat(f.querySelector(`[name=r${i}]`).value) || 0 }));
  const nd = f.querySelector('[name=nd]');
  f.querySelector('.pc-tot').innerHTML = (p.rc || p.nd || p.ty || DOS[p.d].shop) ? pcTot(p, L, nd ? nd.value : null) : propTotals(L, p.ttc);
});
F.book = ecrit('transition.b', f => {
  if (!can('prod')) return toast('Votre rôle ne permet pas de comptabiliser.', 'warn');
  const p = S.PC.find(x => x.id === f.get('pid')); if (!p || p.st !== 'todo') return;
  const ov = {};
  if ((p.kind === 'achat' || p.kind === 'avoir') && (p.l || []).length) {
    ov.l = p.l.map((_, i) => ({ a: f.get('a' + i), ht: pc2(f.get('ht' + i)), r: parseFloat(f.get('r' + i)) || 0 }));
    if (!ov.l.some(l => l.ht)) return toast('Saisissez le montant hors taxes.', 'warn');
    if (f.has('nd')) { const nd = f.get('nd'); ov.nd = NDF[nd] || 0; p.nd = nd || null; }
  }
  let e; try { e = bookPiece(p, ov); } catch (err) { return toast(esc(err.message), 'warn'); }
  S.req.filter(q => ((q.ans && q.ans.pc === p.id) || q.pc === p.id) && q.st === 'answered').forEach(q => { q.st = 'closed'; });
  let msg = `Écriture <b>${esc(e.p)}</b> enregistrée`;
  const bid = f.get('bk');
  if (bid) { const b = S.B.find(x => x.id === bid); if (b && applyBank(b)) msg += ' et paiement rapproché'; }
  const what = p.kind === 'zt' ? 'le Z de caisse du ' + zNorm(p.z).per + (p.mg || p.z.mg ? ' (' + etabLab(p.d, p.mg || p.z.mg) + ')' : '') : p.kind === 'z' ? 'le Z de caisse du ' + p.z.per : p.kind === 'paie' ? 'le journal de paie de novembre' : (p.four || 'la pièce') + ' ' + (p.num || '');
  logA(p.d, 'a comptabilisé ' + what + (bid ? ' et rapproché le paiement' : ''));
  if (p.src !== 'pa' && p.src !== 'caisse') {
    if (e.ch) { notify('soc:' + p.d, qui().n + ' a validé la charge « ' + p.four + ' » (' + eur(p.ttc || 0) + ')', { v: 'fin', t: 'charges', m: (p.dt || TODAY).slice(0, 7) }); S.nt[0].mg = p.mg || null; }
    else notify('soc:' + p.d, 'Votre document « ' + p.fn + ' » a été comptabilisé', { v: 'mc', t: 'docs' });
  }
  tick(2); toast(msg, 'ok');
  const nx = S.PC.find(x => x.d === p.d && x.st === 'todo' && pieceVisible(x));
  go({ v: 'dos', d: p.d, t: 'pieces', f: 'todo', x: nx ? nx.id : undefined });
});

/* ================================================================== TVA */
function vatParts(d, p) {
  const ms = perMonths(p), V = { coll: {}, marge: 0, mb: 0, auto: 0, dMarch: 0, dChg: 0, dImmo: 0, dAuto: 0, oss: 0 };
  for (const e of S.E) {
    if (e.d !== d || e.liq || !ms.includes(e.dt.slice(0, 7))) continue;
    const march = e.l.some(l => /^60[127]/.test(l.a)), rc = e.l.some(l => /^4452/.test(l.a));
    for (const l of e.l) {
      const a = l.a, v = (l.c || 0) - (l.d || 0), r = l.r != null ? l.r : 20;
      if (a === '445713') { V.marge += v; V.mb += l.c ? (l.mb || 0) : -(l.mb || 0); }
      else if (a === '445718') V.oss += v;
      else if (a.startsWith('4457')) V.coll[r] = (V.coll[r] || 0) + v;
      else if (/^4452/.test(a)) V.auto += v;
      else if (a === '445620') V.dImmo -= v;
      else if (a === '445662' || a === '445663' || (a === '445660' && rc)) V.dAuto -= v;
      else if (/^44566/.test(a)) { if (march && !e.ch) V.dMarch -= v; else V.dChg -= v; }
    }
  }
  return V;
}
function vatBreak(d, c, p) {
  const V = vatParts(d, p), rates = Object.keys(V.coll).map(Number).sort((a, b) => b - a);
  const row = (l, v, k = '', x = '') => `<li class="${k}"><span>${l}${x ? `<small class="blk muted">${x}</small>` : ''}</span><b>${eur(v)}</b></li>`;
  const coll = rates.reduce((s, r) => s + V.coll[r], 0), due = coll + V.marge + V.auto, ded = V.dMarch + V.dChg + V.dImmo + V.dAuto, net = due - ded - c.L22;
  let h = '<ul class="kv vb">';
  rates.forEach(r => { if (V.coll[r]) h += row('TVA collectée à ' + rateL(r) + (r === 8.5 || r === 2.1 ? ' (DOM)' : ''), V.coll[r]); });
  if (V.marge) h += row('TVA sur marge des occasions', V.marge, '', eur(V.mb) + ' de marge hors taxes, calculée objet par objet');
  if (V.auto) h += row('TVA autoliquidée (achats dans l’Union, importations)', V.auto, '', 'Due et déductible du même montant');
  h += row('= TVA due', due, 'sub');
  if (V.dMarch) h += row('− TVA récupérée sur les achats de marchandises', V.dMarch);
  if (V.dChg) h += row('− TVA récupérée sur les charges', V.dChg, '', 'Charges validées par le cabinet, règles de récupération appliquées');
  if (V.dImmo) h += row('− TVA récupérée sur les investissements', V.dImmo);
  if (V.dAuto) h += row('− TVA autoliquidée, déductible', V.dAuto);
  if (c.L22) h += row('− Crédit de TVA reporté', c.L22);
  h += row(net >= 0 ? '= TVA à payer' : '= Crédit de TVA', Math.abs(net), 'tot') + '</ul>';
  if (V.oss) h += `<p class="muted small">${ic('info', 14)} Hors CA3 : ${eur(V.oss)} de TVA d’autres pays de l’Union sur les ventes à distance, déclarés au guichet unique (OSS).</p>`;
  return { html: h, net };
}
function pgTva(d, r, mode) {
  const D = DOS[d], p = curPer(d), T = (S.tva[d] || {})[p] || { st: 'todo' }, st = T.st, cab = mode === 'cab', mir = r.v === 'mir';
  /* une société sans cabinet lié n'a pas de déclaration préparée par un cabinet : sa page TVA garde le crédit de TVA */
  if (!cab && !mir && (S.L[d] || {}).st !== 'liee') return pageHead('TVA', 'Le crédit de TVA de ' + esc(D.nom) + ' : le point de départ du report de sa TVA, que PILIQI calcule chaque mois sur la page « Charges ».') + messageCreditTva(d, mode) + blocCreditTva(d, mode);
  const cur = ca3(d, p), snap = T.snap || cur, open = perOpen(d), due = perDue(d);
  const changed = !!T.snap && (T.snap.L32 !== cur.L32 || (T.snap.L27 || 0) !== (cur.L27 || 0)) && !['acc', 'edi'].includes(st);
  const pd = pendingVat(d, p), vb = vatBreak(d, cur, p), est = vb.net + pd.net;
  let h = (!cab && !mir) ? pageHead('TVA', esc(D.nom) + ' · ' + (D.tvaPer === 'T' ? 'CA3 trimestrielle' : 'CA3 mensuelle') + ', préparée par le cabinet, déposée après votre accord. Vous voyez le même écran que votre comptable.') : '';
  /* le crédit de TVA attend un geste : on le dit en haut, son bloc est plus bas */
  h += messageCreditTva(d, mode);
  const big = `<div class="big-amt"><small>${open ? (est < 0 ? 'Estimation à date · crédit' : 'Estimation à date') : (snap.L27 && !snap.L32) ? 'Crédit de TVA' : 'Montant à payer'}</small><b>${eur(open ? Math.abs(est) : (snap.L32 || snap.L27))}</b></div>`;
  h += `<div class="ph2"><div><h2>TVA ${perNom(d)} 2027 · CA3</h2><p class="sub">${esc(perLab(p))} · échéance le ${fdl(due)}</p></div>${big}</div>`;
  h += `<div class="tiles">${tile('Selon la comptabilité', eur(Math.abs(vb.net)), (vb.net < 0 ? 'Crédit' : 'À payer') + ' · écritures validées')}${tile('Avec les pièces en attente', eur(Math.abs(est)), (est < 0 ? 'Crédit' : 'À payer') + ' · ' + (pd.n ? plural(pd.n, 'pièce') + ' pas encore validée' + (pd.n > 1 ? 's' : '') : 'aucune pièce en attente'), pd.n ? 'warn' : '')}${tile('État de la déclaration', open ? 'Période en cours' : TVA_ST[st][0], open ? 'Préparée en janvier' : T.okAt ? 'Accord donné ' + ftime(T.okAt) : '')}${tile('Échéance', fd(due), 'Dans ' + plural(Math.max(0, days(TODAY, due)), 'jour'))}</div>`;
  if (open) h += callout('info', 'Période en cours : ' + perLab(p), 'La déclaration sera préparée début janvier à partir d’octobre, novembre et décembre, ' + (cab ? 'envoyée au client pour accord' : 'puis vous sera envoyée pour accord') + ' et déposée avant le ' + fd(due) + '. L’estimation se met à jour à chaque écriture.');
  else {
    h += steps(st === 'acc' ? '*' : st, TSTEPS);
    if (cab && st === 'todo') { const pend = S.PC.filter(x => x.d === d && x.st === 'todo' && pieceVisible(x) && x.dt && perMonths(p).includes(x.dt.slice(0, 7))); if (pend.length) h += callout('warn', plural(pend.length, 'pièce') + ' de la période pas encore comptabilisée' + (pend.length > 1 ? 's' : ''), 'Comptabilisez-les avant de préparer, sinon la TVA sera incomplète. Vous pouvez aussi préparer maintenant et recalculer ensuite.', goBtn('Voir les pièces', { v: 'dos', d, t: 'pieces' }, 'q s')); }
    if (changed) h += callout('warn', 'Le montant a changé depuis la préparation', `Nouveau montant ${eur(cur.L32 || cur.L27)} au lieu de ${eur(T.snap.L32 || T.snap.L27)}.${st === 'sent' || st === 'okc' ? (cab ? ' Le client devra redonner son accord.' : ' Le cabinet va recalculer et vous la renvoyer.') : ''}`, cab && can('prod') ? btn('Recalculer', 'tvarecalc', { d }, 'p s') : '');
    h += `<div class="acts">${cab ? tvaCabAct(d, T, st, changed, due) : tvaSocAct(d, T, st, due, p)}</div>`;
    if (T.okAt) h += `<p class="muted small">${ic('check', 14)} Accord donné par ${esc(pname(T.okBy))} ${ftime(T.okAt)}</p>`;
  }
  const ca3c = card('Déclaration CA3 · ' + (open ? 'estimation de la période en cours' : T.snap ? 'montants figés ' + ftime(T.at) : 'calculée en direct depuis la comptabilité'), ca3Table(d, snap));
  const how = card('Comment ce montant est calculé', vb.html + `<p class="muted small">${ic('shield', 14)} Chiffre d’affaires déclaré = chiffre d’affaires comptabilisé, à chaque période.</p>`);
  h += grid('g2w', ca3c, col(how, rulesCard(d)));
  /* le crédit de TVA, point de départ du report, juste avant l'historique des déclarations */
  h += blocCreditTva(d, mode);
  return h + card('Déclarations de TVA 2027', tvaHist(d));
}
function tvaCabAct(d, T, st, changed, due) {
  const D = DOS[d];
  if (st === 'todo') return can('prod') ? btn(ic('receipt', 16) + 'Préparer la déclaration', 'tvaprep', { d }, 'p') : '';
  if (st === 'prep') return can('prod') ? btn(ic('send', 16) + 'Envoyer au client pour accord', 'tvasend', { d }, 'p', changed) + `<span class="muted small">Le client voit la même page, avec un bouton « Donner mon accord ».</span>` : '';
  if (st === 'sent') return `<span class="muted">${ic('info', 14)} En attente de l’accord de ${esc(personne(D.dir).n)} (envoyée ${ftime(T.sentAt)})</span>`;
  if (st === 'okc') return can('edi', 1) ? btn(ic('send', 16) + 'Télétransmettre à la DGFiP', 'tvaedi', { d }, 'p', changed) : `<span class="muted">${ic('lock', 14)} Télétransmission réservée à Paul R. et Claire D.</span>` + btn('Prévenir Paul R.', 'tvaping', { d }, 'q s', !!T.ping);
  if (st === 'edi') return `<span class="muted spin">${ic('refresh', 14)} Transmission EDI-TVA en cours…</span>`;
  return `${chip('Accusé de réception n° ' + esc(T.acc), 'ok')}<span class="muted small">Déposée ${ftime(T.ediAt)} par ${esc(pname(T.ediBy))} · ${T.snap.L32 ? 'prélèvement le ' + fd(due) : 'crédit de ' + eur(T.snap.L27 || 0) + ' reporté sur la déclaration suivante'} · écriture de liquidation passée</span>`;
}
function tvaSocAct(d, T, st, due, p) {
  const sc = perimetre(), q = S.req.find(x => x.d === d && x.ty === 'tva' && x.ym === p && x.st === 'open');
  if (st === 'sent' && q) return sc.accord ? btn(ic('check', 16) + 'Donner mon accord', 'tvaok', { id: q.id }, 'p') + btn(ic('chat', 16) + 'Poser une question', 'ask', { ctx: 'TVA ' + perNom(d) }, 'q') + `<span class="muted small">Le cabinet télétransmet dès votre accord.</span>`
    : `<span class="muted">${ic('info', 14)} L’accord est donné par ${esc(personne(DOS[d].dir).n)}, propriétaire de la société.</span>`;
  if (st === 'todo' || st === 'prep') return `<span class="muted">${ic('info', 14)} ${st === 'todo' ? 'Le cabinet prépare la déclaration à partir de la comptabilité.' : 'Préparée par le cabinet : elle vous sera envoyée pour accord.'}</span>`;
  if (st === 'okc') return `<span class="muted">${ic('check', 14)} Accord donné : le cabinet télétransmet.</span>`;
  if (st === 'edi') return `<span class="muted spin">${ic('refresh', 14)} Télétransmission en cours…</span>`;
  return `${chip('Déposée · accusé n° ' + esc(T.acc), 'ok')}<span class="muted small">${T.snap.L32 ? eur(T.snap.L32) + ' prélevés le ' + fd(due) : 'Crédit de ' + eur(T.snap.L27 || 0) + ' reporté sur la déclaration suivante'}</span>`;
}
function rulesCard(d) {
  const D = DOS[d], f = D.feats || {}, R = [];
  R.push(D.tvaPer === 'T' ? 'CA3 trimestrielle : chiffre d’affaires, acquisitions taxables comprises, d’au plus 1 000 000 € l’an passé et 1 100 000 € cette année (régime simplifié supprimé au 1er janvier 2027).' : 'CA3 mensuelle' + (/option/.test(D.regime) ? ', sur option.' : ' : chiffre d’affaires de plus de 1 000 000 €.'));
  if (f.marge) R.push('Régime de la marge (CIBS, art. L. 252-12 ; ancien art. 297 A du CGI) pour les biens d’occasion achetés à des particuliers : TVA = marge TTC × 20/120, calculée objet par objet ; une marge négative ne se compense pas ; facture sans TVA apparente, avec la mention « Régime particulier – Biens d’occasion ».');
  if (f.mandat) R.push('Recharges vendues au nom et pour le compte de l’opérateur (mandat écrit, sommes en compte 467, relevé rendu à l’opérateur) : hors chiffre d’affaires, seule la commission est taxée.');
  if (f.depot) R.push('Dépôt-vente au nom du déposant (mandat signé à chaque dépôt) : seule la commission de l’établissement est taxée, le reste est dû au déposant. Vendu au nom de l’établissement, l’objet relèverait du régime de la marge.');
  if (f.dom) R.push('Martinique : taux de 8,5 % et 2,1 % (CIBS, art. L. 213-151), lignes 10 et 11 ; une seule CA3 pour les établissements de métropole et d’outre-mer. Pour la TVA, les DOM sont traités comme des pays tiers : ventes expédiées vers La Réunion ou la métropole exonérées, preuve de sortie conservée.');
  if (f.oss) R.push('Ventes à distance dans l’Union : au-delà de 10 000 € HT par an pour l’ensemble des pays, TVA du pays de l’acheteur, déclarée chaque trimestre au guichet unique (OSS) et portée en ligne E3.');
  if (f.aic || f.imp) R.push('Achats dans l’Union et importations : TVA autoliquidée, due et déductible du même montant.');
  R.push('Cadeaux : TVA récupérable jusqu’à 73 € TTC par objet, par an et par bénéficiaire. Logement ou hôtel des dirigeants et du personnel, véhicules de tourisme et leur entretien : non récupérable. Gazole et essence des véhicules de tourisme : 80 %.');
  return card('Règles appliquées', `<ul class="rl">${R.map(x => `<li>${esc(x)}</li>`).join('')}</ul><p class="muted small">${ic('shield', 14)} Règles ${RULES_V}, mises à jour automatiquement le ${fd(RULES_DT)}.</p>`);
}
function ca3Rows(d, c) {
  const D = DOS[d], f = D.feats || {};
  const R = [{ k: 'A1', l: 'Ventes et prestations de services', b: c.A1, x: 'Le total hors taxes de ce que la société a vendu sur la période' + (c.mb ? ', dont la marge des occasions' : '') + '.' }];
  if (c.A3) R.push({ k: 'A3', l: 'Achats de services auprès de prestataires de l’Union', b: c.A3, x: 'Autoliquidation : commissions de la place de marché, logiciels…' });
  if (c.A4) R.push({ k: 'A4', l: 'Importations', b: c.A4, x: 'Marchandises arrivées de pays hors de l’Union : base hors taxes ; la TVA autoliquidée va en lignes I1 à I6.' });
  if (c.B2) R.push({ k: 'B2', l: 'Acquisitions intracommunautaires', b: c.B2, x: 'Marchandises achetées à des fournisseurs de l’Union.' });
  if (c.E1) R.push({ k: 'E1', l: 'Exportations hors de l’Union', b: c.E1, x: f.dom ? 'Ventes expédiées de Fort-de-France vers La Réunion : exportations exonérées sous réserve de la preuve de sortie.' : f.exp ? 'Ventes expédiées hors de l’Union ou vers les DOM : exonérées sous réserve de la preuve de sortie.' : '' });
  if (c.E2) R.push({ k: 'E2', l: 'Autres opérations non imposables', b: c.E2, x: c.mb ? 'Occasions : la part du prix de vente qui n’est pas de la marge (le prix d’achat, ou tout le prix d’un objet vendu à perte).' : '' });
  if (c.E3) R.push({ k: 'E3', l: 'Ventes à distance taxables dans un autre État de l’Union', b: c.E3, x: 'TVA déclarée au guichet unique (OSS), hors de cette déclaration.' });
  if (c.b20) R.push({ k: '08', l: 'Taux normal de 20 %', b: c.b20, t: c.t20, x: c.mb ? 'Dont la marge hors taxes des occasions : ' + eur(c.mb) + '.' : '' });
  if (c.b10) R.push({ k: '9B', l: 'Taux réduit de 10 %', b: c.b10, t: c.t10, x: '' });
  if (c.b55) R.push({ k: '09', l: 'Taux réduit de 5,5 %', b: c.b55, t: c.t55, x: '' });
  if (c.b85) R.push({ k: '10', l: 'Taux normal des DOM, 8,5 %', b: c.b85, t: c.t85, x: 'Ventes de l’établissement de Fort-de-France.' });
  if (c.b21) R.push({ k: '11', l: 'Taux réduit des DOM, 2,1 %', b: c.b21, t: c.t21, x: 'Produits alimentaires vendus en Martinique.' });
  const IL = { 20: ['I1', '20 %'], 10: ['I2', '10 %'], 8.5: ['I3', '8,5 %'], 5.5: ['I4', '5,5 %'], 2.1: ['I5', '2,1 %'], 1.05: ['I6', '1,05 %'] };
  (c.imp || []).forEach(x => { const k = IL[x.r] || ['I1', rateL(x.r)]; R.push({ k: k[0], l: 'Importations au taux de ' + k[1], b: x.b, t: x.t, x: 'TVA autoliquidée sur les importations (pré-remplie à partir des données de la douane), déductible en ligne 20 et rappelée en ligne 24.' }); });
  R.push({ k: '16', l: 'Total de la TVA brute due', t: c.L16, sub: 1, x: 'La TVA facturée aux clients (et autoliquidée) : elle appartient à l’État.' });
  if (c.L17) R.push({ k: '17', l: 'Dont TVA sur acquisitions intracommunautaires', t: c.L17 });
  R.push({ k: '19', l: 'TVA déductible sur immobilisations', t: c.L19, x: c.L19 ? '' : 'Aucun investissement sur la période.' });
  R.push({ k: '20', l: 'TVA déductible sur autres biens et services', t: c.L20, x: 'La TVA payée sur les achats et les charges, règles de récupération appliquées.' });
  if (c.L24) R.push({ k: '24', l: 'Dont TVA déductible sur importations', t: c.L24 });
  R.push({ k: '22', l: 'Report du crédit de TVA de la période précédente', t: c.L22, x: c.L22 ? 'Crédit reporté de la déclaration précédente.' : 'Pas de crédit à reporter.' });
  R.push({ k: '23', l: 'Total de la TVA déductible', t: c.L23, sub: 1 });
  if (c.L25) R.push({ k: '25', l: 'Crédit de TVA', t: c.L25, x: 'Plus de TVA déductible que de TVA due.' });
  if (c.L27) R.push({ k: '27', l: 'Crédit à reporter', t: c.L27, x: 'Reporté sur la déclaration suivante, ou remboursé sur demande.' });
  R.push({ k: '28', l: 'TVA nette due', t: c.L28, sub: 1 });
  R.push({ k: '32', l: 'Total à payer', t: c.L32, tot: 1, x: c.L32 ? 'Prélevé sur le compte de la société à l’échéance.' : '' });
  return R;
}
function tvaHist(d) {
  const H = (SEED.TVAP || {})[d], rows = [];
  if (H) for (const k of Object.keys(H).sort().reverse()) {
    const x = H[k], per = /^T/.test(k) ? '2027-' + k : '2027-' + k.slice(1);
    rows.push({ per, base: x.A1, coll: x.L16, ded: x.L23 != null ? x.L23 : (x.L19 || 0) + (x.L20 || 0), net: x.L32 != null ? x.L32 : (x.L28 || 0), cred: x.L27 != null ? x.L27 : (x.L25 || 0), acc: x.acc });
  }
  else if (d === '0427') for (let m = 10; m >= 1; m--) { const k = '2027-' + String(m).padStart(2, '0'), h = SEED.TVAH['0427'][k]; rows.push({ per: k, base: h.base, coll: h.coll, ded: h.ded + h.immo, net: h.net, cred: 0 }); }
  else for (let m = 10; m >= 1; m--) { const k = '2027-' + String(m).padStart(2, '0'), c = ca3(d, k); rows.push({ per: k, base: c.A1, coll: c.L16, ded: c.L23, net: c.L32, cred: c.L27 }); }
  const p = curPer(d), T = (S.tva[d] || {})[p];
  if (T && T.st === 'acc' && T.snap) rows.unshift({ per: p, base: T.snap.A1, coll: T.snap.L16, ded: T.snap.L23, net: T.snap.L32, cred: T.snap.L27, acc: T.acc });
  return table([{ h: 'Période', k: x => esc(perLab(x.per)) }, { h: 'Ventes HT', c: 'num', k: x => eur0(x.base) }, { h: 'Collectée', c: 'num', k: x => eur0(x.coll) }, { h: 'Déductible', c: 'num', k: x => eur0(x.ded) },
    { h: 'Payée ou crédit', c: 'num', k: x => x.net ? eur0(x.net) : x.cred ? '<span class="muted">Crédit ' + eur0(x.cred) + '</span>' : eur0(0) },
    { h: '<span class="sr">État</span>', k: x => `<span title="${esc(x.acc ? 'Accusé de réception n° ' + x.acc : 'Déposée et payée')}">${stIcon('ok')}<span class="sr">Déposée</span></span>` }], rows, { cls: 'compact' });
}
A.tvaprep = ecrit('transition.tva', ds => {
  if (!can('prod')) return; const d = ds.d, p = curPer(d);
  if (perOpen(d)) return toast('La période n’est pas terminée : la déclaration se prépare en janvier.', 'warn');
  S.tva[d][p] = { st: 'prep', snap: ca3(d, p), at: stamp(), by: S.per };
  logA(d, 'a préparé la TVA ' + perNom(d) + ' (' + tvaAmtTxt(S.tva[d][p].snap) + ')'); tick(2); toast('Déclaration préparée : vérifiez-la puis envoyez-la au client', 'ok'); render();
});
A.tvarecalc = ecrit('transition.req', ds => {
  const d = ds.d, p = curPer(d), T = S.tva[d][p]; if (!T) return; T.snap = ca3(d, p); T.at = stamp();
  if (T.st === 'sent' || T.st === 'okc') { T.st = 'prep'; delete T.okAt; S.req.filter(q => q.d === d && q.ty === 'tva' && q.st === 'open').forEach(q => { q.st = 'cancel'; }); }
  logA(d, 'a recalculé la TVA ' + perNom(d) + ' (' + tvaAmtTxt(T.snap) + ')'); tick(1); toast('Montant recalculé', 'ok'); render();
});
A.tvasend = ecrit('transition.req', ds => {
  const d = ds.d, p = curPer(d), T = S.tva[d][p], D = DOS[d];
  T.st = 'sent'; T.sentAt = stamp(); T.sentBy = S.per;
  S.req.unshift({ id: uid('q'), d, ty: 'tva', ym: p, by: S.per, at: stamp(), st: 'open', due: addDays(perDue(d), -4), ti: 'TVA ' + perNom(d) + ' à approuver : ' + tvaAmtTxt(T.snap), amt: T.snap.L32,
    tx: 'Votre déclaration de TVA ' + perNom(d) + ' est prête. Vérifiez l’explication et donnez votre accord : nous la télétransmettrons aussitôt.' });
  notify('soc:' + d, qui().n + ' vous demande votre accord sur la TVA ' + perNom(d) + ' (' + tvaAmtTxt(T.snap) + ')', { v: 'fin', t: 'tva' });
  logA(d, 'a envoyé la TVA ' + perNom(d) + ' au client pour accord'); tick(2); toast('Envoyée à ' + personne(D.dir).n + ' pour accord', 'ok'); render();
});
const tvaAmtTxt = c => c.L32 ? eur(c.L32) + ' à payer' : c.L27 ? 'crédit de ' + eur(c.L27) : eur(0);
A.tvaedi = ecrit('transition.e', ds => {
  if (!can('edi', 1)) return toast('Télétransmission réservée à Paul R. et Claire D.', 'warn');
  const d = ds.d, T = S.tva[d][curPer(d)]; T.st = 'edi'; T.ediAt = stamp(); T.ediBy = S.per; save(); render();
  const numero = numeroDeSessionDeLEcran();
  setTimeout(() => finishEdi(d, numero), 1500);
});
/** L'accusé de réception de la DGFiP : la déclaration est déposée ; son message ne s'affiche que si la session de l'écran qui l'a envoyée regarde encore (numero). */
function finishEdi(d, numero) {
  const p = curPer(d), T = S.tva[d][p]; if (!T || T.st !== 'edi') return;
  T.st = 'acc'; T.acc = 'TVA-' + d + '-' + p.slice(2).replace('-', '') + '-' + String(4100 + S.nid);
  liquidate(d, p);
  S.docs.unshift({ id: uid('d'), d, dt: TODAY, ti: 'TVA ' + perNom(d) + ' 2027 (CA3) · accusé de réception de la DGFiP', k: 'Déclaration' });
  notify('soc:' + d, 'Votre TVA ' + perNom(d) + ' est déposée : ' + (T.snap.L32 ? eur(T.snap.L32) + ' seront prélevés le ' + fd(perDue(d)) : 'crédit de ' + eur(T.snap.L27 || 0) + ' reporté sur la déclaration suivante'), { v: 'fin', t: 'tva' });
  logA(d, 'a télétransmis la TVA ' + perNom(d) + ' (' + tvaAmtTxt(T.snap) + ') : acceptée par la DGFiP', T.ediBy);
  tick(1); save(); render(); if (memeSessionDeLEcran(numero)) toast('Accusé de réception de la DGFiP reçu', 'ok');
}
A.tvaping = ecrit('transition.tva', ds => {
  const d = ds.d, T = S.tva[d][curPer(d)]; T.ping = stamp();
  notify('per:paul', qui().n + ' : la TVA ' + perNom(d) + ' de ' + DOS[d].court + ' a l’accord du client, elle est prête à télétransmettre', { v: 'dos', d, t: 'tva' }, 'edi');
  toast('Paul R. a été prévenu', 'ok'); render();
});

/* ================================================================== STOCK ET OCCASIONS */
const regOf = (d, mode) => [...(SEED.REG[d] || []), ...(((S && S.regx) || {})[d] || [])].filter(o => inEtab(d, o.mg, mode));
function margeOf(L, ym) {
  const S_ = L.filter(o => o.st === 'vendu' && o.reg === 'marge' && (o.dtV || '').startsWith(ym));
  const pv = S_.reduce((s, o) => s + o.pv, 0), pa = S_.reduce((s, o) => s + o.pa + (o.fr || 0), 0), tva = S_.reduce((s, o) => s + o.tva, 0), mb = S_.reduce((s, o) => s + o.mb, 0);
  return { n: S_.length, pv, pa, mt: tva + mb, tva, mb };
}
const margeMois = (d, ym, mode = 'soc') => margeOf(regOf(d, mode), ym);
function stockAlerts(d, mode) {
  const lp = ((S.lpx || {})[d] || []).filter(x => inEtab(d, x.mg, mode));
  return lp.filter(x => !(x.v && (x.v.pid || x.v.pro))).length + (mode === 'cab' ? lp.filter(x => x.v && (x.v.pid || x.v.pro) && !x.chk).length : 0);
}
function pgStock(d, r, mode) {
  const cab = mode === 'cab', mir = r.v === 'mir', x = r.x || 'reg';
  const reg = regOf(d, mode), lp = ((S.lpx || {})[d] || []).filter(y => inEtab(d, y.mg, mode)), dep = (S.depv || {})[d] || [];
  const multi = (ETABS[d] || []).length > 1;
  const tabs = [['reg', 'Registre des objets', reg.filter(o => o.st === 'stock').length], ['lp', 'Livre de police', lp.filter(y => !(y.v && (y.v.pid || y.v.pro))).length || null]].concat(dep.length ? [['dep', 'Dépôt-vente', dep.filter(y => y.st === 'en_depot').length]] : []).concat([['marge', 'TVA sur marge', null]]);
  let h = (!cab && !mir) ? pageHead('Stock et occasions', 'Chaque objet d’occasion, du rachat à la vente : registre, livre de police' + (dep.length ? ', dépôt-vente' : '') + ' et TVA sur marge. Le cabinet contrôle ces registres chaque mois.')
    : `<div class="ph2"><div><h2>Stock et occasions</h2><p class="sub">Registre des objets, livre de police${dep.length ? ', dépôt-vente' : ''} et TVA sur marge : les mêmes registres que dans l’espace de la société.</p></div></div>`;
  h += `<div class="bar">${fchips(x, tabs, k => sub({ x: k, f: '' }))}</div>`;
  if (x === 'lp') return h + lpView(d, lp, mode, mir, multi);
  if (x === 'dep' && dep.length) return h + depView(d, dep);
  if (x === 'marge') return h + margeView(d, reg);
  return h + regView(d, reg, r, multi);
}
function regView(d, reg, r, multi) {
  const f = r.f || 'all', st = reg.filter(o => o.st === 'stock'), nov = margeOf(reg, '2027-11'), old = st.filter(o => days(o.dtA, TODAY) > 90);
  const L = reg.filter(o => f === 'all' || o.st === f).sort((a, b) => (b.dtV || b.dtA).localeCompare(a.dtV || a.dtA));
  let h = `<div class="tiles">${tile('En stock', st.length, eur0(st.reduce((s, o) => s + o.pa + (o.fr || 0), 0)) + ' au prix d’achat')}${tile('Vendus en novembre (marge)', nov.n, 'Marge HT : ' + eur0(nov.mb))}${tile('TVA sur marge de novembre', eur(nov.tva), 'Marge TTC × 20/120')}${tile('En stock depuis plus de 90 jours', old.length, old.length ? 'Dépréciation à étudier' : 'Aucun', old.length ? 'warn' : '')}</div>`;
  const orig = o => o.orig === 'part' ? 'Particulier · livre de police n° ' + esc(o.lp || '') : o.orig === 'reco' ? esc(o.four || 'Reconditionneur') + (o.ref ? ' · ' + esc(o.ref) : '') : esc(o.four || 'Fournisseur') + (o.ref ? ' · ' + esc(o.ref) : '');
  const cols = [{ h: 'Objet', k: o => `<b>${esc(o.mod)}</b>${o.gr ? ' ' + chip('Grade ' + esc(o.gr), 's') : ''}<small class="blk muted">${o.imei ? 'IMEI ' + esc(o.imei) : o.sn ? 'N° de série ' + esc(o.sn) : o.sansNum ? 'Sans numéro (hors service au rachat)' : ''}${o.hs && (o.imei || o.sn) ? ' · hors service au rachat' : ''}</small>` }, { h: 'Origine', k: o => `<small>${orig(o)}</small>` }, { h: 'Acheté', k: o => fds(o.dtA) + `<small class="blk muted">${eur(o.pa + (o.fr || 0))}</small>` }]
    .concat(multi ? [{ h: 'Établissement', k: o => esc(etabLab(d, o.mg)) }] : [])
    .concat([{ h: 'Régime', k: o => o.reg === 'marge' ? chip('TVA sur marge', 'info s') : chip('TVA normale', 's') }, { h: 'Statut', k: o => o.st === 'vendu' ? `Vendu le ${fds(o.dtV)}<small class="blk muted">${o.ch === 'web' ? 'En ligne' : 'Dans l’établissement'}</small>` : `${o.st === 'atelier' ? 'En atelier' : o.st === 'reserve' ? 'Réservé' : 'En stock'}<small class="blk muted">depuis ${plural(days(o.dtA, TODAY), 'jour')}</small>` },
      { h: 'Prix de vente', c: 'num', k: o => o.pv ? eur(o.pv) : '—' }, { h: 'TVA sur marge', c: 'num', k: o => o.st === 'vendu' && o.reg === 'marge' ? eur(o.tva) : '—' }]);
  h += card('Registre des objets', `<div class="bar">${fchips(f, [['all', 'Tous', reg.length], ['stock', 'En stock', st.length], ['vendu', 'Vendus', reg.filter(o => o.st === 'vendu').length]], k => sub({ f: k }))}</div>` + table(cols, L, { cls: 'compact' }) + clair('Chaque téléphone ou objet d’occasion a sa ligne, du rachat à la vente, avec son numéro IMEI ou de série. À la vente, la caisse calcule la TVA sur la marge de l’objet et la transmet dans le Z.'));
  return h;
}
function lpView(d, lp, mode, mir, multi) {
  const cab = mode === 'cab', sc = perimetre(), canFix = !cab && (mir || sc.stock === 'all' || sc.stock === 'etab');
  const noid = lp.filter(y => !y.v || !y.v.pid);
  let h = noid.length ? callout('bad', plural(noid.length, 'rachat') + ' sans pièce d’identité', 'L’identité du vendeur et la pièce d’identité présentée sont obligatoires pour tout objet acheté à un particulier (art. 321-7 du code pénal).' + (cab ? ' La société a été sollicitée.' : ' Complétez la ligne : le cabinet est prévenu aussitôt.')) : '';
  const ctl = y => {
    if (!y.v || !y.v.pid) return canFix ? btn('Compléter', 'lpid', { d, n: y.n }, 'p s') : chip('Pièce manquante', 'bad s');
    if (y.chk) return `<span title="Contrôlé par le cabinet">${stIcon('ok')}<span class="sr">Contrôlé</span></span>`;
    return cab && can('prod') ? btn('Marquer contrôlé', 'lpchk', { d, n: y.n }, 'q s') : chip('À contrôler', 'warn s');
  };
  const cols = [{ h: 'N°', k: y => `<span class="mono">${esc(y.n)}</span>` }, { h: 'Date', k: y => fds(y.dt) + `<small class="blk muted">${esc(y.h || '')}</small>` }, { h: 'Objet', k: y => `<b>${esc(y.obj)}</b><small class="blk muted">${y.imei ? 'IMEI ' + esc(y.imei) : y.sn ? 'N° de série ' + esc(y.sn) : ''}${y.etat ? ' · ' + esc(y.etat) : ''}</small>` }]
    .concat(multi ? [{ h: 'Établissement', k: y => esc(etabLab(d, y.mg)) }] : [])
    .concat([{ h: 'Prix', c: 'num', k: y => eur(y.prix) }, { h: 'Paiement', k: y => ({ esp: 'Espèces', vir: 'Virement', chq: 'Chèque' })[y.pay] || esc(y.pay || '') },
      { h: 'Vendeur', k: y => `${esc(y.v.civ + ' ' + y.v.nom + ' ' + y.v.pre)}<small class="blk muted">${esc(y.v.dom)}</small>` },
      { h: 'Pièce d’identité', k: y => y.v.pid ? `${esc(y.v.pid.nat)}<small class="blk muted">n° ${esc(y.v.pid.num)} · ${fd(y.v.pid.dt)} · ${esc(y.v.pid.aut)}</small>` : chip('Manquante', 'bad s') },
      { h: 'Contrôle', k: ctl }]);
  return h + card('Livre de police · ' + plural(lp.length, 'rachat'), table(cols, lp.slice().sort((a, b) => b.n.localeCompare(a.n)), { cls: 'compact' }) + clair('Tenu au jour le jour par la caisse, au moment du rachat : numéro d’ordre, description et numéro de l’objet, prix, identité et pièce d’identité du vendeur, signature. Le cabinet le rapproche chaque mois du registre des objets et des achats comptabilisés.'));
}
A.lpid = affichage(ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y) return;
  const pf = ds.n === '2027-147' ? { nat: 'Carte nationale d’identité', num: 'F4KZR29T7', dt: '2019-06-12', aut: 'Préfecture du Rhône' } : { nat: 'Carte nationale d’identité', num: '', dt: '', aut: '' };
  openModal('Compléter la pièce d’identité', `<form data-f="lpid" id="f-lpid" class="stack"><input type="hidden" name="d" value="${ds.d}"><input type="hidden" name="n" value="${esc(y.n)}">${lpRowMini(y)}
   <label class="fl"><span>Nature de la pièce</span><select name="nat">${['Carte nationale d’identité', 'Passeport', 'Titre de séjour', 'Permis de conduire'].map(x => `<option${x === pf.nat ? ' selected' : ''}>${x}</option>`).join('')}</select></label>
   <div class="fgrid"><label class="fl"><span>Numéro</span><input name="num" value="${esc(pf.num)}" required></label><label class="fl sm"><span>Délivrée le</span><input type="date" name="dt" value="${pf.dt}" required></label></div>
   <label class="fl"><span>Par</span><input name="aut" value="${esc(pf.aut)}" required></label>
   <p class="muted small">${ic('shield', 14)} Données personnelles : visibles seulement par la société et son cabinet, conservées pendant la durée légale.</p></form>`,
   btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lpid">${ic('check', 16)}Enregistrer</button>`);
});
F.lpid = ecrit('transition.req', f => {
  const d = f.get('d'), y = ((S.lpx || {})[d] || []).find(z => z.n === f.get('n')); if (!y) return;
  const num = (f.get('num') || '').trim(); if (!num) return toast('Indiquez le numéro de la pièce.', 'warn');
  y.v.pid = { nat: f.get('nat'), num, dt: f.get('dt'), aut: (f.get('aut') || '').trim() }; y.fix = { by: S.per, at: stamp() };
  S.req.filter(q => q.d === d && q.st === 'open' && ((q.id === 'q7' && y.n === '2027-147') || q.lp === y.n)).forEach(q => { q.st = 'answered'; q.ans = { by: S.per, at: stamp(), tx: 'Pièce d’identité complétée dans le livre de police (' + y.v.pid.nat.toLowerCase() + ').' }; });
  notify('cab:' + d, qui().n + ' a complété la pièce d’identité du rachat n° ' + y.n, { v: 'dos', d, t: 'stock', x: 'lp' });
  logA(d, 'a complété la pièce d’identité du rachat n° ' + y.n + ' au livre de police'); tick(1); closeModal(); toast('Livre de police complété : le cabinet est prévenu', 'ok'); render();
});
A.lpchk = ecrit('transition.lpx', ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y || !can('prod')) return;
  y.chk = 1; y.chkBy = S.per; y.chkAt = stamp();
  logA(ds.d, 'a contrôlé la ligne n° ' + y.n + ' du livre de police'); tick(1); toast('Ligne contrôlée', 'ok'); render();
});
function depView(d, dep) {
  const due = -sold(balances(d), '467500');
  const stl = y => y.st === 'en_depot' ? chip('En dépôt', 'info s') : y.st === 'restitue' ? chip('Rendu au déposant', 's') : y.rev && y.rev <= TODAY ? chip('Reversé le ' + fds(y.rev), 'ok s') : chip('Vendu · à reverser', 'warn s');
  const cols = [{ h: 'N°', k: y => `<span class="mono">${esc(y.n)}</span>` }, { h: 'Déposé le', k: y => fds(y.dt) }, { h: 'Objet', k: y => `<b>${esc(y.obj)}</b>` },
    { h: 'Déposant', k: y => `${esc(y.deposant.nom + ' ' + y.deposant.pre)}<small class="blk muted">${esc(y.deposant.dom)}</small>` },
    { h: 'Prix de vente', c: 'num', k: y => eur(y.prix) }, { h: 'Commission', c: 'num', k: y => eur(y.com) + `<small class="blk muted">${y.taux} %</small>` }, { h: 'Part du déposant', c: 'num', k: y => eur(y.prix - y.com) }, { h: 'Statut', k: stl }];
  return `<div class="tiles s3">${tile('Objets en dépôt', dep.filter(y => y.st === 'en_depot').length, eur0(dep.filter(y => y.st === 'en_depot').reduce((s, y) => s + y.prix, 0)) + ' au prix demandé')}${tile('Vendus en novembre', dep.filter(y => y.st === 'vendu' && (y.dtV || '') >= '2027-11-01').length, 'Commissions : ' + eur0(dep.filter(y => y.st === 'vendu' && (y.dtV || '') >= '2027-11-01').reduce((s, y) => s + y.com, 0)))}${tile('Dû aux déposants', eur(due), 'Compte 467500 au 30/11')}</div>` +
    card('Registre des dépôts', table(cols, dep, { cls: 'compact' }) + clair('En dépôt-vente, l’objet appartient au déposant jusqu’à la vente : seule la commission de l’établissement est du chiffre d’affaires (TVA de 20 % sur la commission). Le reste du prix encaissé est dû au déposant et lui est reversé après la vente.'));
}
function margeView(d, reg) {
  const rows = YM27.filter(ym => ym <= '2027-11').map(ym => Object.assign({ ym }, margeOf(reg, ym))).filter(x => x.n);
  const tot = rows.reduce((s, x) => ({ n: s.n + x.n, pv: s.pv + x.pv, pa: s.pa + x.pa, mt: s.mt + x.mt, tva: s.tva + x.tva, mb: s.mb + x.mb }), { n: 0, pv: 0, pa: 0, mt: 0, tva: 0, mb: 0 });
  const ex = reg.find(o => o.st === 'vendu' && o.reg === 'marge' && o.pv > o.pa);
  const c = (estSociete() && perimetre().mgs) ? null : controls(d).find(x => x.ti === 'TVA sur marge : registre et caisses');
  const cols = [{ h: 'Mois', k: x => mlab(x.ym) }, { h: 'Objets vendus', c: 'num', k: x => x.n }, { h: 'Prix de vente TTC', c: 'num', k: x => eur(x.pv) }, { h: 'Prix d’achat', c: 'num', k: x => eur(x.pa) }, { h: 'Marge TTC', c: 'num', k: x => eur(x.mt) }, { h: 'TVA sur marge', c: 'num', k: x => `<b>${eur(x.tva)}</b>` }, { h: 'Marge HT', c: 'num', k: x => eur(x.mb) }];
  return (c ? callout(c.st === 'ok' ? 'ok' : 'warn', c.ti, esc(c.tx)) : '') + card('TVA sur marge par mois', table(cols, rows, { cls: 'compact', foot: `<tr class="tot"><td><b>Total</b></td><td class="num"><b>${tot.n}</b></td><td class="num"><b>${eur(tot.pv)}</b></td><td class="num"><b>${eur(tot.pa)}</b></td><td class="num"><b>${eur(tot.mt)}</b></td><td class="num"><b>${eur(tot.tva)}</b></td><td class="num"><b>${eur(tot.mb)}</b></td></tr>` }) +
    (ex ? clair(`Exemple : ${ex.mod} acheté ${eur(ex.pa)} et revendu ${eur(ex.pv)}. Marge TTC ${eur(ex.pv - ex.pa)} ; TVA = ${eur(ex.pv - ex.pa)} × 20/120 = ${eur(ex.tva)} ; marge HT ${eur(ex.mb)}. Le prix d’achat n’est pas taxé : il va en ligne E2 de la CA3 (pour un objet vendu à perte, tout le prix) ; la marge HT va en ligne A1 et dans la base de la ligne 08, avec sa TVA.`) : ''));
}

/* ================================================================== VEILLE RÉGLEMENTAIRE */
const VEILLE = [
  ['2027.4', '2027-12-01', ['Acomptes d’impôt sur les sociétés du 15 décembre : calcul et dispense éventuelle', 'E-reporting : contrôle des transmissions de novembre dans chaque dossier', 'Échéancier 2028 généré pour tous les dossiers']],
  ['2027.3', '2027-09-01', ['Facturation électronique : émission obligatoire pour les PME et les micro-entreprises', 'E-reporting des ventes aux particuliers, des achats et des ventes à l’étranger', 'Nouveau contrôle : facture reçue hors plateforme agréée']],
  ['2027.2', '2027-06-01', ['Approbation des comptes : modèles de décisions 2027', 'Barème kilométrique 2027 appliqué aux notes de frais']],
  ['2027.1', '2027-01-01', ['Fin du régime simplifié de TVA (CA12) : CA3 mensuelle, ou trimestrielle jusqu’à 1 M€ de chiffre d’affaires', 'La TVA passe du CGI au CIBS (livre II), à droit constant : la loi est citée dans le CIBS, les annexes du CGI restent en vigueur', 'Saisie du crédit de TVA de départ, vérifié par le cabinet', 'Taux et seuils 2027 (IS, TVA, cotisations)']],
  ['2026.3', '2026-09-01', ['Réception des factures électroniques obligatoire pour toutes les entreprises', 'Grandes entreprises et ETI : émission obligatoire']],
];
const RULES = [
  ['TVA', 'CA3 mensuelle, ou trimestrielle jusqu’à 1 M€ de chiffre d’affaires (1,1 M€ l’année en cours) ; régime simplifié supprimé', '01/01/2027', 'Tous les dossiers à la TVA'],
  ['TVA', 'Articles de loi sur la TVA dans le CIBS (livre II) ; renvois au CGI admis sur les factures jusqu’au 30/06/2028', '01/01/2027', 'Tous les dossiers à la TVA'],
  ['TVA', 'Régime de la marge des biens d’occasion (CIBS, art. L. 252-2 à L. 252-14 ; ancien art. 297 A du CGI)', 'En vigueur', 'Lebrun Mobile, Mobile Express, Troc Multimédia'],
  ['TVA', 'Taux de Guadeloupe, Martinique et La Réunion : 8,5 % et 2,1 % (CIBS, art. L. 213-151)', 'En vigueur', 'Maison Ferrand (Fort-de-France)'],
  ['TVA', 'Ventes à distance dans l’Union : seuil de 10 000 € HT, guichet unique OSS facultatif', 'En vigueur', 'Maison Ferrand'],
  ['TVA', 'Cadeaux : récupération jusqu’à 73 € TTC par objet, par an et par bénéficiaire (art. 28-00 A de l’annexe IV du CGI)', 'En vigueur', 'Tous'],
  ['TVA', 'Logement du personnel et véhicules de tourisme : non récupérable ; gazole et essence des véhicules de tourisme : 80 %', 'En vigueur', 'Tous'],
  ['Factures', 'Réception des factures électroniques', '01/09/2026', 'Tous'],
  ['Factures', 'Émission et e-reporting pour les PME et micro-entreprises', '01/09/2027', 'Tous'],
  ['Commerce', 'Livre de police des objets achetés à des particuliers (art. 321-7 du code pénal)', 'En vigueur', 'Lebrun Mobile, Mobile Express, Troc Multimédia'],
  ['Impôt', 'IS : taux réduit de 15 % jusqu’à 42 500 € de bénéfice (PME), 25 % au-delà', 'En vigueur', 'Toutes les sociétés à l’IS'],
  ['Impôt', 'Liasse fiscale : 2e jour ouvré après le 1er mai, 15 jours de plus en EDI', 'Exercice 2027', 'Toutes les sociétés'],
  ['Social', 'DSN le 15 du mois (moins de 50 salariés)', 'En vigueur', 'Dossiers avec salariés'],
  ['Comptabilité', 'Plan comptable général (règlement ANC n° 2022-06)', 'Exercices ouverts depuis le 01/01/2025', 'Tous'],
];
function cabVeille() {
  return pageHead('Veille et mises à jour', 'Les règles fiscales, sociales et comptables sont tenues à jour par Piliqi : chaque changement de loi met à jour les calculs, les contrôles, les échéances et les explications de tous les dossiers, sans rien installer.', chip(ic('shield', 14) + ' Règles ' + RULES_V + ' · ' + fd(RULES_DT), 'ok')) +
    callout('info', 'Prochaine mise à jour : loi de finances pour 2028', 'Elle est appliquée à sa publication, après validation par l’équipe de veille : taux, seuils et barèmes changent dans tous les dossiers au 1er janvier 2028. Chaque changement est signalé ici et dans les dossiers concernés.') +
    grid('g2w', card('Règles appliquées aujourd’hui', table([{ h: 'Domaine', k: x => chip(x[0], 's') }, { h: 'Règle', k: x => esc(x[1]) }, { h: 'Depuis', k: x => esc(x[2]) }, { h: 'Dossiers concernés', k: x => `<small>${esc(x[3])}</small>` }], RULES, { cls: 'compact' })),
      col(card('Journal des mises à jour', `<ul class="vlog">${VEILLE.map(([v, dt, L]) => `<li><span class="vv">${v}</span><div><b>${fd(dt)}</b><ul>${L.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div></li>`).join('')}</ul>`),
        card('Ce qui se met à jour tout seul', `<ul class="ticks"><li>Les calculs : CA3, TVA sur marge, autoliquidation, IS, acomptes.</li><li>Les contrôles de chaque dossier et leurs explications « En clair ».</li><li>L’échéancier de chaque client, au jour près.</li><li>Les écrans de la société : ce qu’elle voit change en même temps que ce que voit le cabinet.</li></ul>`)));
}
