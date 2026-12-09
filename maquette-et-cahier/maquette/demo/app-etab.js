'use strict';
/* ==================================================================
   PANNEAU D'UN ÉTABLISSEMENT (panneau « App » de PILIQI, Filament) : menu,
   tableau de bord, caisse, clients, devis, factures, avoirs, paiements.
   La suite (caisses, clôtures, e-reporting, caisse sécurisée, catalogue,
   achats, paramètres) est dans app-etab2.js.
   ================================================================== */

Object.assign(ICONS, {
  'h-cart': '<path d="M2.25 3h1.386c.51 0 .955.343 1.087.835l.383 1.437M7.5 14.25a3 3 0 0 0-3 3h15.75m-12.75-3h11.218c1.121-2.3 2.1-4.684 2.924-7.138a60.114 60.114 0 0 0-16.536-1.84M7.5 14.25 5.106 5.272M6 20.25a.75.75 0 1 1-1.5 0 .75.75 0 0 1 1.5 0Zm12.75 0a.75.75 0 1 1-1.5 0 .75.75 0 0 1 1.5 0Z"/>',
  'h-refund': '<path d="M8.25 9.75h4.875a2.625 2.625 0 0 1 0 5.25H12M8.25 9.75 10.5 7.5M8.25 9.75 10.5 12m9-7.243V21.75l-3.75-1.5-3.75 1.5-3.75-1.5-3.75 1.5V4.757c0-1.108.806-2.057 1.907-2.185a48.507 48.507 0 0 1 11.186 0c1.1.128 1.907 1.077 1.907 2.185Z"/>',
  'h-desktop': '<path d="M9 17.25v1.007a3 3 0 0 1-.879 2.122L7.5 21h9l-.621-.621A3 3 0 0 1 15 18.257V17.25m6-12V15a2.25 2.25 0 0 1-2.25 2.25H5.25A2.25 2.25 0 0 1 3 15V5.25m18 0A2.25 2.25 0 0 0 18.75 3H5.25A2.25 2.25 0 0 0 3 5.25m18 0V12a2.25 2.25 0 0 1-2.25 2.25H5.25A2.25 2.25 0 0 1 3 12V5.25"/>',
  'h-euro': '<path d="M14.25 7.756a4.5 4.5 0 1 0 0 8.488M7.5 10.5h5.25m-5.25 3h5.25M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"/>',
  'h-phone': '<path d="M2.25 6.75c0 8.284 6.716 15 15 15h2.25a2.25 2.25 0 0 0 2.25-2.25v-1.372c0-.516-.351-.966-.852-1.091l-4.423-1.106c-.44-.11-.902.055-1.173.417l-.97 1.293c-.282.376-.769.542-1.21.38a12.035 12.035 0 0 1-7.143-7.143c-.162-.441.004-.928.38-1.21l1.293-.97c.363-.271.527-.734.417-1.173L6.963 3.102a1.125 1.125 0 0 0-1.091-.852H4.5A2.25 2.25 0 0 0 2.25 4.5v2.25Z"/>',
});

/* ------------------------------------------------------------------ catalogues des établissements (données fictives) */
const CAT_TELEPHONIE = {
  produits: [['COQ-IP15', 'Coque silicone iPhone 15', 1990], ['VTR-IP15', 'Verre trempé iPhone 15', 1490], ['CHG-USBC20', 'Chargeur USB-C 20 W', 2490], ['CAB-USBC1', 'Câble USB-C 1 m', 1290], ['ECO-BT', 'Écouteurs Bluetooth', 3990],
    ['BAT-EXT10', 'Batterie externe 10 000 mAh', 2990], ['SMS-A15', 'Smartphone Galaxy A15 128 Go', 19900], ['SMS-RN13', 'Smartphone Redmi Note 13', 22900], ['SUP-VOIT', 'Support voiture magnétique', 1990], ['SD-128', 'Carte microSD 128 Go', 1990]],
  services: [['Remplacement d’écran', null, false], ['Remplacement de batterie', 6900, false], ['Diagnostic', 2500, false], ['Pose de verre trempé', 500, false], ['Transfert de données', 1990, false], ['Frais de port', 690, true]],
};
const CAT_MULTIMEDIA = {
  produits: [['JEU-PS5-OC', 'Jeu PS5 (occasion)', 2490], ['MAN-PS5', 'Manette sans fil PS5', 6990], ['CSL-SW-OC', 'Console Switch (occasion)', 18900], ['CAS-AUD', 'Casque audio filaire', 2490], ['DVD-OC', 'DVD (occasion)', 290],
    ['TAB-10-OC', 'Tablette 10 pouces (occasion)', 12900], ['CAB-HDMI', 'Câble HDMI 2 m', 990], ['JEU-SW-OC', 'Jeu Switch (occasion)', 2990]],
  services: [['Nettoyage de console', 2990, false], ['Diagnostic', 1500, false], ['Frais de port', 690, true]],
};
const CAT_EPICERIE = {
  /* [référence, nom, prix TTC, alimentaire ?] : le taux suit le territoire de l’établissement */
  produits: [['CON-ABR', 'Confiture d’abricot 370 g', 590, 1], ['THE-VRT', 'Thé vert 100 g', 890, 1], ['CHO-70', 'Tablette de chocolat noir 70 %', 450, 1], ['RHM-AGR', 'Rhum agricole 70 cl', 3490, 0], ['VIN-RG', 'Vin rouge AOP 75 cl', 1590, 0],
    ['HUI-OLV', 'Huile d’olive vierge extra 50 cl', 1290, 1], ['PIM-ESP', 'Piment d’Espelette 40 g', 990, 1], ['COF-DEC', 'Coffret découverte', 4900, 0], ['CAF-GRN', 'Café en grains 250 g', 790, 1], ['SEL-FDS', 'Fleur de sel 125 g', 650, 1]],
  services: [['Livraison à domicile', 900, true], ['Emballage cadeau', 300, false]],
};
const PARTICULIERS = ['Camille Roux', 'Alex Martin', 'Sacha Bernard', 'Noa Petit', 'Lou Garnier', 'Eden Faure', 'Charlie Morel', 'Robin Lambert'];
const VILLES_CL = ['Paris', 'Montreuil', 'Vincennes', 'Lyon', 'Nantes', 'Lille', 'Fort-de-France', 'Saint-Denis'];
const MODES_PAIEMENT = { especes: ['Espèces', 'ESP'], carte_bancaire: ['Carte bancaire', 'CB'], cheque: ['Chèque', 'CHQ'], virement: ['Virement', 'VIR'], prelevement: ['Prélèvement', 'PRLV'] };
const ST_FACT = { brouillon: ['Brouillon', 'gray'], emise: ['Émise', 'info'], envoyee: ['Envoyée', 'info'], partielle: ['Partiellement payée', 'warning'], payee: ['Payée', 'success'], retard: ['En retard', 'danger'] };
const ST_DEVIS = { brouillon: ['Brouillon', 'gray'], envoye: ['Envoyé', 'info'], accepte: ['Accepté', 'success'], refuse: ['Refusé', 'danger'], expire: ['Expiré', 'danger'], converti: ['Transformé en facture', 'primary'] };
const tauxDuTerritoire = (terr, alim) => /Martinique|Guadeloupe|Réunion/.test(terr) ? (alim ? 2.1 : 8.5) : (alim ? 5.5 : 20);
function catalogueDe(d, g) {
  const terr = etabFiche(d, g).terr, C = d === '0702' ? CAT_EPICERIE : d === '0655' ? CAT_MULTIMEDIA : CAT_TELEPHONIE, t0 = tauxDuTerritoire(terr, false);
  return { produits: C.produits.map(([ref, nom, pu, alim]) => ({ ref, nom, pu, t: tauxDuTerritoire(terr, !!alim) })), services: C.services.map(([nom, pu, fa]) => ({ nom, pu, t: t0, fa })) };
}

/* ------------------------------------------------------------------ calculs d'une vente, depuis les prix TTC, ligne par ligne */
function calcLigne(l) {
  const brut = l.q * l.pu, rem = Math.round(brut * (l.rem || 0) / 100), ttc = brut - rem, tva = Math.round(ttc * l.t / (100 + l.t));
  return { ttc, tva, ht: ttc - tva };
}
function calcDoc(L) {
  const parTaux = {};
  let ht = 0, tva = 0, ttc = 0;
  for (const l of L) { const c = calcLigne(l); ht += c.ht; tva += c.tva; ttc += c.ttc; const T = parTaux[l.t] || (parTaux[l.t] = { t: l.t, ht: 0, tva: 0, ttc: 0 }); T.ht += c.ht; T.tva += c.tva; T.ttc += c.ttc; }
  return { ht, tva, ttc, taux: Object.values(parTaux).sort((a, b) => b.t - a.t) };
}
const puHt = l => { const tva = Math.round(l.pu * l.t / (100 + l.t)); return l.pu - tva; };
const lireEuros = s => { const c = centimes(s); return c == null || isNaN(c) ? 0 : c; };
const tauxTxt = t => String(t).replace('.', ',') + ' %';

