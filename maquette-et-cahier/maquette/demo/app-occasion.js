'use strict';
/* ==================================================================
   OBJETS D'OCCASION : un produit naît d'une facture d'achat, et le livre de police la fait naître ou la référence
   - acheté à un particulier : l'inscription au livre crée la facture d'achat, validée tout de suite ;
     son n° de facture est le n° de police ; une ligne par objet : référence = n° de l'objet au livre,
     description = l'objet, prix payé sans TVA ; chaque objet entre en stock (1), une seule fois ;
   - acheté à un professionnel : sa facture se saisit d'abord dans « Factures d'achat » avec une « ligne de lot »
     (description et total, sans nombre d'objets : la facture peut dire « un lot de téléphones ») ; cette ligne ne crée
     ni produit ni stock ; l'inscription au livre la référence, chaque objet y reçoit sa part et entre en stock (1) ;
     la somme des parts est le total du lot ; un gros lot s'inscrit en plusieurs fois, « Reste à inscrire » le dit ;
   - un objet est unique : quantité 1, jamais réapprovisionné ; vendu, il sort des produits à vendre ;
   - la ligne du livre ne change jamais : la vente se lit sur la fiche du produit et au registre des objets.
   ================================================================== */
const estLot = l => !!(l && l.lot);
const ttcDuLot = l => l.puHt + Math.round(l.puHt * l.t / 100);
const inscritDuLot = l => (l.ins || []).reduce((s, x) => s + x.ttc, 0);
const resteDuLot = l => ttcDuLot(l) - inscritDuLot(l);
const tiersAchat = (M, a) => a.vend || nomFour(M, a.four);
const tauxNormalDuEtab = (d, g) => tauxDuTerritoire(etabFiche(d, g).terr, false);
const garderLeEtablissement = (d, g, M) => { S.md = S.md || {}; S.md[d + ':' + g] = M; };
const plageLp = (de, a) => de === a ? 'n° ' + de : 'n° ' + de + ' à ' + a;
/* les lots des factures d'achat validées qui attendent encore leur inscription au livre de police */
const lotsAInscrire = (M, four) => M.achats.filter(a => a.st === 'validee' && (!four || a.four === four)).flatMap(a => a.L.filter(l => estLot(l) && resteDuLot(l) > 0).map(l => ({ a, l })));
/* une ligne de vente d'un objet revendu sur la marge : la facture n'affiche pas de TVA */
const estMarge = (M, l) => !!(l && ((M.produits.find(p => p.id === l.k) || {}).occ || {}).reg === 'marge');
const AIDE_LOT_ACHAT = 'Un professionnel vous vend un lot d’objets d’occasion (par exemple « un lot de téléphones ») : saisissez sa description et son total, comme sur sa facture, même sans le nombre d’objets. Cette ligne ne crée ni produit ni stock : après la validation, inscrivez le lot au livre de police ; chaque objet y reçoit sa part du prix et entre en stock, une seule fois.';
const AIDE_PRIX_OCC = 'Un objet d’occasion est unique : son prix de vente se fixe ici. Revendu sur la marge, sa facture n’affiche pas de TVA : la TVA se calcule sur la marge (prix de vente moins prix d’achat).';

/* ------------------------------------------------------------------ à l'inscription au livre : la facture d'achat et les produits */
function produitDeLObjet(d, g, M, z, cout, achat, ligne) {
  const reg = z.o.reg;
  const p = { id: 'po' + uid('n'), ref: z.y.n, nom: z.y.obj, pu: null, t: reg === 'marge' ? 0 : tauxNormalDuEtab(d, g), suivi: true, stock: 1, seuil: 0, cmup: cout, four: achat.four || null, cb: z.y.imei || z.y.sn || '', arch: false, cree: TODAY,
    occ: { lp: z.y.n, mg: g, reg, ach: achat.id, lot: ligne ? ligne.k : null, pa: z.y.prix, o: z.o.id } };
  M.produits.push(p); z.o.prod = p.id;
  return p;
}
/* le coût de chaque objet : sa part (sans TVA sur la marge) ; avec TVA facturée, sa part hors taxe, le dernier objet
   ajusté au centime pour que la somme soit le hors taxe du lot quand l'inscription le termine */
