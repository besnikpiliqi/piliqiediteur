'use strict';
/* ==================================================================
   « VENTES ET ACHATS » : LES PIÈCES DU MOIS EN UN CLIC (ZIP)
   - dans la vue « Journaux », à côté de « Exporter (CSV) », un bouton
     enregistre en un seul fichier ZIP les documents du mois : les factures
     (journal des ventes), les factures d'achat (journal des achats) ou les
     avoirs (journal des avoirs), de l’établissement choisi ou de tous les établissements
     ouverts au cabinet ;
   - les fichiers viennent de la société, jamais de l'écran du cabinet :
     une facture ou un avoir est le PDF que l’établissement émet (modèle M6-b,
     le même que son bouton « Télécharger le PDF ») ; une facture d'achat ou
     un avoir fournisseur est le fichier du fournisseur que l’établissement a
     joint, ou la facture électronique reçue ; une pièce manquante n'est pas
     dans le ZIP et « sommaire.csv » la signale ;
   - le ZIP contient aussi « sommaire.csv » : une ligne par pièce ;
   - il suit l'autorisation « Documents : télécharger les documents par
     période (ZIP ou CSV) », jamais accordée par défaut : sans elle, le
     bouton reste visible, avec un cadenas, et dit pourquoi au clic ;
   - chaque téléchargement s'inscrit au journal d'audit du client, au nom
     du compte du cabinet ;
   - aucun outil extérieur : le PDF et le ZIP s'écrivent ici.
   ================================================================== */

/* ------------------------------------------------------------------ le ZIP (méthode « stockée », sans compression : les PDF le sont déjà peu) */
const CRC_TABLE = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; }
  return t;
})();
function crc32(u8) {
  let c = 0xFFFFFFFF;
  for (let i = 0; i < u8.length; i++) c = CRC_TABLE[(c ^ u8[i]) & 0xFF] ^ (c >>> 8);
  return (c ^ 0xFFFFFFFF) >>> 0;
}
/* fichiers : [{ nom, data: Uint8Array }] ; quand : « AAAA-MM-JJTHH:MM », l'heure inscrite sur chaque fichier */
function zipStocke(fichiers, quand) {
  const enc = new TextEncoder();
  const an = Number(quand.slice(0, 4)), mo = Number(quand.slice(5, 7)), jo = Number(quand.slice(8, 10)), h = Number(quand.slice(11, 13)) || 0, mi = Number(quand.slice(14, 16)) || 0;
  const heureDos = (h << 11) | (mi << 5), jourDos = ((an - 1980) << 9) | (mo << 5) | jo;
  const locaux = [], centraux = [];
  let pos = 0;
  for (const f of fichiers) {
    const nom = enc.encode(f.nom), data = f.data, crc = crc32(data);
    const lh = new DataView(new ArrayBuffer(30));
    lh.setUint32(0, 0x04034b50, true); lh.setUint16(4, 20, true); lh.setUint16(6, 0x0800, true); lh.setUint16(8, 0, true);
    lh.setUint16(10, heureDos, true); lh.setUint16(12, jourDos, true); lh.setUint32(14, crc, true);
    lh.setUint32(18, data.length, true); lh.setUint32(22, data.length, true); lh.setUint16(26, nom.length, true); lh.setUint16(28, 0, true);
    const ch = new DataView(new ArrayBuffer(46));
    ch.setUint32(0, 0x02014b50, true); ch.setUint16(4, 20, true); ch.setUint16(6, 20, true); ch.setUint16(8, 0x0800, true); ch.setUint16(10, 0, true);
    ch.setUint16(12, heureDos, true); ch.setUint16(14, jourDos, true); ch.setUint32(16, crc, true);
    ch.setUint32(20, data.length, true); ch.setUint32(24, data.length, true); ch.setUint16(28, nom.length, true);
    ch.setUint16(30, 0, true); ch.setUint16(32, 0, true); ch.setUint16(34, 0, true); ch.setUint16(36, 0, true); ch.setUint32(38, 0, true); ch.setUint32(42, pos, true);
    locaux.push(new Uint8Array(lh.buffer), nom, data);
    centraux.push(new Uint8Array(ch.buffer), nom);
    pos += 30 + nom.length + data.length;
  }
  const tailleCentrale = centraux.reduce((s, x) => s + x.length, 0);
  const fin = new DataView(new ArrayBuffer(22));
  fin.setUint32(0, 0x06054b50, true); fin.setUint16(4, 0, true); fin.setUint16(6, 0, true);
  fin.setUint16(8, fichiers.length, true); fin.setUint16(10, fichiers.length, true);
  fin.setUint32(12, tailleCentrale, true); fin.setUint32(16, pos, true); fin.setUint16(20, 0, true);
  const parts = [...locaux, ...centraux, new Uint8Array(fin.buffer)], out = new Uint8Array(parts.reduce((s, x) => s + x.length, 0));
  let o = 0;
  for (const p of parts) { out.set(p, o); o += p.length; }
  return out;
}

