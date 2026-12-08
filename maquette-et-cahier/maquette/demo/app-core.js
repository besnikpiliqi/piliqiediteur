'use strict';
/* ===================================================================
   Piliqi · démonstration « Espace cabinet » — moteur
   Date simulée : vendredi 3 décembre 2027. Données fictives.
   =================================================================== */
const TODAY = '2027-12-03', VERSION = 'piliqi-demo-2027-v9', KEY = 'piliqi-demo-state', TKEY = 'piliqi-demo-theme';
const MOIS = ['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'];
const ACC = SEED.ACC, TI = SEED.TI, CATS = SEED.CATS;

const PER = {
  claire: { n: 'Claire D.', r: 'Expert-comptable associée', sp: 'cab', ini: 'CD', fn: 'Claire' },
  paul:   { n: 'Paul R.', r: 'Chef de mission', sp: 'cab', ini: 'PR', fn: 'Paul' },
  ines:   { n: 'Inès B.', r: 'Collaboratrice comptable', sp: 'cab', ini: 'IB', fn: 'Inès' },
  sarah:  { n: 'Sarah V.', r: 'Gestionnaire de paie', sp: 'cab', ini: 'SV', fn: 'Sarah' },
  marc:   { n: 'Marc L.', r: 'Juriste', sp: 'cab', ini: 'ML', fn: 'Marc' },
  jmorel: { n: 'J. Morel', r: 'Président · SAS Atelier Morel', sp: 'soc', d: '0427', ini: 'JM', fn: 'J. Morel' },
  srenaud:{ n: 'S. Renaud', r: 'Gérant · SARL Hôtel des Tilleuls', sp: 'soc', d: '0512', ini: 'SR', fn: 'S. Renaud' },
  drak:   { n: 'Dr A. K.', r: 'Médecin généraliste', sp: 'soc', d: '0388', ini: 'AK', fn: 'Docteur' },
};
/* droits : 2 = modifier, 1 = consulter */
const RIGHTS = {
  claire: { prod: 2, edi: 1, sign: 1, paie: 2, jur: 2, team: 1, invite: 1, valid: 1 },
  paul:   { prod: 2, edi: 1, paie: 1, jur: 1, invite: 1, valid: 1 },
  ines:   { prod: 2 },
  sarah:  { paie: 2 },
  marc:   { jur: 2 },
};
let MIRV = false;
const can = (k, lvl = 2) => MIRV ? lvl <= (({ prod: 1, paie: 1, jur: 1 })[k] || 0) : ((((S && S.rights) || RIGHTS)[S.per] || {})[k] || 0) >= lvl;

const DOS = {
  '0427': { id: '0427', nom: 'SAS Atelier Morel', court: 'Atelier Morel', forme: 'SAS au capital de 20 000 €', siren: '001 122 332',
    ape: '43.32A · Travaux de menuiserie bois et PVC', adr: 'ZA des Grands Champs, lot 12', act: 'Menuiserie et agencement · 7 salariés',
    regime: 'IS · TVA au réel normal : CA3 mensuelle sur option (trimestrielle par défaut jusqu’à 1 M€ de chiffre d’affaires depuis 2027), exigible sur les débits', ex: '01/01/2027 – 31/12/2027', kind: 'is', tvaDay: 21,
    mission: ['Présentation des comptes annuels', 'Paie et DSN (7 bulletins)', 'Juridique annuel'], dir: 'jmorel',
    team: { ec: 'claire', cm: 'paul', col: 'ines', paie: 'sarah', jur: 'marc' }, hon: 89000, honTxt: '890 € HT par mois (comptabilité, paie, juridique)',
    budget: 142, temps: 118.5, color: 'a' },
  '0512': { id: '0512', nom: 'SARL Hôtel des Tilleuls', court: 'Hôtel des Tilleuls', forme: 'SARL au capital de 50 000 €', siren: '002 233 443',
    ape: '55.10Z · Hôtels et hébergement similaire', adr: '3 place des Tilleuls', act: 'Hôtel 3 étoiles (24 chambres) et restaurant · 14 salariés',
    regime: 'IS · TVA au réel normal : CA3 mensuelle (chiffre d’affaires supérieur à 1 M€), taux de 10 % et 20 %', ex: '01/01/2027 – 31/12/2027', kind: 'is', tvaDay: 17,
    mission: ['Tenue complète de la comptabilité', 'Présentation des comptes annuels', 'Juridique annuel'], dir: 'srenaud',
    team: { ec: 'claire', cm: 'paul', col: 'ines', jur: 'marc' }, hon: 125000, honTxt: '1 250 € HT par mois (tenue complète)',
    budget: 196, temps: 171, color: 'b', paieExt: true },
  '0388': { id: '0388', nom: 'Dr A. K., médecin', court: 'Dr A. K.', forme: 'Entreprise individuelle, profession libérale', siren: '003 344 553',
    ape: '86.21Z · Activité des médecins généralistes', adr: 'Cabinet médical, 14 rue Pasteur', act: 'Médecin généraliste, secteur 1 · sans salarié',
    regime: 'BNC, déclaration contrôlée (2035) · TVA : exonération des soins médicaux (CIBS, art. L. 213-98 ; ancien art. 261, 4, 1° du CGI)', ex: '01/01/2027 – 31/12/2027', kind: 'bnc',
    mission: ['Tenue BNC (recettes et dépenses)', 'Déclaration 2035 et annexes', 'Aide à la déclaration de revenus'], dir: 'drak',
    team: { ec: 'claire', cm: 'paul', col: 'ines' }, hon: 18000, honTxt: '180 € HT par mois (forfait annuel de 2 160 €)',
    budget: 24, temps: 3.5, color: 'c' },
};
const DLIST = ['0427', '0512', '0388', '0633', '0641', '0655', '0702'];

