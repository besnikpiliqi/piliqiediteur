'use strict';
/* ===================================================================
   Piliqi · maquette unique — sociétés boutiques, rôles, TVA générique,
   charges reliées au cabinet. Chargé après app-soc.js (surcharge des
   fonctions génériques), avant app-fin2.js (écrans) et app-init.js.
   =================================================================== */
SRCL.caisse = ['Caisse certifiée (Z transmis)', 'receipt'];
SRCL.piliqi = ['Saisie dans Piliqi', 'receipt'];
const MARGE_ACC = ['707400', '707410', '707420'], OSS_ACC = ['707060'];
const COLLA = { 20: '445712', 10: '445711', 5.5: '445715', 2.1: '445716', 8.5: '445717' };
const ETABS = Object.assign({ '0633': [['LYN', 'Lyon 3e · Guillotière', 'Lyon']] }, SEED.ETABS);
const etabLab = (d, g) => { const m = (ETABS[d] || []).find(x => x[0] === g); return m ? m[1] : (g ? g : 'Toute la société'); };
const NDF = { heb: 1, cad: 1, vt: 1, carb80: 0.2 };
const NDTXT = {
  heb: 'Logement ou hôtel du dirigeant ou du personnel, fourni gratuitement par l’entreprise : TVA non récupérable (art. 206, IV de l’annexe II du CGI).',
  cad: 'Cadeau de plus de 73 € TTC par objet, par an et par bénéficiaire : TVA non récupérable (art. 28-00 A de l’annexe IV du CGI).',
  vt: 'Véhicule de tourisme (achat, location, pièces, entretien) : TVA non récupérable (art. 206, IV de l’annexe II du CGI).',
  carb80: 'Gazole, essence ou superéthanol d’un véhicule de tourisme : TVA récupérable à 80 %.',
};

Object.assign(DOS, {
  '0633': { id: '0633', nom: 'SAS Lebrun Mobile', court: 'Lebrun Mobile', forme: 'SAS au capital de 15 000 €', siren: '004 459 954',
    ape: '47.42Z · Commerce de détail de matériels de télécommunication', adr: '48 cours Gambetta, Lyon 3e', act: 'Boutique de téléphonie : neuf, occasion, pièces, accessoires, réparations · 3 salariés',
    regime: 'IS · TVA au réel normal : CA3 trimestrielle (chiffre d’affaires d’au plus 1 M€) · régime de la marge pour les téléphones d’occasion', ex: '01/01/2027 – 31/12/2027', kind: 'is',
    tvaDay: 19, tvaPer: 'T', shop: 'tel', mission: ['Tenue de la comptabilité et TVA', 'Registre des téléphones et livre de police contrôlés chaque mois', 'Comptes annuels et liasse', 'Juridique annuel'],
    dir: 'nlebrun', team: { ec: 'claire', cm: 'paul', col: 'ines', jur: 'marc' }, hon: 78000, honTxt: '780 € HT par mois (tenue, TVA, comptes annuels)', budget: 96, temps: 81, color: 'd', paieExt: true,
    feats: { marge: 1, aic: 1, imp: 1, bonus: 1, web: 1 } },
  '0641': { id: '0641', nom: 'SAS Mobile Express', court: 'Mobile Express', forme: 'SAS au capital de 30 000 €', siren: '005 569 900',
    ape: '47.42Z · Commerce de détail de matériels de télécommunication', adr: '112 rue Oberkampf, Paris 11e', act: '3 boutiques de téléphonie (Paris 11e, Montreuil, Vincennes) · 7 salariés',
    regime: 'IS · TVA au réel normal : CA3 mensuelle (plus de 1 M€ de chiffre d’affaires) · régime de la marge pour l’occasion · recharges vendues en mandat', ex: '01/01/2027 – 31/12/2027', kind: 'is',
    tvaDay: 19, tvaPer: 'M', shop: 'tel', mission: ['Tenue de la comptabilité des 3 boutiques et TVA mensuelle', 'Registre des téléphones et livre de police contrôlés chaque mois', 'Comptes annuels et liasse', 'Juridique annuel'],
    dir: 'shaddad', team: { ec: 'claire', cm: 'paul', col: 'ines', jur: 'marc' }, hon: 110000, honTxt: '1 100 € HT par mois (3 boutiques)', budget: 150, temps: 128, color: 'e', paieExt: true,
    feats: { marge: 1, aic: 1, mandat: 1, bonus: 1, multi: 1 } },
  '0655': { id: '0655', nom: 'SARL Troc Multimédia', court: 'Troc Multimédia', forme: 'SARL au capital de 8 000 €', siren: '006 679 310',
    ape: '47.79Z · Commerce de détail de biens d’occasion en etablissement', adr: '7 rue Talensac, Nantes', act: 'Achat-revente d’occasion (consoles, smartphones, ordinateurs) et dépôt-vente · 2 salariés',
    regime: 'IS · TVA au réel normal : CA3 trimestrielle · régime de la marge (objets achetés à des particuliers) · dépôt-vente', ex: '01/01/2027 – 31/12/2027', kind: 'is',
    tvaDay: 19, tvaPer: 'T', shop: 'occ', mission: ['Tenue de la comptabilité et TVA trimestrielle', 'Livre de police et registre des dépôts contrôlés chaque mois', 'Comptes annuels et liasse'],
    dir: 'jmasson', team: { ec: 'claire', cm: 'paul', col: 'ines', jur: 'marc' }, hon: 65000, honTxt: '650 € HT par mois', budget: 80, temps: 61, color: 'f', paieExt: true,
    feats: { marge: 1, depot: 1, web: 1, cred: 1 } },
  '0702': { id: '0702', nom: 'SAS Maison Ferrand', court: 'Maison Ferrand', forme: 'SAS au capital de 50 000 €', siren: '007 788 995',
    ape: '47.29Z · Autres commerces de détail alimentaires en etablissement spécialisé', adr: '102 cours Lafayette, Lyon 3e', act: 'Épicerie fine et cave : Lyon (Halles) et Fort-de-France (Martinique) · 6 salariés',
    regime: 'IS · TVA au réel normal : CA3 mensuelle sur option · taux 5,5 %, 10 %, 20 % et taux DOM 2,1 % et 8,5 % · ventes à distance UE (guichet unique OSS)', ex: '01/01/2027 – 31/12/2027', kind: 'is',
    tvaDay: 24, tvaPer: 'M', shop: 'epi', mission: ['Tenue de la comptabilité des 2 établissements et TVA mensuelle', 'Déclarations OSS trimestrielles', 'Comptes annuels et liasse', 'Juridique annuel'],
    dir: 'cferrand', team: { ec: 'claire', cm: 'paul', col: 'ines', jur: 'marc' }, hon: 95000, honTxt: '950 € HT par mois (2 établissements, OSS)', budget: 130, temps: 104, color: 'g', paieExt: true,
    feats: { dom: 1, oss: 1, aic: 1, exp: 1, multi: 1 } },
});
DOS['0427'].tvaPer = 'M'; DOS['0512'].tvaPer = 'M';
Object.assign(PER, {
  nlebrun: { n: 'N. Lebrun', r: 'Propriétaire · SAS Lebrun Mobile', sp: 'soc', d: '0633', ini: 'NL', fn: 'Bonjour', role: 'prop' },
  shaddad: { n: 'S. Haddad', r: 'Propriétaire · SAS Mobile Express', sp: 'soc', d: '0641', ini: 'SH', fn: 'Bonjour', role: 'prop' },
  lfontaine: { n: 'L. Fontaine', r: 'Administrateur, tous les établissements · Mobile Express', sp: 'soc', d: '0641', ini: 'LF', fn: 'Bonjour', role: 'admin' },
  hperrin: { n: 'H. Perrin', r: 'Responsable de l’établissement de Montreuil', sp: 'soc', d: '0641', ini: 'HP', fn: 'Bonjour', role: 'resp', mgs: ['MTR'] },
  tgirard: { n: 'T. Girard', r: 'Vendeur · établissement de Vincennes', sp: 'soc', d: '0641', ini: 'TG', fn: 'Bonjour', role: 'vend', mgs: ['VIN'] },
  jmasson: { n: 'J. Masson', r: 'Propriétaire · SARL Troc Multimédia', sp: 'soc', d: '0655', ini: 'JM', fn: 'Bonjour', role: 'prop' },
  cferrand: { n: 'C. Ferrand', r: 'Propriétaire · SAS Maison Ferrand', sp: 'soc', d: '0702', ini: 'CF', fn: 'Bonjour', role: 'prop' },
  lferrand: { n: 'L. Ferrand', r: 'Administrateur, une partie des établissements (Fort-de-France)', sp: 'soc', d: '0702', ini: 'LF', fn: 'Bonjour', role: 'adminp', mgs: ['FDF'] },
  mjoseph: { n: 'M. Joseph', r: 'Responsable de l’établissement des Halles (Lyon)', sp: 'soc', d: '0702', ini: 'MJ', fn: 'Bonjour', role: 'resp', mgs: ['LYO'] },
});
/* rôles côté société (les mêmes que dans Piliqi) */
const CROLE = {
  prop: { lab: 'Propriétaire', fin: 1, tva: 1, cab: 1, accord: 1, chg: 'all', stock: 'all' },
  admin: { lab: 'Administrateur, tous les établissements', fin: 1, tva: 1, cab: 1, accord: 0, chg: 'all', stock: 'all' },
  adminp: { lab: 'Administrateur, une partie des établissements', fin: 0, tva: 0, cab: 0, accord: 0, chg: 'etab', stock: 'etab' },
  resp: { lab: 'Responsable d’un établissement', fin: 0, tva: 0, cab: 0, accord: 0, chg: 'etab', stock: 'etab' },
  vend: { lab: 'Vendeur', fin: 0, tva: 0, cab: 0, accord: 0, chg: 'own', stock: 0 },
};
function scope() { const p = PER[S.per] || {}; return Object.assign({ role: p.role || 'prop', mgs: p.mgs || null, d: p.d }, CROLE[p.role || 'prop']); }
const isSoc = () => (PER[S.per] || {}).sp === 'soc';

