/* ==================================================================
   ESPACE DU CABINET : LA COMPTABILITÉ DES ÉTABLISSEMENTS D'UN CLIENT
   - le cabinet ne voit plus l’établissement « comme le client » : plus de
     visite des établissements, plus de bouton « Voir comme le client » ;
   - dans le dossier du client, l'onglet « Ventes et achats » réunit ce
     qu'il faut pour tenir la comptabilité, et rien d'autre : ventes
     (factures, tickets regroupés par journée), avoirs, encaissements,
     clôtures de caisse, factures d'achat, avoirs fournisseur ;
   - jamais la liste des clients ni celle des fournisseurs de l’établissement :
     un nom n'apparaît que tel qu'il est écrit sur la pièce ;
   - chaque journal suit l'autorisation que le client accorde ;
   - trois vues des mêmes pièces, gardées toutes les trois : « Journaux »,
     « Mois par mois » et « Suivi des pièces » (en interne : A, B, C).
   ================================================================== */

/* ------------------------------------------------------------------ les autorisations qui comptent pour la comptabilité */
function cptAcces(d) {
  const c = k => autorisationsCab(d).cons.includes(k);
  return { ventes: c('Factures : voir toutes celles de l’établissement'), avoirs: c('Avoirs : voir'), enc: c('Paiements : voir'), z: c('Clôtures de caisse : voir toutes celles de l’établissement'),
    achats: c('Factures d’achat : voir'), avf: c('Avoirs fournisseur : voir') };
}
const cptVoitLesEtablissements = d => !!(DOS[d] && DOS[d].shop && lienOuvert(d) && etablissementsOuverts(d).length);

/* ------------------------------------------------------------------ la TVA par taux d'une pièce */
const tauxLab = t => String(t).replace('.', ',') + ' %';
function caleTaux(out, ht, tva) {
  if (!out.length) return [{ t: 20, ht, tva }];
  out.sort((a, b) => b.ht - a.ht);
  out[0].ht += ht - out.reduce((s, v) => s + v.ht, 0); out[0].tva += tva - out.reduce((s, v) => s + v.tva, 0);
  return out;
}
function ventilVente(x) { /* prix unitaires TTC */
  if (x.taux) return x.taux.map(v => ({ t: v.t, ht: v.ht, tva: v.tva }));
  const m = new Map();
  (x.L || []).forEach(l => m.set(l.t, (m.get(l.t) || 0) + Math.round(l.q * l.pu * (1 - (l.rem || 0) / 100))));
  return caleTaux([...m].map(([t, ttc]) => { const ht = Math.round(ttc * 100 / (100 + Number(t))); return { t, ht, tva: ttc - ht }; }), x.ht, x.tva);
}
function ventilAchat(x) { /* prix unitaires HT */
  const m = new Map();
  (x.L || []).forEach(l => m.set(l.t, (m.get(l.t) || 0) + Math.round(l.q * l.puHt * (1 - (l.rem || 0) / 100))));
  return caleTaux([...m].map(([t, ht]) => ({ t, ht, tva: Math.round(ht * Number(t) / 100) })), x.ht, x.tva);
}
const negTaux = V => V.map(v => ({ t: v.t, ht: -v.ht, tva: -v.tva }));
function sommeTaux(P) {
  const acc = {};
  P.forEach(p => (p.V || []).forEach(v => { const a = acc[v.t] || (acc[v.t] = { t: v.t, ht: 0, tva: 0 }); a.ht += v.ht; a.tva += v.tva; }));
  return Object.values(acc).sort((a, b) => Number(b.t) - Number(a.t));
}

/* ------------------------------------------------------------------ les pièces comptables d'un établissement, d'une seule forme */
const CPT_CACHE = new WeakMap();
function piecesDuEtablissement(d, g) {
  const M = etabData(d, g);
  const cle = [M.docs.length, M.docs.filter(x => x.st === 'emise').length, M.avoirs.length, M.pays.length, M.achats.length, M.achats.filter(a => a.st === 'validee').length, M.avf.length, (M.clotJour || []).length].join(':');
  const c = CPT_CACHE.get(M); if (c && c.cle === cle) return c.P;
  const P = [], Z = cloturesDe(d, g, M), zDu = new Map(Z.map(z => [z.jour, z]));
  M.docs.filter(x => x.ty === 'facture' && x.st === 'emise').forEach(x => P.push({ id: 'v:' + g + ':' + x.id, j: 'ventes', k: 'facture', g, date: x.at, num: x.num, lib: 'Facture', tiers: x.cl == null ? 'Client comptoir' : nomClient(M, x.cl), ht: x.ht, tva: x.tva, ttc: x.ttc, V: ventilVente(x), ref: x.id }));
  const tk = new Map();
  M.docs.filter(x => x.ty === 'ticket' && x.st === 'emise').forEach(x => { if (!tk.has(x.at)) tk.set(x.at, []); tk.get(x.at).push(x); });
  for (const [j, L] of tk) {
    const z = zDu.get(j), s = k => L.reduce((t, x) => t + x[k], 0), acc = {};
    L.forEach(x => ventilVente(x).forEach(v => { const a = acc[v.t] || (acc[v.t] = { t: v.t, ht: 0, tva: 0 }); a.ht += v.ht; a.tva += v.tva; }));
    P.push({ id: 'tk:' + g + ':' + j, j: 'ventes', k: 'tickets', g, date: j, num: z ? z.num : 'Journée en cours', lib: plur(L.length, 'ticket', 'tickets') + ' au comptoir', tiers: 'Ventes au comptoir', n: L.length, ht: s('ht'), tva: s('tva'), ttc: s('ttc'), V: Object.values(acc), zid: z ? z.id : null });
  }
  M.avoirs.forEach(x => P.push({ id: 'av:' + g + ':' + x.id, j: 'avoirs', k: 'avoir', g, date: x.at, num: x.num, lib: 'Avoir client', motif: x.motif || '', tiers: x.cl == null ? 'Client comptoir' : nomClient(M, x.cl), ht: -x.ht, tva: -x.tva, ttc: -x.ttc, V: negTaux(ventilVente(x)), ref: x.id, sur: (x.docs || []).map(f => numDoc(M, f)) }));
  M.achats.forEach(x => P.push({ id: 'ac:' + g + ':' + x.id, j: 'achats', k: 'achat', g, date: x.date, num: x.num, numF: x.numF, lib: 'Facture d’achat', tiers: tiersAchat(M, x), ht: x.ht, tva: x.tva, ttc: x.ttc, V: ventilAchat(x), ref: x.id, st: x.st, piece: x.piece || null, src: x.src }));
  M.avf.forEach(x => { const ac = M.achats.find(a => a.id === x.achat); P.push({ id: 'af:' + g + ':' + x.id, j: 'avoirs', k: 'avf', g, date: x.at, num: x.num, numF: x.numF, lib: 'Avoir fournisseur', motif: x.motif || '', tiers: ac ? nomFour(M, ac.four) : '—', ht: -x.ht, tva: -x.tva, ttc: -x.ttc, V: negTaux(ventilAchat(x)), ref: x.id, sur: ac ? [ac.num] : [] }); });
  const enc = new Map();
  M.pays.forEach(p => { const k = p.at + '|' + p.mode; if (!enc.has(k)) enc.set(k, { at: p.at, mode: p.mode, n: 0, cp: 0, m: 0, L: [] }); const e = enc.get(k); if (p.cp) e.cp++; else e.n++; e.m += p.m; e.L.push(p.id); });
  for (const e of enc.values()) P.push({ id: 'en:' + g + ':' + e.at + ':' + e.mode, j: 'enc', k: 'enc', g, date: e.at, num: '', lib: (MODES_PAIEMENT[e.mode] || [e.mode])[0], tiers: '', mode: e.mode, n: e.n, cp: e.cp, ht: null, tva: null, ttc: e.m, V: [], pays: e.L });
  Z.forEach(z => P.push({ id: 'z:' + g + ':' + z.jour, j: 'z', k: 'z', g, date: z.jour, num: z.num, lib: z.par ? 'Clôturée par ' + z.par : 'Clôture automatique, à minuit', tiers: '', ht: z.tk.ht + z.fa.ht - z.av.ht, tva: z.tk.tva + z.fa.tva - z.av.tva, ttc: z.ttc, enc: z.encT, V: [], zid: z.id, par: z.par, nv: z.tk.n + z.fa.n }));
  P.sort((a, b) => b.date.localeCompare(a.date) || a.g.localeCompare(b.g) || String(b.num).localeCompare(String(a.num)));
  CPT_CACHE.set(M, { cle, P });
  return P;
}
/* ce que le client accorde : les autres pièces ne sortent jamais */
const JOURNAL_ACCORDE = { facture: 'ventes', tickets: 'ventes', avoir: 'avoirs', achat: 'achats', avf: 'avf', enc: 'enc', z: 'z' };
function piecesDuClient(d) {
  const A_ = cptAcces(d);
  return etablissementsOuverts(d).flatMap(([g]) => piecesDuEtablissement(d, g)).filter(p => A_[JOURNAL_ACCORDE[p.k]] && !(p.k === 'achat' && p.st !== 'validee'))
    .sort((a, b) => a.date.localeCompare(b.date) || a.g.localeCompare(b.g) || String(a.num).localeCompare(String(b.num)));
}