function coutsDesObjets(Z, l, prix) {
  if (!l || !l.t) return Z.map(z => z.y.prix);
  const htDeja = (l.ins || []).reduce((s, x) => s + (x.ht || 0), 0), ht = prix === resteDuLot(l) ? l.puHt - htDeja : Math.round(prix * 100 / (100 + l.t));
  let reste = ht;
  return Z.map((z, i) => { if (i === Z.length - 1) return reste; const c = Math.round(z.y.prix * 100 / (100 + l.t)); reste -= c; return c; });
}
function entrerEnStock(d, g, Z, ctx) {
  const M = etabData(d, g), n0 = Z[0].y.n, nDer = Z[Z.length - 1].y.n;
  let a;
  if (ctx.fac) {
    a = M.achats.find(x => x.id === ctx.fac.ach);
    const l = a && a.L.find(x => x.k === ctx.fac.ligne); if (!l) return null;
    const C = coutsDesObjets(Z, l, ctx.prix);
    Z.forEach((z, i) => produitDeLObjet(d, g, M, z, C[i], a, l));
    l.ins = (l.ins || []).concat({ de: n0, a: nDer, ttc: ctx.prix, ht: C.reduce((s, c) => s + c, 0), at: TODAY });
  } else {
    const id = 'ac' + uid('n'), P = Z.map(z => produitDeLObjet(d, g, M, z, z.y.prix, { id, four: null }, null));
    const L = Z.map((z, i) => ({ k: P[i].id, ref: z.y.n, nom: z.y.obj, q: 1, puHt: z.y.prix, t: 0 }));
    M.seq.ACH++;
    a = { id, num: 'ACH-' + g + '-2027-' + String(M.seq.ACH).padStart(6, '0'), four: null, vend: 'Particulier · ' + [ctx.vend.nom, ctx.vend.pre].filter(Boolean).join(' '), numF: n0 === nDer ? n0 : n0 + ' à ' + nDer,
      date: TODAY, val: TODAY, st: 'validee', src: 'livre', piece: ctx.bon || null, esc: 0, notes: '', L, ...totAchat(L), par: PER[S.per].n, livre: [{ de: n0, a: nDer, mg: g }], pay: ctx.pay };
    M.achats.push(a);
    Z.forEach(z => { z.y.ach = a.id; z.y.achNum = a.num; });
  }
  garderLeEtablissement(d, g, M);
  return a;
}

/* ------------------------------------------------------------------ « Factures d'achat » : la ligne de lot */
const ligneLotForm = (l, j) => `<tr class="pg-lot" data-lot><td>Lot d’occasion · ${esc(l.nom)}<small class="blk pg-gris">À inscrire au livre de police après la validation</small></td><td class="r">1 lot</td><td class="r"><span class="fi-in pg-num"><input value="${n2(l.puHt)}" inputmode="decimal" data-c="achp" data-j="${j}" aria-label="Total du lot hors TVA"><span class="sfx">€</span></span></td><td class="r">${l.t ? tauxTxt(l.t) : 'Sans TVA'}</td><td class="r">${enEuros(l.puHt)}</td><td><button type="button" class="ib" data-a="achx" data-j="${j}" aria-label="Retirer le lot">${hi('x', 18)}</button></td></tr>`;
const blocLotAchat = () => `<div class="pg-lotadd pg-mt"><p class="fi-desc pg-lot-t"><b>Lot d’occasion</b> à inscrire au livre de police${bulleInfo(AIDE_LOT_ACHAT, 'le lot d’occasion')}</p>${fx.grid(3, fx.text('lotnom', 'Description du lot', { max: 120, ph: 'Lot de téléphones' }), fx.text('lottot', 'Total du lot hors TVA', { mode: 'decimal', sfx: '€' }), fx.sel('lottva', 'TVA sur sa facture', [['marge', 'Pas de TVA (régime de la marge)'], ['normal', 'TVA facturée']]))}<div class="pg-row">${fiBtn('Ajouter le lot', 'achlot', {}, { c: 'gray', icon: 'plus' })}</div></div>`;
A.achlot = ecrit('transition.md', (ds, el) => {
  const form = el.closest('form'), { d, g, M } = ctxEtab(), B = brouillonDe(M, 'achat:new'); B.L = B.L || [];
  ['four', 'numF', 'date', 'esc', 'notes'].forEach(k => { if (form[k]) B[k] = form[k].value; });
  const nom = form.lotnom.value.trim(), tot = centimes(form.lottot.value), tva = form.lottva.value;
  if (!nom) return fiRefuse('Décrivez le lot comme sur la facture du fournisseur, par exemple « Lot de téléphones ».');
  if (!(tot > 0)) return fiRefuse('Indiquez le total du lot hors TVA, comme sur la facture.');
  B.L.push({ k: 'lot:' + uid('n'), lot: {}, ref: 'Lot', nom, q: 1, puHt: tot, t: tva === 'normal' ? tauxNormalDuEtab(d, g) : 0 });
  render(); fiNotify('Lot ajouté : il entrera en stock objet par objet, à son inscription au livre de police.');
});
/* sur la facture d'achat : ce que le livre a déjà inscrit du lot, et ce qui reste */
function etatDuLot(d, g, a, l) {
  const ins = l.ins || [], reste = resteDuLot(l);
  const fait = ins.map(x => `<span class="pg-lotst ok">Inscrit au livre de police : ${typeof livreAuEtablissement === 'function' && livreAuEtablissement(d, g) ? lienM(esc(plageLp(x.de, x.a)), 'police') : esc(plageLp(x.de, x.a))} · ${enEuros(x.ttc)}</span>`).join('');
  const att = a.st !== 'validee' ? '<span class="pg-lotst">À inscrire au livre de police après la validation</span>' : reste > 0 ? `<span class="pg-lotst wa">Reste à inscrire au livre de police : <b>${enEuros(reste)}</b>${ins.length ? '' : ' (tout le lot)'}</span>` : '';
  return fait + att;
}
const ligneLotVue = (d, g, a, l, retour) => `<tr data-ligne-achat="Lot" data-lot><td>Lot</td><td>${esc(l.nom)}${etatDuLot(d, g, a, l)}</td><td class="r">${(l.ins || []).length ? plur(objetsDuLot(a, l), 'objet', 'objets') : '1 lot'}</td><td class="r">${enEuros(l.puHt)}</td><td class="r">${l.t ? tauxTxt(l.t) : 'Sans TVA'}</td><td class="r">${enEuros(l.puHt)}</td>${retour ? '<td></td>' : ''}</tr>`;
const objetsDuLot = (a, l) => (l.ins || []).reduce((s, x) => s + (lpEcart(x.de, x.a) + 1), 0);
const lpEcart = (de, a) => { const m1 = String(de).match(/(\d+)$/), m2 = String(a).match(/(\d+)$/); return m1 && m2 ? Math.max(0, +m2[1] - +m1[1]) : 0; };

