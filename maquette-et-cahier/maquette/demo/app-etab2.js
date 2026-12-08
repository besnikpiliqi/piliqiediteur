'use strict';
/* ==================================================================
   PANNEAU D'UN ÉTABLISSEMENT (suite) : Ma caisse / Les caisses, Clôtures,
   E-reporting, Caisse sécurisée, Télécharger les documents, Produits,
   Services, Fournisseurs, Factures d'achat, Avoirs fournisseur,
   Inventaire d'ouverture, Coordonnées, Équipe de l’établissement, Postes
   reconnus, Factures et devis, Prix de vente, Relances, La société.
   ================================================================== */

const MODE_ABR = { carte_bancaire: 'cb', especes: 'esp', cheque: 'chq', virement: 'vir', prelevement: 'vir' };
const joursDeVente = () => { const out = []; for (let j = DEBUT_DES_VENTES; j <= TODAY; j = addDays(j, 1)) if (estOuvre(j)) out.push(j); return out; };

/* ------------------------------------------------------------------ caisses personnelles : relevés, fermeture (ReleveCaisse, ModeFermetureCaisse) */
function fermeturesDe(M) { M.ferm = M.ferm || []; return M.ferm; }
function caissesOuvertes(d, g) {
  const M = etabData(d, g);
  if (M.clotJour.includes(TODAY)) return [];
  const vendus = [...new Set(M.docs.filter(x => x.at === TODAY && x.st === 'emise').map(x => x.par))];
  return vendus.filter(n => !fermeturesDe(M).some(f => f.jour === TODAY && f.n === n));
}
function releveDe(d, g, M, jour, n) {
  const docs = M.docs.filter(x => x.at === jour && x.par === n && x.st === 'emise'), ids = new Set(docs.map(x => x.id));
  const P = M.pays.filter(p => p.at === jour && p.par === n), par = {};
  P.forEach(p => { const k = MODE_ABR[p.mode]; par[k] = (par[k] || 0) + p.m; });
  const credit = M.avoirs.reduce((s, a) => s + a.al.filter(x => ids.has(x.f)).reduce((t, x) => t + x.m, 0), 0);
  const ttc = docs.reduce((s, x) => s + x.ttc, 0), enc = Object.values(par).reduce((s, v) => s + v, 0);
  const f = fermeturesDe(M).find(y => y.jour === jour && y.n === n), z = jour < TODAY ? clotureDuJour(d, g, M, jour) : null;
  const s = d + g + jour + n, auto = !f && !!z && tirage(s + 'f', 0, 7) === 0, resp = !f && !!z && !auto && tirage(s + 'r', 0, 5) === 0 && vendeursDeDepart(d, g).length > 1;
  const fin = f ? f.at : !z ? null : auto ? z.le.slice(0, 16) : jour + 'T19:' + String(tirage(s + 'h', 5, 55)).padStart(2, '0');
  const mode = f ? f.mode : jour === TODAY ? null : auto ? 'automatique' : resp ? 'responsable' : 'vendeur';
  const qui = f ? f.par : resp ? (responsableDe(d, g) || PER[DOS[d].dir].n) : n;
  const reste = docs.reduce((t, x) => t + etatFact(M, x).reste, 0);
  return { n, jour, deb: jour + 'T' + (docs[0] ? heureDe(docs[0]) : '09:00'), fin, mode, qui, nb: docs.length, ttc, par: ['cb', 'esp', 'chq', 'vir'].filter(k => par[k]).map(k => [k, par[k]]), enc, credit, reste };
}
const libFermeture = R => !R.mode ? fiBadge('Ouverte', 'success') : R.mode === 'automatique' ? 'Automatique, à la clôture de la journée' : R.mode === 'responsable' ? 'Par ' + esc(R.qui) + ' (responsable)' : 'Par le vendeur';
function relevesDuEtablissement(d, g, M, D, jours) {
  const out = [];
  for (const j of jours) {
    const noms = [...new Set(M.docs.filter(x => x.at === j && x.st === 'emise').map(x => x.par))];
    for (const n of noms) if (D.toutes || n === D.nom) out.push(releveDe(d, g, M, j, n));
  }
  return out;
}
/* l'espace de la société lit les mêmes relevés que l’établissement */
function relevesDuJour(d, g, jour) {
  if (jour > TODAY || !estOuvre(jour)) return [];
  const M = etabData(d, g), D = { toutes: true };
  return relevesDuEtablissement(d, g, M, D, [jour]).filter(R => R.fin).map(R => ({ n: R.n, deb: R.deb, fin: R.fin, mode: R.mode === 'automatique' ? 'Fermée automatiquement' : R.mode === 'responsable' ? 'Fermée par ' + R.qui : 'Fermée par le vendeur', nb: R.nb, ttc: R.ttc, par: R.par, credit: R.credit, reste: R.reste }));
}
function pgReleves(d, g, D, M, r) {
  S.relj = S.relj || {}; const jour = S.relj[S.per + g] || '';
  const jours = jour ? [jour] : joursDeVente().slice(-7).reverse();
  const R = relevesDuEtablissement(d, g, M, D, jours), ouvertes = caissesOuvertes(d, g), moiOuvert = ouvertes.includes(D.nom);
  const acts = (D.vente && moiOuvert ? fiBtn('Fermer ma caisse', 'relfermer', {}, { c: 'gray' }) : '') + (D.toutes && D.cloture && ouvertes.filter(n => n !== D.nom).length ? fiBtn('Fermer la caisse d’un vendeur', 'relfermerv', {}, { c: 'gray' }) : '');
  let h = `<div class="pg-filtres pg-mb"><label><span>Journée</span><span class="fi-in"><input type="date" value="${esc(jour)}" max="${TODAY}" min="2027-10-01" data-c="relj"></span></label><p class="pg-gris">${jour ? '' : 'Sans journée choisie : les sept dernières journées de vente. '}Chaque vendeur a sa propre caisse : elle s’ouvre à sa première vente et se ferme quand il le décide, au plus tard à la clôture de la journée.</p></div>`;
  h += fiTable({ id: 'liste-releves', rows: R, empty: 'Aucun relevé de caisse', eicon: 'banknotes', cols: [{ h: 'Vendeur', k: x => esc(x.n) }, { h: 'Depuis', k: x => dhm(x.deb) }, { h: 'Jusqu’à', k: x => x.fin ? dhm(x.fin) : '<span class="ph">—</span>' }, { h: 'Fermeture', k: libFermeture }, { h: 'Ventes', c: 'r', k: x => x.nb }, { h: 'TTC vendu', c: 'r', k: x => enEuros(x.ttc) }, { h: 'Encaissé', c: 'r', k: x => encaisseHtml(x.par) }, { h: 'Crédit d’avoir', c: 'r', k: x => enEuros(x.credit) }, { h: 'Reste dû', c: 'r', k: x => enEuros(x.reste) }] });
  return fiPage(D.toutes ? 'Les caisses' : 'Ma caisse', h, { acts });
}
CH.relj = affichage(el => { S.relj = S.relj || {}; S.relj[S.per + route().g] = el.value; render(); });
A.relfermer = affichage(() => fiConfirm({ f: 'relfermer', h: 'Fermer ma caisse', icon: 'h-lock', submit: 'Fermer ma caisse', body: '<p class="fi-desc">Votre relevé s’arrête maintenant : vos ventes suivantes ouvriront une nouvelle caisse. Vérifiez le contenu de votre tiroir avec le relevé.</p>' }));
F.relfermer = ecrit('transition.md', () => { const { M } = ctxEtab(), n = PER[S.per].n; fermeturesDe(M).push({ jour: TODAY, n, at: stamp().slice(0, 16), mode: 'vendeur', par: n }); journalEtab(M, 'Caisse fermée', n, null, 'Par le vendeur'); closeModal(); render(); fiNotify('Votre caisse est fermée.'); });
A.relfermerv = ecrit('transition.md', () => { const { d, g } = ctxEtab(), L = caissesOuvertes(d, g).filter(n => n !== PER[S.per].n); fiModal({ f: 'relfermerv', h: 'Fermer la caisse d’un vendeur', submit: 'Fermer sa caisse', body: `<p class="fi-desc">Pour un vendeur parti sans fermer la sienne. Son relevé s’arrête maintenant et porte votre nom.</p>${fx.sel('n', 'Vendeur', L.map(n => [n, n]), { req: 1 })}` }); });
F.relfermerv = ecrit('transition.md', f => { const { M } = ctxEtab(), n = fval(f, 'n'); if (!n) return fiRefuse('Choisissez le vendeur.'); fermeturesDe(M).push({ jour: TODAY, n, at: stamp().slice(0, 16), mode: 'responsable', par: PER[S.per].n }); journalEtab(M, 'Caisse fermée', PER[S.per].n, null, 'Caisse de ' + n); closeModal(); render(); fiNotify('Caisse de ' + esc(n) + ' fermée'); });