/* ------------------------------------------------------------------ état de l'onglet : modèle, mois, établissement, journal, filtres */
const CPT_MODELES = [['A', 'Journaux', 'list'], ['B', 'Mois par mois', 'chart'], ['C', 'Suivi des pièces', 'inbox']];
const MOIS_FR = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
const moisLab = ym => MOIS_FR[Number(ym.slice(5, 7)) - 1] + ' ' + ym.slice(0, 4);
const ymPlus = ym => { let y = Number(ym.slice(0, 4)), m = Number(ym.slice(5, 7)) + 1; if (m > 12) { m = 1; y++; } return y + '-' + String(m).padStart(2, '0'); };
function cptMois() { const out = []; for (let ym = DEBUT_DES_VENTES.slice(0, 7); ym <= TODAY.slice(0, 7); ym = ymPlus(ym)) out.push(ym); return out; }
function cptEtat() { S.cpt = S.cpt || { modele: 'A', f: {}, st: {}, sel: {} }; return S.cpt; }
function cptF(d) {
  const C = cptEtat(), mois = cptMois();
  if (!C.f[d]) C.f[d] = { ym: mois.length > 1 ? mois[mois.length - 2] : mois[0], g: '', j: 'ventes', c: 'todo', ty: '', plus: 40 };
  return C.f[d];
}
const nomCourtEtab = (d, g) => (etabFiche(d, g).nom || g).split(' · ')[0];
/* l'état de traitement d'une pièce par le cabinet (modèle C) : traitée, question au client, ou à traiter */
const CPT_DEJA_TRAITE = '2027-11-20';
function cptStatuts(d) {
  const C = cptEtat();
  if (!C.st[d]) {
    C.st[d] = {};
    const ach = piecesDuClient(d).filter(p => p.k === 'achat' && p.date > CPT_DEJA_TRAITE)[0] || piecesDuClient(d).filter(p => p.k === 'achat')[0];
    if (ach) C.st[d][ach.id] = { s: 'q', at: addDays(TODAY, -2) + 'T10:12', par: 'Cabinet', q: 'La photo de la facture est floue en bas de page : pouvez-vous en joindre une plus nette ?' };
  }
  return C.st[d];
}
const statutDe = (d, p) => { const s = cptStatuts(d)[p.id]; return s ? s.s : (p.date <= CPT_DEJA_TRAITE ? 'ok' : 'todo'); };
const STATUTS_CPT = { todo: ['À traiter', 'warn'], q: ['Question au client', 'qp'], ok: ['Traitée', 'ok'] };

/* ------------------------------------------------------------------ l'onglet « Ventes et achats » */
function tVentesAchats(d) {
  if (!cptVoitLesEtablissements(d)) return `<div class="cpt"><p class="cpt-vide">${hi('store', 20)}Ce client n’ouvre aucun établissement à votre cabinet.</p></div>`;
  const C = cptEtat(), F = cptF(d), A_ = cptAcces(d);
  const modeles = `<div class="cpt-mod"><div class="cx-seg" role="group" aria-label="Affichage">${CPT_MODELES.map(([k, l, i]) => `<button type="button" class="${C.modele === k ? 'on' : ''}" data-a="cptm" data-v="${k}" aria-pressed="${C.modele === k}">${hi(i, 16)}${l}</button>`).join('')}</div>${bulleInfo('Trois façons de lire les mêmes pièces : les journaux un par un, le mois résumé établissement par établissement, ou le suivi de ce qui reste à traiter.', 'les trois vues')}</div>`;
  const refus = Object.entries({ ventes: 'Ventes', avoirs: 'Avoirs', enc: 'Encaissements', z: 'Clôtures de caisse', achats: 'Factures d’achat', avf: 'Avoirs fournisseur' }).filter(([k]) => !A_[k]).map(([, l]) => l);
  const note = `<p class="cpt-note">${hi('lock', 16)}<span>Seulement les pièces comptables des établissements : ni la liste des clients, ni celle des fournisseurs.${refus.length ? ' Non accordé par le client : ' + esc(refus.join(', ')) + '.' : ''}</span>${bulleInfo('Un nom n’apparaît que tel qu’il est écrit sur la pièce, sans fiche ni coordonnées. Chaque journal suit l’autorisation que le client accorde à votre cabinet, dans son espace.', 'ce que voit le cabinet')}</p>`;
  const corps = C.modele === 'B' ? cptMoisParMois(d, F) : C.modele === 'C' ? cptATraiter(d, F) : cptJournaux(d, F);
  return `<div class="cpt" data-cpt="${d}" data-modele="${C.modele}">${modeles}${note}${corps}</div>`;
}