/* ------------------------------------------------------------------ utilitaires */
const $ = s => document.querySelector(s);
const clone = o => JSON.parse(JSON.stringify(o));
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const rnd = x => (x < 0 ? -Math.round(-x) : Math.round(x));
const tvr = (ht, r) => rnd(ht * r / 100);
const NF2 = new Intl.NumberFormat('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const NF0 = new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 0 });
const n2 = c => NF2.format((c || 0) / 100);
const eur = c => n2(c) + ' €';
const eur0 = c => NF0.format(Math.round((c || 0) / 100)) + ' €';
const keur = c => { const v = (c || 0) / 100000; return (Math.abs(v) >= 100 ? NF0.format(v) : NF2.format(v).replace(/,?0+$/, '')) + ' k€'; };
const fd = iso => iso ? iso.slice(8, 10) + '/' + iso.slice(5, 7) + '/' + iso.slice(0, 4) : '';
const fds = iso => iso ? iso.slice(8, 10) + '/' + iso.slice(5, 7) : '';
const fdl = iso => new Date(iso.slice(0, 10) + 'T12:00:00').toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
const fdm = iso => new Date(iso.slice(0, 10) + 'T12:00:00').toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' });
const ftime = at => at ? (at.slice(0, 10) === TODAY ? 'aujourd’hui à ' + at.slice(11, 16) : fds(at) + ' à ' + at.slice(11, 16)) : '';
const days = (a, b) => Math.round((Date.parse(b + 'T12:00:00') - Date.parse(a + 'T12:00:00')) / 864e5);
const ym = iso => iso.slice(0, 7);
const mlab = ym_ => MOIS[+ym_.slice(5, 7) - 1] + ' ' + ym_.slice(0, 4);
const plural = (n, s, p) => n + ' ' + (n > 1 ? (p || s + 's') : s);
function clock() { const m = 9 * 60 + 12 + S.clock; return String(Math.floor(m / 60) % 24).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0'); }
function tick(k = 3) { S.clock += k; }
function stamp() { return TODAY + 'T' + clock(); }
function uid(p = 'x') { return p + (S.nid++); }
const accLab = a => ACC[a] || a;
const tiLab = (d, t) => (S && S.ti && S.ti[d] && S.ti[d][t]) || (TI[d] && TI[d][t]) || t || '';

/* ------------------------------------------------------------------ état */
let S;
function load() {
  try { const raw = localStorage.getItem(KEY); if (raw) { const s = JSON.parse(raw); if (s && s.v === VERSION) return s; } } catch (e) { /* stockage indisponible */ }
  return null;
}
let saveTimer = null;
function save() { clearTimeout(saveTimer); saveTimer = setTimeout(() => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignoré */ } }, 120); }