/* ------------------------------------------------------------------ clôtures de caisse (ClotureCaisseResource) : une par journée, à minuit au plus tard */
function cloturesDe(d, g, M) {
  const out = []; let seq = tirage(g + 'Z', 180, 240), gtr = tirage(g + 'gt', 12000000, 30000000), gta = gtr + tirage(g + 'gta', 300000, 900000);
  for (const j of joursDeVente()) {
    if (j === TODAY && !M.clotJour.includes(TODAY)) break;
    const T = M.docs.filter(x => x.at === j && x.st === 'emise'), A2 = M.avoirs.filter(a => a.at === j);
    const somme = L => L.reduce((s, x) => ({ n: s.n + 1, ht: s.ht + x.ht, tva: s.tva + x.tva, ttc: s.ttc + x.ttc }), { n: 0, ht: 0, tva: 0, ttc: 0 });
    const tk = somme(T.filter(x => x.ty === 'ticket')), fa = somme(T.filter(x => x.ty === 'facture')), av = somme(A2);
    const P = M.pays.filter(p => p.at === j), enc = {};
    P.forEach(p => { const e = enc[p.mode] || (enc[p.mode] = { n: 0, cp: 0, m: 0 }); if (p.cp) e.cp++; else e.n++; e.m += p.m; });
    const net = tk.ttc + fa.ttc - av.ttc; gtr += net; gta += tk.ttc + fa.ttc + av.ttc;
    const z = clotureDuJour(d, g, M, j);
    out.push({ id: 'z' + j, num: 'Z-' + g + '-' + j.slice(0, 4) + '-' + String(++seq).padStart(4, '0'), jour: j, tk, fa, av, ttc: net, enc, encT: P.reduce((s, p) => s + p.m, 0), par: z.par, le: z.le, gtr, gta });
  }
  return out;
}
/* qui clôture une journée passée : son responsable vers 20 h, sinon la clôture automatique de minuit */
const responsableDe = (d, g) => ((MEMBRES0[d] || []).find(m => m.role === 'membre' && m.mg === g && m.rm === 'resp' && m.st === 'actif' && m.last) || {}).n || null;
function clotureDuJour(d, g, M, j) {
  const man = (M.clotMan || {})[j]; if (man) return { par: man.par, le: man.at };
  const resp = responsableDe(d, g);
  if (!resp || tirage(d + g + j + 'za', 0, 3) === 0) return { par: null, le: addDays(j, 1) + 'T00:00:0' + tirage(j, 1, 9) };
  return { par: resp, le: j + 'T19:' + tirage(d + g + j + 'zh', 56, 59) + ':' + String(tirage(j + g, 10, 59)) };
}
A.zclot = ecrit('transition.md', () => {
  const { d, g, M } = ctxEtab(), T = M.docs.filter(x => x.at === TODAY && x.st === 'emise' && x.ty === 'ticket'), tot = T.reduce((s, x) => s + x.ttc, 0), ouv = caissesOuvertes(d, g);
  fiConfirm({ f: 'zclot', h: 'Clôturer la journée', icon: 'h-lock', ic: 'warning', sc: 'warning', submit: 'Clôturer la journée', body: `<p class="fi-desc">${fd(TODAY)} : ${T.length ? plur(T.length, 'vente', 'ventes') + ' au comptoir pour un total de ' + enEuros(tot) + '.' : 'aucune vente au comptoir, la clôture sera créée à zéro.'}</p>${ouv.length ? `<p class="fi-desc">Caisses personnelles encore ouvertes, qui seront fermées automatiquement : ${esc(ouv.join(', '))}.</p>` : ''}<p class="fi-desc">La clôture est définitive : plus aucune vente ce jour-là, et ses totaux entrent dans les grands totaux perpétuels.</p>` });
});
F.zclot = ecrit('transition.md', () => {
  const { d, g, M } = ctxEtab(), at = stamp().slice(0, 19);
  caissesOuvertes(d, g).forEach(n => fermeturesDe(M).push({ jour: TODAY, n, at: at.slice(0, 16), mode: 'automatique', par: null }));
  M.clotJour.push(TODAY); M.clotMan = M.clotMan || {}; M.clotMan[TODAY] = { par: PER[S.per].n, at };
  journalEtab(M, 'Clôture de la journée', PER[S.per].n, 'Journée du ' + fd(TODAY), '');
  closeModal(); render(); fiNotify('La journée du ' + fd(TODAY) + ' est clôturée.');
});
function pgCloture(d, g, D, M, r) {
  const z = cloturesDe(d, g, M).find(x => x.id === r.x); if (!z) return fiPage('Clôture', fiSec('', '<p>Cette clôture n’existe pas.</p>'));
  const ligne = (lab, s, neg) => `<tr><td>${lab}</td><td class="r">${s.n}</td><td class="r">${enEuros(neg ? -s.ht : s.ht)}</td><td class="r">${enEuros(neg ? -s.tva : s.tva)}</td><td class="r">${enEuros(neg ? -s.ttc : s.ttc)}</td></tr>`;
  const net = { n: z.tk.n + z.fa.n + z.av.n, ht: z.tk.ht + z.fa.ht - z.av.ht, tva: z.tk.tva + z.fa.tva - z.av.tva, ttc: z.ttc };
  let h = fiSec('Clôture', fiIl([['Numéro', esc(z.num)], ['Journée clôturée', fd(z.jour)], ['Clôturée le', dhm(z.le)], ['Déclenchée par', z.par ? esc(z.par) : null, 'Automatique (planifiée à minuit)']], 2));
  h += fiSec('Ventes et avoirs', `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Rubrique</th><th class="r">Nombre</th><th class="r">Total HT</th><th class="r">TVA</th><th class="r">Total TTC</th></tr></thead><tbody>${ligne('Tickets', z.tk)}${ligne('Factures', z.fa)}${ligne('Avoirs', z.av, true)}<tr class="tot"><td><b>Total de la journée</b></td><td class="r">${net.n}</td><td class="r">${enEuros(net.ht)}</td><td class="r">${enEuros(net.tva)}</td><td class="r"><b>${enEuros(net.ttc)}</b></td></tr></tbody></table></div>`);
  const E = Object.entries(z.enc);
  h += fiSec('Encaissements', E.length ? `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Mode de paiement</th><th class="r">Paiements</th><th class="r">Contre-passations</th><th class="r">Montant encaissé</th></tr></thead><tbody>${E.map(([k, e]) => `<tr><td>${MODES_PAIEMENT[k][0]}</td><td class="r">${e.n}</td><td class="r">${e.cp}</td><td class="r">${enEuros(e.m)}</td></tr>`).join('')}<tr class="tot"><td><b>Total</b></td><td></td><td></td><td class="r"><b>${enEuros(z.encT)}</b></td></tr></tbody></table></div>` : '<p class="pg-gris">Aucun encaissement ce jour-là.</p>');
  h += fiSec('Grands totaux', fiIl([['Grand total perpétuel réel', enEuros(z.gtr)], ['Grand total perpétuel absolu', enEuros(z.gta)]], 2), { d: 'Cumulés depuis la première vente de l’établissement, jamais remis à zéro : le réel retranche les avoirs, l’absolu les ajoute en valeur absolue.' });
  return fiPage('Clôture ' + esc(z.num), h, { bc: [['Clôtures de caisse', JSON.parse(RM('clotures'))], [z.num, null]], acts: fiBtn('Télécharger le PDF', 'pdf', {}, { c: 'gray', icon: 'download' }) });
}

/* ------------------------------------------------------------------ e-reporting des ventes aux particuliers (EReportingResource), aperçu non transmis */
function ereportsDe(d, g, M) {
  const out = []; let seq = 0;
  for (const j of joursDeVente()) {
    if (j >= TODAY) break;
    const docs = M.docs.filter(x => x.at === j && x.st === 'emise' && (x.cl == null || (M.clients.find(c => c.id === x.cl) || {}).type === 'part'));
    const avs = M.avoirs.filter(a => a.at === j && (a.cl == null || (M.clients.find(c => c.id === a.cl) || {}).type === 'part'));
    if (!docs.length && !avs.length) continue;
    const T = {};
    const ajoute = (L, signe) => L.forEach(l => { const serv = l.ref === 'Service', k = (serv ? 'TPS1' : 'TLB1') + ':' + l.t, c = calcLigne(l), e = T[k] || (T[k] = { cat: serv ? 'TPS1' : 'TLB1', t: l.t, ht: 0, tva: 0 }); e.ht += signe * c.ht; e.tva += signe * c.tva; });
    docs.forEach(x => ajoute(x.L, 1)); avs.forEach(a => ajoute(a.L, -1));
    const lignes = Object.values(T).sort((a, b) => a.cat.localeCompare(b.cat) || b.t - a.t);
    const servIds = new Set(docs.filter(x => x.L.some(l => l.ref === 'Service')).map(x => x.id));
    const encServ = M.pays.filter(p => p.at === j && p.al.some(a => servIds.has(a.f))).reduce((s, p) => s + p.m, 0);
    out.push({ id: 'er' + j, num: 'ER-' + g + '-' + j.slice(0, 4) + '-' + String(++seq).padStart(4, '0'), jour: j, lignes, ht: lignes.reduce((s, x) => s + x.ht, 0), tva: lignes.reduce((s, x) => s + x.tva, 0), encServ });
  }
  return out;
}
function pgEreport(d, g, D, M, r) {
  const x = ereportsDe(d, g, M).find(y => y.id === r.x); if (!x) return fiPage('E-reporting', fiSec('', '<p>Cette journée n’existe pas.</p>'));
  const z = cloturesDe(d, g, M).find(y => y.jour === x.jour);
  let h = fiSec('Journée', fiIl([['Journée', fd(x.jour)], ['Numéro', esc(x.num)], ['Statut', fiBadge('Aperçu, non transmis', 'gray')]], 3));
  h += fiSec('Aperçu de l’e-reporting (non transmis)', `<h4 class="pg-h4">Totaux journaliers</h4><div class="pg-tw"><table class="pg-t"><thead><tr><th>Date</th><th>Catégorie</th><th class="r">Taux</th><th class="r">Base HT</th><th class="r">TVA</th><th>Motif</th></tr></thead><tbody>${x.lignes.map(l => `<tr><td>${fd(x.jour)}</td><td><abbr title="${l.cat === 'TLB1' ? 'Livraisons de biens soumises à la TVA' : 'Prestations de services soumises à la TVA'}">${l.cat}</abbr></td><td class="r">${tauxTxt(l.t)}</td><td class="r">${enEuros(l.ht)}</td><td class="r">${enEuros(l.tva)}</td><td><span class="ph">—</span></td></tr>`).join('')}</tbody></table></div>`
    + fiIl([['Total déclaré', enEuros(x.ht) + ' HT · ' + enEuros(x.tva) + ' de TVA'], ['Contrôle', z ? 'Égal aux ventes aux particuliers de la clôture ' + esc(z.num) + ', moins leurs avoirs' : null], ['Encaissements des prestations de services', x.encServ ? enEuros(x.encServ) : null, 'Aucun']], 1));
  return fiPage('E-reporting du ' + fd(x.jour), h, { bc: [['E-reporting', JSON.parse(RM('ereporting'))], [fd(x.jour), null]] });
}