/* filtres communs : le mois et l’établissement */
function cptFiltres(d, F, avecMois = true) {
  const etabs = etablissementsOuverts(d);
  const mois = avecMois ? `<div class="cx-seg cpt-mois" role="group" aria-label="Mois">${cptMois().map(ym => `<button type="button" class="${F.ym === ym ? 'on' : ''}" data-a="cptf" data-d="${d}" data-k="ym" data-v="${ym}" aria-pressed="${F.ym === ym}">${esc(ucf(moisLab(ym)))}${ym === TODAY.slice(0, 7) ? ' <small>en cours</small>' : ''}</button>`).join('')}</div>` : '';
  const etab = etabs.length > 1 ? `<div class="cx-seg cpt-etabs" role="group" aria-label="Établissement">${[['', 'Tous les établissements'], ...etabs.map(([g]) => [g, nomCourtEtab(d, g)])].map(([g, l]) => `<button type="button" class="${F.g === g ? 'on' : ''}" data-a="cptf" data-d="${d}" data-k="g" data-v="${g}" aria-pressed="${F.g === g}">${esc(l)}</button>`).join('')}</div>` : '';
  return mois || etab ? `<div class="cpt-bar">${mois}${etab}</div>` : '';
}
const dansLeFiltre = (F, p, avecMois = true) => (!avecMois || p.date.slice(0, 7) === F.ym) && (!F.g || p.g === F.g);
const montant = (v, fort) => v == null ? '<span class="ph">—</span>' : (fort ? `<b>${enEuros(v)}</b>` : enEuros(v));
const numPiece = (d, p) => p.num ? `<button type="button" class="cpt-num" data-a="cptvoir" data-d="${d}" data-id="${esc(p.id)}">${esc(p.num)}</button>` : `<button type="button" class="cpt-num" data-a="cptvoir" data-d="${d}" data-id="${esc(p.id)}">Voir</button>`;

/* ------------------------------------------------------------------ modèle A : les journaux */
const JOURNAUX_CPT = [['ventes', 'Ventes', 'receipt'], ['achats', 'Achats', 'truck'], ['avoirs', 'Avoirs', 'refund'], ['enc', 'Encaissements', 'banknotes'], ['z', 'Clôtures de caisse', 'calc']];
function colonnesDuJournal(d, j, plusieurs) {
  const etab = plusieurs ? [{ h: 'Établissement', k: p => esc(nomCourtEtab(d, p.g)), csv: p => nomCourtEtab(d, p.g) }] : [];
  const date = { h: 'Date', k: p => fd(p.date), csv: p => fd(p.date) }, piece = { h: 'Pièce', k: p => numPiece(d, p), csv: p => p.num };
  const nom = { h: 'Nom sur la pièce', c: 'w', k: p => esc(p.tiers), csv: p => p.tiers };
  const ht = { h: 'HT', c: 'r', k: p => montant(p.ht), csv: p => p.ht, tot: 'ht' }, tva = { h: 'TVA', c: 'r', k: p => montant(p.tva), csv: p => p.tva, tot: 'tva' }, ttc = { h: 'TTC', c: 'r', k: p => montant(p.ttc, 1), csv: p => p.ttc, tot: 'ttc' };
  if (j === 'ventes') return [date, piece, ...etab, { h: 'Libellé', k: p => esc(p.lib), csv: p => p.lib }, nom, ht, tva, ttc];
  if (j === 'achats') return [date, piece, ...etab, nom, { h: 'N° du fournisseur', k: p => `<span class="mono">${esc(p.numF || '—')}</span>`, csv: p => p.numF || '' }, ht, tva, ttc,
    { h: 'Pièce jointe', k: p => p.src === 'api' ? `<span class="cpt-pj" title="Facture électronique reçue par la plateforme">${hi('send', 16)}Électronique</span>` : p.piece ? `<span class="cpt-pj">${hi('paper', 16)}Jointe</span>` : `<span class="cpt-pj manque">${hi('warn', 16)}Manquante</span>`, csv: p => p.src === 'api' ? 'facture électronique' : p.piece || 'manquante' }];
  if (j === 'avoirs') return [date, piece, ...etab, { h: 'Avoir', k: p => p.k === 'avf' ? chip('Fournisseur', 'info s') : chip('Client', 'qp s'), csv: p => p.k === 'avf' ? 'Fournisseur' : 'Client' }, nom,
    { h: 'Sur', k: p => p.sur.length ? `<span class="mono">${p.sur.map(esc).join(', ')}</span>` : '<span class="ph">—</span>', csv: p => p.sur.join(' ') }, ht, tva, ttc];
  if (j === 'enc') return [date, ...etab, { h: 'Mode de paiement', k: p => esc(p.lib), csv: p => p.lib }, { h: 'Paiements', c: 'r', k: p => String(p.n), csv: p => p.n, tot: 'n' }, { h: 'Contre-passations', c: 'r', k: p => p.cp ? String(p.cp) : '<span class="ph">0</span>', csv: p => p.cp, tot: 'cp' },
    { h: 'Montant', c: 'r', k: p => montant(p.ttc, 1), csv: p => p.ttc, tot: 'ttc' }, { h: '', k: p => numPiece(d, p), csv: null }];
  return [date, piece, ...etab, { h: 'Ventes nettes TTC', c: 'r', k: p => montant(p.ttc, 1), csv: p => p.ttc, tot: 'ttc' }, { h: 'Encaissé', c: 'r', k: p => montant(p.enc), csv: p => p.enc, tot: 'enc' },
    { h: 'Clôture', k: p => p.par ? esc(p.lib) : chip('Automatique, à minuit', 's'), csv: p => p.lib }];
}
function lignesDuJournal(d, F) { return piecesDuClient(d).filter(p => p.j === F.j && dansLeFiltre(F, p)); }
function cptJournaux(d, F) {
  const A_ = cptAcces(d), tous = piecesDuClient(d).filter(p => dansLeFiltre(F, p));
  const ok = { ventes: A_.ventes, achats: A_.achats, avoirs: A_.avoirs || A_.avf, enc: A_.enc, z: A_.z };
  if (!ok[F.j]) F.j = (JOURNAUX_CPT.find(([k]) => ok[k]) || ['ventes'])[0];
  const segs = JOURNAUX_CPT.filter(([k]) => ok[k]).map(([k, l, i]) => { const n = tous.filter(p => p.j === k).length; return `<button type="button" class="${F.j === k ? 'on' : ''}" data-a="cptf" data-d="${d}" data-k="j" data-v="${k}" aria-pressed="${F.j === k}">${hi(i, 16)}${l}<span class="n">${n}</span></button>`; }).join('');
  const L = lignesDuJournal(d, F), plusieurs = etablissementsOuverts(d).length > 1 && !F.g, cols = colonnesDuJournal(d, F.j, plusieurs);
  const tot = k => L.reduce((s, p) => s + (p[k] || 0), 0);
  const titre = (JOURNAUX_CPT.find(([k]) => k === F.j) || [, ''])[1];
  let table = `<div class="cpt-tw"><table class="cpt-t" data-journal="${F.j}"><thead><tr>${cols.map(c => `<th${c.c ? ` class="${c.c}"` : ''}>${c.h}</th>`).join('')}</tr></thead><tbody>${L.map(p => `<tr data-piece="${esc(p.id)}">${cols.map(c => `<td${c.c ? ` class="${c.c}"` : ''}>${c.k(p)}</td>`).join('')}</tr>`).join('')}</tbody>`;
  if (L.length) table += `<tfoot><tr>${cols.map((c, i) => `<td${c.c ? ` class="${c.c}"` : ''}>${i === 0 ? `<b>Total</b> · ${plur(L.length, 'ligne', 'lignes')}` : c.tot ? (['n', 'cp'].includes(c.tot) ? `<b>${tot(c.tot)}</b>` : `<b>${enEuros(tot(c.tot))}</b>`) : ''}</td>`).join('')}</tr></tfoot>`;
  table += '</table></div>';
  if (!L.length) table = `<p class="cpt-vide">${hi('inbox', 20)}Aucune pièce dans ce journal pour ${esc(moisLab(F.ym))}.</p>`;
  const T = ['ventes', 'achats', 'avoirs'].includes(F.j) && L.length ? sommeTaux(L) : [];
  const taux = T.length ? `<div class="cpt-taux"><span class="l">${F.j === 'achats' ? 'TVA déductible' : F.j === 'ventes' ? 'TVA collectée' : 'TVA à régulariser'} par taux</span>${T.map(v => `<span class="cpt-tx"><b>${tauxLab(v.t)}</b> base ${enEuros(v.ht)} · TVA ${enEuros(v.tva)}</span>`).join('')}</div>` : '';
  const aide = { ventes: 'Les factures une par une ; les tickets regroupés par journée, avec le numéro de la clôture de caisse qui les arrête.', achats: 'Les factures d’achat validées par l’établissement, avec leur pièce jointe. Les brouillons n’y sont pas.', avoirs: 'Les avoirs émis aux clients de l’établissement et les avoirs reçus des fournisseurs, en négatif.', enc: 'Les paiements reçus, regroupés par journée et par mode.', z: 'Les clôtures de caisse (tickets Z) : une par journée de vente, par une personne ou automatiquement à minuit.' }[F.j];
  return cptFiltres(d, F) + `<section class="cpt-card"><div class="cpt-hd"><div class="cx-seg cpt-j" role="group" aria-label="Journal">${segs}</div></div>
    <div class="cpt-hd2"><h3>${hi((JOURNAUX_CPT.find(([k]) => k === F.j) || [, , 'list'])[2], 20)}${esc(titre)} · ${esc(moisLab(F.ym))}${bulleInfo(aide, 'ce journal')}</h3><div class="cpt-act">${boutonZip(d, F)}${L.length && CPT_DL_ETAT !== 'absent' ? fiBtn('Exporter (CSV)', 'cptcsv', { d }, { c: 'gray', sz: 'sm', icon: 'download' }) : ''}</div></div>
    ${table}${taux}</section>`;
}
/* l'export : dans le visualiseur de claude.ai, le fichier passe par sa capacité « downloads » (le visiteur confirme) ;
   ouvert hors du visualiseur, un lien de téléchargement ordinaire */