function initState() {
  return extendState({
    v: VERSION, clock: 0, nid: 100, per: 'ines', route: {}, E: clone(SEED.E), B: clone(SEED.B), PC: clone(SEED.PC),
    L: { '0427': { st: 'liee', since: '2027-01-11', sh: { fact: 1, pieces: 1, banque: 1, paie: 1, jur: 1 } },
         '0512': { st: 'liee', since: '2027-03-15', sh: { fact: 1, pieces: 1, banque: 0, paie: 0, jur: 1 } },
         '0388': { st: 'autonome', sh: {} } },
    tva: { '0427': {}, '0512': {} },
    req: [
      { id: 'q1', d: '0427', ty: 'question', by: 'ines', at: '2027-11-30T11:05', st: 'open', due: '2027-12-10', ti: 'Avenant au crédit-bail du fourgon',
        tx: "Bonjour, Loc'Utilitaires a modifié le loyer en octobre. Pouvez-vous déposer l'avenant signé pour que nous mettions à jour l'échéancier ?" },
      { id: 'q2', d: '0427', ty: 'sign', k: '0427-lm2028', by: 'claire', at: '2027-12-02T16:20', st: 'open', due: '2027-12-17', ti: 'Lettre de mission 2028 à signer',
        tx: 'Votre lettre de mission est renouvelée pour 2028. Nouveauté : le cabinet pilote votre facturation électronique et le e-reporting, obligatoires pour les PME depuis le 1er septembre 2027. Honoraires inchangés.' },
      { id: 'q3', d: '0512', ty: 'question', by: 'ines', at: '2027-11-29T09:40', st: 'answered', due: '2027-12-03', ti: 'Z de caisse du 22 au 30 novembre',
        tx: 'Bonjour, il nous manque les Z de caisse de fin novembre. Pouvez-vous les photographier ?',
        ans: { by: 'srenaud', at: '2027-12-01T08:55', tx: 'Envoyés ce matin, en photo depuis mon téléphone.', att: ['photo-Z-22-28-novembre.jpg', 'photo-Z-29-30-novembre.jpg'], pcs: ['pc9', 'pc10'] } },
      { id: 'q4', d: '0512', ty: 'stmt', by: 'ines', at: '2027-12-01T10:15', st: 'open', due: '2027-12-08', ti: 'Relevé bancaire de novembre',
        tx: 'Bonjour, pouvez-vous déposer le relevé de novembre (PDF) ? Il nous manque pour rapprocher la banque. Si vous partagez votre compte en lecture seule, vous n’aurez plus à nous l’envoyer.' },
    ],
    msg: [
      { id: 'm1', d: '0427', by: 'jmorel', at: '2027-11-29T18:02', tx: "Bonjour Inès, j'ai déposé la facture Martel et mes tickets de novembre. Le chèque pour Menuiserie Fabre est parti ce matin." },
      { id: 'm2', d: '0427', by: 'ines', at: '2027-11-30T08:47', tx: 'Merci ! Je termine novembre cette semaine. Vous recevrez la TVA de novembre pour accord avant le 15/12.' },
      { id: 'm3', d: '0512', by: 'srenaud', at: '2027-12-01T09:02', tx: 'Pour la banque, je continue à vous envoyer les relevés en PDF en début de mois ?' },
      { id: 'm4', d: '0512', by: 'ines', at: '2027-12-01T09:30', tx: "Vous pouvez aussi partager votre compte en lecture seule depuis « Mon cabinet › Liaison et partage » : nous rapprochons au fil de l'eau, sans attendre le relevé. Vous pouvez arrêter le partage à tout moment." },
    ],
    nt: [
      { id: 't1', to: 'cab:0512', tag: 'prod', at: '2027-12-01T08:55', tx: 'S. Renaud a répondu : « Z de caisse du 22 au 30 novembre »', r: { v: 'dos', d: '0512', t: 'echanges' } },
      { id: 't2', to: 'cab:0427', tag: 'prod', at: '2027-11-30T19:12', tx: 'SAS Atelier Morel : de nouvelles pièces sont arrivées', r: { v: 'dos', d: '0427', t: 'pieces' } },
      { id: 't5', to: 'cab:0427', tag: 'paie', at: '2027-12-01T10:15', tx: 'DSN de novembre prête à déposer (échéance du 15/12)', r: { v: 'dos', d: '0427', t: 'paie' } },
      { id: 't3', to: 'soc:0427', at: '2027-12-02T16:20', tx: 'Claire D. vous a envoyé la lettre de mission 2028 à signer', r: { v: 'mc', t: 'todo' } },
      { id: 't4', to: 'soc:0427', at: '2027-11-30T11:05', tx: 'Inès B. vous a posé une question : avenant au crédit-bail', r: { v: 'mc', t: 'todo' } },
      { id: 't6', to: 'soc:0512', at: '2027-12-01T09:30', tx: 'Inès B. vous a répondu au sujet de la banque', r: { v: 'mc', t: 'msg' } },
    ],
    rd: {},
    log: [
      { d: '0427', by: 'claire', at: '2027-12-02T16:20', tx: 'a signé la lettre de mission 2028 et l’a envoyée pour signature' },
      { d: '0427', by: 'ines', at: '2027-12-02T15:40', tx: 'a comptabilisé les factures de vente et d’achat de novembre reçues par la plateforme' },
      { d: '0427', by: 'ines', at: '2027-12-02T15:05', tx: 'a rapproché les opérations bancaires de novembre au fil de l’eau' },
      { d: '0427', by: 'sarah', at: '2027-12-01T10:15', tx: 'a préparé la DSN de novembre (prête à déposer)' },
      { d: '0427', by: 'sarah', at: '2027-11-26T14:30', tx: 'a publié les 7 bulletins de paie de novembre' },
      { d: '0427', by: 'paul', at: '2027-11-16T10:02', tx: 'a télétransmis la TVA d’octobre (7 318 €) : acceptée par la DGFiP' },
      { d: '0512', by: 'ines', at: '2027-12-02T11:20', tx: 'a comptabilisé les Z de caisse du 1er au 21 novembre' },
      { d: '0512', by: 'paul', at: '2027-11-16T10:20', tx: 'a télétransmis la TVA d’octobre : acceptée par la DGFiP' },
      { d: '0388', by: 'paul', at: '2027-11-29T17:45', tx: 'a ouvert le dossier 2027 et préparé l’invitation à relier l’espace Piliqi' },
    ],
    paie: { '0427': { nov: { dsn: 'prete' }, dec: { st: 'attente', vars: null, buls: null } } },
    jur: { '0427': { ag: null }, '0512': { ag: null } },
    sign: { '0427-lm2028': { cab: '2027-12-02T16:20', cli: null }, '0388-lm2027': { cab: null, cli: null } },
    adv: {}, seen: {}, tourOpen: true, tourIntro: true, rights: clone(RIGHTS), ti: {}, lh: [],
    docs: [
      { id: 'd1', d: '0427', dt: '2027-11-16', ti: 'TVA d’octobre 2027 (CA3) · accusé de réception de la DGFiP', k: 'Déclaration' },
      { id: 'd2', d: '0427', dt: '2027-11-26', ti: 'Bulletins de paie de novembre 2027 (7)', k: 'Paie' },
      { id: 'd3', d: '0427', dt: '2027-07-15', ti: 'Comptes annuels 2026 · récépissé de dépôt au greffe (compte de résultat confidentiel)', k: 'Juridique' },
      { id: 'd4', d: '0427', dt: '2027-06-24', ti: 'Procès-verbal des décisions des associés du 24/06/2027', k: 'Juridique' },
      { id: 'd5', d: '0427', dt: '2027-04-30', ti: 'Liasse fiscale 2026 (2065 et annexes) · accusé EDI', k: 'Déclaration' },
      { id: 'd6', d: '0427', dt: '2027-04-21', ti: 'Comptes annuels 2026 et attestation de l’expert-comptable', k: 'Comptes' },
      { id: 'd7', d: '0427', dt: '2027-01-12', ti: 'Lettre de mission 2027 (signée)', k: 'Mission' },
      { id: 'd8', d: '0512', dt: '2027-11-16', ti: 'TVA d’octobre 2027 (CA3) · accusé de réception de la DGFiP', k: 'Déclaration' },
      { id: 'd9', d: '0512', dt: '2027-07-22', ti: 'Comptes annuels 2026 · récépissé de dépôt au greffe', k: 'Juridique' },
      { id: 'd10', d: '0512', dt: '2027-04-28', ti: 'Comptes annuels 2026 et attestation de l’expert-comptable', k: 'Comptes' },
      { id: 'd11', d: '0512', dt: '2027-03-15', ti: 'Lettre de mission 2027 (signée)', k: 'Mission' },
    ],
  });
}