/* ------------------------------------------------------------------ périodes de TVA */
function perMonths(p) { if (/-T\d$/.test(p)) { const q = +p.slice(-1), y = p.slice(0, 4); return [1, 2, 3].map(i => y + '-' + String(3 * q - 3 + i).padStart(2, '0')); } return [p]; }
function curPer(d) { const D = DOS[d]; return D && D.tvaPer === 'T' ? '2027-T4' : '2027-11'; }
function perLab(p) { if (/-T\d$/.test(p)) { const q = p.slice(-1); return (q === '1' ? '1er' : q + 'e') + ' trimestre ' + p.slice(0, 4); } return mlab(p); }
function perEnd(p) { const m = perMonths(p).pop(); const n = new Date(+m.slice(0, 4), +m.slice(5, 7), 0).getDate(); return m + '-' + String(n).padStart(2, '0'); }
function bizDay(iso) { const t = new Date(iso + 'T12:00:00'); while (t.getDay() === 0 || t.getDay() === 6) t.setDate(t.getDate() + 1); return t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); }
function perDue(d) { const D = DOS[d], dd = String(D.tvaDay || 19).padStart(2, '0'); return bizDay(D.tvaPer === 'T' ? '2028-01-' + dd : '2027-12-' + dd); }
function perOpen(d) { return DOS[d].tvaPer === 'T' && TODAY <= perEnd(curPer(d)); }
const perNom = d => DOS[d].tvaPer === 'T' ? 'du 4e trimestre' : 'de novembre';