/* ------------------------------------------------------------------ les données d'un établissement */
const DEBUT_DES_VENTES = '2027-10-01';
const estOuvre = j => new Date(j + 'T12:00:00').getDay() !== 0;
/* les vendeurs et responsables du départ de la maquette qui se sont déjà connectés : les ventes générées sont à leur nom */
const vendeursDeDepart = (d, g) => (MEMBRES0[d] || []).filter(m => m.role === 'membre' && m.mg === g && ['resp', 'vend'].includes(m.rm) && m.st === 'actif' && m.last).map(m => m.n);
/* un document garde ses totaux, pas le détail par taux (recalculé à l'affichage) */
const mkDoc = x => { const c = calcDoc(x.L); return Object.assign(x, { ht: c.ht, tva: c.tva, ttc: c.ttc }); };
function genEtab(d, g) {
  let i = 0; const R = (a, b) => tirage(d + g + ':' + (i++), a, b);
  const cat = catalogueDe(d, g), V = vendeursDeDepart(d, g), vend = V.length ? V : [personne(DOS[d].dir).n], fiche = etabFiche(d, g);
  const M = { v: 2, seq: { TK: R(5000, 9000), FAC: R(380, 420), AV: R(20, 40), DEV: R(60, 90), ACH: R(70, 95), AVF: R(3, 8), REC: R(200, 260), INV: 0 }, docs: [], pays: [], avoirs: [], devis: [], achats: [], avf: [], inv: [], releves: [], clotJour: [], journal: [], pan: {} };
  const num = (pre, w = 6) => pre + '-' + g + '-2027-' + String(++M.seq[pre]).padStart(w, '0');
  M.clients = Object.entries((SEED.TI || {})[d] || {}).filter(([k]) => k[0] === 'C').map(([k, nom], j) => ({ id: 'cl' + j, nom, type: 'pro', siren: String(R(300000000, 999999999)), email: 'compta@' + pnorm(nom).replace(/[^a-z]/g, '').slice(0, 14) + '.example', tel: '01 ' + R(40, 79) + ' ' + R(10, 99) + ' ' + R(10, 99) + ' ' + R(10, 99), ville: fiche.ville || VILLES_CL[j % VILLES_CL.length], adr: R(2, 80) + ' rue du Commerce', cp: fiche.cp || '75011', pays: 'FR', fr: true, delai: [30, 45, 30, 60][j % 4], mode: 'virement', cree: '2027-0' + R(1, 9) + '-1' + R(0, 9), arch: false }))
    .concat(PARTICULIERS.slice(0, 6).map((nom, j) => ({ id: 'cp' + j, nom, type: 'part', email: j % 2 ? '' : pnorm(nom).replace(' ', '.') + '@courriel.example', tel: '06 ' + R(10, 99) + ' ' + R(10, 99) + ' ' + R(10, 99) + ' ' + R(10, 99), ville: fiche.ville || 'Paris', adr: R(2, 80) + ' avenue de la République', cp: fiche.cp || '75011', pays: 'FR', fr: true, delai: null, mode: 'carte_bancaire', cree: '2027-1' + R(0, 1) + '-0' + R(1, 9), arch: false })));
  M.fours = Object.entries((SEED.TI || {})[d] || {}).filter(([k]) => k[0] === 'F').map(([k, nom], j) => ({ id: 'fo' + j, nom, siret: String(R(30000000, 99999999)) + String(R(100000, 999999)), tva: 'FR' + R(10, 99) + String(R(300000000, 999999999)), email: 'factures@' + pnorm(nom).replace(/[^a-z]/g, '').slice(0, 14) + '.example', ville: VILLES_CL[j % 4], pays: /GmbH/.test(nom) ? 'DE' : 'FR', arch: false }));
  if (!M.fours.length) M.fours.push({ id: 'fo0', nom: 'Grossiste Exemple', siret: '41234567800021', tva: 'FR32412345678', email: 'factures@grossiste.example', ville: 'Lyon', pays: 'FR', arch: false });
  M.produits = cat.produits.map((p, j) => ({ id: 'p' + j, ref: p.ref, nom: p.nom, pu: p.pu, t: p.t, suivi: true, stock: R(0, 6) === 0 ? R(0, 2) : R(4, 36), seuil: 3, cmup: Math.round(p.pu / (1 + p.t / 100) * R(48, 62) / 100), four: 'fo' + (j % M.fours.length), cb: '37' + String(R(10000000000, 99999999999)), arch: false }));
  M.services = cat.services.map((s, j) => ({ id: 's' + j, nom: s.nom, pu: s.pu, t: s.t, actif: true, fa: s.fa, lieu: false, cree: '2027-01-1' + j }));
  const ligne = () => {
    if (R(0, 3) === 0 && M.services.length) { const s = M.services[R(0, M.services.length - 1)]; return { k: s.id, ref: 'Service', nom: s.nom, q: 1, pu: s.pu == null ? R(59, 149) * 100 : s.pu, t: s.t, rem: 0 }; }
    const p = M.produits[R(0, M.produits.length - 1)]; return { k: p.id, ref: p.ref, nom: p.nom, q: R(1, 4) === 1 ? 2 : 1, pu: p.pu, t: p.t, rem: R(0, 9) === 0 ? 10 : 0 };
  };
  const lignes = n => { const L = []; for (let j = 0; j < n; j++) { const l = ligne(); const x = L.find(y => y.k === l.k); if (x) x.q += l.q; else L.push(l); } return L; };
  const payer = (doc, at, mode, m, par) => { const p = { id: 'pa' + M.pays.length, at, cl: doc.cl, mode, m, par, al: [{ f: doc.id, m }] }; if (mode === 'cheque') p.ref = 'Chèque n° ' + R(1000000, 9999999); else if (mode === 'virement') p.ref = 'VIR ' + at.replace(/-/g, '') + '-' + R(100, 999); M.pays.push(p); return p; };
  /* tickets et factures, du 1er octobre à aujourd'hui : le chiffre d'affaires de chaque mois suit celui que déclare la société */
  const ouvres = {}; for (let j = DEBUT_DES_VENTES; j < TODAY; j = addDays(j, 1)) if (estOuvre(j)) ouvres[j.slice(0, 7)] = (ouvres[j.slice(0, 7)] || 0) + 1;
  const pros0 = M.clients.filter(c => c.type === 'pro');
  let ym = '', cible = 0, cumul = 0;
  for (let j = DEBUT_DES_VENTES; j <= TODAY; j = addDays(j, 1)) {
    if (!estOuvre(j)) continue;
    if (j === TODAY) {
      /* la démonstration est à 9 h 12 : les premières ventes du jour */
      for (let n = 0, nb = R(1, 2); n < nb; n++) { const par = vend[n % vend.length], doc = mkDoc({ id: 'f' + M.docs.length, num: num('TK', 6), ty: 'ticket', cl: null, L: lignes(1), at: j, h: '09:0' + (2 + n * 4 + R(0, 2)), par, st: 'emise' }); M.docs.push(doc); payer(doc, j, 'carte_bancaire', doc.ttc, par); }
      continue;
    }
    if (j.slice(0, 7) !== ym) { ym = j.slice(0, 7); cible = 0; cumul = 0; }
    cible += caDuMoisEtab(d, ym, g) / ouvres[ym];
    if (R(0, 3) === 0 && pros0.length) {
      const cl = pros0[R(0, pros0.length - 1)], par = vend[R(0, vend.length - 1)], L = lignes(R(2, 4)).map(l => Object.assign(l, { q: l.ref === 'Service' ? l.q : l.q + R(2, 8) }));
      const doc = mkDoc({ id: 'f' + M.docs.length, num: num('FAC'), ty: 'facture', cl: cl.id, L, at: j, h: '11:' + String(R(10, 59)), ech: addDays(j, cl.delai || 30), par, st: 'emise', env: true });
      M.docs.push(doc); cumul += doc.ht;
      const echu = doc.ech < TODAY, x = R(0, 19), payeLe = (n, m, mode) => { const at = addDays(doc.at, n); if (at < TODAY && estOuvre(at)) payer(doc, at, mode, m, par); };
      if (echu ? x < 13 : x < 6) payeLe(R(5, Math.min(cl.delai || 30, 40)), doc.ttc, x % 3 ? 'virement' : 'cheque');
      else if (x < (echu ? 16 : 8)) payeLe(R(3, 12), Math.round(doc.ttc * 0.4), 'virement');
      if (echu && x >= 16) doc.rel = R(0, 2);
    }
    const jour = [];
    while (cumul < cible - 50) {
      const par = vend[R(0, vend.length - 1)], doc = mkDoc({ id: 'f' + M.docs.length, num: num('TK', 6), ty: 'ticket', cl: null, L: lignes(d === '0702' ? R(2, 4) : R(1, 4) === 1 ? 2 : 1), at: j, par, st: 'emise' });
      M.docs.push(doc); jour.push(doc); cumul += doc.ht;
      payer(doc, j, ['carte_bancaire', 'carte_bancaire', 'carte_bancaire', 'carte_bancaire', 'especes', 'especes', 'cheque'][R(0, 6)], doc.ttc, par);
    }
    jour.forEach((doc, n) => { const mn = 540 + Math.floor(n * 615 / Math.max(1, jour.length)) + R(0, 6); doc.h = String(Math.floor(mn / 60)).padStart(2, '0') + ':' + String(mn % 60).padStart(2, '0'); });
  }
  /* deux brouillons de facture */
  for (let n = 0; n < 2; n++) { const pros = M.clients.filter(c => c.type === 'pro'), cl = pros[n % Math.max(1, pros.length)] || M.clients[0], L = lignes(2), c = calcDoc(L); M.docs.push(mkDoc({ id: 'f' + M.docs.length, num: null, ty: 'facture', cl: cl.id, L, at: addDays(TODAY, -n), h: '10:1' + n, ech: null, par: vend[n % vend.length], st: 'brouillon' })); void c; }
  /* avoirs sur tickets (retours) */
  const tickets = M.docs.filter(x => x.ty === 'ticket' && x.L.some(l => l.ref !== 'Service'));
  for (let n = 0; n < 3 && tickets.length; n++) {
    const t = tickets[R(0, tickets.length - 1)], l = t.L.find(y => y.ref !== 'Service'), L = [{ f: t.id, k: l.k, ref: l.ref, nom: l.nom, q: 1, pu: l.pu, t: l.t, rem: l.rem || 0 }], c = calcDoc(L), at = addDays(t.at, R(1, 6)) > TODAY ? TODAY : addDays(t.at, R(1, 6));
    M.avoirs.push({ id: 'av' + n, num: num('AV'), at, par: t.par, cl: null, docs: [t.id], L, motif: ['Article défectueux', 'Erreur de modèle', 'Retour sous 14 jours'][n], ...c, al: [], bon: true });
  }
  /* devis */
  const pros = M.clients.filter(c => c.type === 'pro'), cli = j => (pros[j % Math.max(1, pros.length)] || M.clients[0]).id;
  [['brouillon', -1], ['envoye', -10], ['envoye', -26], ['accepte', -12], ['refuse', -40], ['converti', -50]].forEach(([st, dj], n) => {
    const L = lignes(R(2, 3)), c = calcDoc(L), at = addDays(TODAY, dj);
    M.devis.push({ id: 'dv' + n, num: st === 'brouillon' ? null : num('DEV'), cl: cli(n), L, cree: at, at: st === 'brouillon' ? null : at, val: addDays(at, 30), st, acc: st === 'accepte' || st === 'converti' ? { le: addDays(at, 4), nom: 'Accepté en ligne', ref: 'ACC-' + g + '-2027-' + String(n + 1).padStart(4, '0') } : null, fact: null, par: vend[n % vend.length], ...c });
  });
  /* achats */
  const fo = j => M.fours[j % M.fours.length].id;
  [['validee', 'manuelle', -44, true], ['validee', 'api', -30, true], ['validee', 'manuelle', -18, false], ['validee', 'manuelle', -9, true], ['brouillon', 'manuelle', -2, false]].forEach(([st, src, dj, piece], n) => {
    const P = M.produits.slice(n * 2, n * 2 + 3), L = P.map(p => ({ k: p.id, ref: p.ref, nom: p.nom, q: R(5, 20), puHt: p.cmup, t: p.t, rem: 0 })), ht = L.reduce((s, l) => s + l.q * l.puHt, 0), tva = L.reduce((s, l) => s + Math.round(l.q * l.puHt * l.t / 100), 0);
    M.achats.push({ id: 'ac' + n, num: st === 'validee' ? num('ACH') : null, four: fo(n), numF: (src === 'api' ? 'EI-' : 'F') + R(10000, 99999), date: addDays(TODAY, dj - 2), val: st === 'validee' ? addDays(TODAY, dj) : null, st, src, piece: src === 'api' ? null : piece ? 'facture-' + R(100, 999) + '.pdf' : null, esc: 0, L, ht, tva, ttc: ht + tva, par: vend[0], verif: false });
  });
  const a0 = M.achats[0], l0 = a0.L[0];
  M.avf.push({ id: 'avf0', num: num('AVF'), achat: a0.id, numF: 'AV-' + R(1000, 9999), at: addDays(a0.val, 6), motif: 'Produit livré abîmé', L: [{ k: l0.k, ref: l0.ref, nom: l0.nom, q: 1, puHt: l0.puHt, t: l0.t }], ht: l0.puHt, tva: Math.round(l0.puHt * l0.t / 100), ttc: l0.puHt + Math.round(l0.puHt * l0.t / 100), par: vend[0], src: 'manuelle' });
  const ouv = { PAR: '2027-01-11', MTR: '2027-01-12', VIN: '2027-01-13', LYO: '2027-01-08', FDF: '2027-01-09', LYN: '2027-01-14', NTE: '2027-02-05' }[g] || '2027-01-15';
  const Li = M.produits.map(p => ({ k: p.id, ref: p.ref, nom: p.nom, q: R(4, 30), cu: p.cmup }));
  M.inv.push({ id: 'in0', num: 'INV-' + g + '-2027-0001', st: 'valide', L: Li, val: Li.reduce((s, l) => s + l.q * l.cu, 0), par: vend[0], le: ouv, vpar: personne(DOS[d].dir).n, notes: 'Stock compté à l’ouverture de l’établissement.' });
  M.postes = [{ id: 'po0', nom: 'Caisse 1', moi: true, par: vend[0], le: ouv, retire: null }, { id: 'po1', nom: 'Comptoir arrière', moi: false, par: vend[0], le: addDays(ouv, 20), retire: null }, { id: 'po2', nom: 'Ancienne tablette', moi: false, par: personne(DOS[d].dir).n, le: ouv, retire: '2027-06-30' }];
  M.params = { email: (fiche.email || g.toLowerCase() + '@etablissement.example'), tel: '01 ' + R(40, 79) + ' ' + R(10, 99) + ' ' + R(10, 99) + ' ' + R(10, 99), refs: ['CLI-' + R(1000, 9999)], delai: 30, dep: false, prixDevis: '', bareme: { actif: d !== '0702', paliers: [[10, 8], [50, 15], [200, 40]], au: 60, arrondi: true, formule: 'neuf' }, rel: { actif: true, part: false, jours: [7, 15, 30] } };
  /* un client professionnel de l'Union, ajouté après les ventes pour ne rien changer à leur tirage : son n° se vérifie sur VIES */
  if (d === '0641') M.clients.push({ id: 'clue', nom: 'Atelier Mobile Bruxelles SRL', type: 'pro', pays: 'BE', fr: false, siren: null, siret: null, numtva: 'BE0412345678', autreid: '', email: 'achats@ateliermobile.example', tel: '+32 2 555 01 23', adr: 'Rue Haute 120', comp: '', cp: '1000', ville: 'Bruxelles', delai: 30, mode: 'virement', notes: 'Rachète nos pièces détachées pour ses réparations.', cree: '2027-09-14', arch: false, vies: [{ at: '2027-09-14T10:41', num: 'BE0412345678', valide: true, ref: 'WAPIAAAAW0SEMIS' }] });
  return M;
}
/* les données d'un établissement se tirent à la demande, toujours les mêmes ; seules celles d'un établissement où l'on a fait un geste sont gardées dans l'état de la maquette */
const MD_CACHE = new WeakMap();
function etabData(d, g) {
  const k = d + ':' + g;
  if (S.md && S.md[k] && S.md[k].v === 2) return S.md[k];
  let c = MD_CACHE.get(S); if (!c) MD_CACHE.set(S, c = {});
  if (!c[k]) c[k] = genEtab(d, g);
  return c[k];
}
const ctxEtab = () => { const r = route(), d = qui().d, M = etabData(d, r.g); S.md = S.md || {}; S.md[d + ':' + r.g] = M; return { d, g: r.g, r, M }; };
/* index des paiements, crédits et documents d'un établissement, refait quand ils changent */
const IDX = new WeakMap();
function indexDe(M) {
  const cle = M.pays.length + ':' + M.docs.length + ':' + M.avoirs.reduce((s, a) => s + a.al.length + 1, 0);
  let I = IDX.get(M);
  if (I && I.cle === cle) return I;
  I = { cle, paye: new Map(), cred: new Map(), doc: new Map(M.docs.map(x => [x.id, x])) };
  M.pays.forEach(p => p.al.forEach(a => I.paye.set(a.f, (I.paye.get(a.f) || 0) + a.m)));
  M.avoirs.forEach(av => av.al.forEach(a => I.cred.set(a.f, (I.cred.get(a.f) || 0) + a.m)));
  IDX.set(M, I); return I;
}
const RM = (t, o = {}) => JSON.stringify(Object.assign({ v: 'm', g: route().g, t }, o));
const lienM = (lab, t, o = {}) => `<button type="button" class="fi-lk" data-a="go" data-r="${esc(RM(t, o))}">${lab}</button>`;
const nomClient = (M, id) => id == null ? 'Client comptoir' : ((M.clients.find(c => c.id === id) || {}).nom || '—');
const nomFour = (M, id) => (M.fours.find(f => f.id === id) || {}).nom || '—';
const numDoc = (M, id) => { const x = indexDe(M).doc.get(id); return x ? x.num || 'Brouillon' : '—'; };
const heureDe = x => x.h || '09:00';