/* ------------------------------------------------------------------ calculs comptables */
function balances(d, to = '9999-12-31', from = '0000-01-01') {
  const m = {};
  for (const e of S.E) {
    if (e.d !== d || e.dt > to || e.dt < from) continue;
    for (const l of e.l) { const o = m[l.a] || (m[l.a] = { d: 0, c: 0 }); o.d += l.d || 0; o.c += l.c || 0; }
  }
  return m;
}
const sold = (b, a) => b[a] ? b[a].d - b[a].c : 0;
const sumPre = (b, pre) => Object.keys(b).filter(a => a.startsWith(pre)).reduce((s, a) => s + sold(b, a), 0);
function kpis(d, to = '9999-12-31') {
  const b = balances(d, to);
  const ca = -sumPre(b, '70'), prod = -sumPre(b, '7'), chg = sumPre(b, '6');
  return {
    ca, prod, chg, res: prod - chg, treso: sold(b, '512000') + sold(b, '530000') + sold(b, '511500'),
    cli: sold(b, '411000'), fou: -(sold(b, '401000') + sold(b, '404000')), tva: -sold(b, '445510'),
    sal: sold(b, '641100'), achats: sumPre(b, '60'),
  };
}
function monthly(d, pre = '70', sign = -1) {
  const out = Array(12).fill(0);
  for (const e of S.E) {
    if (e.d !== d || e.s === 'an') continue;
    const m = +e.dt.slice(5, 7) - 1;
    for (const l of e.l) if (l.a.startsWith(pre)) out[m] += sign * ((l.d || 0) - (l.c || 0));
  }
  return out;
}
function ca3Old(d, ym_) {
  const base = { 20: 0, 10: 0, 5.5: 0 }, coll = { 20: 0, 10: 0, 5.5: 0 };
  let ded = 0, immo = 0;
  for (const e of S.E) {
    if (e.d !== d || !e.dt.startsWith(ym_) || e.liq) continue;
    for (const l of e.l) {
      if (l.a.startsWith('70') && l.r) base[l.r] += (l.c || 0) - (l.d || 0);
      if (l.a.startsWith('4457') && l.r) coll[l.r] += (l.c || 0) - (l.d || 0);
      if (l.a === '445660') ded += (l.d || 0) - (l.c || 0);
      if (l.a === '445620') immo += (l.d || 0) - (l.c || 0);
    }
  }
  const L16 = coll[20] + coll[10] + coll[5.5], L23 = ded + immo;
  return { A1: base[20] + base[10] + base[5.5], b20: base[20], t20: coll[20], b10: base[10], t10: coll[10], b55: base[5.5], t55: coll[5.5],
    L16, L19: immo, L20: ded, L22: 0, L23, L25: Math.max(0, L23 - L16), L28: Math.max(0, L16 - L23), L32: Math.max(0, L16 - L23) };
}
const tvaSt = d => ((S.tva[d] || {})[curPer(d)] || {}).st || 'todo';
function tvaAmount(d, ym_) { const t = (S.tva[d] || {})[ym_]; return t && t.snap ? t.snap.L32 : ca3(d, ym_).L32; }
function tiersBal(d, acc) {
  const m = {};
  for (const e of S.E) if (e.d === d) for (const l of e.l) if (l.a === acc && l.t) { m[l.t] = (m[l.t] || 0) + (l.d || 0) - (l.c || 0); }
  return Object.entries(m).map(([t, s]) => ({ t, s }));
}
function openItems(d, acc) {
  const out = [];
  for (const e of S.E) if (e.d === d) for (const l of e.l) if (l.a === acc && l.t && !l.x) out.push({ e, l, amt: (l.d || 0) - (l.c || 0), t: l.t, ech: l.ech || e.dt });
  return out.sort((a, b) => a.ech.localeCompare(b.ech));
}
function nextLetter(d) {
  const used = new Set(); S.E.forEach(e => e.d === d && e.l.forEach(l => l.x && used.add(l.x)));
  let n = used.size, x;
  do { x = String.fromCharCode(65 + Math.floor(n / 26) % 26) + String.fromCharCode(65 + n % 26); n++; } while (used.has(x));
  return x;
}
function autoLetter(d, t) {
  if (!t) return 0;
  const lines = [];
  S.E.forEach(e => e.d === d && e.l.forEach(l => { if (l.t === t && !l.x && (l.a === '401000' || l.a === '404000' || l.a === '411000')) lines.push(l); }));
  let n = 0;
  for (let i = 0; i < lines.length; i++) for (let j = i + 1; j < lines.length; j++) {
    const a = lines[i], b = lines[j];
    if (a.x || b.x) continue;
    if ((a.d || 0) - (a.c || 0) + (b.d || 0) - (b.c || 0) === 0) { const x = nextLetter(d); a.x = x; b.x = x; n++; }
  }
  return n;
}
function addEntry(d, j, dt, p, lib, lines, extra = {}) {
  lines = lines.filter(l => (l.d || 0) || (l.c || 0));
  const td = lines.reduce((s, l) => s + (l.d || 0), 0), tc = lines.reduce((s, l) => s + (l.c || 0), 0);
  if (td !== tc || !td) throw new Error('Écriture déséquilibrée : ' + td + ' / ' + tc);
  const e = Object.assign({ id: uid('n'), d, j, dt, p, lib, l: lines, s: 'd', by: S.per, at: stamp() }, extra);
  S.E.push(e); return e;
}
function bankVisible(b, forCab) {
  if (!b.h || !forCab) return true;
  const L = S.L[b.d];
  if (L.st !== 'liee') return false;
  return !!L.sh.banque || (!!L.pdf && b.dt <= L.pdf);
}
const bankOn = d => { const L = S.L[d]; return L.st === 'liee' && (!!L.sh.banque || !!L.pdf); };
function bankLines(d, forCab = true) { return S.B.filter(b => b.d === d && !b.s && bankVisible(b, forCab)); }
function rappro(d) {
  const to = '2027-11-30';
  const lines = bankLines(d).filter(b => b.dt <= to);
  const stmt = SEED.STMT[d] + lines.reduce((s, b) => s + b.m, 0);
  const book = balances(d, to)['512000'] ? sold(balances(d, to), '512000') : 0;
  const todo = lines.filter(b => b.st !== 'ok');
  const todoSum = todo.reduce((s, b) => s + b.m, 0);
  const linked = new Set(S.B.filter(b => b.e).map(b => b.e));
  const bookOnly = S.E.filter(e => e.d === d && e.j === 'BQ' && e.s === 'd' && e.dt >= '2027-11-01' && e.dt <= to && !linked.has(e.id));
  const boSum = bookOnly.reduce((s, e) => s + e.l.filter(l => l.a === '512000').reduce((t, l) => t + (l.d || 0) - (l.c || 0), 0), 0);
  return { stmt, book, todo, todoSum, bookOnly, boSum, ecart: stmt - book, n: lines.length, ok: lines.length - todo.length };
}
/* paie : même calcul que le générateur de données */
function bulletin(cat, pasRate, brut) {
  const [ts, tp] = SEED.RATES[cat];
  const sal = rnd(brut * ts / 100), pat = rnd(brut * tp / 100), netAv = brut - sal;
  const netImp = netAv + rnd(brut * 0.9825 * 0.029), pas = rnd(netImp * pasRate / 100);
  return { brut, sal, pat, net_av: netAv, net_imp: netImp, pas, net: netAv - pas };
}
function paieTot(buls) {
  const t = k => buls.reduce((s, b) => s + b[k], 0);
  const St = t('sal'), Pt = t('pat'), su = rnd(St * 0.7), pu = rnd(Pt * 0.78);
  return { brut: t('brut'), net: t('net'), pas: t('pas'), sal: St, pat: Pt, urssaf: su + pu, retraite: St - su + Pt - pu, su, pu };
}
function paieLines(buls) {
  const T = paieTot(buls);
  return [{ a: '641100', d: T.brut }, { a: '645100', d: T.pu }, { a: '645300', d: T.pat - T.pu }, { a: '421000', c: T.net },
    { a: '431000', c: T.urssaf }, { a: '437100', c: T.retraite }, { a: '442100', c: T.pas }];
}
/* BNC */
function bnc(d, forCab = true) {
  const lines = S.B.filter(b => b.d === d && bankVisible(b, forCab));
  const by = {}; let rec = 0, dep = 0, perso = 0, todo = 0;
  for (const b of lines) {
    if (b.st !== 'ok' || !b.cat) { if (b.st !== 'ok') todo++; continue; }
    const k = CATS[b.cat][1];
    by[b.cat] = (by[b.cat] || 0) + b.m;
    if (k === 'rec') rec += b.m; else if (k === 'dep') dep -= b.m; else perso -= b.m;
  }
  return { by, rec, dep, perso, res: rec - dep, todo, n: lines.length };
}
/* immobilisations et IS estimé */
const IMMO = {
  '0427': [
    { lib: 'Scie à panneaux (achetée le 01/04/2026)', ht: 1850000, duree: 7 },
    { lib: 'Machines de l’atelier (2022 à 2025)', ht: 5600000, duree: 7 },
    { lib: 'Fourgon utilitaire', ht: 3200000, duree: 5 },
    { lib: 'Matériel informatique', ht: 440000, duree: 3 },
  ],
};
function dotEstim(d) {
  if (d !== '0427') return 0;
  let s = IMMO[d].reduce((t, i) => t + rnd(i.ht / i.duree), 0);
  const pl = S.E.find(e => e.d === d && e.p === 'OPL-77812');
  if (pl) s += rnd(648000 / 7 * 32 / 360);
  return s;
}
function isCalc(base) { if (base <= 0) return 0; const a = Math.min(base, 4250000); return rnd(a * 0.15) + rnd(Math.max(0, base - 4250000) * 0.25); }