/* ------------------------------------------------------------------ le PDF (A4, polices Helvetica de base, codage WinAnsi) */
const WINANSI = { '€': 0x80, '‚': 0x82, '„': 0x84, '…': 0x85, 'Œ': 0x8C, '‘': 0x91, '’': 0x92, '“': 0x93, '”': 0x94, '•': 0x95, '–': 0x96, '—': 0x97, 'œ': 0x9C, 'Ÿ': 0x9F, ' ': 0xA0, ' ': 0x20, ' ': 0x20 };
function pdfTexte(s) {
  let o = '';
  for (const ch of String(s == null ? '' : s)) {
    let c = ch.codePointAt(0);
    if (WINANSI[ch] != null) c = WINANSI[ch];
    else if (c > 255 || (c > 126 && c < 160)) c = 63;
    if (c === 40 || c === 41 || c === 92) o += '\\' + String.fromCharCode(c);
    else if (c < 32 || c > 126) o += '\\' + c.toString(8).padStart(3, '0');
    else o += String.fromCharCode(c);
  }
  return o;
}
/* largeur d'un montant ou d'un taux en Helvetica (chiffres, espaces, virgule, signe, %, €), pour l'aligner à droite */
const LARGEURS_PDF = { ' ': 278, ' ': 278, ' ': 278, ',': 278, '.': 278, '-': 333, '%': 889, '€': 556 };
const largeurPdf = (s, taille) => [...String(s)].reduce((w, ch) => w + (LARGEURS_PDF[ch] != null ? LARGEURS_PDF[ch] : 556), 0) * taille / 1000;
/* un texte plus long que la place se coupe et finit par « … » (une lettre vaut en moyenne la moitié de la taille) */
const couperPdf = (s, place, taille) => { const t = String(s == null ? '' : s), max = Math.max(4, Math.floor(place / (taille * 0.5))); return t.length > max ? t.slice(0, max - 1) + '…' : t; };
function nouveauPdf() {
  const pages = [];
  let ops = null;
  return {
    page() { ops = []; pages.push(ops); },
    nb() { return pages.length; },
    aller(i) { ops = pages[i]; },
    texte(x, y, s, o = {}) {
      const t = o.taille || 10, xx = o.droite ? x - largeurPdf(s, t) : x;
      ops.push(`BT /${o.gras ? 'F2' : 'F1'} ${t} Tf ${o.gris ? '0.42 0.45 0.50' : '0.07 0.09 0.15'} rg ${xx.toFixed(2)} ${y.toFixed(2)} Td (${pdfTexte(s)}) Tj ET`);
    },
    trait(x1, y1, x2, y2, o = {}) { ops.push(`${o.clair ? '0.86 0.88 0.91' : '0.55 0.58 0.63'} RG ${o.ep || 0.6} w ${x1} ${y1} m ${x2} ${y2} l S`); },
    fond(x, y, w, h) { ops.push(`0.95 0.96 0.97 rg ${x} ${y} ${w} ${h} re f`); },
    cadre(x, y, w, h) { ops.push(`0.86 0.88 0.91 RG 0.6 w ${x} ${y} ${w} ${h} re S`); },
    octets(titre) {
      const objs = [];
      objs[1] = '<< /Type /Catalog /Pages 2 0 R >>';
      objs[2] = `<< /Type /Pages /Kids [${pages.map((_, i) => `${6 + 2 * i} 0 R`).join(' ')}] /Count ${pages.length} >>`;
      objs[3] = '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>';
      objs[4] = '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>';
      objs[5] = `<< /Title (${pdfTexte(titre)}) /Producer (PILIQI, maquette) >>`;
      pages.forEach((P, i) => {
        const c = P.join('\n');
        objs[6 + 2 * i] = `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents ${7 + 2 * i} 0 R >>`;
        objs[7 + 2 * i] = `<< /Length ${c.length} >>\nstream\n${c}\nendstream`;
      });
      let out = '%PDF-1.4\n%âãÏÓ\n';
      const offs = [];
      for (let i = 1; i < objs.length; i++) { offs[i] = out.length; out += `${i} 0 obj\n${objs[i]}\nendobj\n`; }
      const xref = out.length;
      out += `xref\n0 ${objs.length}\n0000000000 65535 f \n` + offs.slice(1).map(o => String(o).padStart(10, '0') + ' 00000 n \n').join('');
      out += `trailer\n<< /Size ${objs.length} /Root 1 0 R /Info 5 0 R >>\nstartxref\n${xref}\n%%EOF\n`;
      const u8 = new Uint8Array(out.length);
      for (let i = 0; i < out.length; i++) u8[i] = out.charCodeAt(i) & 255;
      return u8;
    },
  };
}