/* ------------------------------------------------------------------ CA3 générique (taux DOM, marge, autoliquidation, OSS, report) */
function ca3(d, p) {
  const ms = perMonths(p), first = ms[0] + '-01';
  const base = {}, tax = {}, ib = {}, it = {}, bb = { '445201': 0, '445202': 0, '445203': 0 };
  let mb = 0, e1 = 0, mar = 0, e3 = 0, L19 = 0, L20 = 0, L24 = 0, rep = 0, oss = 0, aic = 0;
  for (const e of S.E) {
    if (e.d !== d) continue;
    if (e.dt < first) { for (const l of e.l) if (l.a === '445670') rep += (l.d || 0) - (l.c || 0); continue; }
    if (e.liq || !ms.includes(e.dt.slice(0, 7))) continue;
    for (const l of e.l) {
      const a = l.a, v = (l.c || 0) - (l.d || 0), r = l.r;
      if (a.startsWith('70')) { if (MARGE_ACC.includes(a)) mar += v; else if (OSS_ACC.includes(a)) e3 += v; else if (r) base[r] = (base[r] || 0) + v; else e1 += v; }
      if (a === '445713') mb += l.c ? (l.mb || 0) : -(l.mb || 0);
      if ((a.startsWith('4457') && a !== '445718') || (a in bb && a !== '445203')) tax[r] = (tax[r] || 0) + v;
      if (a in bb) { const b_ = l.c ? (l.b || 0) : -(l.b || 0); bb[a] += b_; if (a === '445203') { ib[r] = (ib[r] || 0) + b_; it[r] = (it[r] || 0) + v; } else base[r] = (base[r] || 0) + b_; if (a === '445201') aic += v; }
      if (a === '445718') oss += v;
      if (a === '445620') L19 -= v; else if (/^44566/.test(a)) { L20 -= v; if (a === '445663') L24 -= v; }
    }
  }
  base[20] = (base[20] || 0) + mb;
  const L16 = Object.values(tax).reduce((s, v) => s + v, 0) + Object.values(it).reduce((s, v) => s + v, 0), L22 = Math.max(0, rep), L23 = L19 + L20 + L22;
  const A1 = Object.values(base).reduce((s, v) => s + v, 0) - bb['445201'] - bb['445202'];
  const imp = Object.keys(ib).map(Number).sort((x, y) => y - x).filter(r_ => ib[r_] || it[r_]).map(r_ => ({ r: r_, b: ib[r_], t: it[r_] || 0 }));
  const o = { p, A1, A3: bb['445202'], A4: bb['445203'], B2: bb['445201'], E1: e1, E2: mar - mb, E3: e3, mb, oss, imp,
    b20: base[20] || 0, t20: tax[20] || 0, b10: base[10] || 0, t10: tax[10] || 0, b55: base[5.5] || 0, t55: tax[5.5] || 0,
    b85: base[8.5] || 0, t85: tax[8.5] || 0, b21: base[2.1] || 0, t21: tax[2.1] || 0,
    L16, L17: aic, L19, L20, L22, L23, L24, L25: Math.max(0, L23 - L16), L28: Math.max(0, L16 - L23) };
  o.L27 = o.L25; o.L32 = o.L28; return o;
}
function tvaAmount(d, p) { p = p || curPer(d); const t = (S.tva[d] || {})[p]; return t && t.snap ? t.snap.L32 : ca3(d, p).L32; }
function liquidate(d, p) {
  const c = ca3(d, p), ms = perMonths(p), bal = {};
  for (const e of S.E) if (e.d === d && !e.liq && ms.includes(e.dt.slice(0, 7))) for (const l of e.l) if (/^445(7|2|66|62)/.test(l.a) && l.a !== '445718') bal[l.a] = (bal[l.a] || 0) + (l.d || 0) - (l.c || 0);
  const lines = [];
  for (const [a, v] of Object.entries(bal)) if (v) lines.push(v < 0 ? { a, d: -v } : { a, c: v });
  if (c.L22) lines.push({ a: '445670', c: c.L22 });
  if (c.L28) lines.push({ a: '445510', c: c.L28 }); else if (c.L27) lines.push({ a: '445670', d: c.L27 });
  return addEntry(d, 'OD', perEnd(p), 'TVA-' + p.slice(5), 'Liquidation de la TVA de ' + perLab(p) + ' (CA3)', lines, { liq: 1 });
}
/* effet des pièces en attente (estimation « avec les pièces à valider ») */
function pendingVat(d, p) {
  const ms = perMonths(p || curPer(d)); let coll = 0, ded = 0, n = 0;
  for (const x of S.PC) {
    if (x.d !== d || x.st !== 'todo' || !x.dt || !ms.includes(x.dt.slice(0, 7))) continue;
    if (x.kind === 'zt') { const z = zNorm(x.z); coll += z.tx.reduce((s, t) => s + t.t, 0) + z.occ.reduce((s, o) => s + o.tva, 0); n++; }
    else if (x.dup) n++;
    else if (x.kind === 'z') { let b10 = 0, b20 = 0; for (const [a, v] of Object.entries(x.z.parts || {})) { if (['706100', '706200', '707100'].includes(a)) b10 += v; else b20 += v; } coll += tvr(b10, 10) + tvr(b20, 20); n++; }
    else if ((x.kind === 'achat' || x.kind === 'avoir') && (x.l || []).length) { if (!x.rc) ded += dedOf(x); n++; }
  }
  return { coll, ded, n, net: coll - ded };
}
function dedOf(p) { const nd = NDF[p.nd] || 0; return (p.l || []).reduce((s, l) => s + rnd(tvr(l.ht, l.r) * (1 - nd)), 0); }