/* ------------------------------------------------------------------ ce que la personne peut faire dans cet établissement */
function droitsEtab(d, g) {
  const sc = perimetre(), me = moi(d), role = sc.role, prop = role === 'prop', admin = role === 'admin' || role === 'adminp';
  const resp = role === 'resp' || !!(me && me.role === 'membre' && me.mg === g && me.rm === 'resp'), vend = role === 'vend';
  const socAuts = (me && me.soc) || [];
  return { prop, admin, resp, vend, nom: qui().n,
    vente: resp || vend, toutes: !vend, remise: prop || admin || resp, contre: !vend, achats: !vend, valideAchats: !vend, params: prop || resp || admin,
    equipe: prop || resp, equipeVoit: !vend, nommer: prop || (admin && socAuts.includes('RESPONSABLES_NOMMER')), redonne: prop || resp || (admin && socAuts.includes('ACCES_REDONNER')),
    graph: prop || role === 'admin', dl: prop || admin || resp, charges: resp, cloture: prop || resp || admin, preuves: !admin || true, archive: !vend, ecritClients: true };
}
const voitLeDoc = (D, x) => D.toutes || x.par === D.nom;

/* ------------------------------------------------------------------ état d'une facture : payé, crédité, restant, retard */
function payeDe(M, id) { return indexDe(M).paye.get(id) || 0; }
function crediteDe(M, id) { return indexDe(M).cred.get(id) || 0; }
function etatFact(M, x) {
  if (x.st === 'brouillon') return { st: 'brouillon', paye: 0, cred: 0, reste: x.ttc };
  const paye = payeDe(M, x.id), cred = crediteDe(M, x.id), reste = x.ttc - paye - cred;
  const st = reste <= 0 ? 'payee' : x.ech && x.ech < TODAY ? 'retard' : paye > 0 ? 'partielle' : x.env ? 'envoyee' : 'emise';
  return { st, paye, cred, reste: Math.max(0, reste) };
}
const badgeFact = (M, x) => fiBadge(...ST_FACT[etatFact(M, x).st]);
function etatDevis(x) { return x.st === 'envoye' && x.val && x.val < TODAY ? 'expire' : x.st; }

/* ------------------------------------------------------------------ « À faire » et « À surveiller » de l’établissement (AFaireApercu) */
function chosesDuEtablissement(d, g, D) {
  const M = etabData(d, g), out = [], mine = x => voitLeDoc(D, x);
  const add = (u, groupe, n, s, p, bouton, r, gris) => { if (n > 0) out.push({ u, groupe, phrase: n + ' ' + (n > 1 ? p : s), bouton, r, gris }); };
  const br = M.docs.filter(x => x.st === 'brouillon' && mine(x));
  add('orange', 'Factures', br.length, 'brouillon de facture à émettre ou à supprimer', 'brouillons de facture à émettre ou à supprimer', D.vente ? 'Voir' : 'Voir', ['factures', { f: 'brouillon' }]);
  const ret = M.docs.filter(x => mine(x) && etatFact(M, x).st === 'retard');
  add('rouge', 'Factures', ret.length, 'facture en retard de paiement', 'factures en retard de paiement', 'Voir', ['factures', { f: 'retard' }]);
  const dvx = M.devis.filter(x => x.st === 'envoye' && x.val >= TODAY && x.val <= addDays(TODAY, 7)).length;
  add('orange', 'Devis', dvx, 'devis envoyé qui expire dans les 7 jours', 'devis envoyés qui expirent dans les 7 jours', 'Voir', ['devis', { f: 'expirent' }]);
  const dva = M.devis.filter(x => x.st === 'accepte').length;
  add('orange', 'Devis', dva, 'devis accepté à transformer en facture', 'devis acceptés à transformer en facture', 'Voir', ['devis', { f: 'transformer' }]);
  if (D.achats) {
    add('orange', 'Achats', M.achats.filter(x => x.st === 'brouillon').length, 'facture d’achat à valider', 'factures d’achat à valider', 'Voir', ['achats', { f: 'brouillon' }]);
    add('orange', 'Achats', M.achats.filter(x => x.st === 'validee' && x.src === 'manuelle' && !x.piece).length, 'pièce du fournisseur manquante', 'pièces du fournisseur manquantes', 'Voir', ['achats', { f: 'piece' }]);
    add('gris', 'Stock', M.produits.filter(p => p.suivi && !p.occ && p.stock <= p.seuil).length, 'produit en stock bas', 'produits en stock bas', 'Voir', ['produits', { f: 'bas' }], true);
  }
  const av = avoirsNonUtilises(M);
  if (av.length && D.toutes) out.push({ u: 'gris', groupe: 'Avoirs', phrase: plur(av.length, 'avoir non utilisé', 'avoirs non utilisés') + ' : ' + enEuros(av.reduce((s, a) => s + resteAvoir(a), 0)) + ' de crédit à rendre ou à déduire', bouton: 'Voir', r: ['avoirs'], gris: true });
  const ouvertes = caissesOuvertes(d, g).filter(n => D.toutes || n === D.nom);
  if (ouvertes.length) add('gris', 'Caisse', ouvertes.length, 'caisse encore ouverte, fermée d’elle-même à la clôture de la journée', 'caisses encore ouvertes, fermées d’elles-mêmes à la clôture de la journée', 'Voir', ['releves'], true);
  const rang = { rouge: 0, orange: 1, gris: 2 };
  return out.sort((a, b) => rang[a.u] - rang[b.u]);
}
/* le tableau de bord de la société compte, établissement par établissement, ce qui reste à faire (sans nom ni numéro) */
function aFaireDuEtablissement(d, g) {
  const M = etabData(d, g), out = [], n = (k, s, p) => { if (k > 0) out.push(k + ' ' + (k > 1 ? p : s)); };
  n(M.docs.filter(x => x.st === 'brouillon').length, 'brouillon de facture', 'brouillons de facture');
  n(M.devis.filter(x => x.st === 'envoye' && x.val >= TODAY && x.val <= addDays(TODAY, 7)).length, 'devis qui expire', 'devis qui expirent');
  n(M.achats.filter(x => x.st === 'brouillon').length, 'achat à valider', 'achats à valider');
  n(M.achats.filter(x => x.st === 'validee' && x.src === 'manuelle' && !x.piece).length, 'pièce du fournisseur manquante', 'pièces du fournisseur manquantes');
  n(M.produits.filter(p => p.suivi && !p.occ && p.stock <= p.seuil).length, 'produit en stock bas', 'produits en stock bas');
  const av = avoirsNonUtilises(M); if (av.length) out.push(plur(av.length, 'avoir non utilisé', 'avoirs non utilisés') + ' (' + enEuros(av.reduce((s, a) => s + resteAvoir(a), 0)) + ')');
  return out;
}

/* ------------------------------------------------------------------ menu du panneau d'un établissement */
/**
 * L'établissement de la route, lu à la base dans la portée de la session (Lire.ici), qui a ses écrans d'aujourd'hui ;
 * sinon null. Un établissement d'une autre société, ou de la société hors de la portée du compte, n'est pas lu : son
 * panneau ne montre ni son nom, ni son code, ni son territoire, ni son menu (CLAUDE.md, « Produit » ; ecrans.md).
 */
function etablissementLuIci(d, g) {
  const ici = typeof g === 'string' ? Lire.ici('etablissements').find(e => e.code === g) : undefined;
  return ici !== undefined && (ETABS[d] || []).some(m => m[0] === g) ? ici : null;
}
/**
 * La barre d'un panneau d'établissement hors de la portée : celle de l'espace du compte, sans rien de l'établissement
 * demandé. Dans le panneau d'un établissement (dansLePanneauDUnEtablissement), avant tout test du rôle : le menu de
 * l'établissement de la session, jamais celui de la société, sur la route d'un autre établissement comme sur celle d'un
 * établissement absent ; aucun menu quand celui de la session n'est pas lu ici (le menu de son établissement
 * rappellerait alors cette fonction).
 */
function barreHorsDeLaPortee(r) {
  const p = qui();
  if (dansLePanneauDUnEtablissement()) return etablissementLuIci(p.d, p.etabCode) === null ? '' : menuDuPanneauDeLaSession();
  if (['prop', 'admin', 'adminp'].includes(p.role)) return sideSoc(r);
  const sien = Lire.ici('etablissements').find(e => (ETABS[p.d] || []).some(m => m[0] === e.code));
  return sien === undefined ? '' : sideEtab({ v: 'm', g: sien.code });
}
/**
 * L'activité qu'exige chaque écran du panneau d'un établissement qui dépend d'une activité (ecrans.md : « Le menu et la
 * palette d'un établissement ne montrent les écrans d'une activité… que s'il l'a cochée » ; societe-et-etablissements.md,
 * « Les six cases ») : les écrans de « Revente d'articles » (fournisseurs, factures d'achat, avoirs fournisseur, inventaire
 * d'ouverture). Le livre de police (« Objets d'occasion », app-livre.js) garde sa garde jusqu'à son module (12).
 */
const ACTIVITE_DE_L_ECRAN = Object.freeze({ fournisseurs: 'revente_articles', achats: 'revente_articles', avf: 'revente_articles', inventaire: 'revente_articles' });
/**
 * Vrai quand l'écran de cette route (r.t) est celui d'une activité que l'établissement lu ici n'a pas cochée : le menu,
 * donc la palette, ne le montre pas, et sa route affiche « Page introuvable. », sans la page (ecrans.md, correction 7).
 * La même fonction sert au menu (sideEtab) et à la route (viewEtab), pour qu'ils ne divergent jamais.
 */
function ecranDUneActiviteNonCochee(ici, ecran) {
  return Object.prototype.hasOwnProperty.call(ACTIVITE_DE_L_ECRAN, ecran) && ici[ACTIVITE_DE_L_ECRAN[ecran]] !== true;
}
function sideEtab(r) {
  const p = qui(), d = p.d, g = r.g, ici = etablissementLuIci(d, g);
  if (ici === null) return barreHorsDeLaPortee(r);
  const D = droitsEtab(d, g), nav = (lab, icon, t) => fiNav(lab, icon, { v: 'm', g, t }, r);
  const ten = `<button class="fi-ten" data-a="${!dansLePanneauDUnEtablissement() && etabsVus(d).length > 1 ? 'umenu' : 'go'}" data-r="${esc(JSON.stringify({ v: 'm', g: ici.code, t: 'dash' }))}"><span class="tav">${esc(ici.code.slice(0, 2))}</span><span style="min-width:0"><b>${esc(ici.nom)}</b><small>${esc(rsoc(d))} · ${esc(ici.code)}</small></span></button>`;
  let h = ten + nav('Tableau de bord', 'home', 'dash');
  if (D.charges) h += nav('Charges de l’établissement', 'receipt', 'charges');
  h += nav('La société', 'office', 'societe');
  h += `<div class="ng">Ventes</div>`;
  if (D.vente) h += nav('Caisse', 'cart', 'caisse');
  h += nav('Clients', 'users', 'clients') + nav('Devis', 'doc', 'devis') + nav('Factures', 'euro', 'factures') + nav('Avoirs', 'refund', 'avoirs') + nav('Paiements', 'banknotes', 'paiements');
  h += nav(D.toutes ? 'Les caisses' : 'Ma caisse', 'banknotes', 'releves');
  if (D.toutes) h += nav('Clôtures de caisse', 'calc', 'clotures') + nav('E-reporting', 'send', 'ereporting');
  if (D.toutes) h += nav('Caisse sécurisée', 'shield', 'registre');
  if (D.dl) h += nav('Télécharger les documents', 'download', 'dl');
  h += `<div class="ng">Catalogue</div>` + nav('Produits', 'cube', 'produits') + nav('Services', 'wrench', 'services');
  /* Les écrans de « Revente d'articles » (fournisseurs, achats, avoirs fournisseur, inventaire d'ouverture) ne sont au menu, et
     donc à la palette (ecransDuPanneauDeLaSession), que d'un établissement qui l'a cochée (ecranDUneActiviteNonCochee ;
     ecrans.md ; societe-et-etablissements.md, « Les six cases »). */
  const achats = [['Fournisseurs', 'truck', 'fournisseurs'], ['Factures d’achat', 'doc', 'achats'], ['Avoirs fournisseur', 'refund', 'avf'], ['Inventaire d’ouverture', 'clipboard', 'inventaire']].filter(([, , ecran]) => !ecranDUneActiviteNonCochee(ici, ecran));
  if (D.achats && achats.length > 0) h += `<div class="ng">Achats</div>` + achats.map(([lab, icon, ecran]) => nav(lab, icon, ecran)).join('');
  if (D.params || D.equipeVoit) {
    h += `<div class="ng">Paramètres</div>`;
    if (D.params) h += nav('Coordonnées', 'phone', 'coord');
    if (D.equipeVoit) h += nav('Équipe de l’établissement', 'users', 'equipe');
    if (D.equipe) h += nav('Postes reconnus', 'desktop', 'postes');
    if (D.params) h += nav('Factures et devis', 'doc', 'pfact') + nav('Prix de vente', 'calc', 'pprix') + nav('Relances', 'bell', 'prel');
  }
  return h;
}