/* ------------------------------------------------------------------ outils de mise en page des documents */
const enLignesPdf = (s, place, taille) => {
  const max = Math.max(8, Math.floor(place / (taille * 0.5))), mots = String(s == null ? '' : s).split(/\s+/).filter(Boolean), out = [];
  let l = '';
  for (const m of mots) { if (!l) l = m; else if ((l + ' ' + m).length <= max) l += ' ' + m; else { out.push(l); l = m; } }
  if (l) out.push(l);
  return out.length ? out : [''];
};
const siretLisible = s => String(s || '').replace(/^(\d{3})(\d{3})(\d{3})(\d{5})$/, '$1 $2 $3 $4');
const adresseDe = o => [o.adr, [o.cp, o.ville].filter(Boolean).join(' ')].filter(Boolean).join(', ');
const puHtExact = l => (l.pu / 100 / (1 + l.t / 100)).toFixed(6).replace('.', ',') + ' €';
/* le pied de chaque page, écrit une fois toutes les pages connues : « Page x sur y » */
function piedsPdf(P, lignes, fin) {
  const n = P.nb();
  for (let i = 0; i < n; i++) {
    P.aller(i);
    P.trait(50, 122, 545, 122, { clair: 1 });
    let y = 110;
    lignes.forEach((l, k) => enLignesPdf(l, 495, 7.5).forEach(m => { P.texte(50, y, m, { taille: 7.5, gras: k === 0, gris: k > 0 }); y -= 9.5; }));
    P.texte(50, 26, fin, { taille: 7, gris: 1 });
    P.texte(545, 26, 'Page ' + (i + 1) + ' sur ' + n, { taille: 7.5, droite: 1 });
  }
}