/* ------------------------------------------------------------------ Z de caisse génériques (tous établissements, tous taux) */
function zNorm(z) {
  if (z.l) return z;
  return { n: z.n, num: z.num, dt: z.dt, per: z.per, mg: null, l: Object.entries(z.parts).map(([a, ht]) => ({ a, ht, r: 20 })), tx: [{ r: 20, b: z.ht, t: z.t20 }], ht: z.ht, tva: z.t20,
    occ: z.occ && z.occ.ttc ? [{ acc: '707400', ttc: z.occ.ttc, tva: z.occ.tva, mb: z.occ.mb, items: z.occ.items }] : [], man: 0, bon: z.bonus || 0, dep: null, oss: 0, osst: 0,
    esp: z.esp, cb: z.cb, tot: z.tot, nb: z.nb };
}
function zLines(z0) {
  const z = zNorm(z0), L = [{ a: '530000', d: z.esp }, { a: '511500', d: z.cb }];
  if (z.bon) L.push({ a: '467300', d: z.bon });
  z.l.forEach(x => L.push({ a: x.a, c: x.ht, r: x.r }));
  z.tx.forEach(x => { if (x.t) L.push({ a: COLLA[x.r], c: x.t, r: x.r }); });
  let mb = 0, tv = 0; z.occ.forEach(o => { L.push({ a: o.acc, c: o.ttc - o.tva }); mb += o.mb; tv += o.tva; });
  if (tv) L.push({ a: '445713', c: tv, r: 20, mb });
  if (z.man) L.push({ a: '467400', c: z.man });
  if (z.dep) L.push({ a: '467500', c: z.dep.rev });
  if (z.oss) L.push({ a: '707060', c: z.oss }, { a: '445718', c: z.osst });
  return L;
}

/* ------------------------------------------------------------------ comptabilisation (surcharges) */
function bookPiece(pc, ov = {}) {
  const d = pc.d;
  if (pc.kind === 'zt') {
    const z = zNorm(pc.z), mg = pc.mg || z.mg || undefined;
    const e = addEntry(d, 'VT', pc.dt, pc.num, 'Z de caisse du ' + z.per + (mg ? ' · ' + etabLab(d, mg) : ''), zLines(pc.z), { src: 'z', pc: pc.id, mg });
    pc.st = 'ok'; pc.e = e.id; pc.at = stamp(); pc.byc = S.per; return e;
  }
  if (pc.kind === 'achat' && (pc.rc || pc.nd || pc.ty || pc.mg || DOS[d].shop || ov.nd != null)) {
    const src = ov.l || pc.l;
    if (!src || !src.length || !src.some(l => l.ht)) throw new Error('Pièce sans chiffres : complétez d’abord les montants.');
    const nd = ov.nd != null ? ov.nd : (NDF[pc.nd] || 0);
    const lines = []; let tot = 0, ht = 0, tva = 0, ded = 0;
    for (const l of src) {
      const t_ = tvr(l.ht, l.r), imm = l.a.startsWith('2'); ht += l.ht; tva += t_;
      if (pc.rc && t_) {
        const da = { aic: '445662', ue: '445660', imp: '445663' }[pc.rc], du = { aic: '445201', ue: '445202', imp: '445203' }[pc.rc];
        lines.push({ a: l.a, d: l.ht, r: l.r }, { a: da, d: t_, r: l.r }, { a: du, c: t_, r: l.r, b: l.ht }); tot += l.ht; ded += t_;
      } else {
        const dd = rnd(t_ * (1 - nd)), non = t_ - dd;
        lines.push(Object.assign({ a: l.a, d: l.ht + non }, l.r ? { r: l.r } : {}));
        if (dd) lines.push({ a: imm ? '445620' : '445660', d: dd, r: l.r });
        tot += l.ht + t_; ded += dd;
      }
    }
    const tacc = src.some(l => l.a.startsWith('2')) ? '404000' : '401000', t = pc.t || ov.t || ('X' + pc.id);
    if (!pc.t && !ov.t) { S.ti[d] = S.ti[d] || {}; S.ti[d][t] = pc.four || 'Fournisseur'; }
    lines.push({ a: tacc, c: tot, t, ech: pc.ech || pc.dt });
    const ty = ov.ty || pc.ty || accType(src[0].a), extra = { src: pc.src, pc: pc.id };
    if (pc.mg) extra.mg = pc.mg;
    if (ty && accType(src[0].a)) extra.ch = { ty, mg: pc.mg || null, ht, tva, ded, four: pc.four, by: pc.by, v: 'cabinet', vby: S.per, vat: stamp(), corr: ov.motif ? { by: S.per, at: stamp(), motif: ov.motif } : null };
    const e = addEntry(d, 'AC', ov.dt || pc.dt, pc.num || 'PJ-' + pc.id, (pc.four || 'Pièce') + ' · ' + pc.lib, lines, extra);
    autoLetter(d, t);
    pc.st = 'ok'; pc.e = e.id; pc.at = stamp(); pc.byc = S.per; return e;
  }
  return bookPieceBase(pc, ov);
}
function applyBank(b) {
  if (b.sg && b.sg.k === 'split') {
    const amt = Math.abs(b.m), L = clone(b.sg.l);
    L.push(b.m > 0 ? { a: '512000', d: amt } : { a: '512000', c: amt });
    const e = addEntry(b.d, 'BQ', b.dt, 'REL-' + b.dt.slice(5, 7), b.sg.lab, L, { bk: b.id });
    b.st = 'ok'; b.e = e.id; b.byc = S.per; b.at = stamp(); return true;
  }
  return applyBankBase(b);
}

/* ------------------------------------------------------------------ charges (le modèle de Piliqi, relié au cabinet) */
const CHG_TYPES = { loyer: 'Loyer', electricite: 'Électricité', gaz: 'Gaz', eau: 'Eau', telephone_internet: 'Téléphone et internet', assurances: 'Assurances', honoraires: 'Honoraires',
  entretien_reparations: 'Entretien et réparations', fournitures: 'Fournitures', carburant: 'Carburant', vehicule_tourisme: 'Véhicule de tourisme (achat, location, entretien)', hebergement: 'Hébergement',
  repas_receptions: 'Repas et réceptions', cadeaux: 'Cadeaux', transport_personnes: 'Transport de personnes', frais_bancaires: 'Frais bancaires', publicite: 'Publicité',
  transport_marchandises: 'Transport de marchandises', sous_traitance: 'Sous-traitance', location_materiel: 'Location de matériel', formation: 'Formation',
  abonnements_logiciels: 'Abonnements et logiciels', autres: 'Autres charges', impots_taxes: 'Impôts et taxes' };