/* ------------------------------------------------------------------ routeur du panneau d'un établissement */
function viewEtab(r) {
  const d = qui().d, g = r.g, ici = etablissementLuIci(d, g);
  if (ici === null) return pageIntrouvable();
  /* La route d'un écran d'une activité que l'établissement n'a pas cochée : « Page introuvable. », sans la page, avant
     tout contrôle d'autorisation, comme la route d'un autre établissement (ecrans.md, correction 7). */
  if (ecranDUneActiviteNonCochee(ici, r.t)) return pageIntrouvable();
  const D = droitsEtab(d, g), M = etabData(d, g), f = etabFiche(d, g);
  const ro = f.ferme || f.cede ? `<div class="fi-banner warning">${hi('lock', 20)}<div><b>Cet établissement est ${f.cede ? 'cédé' : 'fermé'} : il est en lecture seule.</b> La consultation et les téléchargements restent possibles ; plus aucune vente ni aucun e-mail aux clients.</div></div>` : '';
  const P = {
    dash: () => pgEtabDash(d, g, D, M), caisse: () => D.vente ? pgCaisse(d, g, D, M) : fi403(), clients: () => r.x ? pgClient(d, g, D, M, r) : pgClients(d, g, D, M, r),
    devis: () => r.x ? pgDevisFiche(d, g, D, M, r) : pgDevisListe(d, g, D, M, r), factures: () => r.x ? pgFacture(d, g, D, M, r) : pgFactures(d, g, D, M, r), ventes: () => pgFactures(d, g, D, M, Object.assign({ f: 'encaisser' }, r)),
    avoirs: () => r.x ? pgAvoir(d, g, D, M, r) : pgAvoirs(d, g, D, M, r), paiements: () => r.x ? pgPaiement(d, g, D, M, r) : pgPaiements(d, g, D, M, r),
    releves: () => pgReleves(d, g, D, M, r), clotures: () => D.toutes ? (r.x ? pgCloture(d, g, D, M, r) : pgClotures(d, g, D, M, r)) : fi403(), ereporting: () => D.toutes ? (r.x ? pgEreport(d, g, D, M, r) : pgEreports(d, g, D, M, r)) : fi403(),
    registre: () => D.toutes ? (r.x ? pgEnreg(d, g, D, M, r) : pgRegistre(d, g, D, M, r)) : fi403(), dl: () => D.dl ? pgTelecharger(d, r, 'etab') : fi403(),
    produits: () => r.x ? pgProduit(d, g, D, M, r) : pgProduits(d, g, D, M, r), services: () => r.x ? pgService(d, g, D, M, r) : pgServices(d, g, D, M, r),
    fournisseurs: () => D.achats ? (r.x ? pgFournisseur(d, g, D, M, r) : pgFournisseurs(d, g, D, M, r)) : fi403(), achats: () => D.achats ? (r.x ? pgAchat(d, g, D, M, r) : pgAchats(d, g, D, M, r)) : fi403(),
    avf: () => D.achats ? (r.x ? pgAvf(d, g, D, M, r) : pgAvfs(d, g, D, M, r)) : fi403(), inventaire: () => D.achats ? (r.x ? pgInventaire(d, g, D, M, r) : pgInventaires(d, g, D, M, r)) : fi403(),
    coord: () => D.params ? pgCoord(d, g, D, M) : fi403(), equipe: () => D.equipeVoit ? pgEquipe(r) : fi403(), postes: () => D.equipe ? pgPostes(d, g, D, M) : fi403(),
    pfact: () => D.params ? pgParamFact(d, g, D, M) : fi403(), pprix: () => D.params ? pgParamPrix(d, g, D, M) : fi403(), prel: () => D.params ? pgParamRel(d, g, D, M) : fi403(),
    societe: () => pgLaSociete(d), charges: () => D.charges ? pgCharges(d, r, 'etab') : fi403(),
  };
  return ro + (P[r.t] || P.dash)();
}

/* ------------------------------------------------------------------ tableau de bord de l’établissement : bienvenue, À faire, chiffre d'affaires, graphiques */
function libelleDuRoleDansLeEtablissement(d, g, D) {
  const nom = etabLab(d, g);
  if (D.prop) return 'Propriétaire de ' + rsoc(d);
  if (D.admin) return 'Administrateur de ' + rsoc(d);
  if (D.resp) return 'Responsable de l’établissement ' + nom;
  return 'Vendeur de l’établissement ' + nom;
}
/* pgEtabDash et graphiquesDuEtablissement : voir app-dash.js (la refonte reprend tout ce que montrait cet écran) */
A.grmvoir = affichage(ds => { S.grm[ds.k] = !S.grm[ds.k]; render(); });

/* ------------------------------------------------------------------ la caisse (page Caisse)
   Comme Caisse::form() de PILIQI : la section « Client » (le client comptoir par défaut, la loupe des clients
   avec le comptoir, la création rapide), la section « Produits et services » (« Services » sans articles), qui
   reprend les lignes de vente des devis et des factures (AjouteDesLignesDeVente : la douchette, les lignes,
   « Ajouter un produit » et « Ajouter un service », les totaux par taux), puis la section « Règlement ».
   Le panier se garde par compte : la caisse reprend une vente commencée quand elle se rouvre. */
function panier(M) { const k = S.per; M.pan[k] = M.pan[k] || { cl: null, L: [], parts: [{ mode: 'carte_bancaire', m: '' }] }; return M.pan[k]; }
const nbArticles = L => L.reduce((s, l) => s + (l.q || 0), 0);
/* le mode de paiement préféré du client choisi est présélectionné, tant que rien n'est saisi au règlement ; le prélèvement n'est pas proposé à la caisse */
function preselectionnerLeModePrefere(P, M) {
  const c = P.cl && M.clients.find(x => x.id === P.cl);
  if (c && c.mode && P.parts.length === 1 && !P.parts[0].m) P.parts[0].mode = c.mode === 'prelevement' ? 'carte_bancaire' : c.mode;
}
function pgCaisse(d, g, D, M) {
  const P = etatVente(M, 'caisse'), c = totauxVente(P), cl = P.cl ? M.clients.find(x => x.id === P.cl) : null, cle = 'caisse';
  const clot = M.clotJour.includes(TODAY), derniere = M.derniere && M.derniere[S.per], articles = aDesArticlesEtab(M);
  let h = clot ? fiSec(`${hi('lock', 24)} La journée du ${fd(TODAY)} est clôturée : la caisse rouvre demain.`, '') : '';
  if (derniere) h += `<p class="pg-gris">Dernière vente enregistrée : ${lienM(esc(derniere.num), 'factures', { x: derniere.id })}</p>`;
  /* Client */
  const credit = cl ? soldeCrediteur(M, cl.id) : 0;
  const aide = credit > 0 ? 'Solde créditeur de ce client : ' + enEuros(credit) + ', imputé d’office au règlement.' : 'Par défaut : le client comptoir générique, pour une vente anonyme.';
  h += fiSec('Client', `<div class="fi-fld ca-client" data-champ="client"><span class="lb" id="lb-client-caisse">Client<sup aria-hidden="true">*</sup></span>
    <div class="fi-in pv-sel"><button type="button" class="pv-choix" data-a="pvclpick" data-cle="${cle}" aria-haspopup="listbox" aria-labelledby="lb-client-caisse"><span>${esc(cl ? cl.nom : 'Client comptoir')}</span>${hi('chevd', 20)}</button>
      ${peutCreerUnClient(D) ? `<button type="button" class="pv-sfx" data-a="clnew" data-from="caisse" title="Nouveau client" aria-label="Nouveau client">${hi('plus', 20)}</button>` : ''}
      <button type="button" class="pv-sfx" data-a="pvclcherche" data-cle="${cle}" title="Chercher un client" aria-label="Chercher un client">${hi('search', 20)}</button></div>
    <span class="hp">${esc(aide)}</span></div>`);
  /* Produits et services : la douchette, les lignes, les deux boutons d'ajout, les totaux par taux */
  let lignes = '';
  if (articles) lignes += `<label class="fi-fld">${fLab('Scanner ou taper une référence')}<span class="fi-in"><span class="pv-pfx">${hi('qr', 20)}</span><input name="douchette" type="text" placeholder="Code-barres ou référence exacte, puis Entrée" autocomplete="off" data-scan="${cle}"></span></label>`;
  lignes += P.L.length ? `<ul class="pv-rep" data-repeteur="${cle}">${P.L.map((l, j) => itemDeLigne('caisse', d, D, M, P, l, j, cle)).join('')}</ul>`
    : `<p class="ca-vide">${hi('cart', 20)}<span>Aucun article. ${articles ? 'Scannez un code-barres, ou cliquez sur « Ajouter un produit » ou « Ajouter un service ».' : 'Cliquez sur « Ajouter un service ».'}</span></p>`;
  if (P.err && P.err.lignes) lignes += `<span class="er" role="alert">${esc(P.err.lignes)}</span>`;
  lignes += `<div class="pv-acts">${articles ? fiBtn('Ajouter un produit', 'pvprod', { cle }, { c: 'gray', sz: 'sm' }) : ''}${M.services.some(s => s.actif && (s.pu != null || D.remise)) || peutCreerUnService(D) ? fiBtn('Ajouter un service', 'pvserv', { cle }, { c: 'gray', sz: 'sm' }) : ''}</div>`;
  if (P.L.length) lignes += fx.ph('Totaux', totauxEnTexte(P), { full: 1 });
  h += fiSec(articles ? 'Produits et services' : 'Services', `<div class="pg-stack">${lignes}</div>`);
  /* Règlement */
  const parts = P.parts, totalParts = parts.reduce((s, x) => s + (lireEuros(x.m) || 0), 0), creditImpute = cl ? Math.min(credit, c.ttc) : 0, du = c.ttc - creditImpute;
  const esp = parts.filter(x => x.mode === 'especes').reduce((s, x) => s + (lireEuros(x.m) || 0), 0), autres = totalParts - esp, rendu = Math.max(0, totalParts - du);
  h += fiSec('Règlement', `<p class="pg-total">Total à payer <b>${enEuros(du)}</b>${creditImpute ? ` <span class="pg-gris">(dont ${enEuros(creditImpute)} réglés par l’avoir du client)</span>` : ''}</p>
    ${parts.map((x, j) => `<div class="pg-part"><label class="fi-fld"><span class="lb">Mode</span><span class="fi-in"><select data-c="capm" data-j="${j}">${Object.entries(MODES_PAIEMENT).filter(([k]) => k !== 'prelevement').map(([k, [l]]) => `<option value="${k}"${x.mode === k ? ' selected' : ''}>${l}</option>`).join('')}<option value="bon"${x.mode === 'bon' ? ' selected' : ''}>Avoir (bon d’avoir)</option></select></span></label>${x.mode === 'bon' ? `<label class="fi-fld"><span class="lb">N° du bon d’avoir</span><span class="fi-in"><input value="${esc(x.bon || '')}" data-c="capb" data-j="${j}" placeholder="AV-…"></span></label>` : ''}<label class="fi-fld"><span class="lb">${x.mode === 'especes' ? 'Montant reçu' : 'Montant'}</span><span class="fi-in"><input inputmode="decimal" value="${esc(x.m)}" placeholder="${esc(n2(Math.max(0, du - totalParts + (lireEuros(x.m) || 0))))}" data-c="capv" data-j="${j}"><span class="sfx">€</span></span></label>${parts.length > 1 ? `<button class="ib" data-a="capx" data-j="${j}" aria-label="Retirer cette part">${hi('x', 18)}</button>` : ''}</div>`).join('')}
    <div class="pg-btns">${fiBtn('Ajouter un mode de paiement', 'capadd', {}, { c: 'gray', sz: 'sm', icon: 'plus' })}</div>
    ${esp ? `<p class="pg-mt">Monnaie à rendre : <b>${enEuros(Math.min(rendu, esp))}</b></p>` : ''}${autres > du ? '<p class="pg-err">Seule la part en espèces rend la monnaie : les autres parts ne dépassent pas ce qui reste à payer.</p>' : ''}`);
  h += `<div class="pg-btns">${fiBtn('Encaisser', 'caenc', {}, { sz: 'lg', dis: clot || !P.L.length })}</div>`;
  /* « Abandonner la vente » n'apparaît qu'avec des lignes, comme dans PILIQI */
  return fiPage('Caisse', h, { acts: fiBtn('Retour d’un ticket', 'go', { r: RM('avoirs', { x: 'new' }) }, { c: 'gray', icon: 'refund' }) + (P.L.length ? fiBtn('Abandonner la vente', 'caab', {}, { c: 'danger', icon: 'x' }) : '') });
}
const resteAvoir = a => a.ttc - a.al.reduce((s, x) => s + x.m, 0);
const avoirsNonUtilises = M => M.avoirs.filter(a => resteAvoir(a) > 0);
function soldeCrediteur(M, cl) { return M.avoirs.filter(a => a.cl === cl).reduce((s, a) => s + a.ttc - a.al.reduce((t, x) => t + x.m, 0), 0); }
CH.capm = ecrit('transition.md', el => { const { M } = ctxEtab(); panier(M).parts[+el.dataset.j].mode = el.value; render(); });
CH.capv = ecrit('transition.md', el => { const { M } = ctxEtab(); panier(M).parts[+el.dataset.j].m = el.value; render(); });
CH.capb = ecrit('transition.md', el => { const { M } = ctxEtab(); panier(M).parts[+el.dataset.j].bon = el.value.trim().toUpperCase(); render(); });
A.capadd = ecrit('transition.md', () => { const { M } = ctxEtab(); panier(M).parts.push({ mode: 'especes', m: '' }); render(); });
A.capx = ecrit('transition.md', ds => { const { M } = ctxEtab(); panier(M).parts.splice(+ds.j, 1); render(); });
A.caab = affichage(() => fiConfirm({ f: 'caab', h: 'Abandonner la vente ?', icon: 'h-x', ic: 'danger', sc: 'danger', submit: 'Oui, abandonner la vente', body: '<p class="fi-desc">Les lignes saisies sont effacées. Pour la sécurité de la caisse, l’abandon est inscrit au journal des événements avec votre nom, le nombre d’articles et le montant.</p>' }));
F.caab = ecrit('transition.md', () => { const { M } = ctxEtab(), P = etatVente(M, 'caisse'), c = totauxVente(P), n = nbArticles(P.L); journalEtab(M, 'Abandon de vente', qui().n, null, n + (n > 1 ? ' articles, ' : ' article, ') + enEuros(c.ttc)); M.pan[S.per] = null; closeModal(); render(); fiNotify('Vente abandonnée'); });
A.caenc = ecrit('transition.md', () => {
  const { d, g, M } = ctxEtab(), D = droitsEtab(d, g), P = etatVente(M, 'caisse');
  if (!P.L.length) { P.err = { lignes: 'Ajoutez au moins un produit ou un service.' }; render(); return fiRefuse('Ajoutez au moins un produit ou un service.'); }
  P.err = {}; P.L.forEach((l, j) => { if (l.pu == null) P.err['pu' + j] = 'Le champ PU TTC est obligatoire.'; });
  if (Object.keys(P.err).length) { render(); return fiRefuse('Saisissez le prix de chaque service dont le prix n’est pas fixé.'); }
  const c = calcDoc(P.L);
  const unique = objetTropVendu(M, P.L); if (unique) return fiRefuse('L’objet n° ' + unique.ref + ' est unique : une seule fois sur la vente, et seulement s’il n’est pas déjà vendu.');
  const manque = P.L.filter(l => { const p = M.produits.find(y => y.id === l.k); return p && p.suivi && p.stock < l.q; });
  if (manque.length && !P.sansStock) {
    if (!vendSansStock(D)) return fiRefuse('Stock insuffisant pour ' + manque.map(l => l.nom).join(', ') + ' : vous n’êtes pas autorisé à vendre sans stock.');
    return fiConfirm({ f: 'casans', h: 'Vendre sans stock ?', icon: 'h-warn', ic: 'warning', sc: 'warning', submit: 'Confirmer la vente', body: `<p class="fi-desc">${esc(manque.map(l => { const p = M.produits.find(y => y.id === l.k); return l.nom + ' : ' + p.stock + ' en stock pour ' + l.q + ' vendu(s)'; }).join(' ; '))}. Le stock passera en négatif, une alerte de stock partira, et la vente sera journalisée.</p>` });
  }
  const cl = P.cl, credit = cl ? Math.min(soldeCrediteur(M, cl), c.ttc) : 0, du = c.ttc - credit;
  const parts = P.parts.map(x => ({ mode: x.mode, m: lireEuros(x.m) || 0, bon: x.bon })).filter(x => x.m > 0);
  if (P.parts.length === 1 && !parts.length) parts.push({ mode: P.parts[0].mode, m: du, bon: P.parts[0].bon });
  const esp = parts.filter(x => x.mode === 'especes').reduce((s, x) => s + x.m, 0), tot = parts.reduce((s, x) => s + x.m, 0), autres = tot - esp;
  if (autres > du) return fiRefuse('Seule la part en espèces rend la monnaie.');
  if (tot < du) return fiRefuse('Les parts et le crédit d’avoir doivent égaler exactement le total à payer : il manque ' + enEuros(du - tot) + '.');
  for (const x of parts.filter(y => y.mode === 'bon')) { const a = M.avoirs.find(y => y.num === x.bon && y.bon); if (!a) return fiRefuse('Ce bon d’avoir est inconnu dans cet établissement.'); if (a.ttc - a.al.reduce((s, y) => s + y.m, 0) < x.m) return fiRefuse('Ce bon d’avoir n’a plus assez de crédit.'); }
  const doc = mkDoc({ id: 'f' + uid('x'), num: 'TK-' + g + '-2027-' + String(++M.seq.TK).padStart(6, '0'), ty: 'ticket', cl, L: P.L.map(l => ({ k: l.k, ref: l.ref, nom: l.nom, q: l.q, pu: l.pu, t: l.t, rem: l.rem || 0 })), at: TODAY, h: stamp().slice(11, 16), par: qui().n, st: 'emise' });
  M.docs.push(doc);
  let reste = du;
  for (const x of parts) {
    const m = x.mode === 'especes' ? Math.min(x.m, reste) : x.m; reste -= m;
    if (x.mode === 'bon') { const a = M.avoirs.find(y => y.num === x.bon); a.al.push({ f: doc.id, m }); continue; }
    M.pays.push({ id: 'pa' + M.pays.length + '_' + uid('x'), at: TODAY, cl, mode: x.mode, m, ref: '', par: qui().n, al: [{ f: doc.id, m }], cp: null });
  }
  if (credit) { let r = credit; for (const a of M.avoirs.filter(y => y.cl === cl)) { const dispo = a.ttc - a.al.reduce((s, y) => s + y.m, 0); if (dispo > 0 && r > 0) { const m = Math.min(dispo, r); a.al.push({ f: doc.id, m }); r -= m; } } }
  P.L.forEach(l => { const p = M.produits.find(y => y.id === l.k); if (p && p.suivi) p.stock -= l.q; });
  occVendus(d, g, M, doc);
  journalEtab(M, 'Ticket émis', qui().n, doc.num, enEuros(doc.ttc));
  M.derniere = M.derniere || {}; M.derniere[S.per] = { id: doc.id, num: doc.num };
  M.pan[S.per] = null; closeModal(); render();
  fiNotify('Vente encaissée : ' + esc(doc.num), 'success', esp > du - autres ? 'Monnaie à rendre : ' + enEuros(esp - (du - autres)) : '');
});
F.casans = ecrit('transition.md', () => { const { M } = ctxEtab(); panier(M).sansStock = true; closeModal(); A.caenc(); });