/* ------------------------------------------------------------------ notifications, journal */
function notify(to, tx, r, tag = 'prod') { S.nt.unshift({ id: uid('t'), to, tag, at: stamp(), tx, r }); }
function logA(d, tx, by = S.per) { S.log.unshift({ d, by, at: stamp(), tx }); }
function myNotifs() {
  const p = PER[S.per];
  return S.nt.filter(n => {
    if (n.to === 'per:' + S.per) return true;
    if (p.sp === 'soc') return n.to === 'soc:' + p.d;
    if (!n.to.startsWith('cab:')) return false;
    const r = RIGHTS[S.per];
    if (S.per === 'sarah') return n.tag === 'paie';
    if (S.per === 'marc') return n.tag === 'jur';
    if (S.per === 'ines') return n.tag !== 'edi';
    return !!r;
  });
}
function unread() { const rd = S.rd[S.per] || []; return myNotifs().filter(n => !rd.includes(n.id)); }

/* ------------------------------------------------------------------ actions métier */
function bookPieceBase(pc, ov = {}) {
  const d = pc.d; let lines = [], j = 'AC', lib = pc.four + ' · ' + pc.lib, e;
  if (pc.kind === 'achat' || pc.kind === 'avoir') {
    const src = ov.l || pc.l; let tot = 0;
    for (const l of src) {
      const t_ = tvr(l.ht, l.r);
      const imm = l.a.startsWith('2');
      lines.push(l.ht >= 0 ? { a: l.a, d: l.ht, r: l.r } : { a: l.a, c: -l.ht, r: l.r });
      if (t_) lines.push(t_ >= 0 ? { a: imm ? '445620' : '445660', d: t_, r: l.r } : { a: imm ? '445620' : '445660', c: -t_, r: l.r });
      tot += l.ht + t_;
    }
    const tacc = src.some(l => l.a.startsWith('2')) ? '404000' : '401000';
    const t = pc.t || ov.t;
    lines.push(tot >= 0 ? { a: tacc, c: tot, t, ech: pc.ech } : { a: tacc, d: -tot, t, ech: pc.ech });
    e = addEntry(d, j, ov.dt || pc.dt, pc.num || 'PJ-' + pc.id, lib, lines, { src: pc.src, pc: pc.id });
    autoLetter(d, t);
  } else if (pc.kind === 'z') {
    const z = pc.z, R = { '706100': 10, '706200': 10, '707100': 10, '707200': 20, '706300': 20 };
    let b10 = 0, b20 = 0;
    for (const [a, v] of Object.entries(z.parts)) { if (!v) continue; lines.push({ a, c: v, r: R[a] }); if (R[a] === 10) b10 += v; else b20 += v; }
    const t10 = tvr(b10, 10), t20 = tvr(b20, 20);
    lines.push({ a: '445711', c: t10, r: 10 }, { a: '445712', c: t20, r: 20 });
    if (z.taxe) lines.push({ a: '467100', c: z.taxe });
    lines.unshift({ a: '530000', d: z.esp }, { a: '511500', d: z.cb });
    e = addEntry(d, 'VT', pc.dt, pc.num, 'Z de caisse du ' + z.per + ' (hébergement, restaurant, bar)', lines, { src: 'z', pc: pc.id });
  } else if (pc.kind === 'paie') {
    e = addEntry(d, 'PA', pc.dt, pc.num, 'Paie de novembre 2027 · journal de paie du prestataire', clone(pc.lines), { pc: pc.id });
  } else if (pc.kind === 'bnc') {
    pc.st = 'ok'; pc.at = stamp(); pc.byc = S.per; return null;
  }
  pc.st = 'ok'; pc.e = e.id; pc.at = stamp(); pc.byc = S.per;
  return e;
}
function ruleEntry(d, b, a, r, lab, t) {
  const amt = Math.abs(b.m); let lines;
  if (b.m < 0) {
    if (r) { const ht = rnd(amt * 100 / (100 + r)); lines = [{ a, d: ht, r }, { a: '445660', d: amt - ht, r }, { a: '512000', c: amt }]; }
    else lines = [{ a, d: amt, t }, { a: '512000', c: amt }];
  } else lines = [{ a: '512000', d: amt }, { a, c: amt, t }];
  return addEntry(d, 'BQ', b.dt, 'REL-' + b.dt.slice(5, 7), lab || b.lib, lines, { bk: b.id });
}
function applyBankBase(b) {
  const d = b.d; let sg = b.sg;
  if (sg && sg.k === 'piece') {
    const pc = S.PC.find(p => p.id === sg.pc);
    if (!pc || pc.st !== 'ok') { toast('Comptabilisez d’abord la pièce correspondante (' + (pc ? pc.four : 'pièce') + ').', 'warn'); return false; }
    sg = sg.then || { k: 'let', inv: pc.num };
  }
  if (!sg) return false;
  let e;
  if (sg.k === 'let') {
    const inv = S.E.find(x => x.d === d && x.p === sg.inv && x.l.some(l => l.t && /^4(01|04|11)/.test(l.a)));
    if (!inv) { toast('Facture introuvable', 'warn'); return false; }
    const tl = inv.l.find(l => l.t && /^4(01|04|11)/.test(l.a));
    const amt = Math.abs(b.m), x = nextLetter(d);
    const same = Math.abs((tl.d || 0) - (tl.c || 0)) === amt;
    if (same) tl.x = x;
    const lib = (b.m > 0 ? 'Règlement ' : 'Paiement ') + tiLab(d, tl.t) + ' ' + sg.inv;
    e = b.m > 0 ? addEntry(d, 'BQ', b.dt, 'REL-' + b.dt.slice(5, 7), lib, [{ a: '512000', d: amt }, { a: tl.a, c: amt, t: tl.t, x: same ? x : undefined }], { bk: b.id })
                : addEntry(d, 'BQ', b.dt, 'REL-' + b.dt.slice(5, 7), lib, [{ a: tl.a, d: amt, t: tl.t, x: same ? x : undefined }, { a: '512000', c: amt }], { bk: b.id });
    if (!same) autoLetter(d, tl.t);
  } else if (sg.k === 'rule') e = ruleEntry(d, b, sg.a, sg.r, sg.lab, sg.t);
  else if (sg.k === 'loan') e = addEntry(d, 'BQ', b.dt, 'REL-' + b.dt.slice(5, 7), sg.lab, [{ a: '164000', d: sg.cap }, { a: '661100', d: sg.it }, { a: '512000', c: sg.cap + sg.it }], { bk: b.id });
  if (!e) return false;
  b.st = 'ok'; b.e = e.id; b.byc = S.per; b.at = stamp();
  return true;
}
function bankReady(b) {
  if (b.st === 'ok' || !b.sg) return false;
  if (b.sg.k === 'piece') { const pc = S.PC.find(p => p.id === b.sg.pc); return !!(pc && pc.st === 'ok'); }
  return true;
}
function liquidateOld(d, ym_) {
  const c = ca3(d, ym_), lines = [];
  if (d === '0512') { lines.push({ a: '445711', d: c.t10 }, { a: '445712', d: c.t20 }); }
  else lines.push({ a: '445710', d: c.t20 });
  lines.push({ a: '445660', c: c.L20 }, { a: '445620', c: c.L19 });
  if (c.L28) lines.push({ a: '445510', c: c.L28 }); else if (c.L25) lines.push({ a: '445670', d: c.L25 });
  return addEntry(d, 'OD', ym_ + '-30', 'TVA-' + ym_.slice(5), 'Liquidation de la TVA de ' + mlab(ym_) + ' (CA3)', lines, { liq: 1 });
}