/* ------------------------------------------------------------------ le PDF que la société émet : facture, ticket ou avoir (modèle M6-b ; P1 pour un particulier) */
function pdfDeLaVente(d, g, x, avoir) {
  const M = etabData(d, g), f = etabFiche(d, g), I = identite(d), FI = fiscal(d), siren = sirenBrut(d);
  const cl = x.cl == null ? null : M.clients.find(c => c.id === x.cl) || null, pro = !!(cl && cl.type === 'pro');
  const ticket = !avoir && x.ty === 'ticket', titre = avoir ? 'AVOIR' : ticket ? 'TICKET' : 'FACTURE';
  const P = nouveauPdf(), HAUT = 800, BAS = 140;
  P.page();
  /* l'en-tête : l’établissement qui vend, puis le document */
  let y = HAUT;
  P.texte(50, y, couperPdf(f.nom, 290, 14), { taille: 14, gras: 1 });
  P.texte(50, y - 16, couperPdf(adresseDe(f), 290, 9), { taille: 9 });
  P.texte(50, y - 28, 'SIRET ' + siretLisible(f.siret), { taille: 9, gris: 1 });
  if (f.email) P.texte(50, y - 40, couperPdf(f.email, 290, 9), { taille: 9, gris: 1 });
  P.texte(370, y, titre, { taille: 17, gras: 1 });
  let yd = y - 18;
  const ligneDoc = (lab, val) => { P.texte(370, yd, lab, { taille: 9, gris: 1 }); P.texte(450, yd, couperPdf(val, 95, 9), { taille: 9 }); yd -= 13; };
  ligneDoc('N°', x.num);
  ligneDoc(avoir ? 'Émis le' : 'Émis' + (ticket ? '' : 'e') + ' le', fd(x.at));
  /* les règlements reçus à l'émission, le crédit d'avoir imputé et le restant dû à l'émission */
  const regl = avoir ? [] : M.pays.filter(p => !p.cp && p.at === x.at && (p.al || []).some(a => a.f === x.id)).map(p => ({ at: p.at, mode: (MODES_PAIEMENT[p.mode] || [p.mode])[0], ref: p.ref || '', m: p.al.find(a => a.f === x.id).m }));
  const credit = avoir ? 0 : M.avoirs.filter(a => a.at === x.at).reduce((s, a) => s + (a.al || []).filter(z => z.f === x.id).reduce((t, z) => t + z.m, 0), 0);
  const reste = Math.max(0, x.ttc - regl.reduce((s, r) => s + r.m, 0) - credit);
  if (!avoir && !ticket && x.ech && (pro || reste > 0)) ligneDoc('Échéance', fd(x.ech));
  /* deux blocs : le client, puis les conditions */
  y = Math.min(y - 60, yd - 10);
  const hb = 64;
  P.cadre(50, y - hb, 240, hb + 12); P.cadre(305, y - hb, 240, hb + 12);
  P.texte(60, y, 'Client', { taille: 8, gras: 1, gris: 1 });
  if (cl) {
    P.texte(60, y - 14, couperPdf(cl.nom, 220, 10), { taille: 10, gras: 1 });
    enLignesPdf(adresseDe(cl), 220, 8.5).slice(0, 2).forEach((l, i) => P.texte(60, y - 27 - i * 11, l, { taille: 8.5 }));
    const ids = [cl.siret ? 'SIRET ' + siretLisible(cl.siret) : cl.siren ? 'SIREN ' + cl.siren : '', cl.numtva ? 'TVA ' + cl.numtva : ''].filter(Boolean).join(' · ');
    if (pro && ids) P.texte(60, y - 51, couperPdf(ids, 220, 8), { taille: 8, gris: 1 });
  } else P.texte(60, y - 14, 'Client comptoir', { taille: 10, gras: 1 });
  P.texte(315, y, 'Conditions', { taille: 8, gras: 1, gris: 1 });
  const cond = avoir
    ? ['Documents rectifiés : ' + (x.docs || []).map(id => numDoc(M, id)).join(', '), 'Motif : ' + (x.motif || '—'), x.bon ? 'Bon d’avoir : à utiliser sur une prochaine vente.' : 'Crédit imputé sur les sommes dues par le client.']
    : [reste > 0 ? 'Règlement au plus tard le ' + fd(x.ech) : 'Réglé à l’émission', cl && cl.mode && MODES_PAIEMENT[cl.mode] ? 'Mode de règlement habituel : ' + MODES_PAIEMENT[cl.mode][0].toLowerCase() : '', 'Nature de l’opération : vente en France'].filter(Boolean);
  cond.flatMap(l => enLignesPdf(l, 222, 8.5)).slice(0, 5).forEach((l, i) => P.texte(315, y - 14 - i * 12, l, { taille: 8.5 }));
  y -= hb + 30;
  /* le détail : M6-b (hors taxe) pour un professionnel, P1 (TTC) pour un particulier ou le client comptoir */
  P.texte(50, y, 'Détail des articles et prestations', { taille: 10, gras: 1 }); y -= 18;
  const COL = pro ? ['Réf.', 'Article', 'Qté', 'PU HT', 'Remise', 'TVA', 'Total HT'] : ['Réf.', 'Article', 'Qté', 'PU TTC', 'Remise', 'TVA', 'Total TTC'];
  const X = [56, 130, 330, 395, 440, 482, 539];
  const enTete = () => { P.fond(50, y - 6, 495, 20); COL.forEach((c, i) => P.texte(X[i], y, c, { taille: 8.5, gras: 1, droite: i >= 2 })); y -= 22; };
  enTete();
  for (const l of x.L || []) {
    const c = calcLigne(l), art = enLignesPdf(l.nom, 185, 9), service = !l.ref || l.ref === 'Service' || String(l.k || '').startsWith('s');
    const h = art.length * 11 + (pro ? 10 : 0) + 6;
    if (y - h < BAS) { P.page(); y = HAUT; enTete(); }
    P.texte(X[0], y, service ? 'Service' : l.ref, { taille: 8.5, gris: service });
    art.forEach((a, i) => P.texte(X[1], y - i * 11, a, { taille: 9 }));
    if (pro) P.texte(X[1], y - art.length * 11, 'PU HT exact : ' + puHtExact(l), { taille: 7, gris: 1 });
    P.texte(X[2], y, String(l.q), { taille: 9, droite: 1 });
    P.texte(X[3], y, enEuros(pro ? puHt(l) : l.pu), { taille: 9, droite: 1 });
    P.texte(X[4], y, l.rem ? String(l.rem).replace('.', ',') + ' %' : '—', { taille: 9, droite: 1 });
    P.texte(X[5], y, estMarge(M, l) ? 'Marge' : tauxTxt(l.t), { taille: 9, droite: 1 });
    P.texte(X[6], y, enEuros(pro ? c.ht : c.ttc), { taille: 9, droite: 1 });
    y -= h; P.trait(50, y + 8, 545, y + 8, { clair: 1, ep: 0.5 });
  }
  /* la note de calcul */
  const note = 'Pour chaque ligne, la TVA est le TTC × taux ÷ (1 + taux), arrondie une fois au centime, et le HT le TTC moins cette TVA ; un centime peut être ajusté sur une ligne pour que la TVA de chaque taux soit celle de son TTC total.'
    + (pro ? ' Le PU HT est celui d’un article : la quantité × ce prix peut différer de quelques centimes du total HT de la ligne, calculé sur toute la quantité. Le PU HT exact écrit sous chaque article est celui de la facture électronique.' : '');
  const lignesNote = enLignesPdf(note, 495, 7.5);
  if (y - lignesNote.length * 9 - 120 < BAS) { P.page(); y = HAUT; }
  y -= 4; lignesNote.forEach(l => { P.texte(50, y, l, { taille: 7.5, gris: 1 }); y -= 9; });
  /* en bas : à gauche le récapitulatif par taux et les règlements, à droite les totaux */
  y -= 10;
  const yb = y;
  P.texte(50, y, 'Taux', { taille: 8.5, gras: 1 }); P.texte(160, y, 'Base HT', { taille: 8.5, gras: 1, droite: 1 }); P.texte(220, y, 'TVA', { taille: 8.5, gras: 1, droite: 1 }); P.texte(285, y, 'TTC', { taille: 8.5, gras: 1, droite: 1 });
  y -= 13;
  const occasion = (x.L || []).some(l => estMarge(M, l));
  calcDoc(x.L || []).taux.forEach(T => { P.texte(50, y, T.t === 0 && occasion ? 'Marge' : tauxTxt(T.t), { taille: 8.5 }); P.texte(160, y, enEuros(T.ht), { taille: 8.5, droite: 1 }); P.texte(220, y, enEuros(T.tva), { taille: 8.5, droite: 1 }); P.texte(285, y, enEuros(T.ttc), { taille: 8.5, droite: 1 }); y -= 12; });
  if (regl.length || credit) {
    y -= 6; P.texte(50, y, 'Règlements reçus à l’émission', { taille: 8.5, gras: 1 }); y -= 12;
    regl.forEach(r => { P.texte(50, y, couperPdf(fd(r.at) + ' · ' + r.mode + (r.ref ? ' · ' + r.ref : ''), 180, 8.5), { taille: 8.5 }); P.texte(285, y, enEuros(r.m), { taille: 8.5, droite: 1 }); y -= 12; });
    if (credit) { P.texte(50, y, 'Crédit d’avoir imputé', { taille: 8.5 }); P.texte(285, y, enEuros(credit), { taille: 8.5, droite: 1 }); y -= 12; }
    P.texte(50, y, 'Restant dû à l’émission', { taille: 8.5, gras: 1 }); P.texte(285, y, enEuros(reste), { taille: 8.5, gras: 1, droite: 1 }); y -= 12;
  }
  let yt = yb;
  P.texte(380, yt, 'Total HT', { taille: 9.5 }); P.texte(539, yt, enEuros(x.ht), { taille: 9.5, droite: 1 }); yt -= 15;
  P.texte(380, yt, 'Total TVA', { taille: 9.5 }); P.texte(539, yt, enEuros(x.tva), { taille: 9.5, droite: 1 }); yt -= 9;
  P.trait(380, yt, 545, yt); yt -= 15;
  P.texte(380, yt, avoir ? 'Total de l’avoir' : 'Net à payer', { taille: 11, gras: 1 }); P.texte(539, yt, enEuros(x.ttc), { taille: 11, gras: 1, droite: 1 });
  /* le pied : l'identité de la société et les mentions */
  const forme = (FORMES.find(z => z[0] === I.forme) || [, ''])[1], ei = I.forme === 'ei';
  const ident = (I.rs || rsClient(d)) + (ei && !/\bEI\b/.test(I.rs) ? ' EI' : '') + (ei ? '' : ' · ' + (forme === 'Autre forme' ? I.autre : forme) + (I.cap ? ' au capital ' + (I.capv ? 'variable ' : '') + 'de ' + String(I.cap).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' €' : '')) + ' · SIREN ' + siren + (I.imm ? ' · ' + I.imm : '') + (I.tva ? ' · TVA ' + I.tva : '');
  const siege = adresseDe(I) && adresseDe(I) !== adresseDe(f) ? (ei ? 'Adresse de l’entreprise : ' : 'Siège : ') + adresseDe(I) : '';
  const biens = (x.L || []).some(l => l.ref && l.ref !== 'Service' && !String(l.k || '').startsWith('s')), services = (x.L || []).some(l => !l.ref || l.ref === 'Service' || String(l.k || '').startsWith('s'));
  const categorie = 'Catégorie de l’opération : ' + (biens && services ? 'livraison de biens et prestation de services' : services ? 'prestation de services' : 'livraison de biens') + (FI.debits ? ' · option pour le paiement de la TVA d’après les débits' : '');
  const mentions = avoir ? '' : pro ? 'Pénalités de retard : trois fois le taux d’intérêt légal. Indemnité forfaitaire pour frais de recouvrement : 40 €. Pas d’escompte pour paiement anticipé.' : 'Pas d’escompte pour paiement anticipé.';
  const assurance = I.ass ? 'Assurance professionnelle : ' + I.ass + (I.assAdr ? ', ' + I.assAdr : '') + (I.ctr ? ' · contrat ' + I.ctr : '') + (I.couv ? ' · ' + I.couv : '') : '';
  piedsPdf(P, [ident, siege, categorie, occasion ? 'Régime particulier – Biens d’occasion : la TVA porte sur la marge et n’est pas indiquée sur la facture.' : '', mentions, assurance].filter(Boolean), 'Maquette PILIQI · données fictives · document émis par l’établissement ' + nomCourtEtab(d, g));
  return P.octets(titre.charAt(0) + titre.slice(1).toLowerCase() + ' ' + x.num);
}