const CHG_ACC = { loyer: '613200', electricite: '606110', gaz: '606100', eau: '606100', telephone_internet: '626000', assurances: '616000', honoraires: '622600', entretien_reparations: '615500',
  fournitures: '606300', carburant: '606140', vehicule_tourisme: '615500', hebergement: '625600', repas_receptions: '625700', cadeaux: '623400', transport_personnes: '625100',
  frais_bancaires: '627000', publicite: '623000', transport_marchandises: '624100', sous_traitance: '604000', location_materiel: '613500', formation: '622600',
  abonnements_logiciels: '651100', autres: '622800', impots_taxes: '635110' };
function accType(a) {
  if (!a) return null;
  if (a === '613200') return 'loyer'; if (/^(6122|6135)/.test(a)) return 'location_materiel';
  if (a === '606110' || a === '606100') return 'electricite'; if (a === '606140') return 'carburant';
  if (/^(6022|6063|6064|6068)/.test(a)) return 'fournitures'; if (/^615/.test(a)) return 'entretien_reparations'; if (/^616/.test(a)) return 'assurances';
  if (/^622[67]/.test(a)) return 'honoraires'; if (/^6234/.test(a)) return 'cadeaux'; if (/^623/.test(a)) return 'publicite';
  if (/^624/.test(a)) return 'transport_marchandises'; if (/^6251/.test(a)) return 'transport_personnes'; if (/^6256/.test(a)) return 'hebergement'; if (/^6257/.test(a)) return 'repas_receptions';
  if (/^626/.test(a)) return 'telephone_internet'; if (/^627/.test(a)) return 'frais_bancaires'; if (/^(6281|651)/.test(a)) return 'abonnements_logiciels';
  if (/^(604|611)/.test(a)) return 'sous_traitance'; if (/^63/.test(a)) return 'impots_taxes'; if (/^6[12]/.test(a)) return 'autres';
  return null;
}
function chargesOf(d) {
  const out = [];
  for (const e of S.E) {
    if (e.d !== d || e.liq || e.s === 'an' || e.xt) continue;
    if (e.ch && e.ch.annul) continue;
    if (e.ch) { const c = e.ch; out.push({ k: 'e:' + e.id, e, ty: c.ty, mg: c.mg || e.mg || null, four: c.four || '', num: e.p, dt: e.dt, ym: e.dt.slice(0, 7), ht: c.ht, tva: c.tva, ded: c.ded, ttc: c.ht + c.tva, st: 'ok', or: e.src === 'pa' ? 'pa' : e.src === 'client' ? 'client' : 'cab', by: c.by || null, vby: c.vby || null, vat: c.vat || null, corr: c.corr || null }); continue; }
    if (!/^(AC|BQ|OD)$/.test(e.j)) continue;
    const g = {};
    for (const l of e.l) { const ty = accType(l.a); if (!ty) continue; const v = (l.d || 0) - (l.c || 0); if (!v) continue; const o = g[ty] || (g[ty] = { ht: 0, tva: 0 }); o.ht += v; if (l.r) o.tva += tvr(v, l.r); }
    const four = e.s === 'cu' ? 'Récapitulatif du mois' : e.j === 'BQ' ? 'Banque (sans facture)' : (e.lib.split(' · ')[0] || '');
    for (const [ty, o] of Object.entries(g)) out.push({ k: 'e:' + e.id + ':' + ty, e, ty, mg: e.mg || null, four, num: e.p, dt: e.dt, ym: e.dt.slice(0, 7), ht: o.ht, tva: o.tva, ded: o.tva, ttc: o.ht + o.tva, st: 'ok', or: e.j === 'BQ' ? 'cab' : e.src === 'pa' ? 'pa' : (e.src === 'client' || e.src === 'mobile') ? 'client' : 'cab', recap: e.s === 'cu' });
  }
  for (const p of S.PC) {
    if (p.d !== d || p.kind !== 'achat' || p.st === 'ok' || p.st === 'rej' || p.st === 'del' || p.del) continue;
    if (!(p.sc || p.ty || (p.l || []).some(l => accType(l.a)))) continue;
    const ht = (p.l || []).reduce((s, l) => s + l.ht, 0), tva = (p.l || []).reduce((s, l) => s + tvr(l.ht, l.r), 0);
    out.push({ k: 'p:' + p.id, p, ty: p.ty || accType(((p.l || [])[0] || {}).a) || (p.sc ? 'nc' : 'autres'), mg: p.mg || null, four: p.four || '', num: p.num || '', dt: p.dt, ym: (p.dt || TODAY).slice(0, 7), ht, tva, ded: p.rc ? tva : dedOf(p), ttc: p.ttc != null ? p.ttc : ht + tva, st: p.st === 'renv' ? 'renv' : (p.sc && !(p.l || []).length) ? 'sc' : 'av', or: p.src === 'pa' ? 'pa' : 'client', by: p.by });
  }
  return out;
}
const CST = { sc: ['◦', 'Pièce sans chiffres', 'gray'], av: ['!', 'À valider', 'warn'], ok: ['✓', 'Validée', 'ok'], renv: ['↩', 'Renvoyée au client', 'bad'] };
const COR = { client: 'Saisie du client', cab: 'Saisie du comptable', pa: 'Plateforme agréée' };