/* ------------------------------------------------------------------ contrôles en continu */
function controlsBase(d) {
  const c = [], k = DOS[d].kind;
  const add = (cyc, ti, st, tx, r, act) => c.push({ cyc, ti, st, tx, r, act });
  if (k === 'bnc') {
    const L = S.L[d];
    const shared = L.st === 'liee' && L.sh.banque;
    add('Trésorerie', 'Relevés bancaires de l’année', shared ? 'ok' : 'bad', shared ? 'Banque partagée : 11 mois d’opérations disponibles, catégorisées automatiquement' : 'Relevés manquants de janvier à novembre : le client n’a pas encore relié son espace', { v: 'dos', d, t: 'banque' });
    if (shared) {
      const B_ = bnc(d);
      add('Recettes', 'Opérations à catégoriser', B_.todo ? 'warn' : 'ok', B_.todo ? plural(B_.todo, 'opération') + ' sans catégorie (dépense professionnelle ou personnelle ?)' : 'Toutes les opérations sont catégorisées', { v: 'dos', d, t: 'banque' });
      add('Recettes', 'Rapprochement avec le relevé de l’Assurance maladie', 'warn', 'À faire à réception du relevé individuel d’activité (début 2028)', null);
      add('Charges sociales', 'CSG non déductible et CRDS', 'warn', 'Ventiler les prélèvements Urssaf à partir de l’échéancier 2027 (la part non déductible est réintégrée)', null);
      add('Dépenses', 'Frais de véhicule', 'ok', 'Option pour le barème kilométrique : appliqué à la clôture avec les kilomètres déclarés', null);
    }
    return c;
  }
  const pcs = S.PC.filter(p => p.d === d && p.st === 'todo');
  add('Achats et fournisseurs', 'Pièces reçues non comptabilisées', pcs.length ? 'warn' : 'ok', pcs.length ? plural(pcs.length, 'pièce') + ' en attente de validation' : 'Toutes les pièces reçues sont comptabilisées', { v: 'dos', d, t: 'pieces' });
  const dup = pcs.filter(p => p.dup);
  add('Achats et fournisseurs', 'Factures en double', dup.length ? 'bad' : 'ok', dup.length ? dup.map(p => p.four + ' ' + p.num + ' : déjà comptabilisée (même numéro, même montant)').join(' · ') : 'Aucun doublon détecté', { v: 'dos', d, t: 'pieces' });
  const deb = tiersBal(d, '401000').filter(x => x.s > 0);
  add('Achats et fournisseurs', 'Fournisseurs en solde débiteur', deb.length ? 'bad' : 'ok', deb.length ? deb.map(x => tiLab(d, x.t) + ' : ' + eur(x.s) + ' payés sans facture comptabilisée').join(' · ') : 'Aucun fournisseur débiteur', { v: 'dos', d, t: 'comptes', x: 'fou' });
  const L = S.L[d];
  if (!bankOn(d) && d === '0512') add('Trésorerie', 'Rapprochement bancaire de novembre', 'bad', 'Banque non partagée : le relevé de novembre n’est pas encore reçu', { v: 'dos', d, t: 'banque' });
  else { const R = rappro(d); add('Trésorerie', 'Rapprochement bancaire au 30/11', R.todo.length ? 'warn' : 'ok', R.todo.length ? plural(R.todo.length, 'opération') + ' à traiter · écart ' + eur(R.ecart) : 'Banque rapprochée' + (R.bookOnly.length ? ' (chèque émis non encore débité : ' + eur(-R.boSum) + ')' : ''), { v: 'dos', d, t: 'banque' }); }
  const od = openItems(d, '411000').filter(o => o.amt > 0 && days(o.ech, TODAY) > 30);
  add('Ventes et clients', 'Créances échues depuis plus de 30 jours', od.length ? 'warn' : 'ok', od.length ? od.map(o => tiLab(d, o.t) + ' ' + o.e.p + ' : ' + eur(o.amt) + ' (' + days(o.ech, TODAY) + ' j)').join(' · ') : 'Aucune créance ancienne', { v: 'dos', d, t: 'comptes', x: 'cli' });
  const b = balances(d);
  add('Trésorerie', 'Compte d’attente 471', sold(b, '471000') ? 'warn' : 'ok', sold(b, '471000') ? 'Solde ' + eur(sold(b, '471000')) + ' à ventiler' : 'Soldé', null);
  const big = S.E.filter(e => e.d === d && e.s === 'd' && e.l.some(l => /^6063/.test(l.a) && (l.d || 0) > 50000));
  add('Immobilisations', 'Achats de plus de 500 € HT passés en charges', big.length ? 'warn' : 'ok', big.length ? big.map(e => e.lib + ' (' + e.p + ')').join(' · ') : 'Aucun' + (d === '0427' ? ' : la plaqueuse de chants est proposée en immobilisation' : ' achat de matériel de plus de 500 € HT en charges'), null);
  if (d === '0427') {
    const ratio = sold(b, '645100') + sold(b, '645300'), sal = sold(b, '641100');
    add('Personnel', 'Cohérence charges sociales / salaires', 'ok', 'Taux moyen ' + NF2.format(ratio / sal * 100) + ' % (stable sur 11 mois)', null);
    add('État : TVA et IS', 'Chiffre d’affaires déclaré et comptabilisé', 'ok', 'Janvier à octobre : CA3 déposées = chiffre d’affaires comptabilisé (écart 0 €)', { v: 'dos', d, t: 'tva' });
  }
  if (d === '0512') {
    const z = pcs.filter(p => p.kind === 'z');
    add('Ventes et clients', 'Z de caisse de novembre', z.length ? 'warn' : 'ok', z.length ? plural(z.length, 'Z reçu', 'Z reçus') + ' à comptabiliser (' + z.map(p => p.z.per).join(', ') + ')' : 'Tous les Z du mois sont comptabilisés', { v: 'dos', d, t: 'pieces' });
    add('État : TVA et IS', 'Taxe de séjour collectée', 'ok', eur(-sold(b, '467100')) + ' à reverser à la commune (4e trimestre, en janvier)', null);
    add('Personnel', 'Paie (hors mission)', pcs.some(p => p.kind === 'paie') ? 'warn' : 'ok', pcs.some(p => p.kind === 'paie') ? 'Journal de paie de novembre reçu, à comptabiliser' : 'Journal de paie comptabilisé', { v: 'dos', d, t: 'pieces' });
  }
  return c;
}