/* ------------------------------------------------------------------ caisse sécurisée : registre signé des événements (RegistreCaisseResource) */
function empreinte(s) { let out = ''; for (let i = 0; i < 8; i++) { let h = 2166136261 ^ i; for (const c of s + i) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } out += (h >>> 0).toString(16).padStart(8, '0'); } return out; }
function registreDe(d, g, M) {
  const E = [];
  M.docs.filter(x => x.st === 'emise').forEach(x => E.push({ ch: x.ty === 'ticket' ? 'Tickets' : 'Factures', code: x.ty === 'ticket' ? 'TICKET_EMIS' : 'FACTURE_EMISE', at: x.at + 'T' + heureDe(x) + ':0' + (x.id.length % 10), op: x.par, doc: x.num, info: enEuros(x.ttc) }));
  M.avoirs.forEach(a => E.push({ ch: 'Avoirs', code: 'AVOIR_EMIS', at: a.at + 'T17:1' + (a.id.length % 10) + ':00', op: a.par, doc: a.num, info: enEuros(a.ttc) }));
  M.pays.forEach(p => { const x = M.docs.find(y => p.al[0] && y.id === p.al[0].f); E.push({ ch: 'Paiements', code: p.cp ? 'CONTRE_PASSATION' : 'PAIEMENT', at: p.at + 'T' + (x && x.at === p.at ? heureDe(x) : '15:00') + ':3' + (p.id.length % 10), op: p.par, doc: p.al.map(a => numDoc(M, a.f)).join(', '), info: enEuros(p.m) }); });
  cloturesDe(d, g, M).forEach(z => E.push({ ch: 'Clôtures', code: 'CLOTURE_JOURNEE', at: z.le.length > 16 ? z.le : z.le + ':00', op: z.par || 'Automatique', doc: z.num, info: enEuros(z.ttc) }));
  M.journal.forEach(j => E.push({ ch: 'Événements', code: { 'Abandon de vente': 'ABANDON_VENTE', 'Caisse fermée': 'FERMETURE_CAISSE', 'Clôture de la journée': 'CLOTURE_DEMANDEE' }[j.type] || 'EVENEMENT', at: j.at, op: j.op, doc: j.doc || '', info: j.type + (j.info ? ' · ' + j.info : '') }));
  E.push({ ch: 'Événements', code: 'OUVERTURE_REGISTRE', at: '2027-01-15T08:00:00', op: PER[DOS[d].dir].n, doc: '', info: 'Ouverture du registre de l’établissement' });
  E.sort((a, b) => a.at.localeCompare(b.at));
  const seq = {}; let prec = '0'.repeat(64);
  E.forEach((e, i) => { seq[e.ch] = (seq[e.ch] || 0) + 1; e.seq = seq[e.ch]; e.id = 'r' + i; e.prec = prec; e.sig = empreinte(g + e.ch + e.seq + e.at + e.doc + e.info + prec); prec = e.sig; });
  return E;
}
const CHAINES = ['Tickets', 'Factures', 'Avoirs', 'Paiements', 'Clôtures', 'Événements'];
function pgRegistre(d, g, D, M, r) {
  S.regf = S.regf || {}; const f = S.regf[S.per + g] || {};
  const all = registreDe(d, g, M), rows = all.filter(e => (!f.ch || e.ch === f.ch) && (!f.du || e.at.slice(0, 10) >= f.du) && (!f.au || e.at.slice(0, 10) <= f.au) && (!f.code || e.code.includes(f.code.toUpperCase()))).reverse();
  const codes = [...new Set(all.map(e => e.code))].sort();
  const filtres = `<div class="pg-filtres pg-mb"><label><span>Chaîne</span><span class="fi-in"><select data-c="regf" data-k="ch"><option value="">Toutes</option>${CHAINES.map(c => `<option${f.ch === c ? ' selected' : ''}>${c}</option>`).join('')}</select></span></label><label><span>Du</span><span class="fi-in"><input type="date" value="${esc(f.du || '')}" data-c="regf" data-k="du"></span></label><label><span>Au</span><span class="fi-in"><input type="date" value="${esc(f.au || '')}" data-c="regf" data-k="au"></span></label><label><span>Code de l’événement</span><span class="fi-in"><select data-c="regf" data-k="code"><option value="">Tous</option>${codes.map(c => `<option${f.code === c ? ' selected' : ''}>${c}</option>`).join('')}</select></span></label></div>`;
  const vue = rows.slice(0, 100);
  return fiPage('Caisse sécurisée', filtres + fiTable({ id: 'liste-registre', rows: vue, empty: 'Aucun enregistrement', eicon: 'shield', cols: [{ h: 'Chaîne', k: e => esc(e.ch) }, { h: 'Séquence', c: 'r', k: e => e.seq }, { h: 'Type ou code', k: e => `<code class="pg-code">${esc(e.code)}</code>` }, { h: 'Horodatage', k: e => dhm(e.at) + e.at.slice(16, 19) }, { h: 'Opérateur', k: e => esc(e.op) }, { h: 'Document', k: e => esc(e.doc || '—') }, { h: 'Signature', k: e => `<code class="pg-code">${e.sig.slice(0, 12)}…</code>` }], ra: e => fiLink('Afficher', 'go', { r: RM('registre', { x: e.id }) }, { icon: 'eye' }) }) + (rows.length > 100 ? `<p class="pg-gris pg-mt">Les 100 plus récents sur ${rows.length} : affinez par la chaîne, la période ou le code.</p>` : ''),
    { acts: fiBtn('Vérifier l’intégrité', 'regverif', {}, { c: 'gray', icon: 'shield' }) + fiBtn('Exporter le journal (CSV)', 'regexp', {}, { c: 'gray', icon: 'download' }) });
}
CH.regf = affichage(el => { S.regf = S.regf || {}; const k = S.per + route().g; S.regf[k] = Object.assign(S.regf[k] || {}, { [el.dataset.k]: el.value }); render(); });
A.regverif = affichage(() => fiModal({ f: 'regverif', h: 'Vérifier l’intégrité de la caisse sécurisée', submit: 'Vérifier', body: `<p class="fi-desc">PILIQI recalcule la signature de chaque enregistrement et vérifie qu’elle s’enchaîne à la précédente, sans trou dans les séquences.</p>${fx.tg('complet', 'Vérification complète', { help: 'Depuis l’ouverture du registre. Sans elle, les 30 derniers jours.' })}` }));
F.regverif = ecrit('transition.md', f => { const { d, g, M } = ctxEtab(), E = registreDe(d, g, M), n = f.get('complet') ? E.length : E.filter(e => e.at >= addDays(TODAY, -30)).length; closeModal(); fiNotify('Intégrité vérifiée : aucune anomalie', 'success', plur(n, 'enregistrement contrôlé', 'enregistrements contrôlés') + '.'); });
A.regexp = affichage(() => fiModal({ f: 'regexp', h: 'Exporter le journal (CSV)', submit: 'Exporter', body: fx.grid(2, fx.text('du', 'Du', { type: 'date', val: addDays(TODAY, -30), req: 1 }), fx.text('au', 'Au', { type: 'date', val: TODAY, req: 1 })) + '<p class="fi-desc">Toutes les chaînes, dans l’ordre des signatures, avec la signature précédente de chaque ligne : le fichier se vérifie hors de PILIQI.</p>' }));
F.regexp = ecrit('transition.md', f => {
  const { d, g, M } = ctxEtab(), du = fval(f, 'du'), au = fval(f, 'au');
  if (!du || !au || du > au) return fiRefuse('Choisissez une période : son premier jour, puis son dernier.');
  const E = registreDe(d, g, M).filter(e => e.at.slice(0, 10) >= du && e.at.slice(0, 10) <= au);
  journalEtab(M, 'Export du journal', PER[S.per].n, null, du + ' → ' + au);
  closeModal(); fiNotify('Journal exporté : ' + plur(E.length, 'ligne', 'lignes') + '.', 'success', 'Dans la maquette, aucun fichier n’est produit : dans PILIQI, le CSV porte chaque ligne avec sa signature et la précédente.');
});
function pgEnreg(d, g, D, M, r) {
  const e = registreDe(d, g, M).find(y => y.id === r.x); if (!e) return fiPage('Enregistrement', fiSec('', '<p>Cet enregistrement n’existe pas.</p>'));
  const contenu = JSON.stringify({ établissement: g, chaine: e.ch, sequence: e.seq, code: e.code, horodatage: e.at, operateur: e.op, document: e.doc || null, detail: e.info, signature_precedente: e.prec }, null, 2);
  const h = fiSec('Enregistrement', fiIl([['Chaîne', esc(e.ch)], ['Séquence', e.seq], ['Type ou code', `<code class="pg-code">${esc(e.code)}</code>`], ['Horodatage', dhm(e.at) + e.at.slice(16, 19)], ['Opérateur', esc(e.op)], ['Document', e.doc ? esc(e.doc) : null], ['Détail', esc(e.info)]], 2))
    + fiSec('Trace technique', fiIl([['Poste', 'Caisse 1'], ['Adresse IP', '192.0.2.' + tirage(e.id, 10, 200)], ['Navigateur', 'Chrome sur Windows']], 3))
    + fiSec('Signature', fiIl([['Algorithme', 'Ed25519 sur SHA-256'], ['Version du module fiscal', '1.4.0'], ['Clé de signature', 'cle-' + g.toLowerCase() + '-2027-01'], ['Signature précédente', `<code class="pg-code pg-wrap">${e.prec}</code>`], ['Signature', `<code class="pg-code pg-wrap">${e.sig}</code>`]], 1))
    + fiSec('Contenu signé', `<pre class="pg-pre">${esc(contenu)}</pre>`);
  return fiPage('Enregistrement ' + esc(e.ch) + ' n° ' + e.seq, h, { bc: [['Caisse sécurisée', JSON.parse(RM('registre'))], [e.ch + ' n° ' + e.seq, null]] });
}

/* ------------------------------------------------------------------ Télécharger les documents : depuis l’établissement, ce seul établissement ; les documents viennent des données de l’établissement */
const etatDLSoc = etatDL;
etatDL = function (d) {
  const r = route();
  if (r.v !== 'm') return etatDLSoc(d);
  S.dl = S.dl || {}; const k = S.per + ':' + d + ':' + r.g;
  if (!S.dl[k]) { const [du, au] = bornesDuRaccourci('mois_dernier'); S.dl[k] = { du, au, types: TYPES_DL.map(t => t[0]), orig: 'toutes', pm: false, chst: 'validees', socCh: false, etabs: [r.g], sel: [], fmt: 'zip', page: 1 }; }
  S.dl[k].etabs = [r.g];
  return S.dl[k];
};
const pgTelechargerSoc = pgTelecharger;
pgTelecharger = function (d, r, mode) {
  const h = pgTelechargerSoc(d);
  if (mode !== 'etab') return h;
  return h.replace(/<fieldset class="pg-fs"><legend>Établissements<\/legend>[\s\S]*?<\/div><\/fieldset>/, `<p class="pg-mt"><b>Établissement :</b> ${esc(etabLab(d, r.g))} (${esc(r.g)})</p>`);
};
documentsTrouves = function (d) {
  const E = etatDL(d), out = [];
  if (!E.du || !E.au || E.du > E.au) return out;
  const dans = j => j >= E.du && j <= E.au;
  for (const g of E.etabs) {
    if (!etablissementsDeLaPortee(d).includes(g)) continue;
    const M = etabData(d, g), nm = etabLab(d, g);
    if (E.types.includes('ventes')) M.docs.filter(x => x.st === 'emise' && dans(x.at)).forEach(x => out.push({ k: 'V' + g + x.id, ty: 'ventes', mg: nm, num: x.num, j: x.at, tiers: nomClient(M, x.cl), ttc: x.ttc }));
    if (E.types.includes('avoirs')) M.avoirs.filter(a => dans(a.at)).forEach(a => out.push({ k: 'A' + g + a.id, ty: 'avoirs', mg: nm, num: a.num, j: a.at, tiers: nomClient(M, a.cl), ttc: -a.ttc }));
    if (E.types.includes('clotures')) cloturesDe(d, g, M).filter(z => dans(z.jour)).forEach(z => out.push({ k: 'Z' + g + z.jour, ty: 'clotures', mg: nm, num: z.num, j: z.jour, tiers: null, ttc: z.ttc }));
    const ach = (x, ty, num, j, ttc) => { const auto = x.src === 'api', pm = !auto && !x.piece; if (E.orig === 'manuelle' && auto || E.orig === 'auto' && !auto) return; if (E.pm && !pm) return; out.push({ k: ty + g + x.id, ty, mg: nm, num, j, tiers: nomFour(M, x.four), ttc, origine: auto ? 'Reçue automatiquement' : 'Saisie manuelle', pm }); };
    if (E.types.includes('achats')) M.achats.filter(x => x.st === 'validee' && dans(x.date)).forEach(x => ach(x, 'achats', x.num, x.date, x.ttc));
    if (E.types.includes('avf')) M.avf.filter(a => dans(a.at)).forEach(a => { const x = M.achats.find(y => y.id === a.achat) || {}; ach(Object.assign({}, x, { id: a.id, piece: true }), 'avf', a.num, a.at, -a.ttc); });
    if (E.types.includes('enc')) { const P = M.pays.filter(p => dans(p.at)); if (P.length) out.push({ k: 'E' + g + E.du, ty: 'enc', mg: nm, num: 'Encaissements ' + fd(E.du) + ' – ' + fd(E.au > TODAY ? TODAY : E.au), j: E.au > TODAY ? TODAY : E.au, tiers: null, ttc: P.reduce((s, p) => s + p.m, 0) }); }
  }
  if (E.types.includes('charges')) chargesCh(d).filter(x => (E.chst === 'toutes' || x.st === 'ok') && (x.mg ? E.etabs.includes(x.mg) : E.socCh) && x.ym >= E.du.slice(0, 7) && x.ym <= E.au.slice(0, 7))
    .forEach(x => out.push({ k: 'C' + x.id, ty: 'charges', mg: x.mg ? etabLab(d, x.mg) : 'Toute la société', num: x.num || '—', j: x.dt || x.ym + '-01', tiers: x.four || null, ttc: x.ttc || 0, pm: !x.fn }));
  return out.sort((a, b) => a.j.localeCompare(b.j) || a.num.localeCompare(b.num));
};