/* ------------------------------------------------------------------ le fichier du fournisseur : sa facture ou sa note d'avoir, telle que l’établissement l'a jointe ou reçue */
function pdfDuFournisseur(d, g, x, avf) {
  const M = etabData(d, g), f = etabFiche(d, g), I = identite(d);
  const achat = avf ? M.achats.find(a => a.id === x.achat) || {} : x, four = M.fours.find(z => z.id === achat.four) || { nom: 'Fournisseur' };
  const P = nouveauPdf(), HAUT = 800, BAS = 140, titre = avf ? 'AVOIR' : 'FACTURE';
  P.page();
  let y = HAUT;
  P.texte(50, y, couperPdf(four.nom, 290, 14), { taille: 14, gras: 1 });
  if (four.ville) P.texte(50, y - 16, couperPdf(four.ville, 290, 9), { taille: 9 });
  if (four.siret) P.texte(50, y - 28, 'SIRET ' + siretLisible(four.siret), { taille: 9, gris: 1 });
  if (four.tva) P.texte(50, y - 40, 'TVA ' + four.tva, { taille: 9, gris: 1 });
  P.texte(370, y, titre, { taille: 17, gras: 1 });
  let yd = y - 18;
  const ligneDoc = (lab, val) => { P.texte(370, yd, lab, { taille: 9, gris: 1 }); P.texte(450, yd, couperPdf(val, 95, 9), { taille: 9 }); yd -= 13; };
  ligneDoc('N°', x.numF || '—');
  ligneDoc('Date', fd(avf ? x.at : x.date));
  if (avf) ligneDoc('Sur facture', achat.numF || '—');
  y = Math.min(y - 60, yd - 10);
  P.cadre(50, y - 52, 495, 64);
  P.texte(60, y, avf ? 'Avoir à' : 'Facturé à', { taille: 8, gras: 1, gris: 1 });
  P.texte(60, y - 14, couperPdf(I.rs || rsClient(d), 300, 10), { taille: 10, gras: 1 });
  P.texte(60, y - 27, couperPdf('Livré à : ' + f.nom + ', ' + adresseDe(f), 470, 8.5), { taille: 8.5 });
  if (I.tva) P.texte(60, y - 39, 'TVA ' + I.tva, { taille: 8, gris: 1 });
  y -= 80;
  const COL = ['Réf.', 'Désignation', 'Qté', 'PU HT', 'Remise', 'TVA', 'Total HT'], X = [56, 130, 330, 395, 440, 482, 539];
  const enTete = () => { P.fond(50, y - 6, 495, 20); COL.forEach((c, i) => P.texte(X[i], y, c, { taille: 8.5, gras: 1, droite: i >= 2 })); y -= 22; };
  enTete();
  const parTaux = {};
  for (const l of x.L || []) {
    const ht = Math.round(l.q * l.puHt * (1 - (l.rem || 0) / 100)), art = enLignesPdf(l.nom, 185, 9), h = art.length * 11 + 6;
    (parTaux[l.t] = parTaux[l.t] || { t: l.t, ht: 0 }).ht += ht;
    if (y - h < BAS) { P.page(); y = HAUT; enTete(); }
    P.texte(X[0], y, l.ref || '', { taille: 8.5 });
    art.forEach((a, i) => P.texte(X[1], y - i * 11, a, { taille: 9 }));
    P.texte(X[2], y, String(l.q), { taille: 9, droite: 1 });
    P.texte(X[3], y, enEuros(l.puHt), { taille: 9, droite: 1 });
    P.texte(X[4], y, l.rem ? String(l.rem).replace('.', ',') + ' %' : '—', { taille: 9, droite: 1 });
    P.texte(X[5], y, tauxTxt(l.t), { taille: 9, droite: 1 });
    P.texte(X[6], y, enEuros(ht), { taille: 9, droite: 1 });
    y -= h; P.trait(50, y + 8, 545, y + 8, { clair: 1, ep: 0.5 });
  }
  /* la TVA de chaque taux : celle qu'écrit le fournisseur, qui fait foi ; le total de sa pièce */
  const T = Object.values(parTaux).sort((a, b) => b.t - a.t);
  let reste = x.tva;
  T.forEach((t, i) => { t.tva = i === T.length - 1 ? reste : Math.round(t.ht * t.t / 100); reste -= t.tva; });
  if (y - 90 < BAS) { P.page(); y = HAUT; }
  y -= 10;
  const yb = y;
  P.texte(50, y, 'Taux', { taille: 8.5, gras: 1 }); P.texte(160, y, 'Base HT', { taille: 8.5, gras: 1, droite: 1 }); P.texte(220, y, 'TVA', { taille: 8.5, gras: 1, droite: 1 });
  y -= 13;
  T.forEach(t => { P.texte(50, y, tauxTxt(t.t), { taille: 8.5 }); P.texte(160, y, enEuros(t.ht), { taille: 8.5, droite: 1 }); P.texte(220, y, enEuros(t.tva), { taille: 8.5, droite: 1 }); y -= 12; });
  if (avf && x.motif) { y -= 6; P.texte(50, y, couperPdf('Motif : ' + x.motif, 300, 8.5), { taille: 8.5, gris: 1 }); }
  let yt = yb;
  P.texte(380, yt, 'Total HT', { taille: 9.5 }); P.texte(539, yt, enEuros(x.ht), { taille: 9.5, droite: 1 }); yt -= 15;
  P.texte(380, yt, 'Total TVA', { taille: 9.5 }); P.texte(539, yt, enEuros(x.tva), { taille: 9.5, droite: 1 }); yt -= 9;
  P.trait(380, yt, 545, yt); yt -= 15;
  P.texte(380, yt, avf ? 'Total de l’avoir' : 'Total TTC', { taille: 11, gras: 1 }); P.texte(539, yt, enEuros(x.ttc), { taille: 11, gras: 1, droite: 1 });
  const ident = [four.nom, four.siret ? 'SIRET ' + siretLisible(four.siret) : '', four.tva ? 'TVA ' + four.tva : ''].filter(Boolean).join(' · ');
  const mentions = avf ? '' : 'Pénalités de retard : trois fois le taux d’intérêt légal. Indemnité forfaitaire pour frais de recouvrement : 40 €. Pas d’escompte pour paiement anticipé.';
  piedsPdf(P, [ident, mentions].filter(Boolean), 'Maquette PILIQI · données fictives · ' + (x.src === 'api' ? 'dans PILIQI, le fichier reçu par la plateforme agréée, tel quel' : 'dans PILIQI, le fichier que l’établissement a joint, tel quel'));
  return P.octets((avf ? 'Avoir ' : 'Facture ') + (x.numF || '') + ' · ' + four.nom);
}