/* ------------------------------------------------------------------ état initial : dossiers boutiques */
function extendState(s) {
  const since = { '0633': '2027-01-08', '0641': '2027-01-05', '0655': '2027-02-01', '0702': '2027-01-04' };
  for (const d of ['0633', '0641', '0655', '0702']) { s.L[d] = { st: 'liee', since: since[d], sh: { fact: 1, pieces: 1, banque: 1, paie: 1, jur: 1 } }; s.tva[d] = {}; s.jur[d] = { ag: null }; }
  s.cred = clone(SEED.CRED); s.vu = {}; s.lpx = clone(SEED.LPX); s.depv = clone(SEED.DEPV);
  const pcOf = (d, num) => (s.PC.find(p => p.d === d && p.num === num) || {}).id;
  s.req.push(
    { id: 'q5', d: '0641', ty: 'question', by: 'paul', at: '2027-11-29T10:05', st: 'open', due: '2027-12-08', ti: 'Facture du casque audio au nom de la société', pc: pcOf('0641', 'BL-77120'),
      tx: 'La facture de la boutique en ligne (129,90 €) est au nom d’un particulier. Demandez une facture au nom de SAS Mobile Express, avec son numéro SIREN, puis déposez-la : sans elle, la TVA ne peut pas être récupérée.' },
    { id: 'q6', d: '0702', ty: 'question', by: 'ines', at: '2027-11-25T14:30', st: 'open', due: '2027-12-10', ti: 'Preuve de sortie de l’envoi à La Réunion',
      tx: 'Pour justifier la vente sans TVA MF-RUN-11 (rhums et confitures expédiés à La Réunion), pouvez-vous déposer le document de transport ou la déclaration en douane ? Sans preuve de sortie, la TVA serait due.' },
    { id: 'q7', d: '0633', ty: 'question', by: 'ines', at: '2027-11-27T16:10', st: 'open', due: '2027-12-06', ti: 'Pièce d’identité du vendeur · rachat n° 2027-147',
      tx: 'Le rachat du 26/11 inscrit au livre de police (n° 2027-147) n’a pas de pièce d’identité. Elle est obligatoire pour tout objet d’occasion acheté à un particulier : pouvez-vous compléter la ligne depuis la caisse ?' },
  );
  s.msg.push(
    { id: 'm5', d: '0641', by: 'shaddad', at: '2027-11-30T09:12', tx: 'Bonjour Paul, j’ai déposé les tickets de la semaine. Pour le casque audio, je demande au vendeur une facture au nom de la société.' },
    { id: 'm6', d: '0641', by: 'paul', at: '2027-11-30T10:02', tx: 'Merci. Les 6 Z de fin novembre sont arrivés par la caisse : nous les comptabilisons cette semaine, puis nous vous envoyons la TVA de novembre pour accord.' },
    { id: 'm7', d: '0655', by: 'jmasson', at: '2027-10-04T18:40', tx: 'J’ai saisi un crédit de TVA de départ de 600 € en ouvrant Piliqi. C’est bien le bon montant ?' },
    { id: 'm8', d: '0655', by: 'ines', at: '2027-10-05T09:10', tx: 'Nous le vérifions avec la déclaration du 3e trimestre et le confirmons (ou le corrigeons) directement dans Piliqi.' },
    { id: 'm9', d: '0702', by: 'cferrand', at: '2027-11-28T11:20', tx: 'J’ai déposé la facture des coffrets offerts aux chefs partenaires.' },
    { id: 'm10', d: '0702', by: 'ines', at: '2027-11-28T15:05', tx: 'Merci. À 150 € TTC par chef, la TVA n’est pas récupérable (plafond de 73 € TTC par objet, par an et par bénéficiaire) : la charge reste déductible du résultat.' },
  );
  s.nt.push(
    { id: 't7', to: 'cab:0655', tag: 'prod', at: '2027-10-04T18:41', tx: 'J. Masson a saisi un crédit de TVA de départ (600 €) : à vérifier', r: { v: 'dos', d: '0655', t: 'tva' } },
    { id: 't8', to: 'cab:0641', tag: 'prod', at: '2027-11-30T19:02', tx: 'SAS Mobile Express : 5 charges déposées par l’équipe des boutiques', r: { v: 'dos', d: '0641', t: 'charges' } },
    { id: 't9', to: 'soc:0641', at: '2027-11-29T10:05', tx: 'Paul R. vous a renvoyé une pièce : facture au nom d’un particulier', r: { v: 'fin', t: 'charges' } },
    { id: 't10', to: 'soc:0702', at: '2027-11-25T14:30', tx: 'Inès B. vous demande la preuve de sortie de l’envoi à La Réunion', r: { v: 'mc', t: 'todo' } },
    { id: 't11', to: 'soc:0633', at: '2027-11-27T16:10', tx: 'Inès B. : pièce d’identité manquante au livre de police (n° 2027-147)', r: { v: 'mc', t: 'todo' } },
  );
  s.log.push(
    { d: '0641', by: 'paul', at: '2027-11-16T09:40', tx: 'a télétransmis la TVA d’octobre : acceptée par la DGFiP' },
    { d: '0641', by: 'ines', at: '2027-12-01T16:30', tx: 'a comptabilisé les Z du 1er au 21 novembre des 3 boutiques' },
    { d: '0641', by: 'paul', at: '2027-11-29T10:05', tx: 'a renvoyé au client la facture « casque audio » (au nom d’un particulier)' },
    { d: '0702', by: 'paul', at: '2027-11-21T10:12', tx: 'a télétransmis la TVA d’octobre : acceptée par la DGFiP' },
    { d: '0702', by: 'paul', at: '2027-01-14T11:00', tx: 'a vérifié le crédit de TVA de départ saisi par C. Ferrand (1 250 €)' },
    { d: '0633', by: 'paul', at: '2027-10-14T15:20', tx: 'a télétransmis la TVA du 3e trimestre : acceptée par la DGFiP' },
    { d: '0655', by: 'paul', at: '2027-10-14T15:45', tx: 'a télétransmis la TVA du 3e trimestre (crédit reporté) : acceptée par la DGFiP' },
  );
  s.docs.push(
    { id: 'd12', d: '0641', dt: '2027-11-16', ti: 'TVA d’octobre 2027 (CA3) · accusé de réception de la DGFiP', k: 'Déclaration' },
    { id: 'd13', d: '0702', dt: '2027-11-21', ti: 'TVA d’octobre 2027 (CA3) · accusé de réception de la DGFiP', k: 'Déclaration' },
    { id: 'd14', d: '0702', dt: '2027-10-29', ti: 'Déclaration OSS du 3e trimestre 2027 · accusé du guichet unique', k: 'Déclaration' },
    { id: 'd15', d: '0633', dt: '2027-10-14', ti: 'TVA du 3e trimestre 2027 (CA3) · accusé de réception de la DGFiP', k: 'Déclaration' },
    { id: 'd16', d: '0655', dt: '2027-10-14', ti: 'TVA du 3e trimestre 2027 (CA3, crédit reporté) · accusé de réception', k: 'Déclaration' },
    { id: 'd17', d: '0641', dt: '2027-01-05', ti: 'Lettre de mission 2027 (signée)', k: 'Mission' },
    { id: 'd18', d: '0702', dt: '2027-01-04', ti: 'Lettre de mission 2027 (signée)', k: 'Mission' },
  );
  return s;
}