/* ------------------------------------------------------------------ produits (ProduitResource) */
const etatStock = p => !p.suivi ? 'non' : p.stock <= 0 ? 'rupture' : p.stock <= p.seuil ? 'bas' : 'ok';
const ST_STOCK = { ok: ['En stock', 'success'], bas: ['Stock bas', 'warning'], rupture: ['En rupture', 'danger'], non: ['Non suivi', 'gray'] };
function pgProduitForm(d, g, D, M, p) {
  if (!D.achats) return fi403();
  const neuf = !p.id;
  const body = fiSec('Produit', fx.grid(2, fx.text('ref', 'Référence', { max: 50, val: p.ref, dis: !neuf, help: neuf ? 'Laissez vide pour une référence générée automatiquement.' : 'La référence ne change plus après la création.' }), fx.text('cb', 'Code-barres', { max: 32, mode: 'numeric', val: p.cb }), fx.text('nom', 'Nom', { req: 1, max: 255, val: p.nom, full: 1 }), fx.text('taille', 'Taille', { max: 50, val: p.taille }), fx.text('couleur', 'Couleur', { max: 50, val: p.couleur })))
    + fiSec('Prix', fx.grid(2, fx.text('pu', 'Prix de vente TTC', { req: 1, mode: 'decimal', sfx: '€', val: p.pu != null ? n2(p.pu) : '' }), fx.sel('t', 'Taux de TVA (%)', tauxPossibles(d, g).map(t => [t, tauxTxt(t)]), { val: p.t != null ? p.t : tauxPossibles(d, g)[0], req: 1 }), fx.ph('CMUP HT', p.id ? enEuros(p.cmup) : '—', { help: 'Le coût moyen unitaire pondéré, recalculé à chaque facture d’achat validée.' })))
    + fiSec('Stock', fx.grid(2, fx.tg('suivi', 'Suivre le stock', { on: p.suivi !== false }), fx.text('seuil', 'Seuil d’alerte', { mode: 'numeric', val: p.seuil != null ? p.seuil : 3, help: 'Une alerte part quand le stock descend à ce niveau.' }), fx.sel('four', 'Fournisseur', M.fours.map(x => [x.id, x.nom]), { val: p.four, ph: 'Aucun', help: 'Celui de sa dernière facture d’achat validée ; vous pouvez le changer.' }), fx.ph('Stock actuel', p.id ? String(p.stock) : '0', { help: 'Il ne se modifie pas ici : il bouge par les factures d’achat, l’inventaire d’ouverture, les ventes et les avoirs.' })));
  return fiPage(neuf ? 'Nouveau produit' : 'Modifier ' + esc(p.nom), `<form data-f="prsave" class="fi-form pg-stack" novalidate>${fx.hid('id', p.id || '')}${body}<div class="pg-btns">${fiBtn(neuf ? 'Créer' : 'Sauvegarder les modifications', '', {}, { submit: 1 })}${fiBtn('Annuler', 'go', { r: RM('produits', p.id ? { x: p.id } : {}) }, { c: 'gray' })}</div></form>`, { bc: [['Produits', JSON.parse(RM('produits'))], [neuf ? 'Créer' : p.nom, null]] });
}
function tauxPossibles(d, g) { return /Martinique|Guadeloupe|Réunion/.test(etabFiche(d, g).terr) ? [8.5, 2.1, 1.05, 0] : [20, 10, 5.5, 2.1, 0]; }
F.prsave = ecrit('transition.md', f => {
  const { d, g, M } = ctxEtab(), id = fval(f, 'id'), nom = fval(f, 'nom'), pu = lireEuros(fval(f, 'pu'));
  if (!nom) return fiRefuse('Saisissez le nom du produit.');
  if (!(pu > 0)) return fiRefuse('Saisissez le prix de vente TTC.');
  const cb = fval(f, 'cb');
  if (cb && M.produits.some(p => p.cb === cb && p.id !== id)) return fiRefuse('Ce code-barres est déjà celui d’un autre produit de l’établissement.');
  let p = M.produits.find(x => x.id === id);
  if (!p) { const ref = (fval(f, 'ref') || 'PRD-' + String(M.produits.length + 1).padStart(5, '0')).toUpperCase(); if (M.produits.some(x => x.ref === ref)) return fiRefuse('Cette référence existe déjà dans l’établissement.'); p = { id: 'p' + uid('n'), ref, stock: 0, cmup: 0, arch: false }; M.produits.push(p); }
  Object.assign(p, { nom, cb, taille: fval(f, 'taille'), couleur: fval(f, 'couleur'), pu, t: +fval(f, 't'), suivi: !!f.get('suivi'), seuil: Math.max(0, +fval(f, 'seuil') || 0), four: fval(f, 'four') || null });
  void d; void g;
  go(JSON.parse(RM('produits', { x: p.id }))); fiNotify(id ? 'Sauvegardé' : 'Produit créé');
});
function pgProduit(d, g, D, M, r) {
  if (r.x === 'new') return pgProduitForm(d, g, D, M, {});
  const p = M.produits.find(x => x.id === r.x); if (!p) return fiPage('Produit', fiSec('', '<p>Ce produit n’existe pas.</p>'));
  if (r.e && !p.occ) return pgProduitForm(d, g, D, M, p);
  const mv = [];
  M.achats.filter(a => a.st === 'validee').forEach(a => a.L.filter(l => l.k === p.id).forEach(l => mv.push({ at: a.val, lab: 'Facture d’achat ' + a.num, q: l.q })));
  M.docs.filter(x => x.st === 'emise').forEach(x => x.L.filter(l => l.k === p.id).forEach(l => mv.push({ at: x.at, lab: (x.ty === 'ticket' ? 'Ticket ' : 'Facture ') + x.num, q: -l.q })));
  M.avoirs.forEach(a => a.L.filter(l => l.k === p.id).forEach(l => mv.push({ at: a.at, lab: 'Avoir ' + a.num, q: l.q })));
  M.inv.filter(i => i.st === 'valide').forEach(i => i.L.filter(l => l.k === p.id).forEach(l => mv.push({ at: i.le, lab: 'Inventaire d’ouverture ' + i.num, q: l.q })));
  if (p.occ && p.occ.lot) { const a = M.achats.find(x => x.id === p.occ.ach); mv.push({ at: p.cree || TODAY, lab: 'Livre de police n° ' + p.occ.lp + (a ? ' · lot de la facture d’achat ' + a.num : ''), q: 1 }); }
  mv.sort((a, b) => b.at.localeCompare(a.at));
  const h = (p.occ ? sectionObjet(d, g, M, p) : '') + fiSec('Produit', fiIl([['Référence', esc(p.ref)], ['Code-barres', p.cb ? esc(p.cb) : null], ['Nom', esc(p.nom)], ['Taille', p.taille ? esc(p.taille) : null], ['Couleur', p.couleur ? esc(p.couleur) : null], ['Prix de vente TTC', p.pu == null ? fiBadge('Prix à fixer', 'warning') : enEuros(p.pu)], ['Taux de TVA', p.occ && p.occ.reg === 'marge' ? 'TVA sur la marge' : tauxTxt(p.t)], ['Fournisseur', p.four ? esc(nomFour(M, p.four)) : null], D.achats ? ['CMUP HT', enEuros(p.cmup)] : null, ['Stock actuel', p.suivi ? p.stock + ' ' + fiBadge(...ST_STOCK[etatStock(p)]) : 'Non suivi'], ['Seuil d’alerte', p.suivi ? String(p.seuil) : null]], 2))
    + fiSec('Mouvements de stock', fiTable({ rows: mv.slice(0, 15), foot: false, empty: 'Aucun mouvement', cols: [{ h: 'Date', k: x => fd(x.at) }, { h: 'Document', k: x => esc(x.lab) }, { h: 'Quantité', c: 'r', k: x => (x.q > 0 ? '+' : '') + x.q }] }));
  return fiPage(esc(p.nom), h, { bc: [['Produits', JSON.parse(RM('produits'))], [p.nom, null]], acts: p.occ ? (D.achats && p.stock > 0 ? fiBtn(p.pu == null ? 'Fixer le prix de vente' : 'Changer le prix de vente', 'occprix', { id: p.id }, { c: p.pu == null ? '' : 'gray' }) : '') : D.achats ? fiBtn('Modifier', 'go', { r: RM('produits', { x: p.id, e: 1 }) }, { c: 'gray' }) : '' });
}

/* ------------------------------------------------------------------ services (ServiceResource) */
function pgService(d, g, D, M, r) { if (!D.achats) return fi403(); const s = r.x === 'new' ? {} : M.services.find(x => x.id === r.x); return s ? pgServiceForm(d, g, D, M, s) : fi403(); }
function pgServiceForm(d, g, D, M, s) {
  if (!D.achats) return fi403();
  const body = fiSec('', fx.text('nom', 'Nom', { req: 1, max: 255, val: s.nom, full: 1 }) + fx.tg('actif', 'Proposé à la caisse', { on: s.actif !== false, help: 'Éteint, le service n’est plus proposé aux ventes ; il reste sur ses anciens documents.' }) + fx.tg('fa', 'Frais de livraison ou accessoires : port, emballage, assurance', { on: !!s.fa, help: 'Facturés avec des biens, ils suivent leur taux de TVA ; seuls, le taux choisi ici.' }) + fx.tg('lieu', 'Lieu fixé par la loi : le lieu d’exécution, et non le siège du client', { on: !!s.lieu, help: 'Pour les prestations liées à un immeuble, la restauration, les manifestations ou le transport de personnes.' })
    + fx.grid(2, fx.text('pu', 'Prix de référence TTC', { mode: 'decimal', sfx: '€', val: s.pu != null ? n2(s.pu) : '', ph: 'Non fixé', help: 'Vide : le prix est fixé à chaque vente, par un membre autorisé.' }), fx.sel('t', 'TVA % du prix de référence', tauxPossibles(d, g).map(t => [t, tauxTxt(t)]), { val: s.t != null ? s.t : tauxPossibles(d, g)[0] })));
  return fiPage(s.id ? 'Modifier ' + esc(s.nom) : 'Nouveau service', `<form data-f="svsave" class="fi-form pg-stack" novalidate>${fx.hid('id', s.id || '')}${body}<div class="pg-btns">${fiBtn(s.id ? 'Sauvegarder les modifications' : 'Créer', '', {}, { submit: 1 })}${fiBtn('Annuler', 'go', { r: RM('services') }, { c: 'gray' })}</div></form>`, { bc: [['Services', JSON.parse(RM('services'))], [s.id ? s.nom : 'Créer', null]] });
}
F.svsave = ecrit('transition.md', f => {
  const { M } = ctxEtab(), id = fval(f, 'id'), nom = fval(f, 'nom'), puT = fval(f, 'pu');
  if (!nom) return fiRefuse('Saisissez le nom du service.');
  let s = M.services.find(x => x.id === id); if (!s) { s = { id: 's' + uid('n'), cree: TODAY }; M.services.push(s); }
  Object.assign(s, { nom, actif: !!f.get('actif'), fa: !!f.get('fa'), lieu: !!f.get('lieu'), pu: puT === '' ? null : lireEuros(puT), t: +fval(f, 't') });
  go(JSON.parse(RM('services'))); fiNotify(id ? 'Sauvegardé' : 'Service créé');
});

/* ------------------------------------------------------------------ fournisseurs (FournisseurResource) */
function pgFournisseurForm(d, g, D, M, x) {
  const body = fiSec('', fx.grid(2, fx.text('nom', 'Nom', { req: 1, max: 255, val: x.nom, full: 1 }), fx.text('siret', 'SIRET', { max: 14, mode: 'numeric', val: x.siret }), fx.text('tva', 'N° TVA', { max: 20, val: x.tva }), fx.text('adr', 'Adresse', { max: 255, val: x.adr, full: 1 }), fx.text('comp', 'Complément d’adresse', { max: 255, val: x.comp, full: 1 }), fx.text('cp', 'Code postal', { max: 10, val: x.cp }), fx.text('ville', 'Ville', { max: 100, val: x.ville }), fx.text('pays', 'Pays', { max: 2, val: x.pays || 'FR', help: 'Code du pays à deux lettres : FR, BE, CH...' }), fx.text('tel', 'Téléphone', { max: 30, val: x.tel }), fx.text('email', 'E-mail', { type: 'email', max: 255, val: x.email })));
  return fiPage(x.id ? 'Modifier ' + esc(x.nom) : 'Nouveau fournisseur', `<form data-f="fosave" class="fi-form pg-stack" novalidate>${fx.hid('id', x.id || '')}${body}<div class="pg-btns">${fiBtn(x.id ? 'Sauvegarder les modifications' : 'Créer', '', {}, { submit: 1 })}${fiBtn('Annuler', 'go', { r: RM('fournisseurs', x.id ? { x: x.id } : {}) }, { c: 'gray' })}</div></form>`, { bc: [['Fournisseurs', JSON.parse(RM('fournisseurs'))], [x.id ? x.nom : 'Créer', null]] });
}
F.fosave = ecrit('transition.md', f => {
  const { M } = ctxEtab(), id = fval(f, 'id'), nom = fval(f, 'nom'), siret = fval(f, 'siret').replace(/\s/g, '');
  if (!nom) return fiRefuse('Saisissez le nom du fournisseur.');
  if (siret && !/^\d{14}$/.test(siret)) return fiRefuse('Un SIRET a 14 chiffres.');
  let x = M.fours.find(y => y.id === id); if (!x) { x = { id: 'fo' + uid('n'), arch: false }; M.fours.push(x); }
  Object.assign(x, { nom, siret, tva: fval(f, 'tva').toUpperCase(), adr: fval(f, 'adr'), comp: fval(f, 'comp'), cp: fval(f, 'cp'), ville: fval(f, 'ville'), pays: (fval(f, 'pays') || 'FR').toUpperCase(), tel: fval(f, 'tel'), email: fval(f, 'email').toLowerCase() });
  go(JSON.parse(RM('fournisseurs', { x: x.id }))); fiNotify(id ? 'Sauvegardé' : 'Fournisseur créé');
});
function pgFournisseur(d, g, D, M, r) {
  if (r.x === 'new') return pgFournisseurForm(d, g, D, M, {});
  const x = M.fours.find(y => y.id === r.x); if (!x) return fiPage('Fournisseur', fiSec('', '<p>Ce fournisseur n’existe pas.</p>'));
  if (r.e) return pgFournisseurForm(d, g, D, M, x);
  const A2 = M.achats.filter(a => a.four === x.id);
  const h = (x.arch ? `<div class="fi-banner gray">${hi('archive', 20)}<div>Ce fournisseur est archivé : il n’est plus proposé, reste lisible sur ses anciens documents et se restaure.</div></div>` : '') + fiSec('', fiIl([['Nom', esc(x.nom)], ['SIRET', x.siret ? esc(x.siret) : null], ['N° TVA', x.tva ? esc(x.tva) : null], ['Adresse', esc([x.adr, x.comp, ((x.cp || '') + ' ' + (x.ville || '')).trim()].filter(Boolean).join(', ')) || null], ['Pays', esc(x.pays || 'FR')], ['Téléphone', x.tel ? esc(x.tel) : null], ['E-mail', x.email ? esc(x.email) : null]], 2))
    + fiSec('Factures d’achat', fiTable({ rows: A2, foot: false, empty: 'Aucune facture d’achat', cols: [{ h: 'Numéro', k: a => a.num ? esc(a.num) : '<span class="ph">Brouillon</span>' }, { h: 'N° fournisseur', k: a => esc(a.numF) }, { h: 'Statut', k: a => fiBadge(...ST_ACHAT[a.st]) }, { h: 'TTC', c: 'r', k: a => enEuros(a.ttc) }], ra: a => fiLink('Afficher', 'go', { r: RM('achats', { x: a.id }) }, { icon: 'eye' }) }));
  return fiPage(esc(x.nom), h, { bc: [['Fournisseurs', JSON.parse(RM('fournisseurs'))], [x.nom, null]], acts: fiBtn('Modifier', 'go', { r: RM('fournisseurs', { x: x.id, e: 1 }) }, { c: 'gray' }) + fiBtn(x.arch ? 'Restaurer' : 'Archiver', 'foarch', { id: x.id }, { c: x.arch ? 'gray' : 'warning' }) });
}
A.foarch = ecrit('transition.md', ds => { const x = ctxEtab().M.fours.find(y => y.id === ds.id); fiConfirm({ f: 'foarch', h: x.arch ? 'Restaurer' : 'Archiver', icon: x.arch ? 'h-check' : 'h-warn', ic: x.arch ? '' : 'warning', hid: { id: x.id }, body: `<p class="fi-desc">${x.arch ? 'Le fournisseur est de nouveau proposé dans les achats.' : 'Le fournisseur n’est plus proposé ; il reste lisible sur ses anciens documents et se restaure.'}</p>` }); });
F.foarch = ecrit('transition.md', f => { const x = ctxEtab().M.fours.find(y => y.id === fval(f, 'id')); x.arch = !x.arch; closeModal(); render(); fiNotify(x.arch ? 'Fournisseur archivé' : 'Fournisseur restauré'); });