/* ------------------------------------------------------------------ le document de la société pour une pièce d'un journal : { nom, data }, ou null quand la pièce du fournisseur manque */
function documentDeLaSociete(d, p) {
  const M = etabData(d, p.g);
  if (p.k === 'facture') { const x = M.docs.find(y => y.id === p.ref); return x && { nom: x.num + '.pdf', data: pdfDeLaVente(d, p.g, x, false) }; }
  if (p.k === 'avoir') { const x = M.avoirs.find(y => y.id === p.ref); return x && { nom: x.num + '.pdf', data: pdfDeLaVente(d, p.g, x, true) }; }
  if (p.k === 'achat') {
    const x = M.achats.find(y => y.id === p.ref);
    if (!x || (x.src !== 'api' && !x.piece)) return null;
    /* acheté à un particulier : la pièce est le bon de rachat signé, joint au livre de police */
    if (x.src === 'livre') return { nom: x.num + '_bon-de-rachat.pdf', data: pdfDuBonDeRachat(d, p.g, x) };
    return { nom: x.num + '_' + (x.src === 'api' ? String(x.numF || 'facture').replace(/[\\/:*?"<>|\s]+/g, '-') + '.pdf' : x.piece), data: pdfDuFournisseur(d, p.g, x, false) };
  }
  if (p.k === 'avf') { const x = M.avf.find(y => y.id === p.ref); return x && { nom: x.num + '_' + String(x.numF || 'avoir').replace(/[\\/:*?"<>|\s]+/g, '-') + '.pdf', data: pdfDuFournisseur(d, p.g, x, true) }; }
  return null;
}

/* ------------------------------------------------------------------ enregistrer un fichier : la capacité « downloads » du visualiseur, sinon un lien ordinaire */
async function enregistrerLeFichier(filename, data, type) {
  const dl = await cptDownloads();
  if (dl) {
    try { await dl.save({ filename, data }); return true; }
    catch (e) { if (e && e.code === 'declined') return false; fiNotify(e && e.code === 'rate_limited' ? 'Un enregistrement est déjà en cours : réessayez dans un instant.' : 'Le fichier n’a pas pu être enregistré ici.', 'warning'); return false; }
  }
  if (CPT_DL_ETAT === 'absent') { fiNotify('Le téléchargement n’est pas possible dans cette vue.', 'warning'); return false; }
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([data], { type }));
  a.download = filename; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 0);
  return true;
}

/* ------------------------------------------------------------------ ce que met chaque journal dans le ZIP */
const ZIP_DU_JOURNAL = {
  ventes: { lab: 'Factures du mois (ZIP)', k: ['facture'], fic: 'factures', un: 'facture', des: 'factures' },
  achats: { lab: 'Factures d’achat du mois (ZIP)', k: ['achat'], fic: 'factures-achat', un: 'facture d’achat', des: 'factures d’achat' },
  avoirs: { lab: 'Avoirs du mois (ZIP)', k: ['avoir', 'avf'], fic: 'avoirs', un: 'avoir', des: 'avoirs' },
};
const piecesDuZip = (d, F) => { const Z = ZIP_DU_JOURNAL[F.j]; return Z ? lignesDuJournal(d, F).filter(p => Z.k.includes(p.k)) : []; };
const cabTelechargeLesDocuments = d => autorisationsCab(d).dl.includes(DL_CAB[0]);
function boutonZip(d, F) {
  const Z = ZIP_DU_JOURNAL[F.j], n = Z ? piecesDuZip(d, F).length : 0;
  if (!n || CPT_DL_ETAT === 'absent') return '';
  return cabTelechargeLesDocuments(d)
    ? fiBtn(Z.lab, 'cptzip', { d }, { c: 'gray', sz: 'sm', icon: 'archive', title: plur(n, Z.un, Z.des) + ' : les documents de la société, dans un seul fichier ZIP' })
    : fiBtn(Z.lab, 'cptzip', { d }, { c: 'gray', sz: 'sm', icon: 'lock', title: 'Le client n’accorde pas le téléchargement des documents à votre cabinet' });
}
A.cptzip = ecrit('transition.aud', async ds => {
  const d = ds.d, F = cptF(d), Z = ZIP_DU_JOURNAL[F.j];
  if (!Z || !DOS[d] || !cptVoitLesEtablissements(d)) return fiRefuse('Ces pièces ne sont pas ouvertes à votre cabinet.');
  if (!cabTelechargeLesDocuments(d)) return fiRefuse('Ce client n’accorde pas le téléchargement des documents à votre cabinet. Il peut le cocher sur sa page « Cabinet comptable ».', 'warning');
  const P = piecesDuZip(d, F);
  if (!P.length) return fiRefuse('Aucune pièce à télécharger pour ce mois.', 'warning');
  const vus = new Set(), unique = nom => { let n = nom, i = 2; const b = nom.replace(/\.[^.]+$/, ''), ext = (nom.match(/\.[^.]+$/) || [''])[0]; while (vus.has(n)) n = b + '-' + (i++) + ext; vus.add(n); return n; };
  const fichiers = P.map(p => { const doc = documentDeLaSociete(d, p); return { p, nom: doc ? unique(doc.nom) : '', data: doc && doc.data }; });
  const manquent = fichiers.filter(x => !x.data).length, enc = new TextEncoder();
  const cell = v => { if (typeof v === 'number') return (v / 100).toFixed(2).replace('.', ','); const s = String(v == null ? '' : v); return /[;"\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; };
  const ent = ['Fichier', 'Pièce', 'Date', 'Établissement', 'Nom sur la pièce', 'HT', 'TVA', 'TTC'].concat(F.j === 'achats' ? ['Pièce du fournisseur'] : F.j === 'avoirs' ? ['Avoir', 'Sur'] : []);
  const ligne = ({ p, nom }) => [nom || '(pas de fichier)', p.num, fd(p.date), nomCourtEtab(d, p.g), p.tiers, p.ht, p.tva, p.ttc]
    .concat(F.j === 'achats' ? [p.src === 'api' ? 'facture électronique reçue' : p.src === 'livre' ? (p.piece ? 'bon de rachat signé joint' : 'bon de rachat manquant') : p.piece ? 'jointe' : 'manquante'] : F.j === 'avoirs' ? [p.k === 'avf' ? 'Fournisseur' : 'Client', (p.sur || []).join(' ')] : []);
  const sommaire = '﻿' + [ent.join(';'), ...fichiers.map(x => ligne(x).map(cell).join(';'))].join('\r\n');
  const zip = zipStocke(fichiers.filter(x => x.data).map(x => ({ nom: x.nom, data: x.data })).concat([{ nom: 'sommaire.csv', data: enc.encode(sommaire) }]), stamp());
  const filename = `${Z.fic}-${d}-${F.ym}${F.g ? '-' + F.g : ''}.zip`;
  const etabs = F.g ? [nomCourtEtab(d, F.g)] : etablissementsOuverts(d).map(([g]) => nomCourtEtab(d, g));
  const [an, mo] = [Number(F.ym.slice(0, 4)), Number(F.ym.slice(5, 7))], dernier = new Date(Date.UTC(an, mo, 0)).getUTCDate();
  if (!(await enregistrerLeFichier(filename, zip, 'application/zip'))) return;
  audit(d, 'Opérations', 'Documents téléchargés par période', { by: AUTEUR_CAB(), orig: 'autre_societe',
    apres: { du: '01/' + F.ym.slice(5, 7) + '/' + an, au: dernier + '/' + F.ym.slice(5, 7) + '/' + an, format: 'PDF (ZIP)', documents: P.length - manquent, journal: Z.des, établissements: etabs.join(', ') } });
  save();
  fiNotify('Le fichier ZIP est enregistré.', 'success', esc(plur(P.length - manquent, Z.un, Z.des) + ' de la société et leur sommaire' + (manquent ? ' ; ' + plur(manquent, 'pièce du fournisseur manque', 'pièces du fournisseur manquent') + ', signalée' + (manquent > 1 ? 's' : '') + ' dans le sommaire' : '')));
});

/* ------------------------------------------------------------------ dans l’établissement, « Télécharger le PDF » d'une facture, d'un ticket ou d'un avoir donne le même document */
const pdfAvantSociete = A.pdf;
A.pdf = affichage(async (ds, el) => {
  const r = routeBrute();
  /* seulement le bouton « Télécharger le PDF » : « Envoyer par e-mail » d'un avoir garde son message */
  if (r.v === 'm' && r.x && (r.t === 'factures' || r.t === 'avoirs') && PER[S.per] && PER[S.per].d && el && /Télécharger le PDF/.test(el.textContent)) {
    const d = PER[S.per].d, M = etabData(d, r.g), avoir = r.t === 'avoirs', x = avoir ? M.avoirs.find(y => y.id === r.x) : M.docs.find(y => y.id === r.x);
    if (x && x.num && (avoir || x.st === 'emise')) {
      if (await enregistrerLeFichier(x.num + '.pdf', pdfDeLaVente(d, r.g, x, avoir), 'application/pdf')) fiNotify('Le PDF est enregistré.', 'success', esc((avoir ? 'Avoir ' : x.ty === 'ticket' ? 'Ticket ' : 'Facture ') + x.num));
      return;
    }
  }
  return pdfAvantSociete(ds, el);
});