/* ------------------------------------------------------------------ échéances */
function echeancesBase(d) {
  const L = [];
  const add = (dt, ti, amt, who, st, r, k) => L.push({ d, dt, ti, amt, who, st, r, k });
  if (d === '0427') {
    const nb = paieTot(SEED.NOVB);
    add('2027-12-15', 'DSN de novembre et cotisations sociales', nb.urssaf + nb.retraite + nb.pas, 'Déposée par le cabinet · prélèvement automatique', S.paie['0427'].nov.dsn === 'dep' ? 'done' : 'todo', { v: 'dos', d, t: 'paie' }, 'Social');
    const adv = S.adv['0427'];
    add('2027-12-15', 'Acompte d’impôt sur les sociétés n°4', adv ? adv.a4 : 347000, adv ? (adv.dispense ? 'Dispense : les acomptes versés couvrent l’impôt estimé' : adv.mod ? 'Limité sur conseil du cabinet (au lieu de 3 470 €)' : 'Paiement en ligne préparé par le cabinet') : 'Paiement en ligne préparé par le cabinet', adv && adv.dispense ? 'done' : 'todo', { v: 'dos', d, t: 'conseil' }, 'Fiscal');
    add('2027-12-15', 'CFE 2027 (solde)', 184600, 'Avis dans l’espace professionnel · prélèvement à l’échéance', 'todo', null, 'Fiscal');
    add('2027-12-21', 'TVA de novembre (CA3)', tvaDue(d), (tvaEst(d).snap ? '' : 'Estimation à date · ') + 'Préparée par le cabinet, télétransmise après votre accord', tvaSt(d) === 'acc' ? 'done' : 'todo', { v: 'dos', d, t: 'tva' }, 'Fiscal');
    add('2028-01-17', 'DSN de décembre', null, 'Déposée par le cabinet (le 15 tombe un samedi)', 'plan', { v: 'dos', d, t: 'paie' }, 'Social');
    add('2028-01-21', 'TVA de décembre (CA3)', null, 'Préparée par le cabinet', 'plan', { v: 'dos', d, t: 'tva' }, 'Fiscal');
    add('2028-05-03', 'Liasse fiscale 2027 (2065 et annexes)', null, 'Télétransmise par le cabinet · délai jusqu’au 18/05/2028 en EDI', 'plan', null, 'Fiscal');
    add('2028-05-15', 'Solde de l’impôt sur les sociétés 2027', null, 'Relevé de solde préparé par le cabinet', 'plan', { v: 'dos', d, t: 'conseil' }, 'Fiscal');
    add('2028-06-30', 'Approbation des comptes 2027', null, (S.jur['0427'].ag ? 'Assemblée prévue le ' + fd(S.jur['0427'].ag) : 'Dans les 6 mois de la clôture'), S.jur['0427'].ag ? 'done' : 'plan', { v: 'dos', d, t: 'juridique' }, 'Juridique');
  } else if (d === '0512') {
    const adv = S.adv['0512'];
    add('2027-12-15', 'Acompte d’impôt sur les sociétés n°4', adv ? adv.a4 : 394200, adv ? (adv.dispense ? 'Dispense : les acomptes versés couvrent l’impôt estimé' : adv.mod ? 'Limité sur conseil du cabinet (au lieu de 3 942 €)' : 'Paiement en ligne préparé par le cabinet') : 'Paiement en ligne préparé par le cabinet', adv && adv.dispense ? 'done' : 'todo', { v: 'dos', d, t: 'conseil' }, 'Fiscal');
    add('2027-12-15', 'CFE 2027 (solde)', 296000, 'Avis dans l’espace professionnel · prélèvement à l’échéance', 'todo', null, 'Fiscal');
    add('2027-12-17', 'TVA de novembre (CA3)', tvaDue(d), (tvaEst(d).snap ? '' : 'Estimation à date · ') + 'Préparée par le cabinet, télétransmise après votre accord', tvaSt(d) === 'acc' ? 'done' : 'todo', { v: 'dos', d, t: 'tva' }, 'Fiscal');
    add('2028-01-17', 'TVA de décembre (CA3)', null, 'Préparée par le cabinet', 'plan', null, 'Fiscal');
    add('2028-01-31', 'Taxe de séjour du 4e trimestre', null, 'Reversement à la commune (selon sa délibération)', 'plan', null, 'Local');
    add('2028-05-03', 'Liasse fiscale 2027 (2065 et annexes)', null, 'Télétransmise par le cabinet · délai jusqu’au 18/05/2028 en EDI', 'plan', null, 'Fiscal');
    add('2028-06-30', 'Approbation des comptes 2027', null, S.jur['0512'].ag ? 'Assemblée prévue le ' + fd(S.jur['0512'].ag) : 'Dans les 6 mois de la clôture', S.jur['0512'].ag ? 'done' : 'plan', { v: 'dos', d, t: 'juridique' }, 'Juridique');
  } else {
    add('2027-12-15', 'CFE 2027 (solde)', 51200, 'Avis dans l’espace professionnel', 'todo', null, 'Fiscal');
    add('2028-05-03', 'Déclaration 2035 des revenus 2027', null, 'Télétransmise par le cabinet · délai jusqu’au 18/05/2028 en EDI', 'plan', { v: 'dos', d, t: 'bnc' }, 'Fiscal');
    add('2028-05-31', 'Déclaration de revenus (2042 C PRO)', null, 'Report du bénéfice BNC, date selon le calendrier 2028', 'plan', null, 'Fiscal');
  }
  return L.sort((a, b) => a.dt.localeCompare(b.dt));
}