/* ------------------------------------------------------------------ factures d'achat (FactureAchatResource) */
const ST_ACHAT = { brouillon: ['Brouillon', 'gray'], validee: ['Validée', 'success'] };
const SRC_ACHAT = { manuelle: 'Saisie manuelle', api: 'Récupérée automatiquement (API)', livre: 'Créée par le livre de police' };
const totAchat = L => { const ht = L.reduce((s, l) => s + l.q * l.puHt, 0), tva = L.reduce((s, l) => s + Math.round(l.q * l.puHt * l.t / 100), 0); return { ht, tva, ttc: ht + tva }; };
function pgAchatForm(d, g, D, M, r) {
  const B = brouillonDe(M, 'achat:new'); B.L = B.L || [];
  const t = totAchat(B.L);
  const body = fiSec('Facture du fournisseur', fx.grid(2, fx.sel('four', 'Fournisseur', M.fours.filter(x => !x.arch).map(x => [x.id, x.nom]), { req: 1, ph: 'Choisir', val: B.four, c: 'achf' }), fx.text('numF', 'N° de facture du fournisseur', { req: 1, max: 50, val: B.numF }), fx.text('date', 'Date de la facture du fournisseur', { type: 'date', req: 1, val: B.date || TODAY, maxd: TODAY }), fx.text('esc', 'Escompte obtenu', { mode: 'decimal', sfx: '€', val: B.esc || '', help: 'HT, s’il figure sur la facture.' }), fx.ta('notes', 'Notes', { val: B.notes }), fx.file('piece', 'Pièce du fournisseur', { help: 'Le PDF ou la photo de la facture reçue : sans elle, la facture d’achat reste signalée « pièce manquante ».' })))
    + fiSec('Produits reçus', `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Produit</th><th class="r">Quantité</th><th class="r">PU HT</th><th class="r">TVA</th><th class="r">Total HT</th><th><span class="sr">Retirer</span></th></tr></thead><tbody>${B.L.map((l, j) => estLot(l) ? ligneLotForm(l, j) : `<tr><td>${esc(l.ref)} · ${esc(l.nom)}</td><td class="r"><span class="fi-in pg-num"><input value="${l.q}" inputmode="numeric" data-c="achq" data-j="${j}" aria-label="Quantité"></span></td><td class="r"><span class="fi-in pg-num"><input value="${n2(l.puHt)}" inputmode="decimal" data-c="achp" data-j="${j}" aria-label="PU HT"><span class="sfx">€</span></span></td><td class="r">${tauxTxt(l.t)}</td><td class="r">${enEuros(l.q * l.puHt)}</td><td><button type="button" class="ib" data-a="achx" data-j="${j}" aria-label="Retirer">${hi('x', 18)}</button></td></tr>`).join('') || '<tr><td colspan="6" class="pg-gris">Aucun produit.</td></tr>'}</tbody></table></div>
      <div class="pg-row pg-mt"><label class="fi-fld" style="flex:1;min-width:240px"><span class="lb">Ajouter un produit</span><span class="fi-in"><select data-c="achadd"><option value="">Choisir</option>${M.produits.filter(p => !p.arch).map(p => `<option value="${p.id}">${esc(p.ref + ' · ' + p.nom)}</option>`).join('')}</select></span></label></div>
      ${blocLotAchat()}
      <p class="pg-total pg-mt">Total de la facture d’achat (à payer au fournisseur) : <b>${enEuros(t.ttc - lireEuros(B.esc || ''))}</b> <span class="pg-gris">(${enEuros(t.ht)} HT, ${enEuros(t.tva)} de TVA${B.esc ? ', escompte déduit' : ''})</span></p>`);
  return fiPage('Nouvelle facture d’achat', `<form data-f="achnew" class="fi-form pg-stack" novalidate>${body}<div class="pg-btns">${fiBtn('Créer', '', {}, { submit: 1 })}${fiBtn('Annuler', 'achann', {}, { c: 'gray' })}</div></form>`, { bc: [['Factures d’achat', JSON.parse(RM('achats'))], ['Créer', null]] });
}
const majAchat = fn => el => { const { M } = ctxEtab(), B = brouillonDe(M, 'achat:new'); B.L = B.L || []; const fo = el.form; if (fo) ['four', 'numF', 'date', 'esc', 'notes'].forEach(k => { if (fo[k]) B[k] = fo[k].value; }); fn(B, el, M); render(); };
CH.achf = ecrit('transition.md', majAchat(() => {}));
CH.achadd = ecrit('transition.md', majAchat((B, el, M) => { const p = M.produits.find(y => y.id === el.value); if (!p) return; const x = B.L.find(l => l.k === p.id); if (x) x.q += 1; else B.L.push({ k: p.id, ref: p.ref, nom: p.nom, q: 1, puHt: p.cmup || Math.round(p.pu / (1 + p.t / 100) * 0.55), t: p.t }); }));
CH.achq = ecrit('transition.md', majAchat((B, el) => { const l = B.L[+el.dataset.j]; if (l) l.q = Math.max(1, Math.round(+el.value || 1)); }));
CH.achp = ecrit('transition.md', majAchat((B, el) => { const l = B.L[+el.dataset.j]; if (l) l.puHt = Math.max(0, lireEuros(el.value)); }));
A.achx = ecrit('transition.md', ds => { const { M } = ctxEtab(); brouillonDe(M, 'achat:new').L.splice(+ds.j, 1); render(); });
A.achann = ecrit('transition.md', () => { const { M } = ctxEtab(); delete M.br['achat:new']; go(JSON.parse(RM('achats'))); });
F.achnew = ecrit('transition.md', f => {
  const { M } = ctxEtab(), B = brouillonDe(M, 'achat:new'), four = fval(f, 'four'), numF = fval(f, 'numF');
  if (!four) return fiRefuse('Choisissez le fournisseur.');
  if (!numF) return fiRefuse('Saisissez le numéro de la facture du fournisseur.');
  if (M.achats.some(a => a.four === four && a.numF === numF)) return fiRefuse('Ce fournisseur a déjà une facture d’achat avec ce numéro.');
  if (!(B.L || []).length) return fiRefuse('Ajoutez au moins un produit reçu ou un lot d’occasion.');
  const pf = f.get('piece'), t = totAchat(B.L);
  const a = { id: 'ac' + uid('n'), num: null, four, numF, date: fval(f, 'date') || TODAY, val: null, st: 'brouillon', src: 'manuelle', piece: pf && pf.name ? pf.name : null, esc: lireEuros(fval(f, 'esc')), notes: fval(f, 'notes'), L: clone(B.L), ...t, par: PER[S.per].n };
  M.achats.push(a); delete M.br['achat:new'];
  go(JSON.parse(RM('achats', { x: a.id }))); fiNotify('Facture d’achat créée : validez-la à la réception des produits.');
});
function pgAchat(d, g, D, M, r) {
  if (r.x === 'new') return pgAchatForm(d, g, D, M, r);
  const a = M.achats.find(y => y.id === r.x); if (!a) return fiPage('Facture d’achat', fiSec('', '<p>Cette facture d’achat n’existe pas.</p>'));
  const AV = M.avf.filter(x => x.achat === a.id), apres = a.ttc - a.esc - AV.reduce((s, x) => s + x.ttc, 0);
  const retourPossible = a.st === 'validee' && a.src !== 'livre' && D.achats && a.L.some(l => resteARetourner(M, a, l) > 0);
  const acts = [];
  if (a.st === 'brouillon' && D.valideAchats) acts.push(fiBtn('Valider la réception', 'achval', { id: a.id }, { c: 'success' }), fiBtn('Supprimer', 'achsupp', { id: a.id }, { c: 'danger' }));
  if (retourPossible) acts.push(fiBtn('Créer un avoir fournisseur', 'avfnew', { id: a.id }, { c: 'gray' }));
  if (a.src === 'manuelle' && !a.piece) acts.push(fiBtn('Joindre la pièce', 'achpiece', { id: a.id }, { c: 'gray', icon: 'clip' }));
  const parTaux = {}; a.L.forEach(l => { const T = parTaux[l.t] || (parTaux[l.t] = { ht: 0, tva: 0 }); T.ht += l.q * l.puHt; T.tva += Math.round(l.q * l.puHt * l.t / 100); });
  let h = (a.st === 'validee' && a.src === 'manuelle' && !a.piece ? `<div class="fi-banner">${hi('warn', 20)}<div><b>Pièce du fournisseur manquante.</b> Joignez le PDF ou la photo de la facture reçue : votre cabinet comptable en a besoin pour la déduction de la TVA.</div></div>` : '')
    + (a.src === 'livre' && !a.piece ? `<div class="fi-banner">${hi('warn', 20)}<div><b>Bon de rachat signé manquant.</b> Joignez-le depuis le livre de police (« Joindre » sur la ligne) : il devient la pièce de cette facture d’achat.</div></div>` : '')
    + fiSec('Facture d’achat', fiIl([['Numéro', a.num ? esc(a.num) : null, 'Brouillon (pas encore validée)'], ['Statut', fiBadge(...ST_ACHAT[a.st])], ['Source', SRC_ACHAT[a.src]], [a.src === 'livre' ? 'Vendeur' : 'Fournisseur', esc(tiersAchat(M, a))], [a.src === 'livre' ? 'N° de facture (n° de police)' : 'N° de facture du fournisseur', esc(a.numF)], [a.src === 'livre' ? 'Date du rachat' : 'Date de la facture du fournisseur', fd(a.date)], ['Validée le', a.val ? fd(a.val) : null], [a.src === 'livre' ? 'Bon de rachat signé' : 'Pièce du fournisseur', a.src === 'api' ? 'Reçue avec la facture électronique' : a.piece ? esc(a.piece) : null, 'Manquante'], ['Saisie par', esc(a.par)]], 2))
    + fiSec('Produits reçus', `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Référence</th><th>Produit</th><th class="r">Quantité</th><th class="r">PU HT</th><th class="r">TVA</th><th class="r">Total HT</th>${retourPossible ? '<th><span class="sr">Actions</span></th>' : ''}</tr></thead><tbody>${a.L.map(l => estLot(l) ? ligneLotVue(d, g, a, l, retourPossible) : `<tr data-ligne-achat="${esc(l.ref)}"><td>${esc(l.ref)}</td><td>${esc(l.nom)}${retoursDeLaLigne(M, a, l).map(x => `<span class="pg-retour">Retourné : ${x.q} (avoir ${lienM(esc(x.avf.num), 'avf', { x: x.avf.id })} du ${fd(x.avf.at)})</span>`).join('')}</td><td class="r">${l.q}</td><td class="r">${enEuros(l.puHt)}</td><td class="r">${tauxTxt(l.t)}</td><td class="r">${enEuros(l.q * l.puHt)}</td>${retourPossible ? `<td class="r">${resteARetourner(M, a, l) > 0 ? fiLink('Retourner ce produit', 'avfnew', { id: a.id, k: l.k }, { icon: 'uturn' }) : ''}</td>` : ''}</tr>`).join('')}</tbody></table></div>`)
    + fiSec('TVA par taux', `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Taux</th><th class="r">Base HT</th><th class="r">TVA</th></tr></thead><tbody>${Object.entries(parTaux).map(([t, T]) => `<tr><td>${tauxTxt(+t)}</td><td class="r">${enEuros(T.ht)}</td><td class="r">${enEuros(T.tva)}</td></tr>`).join('')}</tbody></table></div>`)
    + fiSec('Totaux', fiIl([['Total HT', enEuros(a.ht)], ['Total TVA', enEuros(a.tva)], ['Total TTC', '<b>' + enEuros(a.ttc) + '</b>'], ['Escompte obtenu', a.esc ? enEuros(a.esc) : null], ['Total après avoirs fournisseur', enEuros(apres)]], 3));
  /* achetés à un professionnel : les objets que cette facture couvre au livre de police */
  if ((a.livre || []).length) h += sectionLivreDeLAchat(d, g, D, M, a);
  if (AV.length) h += fiSec('Avoirs fournisseur émis', fiTable({ rows: AV, foot: false, cols: [{ h: 'Numéro', k: x => lienM(esc(x.num), 'avf', { x: x.id }) }, { h: 'N° avoir fournisseur', k: x => esc(x.numF) }, { h: 'Motif', k: x => esc(x.motif) }, { h: 'TTC', c: 'r', k: x => enEuros(x.ttc) }] }));
  return fiPage('Facture d’achat ' + esc(a.num || '(brouillon)'), h, { bc: [['Factures d’achat', JSON.parse(RM('achats'))], [a.num || 'Brouillon', null]], acts: acts.join('') });
}
const achatDe = id => ctxEtab().M.achats.find(y => y.id === id);
/* sous chaque ligne de la facture d'achat, en orange, ce qu'en a retourné chaque avoir fournisseur émis, dans l'ordre de leur émission */
const retoursDeLaLigne = (M, a, l) => M.avf.filter(x => x.achat === a.id).sort((u, v) => (u.at + u.num).localeCompare(v.at + v.num)).flatMap(x => x.L.filter(y => y.k === l.k).map(y => ({ q: y.q, avf: x })));
function resteARetourner(M, a, l) {
  if (estLot(l)) return 0;
  const rendu = retoursDeLaLigne(M, a, l).reduce((s, x) => s + x.q, 0), p = M.produits.find(y => y.id === l.k);
  return Math.max(0, Math.min(l.q - rendu, p ? Math.max(0, p.stock) : l.q - rendu));
}
A.achval = ecrit('transition.md', ds => fiConfirm({ f: 'achval', h: 'Valider la réception', icon: 'h-check', ic: 'warning', sc: 'success', submit: 'Valider la réception', hid: { id: ds.id }, body: '<p class="fi-desc">Un numéro définitif sera attribué et le stock des produits sera incrémenté. Cette action est irréversible.</p>' + (achatDe(ds.id).L.some(estLot) ? '<p class="fi-desc">Le lot d’occasion n’entre pas en stock ici : chaque objet y entre à son inscription au livre de police, une seule fois.</p>' : '') }));
F.achval = ecrit('transition.md', f => {
  const { M, g } = ctxEtab(), a = achatDe(fval(f, 'id'));
  a.L.forEach(l => { const p = M.produits.find(y => y.id === l.k); if (!p) return; const st = Math.max(0, p.stock); p.cmup = Math.round((st * p.cmup + l.q * l.puHt) / (st + l.q)); p.stock += l.q; p.four = a.four; });
  a.st = 'validee'; a.val = TODAY; a.num = (M.seq.ACH++, 'ACH-' + g + '-2027-' + String(M.seq.ACH).padStart(6, '0'));
  closeModal(); render(); fiNotify('La facture d’achat ' + esc(a.num) + ' est validée : le stock est à jour.');
});
A.achsupp = affichage(ds => fiConfirm({ f: 'achsupp', h: 'Supprimer', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: ds.id }, body: '<p class="fi-desc">Ce brouillon n’a pas de numéro : il se supprime en entier.</p>' }));
F.achsupp = ecrit('transition.md', f => { const { M } = ctxEtab(); M.achats = M.achats.filter(a => a.id !== fval(f, 'id')); closeModal(); go(JSON.parse(RM('achats'))); fiNotify('Brouillon supprimé'); });
A.achpiece = affichage(ds => fiModal({ f: 'achpiece', h: 'Joindre la pièce', hid: { id: ds.id }, submit: 'Joindre', body: fx.file('piece', 'Pièce du fournisseur', { req: 1, help: 'PDF, JPG ou PNG.' }) }));
F.achpiece = ecrit('transition.md', f => { const a = achatDe(fval(f, 'id')), pf = f.get('piece'); if (!pf || !pf.name) return fiRefuse('Choisissez le fichier de la facture du fournisseur.'); a.piece = pf.name; closeModal(); render(); fiNotify('La pièce est jointe.'); });
A.avfnew = ecrit('transition.md', ds => {
  const { M } = ctxEtab(), a = achatDe(ds.id), une = ds.k ? a.L.find(l => l.k === ds.k) : null;
  const lignes = a.L.map((l, j) => [l, j]).filter(([l]) => resteARetourner(M, a, l) > 0 && (!une || l === une));
  if (!lignes.length) return fiRefuse('Tous les produits de cette facture sont déjà retournés.', 'warning');
  fiModal({ f: 'avfnew', h: une ? 'Retourner ce produit' : 'Créer un avoir fournisseur', w: 'w3', hid: { id: a.id }, submit: 'Émettre l’avoir fournisseur', body: `<p class="fi-desc">Seules les lignes et quantités conservées ci-dessous seront retournées, et leur stock décrémenté. Un produit déjà vendu à un client ne peut jamais être inclus. Cette action est irréversible.</p>${fx.text('numF', 'N° de l’avoir du fournisseur', { req: 1, max: 50 })}<div class="pg-tw"><table class="pg-t"><thead><tr><th>Produit</th><th class="r">Reçus</th><th class="r">Déjà retournés</th><th class="r">À retourner</th></tr></thead><tbody>${lignes.map(([l, j]) => { const reste = resteARetourner(M, a, l); return `<tr><td>${esc(l.nom)}<small class="pg-gris blk">${esc(l.ref)}</small></td><td class="r">${l.q}</td><td class="r">${l.q - reste}</td><td class="r"><span class="fi-in pg-num"><input name="q${j}" value="${une ? reste : 0}" inputmode="numeric" aria-label="Quantité à retourner de ${esc(l.nom)}, ${reste} au plus"></span><small class="pg-gris blk">${reste} au plus</small></td></tr>`; }).join('')}</tbody></table></div>${fx.ta('motif', 'Motif', { req: 1 })}` });
});
F.avfnew = ecrit('transition.md', f => {
  const { M, g } = ctxEtab(), a = achatDe(fval(f, 'id')), numF = fval(f, 'numF'), motif = fval(f, 'motif');
  if (!numF) return fiRefuse('Saisissez le numéro de l’avoir du fournisseur.');
  if (!motif) return fiRefuse('Saisissez le motif.');
  const trop = a.L.find((l, j) => (+fval(f, 'q' + j) || 0) > resteARetourner(M, a, l));
  if (trop) return fiRefuse('Au plus ' + resteARetourner(M, a, trop) + ' « ' + esc(trop.nom) + ' » à retourner : le reste est déjà retourné ou n’est plus en stock.');
  const L = a.L.map((l, j) => Object.assign({}, l, { q: Math.max(0, Math.round(+fval(f, 'q' + j) || 0)) })).filter(l => l.q > 0);
  if (!L.length) return fiRefuse('Retournez au moins un produit.');
  const t = totAchat(L), x = { id: 'avf' + uid('n'), num: (M.seq.AVF++, 'AVF-' + g + '-2027-' + String(M.seq.AVF).padStart(6, '0')), achat: a.id, numF, at: TODAY, motif, L, ...t, par: PER[S.per].n, src: 'manuelle' };
  L.forEach(l => { const p = M.produits.find(y => y.id === l.k); if (p) p.stock -= l.q; });
  M.avf.push(x); closeModal(); render(); fiNotify('Avoir fournisseur ' + esc(x.num) + ' émis.');
});