/* ------------------------------------------------------------------ le produit d'un objet : sa fiche et son prix de vente */
function sectionObjet(d, g, M, p) {
  const o = (((S.regx || {})[d]) || []).find(x => x.id === p.occ.o) || {}, a = M.achats.find(x => x.id === p.occ.ach);
  const vendu = p.stock <= 0;
  return fiSec('Objet d’occasion', fiIl([['N° au livre de police', `<span class="mono">${esc(p.occ.lp)}</span>`], ['Régime de revente', p.occ.reg === 'marge' ? fiBadge('TVA sur la marge', 'info') : fiBadge('TVA normale', 'gray')],
    ['IMEI ou n° de série', p.cb ? esc(p.cb) : null, 'Sans numéro (hors service au rachat)'], ['Prix d’achat', enEuros(p.occ.pa) + (p.occ.lot ? ' <small class="pg-gris">(sa part du lot)</small>' : '')],
    ['Facture d’achat', a ? lienM(esc(a.num), 'achats', { x: a.id }) + (a.src === 'livre' ? ' <small class="pg-gris">(créée par l’inscription au livre)</small>' : ' <small class="pg-gris">(n° ' + esc(a.numF) + ' du fournisseur)</small>') : null],
    ['Vente', vendu ? 'Vendu le ' + fd(o.dtV || TODAY) + (o.doc ? ' · ' + esc(o.doc) : '') : p.pu == null ? fiBadge('Prix à fixer', 'warning') : 'En vente · ' + enEuros(p.pu)]], 2)
    + '<p class="fi-desc pg-mt">La ligne du livre de police ne change jamais : la vente se lit ici et au registre des objets.</p>');
}
A.occprix = ecrit('transition.md', ds => {
  const { M } = ctxEtab(), p = M.produits.find(x => x.id === ds.id);
  if (!p || !p.occ || p.stock <= 0) return fiRefuse('Cet objet est déjà vendu.', 'warning');
  fiModal({ f: 'occprix', h: 'Prix de vente · n° ' + esc(p.occ.lp), hid: { id: p.id }, submit: 'Enregistrer le prix', body: `<p class="fi-desc">${esc(p.nom)}${bulleInfo(AIDE_PRIX_OCC, 'le prix de vente d’un objet d’occasion')}</p>` + fx.text('pu', 'Prix de vente TTC', { req: 1, mode: 'decimal', sfx: '€', val: p.pu != null ? n2(p.pu) : '' }) });
});
F.occprix = ecrit('transition.md', f => {
  const { M } = ctxEtab(), p = M.produits.find(x => x.id === fval(f, 'id')), pu = centimes(fval(f, 'pu'));
  if (!p || !p.occ || p.stock <= 0) { closeModal(); return fiRefuse('Cet objet est déjà vendu.', 'warning'); }
  if (!(pu > 0)) return fiRefuse('Indiquez le prix de vente TTC.');
  p.pu = pu; closeModal(); render(); fiNotify('Prix enregistré : l’objet n° ' + esc(p.occ.lp) + ' se vend dans la caisse, les devis et les factures.');
});
/* à la vente et au retour : le registre des objets suit, la ligne du livre ne bouge pas */
function occVendus(d, g, M, doc) {
  for (const l of doc.L || []) {
    const p = M.produits.find(x => x.id === l.k); if (!p || !p.occ) continue;
    const o = (((S.regx || {})[d]) || []).find(x => x.id === p.occ.o); if (!o) continue;
    const c = calcLigne(l);
    Object.assign(o, { st: 'vendu', dtV: doc.at, pv: c.ttc, ch: 'etab', doc: doc.num });
    if (o.reg === 'marge') { const t0 = tauxNormalDuEtab(d, g), m = c.ttc - o.pa - (o.fr || 0); o.tva = m > 0 ? Math.round(m * t0 / (100 + t0)) : 0; o.mb = m - o.tva; }
    else { o.tva = c.tva; o.mb = c.ht - p.cmup; }
  }
}
function occRendus(d, M, L) {
  for (const l of L || []) {
    const p = M.produits.find(x => x.id === l.k); if (!p || !p.occ) continue;
    const o = (((S.regx || {})[d]) || []).find(x => x.id === p.occ.o); if (!o) continue;
    o.st = 'stock'; ['dtV', 'pv', 'ch', 'doc', 'tva', 'mb'].forEach(k => delete o[k]);
  }
}
/* dans une vente : un objet est unique, il a un prix, il n'est pas déjà vendu */
function refusObjet(p, B, n) {
  if (!p.occ) return '';
  if (p.stock <= 0) return 'L’objet n° ' + p.occ.lp + ' est déjà vendu : un objet d’occasion est unique.';
  if (p.pu == null) return 'Fixez d’abord le prix de vente de l’objet n° ' + p.occ.lp + ' : sur sa fiche, dans « Produits ».';
  if (n > 1 || (B.L || []).some(x => x.k === p.id)) return 'L’objet n° ' + p.occ.lp + ' est unique : sa quantité reste 1.';
  return '';
}
const objetTropVendu = (M, L) => L.find(l => { const p = M.produits.find(y => y.id === l.k); return p && p.occ && l.q > Math.max(0, p.stock); });