/* ------------------------------------------------------------------ contrôles, échéances et tâches (surcharges) */
function controls(d) {
  const c = controlsBase(d), D = DOS[d];
  if (!D.shop) return c;
  const add = (cyc, ti, st, tx, r) => c.push({ cyc, ti, st, tx, r });
  const reg = SEED.REG[d] || [], lp = (S.lpx || SEED.LPX)[d] || [], b = balances(d);
  if (lp.length) {
    const noid = lp.filter(x => !(x.v && (x.v.pid || x.v.pro))), nock = lp.filter(x => x.v && (x.v.pid || x.v.pro) && !x.chk);
    add('Stock et occasions', 'Livre de police (rachats à des particuliers)', noid.length ? 'bad' : nock.length ? 'warn' : 'ok',
      noid.length ? noid.map(x => 'Rachat n° ' + x.n + ' du ' + fd(x.dt) + ' : pièce d’identité du vendeur non enregistrée').join(' · ')
        : nock.length ? plural(nock.length, 'rachat') + ' dont la pièce d’identité n’a pas été contrôlée' : plural(lp.length, 'rachat') + ' inscrits avec identité, pièce et signature', { v: 'dos', d, t: 'stock', x: 'lp' });
    const cash = lp.filter(x => x.pay === 'esp' && x.prix > 100000);
    add('Stock et occasions', 'Rachats payés en espèces', cash.length ? 'bad' : 'ok', cash.length ? plural(cash.length, 'rachat') + ' au-delà de 1 000 € en espèces' : 'Aucun rachat payé en espèces au-delà de 1 000 €', { v: 'dos', d, t: 'stock', x: 'lp' });
  }
  if (reg.length) {
    const sold_ = reg.filter(o => o.st === 'vendu' && o.reg === 'marge' && o.dtV >= '2027-11-01');
    const tReg = sold_.reduce((s, o) => s + o.tva, 0); let tZ = 0;
    S.E.filter(e => e.d === d && !e.liq && e.dt >= '2027-11-01' && e.dt <= '2027-11-30').forEach(e => e.l.forEach(l => { if (l.a === '445713') tZ += (l.c || 0) - (l.d || 0); }));
    S.PC.filter(p => p.d === d && p.kind === 'zt' && p.st === 'todo').forEach(p => { tZ += zNorm(p.z).occ.reduce((s, o) => s + o.tva, 0); });
    add('Stock et occasions', 'TVA sur marge : registre et caisses', tReg === tZ ? 'ok' : 'warn', tReg === tZ ? 'Novembre : ' + eur(tZ) + ' de TVA sur marge, identique entre le registre des objets et les ventes (Z et ventes en ligne)' : 'Écart de ' + eur(tZ - tReg) + ' entre les ventes et le registre', { v: 'dos', d, t: 'stock', x: 'marge' });
    const old = reg.filter(o => o.st === 'stock' && days(o.dtA, TODAY) > 90);
    add('Stock et occasions', 'Objets en stock depuis plus de 90 jours', old.length ? 'warn' : 'ok', old.length ? old.map(o => o.mod + ' (acheté le ' + fd(o.dtA) + ', ' + eur(o.pa) + ')').join(' · ') + ' : dépréciation à étudier à la clôture' : 'Aucun objet ancien', { v: 'dos', d, t: 'stock' });
  }
  if (D.feats.mandat) add('Ventes et clients', 'Recharges vendues pour l’opérateur (mandat)', 'ok', eur(-sold(b, '467400')) + ' encaissés pour le compte de l’opérateur, hors chiffre d’affaires : seule la commission est taxée', null);
  if (D.feats.depot) add('Stock et occasions', 'Dépôt-vente : sommes dues aux déposants', 'ok', eur(-sold(b, '467500')) + ' à reverser aux déposants, registre des dépôts à jour', { v: 'dos', d, t: 'stock', x: 'dep' });
  if (D.feats.dom) add('État : TVA et IS', 'Taux de TVA des DOM', 'ok', 'Fort-de-France : ventes à 8,5 % et 2,1 % (CIBS, art. L. 213-151), aucun taux de métropole sur cet établissement', { v: 'dos', d, t: 'tva' });
  if (D.feats.exp) { const q = S.req.find(x => x.id === 'q6' && x.st !== 'closed'); add('État : TVA et IS', 'Ventes sans TVA vers La Réunion', q && q.st === 'open' ? 'warn' : 'ok', q && q.st === 'open' ? 'Facture MF-RUN-11 : preuve de sortie demandée au client (sans elle, la TVA est due)' : 'Preuves de sortie reçues', { v: 'dos', d, t: 'echanges' }); }
  if (D.feats.oss) add('État : TVA et IS', 'Ventes à distance dans l’Union européenne', 'ok', 'Au-delà de 10 000 € HT par an pour l’ensemble de l’Union : TVA du pays de l’acheteur, déclarée au guichet unique (OSS) · ' + eur(-sold(b, '445718')) + ' à déclarer pour le 4e trimestre', null);
  const cr = (S.cred || {})[d];
  if (cr) add('État : TVA et IS', 'Crédit de TVA de départ', cr.st === 'verifie' ? 'ok' : 'warn', cr.st === 'verifie' ? 'Vérifié par ' + (cr.par || 'le cabinet') + ' : ' + eur(cr.cabinet) + ' (' + cr.per + ')' : 'Saisi par ' + cr.by + ' : ' + eur(cr.decl) + ' · la CA3 du ' + cr.per + ' indique ' + eur(cr.cabinet), { v: 'dos', d, t: 'tva' });
  const nd = chargesOf(d).filter(x => x.st === 'av' && x.p && x.p.nd);
  if (nd.length) add('Charges', 'Charges dont la TVA n’est pas récupérable', 'warn', nd.map(x => x.four + ' · ' + CHG_TYPES[x.ty].toLowerCase()).join(' · '), { v: 'dos', d, t: 'charges' });
  return c;
}
const CFE = { '0633': 64000, '0641': 294000, '0655': 52000, '0702': 206000 };
const ISA = { '0633': 168000, '0641': 285000, '0655': 61000, '0702': 190000 };
const DOTX = { '0633': 620000, '0641': 1850000, '0655': 410000, '0702': 1540000 };
function echeances(d) {
  const D = DOS[d];
  if (!D.shop) return echeancesBase(d);
  const L = [], add = (dt, ti, amt, who, st, r, k) => L.push({ d, dt, ti, amt, who, st, r, k }), P = SEED.PAIEX[d] || {};
  if (D.tvaPer === 'T') add(perDue(d), 'TVA du 4e trimestre (CA3)', tvaDue(d), 'Estimation à date · préparée par le cabinet en janvier (octobre à décembre), télétransmise après votre accord', 'plan', { v: 'dos', d, t: 'tva' }, 'Fiscal');
  else {
    add(perDue(d), 'TVA de novembre (CA3)', tvaDue(d), (S.tva[d] || {})[curPer(d)] && S.tva[d][curPer(d)].snap ? 'Préparée par le cabinet, télétransmise après votre accord' : 'Estimation à date · préparée par le cabinet, télétransmise après votre accord', tvaSt(d) === 'acc' ? 'done' : 'todo', { v: 'dos', d, t: 'tva' }, 'Fiscal');
    add(bizDay('2028-01-' + String(D.tvaDay).padStart(2, '0')), 'TVA de décembre (CA3)', null, 'Préparée par le cabinet', 'plan', { v: 'dos', d, t: 'tva' }, 'Fiscal');
  }
  add('2027-12-15', 'DSN de novembre et cotisations sociales', (P.urssaf || 0) + (P.retraite || 0) + (P.pas || 0), 'Déposée par le prestataire de paie · prélèvement automatique', 'todo', { v: 'dos', d, t: 'remu' }, 'Social');
  if (ISA[d]) { const E_ = isEst(d); add('2027-12-15', 'Acompte d’impôt sur les sociétés n°4', E_.a4, E_.dispense ? 'Dispense possible : les acomptes versés couvrent l’impôt estimé (à confirmer avec le cabinet)' : E_.mod ? 'Minoration possible au vu de l’impôt estimé (acompte normal : ' + eur0(E_.a4n) + ')' : 'Paiement en ligne préparé par le cabinet', E_.dispense ? 'plan' : 'todo', { v: 'dos', d, t: 'impots' }, 'Fiscal'); }
  add('2027-12-15', 'CFE 2027 (solde)', CFE[d], D.feats.multi ? 'Un avis par commune d’implantation · prélèvement à l’échéance' : 'Avis dans l’espace professionnel · prélèvement à l’échéance', 'todo', { v: 'dos', d, t: 'impots' }, 'Fiscal');
  add('2027-12-10', 'E-reporting des ventes aux particuliers (novembre)', null, 'Transmis automatiquement par la plateforme agréée à partir des Z de caisse', 'done', null, 'Fiscal');
  if (D.feats.bonus) add('2027-12-10', 'Remboursement des bonus réparation de novembre', null, 'Demande déposée sur la plateforme de l’éco-organisme', 'todo', null, 'Ventes');
  if (D.feats.depot) add('2027-12-10', 'Reversement aux déposants (objets vendus en novembre)', null, 'Virements préparés depuis le registre des dépôts', 'todo', { v: 'dos', d, t: 'stock', x: 'dep' }, 'Ventes');
  if (D.feats.oss) add('2028-01-31', 'Déclaration OSS du 4e trimestre (ventes à distance UE)', -sold(balances(d), '445718'), 'Guichet unique : TVA de chaque pays de l’Union, payée en une fois', 'plan', { v: 'dos', d, t: 'tva' }, 'Fiscal');
  add('2028-05-03', 'Liasse fiscale 2027 (2065 et annexes)', null, 'Télétransmise par le cabinet · délai jusqu’au 18/05/2028 en EDI', 'plan', null, 'Fiscal');
  add('2028-06-30', 'Approbation des comptes 2027', null, S.jur[d] && S.jur[d].ag ? 'Assemblée prévue le ' + fd(S.jur[d].ag) : 'Dans les 6 mois de la clôture', S.jur[d] && S.jur[d].ag ? 'done' : 'plan', { v: 'dos', d, t: 'juridique' }, 'Juridique');
  return L.sort((a, b) => a.dt.localeCompare(b.dt));
}
function tasks(per) {
  let t = tasksBase(per).filter(x => !(DOS[x.d].tvaPer === 'T' && /TVA de novembre/.test(x.tx)));
  if (can('prod')) for (const d of DLIST) {
    const cr = (S.cred || {})[d];
    if (cr && cr.st === 'a_verifier') t.push({ d, pr: 1, tx: 'Crédit de TVA de départ à vérifier (' + eur(cr.decl) + ' saisis par ' + cr.by + ')', r: { v: 'dos', d, t: 'tva' } });
    const av = chargesOf(d).filter(x => x.st === 'av' && x.p && x.p.src !== 'caisse').length;
    if (av && DOS[d].shop) t.push({ d, pr: 2, tx: plural(av, 'charge') + ' à valider (déposées par la société)', r: { v: 'dos', d, t: 'charges' } });
  }
  if (can('prod')) for (const d of NLIST()) { const n = onbLeft(d); if (n && Object.values(DOS[d].team).includes(S.per)) t.push({ d, pr: 1, tx: 'Mise en place du dossier : ' + plural(n, 'étape') + ' à faire', r: { v: 'dos', d, t: 'onb' } }); }
  return t.sort((a, b) => a.pr - b.pr);
}