/* ------------------------------------------------------------------ avoirs fournisseur (AvoirFournisseurResource) */
function pgAvf(d, g, D, M, r) {
  const x = M.avf.find(y => y.id === r.x); if (!x) return fiPage('Avoir fournisseur', fiSec('', '<p>Cet avoir n’existe pas.</p>'));
  const a = M.achats.find(y => y.id === x.achat) || {};
  const h = fiSec('Avoir fournisseur', fiIl([['Numéro', esc(x.num)], ['Facture d’achat', a.id ? lienM(esc(a.num), 'achats', { x: a.id }) : null], ['Fournisseur', esc(nomFour(M, a.four))], ['N° avoir fournisseur', esc(x.numF)], ['Motif', esc(x.motif)], ['Source', SRC_ACHAT[x.src]], ['Émis le', fd(x.at)], ['Émis par', esc(x.par)]], 2))
    + fiSec('Produits rendus', `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Produit</th><th class="r">Quantité</th><th class="r">PU HT</th><th class="r">TVA</th><th class="r">Total HT</th></tr></thead><tbody>${x.L.map(l => `<tr><td>${esc(l.nom)}</td><td class="r">${l.q}</td><td class="r">${enEuros(l.puHt)}</td><td class="r">${tauxTxt(l.t)}</td><td class="r">${enEuros(l.q * l.puHt)}</td></tr>`).join('')}</tbody></table></div>`)
    + fiSec('Totaux', fiIl([['Total HT', enEuros(x.ht)], ['Total TVA', enEuros(x.tva)], ['Total TTC', '<b>' + enEuros(x.ttc) + '</b>']], 3));
  return fiPage('Avoir fournisseur ' + esc(x.num), h, { bc: [['Avoirs fournisseur', JSON.parse(RM('avf'))], [x.num, null]] });
}

/* ------------------------------------------------------------------ inventaire d'ouverture (InventaireOuvertureResource) */
function pgInventaires(d, g, D, M, r) {
  const valide = M.inv.some(i => i.st === 'valide');
  return fiPage('Inventaire d’ouverture', (valide ? `<div class="fi-banner info">${hi('info', 20)}<div>L’inventaire d’ouverture de l’établissement est validé : le stock bouge désormais par les factures d’achat, les ventes et les avoirs.</div></div>` : '') + fiTable({ id: 'liste-inventaires', rows: M.inv, cols: [{ h: 'Numéro', k: i => esc(i.num) }, { h: 'Statut', k: i => i.st === 'valide' ? fiBadge('Validé', 'success') : fiBadge('Brouillon', 'gray') }, { h: 'Produits', c: 'r', k: i => i.L.length }, { h: 'Valeur du stock HT', c: 'r', k: i => enEuros(i.val) }, { h: 'Saisi par', k: i => esc(i.par) }, { h: 'Validé le', k: i => i.le ? fd(i.le) : '—' }],
    ra: i => fiLink('Afficher', 'go', { r: RM('inventaire', { x: i.id }) }, { icon: 'eye' }), empty: 'Aucun inventaire', eicon: 'clipboard' }), { acts: fiBtn('Nouvel inventaire d’ouverture', 'invnew', {}, { icon: 'plus', dis: valide, title: valide ? 'Un établissement n’a qu’un inventaire d’ouverture.' : '' }) });
}
A.invnew = affichage(() => fiRefuse('Un établissement n’a qu’un inventaire d’ouverture.', 'warning'));
function pgInventaire(d, g, D, M, r) {
  const i = M.inv.find(y => y.id === r.x); if (!i) return fiPage('Inventaire', fiSec('', '<p>Cet inventaire n’existe pas.</p>'));
  const h = fiSec('Inventaire d’ouverture', fiIl([['Numéro', esc(i.num)], ['Statut', i.st === 'valide' ? fiBadge('Validé', 'success') : fiBadge('Brouillon', 'gray')], ['Valeur du stock HT', enEuros(i.val)], ['Saisi par', esc(i.par)], ['Validé le', i.le ? fd(i.le) : null], ['Validé par', i.vpar ? esc(i.vpar) : null], ['Notes', i.notes ? esc(i.notes) : null]], 2))
    + fiSec('Lignes', `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Référence</th><th>Produit</th><th class="r">Quantité</th><th class="r">Coût unitaire HT</th><th class="r">Valeur HT</th></tr></thead><tbody>${i.L.map(l => `<tr><td>${l.ref ? esc(l.ref) : '<span class="ph">Générée à la validation</span>'}</td><td>${esc(l.nom)}</td><td class="r">${l.q}</td><td class="r">${enEuros(l.cu)}</td><td class="r">${enEuros(l.q * l.cu)}</td></tr>`).join('')}</tbody></table></div>`);
  return fiPage('Inventaire ' + esc(i.num), h, { bc: [['Inventaire d’ouverture', JSON.parse(RM('inventaire'))], [i.num, null]] });
}