/* ------------------------------------------------------------------ journal des événements de l’établissement (caisse sécurisée) */
function journalEtab(M, type, op, doc, info) { M.journal.push({ id: 'jx' + M.journal.length, at: stamp(), type, op, doc, info: info || '' }); }

/* les filtres des listes de l’établissement (les clients sont dans app-clients.js) */
CH.mfilt = affichage(el => { const r = Object.assign({}, route()); r[el.dataset.k] = el.value || undefined; delete r.p; go(r); });
CH.mfiltc = affichage(el => { const r = Object.assign({}, route()); r[el.dataset.k] = el.checked ? 1 : undefined; go(r); });

/* ------------------------------------------------------------------ lignes d'un document (formulaire) */
function editeurDeLignes(M, cle, L, o = {}) {
  const opts = M.produits.filter(p => !p.arch).map(p => [p.id, p.ref + ' · ' + p.nom + ' · ' + enEuros(p.pu)]).concat(M.services.filter(s => s.actif).map(s => [s.id, 'Service · ' + s.nom + (s.pu != null ? ' · ' + enEuros(s.pu) : '')]));
  const c = calcDoc(L);
  return `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Référence</th><th>Article</th><th class="r">Quantité</th><th class="r">PU TTC</th><th class="r">Remise</th><th class="r">TVA</th><th class="r">Total TTC</th><th><span class="sr">Retirer</span></th></tr></thead><tbody>${L.map((l, j) => `<tr><td>${l.ref === 'Service' ? '<span class="pg-gris">Service</span>' : esc(l.ref)}</td><td>${esc(l.nom)}<br><small class="pg-gris">PU HT ${enEuros(puHt(l))}</small></td><td class="r"><span class="fi-in pg-num"><input value="${l.q}" inputmode="numeric" data-c="dlq" data-cle="${cle}" data-j="${j}" aria-label="Quantité"></span></td><td class="r">${o.prix ? `<span class="fi-in pg-num"><input value="${n2(l.pu)}" inputmode="decimal" data-c="dlp" data-cle="${cle}" data-j="${j}" aria-label="PU TTC"></span>` : enEuros(l.pu)}</td><td class="r">${o.prix ? `<span class="fi-in pg-num"><input value="${l.rem || 0}" inputmode="numeric" data-c="dlr" data-cle="${cle}" data-j="${j}" aria-label="Remise en %"><span class="sfx">%</span></span>` : (l.rem ? l.rem + ' %' : '—')}</td><td class="r">${tauxTxt(l.t)}</td><td class="r">${enEuros(calcLigne(l).ttc)}</td><td><button type="button" class="ib" data-a="dlx" data-cle="${cle}" data-j="${j}" aria-label="Retirer">${hi('x', 18)}</button></td></tr>`).join('') || '<tr><td colspan="8" class="pg-gris">Aucune ligne.</td></tr>'}</tbody></table></div>
    <div class="pg-row pg-mt"><label class="fi-fld" style="flex:1;min-width:240px"><span class="lb">Ajouter un produit ou un service</span><span class="fi-in"><select data-c="dladd" data-cle="${cle}"><option value="">Choisir</option>${opts.map(([v, t]) => `<option value="${v}">${esc(t)}</option>`).join('')}</select></span></label></div>
    <div class="pg-tot"><table class="pg-t"><thead><tr><th>Taux</th><th class="r">Base HT</th><th class="r">TVA</th><th class="r">TTC</th></tr></thead><tbody>${c.taux.map(T => `<tr><td>${tauxTxt(T.t)}</td><td class="r">${enEuros(T.ht)}</td><td class="r">${enEuros(T.tva)}</td><td class="r">${enEuros(T.ttc)}</td></tr>`).join('')}</tbody></table><dl><dt>Total HT</dt><dd>${enEuros(c.ht)}</dd><dt>Total TVA</dt><dd>${enEuros(c.tva)}</dd><dt>Total TTC</dt><dd><b>${enEuros(c.ttc)}</b></dd></dl></div>
    <p class="pg-gris pg-mt">Pour chaque ligne, la TVA est le TTC × taux ÷ (1 + taux), arrondie une fois au centime, et le HT le TTC moins cette TVA. Le PU HT est celui d’un article : la quantité × ce prix peut différer de quelques centimes du total HT de la ligne.</p>`;
}
/* le brouillon d'un formulaire de vente : facture ou devis, gardé le temps de la saisie */
function brouillonDe(M, cle) { M.br = M.br || {}; return M.br[cle] = M.br[cle] || { L: [] }; }
const majBrouillon = fn => el => { const { M, d, g } = ctxEtab(), B = brouillonDe(M, el.dataset.cle); const form = el.form; if (form) { ['cl', 'val', 'cond', 'notes', 'lieu'].forEach(k => { if (form[k]) B[k] = form[k].value; }); } fn(B, el, M, droitsEtab(d, g)); render(); };
CH.dladd = ecrit('transition.md', majBrouillon((B, el, M, D) => { const k = el.value; if (!k) return; const x = B.L.find(l => l.k === k), p = M.produits.find(y => y.id === k), s = M.services.find(y => y.id === k); if (x && !(s && s.pu == null)) { if ((x.rem || x.pu !== (p || s).pu) && !D.remise) return fiRefuse('Cette ligne porte une remise ou un autre prix : seul un membre autorisé à accorder des remises en augmente la quantité.'); x.q += 1; return; } if (p) B.L.push({ k, ref: p.ref, nom: p.nom, q: 1, pu: p.pu, t: p.t, rem: 0 }); else if (s) { if (s.pu == null && !D.remise) return fiRefuse('Ce service n’a pas de prix de référence : seul un membre autorisé à fixer les prix le vend.'); B.L.push({ k, ref: 'Service', nom: s.nom, q: 1, pu: s.pu == null ? 8900 : s.pu, t: s.t, rem: 0 }); } }));
CH.dlq = ecrit('transition.md', majBrouillon((B, el) => { const l = B.L[+el.dataset.j]; if (l) l.q = Math.max(1, Math.round(+el.value.replace(',', '.') || 1)); }));
CH.dlp = ecrit('transition.md', majBrouillon((B, el, M, D) => { const l = B.L[+el.dataset.j]; if (!l) return; if (!D.remise) return fiRefuse('Fixer un autre prix exige l’autorisation « accorder des remises et fixer le prix d’un service ».'); l.pu = Math.max(0, lireEuros(el.value) || 0); }));
CH.dlr = ecrit('transition.md', majBrouillon((B, el, M, D) => { const l = B.L[+el.dataset.j]; if (!l) return; if (!D.remise) return fiRefuse('Accorder une remise exige l’autorisation « accorder des remises et fixer le prix d’un service ».'); l.rem = Math.min(100, Math.max(0, +el.value.replace(',', '.') || 0)); }));
A.dlx = ecrit('transition.md', ds => { const { M } = ctxEtab(); brouillonDe(M, ds.cle).L.splice(+ds.j, 1); render(); });