/* ------------------------------------------------------------------ tâches du cabinet (calculées) */
function tasksBase(per) {
  const t = [];
  for (const d of DLIST) {
    const D_ = DOS[d], L = S.L[d];
    if (can('prod')) {
      const pcs = S.PC.filter(p => p.d === d && p.st === 'todo' && pieceVisible(p));
      if (pcs.length) t.push({ d, pr: 2, tx: plural(pcs.length, 'pièce') + ' à comptabiliser', r: { v: 'dos', d, t: 'pieces' } });
      if (D_.kind === 'is' && bankOn(d)) { const n = bankLines(d).filter(b => b.st !== 'ok').length; if (n) t.push({ d, pr: 2, tx: plural(n, 'opération bancaire', 'opérations bancaires') + ' à rapprocher', r: { v: 'dos', d, t: 'banque' } }); }
      if (D_.kind === 'bnc' && L.st === 'liee') { const n = bankLines(d).filter(b => b.st !== 'ok').length; if (n) t.push({ d, pr: 2, tx: plural(n, 'opération') + ' à catégoriser', r: { v: 'dos', d, t: 'banque' } }); }
      const ans = S.req.filter(q => q.d === d && q.st === 'answered');
      ans.forEach(q => t.push({ d, pr: 1, tx: 'Réponse reçue : ' + q.ti, r: { v: 'dos', d, t: 'echanges' } }));
      if (D_.kind === 'is') {
        const st = tvaSt(d);
        if (st === 'todo') t.push({ d, pr: 3, tx: 'Préparer la TVA de novembre (échéance ' + fds('2027-12-' + D_.tvaDay) + ')', r: { v: 'dos', d, t: 'tva' } });
        if (st === 'prep') t.push({ d, pr: 2, tx: 'Envoyer la TVA de novembre au client pour accord', r: { v: 'dos', d, t: 'tva' } });
      }
      if (d === '0512' && !bankOn(d) && !S.req.some(q => q.d === d && q.ty === 'share' && q.st === 'open')) t.push({ d, pr: 3, tx: 'Proposer le partage de la banque (relevé de novembre manquant)', r: { v: 'dos', d, t: 'banque' } });
    }
    if (can('edi', 1) && D_.kind === 'is' && tvaSt(d) === 'okc') t.push({ d, pr: 0, tx: 'Accord du client reçu : télétransmettre la TVA de novembre', r: { v: 'dos', d, t: 'tva' } });
    if (can('invite', 1) && d === '0388' && L.st === 'autonome') t.push({ d, pr: 1, tx: 'Inviter le Dr A. K. à relier son espace Piliqi (relevés manquants)', r: { v: 'dos', d, t: 'syn' } });
    if (can('paie') && d === '0427') {
      const P_ = S.paie[d];
      if (P_.nov.dsn === 'prete') t.push({ d, pr: 1, tx: 'Déposer la DSN de novembre (échéance 15/12)', r: { v: 'dos', d, t: 'paie' } });
      if (P_.dec.vars && P_.dec.st === 'attente') t.push({ d, pr: 1, tx: 'Variables de décembre reçues : calculer les bulletins', r: { v: 'dos', d, t: 'paie' } });
      if (P_.dec.st === 'calc') t.push({ d, pr: 1, tx: 'Contrôler et publier les bulletins de décembre', r: { v: 'dos', d, t: 'paie' } });
    }
    if (can('jur') && D_.kind === 'is' && !S.jur[d].ag) t.push({ d, pr: 4, tx: 'Programmer l’approbation des comptes 2027', r: { v: 'dos', d, t: 'juridique' } });
    if (can('sign', 1) && d === '0388' && L.st === 'liee' && !S.sign['0388-lm2027'].cab) t.push({ d, pr: 1, tx: 'Signer la lettre de mission du Dr A. K.', r: { v: 'dos', d, t: 'mission' } });
  }
  return t.sort((a, b) => a.pr - b.pr);
}
function pieceVisible(p) {
  const L = S.L[p.d];
  if (L.st !== 'liee') return false;
  return p.src === 'pa' ? !!L.sh.fact : !!L.sh.pieces;
}
function dosVisible(d) {
  if (S.per === 'sarah') return d === '0427';
  return true;
}