/* ------------------------------------------------------------------ paramètres de l’établissement : coordonnées, factures et devis, prix de vente, relances */
function pgCoord(d, g, D, M) {
  const f = etabFiche(d, g), P = M.params;
  const body = fiSec('L’établissement', fx.grid(2, fx.ph('Nom', esc(f.nom)), fx.ph('SIRET', esc(f.siret)), fx.ph('Adresse', esc([f.adr, ((f.cp || '') + ' ' + (f.ville || '')).trim()].filter(Boolean).join(', ')), { full: 1, help: 'Le nom, l’adresse et le SIRET de l’établissement se gèrent dans l’administration de la société.' })))
    + fiSec('Coordonnées', fx.grid(2, fx.text('email', 'Adresse e-mail', { type: 'email', val: P.email, max: 255 }), fx.text('tel', 'Téléphone', { val: P.tel, max: 30 })) + `<div class="fi-fld full pg-mt"><span class="lb">Références que vos fournisseurs vous donnent</span><div class="pg-tags">${P.refs.map((t, j) => `<span class="pg-tag">${esc(t)}<button type="button" data-a="crefx" data-j="${j}" aria-label="Retirer ${esc(t)}">${hi('x', 14)}</button></span>`).join('')}<input data-c="crefadd" placeholder="Ajouter, puis Entrée" aria-label="Ajouter une référence"></div><span class="hp">Votre numéro de client chez chacun : PILIQI s’en sert pour reconnaître les factures électroniques qu’ils vous envoient.</span></div>`, { d: 'Imprimées sur les devis, factures et avoirs de l’établissement, et dans ses e-mails aux clients.' });
  return fiPage('Coordonnées', `<form data-f="coord" class="fi-form pg-stack" novalidate>${body}<div class="pg-btns">${fiBtn('Enregistrer', '', {}, { submit: 1 })}</div></form>`);
}
CH.crefadd = ecrit('transition.md', el => { const v = el.value.trim(); if (!v) return; const { M } = ctxEtab(); if (!M.params.refs.includes(v)) M.params.refs.push(v); render(); const i = document.querySelector('[data-c="crefadd"]'); if (i) i.focus(); });
A.crefx = ecrit('transition.md', ds => { const { M } = ctxEtab(); M.params.refs.splice(+ds.j, 1); render(); });
F.coord = ecrit('transition.md', f => { const { M } = ctxEtab(), e = fval(f, 'email'); if (e && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e)) return fiRefuse('Saisissez une adresse e-mail valide.'); M.params.email = e; M.params.tel = fval(f, 'tel'); render(); fiNotify('Enregistré'); });
function pgParamFact(d, g, D, M) {
  const P = M.params;
  const body = fiSec('Paiement', fx.text('delai', 'Délai de paiement par défaut', { mode: 'numeric', sfx: 'jours', val: P.delai, req: 1, help: 'L’échéance d’une facture est sa date d’émission plus ce délai, sauf pour un client qui a le sien. Entre professionnels, la loi plafonne le délai à 60 jours.' }))
    + fiSec('Devis', fx.tg('dep', 'Dépannage, réparation ou entretien à domicile', { on: P.dep, help: 'Le devis porte alors le lieu de l’intervention et, signé chez le client, le droit de rétractation (arrêté du 24 janvier 2017).' }) + fx.text('prix', 'Prix du devis', { mode: 'decimal', sfx: '€ TTC', val: P.prixDevis, help: 'Vide : le devis est gratuit. Sinon, ce prix est annoncé au client avant d’établir le devis.' }));
  return fiPage('Factures et devis', `<form data-f="pfact" class="fi-form pg-stack" novalidate>${body}<div class="pg-btns">${fiBtn('Enregistrer', '', {}, { submit: 1 })}</div></form>`);
}
F.pfact = ecrit('transition.md', f => { const { M } = ctxEtab(), n = +fval(f, 'delai'); if (!(n >= 0 && n <= 60) || fval(f, 'delai') === '') return fiRefuse('Le délai va de 0 à 60 jours.'); Object.assign(M.params, { delai: Math.round(n), dep: !!f.get('dep'), prixDevis: fval(f, 'prix') }); render(); fiNotify('Enregistré'); });
const FORMULES = [['neuf', 'Finir par ,90 (ex. 24,90 €)'], ['nn', 'Finir par ,99 (ex. 24,99 €)'], ['euro', 'À l’euro supérieur (ex. 25,00 €)']];
function prixCalcule(P, paHt, t) {
  const B = P.bareme, pal = B.paliers.find(([s]) => paHt < s * 100), ben = (pal ? pal[1] : B.au) * 100, ht = paHt + ben;
  let ttc = Math.round(ht * (1 + t / 100));
  if (B.arrondi) { const e = Math.floor(ttc / 100); ttc = B.formule === 'euro' ? Math.ceil(ttc / 100) * 100 : B.formule === 'nn' ? (ttc <= e * 100 + 99 ? e * 100 + 99 : e * 100 + 199) : (ttc <= e * 100 + 90 ? e * 100 + 90 : e * 100 + 190); }
  return { ben, ht, ttc };
}
function pgParamPrix(d, g, D, M) {
  const B = M.params.bareme, E = M.params.essai || (M.params.essai = { pa: '12,00', t: tauxPossibles(d, g)[0] }), res = prixCalcule(M.params, lireEuros(E.pa), +E.t);
  const body = fiSec('', fx.tg('actif', 'Calculer automatiquement le prix de vente', { on: B.actif, c: 'ppact', help: 'À la validation d’une facture d’achat, le prix de vente d’un nouveau produit est proposé d’après son prix d’achat. Un prix déjà fixé ne change jamais tout seul.' }))
    + (B.actif ? fiSec('Bénéfice par palier', `<div class="pg-tw"><table class="pg-t"><thead><tr><th>Prix d’achat HT inférieur à</th><th>Bénéfice ajouté</th><th><span class="sr">Retirer</span></th></tr></thead><tbody>${B.paliers.map(([s, b], j) => `<tr><td><span class="fi-in pg-num"><input name="s${j}" value="${s}" inputmode="decimal" aria-label="Seuil du palier ${j + 1}"><span class="sfx">€ HT</span></span></td><td><span class="fi-in pg-num"><input name="b${j}" value="${b}" inputmode="decimal" aria-label="Bénéfice du palier ${j + 1}"><span class="sfx">€ HT</span></span></td><td><button type="button" class="ib" data-a="ppx" data-j="${j}" aria-label="Retirer le palier">${hi('x', 18)}</button></td></tr>`).join('')}</tbody></table></div><div class="pg-btns pg-mt">${fiBtn('Ajouter un palier', 'ppadd', {}, { c: 'gray', sz: 'sm', icon: 'plus' })}</div>`
      + fx.grid(2, fx.text('au', 'Bénéfice au-delà du dernier palier', { mode: 'decimal', sfx: '€ HT', val: B.au }), '<span></span>', fx.tg('arrondi', 'Arrondir le prix de vente', { on: B.arrondi }), fx.sel('formule', 'Formule d’arrondi', FORMULES, { val: B.formule })))
      + fiSec('Essai', fx.grid(3, `<label class="fi-fld"><span class="lb">Prix d’achat HT</span><span class="fi-in"><input value="${esc(E.pa)}" inputmode="decimal" data-c="ppessai" data-k="pa"><span class="sfx">€</span></span></label>`, `<label class="fi-fld"><span class="lb">TVA</span><span class="fi-in"><select data-c="ppessai" data-k="t">${tauxPossibles(d, g).map(t => `<option value="${t}"${+E.t === t ? ' selected' : ''}>${tauxTxt(t)}</option>`).join('')}</select></span></label>`, fx.ph('Prix de vente proposé', `<b>${enEuros(res.ttc)} TTC</b><br><small class="pg-gris">${enEuros(res.ht)} HT, dont ${enEuros(res.ben)} de bénéfice, avant arrondi</small>`)), { d: 'Le barème enregistré, appliqué à un prix d’achat.' }) : '');
  return fiPage('Prix de vente', `<form data-f="pprix" class="fi-form pg-stack" novalidate>${body}<div class="pg-btns">${fiBtn('Enregistrer', '', {}, { submit: 1 })}</div></form>`);
}
const lirePaliers = (form, B) => B.paliers.map((p, j) => [+(String((form['s' + j] || {}).value || p[0]).replace(',', '.')), +(String((form['b' + j] || {}).value || p[1]).replace(',', '.'))]);
CH.ppact = ecrit('transition.md', el => { const { M } = ctxEtab(); M.params.bareme.actif = el.checked; render(); });
A.ppadd = ecrit('transition.md', (ds, el) => { const { M } = ctxEtab(), B = M.params.bareme; if (el.form) B.paliers = lirePaliers(el.form, B); const last = B.paliers[B.paliers.length - 1]; B.paliers.push([last ? last[0] * 2 : 10, last ? last[1] * 2 : 5]); render(); });
A.ppx = ecrit('transition.md', (ds, el) => { const { M } = ctxEtab(), B = M.params.bareme; if (el.form) B.paliers = lirePaliers(el.form, B); B.paliers.splice(+ds.j, 1); render(); });
CH.ppessai = ecrit('transition.md', el => { const { M } = ctxEtab(); M.params.essai[el.dataset.k] = el.value; render(); });
F.pprix = ecrit('transition.md', (f, form) => {
  const { M } = ctxEtab(), B = M.params.bareme;
  B.actif = !!f.get('actif');
  if (B.actif) {
    const P = lirePaliers(form, B);
    if (P.some(([s, b]) => !(s > 0) || !(b >= 0))) return fiRefuse('Chaque palier a un seuil positif et un bénéfice positif ou nul.');
    if (P.some((p, j) => j && p[0] <= P[j - 1][0])) return fiRefuse('Les seuils des paliers vont en croissant.');
    B.paliers = P; B.au = +(fval(f, 'au').replace(',', '.')) || 0; B.arrondi = !!f.get('arrondi'); B.formule = fval(f, 'formule') || 'neuf';
  }
  render(); fiNotify('Enregistré');
});
function pgParamRel(d, g, D, M) {
  const R = M.params.rel;
  const body = fiSec('', fx.tg('actif', 'Relancer automatiquement les factures impayées', { on: R.actif, help: 'Un e-mail part au client, avec la facture, chaque jour de palier après l’échéance, tant qu’il reste à payer.' }) + fx.tg('part', 'Relancer aussi les particuliers', { on: R.part, help: 'Sans pénalités ni indemnité forfaitaire : elles ne valent qu’entre professionnels.' })
    + `<div class="fi-fld full"><span class="lb">Paliers</span><div class="pg-row">${R.jours.map((j, i) => `<span class="fi-in pg-num"><input name="j${i}" value="${j}" inputmode="numeric" aria-label="Palier ${i + 1}"><span class="sfx">jours</span></span><button type="button" class="ib" data-a="prx" data-j="${i}" aria-label="Retirer le palier">${hi('x', 18)}</button>`).join('')}${fiBtn('Ajouter', 'pradd', {}, { c: 'gray', sz: 'sm', icon: 'plus' })}</div><span class="hp">Jours après l’échéance.</span></div>`);
  return fiPage('Relances', `<form data-f="prel" class="fi-form pg-stack" novalidate>${body}<div class="pg-btns">${fiBtn('Enregistrer', '', {}, { submit: 1 })}</div></form>`);
}
const lireJours = (form, R) => R.jours.map((j, i) => Math.round(+((form['j' + i] || {}).value || j)));
A.pradd = ecrit('transition.md', (ds, el) => { const { M } = ctxEtab(), R = M.params.rel; if (el.form) R.jours = lireJours(el.form, R); R.jours.push((R.jours[R.jours.length - 1] || 0) + 15); render(); });
A.prx = ecrit('transition.md', (ds, el) => { const { M } = ctxEtab(), R = M.params.rel; if (el.form) R.jours = lireJours(el.form, R); R.jours.splice(+ds.j, 1); render(); });
F.prel = ecrit('transition.md', (f, form) => { const { M } = ctxEtab(), R = M.params.rel, J = lireJours(form, R); if (J.some(j => !(j >= 1))) return fiRefuse('Un palier vaut au moins un jour.'); if (new Set(J).size !== J.length) return fiRefuse('Deux paliers ont le même nombre de jours.'); R.jours = J.sort((a, b) => a - b); R.actif = !!f.get('actif'); R.part = !!f.get('part'); render(); fiNotify('Enregistré'); });