/* ------------------------------------------------------------------ devis (DevisResource) */
function pgDevisForm(d, g, D, M, r) {
  const B = brouillonDe(M, 'devis:new'), clients = M.clients.filter(c => !c.arch);
  const body = fiSec('Devis', fx.grid(2, `<label class="fi-fld"><span class="lb">Client<sup>*</sup></span><span class="fi-in"><select name="cl" required><option value="">Choisir</option>${clients.map(c => `<option value="${c.id}"${B.cl === c.id ? ' selected' : ''}>${esc(c.nom)}</option>`).join('')}</select></span></label>`, fx.text('val', 'Valide jusqu’au', { type: 'date', val: B.val || addDays(TODAY, 30), req: 1 }), fx.ta('cond', 'Conditions de paiement', { val: B.cond || 'Acompte de 30 % à la commande, solde à la livraison.' }), fx.ta('notes', 'Notes', { val: B.notes })) + (M.params.dep ? fx.ta('lieu', 'Lieu de l’intervention', { val: B.lieu, help: 'Dépannage, réparation ou entretien à domicile : l’adresse où vous intervenez, préremplie avec celle du client.' }) + fx.chk('signe', 'Devis signé chez le client', { help: 'Le devis imprime alors le droit de rétractation de quatorze jours et son formulaire.' }) : ''))
    + fiSec('Lignes', editeurDeLignes(M, 'devis:new', B.L, { prix: D.remise }));
  return fiPage('Nouveau devis', `<form data-f="dvnew" class="fi-form pg-stack" novalidate>${body}<div class="pg-btns">${fiBtn('Créer', '', {}, { submit: 1 })}${fiBtn('Annuler', 'go', { r: RM('devis') }, { c: 'gray' })}</div></form>`, { bc: [['Devis', JSON.parse(RM('devis'))], ['Créer', null]] });
}
F.dvnew = ecrit('transition.md', f => {
  const { M, g } = ctxEtab(), B = brouillonDe(M, 'devis:new'), cl = fval(f, 'cl');
  if (!cl) return fiRefuse('Choisissez le client.');
  if (!B.L.length) return fiRefuse('Ajoutez au moins une ligne.');
  const val = fval(f, 'val'); if (val < TODAY) return fiRefuse('La date de validité est déjà passée.');
  const x = { id: 'dv' + uid('n'), num: null, cl, L: clone(B.L), cree: TODAY, at: null, val, st: 'brouillon', acc: null, fact: null, par: qui().n, cond: fval(f, 'cond'), notes: fval(f, 'notes'), ...calcDoc(B.L) };
  M.devis.push(x); delete M.br['devis:new'];
  go(JSON.parse(RM('devis', { x: x.id }))); fiNotify('Devis créé');
});
function pgDevisFiche(d, g, D, M, r) {
  if (r.x === 'new') return pgDevisForm(d, g, D, M, r);
  const x = M.devis.find(y => y.id === r.x); if (!x) return pageIntrouvable();
  const st = etatDevis(x), acts = [fiBtn('Télécharger le PDF', 'pdf', {}, { c: 'gray', icon: 'download' })];
  if (st === 'brouillon' || st === 'envoye') acts.push(fiBtn(st === 'brouillon' ? 'Envoyer' : 'Renvoyer par e-mail', 'dvenv', { id: x.id }, { icon: 'send' }));
  if (st === 'envoye') acts.push(fiBtn('Accepter', 'dvacc', { id: x.id }, { c: 'success' }), fiBtn('Refuser', 'dvref', { id: x.id }, { c: 'danger' }));
  if (st === 'accepte' && D.vente) acts.push(fiBtn('Transformer en facture', 'dvconv', { id: x.id }));
  let h = fiSec('Devis', fiIl([['Numéro', x.num ? esc(x.num) : null, 'Brouillon (pas encore envoyé)'], ['Statut', fiBadge(...ST_DEVIS[st])], ['Client', esc(nomClient(M, x.cl))], ['Dernier envoi le', x.at ? fd(x.at) : null], ['Valide jusqu’au', x.val ? fd(x.val) : null], ['Accepté le', x.acc ? fd(x.acc.le) + ' · ' + esc(x.acc.nom) + ' · ' + esc(x.acc.ref) : null], ['Transformé en facture', x.fact ? lienM(esc(numDoc(M, x.fact)), 'factures', { x: x.fact }) : null], ['Transformation en facture', st === 'accepte' && !D.vente ? 'Un compte autorisé à vendre transforme le devis en facture.' : null]], 2));
  if (st === 'envoye') h += fiSec('Réponse en ligne du client', `<p>Le client répond par le lien secret de cet envoi, ${x.val ? `valable jusqu’au ${fd(x.val)} et ` : ''}caduc dès sa réponse. Il y lit le devis en entier et l’accepte en tapant son nom et en cochant « Bon pour accord », ou le refuse.</p><div class="pg-btns pg-mt">${fiBtn('Retirer le lien de réponse', 'dvlien', { id: x.id }, { c: 'gray', sz: 'sm' })}</div>`);
  h += fiSec('Lignes', lignesLecture(x.L)) + fiSec('Totaux', fiIl([['Total HT', enEuros(x.ht)], ['Total TVA', enEuros(x.tva)], ['Total TTC', '<b>' + enEuros(x.ttc) + '</b>']], 3));
  return fiPage('Devis ' + esc(x.num || '(brouillon)'), h, { bc: [['Devis', JSON.parse(RM('devis'))], [x.num || 'Brouillon', null]], acts: acts.join('') });
}
function lignesLecture(L, o = {}) {
  return `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Référence</th><th>Article</th><th class="r">Quantité</th><th class="r">PU HT</th><th class="r">PU TTC</th><th class="r">Remise</th><th class="r">Taux TVA</th><th class="r">Total HT</th><th class="r">TVA</th><th class="r">Total TTC</th>${o.retour ? '<th><span class="sr">Retour</span></th>' : ''}</tr></thead><tbody>${L.map(l => { const c = calcLigne(l); return `<tr><td>${l.ref === 'Service' ? '<span class="pg-gris">Service</span>' : esc(l.ref)}</td><td>${esc(l.nom)}</td><td class="r">${l.q}</td><td class="r">${enEuros(puHt(l))}</td><td class="r">${enEuros(l.pu)}</td><td class="r">${l.rem ? l.rem + ' %' : '—'}</td><td class="r">${tauxTxt(l.t)}</td><td class="r">${enEuros(c.ht)}</td><td class="r">${enEuros(c.tva)}</td><td class="r">${enEuros(c.ttc)}</td>${o.retour ? `<td>${o.retour(l)}</td>` : ''}</tr>`; }).join('')}</tbody></table></div>`;
}
const devisDe = id => ctxEtab().M.devis.find(y => y.id === id);
A.pdf = affichage(() => fiNotify('Dans la maquette, le PDF n’est pas produit : dans PILIQI, c’est une vraie page A4 (modèle M6-b).', 'info'));
A.dvenv = ecrit('transition.md', ds => { const x = devisDe(ds.id); fiModal({ f: 'dvenv', h: 'Envoyer par e-mail', hid: { id: x.id }, submit: 'Envoyer', body: `<p class="fi-desc">Le client reçoit un lien secret propre à cet envoi, pour lire le devis en entier et l’accepter ou le refuser en ligne${x.val ? `, jusqu’au ${fd(x.val)}` : ''}. Un nouvel envoi rend caduc le lien précédent.</p>${fx.text('email', 'Adresse e-mail du client', { type: 'email', val: (ctxEtab().M.clients.find(c => c.id === x.cl) || {}).email || '', req: 1 })}${fx.ta('message', 'Message (facultatif)', { help: 'Ajouté au texte de l’e-mail, avant votre signature.' })}` }); });
F.dvenv = ecrit('transition.md', f => { const { M, g } = ctxEtab(), x = devisDe(fval(f, 'id')); if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(fval(f, 'email'))) return fiRefuse('Saisissez une adresse e-mail valide.'); if (x.val && x.val < TODAY) return fiRefuse('La validité de ce devis est dépassée : il ne s’envoie pas.'); if (!x.num) x.num = (M.seq.DEV++, 'DEV-' + g + '-2027-' + String(M.seq.DEV).padStart(6, '0')); x.st = 'envoye'; x.at = TODAY; closeModal(); render(); fiNotify('Le devis ' + esc(x.num) + ' est envoyé.'); });
A.dvacc = affichage(ds => fiConfirm({ f: 'dvacc', h: 'Accepter', icon: 'h-check', hid: { id: ds.id }, body: '<p class="fi-desc">Le client a accepté ce devis autrement qu’en ligne (signé dans l’établissement, par courrier) : notez son acceptation.</p>' }));
F.dvacc = ecrit('transition.md', f => { const x = devisDe(fval(f, 'id')); x.st = 'accepte'; x.acc = { le: TODAY, nom: 'Noté par ' + qui().n, ref: '—' }; closeModal(); render(); fiNotify('Le devis ' + esc(x.num) + ' est accepté.'); });
A.dvref = affichage(ds => fiConfirm({ f: 'dvref', h: 'Refuser', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: ds.id }, body: '<p class="fi-desc">Un devis refusé reste figé et ne s’envoie plus.</p>' }));
F.dvref = ecrit('transition.md', f => { const x = devisDe(fval(f, 'id')); x.st = 'refuse'; closeModal(); render(); fiNotify('Le devis ' + esc(x.num) + ' est refusé.'); });
A.dvlien = affichage(ds => fiConfirm({ f: 'dvlien', h: 'Retirer le lien de réponse', icon: 'h-unlink', hid: { id: ds.id }, body: '<p class="fi-desc">Le client ne pourra plus accepter ni refuser ce devis en ligne. Un nouvel envoi par e-mail lui donnera un nouveau lien.</p>' }));
F.dvlien = affichage(() => { closeModal(); fiNotify('Le lien de réponse est retiré : le client ne peut plus répondre en ligne.'); });
A.dvconv = affichage(ds => fiConfirm({ f: 'dvconv', h: 'Transformer en facture', icon: 'h-doc', submit: 'Transformer en facture', hid: { id: ds.id }, body: '<p class="fi-desc">La facture reprend ses lignes et ses prix et porte « Établie d’après le devis n° … accepté le … ». Le devis reste, transformé et figé. Un devis ne réserve aucun stock : l’émission de la facture le contrôle.</p>' }));
F.dvconv = ecrit('transition.md', f => {
  const { M } = ctxEtab(), x = devisDe(fval(f, 'id')), cl = M.clients.find(c => c.id === x.cl) || {};
  const doc = { id: 'f' + uid('n'), num: null, ty: 'facture', cl: x.cl, L: clone(x.L), at: TODAY, h: stamp().slice(11, 16), ech: null, par: qui().n, st: 'brouillon', env: false, rel: 0, devis: x.id, ht: x.ht, tva: x.tva, ttc: x.ttc };
  M.docs.push(doc); x.st = 'converti'; x.fact = doc.id; closeModal();
  go(JSON.parse(RM('factures', { x: doc.id }))); fiNotify('Le devis ' + esc(x.num) + ' est transformé en facture brouillon : vérifiez-la, puis émettez-la.');
  void cl;
});