let CPT_DL = null, CPT_DL_ETAT = 'inconnu';
function cptDownloads() {
  if (CPT_DL) return CPT_DL;
  const c = typeof window !== 'undefined' ? window.claude : null;
  if (!c || typeof c.use !== 'function') { CPT_DL_ETAT = 'local'; return (CPT_DL = Promise.resolve(null)); }
  CPT_DL = Promise.resolve(c.use('downloads')).catch(() => null).then(dl => {
    CPT_DL_ETAT = dl ? 'ok' : 'absent';
    if (!dl && document.querySelector('[data-a="cptcsv"], [data-a="cptzip"]')) render();
    return dl;
  });
  return CPT_DL;
}
cptDownloads();
A.cptcsv = affichage(async ds => {
  const d = ds.d, F = cptF(d), L = lignesDuJournal(d, F), cols = colonnesDuJournal(d, F.j, etablissementsOuverts(d).length > 1 && !F.g).filter(c => c.csv);
  const cell = v => { if (typeof v === 'number') return (v / 100).toFixed(2).replace('.', ','); const s = String(v == null ? '' : v); return /[;"\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; };
  const csv = '\ufeff' + [cols.map(c => c.h).join(';'), ...L.map(p => cols.map(c => { const v = c.csv(p); return c.tot === 'n' || c.tot === 'cp' ? String(v) : cell(v); }).join(';'))].join('\r\n');
  const filename = `journal-${F.j}-${d}-${F.ym}${F.g ? '-' + F.g : ''}.csv`, fait = () => fiNotify('Le journal est exporté.', 'success', esc(plur(L.length, 'ligne', 'lignes')));
  const dl = await cptDownloads();
  if (dl) {
    try { await dl.save({ filename, data: csv }); fait(); }
    catch (e) { if (e && e.code === 'declined') return; fiNotify(e && e.code === 'rate_limited' ? 'Un enregistrement est déjà en cours : réessayez dans un instant.' : 'Le fichier n’a pas pu être enregistré ici.', 'warning'); }
    return;
  }
  if (CPT_DL_ETAT === 'absent') return fiNotify('L’export n’est pas possible dans cette vue.', 'warning');
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv;charset=utf-8' }));
  a.download = filename; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 0);
  fait();
});

/* ------------------------------------------------------------------ modèle B : le mois, établissement par établissement */
function cptMoisParMois(d, F) {
  const A_ = cptAcces(d), etabs = etablissementsOuverts(d).filter(([g]) => !F.g || F.g === g), P = piecesDuClient(d).filter(p => dansLeFiltre(F, p));
  const net = (L, k) => L.reduce((s, p) => s + (p[k] || 0), 0);
  const V = P.filter(p => ['facture', 'tickets', 'avoir'].includes(p.k)), Ach = P.filter(p => ['achat', 'avf'].includes(p.k)), E = P.filter(p => p.k === 'enc');
  const kpi = (lab, v, s, bulle) => `<div class="cpt-k"><span class="l">${lab}${bulle ? bulleInfo(bulle, lab) : ''}</span><span class="v">${v}</span>${s ? `<span class="s">${s}</span>` : ''}</div>`;
  const ecart = net(V, 'tva') - net(Ach, 'tva');
  let h = cptFiltres(d, F) + `<section class="cpt-ks" aria-label="Le mois en bref">
    ${kpi('Ventes HT', A_.ventes ? enEuros(net(V, 'ht')) : '—', A_.ventes ? 'avoirs clients déduits' : 'non accordé')}
    ${kpi('TVA collectée', A_.ventes ? enEuros(net(V, 'tva')) : '—', '')}
    ${kpi('Achats HT', A_.achats ? enEuros(net(Ach, 'ht')) : '—', A_.achats ? 'avoirs fournisseur déduits' : 'non accordé')}
    ${kpi('TVA déductible', A_.achats ? enEuros(net(Ach, 'tva')) : '—', '')}
    ${kpi('Écart de TVA', A_.ventes && A_.achats ? enEuros(ecart) : '—', 'collectée moins déductible', 'Une indication seulement, sur les pièces des établissements : la déclaration se prépare dans l’onglet TVA, avec les autres charges.')}
    ${kpi('Encaissé', A_.enc ? enEuros(net(E, 'ttc')) : '—', A_.enc ? 'tous modes' : 'non accordé')}
  </section>`;
  const va = (lab, val, j, g, extra = '') => `<button type="button" class="cpt-r" data-a="cptgo" data-d="${d}" data-j="${j}" data-g="${g}"><span class="l">${lab}</span><span class="v">${val}</span>${extra}</button>`;
  const ro = (lab, val, cls = '') => `<div class="cpt-r ro ${cls}"><span class="l">${lab}</span><span class="v">${val}</span></div>`;
  h += `<div class="cpt-etabs-g">${etabs.map(([g]) => {
    const Q = P.filter(p => p.g === g), f = etabFiche(d, g), M = etabData(d, g);
    const fa = Q.filter(p => p.k === 'facture'), tk = Q.filter(p => p.k === 'tickets'), av = Q.filter(p => p.k === 'avoir'), ac = Q.filter(p => p.k === 'achat'), af = Q.filter(p => p.k === 'avf'), en = Q.filter(p => p.k === 'enc'), z = Q.filter(p => p.k === 'z');
    const jours = joursDeVente().filter(j => j.slice(0, 7) === F.ym && j <= TODAY), auto = z.filter(p => !p.par).length, ouverte = jours.includes(TODAY) && !z.some(p => p.date === TODAY);
    const modes = {}; en.forEach(p => { modes[p.lib] = (modes[p.lib] || 0) + p.ttc; });
    const brouillons = A_.achats ? M.achats.filter(x => x.st !== 'validee' && (x.date || '').slice(0, 7) === F.ym).length : 0, sansPj = ac.filter(p => !p.piece && p.src !== 'api').length;
    const verif = [brouillons ? plur(brouillons, 'facture d’achat encore en brouillon chez le client', 'factures d’achat encore en brouillon chez le client') : '', sansPj ? plur(sansPj, 'facture d’achat sans pièce jointe', 'factures d’achat sans pièce jointe') : '', ouverte ? 'La journée d’aujourd’hui n’est pas encore clôturée' : ''].filter(Boolean);
    const T = sommeTaux([...fa, ...tk, ...av]), TD = sommeTaux([...ac, ...af]);
    let b = '';
    if (A_.ventes) b += `<div class="cpt-blk"><h4>${hi('receipt', 16)}Ventes</h4>${va(plur(fa.length, 'facture', 'factures'), enEuros(net(fa, 'ht')) + ' HT', 'ventes', g)}${va(plur(tk.reduce((s, p) => s + p.n, 0), 'ticket', 'tickets') + ' sur ' + plur(tk.length, 'journée', 'journées'), enEuros(net(tk, 'ht')) + ' HT', 'ventes', g)}${A_.avoirs ? va(plur(av.length, 'avoir client', 'avoirs clients'), enEuros(net(av, 'ht')) + ' HT', 'avoirs', g) : ''}
      ${T.length ? `<p class="cpt-tvl">TVA collectée : ${T.map(v => `<span>${tauxLab(v.t)} <b>${enEuros(v.tva)}</b></span>`).join('')}</p>` : ''}</div>`;
    if (A_.enc) b += `<div class="cpt-blk"><h4>${hi('banknotes', 16)}Encaissements</h4>${Object.keys(modes).length ? Object.entries(modes).sort((x, y) => y[1] - x[1]).map(([m, v]) => va(esc(m), enEuros(v), 'enc', g)).join('') : ro('Aucun paiement', '—')}</div>`;
    if (A_.z) b += `<div class="cpt-blk"><h4>${hi('calc', 16)}Caisse</h4>${va(plur(z.length, 'clôture', 'clôtures') + ' sur ' + plur(jours.length, 'journée de vente', 'journées de vente'), auto ? plur(auto, 'automatique', 'automatiques') : 'toutes par une personne', 'z', g)}${ouverte ? ro('Aujourd’hui', 'journée en cours', 'warn') : ''}</div>`;
    if (A_.achats || A_.avf) b += `<div class="cpt-blk"><h4>${hi('truck', 16)}Achats</h4>${A_.achats ? va(plur(ac.length, 'facture d’achat', 'factures d’achat'), enEuros(net(ac, 'ht')) + ' HT', 'achats', g) : ''}${A_.avf ? va(plur(af.length, 'avoir fournisseur', 'avoirs fournisseur'), enEuros(net(af, 'ht')) + ' HT', 'avoirs', g) : ''}
      ${TD.length ? `<p class="cpt-tvl">TVA déductible : ${TD.map(v => `<span>${tauxLab(v.t)} <b>${enEuros(v.tva)}</b></span>`).join('')}</p>` : ''}</div>`;
    b += `<div class="cpt-blk cpt-verif ${verif.length ? 'w' : 'ok'}"><h4>${hi(verif.length ? 'warn' : 'checkc', 16)}${verif.length ? 'À vérifier' : 'Rien à vérifier'}</h4>${verif.length ? `<ul>${verif.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}</div>`;
    return `<section class="cpt-card cpt-etab" data-etablissement="${g}"><div class="cpt-mh"><span class="cpt-mic">${hi('store', 20)}</span><div><h3>${esc(f.nom)}</h3><p>${esc([f.ville, g].filter(Boolean).join(' · '))}</p></div><span class="cpt-mt">${enEuros(net([...fa, ...tk, ...av], 'ht'))} <small>HT vendus</small></span></div><div class="cpt-blks">${b}</div></section>`;
  }).join('')}</div>`;
  return h;
}
A.cptgo = affichage(ds => { const C = cptEtat(), F = cptF(ds.d); C.modele = 'A'; F.j = ds.j; F.g = ds.g || ''; render(); });

/* ------------------------------------------------------------------ modèle C : le suivi des pièces (à traiter, question au client, traitée), les plus récentes d'abord */
const TYPES_C = [['', 'Toutes'], ['ventes', 'Ventes'], ['achats', 'Achats'], ['avoirs', 'Avoirs'], ['z', 'Journées de caisse']];
const typeC = p => p.k === 'facture' ? 'ventes' : p.k === 'achat' ? 'achats' : p.k === 'avoir' || p.k === 'avf' ? 'avoirs' : p.k === 'z' ? 'z' : null;
function piecesC(d) { return piecesDuClient(d).filter(p => typeC(p)).reverse(); }
function cptATraiter(d, F) {
  const tous = piecesC(d).filter(p => dansLeFiltre(F, p, false)), St = cptStatuts(d), C = cptEtat(), sel = C.sel[d] || (C.sel[d] = {});
  const parSt = s => tous.filter(p => (F.ty ? typeC(p) === F.ty : true) && (s === 'all' || statutDe(d, p) === s));
  const segs = [['todo', 'À traiter'], ['q', 'Questions au client'], ['ok', 'Traitées'], ['all', 'Toutes']].map(([k, l]) => `<button type="button" class="${F.c === k ? 'on' : ''}" data-a="cptf" data-d="${d}" data-k="c" data-v="${k}" aria-pressed="${F.c === k}">${l}<span class="n">${parSt(k).length}</span></button>`).join('');
  const types = TYPES_C.map(([k, l]) => `<button type="button" class="cpt-ty${F.ty === k ? ' on' : ''}" data-a="cptf" data-d="${d}" data-k="ty" data-v="${k}" aria-pressed="${F.ty === k}">${l}</button>`).join('');
  const L = parSt(F.c), vus = L.slice(0, F.plus), nSel = vus.filter(p => sel[p.id]).length;
  const ico = { facture: 'receipt', achat: 'truck', avoir: 'refund', avf: 'refund', z: 'calc' };
  const titre = p => p.k === 'z' ? 'Journée de caisse · ' + (p.nv ? plur(p.nv, 'vente', 'ventes') : 'aucune vente') : p.k === 'avf' ? 'Avoir fournisseur' : p.k === 'avoir' ? 'Avoir client' : p.lib;
  const ligne = p => {
    const s = statutDe(d, p), st = STATUTS_CPT[s], x = St[p.id];
    const acts = (s === 'ok' ? fiBtn('Remettre à traiter', 'cptst', { d, id: p.id, s: 'todo' }, { c: 'gray', sz: 'sm' }) : fiBtn('Traitée', 'cptst', { d, id: p.id, s: 'ok' }, { c: 'gray', sz: 'sm', icon: 'check' }))
      + (s !== 'q' ? fiBtn('Question', 'cptq', { d, id: p.id }, { c: 'gray', sz: 'sm', icon: 'mail' }) : '');
    return `<li class="cpt-it ${s}" data-piece="${esc(p.id)}"><label class="cpt-ck"><input type="checkbox" data-c="cptsel" data-d="${d}" data-id="${esc(p.id)}"${sel[p.id] ? ' checked' : ''} aria-label="Sélectionner ${esc(p.num || titre(p))}"></label>
      <span class="cpt-ic">${hi(ico[p.k], 18)}</span>
      <div class="cpt-tx2"><p class="t"><b>${esc(titre(p))}</b> ${numPiece(d, p)}</p><p class="s">${esc(nomCourtEtab(d, p.g))}${p.tiers && p.k !== 'z' ? ' · ' + esc(p.tiers) : ''}${p.k === 'z' ? ' · ' + esc(p.par ? 'clôturée par ' + p.par : 'clôture automatique') : ''}</p>${x && x.s === 'q' ? `<p class="cpt-qq">${hi('mail', 14)}« ${esc(x.q)} »</p>` : ''}</div>
      <span class="cpt-m">${enEuros(p.ttc)}<small>TTC</small></span><span class="cpt-st">${chip(st[0], st[1] + ' s')}</span><span class="cpt-ac">${acts}</span></li>`;
  };
  let liste = '', jour = '';
  vus.forEach(p => { if (p.date !== jour) { if (jour) liste += '</ul>'; jour = p.date; liste += `<h4 class="cpt-day">${esc(ucf(fdl(p.date)))}</h4><ul class="cpt-list">`; } liste += ligne(p); });
  if (jour) liste += '</ul>';
  const bulk = vus.length ? `<div class="cpt-bulk">${fiBtn(nSel === vus.length ? 'Tout désélectionner' : 'Tout sélectionner', 'cptall', { d }, { c: 'gray', sz: 'sm' })}${nSel ? `<span>${plur(nSel, 'pièce sélectionnée', 'pièces sélectionnées')}</span>${fiBtn('Marquer traitées', 'cptbulk', { d, s: 'ok' }, { sz: 'sm', icon: 'check' })}${F.c === 'ok' ? fiBtn('Remettre à traiter', 'cptbulk', { d, s: 'todo' }, { c: 'gray', sz: 'sm' }) : ''}` : ''}</div>` : '';
  return cptFiltres(d, F, false) + `<section class="cpt-card"><div class="cpt-hd"><div class="cx-seg" role="group" aria-label="État">${segs}</div><div class="cpt-tys" role="group" aria-label="Type de pièce">${types}</div></div>
    ${bulk}${vus.length ? liste : `<p class="cpt-vide">${hi('checkc', 20)}${F.c === 'todo' ? 'Tout est traité.' : 'Aucune pièce ici.'}</p>`}
    ${L.length > vus.length ? `<div class="cpt-plus">${fiBtn('Afficher ' + Math.min(40, L.length - vus.length) + ' de plus', 'cptplus', { d }, { c: 'gray', sz: 'sm' })}<span>${vus.length} sur ${L.length}</span></div>` : ''}</section>`;
}
A.cptst = affichage(ds => { const St = cptStatuts(ds.d); St[ds.id] = { s: ds.s, at: stamp(), par: PER[S.per].n }; render(); });
CH.cptsel = affichage(el => { const C = cptEtat(), sel = C.sel[el.dataset.d] || (C.sel[el.dataset.d] = {}); if (el.checked) sel[el.dataset.id] = 1; else delete sel[el.dataset.id]; render(); });
A.cptall = affichage(ds => {
  const C = cptEtat(), F = cptF(ds.d), sel = C.sel[ds.d] || (C.sel[ds.d] = {});
  const vus = piecesC(ds.d).filter(p => dansLeFiltre(F, p, false) && (F.ty ? typeC(p) === F.ty : true) && (F.c === 'all' || statutDe(ds.d, p) === F.c)).slice(0, F.plus);
  const tout = vus.every(p => sel[p.id]); vus.forEach(p => { if (tout) delete sel[p.id]; else sel[p.id] = 1; }); render();
});
A.cptbulk = affichage(ds => {
  const C = cptEtat(), sel = C.sel[ds.d] || {}, St = cptStatuts(ds.d), ids = Object.keys(sel), at = stamp();
  ids.forEach(id => { St[id] = { s: ds.s, at, par: PER[S.per].n }; }); C.sel[ds.d] = {}; render();
  fiNotify(ds.s === 'ok' ? plur(ids.length, 'pièce marquée traitée', 'pièces marquées traitées') : plur(ids.length, 'pièce remise à traiter', 'pièces remises à traiter'));
});
A.cptplus = affichage(ds => { cptF(ds.d).plus += 40; render(); });
A.cptq = affichage(ds => {
  const p = piecesDuClient(ds.d).find(x => x.id === ds.id); if (!p) return;
  fiModal({ f: 'cptq', h: 'Poser une question au client', hid: { d: ds.d, id: ds.id }, submit: 'Envoyer la question', body: `<p class="fi-desc">${esc((p.num ? p.num + ' · ' : '') + nomCourtEtab(ds.d, p.g) + ' · ' + fd(p.date))}. Le client la reçoit dans son espace ; la pièce reste « Question au client » jusqu’à sa réponse.</p>${fx.ta('q', 'Votre question', { req: 1, rows: 4 })}` });
});
F.cptq = ecrit('transition.nt', f => {
  const d = fval(f, 'd'), id = fval(f, 'id'), q = (fval(f, 'q') || '').trim();
  if (!q) return fiNotify('Écrivez votre question.', 'danger');
  const p = piecesDuClient(d).find(x => x.id === id);
  cptStatuts(d)[id] = { s: 'q', at: stamp(), par: PER[S.per].n, q };
  notify('soc:' + d, PER[S.per].n + ' vous pose une question sur ' + (p && p.num ? p.num : 'une pièce de vos établissements'), { v: 's', t: 'cab' });
  closeModal(); render(); fiNotify('La question est envoyée au client.');
});

/* ------------------------------------------------------------------ une pièce, en lecture : telle qu'elle a été émise ou reçue */
A.cptvoir = affichage(ds => {
  const d = ds.d, p = piecesDuClient(d).find(x => x.id === ds.id); if (!p) return fiRefuse('Cette pièce n’est pas ouverte à votre cabinet.');
  const g = p.g, M = etabData(d, g), f = etabFiche(d, g), I = FICHE_SOC[d] ? identite(d) : {};
  const tete = (titre, sous) => `<div class="cpt-doc-h"><div><p class="em">${esc(I.rs || rsClient(d))}</p><p>${esc(f.nom)}</p><p class="mu">${esc([f.adr, [f.cp, f.ville].filter(Boolean).join(' ')].filter(Boolean).join(', '))}</p></div><div class="r"><p class="ti">${titre}</p>${sous}</div></div>`;
  const tauxT = V => `<table class="cpt-dt cpt-dtx"><thead><tr><th>Taux</th><th class="r">Base HT</th><th class="r">TVA</th></tr></thead><tbody>${V.map(v => `<tr><td>${tauxLab(v.t)}</td><td class="r">${enEuros(v.ht)}</td><td class="r">${enEuros(v.tva)}</td></tr>`).join('')}</tbody></table>`;
  const totaux = (ht, tva, ttc) => `<div class="cpt-dtot"><p><span>Total HT</span><b>${enEuros(ht)}</b></p><p><span>TVA</span><b>${enEuros(tva)}</b></p><p class="g"><span>Total TTC</span><b>${enEuros(ttc)}</b></p></div>`;
  let h = '', titre = '';
  if (p.k === 'facture' || p.k === 'avoir') {
    const x = p.k === 'facture' ? M.docs.find(y => y.id === p.ref) : M.avoirs.find(y => y.id === p.ref), sg = p.k === 'avoir' ? -1 : 1;
    titre = (p.k === 'facture' ? 'Facture ' : 'Avoir ') + p.num;
    const etat = p.k === 'facture' ? etatFact(M, x) : null;
    h = tete(p.k === 'facture' ? 'Facture' : 'Avoir', `<p class="mono">${esc(p.num)}</p><p>Du ${fd(p.date)}</p>${p.sur && p.sur.length ? `<p>Sur ${p.sur.map(esc).join(', ')}</p>` : ''}`)
      + `<p class="cpt-dcl"><span class="mu">Client, tel qu’écrit sur la pièce</span><b>${esc(p.tiers)}</b></p>`
      + `<table class="cpt-dt"><thead><tr><th>Désignation</th><th class="r">Qté</th><th class="r">PU TTC</th><th class="r">TVA</th><th class="r">Total TTC</th></tr></thead><tbody>${(x.L || []).map(l => `<tr><td>${esc(l.nom)}</td><td class="r">${l.q}</td><td class="r">${enEuros(l.pu)}</td><td class="r">${tauxLab(l.t)}</td><td class="r">${enEuros(Math.round(l.q * l.pu * (1 - (l.rem || 0) / 100)))}</td></tr>`).join('')}</tbody></table>`
      + `<div class="cpt-dfoot">${tauxT(sg < 0 ? negTaux(p.V) : p.V)}${totaux(sg * p.ht, sg * p.tva, sg * p.ttc)}</div>`
      + (etat ? `<p class="cpt-dst">${etat.reste > 0 ? chip('Reste dû ' + enEuros(etat.reste), etat.st === 'retard' ? 'bad s' : 'warn s') : chip('Réglée', 'ok s')}</p>` : '')
      + (p.motif ? `<p class="cpt-dst mu">Motif : ${esc(p.motif)}</p>` : '');
  } else if (p.k === 'achat' || p.k === 'avf') {
    const x = p.k === 'achat' ? M.achats.find(y => y.id === p.ref) : M.avf.find(y => y.id === p.ref), sg = p.k === 'avf' ? -1 : 1;
    titre = (p.k === 'achat' ? 'Facture d’achat ' : 'Avoir fournisseur ') + p.num;
    h = `<div class="cpt-doc-h"><div><p class="mu">Fournisseur, tel qu’écrit sur la pièce</p><p class="em">${esc(p.tiers)}</p></div><div class="r"><p class="ti">${p.k === 'achat' ? 'Facture d’achat' : 'Avoir fournisseur'}</p><p>N° du fournisseur <span class="mono">${esc(p.numF || '—')}</span></p><p>Du ${fd(p.date)}</p><p class="mu">Enregistrée sous <span class="mono">${esc(p.num)}</span>, ${esc(f.nom)}</p></div></div>`
      + `<table class="cpt-dt"><thead><tr><th>Désignation</th><th class="r">Qté</th><th class="r">PU HT</th><th class="r">TVA</th><th class="r">Total HT</th></tr></thead><tbody>${(x.L || []).map(l => `<tr><td>${esc(l.nom)}</td><td class="r">${l.q}</td><td class="r">${enEuros(l.puHt)}</td><td class="r">${tauxLab(l.t)}</td><td class="r">${enEuros(Math.round(l.q * l.puHt * (1 - (l.rem || 0) / 100)))}</td></tr>`).join('')}</tbody></table>`
      + `<div class="cpt-dfoot">${tauxT(sg < 0 ? negTaux(p.V) : p.V)}${totaux(sg * p.ht, sg * p.tva, sg * p.ttc)}</div>`
      + (p.k === 'achat' ? `<div class="cpt-pjv">${p.src === 'api' ? `<span class="cpt-pjf">${hi('send', 28)}</span><div><b>Facture électronique</b><p class="mu">Reçue par la plateforme de dématérialisation : le fichier fait foi.</p></div>` : p.piece ? `<span class="cpt-pjf">${hi('paper', 28)}</span><div><b>${esc(p.piece)}</b><p class="mu">Pièce jointe par l’établissement</p></div>` : `<span class="cpt-pjf manque">${hi('warn', 28)}</span><div><b>Pièce jointe manquante</b><p class="mu">Demandez-la au client par une question.</p></div>`}</div>` : '')
      + (p.motif ? `<p class="cpt-dst mu">Motif : ${esc(p.motif)}${p.sur.length ? ' · sur ' + p.sur.map(esc).join(', ') : ''}</p>` : '');
  } else if (p.k === 'tickets') {
    titre = 'Ventes au comptoir du ' + fd(p.date);
    h = tete('Ventes au comptoir', `<p>Journée du ${fd(p.date)}</p><p class="mono">${esc(p.num)}</p>`)
      + `<p class="cpt-dcl"><span class="mu">Tickets de caisse</span><b>${plur(p.n, 'ticket', 'tickets')}</b></p><div class="cpt-dfoot">${tauxT(p.V)}${totaux(p.ht, p.tva, p.ttc)}</div>`
      + `<p class="cpt-dst mu">Le détail ticket par ticket reste dans la caisse sécurisée de l’établissement ; la clôture de la journée arrête ces totaux.</p>`
      + (p.zid ? `<p class="cpt-dst">${fiBtn('Voir la clôture ' + p.num, 'cptvoir', { d, id: 'z:' + g + ':' + p.date }, { c: 'gray', sz: 'sm', icon: 'calc' })}</p>` : '');
  } else if (p.k === 'enc') {
    titre = (MODES_PAIEMENT[p.mode] || [p.mode])[0] + ' du ' + fd(p.date);
    const L = M.pays.filter(x => p.pays.includes(x.id));
    h = tete('Encaissements', `<p>${esc((MODES_PAIEMENT[p.mode] || [p.mode])[0])}</p><p>Journée du ${fd(p.date)}</p>`)
      + `<table class="cpt-dt"><thead><tr><th>Pièce réglée</th><th>Référence</th><th class="r">Montant</th></tr></thead><tbody>${L.map(x => `<tr><td class="mono">${esc((x.al || []).map(a => numDoc(M, a.f)).join(', ') || '—')}</td><td>${esc(x.ref || (x.cp ? 'Contre-passation' : '—'))}</td><td class="r">${enEuros(x.m)}</td></tr>`).join('')}</tbody><tfoot><tr><td colspan="2"><b>Total</b> · ${plur(L.length, 'paiement', 'paiements')}</td><td class="r"><b>${enEuros(p.ttc)}</b></td></tr></tfoot></table>`;
  } else {
    const z = cloturesDe(d, g, M).find(y => y.id === p.zid);
    titre = 'Clôture ' + p.num;
    const ligne = (lab, s, neg) => `<tr><td>${lab}</td><td class="r">${s.n}</td><td class="r">${enEuros(neg ? -s.ht : s.ht)}</td><td class="r">${enEuros(neg ? -s.tva : s.tva)}</td><td class="r">${enEuros(neg ? -s.ttc : s.ttc)}</td></tr>`;
    h = tete('Clôture de caisse', `<p class="mono">${esc(z.num)}</p><p>Journée du ${fd(z.jour)}</p><p class="mu">${z.par ? 'Par ' + esc(z.par) : 'Automatique, à minuit'}</p>`)
      + `<table class="cpt-dt"><thead><tr><th>Rubrique</th><th class="r">Nombre</th><th class="r">HT</th><th class="r">TVA</th><th class="r">TTC</th></tr></thead><tbody>${ligne('Tickets', z.tk)}${ligne('Factures', z.fa)}${ligne('Avoirs', z.av, true)}</tbody><tfoot><tr><td><b>Ventes nettes</b></td><td></td><td class="r"><b>${enEuros(p.ht)}</b></td><td class="r"><b>${enEuros(p.tva)}</b></td><td class="r"><b>${enEuros(z.ttc)}</b></td></tr></tfoot></table>`
      + `<table class="cpt-dt"><thead><tr><th>Encaissé par mode</th><th class="r">Paiements</th><th class="r">Contre-passations</th><th class="r">Montant</th></tr></thead><tbody>${Object.entries(z.enc).map(([k, e]) => `<tr><td>${esc((MODES_PAIEMENT[k] || [k])[0])}</td><td class="r">${e.n}</td><td class="r">${e.cp}</td><td class="r">${enEuros(e.m)}</td></tr>`).join('') || '<tr><td colspan="4" class="mu">Aucun paiement</td></tr>'}</tbody></table>`
      + `<div class="cpt-dtot cpt-gt"><p><span>Grand total perpétuel réel</span><b>${enEuros(z.gtr)}</b></p><p><span>Grand total perpétuel absolu</span><b>${enEuros(z.gta)}</b></p></div>`;
  }
  const s = typeC(p) ? statutDe(d, p) : null, x = s === 'q' ? cptStatuts(d)[p.id] : null;
  const foot = (s && s !== 'ok' ? `<button type="button" class="fi-btn" data-a="cptstm" data-d="${d}" data-id="${esc(p.id)}">${hi('check', 18)}Marquer traitée</button>` : '')
    + (s && s !== 'q' ? `<button type="button" class="fi-btn gray" data-a="cptq" data-d="${d}" data-id="${esc(p.id)}">${hi('mail', 18)}Poser une question</button>` : '') + `<button type="button" class="fi-btn gray" data-a="mclose">Fermer</button>`;
  fiModal({ h: esc(titre), w: 'w4', body: `<div class="cpt-doc" data-piece-ouverte="${esc(p.id)}">${h}</div>${x ? `<p class="cpt-qq">${hi('mail', 14)}Votre question, le ${fd(x.at.slice(0, 10))} : « ${esc(x.q)} »</p>` : ''}${s ? `<p class="cpt-dstat">${chip(STATUTS_CPT[s][0], STATUTS_CPT[s][1] + ' s')} <span class="mu">Lecture seule : la pièce est telle que l’établissement l’a émise ou reçue.</span></p>` : `<p class="cpt-dstat mu">Lecture seule : la pièce est telle que l’établissement l’a émise ou reçue.</p>`}`, foot });
});
A.cptstm = affichage(ds => { A.cptst({ d: ds.d, id: ds.id, s: 'ok' }); closeModal(); fiNotify('Pièce marquée traitée.'); });

/* ------------------------------------------------------------------ les gestes communs */
A.cptm = affichage(ds => { cptEtat().modele = ds.v; render(); });
A.cptf = affichage(ds => { const F = cptF(ds.d); F[ds.k] = ds.v; if (ds.k === 'c' || ds.k === 'ty' || ds.k === 'g') F.plus = 40; render(); });

/* ------------------------------------------------------------------ l'onglet dans le dossier, et les anciennes adresses */
const dosTabsAvantCompta = dosTabs;
dosTabs = function (d) {
  const T = dosTabsAvantCompta(d);
  if (cptVoitLesEtablissements(d) && !T.some(x => x.k === 'vach')) { const i = T.findIndex(x => x.k === 'pieces'); T.splice(i >= 0 ? i + 1 : 1, 0, { k: 'vach', l: 'Ventes et achats' }); }
  return T;
};
const cabDosAvantCompta = cabDos;
cabDos = function (r) {
  if (!r || r.t !== 'vach' || !DOS[r.d] || (estCab() && !dosVisible(r.d))) return cabDosAvantCompta(r);
  const tabs = dosTabs(r.d);
  if (!tabs.some(x => x.k === 'vach')) return cabDosAvantCompta(Object.assign({}, r, { t: 'syn' }));
  return dosHead(r.d, tabs, 'vach') + `<div class="tabp">${tVentesAchats(r.d)}</div>`;
};
/* l'ancien « Ouvrir l’établissement » mène à la comptabilité de cet établissement */
A.cabetab = affichage(ds => {
  if (!lienOuvert(ds.d) || !etablissementsOuverts(ds.d).some(m => m[0] === ds.g)) return fiRefuse('Cet établissement n’est pas ouvert à votre compte.');
  cptF(ds.d).g = ds.g; go({ v: 'dos', d: ds.d, t: 'vach' });
});
/* le cabinet n'entre plus dans un établissement : toute adresse d’établissement mène à l'onglet « Ventes et achats » du client */
function cptRedirige() {
  if (!estCab()) return;
  const r = routeBrute(); if (r.v !== 'm') return;
  const aLeEtablissement = d => d && DOS[d] && cptVoitLesEtablissements(d) && etablissementsOuverts(d).some(m => m[0] === r.g);
  const d = aLeEtablissement(clientOuvert()) ? clientOuvert() : liensOuverts().find(aLeEtablissement);
  if (d) { cptF(d).g = etablissementsOuverts(d).length > 1 ? r.g : ''; S.route[S.per] = { v: 'dos', d, t: 'vach' }; }
  else S.route[S.per] = { v: 'c', t: 'clients' };
}
const renderAvantCompta = render;
render = function () { cptRedirige(); return renderAvantCompta.apply(this, arguments); };