/* ------------------------------------------------------------------ Équipe de l’établissement (EquipeDuEtablissement) et Postes reconnus */
function pgEquipe(d, g, D, M, r) {
  const L = membres(d).filter(m => m.role === 'membre' && m.mg === g), resp = D.resp && !D.prop;
  const voit = m => D.prop || m.per === S.per || (D.resp && m.rm !== 'resp');
  const peutAgir = m => m.per !== S.per && (D.prop || (D.resp && m.rm !== 'resp'));
  const cols = [{ h: 'Nom', k: m => esc(m.n), s: m => m.n }, { h: 'Identifiant', k: m => voit(m) ? esc(m.ident) : '<span class="ph">—</span>' }, { h: 'Rôle', k: m => fiBadge(ROLES_ETAB[m.rm], m.rm === 'resp' ? 'primary' : m.rm === 'vend' ? 'info' : 'gray') + (m.nomPar && !m.nomGardee ? ' <small class="pg-gris">nommé par ' + esc(m.nomPar) + '</small>' : '') }, { h: 'Statut', k: m => fiBadge(...STATUT[m.st]) }, { h: 'À surveiller', k: m => { const s = signaux(m); return s.length ? s.map(x => fiBadge(x, 'warning')).join(' ') : '<span class="ph">—</span>'; } }];
  const ra = m => {
    if (!D.equipe && !D.nommer && !D.redonne) return '';
    const a = [];
    if (m.st === 'retire') return '';
    if (peutAgir(m) && m.rm !== 'resp') a.push(fiLink('Rôle et autorisations', 'eqrole', { id: m.id }));
    if (D.nommer && m.rm !== 'resp' && m.st === 'actif') a.push(fiLink('Nommer responsable', 'eqnom', { id: m.id }));
    if ((peutAgir(m) || (D.redonne && m.rm !== 'resp')) && m.st === 'actif') a.push(fiLink('Redonner l’accès', 'memacces', { id: m.id }));
    if (peutAgir(m) && m.st === 'actif') a.push(fiLink('Suspendre', 'memsusp', { id: m.id }, { c: 'warning' }));
    if (peutAgir(m) && m.st === 'suspendu') a.push(fiLink('Réactiver', 'memreact', { id: m.id }, { c: 'success' }));
    if (peutAgir(m)) a.push(fiLink('Retirer de l’établissement', 'eqretire', { id: m.id }, { c: 'danger' }));
    return a.join('');
  };
  void resp;
  return fiPage('Équipe de l’établissement', fiTable({ id: 'equipe', rows: L, cols, ra, search: 1, empty: 'Personne dans cet établissement' }), { acts: D.equipe ? fiBtn('Créer un compte', 'eqcree', {}, { icon: 'plus' }) : '', sub: 'Les comptes de cet établissement. Un compte ne vaut que pour un établissement : une personne qui travaille dans plusieurs établissements a un compte dans chacun.' });
}
A.eqrole = ecrit('transition.md', ds => { const m = leMembre(ds.id), { d } = ctxEtab(); fiModal({ f: 'memrole', h: 'Rôle et autorisations · ' + esc(m.n), w: 'w4', hid: { id: m.id }, body: `${autorisationsDuCompte(d, { roles: estProprietaire() ? ['vend', 'obs', 'resp'] : ['vend', 'obs'], role: m.rm, vals: m.auts || [] })}${fHelp('Le rôle n’est qu’un modèle qui précoche des autorisations. Seuls le propriétaire et les administrateurs qui en ont l’autorisation nomment un responsable.')}` }); autPreparer(); });
A.eqnom = affichage(ds => { const m = leMembre(ds.id); fiConfirm({ f: 'eqnom', h: 'Nommer responsable', icon: 'h-user', hid: { id: m.id }, submit: 'Nommer responsable', body: `<p class="fi-desc">${esc(m.n)} aura tous les droits de l’établissement, sans case : la vente, les achats, l’équipe et les réglages de l’établissement.${estProprietaire() ? '' : ' Le propriétaire en est prévenu, et peut annuler la nomination d’un clic.'}</p>` }); });
F.eqnom = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')), d = PER[S.per].d; m.rm = 'resp'; m.auts = []; if (!estProprietaire()) { m.nomPar = PER[S.per].n; m.nomLe = stamp(); notify(DOS[d].dir, PER[S.per].n + ' a nommé ' + m.n + ' responsable de l’établissement ' + etabLab(d, m.mg) + '.', { v: 'soc', t: 'roles', x: m.id }); } geste('Accès', 'Responsable nommé', m, { portee: m.mg }); closeModal(); render(); fiNotify(esc(m.n) + ' est nommé responsable.'); });
A.eqretire = affichage(ds => { const m = leMembre(ds.id); fiConfirm({ f: 'eqretire', h: 'Retirer de l’établissement', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: m.id }, body: `<p class="fi-desc">${esc(m.n)} perd aussitôt l’accès à l’établissement. Son compte et son historique restent : ses ventes passées gardent son nom.</p>` }); });
F.eqretire = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')), av = STATUT[m.st][0]; m.st = 'retire'; geste('Accès', 'Compte retiré de l’établissement', m, { portee: m.mg, avant: { statut: av }, apres: { statut: 'Retiré' } }); closeModal(); render(); fiNotify(esc(m.n) + ' est retiré de l’établissement.'); });
A.eqcree = ecrit('transition.md', () => { const { d, g } = ctxEtab(), D = droitsEtab(d, g); fiModal({ f: 'eqcree', h: 'Créer un compte', w: 'w4', submit: 'Créer', body: `<p class="fi-desc">Le compte ne vaut que pour ${esc(etabLab(d, g))}. PILIQI lui donne un identifiant de 8 chiffres, qui est aussi son premier mot de passe : remettez-le en main propre.</p>${fx.text('n', 'Nom complet', { req: 1, max: 255 })}${autorisationsDuCompte(d, { roles: ['vend', 'obs'].concat(D.nommer ? ['resp'] : []), role: 'vend' })}` }); autPreparer(); });
F.eqcree = ecrit('transition.md', f => {
  const { d, g } = ctxEtab(), n = fval(f, 'n'), rm = fval(f, 'rm') || 'vend';
  if (!n) return fiRefuse('Saisissez le nom complet.');
  if (rm === 'resp' && !droitsEtab(d, g).nommer) return fiRefuse('Seuls le propriétaire et les administrateurs autorisés nomment un responsable.');
  const ident = nouvelIdentifiant(d), m = mb('m' + uid('n'), null, n, ident, 'membre', { mg: g, rm, auts: autsSaisies(f, rm), mdpId: true, last: null });
  membres(d).push(m); geste('Accès', 'Compte créé', m, { portee: g });
  closeModal(); render(); fiNotify('Compte créé. Son identifiant, qui est aussi son premier mot de passe : ' + ident, 'success', 'Remettez-le en main propre : la personne choisira son mot de passe à sa première connexion.');
});
function pgPostes(d, g, D, M) {
  const ici = M.postes.find(p => p.moi && !p.retire);
  return fiPage('Postes reconnus', fiTable({ id: 'postes', rows: M.postes, cols: [{ h: 'Poste', k: p => esc(p.nom) }, { h: '<span class="sr">Ce navigateur</span>', k: p => p.moi && !p.retire ? fiBadge('Ce navigateur', 'info') : '' }, { h: 'Reconnu par', k: p => esc(p.par) }, { h: 'Le', k: p => fd(p.le) }, { h: 'Retiré', k: p => p.retire ? fd(p.retire) : '<span class="ph">—</span>' }],
    ra: p => p.retire ? '' : fiLink('Retirer', 'poret', { id: p.id }, { c: 'danger' }), empty: 'Aucun poste reconnu', eicon: 'desktop' }), { sub: 'Un compte dont le mot de passe est encore son identifiant ne s’ouvre que sur un poste reconnu de l’établissement.', acts: ici ? '' : fiBtn('Reconnaître ce navigateur', 'ponew', {}, { icon: 'plus' }) });
}
A.ponew = affichage(() => fiModal({ f: 'ponew', h: 'Reconnaître ce navigateur', submit: 'Reconnaître', body: fx.text('nom', 'Nom du poste', { req: 1, max: 60, ph: 'Caisse 1' }) }));
F.ponew = ecrit('transition.md', f => { const { M } = ctxEtab(), nom = fval(f, 'nom'); if (!nom) return fiRefuse('Saisissez le nom du poste.'); M.postes.forEach(p => { p.moi = false; }); M.postes.push({ id: 'po' + uid('n'), nom, moi: true, par: PER[S.per].n, le: TODAY, retire: null }); closeModal(); render(); fiNotify('Ce navigateur est reconnu comme un poste de l’établissement.'); });
A.poret = affichage(ds => fiConfirm({ f: 'poret', h: 'Retirer', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: ds.id }, body: '<p class="fi-desc">Ce poste n’ouvrira plus aucun compte dont le mot de passe est encore son identifiant.</p>' }));
F.poret = ecrit('transition.md', f => { const { M } = ctxEtab(), p = M.postes.find(x => x.id === fval(f, 'id')); p.retire = TODAY; p.moi = false; closeModal(); render(); fiNotify('Le poste est retiré.'); });

/* ------------------------------------------------------------------ La société (lecture seule, depuis un établissement) */
const ACTIVITES = { '0641': 'Vente au détail et réparation de téléphones', '0633': 'Vente au détail et réparation de téléphones', '0655': 'Achat et revente de biens d’occasion', '0702': 'Épicerie fine et cave' };
function pgLaSociete(d) {
  const I = identite(d), Fi = fiscal(d), reg = (REGIMES.find(x => x[0] === Fi.reg) || [, ''])[1];
  return fiPage('La société', fiSec('Identité et réglages fiscaux', fiIl([['Dénomination', esc(I.rs)], ['SIREN', esc(DOS[d].siren)], ['Forme juridique', esc((FORMES.find(x => x[0] === I.forme) || [, I.forme])[1])], ['Type d’activité', esc(ACTIVITES[d] || 'Commerce de détail')], ['Immatriculation', esc(I.imm)], ['N° de TVA', esc(I.tva)], ['Siège', esc([I.adr, I.cp + ' ' + I.ville].join(', '))], ['Régime de TVA', esc(reg) + (Fi.debits ? ' · option pour les débits' : '')], ['Mois de fin d’exercice', ucf(MOIS[Fi.fin - 1])]], 2), { d: 'En lecture seule : seul le propriétaire de la société les change.' }));
}

/* ------------------------------------------------------------------ sauvegarde : si le navigateur manque de place, l'état se garde sans les établissements touchés */
function save() {
  clearTimeout(saveTimer);
  saveTimer = setTimeout(() => {
    try { localStorage.setItem(KEY, JSON.stringify(S)); }
    catch (e) { try { localStorage.setItem(KEY, JSON.stringify(Object.assign({}, S, { md: {} }))); } catch (e2) { /* stockage indisponible */ } }
  }, 120);
}