/* ------------------------------------------------------------------ factures (FactureResource) */
const FILTRES_FACT = [['', 'Toutes'], ['brouillon', 'Brouillon'], ['emise', 'Émise'], ['envoyee', 'Envoyée'], ['partielle', 'Partiellement payée'], ['payee', 'Payée'], ['retard', 'En retard'], ['encaisser', 'À encaisser']];
function pgFactureForm(d, g, D, M, r) {
  if (!D.vente) return fi403();
  const B = brouillonDe(M, 'fact:new'), clients = M.clients.filter(c => !c.arch), cl = clients.find(c => c.id === B.cl), delai = cl && cl.delai != null ? cl.delai : M.params.delai;
  const body = fiSec('Facture', fx.grid(2, `<label class="fi-fld"><span class="lb">Client<sup>*</sup></span><span class="fi-in"><select name="cl" data-c="fcl" data-cle="fact:new" required><option value="">Choisir</option>${clients.map(c => `<option value="${c.id}"${B.cl === c.id ? ' selected' : ''}>${esc(c.nom)}</option>`).join('')}</select></span></label>`, fx.ph('Échéance', 'Date d’émission + ' + delai + ' jours' + (cl && cl.delai != null ? ' (délai du client)' : ' (délai de l’établissement)')), fx.ta('cond', 'Conditions de paiement', { val: B.cond || 'Paiement à ' + delai + ' jours.' }), fx.ta('notes', 'Notes', { val: B.notes })))
    + fiSec('Lignes', editeurDeLignes(M, 'fact:new', B.L, { prix: D.remise }));
  return fiPage('Nouvelle facture', `<form data-f="fnew" class="fi-form pg-stack" novalidate>${body}<div class="pg-btns">${fiBtn('Créer', '', {}, { submit: 1 })}${fiBtn('Annuler', 'go', { r: RM('factures') }, { c: 'gray' })}</div></form>`, { bc: [['Factures', JSON.parse(RM('factures'))], ['Créer', null]] });
}
CH.fcl = ecrit('transition.md', majBrouillon((B, el) => { B.cl = el.value; }));
F.fnew = ecrit('transition.md', f => {
  const { M } = ctxEtab(), B = brouillonDe(M, 'fact:new'), cl = fval(f, 'cl');
  if (!cl) return fiRefuse('Choisissez le client.');
  if (!B.L.length) return fiRefuse('Ajoutez au moins une ligne.');
  const x = { id: 'f' + uid('n'), num: null, ty: 'facture', cl, L: clone(B.L), at: TODAY, h: stamp().slice(11, 16), ech: null, par: qui().n, st: 'brouillon', env: false, rel: 0, cond: fval(f, 'cond'), notes: fval(f, 'notes'), ...calcDoc(B.L) };
  M.docs.push(x); delete M.br['fact:new'];
  go(JSON.parse(RM('factures', { x: x.id }))); fiNotify('Facture brouillon créée : émettez-la pour lui donner son numéro.');
});
function pgFacture(d, g, D, M, r) {
  if (r.x === 'new') return pgFactureForm(d, g, D, M, r);
  const x = M.docs.find(y => y.id === r.x); if (!x || !voitLeDoc(D, x)) return pageIntrouvable();
  const e = etatFact(M, x), cl = M.clients.find(c => c.id === x.cl), acts = [];
  if (x.st === 'brouillon' && D.vente) acts.push(fiBtn('Émettre', 'femet', { id: x.id }), fiBtn('Émettre et encaisser', 'femet', { id: x.id, enc: 1 }, { c: 'success' }), fiBtn('Supprimer', 'fsupp', { id: x.id }, { c: 'danger' }));
  if (x.st === 'emise') {
    if (e.reste > 0 && D.vente) acts.push(fiBtn('Encaisser', 'fenc', { id: x.id }, { c: 'success' }));
    acts.push(fiBtn('Télécharger le PDF', 'pdf', {}, { c: 'gray', icon: 'download' }), fiBtn('Envoyer par e-mail', 'fenv', { id: x.id }, { c: 'gray', icon: 'send' }));
    if (e.reste > 0 && x.ty === 'facture' && x.ech < TODAY && !(x.cl == null)) acts.push(fiBtn('Relancer', 'frel', { id: x.id }, { c: 'warning' }));
    if (D.vente || D.resp || D.prop) acts.push(fiBtn('Avoir', 'go', { r: RM('avoirs', { x: 'new', doc: x.id }) }, { c: 'gray' }));
  }
  let h = fiSec('Facture', fiIl([['Numéro', x.num ? esc(x.num) : null, 'Brouillon (pas encore émise)'], ['Statut', badgeFact(M, x)], ['Client', esc(nomClient(M, x.cl))], ['Émise le', x.st === 'brouillon' ? null : fd(x.at) + ' à ' + heureDe(x)], x.ty === 'ticket' ? null : ['Échéance', x.ech ? fd(x.ech) : null, 'Fixée à l’émission'], ['Créée par', esc(x.par)], ['Devis d’origine', x.devis ? lienM(esc((M.devis.find(y => y.id === x.devis) || {}).num || ''), 'devis', { x: x.devis }) : null], ['Nature de l’opération', 'Vente en France']], 2));
  h += fiSec('Lignes', lignesLecture(x.L)) + fiSec('TVA par taux', `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Taux</th><th class="r">Base HT</th><th class="r">TVA</th></tr></thead><tbody>${calcDoc(x.L).taux.map(T => `<tr><td>${tauxTxt(T.t)}</td><td class="r">${enEuros(T.ht)}</td><td class="r">${enEuros(T.tva)}</td></tr>`).join('')}</tbody></table></div>`);
  h += fiSec('Totaux et règlement', fiIl([['Total HT', enEuros(x.ht)], ['Total TVA', enEuros(x.tva)], ['Total TTC', '<b>' + enEuros(x.ttc) + '</b>'], ['Payé', enEuros(e.paye)], ['Crédité par avoir', enEuros(e.cred)], ['Restant dû', '<b>' + enEuros(e.reste) + '</b>']], 3));
  const P = M.pays.filter(p => p.al.some(a => a.f === x.id));
  if (P.length) h += fiSec('Paiements reçus', fiTable({ rows: P, foot: false, cols: [{ h: 'Nature', k: p => p.cp ? fiBadge('Contre-passation', 'danger') : 'Paiement' }, { h: 'Reçu le', k: p => fd(p.at) }, { h: 'Mode', k: p => MODES_PAIEMENT[p.mode][0] }, { h: 'Montant imputé', c: 'r', k: p => enEuros(p.al.find(a => a.f === x.id).m) }, { h: 'Référence', k: p => esc(p.ref || '—') }, { h: 'N° du reçu', k: p => p.at === x.at ? '<span class="ph">Imprimé sur le document</span>' : 'REC-' + g + '-' + p.id.replace(/\D/g, '').padStart(5, '0') }], ra: p => p.cp || !D.contre || M.pays.some(q => q.cp === p.id) ? '' : fiLink('Contre-passer', 'pacp', { id: p.id }, { c: 'danger' }) }));
  const AV = M.avoirs.filter(a => a.docs.includes(x.id));
  if (AV.length) h += fiSec('Avoirs émis', fiTable({ rows: AV, foot: false, cols: [{ h: 'Avoir', k: a => lienM(esc(a.num), 'avoirs', { x: a.id }) }, { h: 'Motif', k: a => esc(a.motif) }, { h: 'Crédité sur cette facture (TTC)', c: 'r', k: a => enEuros(a.al.filter(y => y.f === x.id).reduce((s, y) => s + y.m, 0)) }] }));
  if (x.ty === 'facture' && x.st === 'emise') h += fiSec('Transmission électronique', fiIl([['Circuit réglementaire', cl && cl.type === 'pro' ? 'Facture électronique, par la plateforme agréée' : 'E-reporting des ventes aux particuliers'], ['Statut de transmission', cl && cl.type === 'pro' ? 'Pas encore transmise : la plateforme agréée se connecte à l’étape 2.' : null, 'Pas encore transmise']], 2));
  return fiPage(esc(x.num ? (x.ty === 'ticket' ? 'Ticket ' : 'Facture ') + x.num : 'Facture (brouillon)'), h, { bc: [['Factures', JSON.parse(RM('factures'))], [x.num || 'Brouillon', null]], acts: acts.join('') });
}
const docDe = id => ctxEtab().M.docs.find(y => y.id === id);
A.femet = ecrit('transition.md', ds => { const x = docDe(ds.id); fiConfirm({ f: 'femet', h: ds.enc ? 'Émettre et encaisser' : 'Émettre', icon: 'h-doc', submit: ds.enc ? 'Émettre et encaisser' : 'Émettre', hid: { id: x.id, enc: ds.enc || '' }, body: `<p class="fi-desc">La facture reçoit son numéro définitif et ne change plus jamais : elle se corrige par un avoir. Le client, son adresse et ses identifiants sont figés.</p>${ds.enc ? fx.sel('mode', 'Mode de paiement', Object.entries(MODES_PAIEMENT).map(([k, [l]]) => [k, l]), { val: 'virement' }) + fx.text('m', 'Montant', { val: n2(x.ttc), mode: 'decimal', sfx: '€', help: 'En tout ou en partie : un paiement ne dépasse jamais le restant dû.' }) + fx.text('ref', 'Référence', { max: 100 }) : ''}` }); });
F.femet = ecrit('transition.md', f => {
  const { M, g } = ctxEtab(), x = docDe(fval(f, 'id')), cl = M.clients.find(c => c.id === x.cl);
  const unique = objetTropVendu(M, x.L); if (unique) return fiRefuse('L’objet n° ' + unique.ref + ' est unique : une seule fois sur la facture, et seulement s’il n’est pas déjà vendu.');
  const manque = x.L.filter(l => { const p = M.produits.find(y => y.id === l.k); return p && p.suivi && p.stock < l.q; });
  if (manque.length && !droitsEtab(ctxEtab().d, g).resp) return fiRefuse('Stock insuffisant pour ' + manque.map(l => l.nom).join(', ') + '.');
  let m = 0;
  if (fval(f, 'enc')) { m = lireEuros(fval(f, 'm')) || 0; if (m <= 0 || m > x.ttc) return fiRefuse('Le montant va de 0,01 € au total de la facture.'); }
  x.num = (M.seq.FAC++, 'FAC-' + g + '-2027-' + String(M.seq.FAC).padStart(6, '0')); x.st = 'emise'; x.at = TODAY; x.h = stamp().slice(11, 16); x.ech = addDays(TODAY, cl && cl.delai != null ? cl.delai : M.params.delai);
  x.L.forEach(l => { const p = M.produits.find(y => y.id === l.k); if (p && p.suivi) p.stock -= l.q; });
  occVendus(ctxEtab().d, g, M, x);
  if (m) M.pays.push({ id: 'pa' + uid('n'), at: TODAY, cl: x.cl, mode: fval(f, 'mode'), m, ref: fval(f, 'ref'), par: qui().n, al: [{ f: x.id, m }], cp: null });
  journalEtab(M, 'Facture émise', qui().n, x.num, enEuros(x.ttc));
  closeModal(); render(); fiNotify('La facture ' + esc(x.num) + ' est émise.');
});
A.fsupp = affichage(ds => fiConfirm({ f: 'fsupp', h: 'Supprimer', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: ds.id }, body: '<p class="fi-desc">Un brouillon se supprime en entier d’un seul geste. Il n’a pas de numéro : rien ne manque dans la série.</p>' }));
F.fsupp = ecrit('transition.md', f => { const { M } = ctxEtab(); M.docs = M.docs.filter(y => y.id !== fval(f, 'id')); closeModal(); go(JSON.parse(RM('factures'))); fiNotify('Brouillon supprimé'); });
A.fenc = ecrit('transition.md', ds => { const x = docDe(ds.id), e = etatFact(ctxEtab().M, x); fiModal({ f: 'fenc', h: 'Encaisser', hid: { id: x.id }, submit: 'Encaisser', body: `<p class="fi-desc">Restant dû : <b>${enEuros(e.reste)}</b>. Un encaissement fait après l’émission donne un reçu de paiement en PDF, qui n’est pas une facture et ne modifie jamais le document.</p>${fx.sel('mode', 'Mode de paiement', Object.entries(MODES_PAIEMENT).map(([k, [l]]) => [k, l]), { val: 'virement' })}${fx.text('m', 'Montant', { val: n2(e.reste), mode: 'decimal', sfx: '€', req: 1 })}${fx.text('ref', 'Référence', { max: 100 })}${fx.text('recu', 'Reçu le', { type: 'date', val: TODAY, maxd: TODAY })}` }); });
F.fenc = ecrit('transition.md', f => { const { M } = ctxEtab(), x = docDe(fval(f, 'id')), e = etatFact(M, x), m = lireEuros(fval(f, 'm')) || 0; if (m <= 0) return fiRefuse('Saisissez un montant.'); if (m > e.reste) return fiRefuse('Un paiement ne dépasse jamais le restant dû (' + enEuros(e.reste) + ').'); M.pays.push({ id: 'pa' + uid('n'), at: fval(f, 'recu') || TODAY, cl: x.cl, mode: fval(f, 'mode'), m, ref: fval(f, 'ref'), par: qui().n, al: [{ f: x.id, m }], cp: null }); journalEtab(M, 'Paiement enregistré', qui().n, x.num, enEuros(m)); closeModal(); render(); fiNotify('Paiement de ' + enEuros(m) + ' enregistré : son reçu est prêt.'); });
A.fenv = ecrit('transition.md', ds => { const x = docDe(ds.id), cl = ctxEtab().M.clients.find(c => c.id === x.cl); fiModal({ f: 'fenv', h: 'Envoyer par e-mail', hid: { id: x.id }, submit: 'Envoyer', body: `<p class="fi-desc">Le document part par e-mail, PDF en pièce jointe ; s’il ne part pas, vous en serez prévenu.</p>${fx.text('email', 'Adresse e-mail', { type: 'email', req: 1, val: cl ? cl.email : '' })}${fx.ta('message', 'Message (facultatif)', { help: 'Ajouté au texte de l’e-mail, avant votre signature.' })}` }); });
F.fenv = ecrit('transition.md', f => { const { M } = ctxEtab(), x = docDe(fval(f, 'id')); if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(fval(f, 'email'))) return fiRefuse('Saisissez une adresse e-mail valide.'); if (etabFiche(ctxEtab().d, ctxEtab().g).ferme) return fiRefuse('Cet établissement est fermé : aucun e-mail ne part aux clients.'); x.env = true; closeModal(); render(); fiNotify('L’e-mail part : vous serez prévenu s’il échoue.'); void M; });
A.frel = ecrit('transition.md', ds => { const x = docDe(ds.id), cl = ctxEtab().M.clients.find(c => c.id === x.cl); fiConfirm({ f: 'frel', h: 'Relancer', icon: 'h-bell', hid: { id: x.id }, submit: 'Relancer', body: `<p class="fi-desc">Le client reçoit par e-mail, avec la facture, un rappel de ce qu’il reste à payer${cl && cl.type === 'pro' ? ', les pénalités de retard et l’indemnité forfaitaire de 40 €' : ''}.${cl && cl.type !== 'pro' ? ' Une relance à un particulier ne parle jamais de pénalités ni d’indemnité forfaitaire.' : ''}</p>` }); });
F.frel = ecrit('transition.md', f => { const x = docDe(fval(f, 'id')); x.rel = (x.rel || 0) + 1; closeModal(); render(); fiNotify('La relance part par e-mail.'); });