/* ------------------------------------------------------------------ le bon de rachat signé, dans le ZIP des achats (maquette : un PDF fictif à sa place) */
function pdfDuBonDeRachat(d, g, x) {
  const f = etabFiche(d, g), I = identite(d), P = nouveauPdf(), HAUT = 800, BAS = 140;
  P.page();
  let y = HAUT;
  P.texte(50, y, couperPdf(f.nom, 290, 14), { taille: 14, gras: 1 });
  P.texte(50, y - 16, couperPdf(adresseDe(f), 290, 9), { taille: 9 });
  P.texte(50, y - 28, 'SIRET ' + siretLisible(f.siret), { taille: 9, gris: 1 });
  P.texte(370, y, 'BON DE RACHAT', { taille: 15, gras: 1 });
  P.texte(370, y - 18, 'N° au livre', { taille: 9, gris: 1 }); P.texte(450, y - 18, couperPdf(x.numF, 95, 9), { taille: 9 });
  P.texte(370, y - 31, 'Date', { taille: 9, gris: 1 }); P.texte(450, y - 31, fd(x.date), { taille: 9 });
  y -= 70;
  P.cadre(50, y - 40, 495, 52);
  P.texte(60, y, 'Vendeur', { taille: 8, gras: 1, gris: 1 });
  P.texte(60, y - 14, couperPdf(x.vend || '', 470, 10), { taille: 10, gras: 1 });
  P.texte(60, y - 27, 'Pièce d’identité relevée au livre de police', { taille: 8.5, gris: 1 });
  y -= 70;
  const X = [56, 130, 539];
  P.fond(50, y - 6, 495, 20); [['N° au livre', 0], ['Objet', 1], ['Prix payé', 2]].forEach(([c, i]) => P.texte(X[i], y, c, { taille: 8.5, gras: 1, droite: i === 2 })); y -= 22;
  for (const l of x.L || []) {
    if (y < BAS + 40) { P.page(); y = HAUT; }
    P.texte(X[0], y, l.ref, { taille: 9 }); P.texte(X[1], y, couperPdf(l.nom, 340, 9), { taille: 9 }); P.texte(X[2], y, enEuros(l.puHt), { taille: 9, droite: 1 });
    y -= 16; P.trait(50, y + 8, 545, y + 8, { clair: 1, ep: 0.5 });
  }
  y -= 8;
  P.texte(380, y, 'Total payé', { taille: 11, gras: 1 }); P.texte(539, y, enEuros(x.ttc), { taille: 11, gras: 1, droite: 1 });
  y -= 16;
  P.texte(380, y, 'Règlement : ' + ({ vir: 'virement', chq: 'chèque', esp: 'espèces' }[x.pay] || '—'), { taille: 9 });
  y -= 30;
  P.texte(50, y, 'Le vendeur certifie être propriétaire des objets et les cède librement. Signature du vendeur :', { taille: 9 });
  piedsPdf(P, [(I.rs || rsClient(d)) + ' · SIREN ' + sirenBrut(d), 'Achat à un particulier : pas de TVA déductible ; l’objet se revend sur la marge.'], 'Maquette PILIQI · données fictives · dans PILIQI, le bon signé joint au livre de police, tel quel');
  return P.octets('Bon de rachat ' + x.numF);
}

/* ------------------------------------------------------------------ la facture d'achat montre ses objets du livre de police :
   un tableau, une ligne par objet (n° de police, objet, prix payé, produit né de l'objet), au lieu de « Objets inscrits » répété */
function objetsDeLAchat(d, g, a) {
  const R = [];
  (a.livre || []).forEach(l => {
    const mg = l.mg || g, Y = lignesDu(d, mg);
    const m0 = String(l.de).match(/^(.*?)(\d+)$/), m1 = String(l.a || l.de).match(/^(.*?)(\d+)$/);
    const nb = m0 && m1 && m0[1] === m1[1] && +m1[2] >= +m0[2] ? Math.min(500, +m1[2] - +m0[2] + 1) : (l.a && l.a !== l.de ? 2 : 1);
    const N = m0 && m1 && m0[1] === m1[1] ? Array.from({ length: nb }, (_, k) => numeroPlus(l.de, k)) : [l.de].concat(nb > 1 ? [l.a] : []);
    N.forEach(n => R.push({ n, mg, y: Y.find(z => z.n === n) }));
  });
  return R;
}
function sectionLivreDeLAchat(d, g, D, M, a) {
  const R = objetsDeLAchat(d, g, a); if (!R.length) return '';
  const voirP = typeof dbVoit === 'function' ? dbVoit(D, 'produits') : true;
  const rows = R.map(({ n, mg, y }) => {
    const p = M.produits.find(x => x.occ && x.occ.lp === n && (x.occ.mg || g) === mg);
    const num = typeof livreAuEtablissement === 'function' && livreAuEtablissement(d, mg) ? lienM(esc('n° ' + n), 'police') : esc('n° ' + n);
    const prod = p ? (voirP ? lienM(esc(p.ref), 'produits', { x: p.id }) : esc(p.ref)) + `<span class="pg-lotst${p.stock > 0 ? ' ok' : ''}">${p.stock > 0 ? 'En stock' : 'Vendu'}</span>` : '—';
    return `<tr data-objet-livre="${esc(n)}"><td>${num}</td><td>${y ? esc(y.obj) : '—'}</td><td class="r">${y ? enEuros(y.prix) : '—'}</td><td>${prod}</td></tr>`;
  }).join('');
  const desc = a.src === 'livre' ? 'Créée par l’inscription au livre de police : son n° de facture est le n° de police.' : 'Objets de cette facture inscrits au livre de police de cet établissement.';
  return fiSec('Livre de police', `<p class="fi-desc">${desc} ${bulleInfo('Chaque objet inscrit devient un produit, compté une seule fois en stock. La ligne du lot, elle, n’entre pas en stock.', 'le stock des objets')}</p><div class="pg-tw"><table class="pg-t"><thead><tr><th>N° de police</th><th>Objet</th><th class="r">Prix payé</th><th>Produit</th></tr></thead><tbody>${rows}</tbody></table></div>`);
}