/* ------------------------------------------------------------------ avoirs (AvoirResource) */
function pgAvoirForm(d, g, D, M, r) {
  const B = brouillonDe(M, 'avoir:new');
  if (r.doc && !B.docs) { B.docs = [r.doc]; B.L = null; }
  B.docs = B.docs || [];
  const docs = B.docs.map(id => M.docs.find(x => x.id === id)).filter(Boolean);
  const rendable = docs.flatMap(x => x.L.map(l => { const deja = M.avoirs.reduce((s, a) => s + a.L.filter(y => y.f === x.id && y.k === l.k).reduce((t, y) => t + y.q, 0), 0); return Object.assign({}, l, { f: x.id, num: x.num, max: l.q - deja }); })).filter(l => l.max > 0);
  if (!B.L) B.L = rendable.map(l => Object.assign({}, l, { q: l.max }));
  const body = fiSec('Documents à créditer', `<div class="pg-row"><label class="fi-fld" style="flex:1;min-width:240px"><span class="lb">Numéro du ticket ou de la facture</span><span class="fi-in"><input name="recherche" placeholder="TK-... ou FAC-..." value="${esc(B.q || '')}"></span><span class="hp">Le numéro imprimé sur le ticket ou la facture, en majuscules ou en minuscules ; les zéros avant le rang peuvent s’omettre.</span></label>${fiBtn('Chercher', 'avch', {}, { c: 'gray' })}</div>${docs.length ? `<p class="pg-mt">Documents : ${docs.map(x => `<b>${esc(x.num)}</b> (${esc(nomClient(M, x.cl))})`).join(', ')}</p>` : ''}`)
    + fiSec('Lignes à créditer', B.L.length ? `<p class="pg-gris pg-mb">Les lignes encore à rendre des documents cherchés. Retirez celles à ne pas créditer, ou baissez leur quantité.</p><div class="pg-tw"><table class="pg-t"><thead><tr><th>Document</th><th>Produit / description</th><th class="r">Quantité</th><th class="r">PU TTC</th><th class="r">Total TTC</th><th><span class="sr">Retirer</span></th></tr></thead><tbody>${B.L.map((l, j) => `<tr><td>${esc(l.num)}</td><td>${esc(l.nom)}</td><td class="r"><span class="fi-in pg-num"><input value="${l.q}" inputmode="numeric" data-c="avq" data-j="${j}" aria-label="Quantité"></span><small class="pg-gris"> sur ${l.max}</small></td><td class="r">${enEuros(l.pu)}</td><td class="r">${enEuros(calcLigne(l).ttc)}</td><td><button type="button" class="ib" data-a="avx" data-j="${j}" aria-label="Retirer">${hi('x', 18)}</button></td></tr>`).join('')}</tbody></table></div><p class="pg-mt">Total de l’avoir : <b>${enEuros(calcDoc(B.L).ttc)}</b></p>` : '<p class="pg-gris">Cherchez d’abord le document à créditer.</p>')
    + fiSec('', fx.ta('motif', 'Motif de l’avoir', { req: 1, val: B.motif }));
  return fiPage('Nouvel avoir', `<form data-f="avnew" class="fi-form pg-stack" novalidate>${body}<div class="pg-btns">${fiBtn('Émettre l’avoir', '', {}, { submit: 1 })}${fiBtn('Annuler', 'avann', {}, { c: 'gray' })}</div></form>`, { bc: [['Avoirs', JSON.parse(RM('avoirs'))], ['Créer', null]] });
}
A.avch = ecrit('transition.md', (ds, el) => {
  const { M, d, g } = ctxEtab(), D = droitsEtab(d, g), B = brouillonDe(M, 'avoir:new'), q = (el.form.recherche.value || '').trim().toUpperCase(); B.q = q;
  const norm = s => s.replace(/-0+(\d)/g, '-$1');
  const x = M.docs.find(y => y.num && (y.num === q || norm(y.num) === norm(q)));
  if (!x || !voitLeDoc(D, x)) { render(); return fiRefuse('Aucun ticket ni aucune facture émise de cet établissement ne porte ce numéro.'); }
  if (!B.docs.includes(x.id)) { B.docs.push(x.id); B.L = null; }
  render();
});
CH.avq = ecrit('transition.md', el => { const { M } = ctxEtab(), B = brouillonDe(M, 'avoir:new'), l = B.L[+el.dataset.j]; if (l) l.q = Math.min(l.max, Math.max(1, Math.round(+el.value || 1))); const m = document.querySelector('[name=motif]'); if (m) B.motif = m.value; render(); });
A.avx = ecrit('transition.md', ds => { const { M } = ctxEtab(), B = brouillonDe(M, 'avoir:new'); B.L.splice(+ds.j, 1); render(); });
A.avann = ecrit('transition.md', () => { const { M } = ctxEtab(); delete M.br['avoir:new']; go(JSON.parse(RM('avoirs'))); });
F.avnew = ecrit('transition.md', f => {
  const { M, g } = ctxEtab(), B = brouillonDe(M, 'avoir:new'), motif = fval(f, 'motif');
  if (!B.L || !B.L.length) return fiRefuse('Cherchez le document à créditer et gardez au moins une ligne.');
  if (!motif) return fiRefuse('Saisissez le motif de l’avoir.');
  const L = B.L.map(l => ({ f: l.f, k: l.k, ref: l.ref, nom: l.nom, q: l.q, pu: l.pu, t: l.t, rem: l.rem || 0 })), c = calcDoc(L), docs = [...new Set(L.map(l => l.f))], cl = (M.docs.find(x => x.id === docs[0]) || {}).cl;
  const a = { id: 'av' + uid('n'), num: (M.seq.AV++, 'AV-' + g + '-2027-' + String(M.seq.AV).padStart(6, '0')), at: TODAY, par: qui().n, cl: cl == null ? null : cl, docs, L, motif, ...c, al: [], bon: cl == null };
  /* le crédit s'impute d'abord sur ce qui reste dû des documents corrigés */
  let reste = a.ttc;
  for (const id of docs) { const x = M.docs.find(y => y.id === id), e = etatFact(M, x); const m = Math.min(e.reste, reste); if (m > 0) { a.al.push({ f: id, m }); reste -= m; } }
  if (cl != null) for (const x of M.docs.filter(y => y.cl === cl && y.st === 'emise' && !docs.includes(y.id)).sort((p, q) => p.at.localeCompare(q.at))) { const e = etatFact(M, x), m = Math.min(e.reste, reste); if (m > 0) { a.al.push({ f: x.id, m }); reste -= m; } }
  L.forEach(l => { const p = M.produits.find(y => y.id === l.k); if (p && p.suivi) p.stock += l.q; });
  occRendus(ctxEtab().d, M, L);
  M.avoirs.push(a); delete M.br['avoir:new']; journalEtab(M, 'Avoir émis', qui().n, a.num, enEuros(a.ttc));
  go(JSON.parse(RM('avoirs', { x: a.id }))); fiNotify('L’avoir ' + esc(a.num) + ' est émis' + (a.bon ? ' : son numéro sert de bon d’avoir.' : '.'));
});
function pgAvoir(d, g, D, M, r) {
  if (r.x === 'new') return pgAvoirForm(d, g, D, M, r);
  const a = M.avoirs.find(y => y.id === r.x); if (!a) return pageIntrouvable();
  const dispo = a.ttc - a.al.reduce((s, x) => s + x.m, 0);
  let h = fiSec('Avoir', fiIl([['Numéro', esc(a.num)], ['Documents crédités', a.docs.map(id => lienM(esc(numDoc(M, id)), 'factures', { x: id })).join(', ')], ['Émis le', fd(a.at)], ['Émis par', esc(a.par)], ['Motif', esc(a.motif)], ['Client', esc(nomClient(M, a.cl))]], 2))
    + fiSec('Lignes', lignesLecture(a.L)) + fiSec('Totaux', fiIl([['Total HT', enEuros(a.ht)], ['Total TVA', enEuros(a.tva)], ['Total TTC', '<b>' + enEuros(a.ttc) + '</b>'], [a.bon ? 'Reste sur le bon d’avoir' : 'Crédit non imputé', enEuros(dispo)]], 2));
  h += fiSec('Crédit appliqué', a.al.length ? fiTable({ rows: a.al, foot: false, cols: [{ h: 'Nature', k: () => 'Imputation' }, { h: 'Document', k: x => lienM(esc(numDoc(M, x.f)), 'factures', { x: x.f }) }, { h: 'Montant crédité', c: 'r', k: x => enEuros(x.m) }] }) : `<p class="pg-gris">${a.bon ? 'Le bon d’avoir n’a pas encore servi : son numéro règle une prochaine vente à la caisse.' : 'Aucune imputation.'}</p>`);
  return fiPage('Avoir ' + esc(a.num), h, { bc: [['Avoirs', JSON.parse(RM('avoirs'))], [a.num, null]], acts: fiBtn('Télécharger le PDF', 'pdf', {}, { c: 'gray', icon: 'download' }) + (a.cl ? fiBtn('Envoyer par e-mail', 'pdf', {}, { c: 'gray', icon: 'send' }) : '') });
}

/* ------------------------------------------------------------------ paiements (PaiementResource) */
function pgPaiementForm(d, g, D, M, r) {
  if (!D.vente) return fi403();
  const B = brouillonDe(M, 'pay:new'), clients = M.clients.filter(c => !c.arch && c.type === 'pro'), fs = B.cl ? M.docs.filter(x => x.cl === B.cl && x.st === 'emise' && etatFact(M, x).reste > 0) : [];
  B.al = B.al || {};
  const tot = Object.values(B.al).reduce((s, v) => s + (lireEuros(v) || 0), 0), m = lireEuros(B.m || '') || 0;
  const body = fiSec('Paiement', fx.grid(2, `<label class="fi-fld"><span class="lb">Client<sup>*</sup></span><span class="fi-in"><select name="cl" data-c="pcl" required><option value="">Choisir</option>${clients.map(c => `<option value="${c.id}"${B.cl === c.id ? ' selected' : ''}>${esc(c.nom)}</option>`).join('')}</select></span></label>`, fx.sel('mode', 'Mode de paiement', Object.entries(MODES_PAIEMENT).map(([k, [l]]) => [k, l]), { val: B.mode || 'virement', req: 1 }), `<label class="fi-fld"><span class="lb">Montant reçu<sup>*</sup></span><span class="fi-in"><input name="m" inputmode="decimal" value="${esc(B.m || '')}" data-c="pm"><span class="sfx">€</span></span></label>`, fx.text('ref', 'Référence', { max: 100 }), fx.text('recu', 'Reçu le', { type: 'date', val: TODAY, maxd: TODAY }), fx.ta('notes', 'Notes')))
    + fiSec('Imputation', fs.length ? `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Facture</th><th>Échéance</th><th class="r">Restant dû</th><th class="r">Montant imputé</th></tr></thead><tbody>${fs.map(x => `<tr><td>${esc(x.num)}</td><td>${fd(x.ech)}</td><td class="r">${enEuros(etatFact(M, x).reste)}</td><td class="r"><span class="fi-in pg-num"><input inputmode="decimal" value="${esc(B.al[x.id] || '')}" data-c="pal" data-f="${x.id}" aria-label="Montant imputé sur ${esc(x.num)}"><span class="sfx">€</span></span></td></tr>`).join('')}</tbody></table></div><p class="pg-mt">Reste à imputer : <b>${enEuros(m - tot)}</b></p>` : `<p class="pg-gris">${B.cl ? 'Ce client n’a aucune facture à encaisser.' : 'Choisissez le client.'}</p>`, { d: 'Répartissez ce paiement sur une ou plusieurs factures du client : le montant reçu est égal au total imputé.' });
  return fiPage('Nouveau paiement', `<form data-f="pnew" class="fi-form pg-stack" novalidate>${body}<div class="pg-btns">${fiBtn('Créer', '', {}, { submit: 1 })}${fiBtn('Annuler', 'go', { r: RM('paiements') }, { c: 'gray' })}</div></form>`, { bc: [['Paiements', JSON.parse(RM('paiements'))], ['Créer', null]] });
}
const majPay = fn => el => { const { M } = ctxEtab(), B = brouillonDe(M, 'pay:new'); if (el.form && el.form.mode) B.mode = el.form.mode.value; fn(B, el); render(); };
CH.pcl = ecrit('transition.md', majPay((B, el) => { B.cl = el.value; B.al = {}; }));
CH.pm = ecrit('transition.md', majPay((B, el) => { B.m = el.value; }));
CH.pal = ecrit('transition.md', majPay((B, el) => { B.al = B.al || {}; B.al[el.dataset.f] = el.value; }));
F.pnew = ecrit('transition.md', f => {
  const { M } = ctxEtab(), B = brouillonDe(M, 'pay:new'), m = lireEuros(fval(f, 'm')) || 0;
  if (!B.cl) return fiRefuse('Choisissez le client.');
  if (m <= 0) return fiRefuse('Saisissez le montant reçu.');
  const al = Object.entries(B.al || {}).map(([k, v]) => ({ f: k, m: lireEuros(v) || 0 })).filter(a => a.m > 0);
  for (const a of al) { const x = M.docs.find(y => y.id === a.f); if (a.m > etatFact(M, x).reste) return fiRefuse('Un montant imputé dépasse le restant dû de ' + x.num + '.'); }
  const tot = al.reduce((s, a) => s + a.m, 0);
  if (tot !== m) return fiRefuse('Le montant reçu doit égaler le total imputé : reste ' + enEuros(m - tot) + ' à imputer.');
  M.pays.push({ id: 'pa' + uid('n'), at: fval(f, 'recu') || TODAY, cl: B.cl, mode: fval(f, 'mode'), m, ref: fval(f, 'ref'), par: qui().n, al, cp: null });
  delete M.br['pay:new']; go(JSON.parse(RM('paiements'))); fiNotify('Paiement enregistré');
});
function pgPaiement(d, g, D, M, r) {
  if (r.x === 'new') return pgPaiementForm(d, g, D, M, r);
  const p = M.pays.find(y => y.id === r.x); if (!p) return pageIntrouvable();
  const cp = M.pays.find(q => q.cp === p.id), orig = p.cp ? M.pays.find(q => q.id === p.cp) : null;
  const h = fiSec('Paiement', fiIl([['Reçu le', fd(p.at)], ['Client', esc(nomClient(M, p.cl))], ['Mode', MODES_PAIEMENT[p.mode][0]], ['Montant', enEuros(p.m)], ['Référence', p.ref ? esc(p.ref) : null], ['Enregistré par', esc(p.par)], ['Correction', cp ? 'Contre-passé le ' + fd(cp.at) + ' : ' + esc(cp.motif || '') : orig ? 'Contre-passe le paiement du ' + fd(orig.at) : null]], 2))
    + fiSec('Documents réglés', fiTable({ rows: p.al, foot: false, cols: [{ h: 'Document', k: a => lienM(esc(numDoc(M, a.f)), 'factures', { x: a.f }) }, { h: 'Montant imputé', c: 'r', k: a => enEuros(a.m) }] }));
  return fiPage('Paiement du ' + fd(p.at), h, { bc: [['Paiements', JSON.parse(RM('paiements'))], [fd(p.at), null]], acts: !p.cp && !cp && D.contre ? fiBtn('Contre-passer', 'pacp', { id: p.id }, { c: 'danger' }) : '' });
}
A.pacp = affichage(ds => fiModal({ f: 'pacp', h: 'Contre-passer', hid: { id: ds.id }, submit: 'Contre-passer', sc: 'danger', body: `<p class="fi-desc">Un paiement saisi par erreur se corrige par une contre-passation (un paiement opposé, lié à l’original et signé), puis par le bon paiement, qu’enregistre un compte autorisé à vendre. Le crédit d’avoir disponible du client s’impute aussitôt sur ce qui redevient dû.</p>${fx.ta('motif', 'Motif', { req: 1 })}` }));
F.pacp = ecrit('transition.md', f => {
  const { M } = ctxEtab(), p = M.pays.find(y => y.id === fval(f, 'id')), motif = fval(f, 'motif');
  if (!motif) return fiRefuse('Saisissez le motif.');
  if (M.pays.some(q => q.cp === p.id)) return fiRefuse('Ce paiement est déjà contre-passé.');
  M.pays.push({ id: 'pa' + uid('n'), at: TODAY, cl: p.cl, mode: p.mode, m: -p.m, ref: 'Contre-passation', par: qui().n, al: p.al.map(a => ({ f: a.f, m: -a.m })), cp: p.id, motif });
  journalEtab(M, 'Contre-passation d’un paiement', qui().n, p.al.map(a => numDoc(M, a.f)).join(', '), enEuros(p.m));
  closeModal(); render(); fiNotify('Le paiement est contre-passé : enregistrez le bon paiement.');
});
