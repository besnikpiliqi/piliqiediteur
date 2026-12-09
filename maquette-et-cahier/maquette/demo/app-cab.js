'use strict';
/* ===================================================================
   Espace cabinet (1/2) : aides communes, pages du cabinet, dossier,
   synthèse, pièces, banque
   =================================================================== */
const MC = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];
const NF1 = new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 1 });
const pc2 = s => { const v = parseFloat(String(s == null ? '' : s).replace(/[\s  €]/g, '').replace(',', '.')); return isNaN(v) ? 0 : Math.round(v * 100); };
const inEur = c => ((c || 0) / 100).toFixed(2).replace('.', ',');
const pageHead = (ti, sub = '', extra = '') => `<header class="ph"><div class="pht"><h1>${ti}</h1>${sub ? `<p class="sub">${sub}</p>` : ''}</div>${extra ? `<div class="pha">${extra}</div>` : ''}</header>`;
const dchip = d => `<span class="dc c-${DOS[d].color}" title="${esc(DOS[d].nom)}">${d}</span>`;
const callout = (k, ti, tx, act = '') => `<div class="co ${k}">${ic(k === 'bad' ? 'warn' : k === 'ok' ? 'check' : k === 'warn' ? 'warn' : 'info', 20)}<div class="cot"><b>${ti}</b>${tx ? `<p>${tx}</p>` : ''}${act ? `<div class="coa">${act}</div>` : ''}</div></div>`;
const grid = (cls, ...parts) => `<div class="grid ${cls}">${parts.join('')}</div>`;
const col = (...parts) => `<div class="col">${parts.join('')}</div>`;
const fchips = (cur, items, mk) => `<div class="fcs" role="group">${items.map(([k, l, n]) => `<button class="fc${cur === k ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify(mk(k)))}">${l}${n != null ? ` <span>${n}</span>` : ''}</button>`).join('')}</div>`;
const SRCL = { pa: ['Facture électronique', 'bolt'], client: ['Déposée par le client', 'upload'], mobile: ['Photo (application mobile)', 'mobile'] };
const TVA_ST = { todo: ['À préparer', ''], prep: ['Préparée, à envoyer', 'info'], sent: ['Envoyée au client', 'info'], okc: ['Accord du client reçu', 'warn'], edi: ['Télétransmission en cours', 'info'], acc: ['Déposée · accusé reçu', 'ok'] };
const tvaChip = d => { if (perOpen(d)) return chip('T4 en cours · CA3 en janvier', ''); const s = TVA_ST[tvaSt(d)]; return chip(s[0], s[1]); };
const ROLE = { ec: 'Expert-comptable signataire', cm: 'Chef de mission', col: 'Comptable au quotidien', paie: 'Gestionnaire de paie', jur: 'Juriste' };
const REQ_TY = { question: 'Question', bank: 'Justificatif bancaire', sign: 'Signature', tva: 'Accord TVA', share: 'Partage bancaire', relance: 'Relance client', stmt: 'Relevé bancaire' };
const REQ_ST = { open: ['En attente du client', 'info'], answered: ['Réponse reçue', 'warn'], done: ['Fait', 'ok'], closed: ['Clos', 'ok'], cancel: ['Annulé', ''] };
const ACPT = { '0427': 347000, '0512': 394200 };
const ACC_CHG = Object.keys(ACC).filter(a => /^(20|21|23|6[0-3])/.test(a));
function steps(cur, list) {
  const i = cur === '*' ? list.length : list.findIndex(s => s[0] === cur);
  return `<ol class="steps">${list.map((s, k) => `<li class="${k < i ? 'done' : k === i ? 'cur' : ''}"><span class="sn">${k < i ? ic('check', 12) : k + 1}</span><span class="sl">${s[1]}</span></li>`).join('')}</ol>`;
}
function echList(L, showD = true) {
  if (!L.length) return empty('Aucune échéance à venir', 'cal');
  return `<ul class="ech">${L.map(e => {
    const n = days(TODAY, e.dt);
    const st = e.st === 'done' ? chip('Fait', 'ok') : e.st === 'todo' ? chip(n <= 0 ? 'Aujourd’hui' : 'Dans ' + plural(n, 'jour'), n <= 12 ? 'warn' : '') : chip('Planifié');
    return `<li><span class="edt"><b>${e.dt.slice(8, 10)}</b><small>${MC[+e.dt.slice(5, 7) - 1]}${e.dt.slice(0, 4) !== '2027' ? ' ' + e.dt.slice(0, 4) : ''}</small></span><span class="et">${showD ? dchip(e.d) + ' ' : ''}<b>${esc(e.ti)}</b><small>${esc(e.who)}</small></span><span class="ea">${e.amt != null ? `<b class="amt">${eur0(e.amt)}</b>` : ''}${st}</span></li>`;
  }).join('')}</ul>`;
}
function logList(L, showD = false) {
  if (!L.length) return empty('Aucune activité pour le moment', 'info');
  return `<ul class="log">${L.map(x => `<li>${av(x.by, 'sm')}<span><b>${esc(pname(x.by))}</b> ${esc(x.tx)}<small>${showD && DOS[x.d] ? dchip(x.d) + ' ' : ''}${ftime(x.at)}</small></span></li>`).join('')}</ul>`;
}
function teamHtml(d) {
  return `<ul class="team-l">${Object.entries(DOS[d].team).map(([k, p]) => `<li>${av(p)}<span><b>${personne(p).n}</b><small>${ROLE[k]}</small></span></li>`).join('')}</ul>` +
    (DOS[d].paieExt ? `<p class="muted small">${ic('info', 14)} Paie confiée à un prestataire extérieur : le cabinet comptabilise chaque mois le journal de paie reçu.</p>` : '');
}
function entryLines(e) {
  return `<div class="tw"><table class="t sm"><thead><tr><th>Compte</th><th>Intitulé</th><th class="num">Débit</th><th class="num">Crédit</th></tr></thead><tbody>${e.l.map(l => `<tr><td class="mono">${l.a}</td><td>${esc(accLab(l.a))}${l.t ? ` · <span class="muted">${esc(tiLab(e.d, l.t))}</span>` : ''}${l.x ? ' ' + chip('lettré ' + l.x, 'ok s') : ''}</td><td class="num">${l.d ? eur(l.d) : ''}</td><td class="num">${l.c ? eur(l.c) : ''}</td></tr>`).join('')}</tbody></table></div>`;
}
const entryTotal = e => e.l.reduce((s, l) => s + (l.d || 0), 0);
function srcLab(e) {
  if (e.s === 'an') return 'À-nouveaux au 01/01/2027';
  if (e.s === 'cu') return 'Récapitulatif mensuel (démo : janvier à octobre regroupés par mois)';
  if (e.liq) return 'Liquidation de la TVA';
  if (e.pc) { const p = S.PC.find(x => x.id === e.pc); return (p && SRCL[p.src] ? SRCL[p.src][0] : 'Pièce') + ' · validée par ' + pname(e.by); }
  if (e.bk) return 'Rapprochement bancaire' + (e.by ? ' · ' + pname(e.by) : '');
  if (e.src === 'pa') return 'Facture électronique reçue (plateforme agréée)';
  if (e.src === 'piliqi') return 'Facture émise dans Piliqi par la société';
  if (e.src === 'client') return 'Pièce déposée par le client';
  if (e.src === 'z') return 'Z de caisse';
  if (e.by) return 'Saisie par ' + pname(e.by);
  return 'Comptabilisée';
}

/* ------------------------------------------------------------------ routeur cabinet */
function viewCab(r) {
  switch (r.v) {
    case 'queue': return cabQueue(r);
    case 'ech': return cabEch(r);
    case 'msgs': return cabMsgs(r);
    case 'team': return cabTeam();
    case 'params': return cabParams();
    case 'jur': return cabJur();
    case 'dos': return cabDos(r);
    default: return cabHome();
  }
}

/* ------------------------------------------------------------------ tableau de bord */
function avancement(d) {
  const L = S.L[d], D = DOS[d];
  if (L.st !== 'liee') return { pct: 0, rows: [['Pièces et banque', L.st === 'inv' ? 'Invitation envoyée, en attente' : 'Espace non relié : rien n’arrive au cabinet']] };
  if (D.kind === 'bnc') {
    if (!L.sh.banque) return { pct: 0, rows: [['Banque', 'Non partagée']] };
    const nov = S.B.filter(b => b.d === d && !b.s && bankVisible(b, true)), ok = nov.filter(b => b.st === 'ok').length;
    return { pct: ok / Math.max(1, nov.length) * 100, rows: [['Opérations de novembre', ok + ' / ' + nov.length + ' catégorisées'], ['Janvier à octobre', 'Récupérés et catégorisés']] };
  }
  const booked = S.E.filter(e => e.d === d && e.s === 'd' && /^(VT|AC|PA)$/.test(e.j) && e.dt >= '2027-11-01' && e.dt <= '2027-11-30').length;
  const rej = S.PC.filter(p => p.d === d && p.st === 'rej').length;
  const todoP = S.PC.filter(p => p.d === d && p.st === 'todo' && pieceVisible(p)).length;
  const pp = (booked + rej) / Math.max(1, booked + rej + todoP);
  let pb = 0, bt = 'Relevé de novembre non reçu';
  if (bankOn(d)) { const bl = bankLines(d).filter(b => b.dt <= '2027-11-30'); const ok = bl.filter(b => b.st === 'ok').length; pb = ok / Math.max(1, bl.length); bt = ok + ' / ' + bl.length + ' opérations rapprochées' + (L.sh.banque ? '' : ' (relevé PDF)'); }
  if (D.tvaPer === 'T') return { pct: (pp * 0.53 + pb * 0.47) * 100, rows: [['Pièces et factures', (booked + rej) + ' / ' + (booked + rej + todoP) + ' traitées'], ['Banque', bt], ['TVA du 4e trimestre', 'Période en cours · CA3 en janvier']] };
  const st = tvaSt(d), tv = st === 'acc' ? 1 : (st === 'okc' || st === 'edi') ? 0.75 : (st === 'prep' || st === 'sent') ? 0.5 : 0;
  return { pct: (pp * 0.45 + pb * 0.4 + tv * 0.15) * 100, rows: [['Pièces et factures', (booked + rej) + ' / ' + (booked + rej + todoP) + ' traitées'], ['Banque', bt], ['TVA de novembre', TVA_ST[st][0]]] };
}
function avancementHtml(d) {
  const A = avancement(d);
  return `<div class="avb"><b>${Math.round(A.pct)} %</b>${meter(A.pct)}</div><ul class="kv">${A.rows.map(r => `<li><span>${r[0]}</span><span>${r[1]}</span></li>`).join('')}</ul>`;
}
function cabHome() {
  const p = qui(), T = tasks();
  const DL = DLIST.filter(dosVisible);
  const pcs = S.PC.filter(x => x.st === 'todo' && pieceVisible(x) && DL.includes(x.d)).length;
  const bk = DL.reduce((s, d) => s + (bankOn(d) ? bankLines(d).filter(b => b.st !== 'ok').length : 0), 0);
  const E = DL.flatMap(d => echeances(d)).filter(e => e.st !== 'done').sort((a, b) => a.dt.localeCompare(b.dt));
  const soon = E.filter(e => days(TODAY, e.dt) <= 20);
  let h = pageHead('Bonjour ' + p.fn, fdl(TODAY) + ' · ' + plural(T.length, 'action') + ' à mener sur vos dossiers', btn(ic('search', 16) + 'Rechercher', 'palette', {}, 'q'));
  h += `<div class="tiles">${tile('À traiter', T.length, T.filter(t => t.pr <= 1).length + ' prioritaire' + (T.filter(t => t.pr <= 1).length > 1 ? 's' : ''))}${tile('Pièces à comptabiliser', pcs, 'Reçues des clients et de la plateforme')}${tile('Opérations bancaires', bk, 'À rapprocher ou à catégoriser')}${tile('Échéances sous 20 jours', soon.length, soon.filter(e => e.amt).length ? eur0(soon.reduce((s, e) => s + (e.amt || 0), 0)) + ' pour vos clients' : '')}</div>`;
  const pri = T.slice(0, 7).map(t => `<li>${dchip(t.d)}<span>${esc(t.tx)}</span>${goBtn('Ouvrir', t.r, 'q s')}</li>`).join('');
  h += grid('g2', card('Vos priorités', T.length ? `<ul class="tasks">${pri}</ul>${T.length > 7 ? goLink('Voir les ' + T.length + ' actions', { v: 'queue' }) : ''}` : empty('Rien à traiter : tout est à jour.'), goLink('Tout voir', { v: 'queue' })),
    card('Échéances à venir', echList(E.slice(0, 6)), goLink('Échéancier', { v: 'ech' })));
  /* le portefeuille est désormais la liste « Clients » du cabinet, qui ouvre le dossier */
  h += card('Activité récente', logList(S.log.filter(x => DL.includes(x.d)).slice(0, 8), true));
  return h;
}
function cabQueue(r) {
  const T = tasks(), f = r.f || 'all';
  const L = T.filter(t => f === 'all' || t.d === f);
  const items = [['all', 'Tous', T.length]].concat(DLIST.filter(dosVisible).map(d => [d, DOS[d].court, T.filter(t => t.d === d).length]));
  let h = pageHead('À traiter', 'Calculé en direct à partir de l’état des dossiers : une action faite disparaît de la liste.') + fchips(f, items, k => ({ v: 'queue', f: k }));
  const G = [['Urgent', t => t.pr <= 1], ['Cette semaine', t => t.pr === 2], ['À planifier', t => t.pr >= 3]];
  let any = false;
  for (const [ti, fn] of G) {
    const g = L.filter(fn); if (!g.length) continue; any = true;
    h += card(ti + ` <span class="muted">${g.length}</span>`, `<ul class="tasks">${g.map(t => `<li>${dchip(t.d)}<span>${esc(t.tx)}<small class="blk muted">${esc(DOS[t.d].nom)}</small></span>${goBtn('Ouvrir', t.r, 'q s')}</li>`).join('')}</ul>`);
  }
  return h + (any ? '' : empty('Rien à traiter. Tout est à jour.'));
}
function cabEch(r) {
  const k = r.f || 'all';
  let L = DLIST.filter(dosVisible).flatMap(d => echeances(d));
  if (S.per === 'sarah') L = L.filter(e => e.k === 'Social');
  if (S.per === 'marc') L = L.filter(e => e.k === 'Juridique');
  const kinds = [...new Set(L.map(e => e.k))];
  const F = L.filter(e => k === 'all' || e.k === k).sort((a, b) => a.dt.localeCompare(b.dt));
  let h = pageHead('Échéancier', 'Toutes les échéances fiscales, sociales et juridiques de vos clients, calculées selon les règles 2027.');
  if (kinds.length > 1) h += fchips(k, [['all', 'Toutes', L.length]].concat(kinds.map(x => [x, x, L.filter(e => e.k === x).length])), x => ({ v: 'ech', f: x }));
  const months = [...new Set(F.map(e => e.dt.slice(0, 7)))];
  for (const m of months) h += card(mlab(m).replace(/^./, c => c.toUpperCase()), echList(F.filter(e => e.dt.startsWith(m))));
  return h;
}
function cabMsgs(r) {
  const DL = DLIST.filter(dosVisible);
  const d = r.d || DL.find(x => S.L[x].st === 'liee') || DL[0];
  const conv = DL.map(x => {
    const M = S.msg.filter(m => m.d === x), last = M[M.length - 1];
    return `<button class="cv${x === d ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify({ v: 'msgs', d: x }))}">${dchip(x)}<span><b>${esc(DOS[x].nom)}</b><small>${last ? esc(pname(last.by)) + ' : ' + esc(last.tx.slice(0, 54)) + (last.tx.length > 54 ? '…' : '') : S.L[x].st === 'liee' ? 'Aucun message' : 'Espace non relié'}</small></span></button>`;
  }).join('');
  const body = S.L[d].st === 'liee' ? thread(d) : callout('info', 'Messagerie indisponible', 'Le client n’a pas encore relié son espace Piliqi : la messagerie s’ouvrira dès la liaison.');
  return pageHead('Messagerie', 'Les messages sont rattachés au dossier : toute l’équipe du cabinet les voit, le client les retrouve dans « Mon cabinet ».') + `<div class="msgs"><div class="cvl">${conv}</div><div class="cvt">${card(esc(DOS[d].nom), body)}</div></div>`;
}
function thread(d) {
  const M = S.msg.filter(m => m.d === d), me = qui().sp;
  return `<div class="chat">${M.length ? M.map(m => { const mine = personne(m.by).sp === me; return `<div class="bub${mine ? ' me' : ''}">${av(m.by, 'sm')}<div class="bb2"><div class="bh"><b>${esc(pname(m.by))}</b><small>${ftime(m.at)}</small></div><p>${esc(m.tx)}</p></div></div>`; }).join('') : empty('Aucun message pour le moment', 'chat')}</div>
  <form class="cmp" data-f="msg"><input type="hidden" name="d" value="${d}"><label class="sr" for="tx-${d}">Votre message</label><textarea id="tx-${d}" name="tx" rows="2" placeholder="Écrire un message…" required></textarea><button class="b p" type="submit">${ic('send', 16)}<span>Envoyer</span></button></form>`;
}
const RK = [['prod', 'Production comptable'], ['edi', 'Télétransmission (EDI)'], ['sign', 'Signature des missions'], ['paie', 'Paie et DSN'], ['jur', 'Juridique'], ['invite', 'Inviter un client'], ['valid', 'Publier un conseil'], ['team', 'Gérer l’équipe']];
function cabTeam() {
  const ed = can('team', 1);
  const cell = (p, k) => { const v = ((S.rights[p] || {})[k] || 0); const lab = v === 2 ? 'Modifier' : v === 1 ? (['edi', 'sign', 'invite', 'valid', 'team'].includes(k) ? 'Autorisé' : 'Consulter') : '—'; const c = v ? (v === 2 || ['edi', 'sign', 'invite', 'valid', 'team'].includes(k) ? 'ok' : 'info') : ''; return ed && p !== 'claire' ? `<button class="rc" data-a="right" data-p="${p}" data-k="${k}" title="Cliquer pour changer">${chip(lab, c)}</button>` : chip(lab, c); };
  let h = pageHead('Équipe et droits', ed ? 'Vous pouvez modifier les droits en cliquant sur une case. Les écrans et les boutons s’adaptent aussitôt.' : 'Seule Claire D., associée, peut modifier les droits.');
  h += card('Droits par personne', table([{ h: 'Personne', k: p => `<span class="who2">${av(p, 'sm')}<span><b>${personne(p).n}</b><small class="blk muted">${personne(p).r}</small></span></span>` }].concat(RK.map(([k, l]) => ({ h: l, k: p => cell(p, k) }))), ['claire', 'paul', 'ines', 'sarah', 'marc']));
  h += card('Affectation des dossiers', table([{ h: 'Dossier', k: d => dchip(d) + ' ' + esc(DOS[d].nom) }].concat(Object.keys(ROLE).map(k => ({ h: ROLE[k], k: d => DOS[d].team[k] ? `<span class="who2">${av(DOS[d].team[k], 'xs')} ${personne(DOS[d].team[k]).n}</span>` : '<span class="muted">—</span>' }))), DLIST));
  h += clair('Le client voit dans « Mon cabinet » les personnes affectées à son dossier et leur rôle. Il ne voit jamais les droits internes ni le temps passé par personne.');
  return h;
}
A.right = ecrit('transition.rights', ds => {
  if (!can('team', 1)) return toast('Seule Claire D. peut modifier les droits.', 'warn');
  const R = S.rights[ds.p] || (S.rights[ds.p] = {}), bin = ['edi', 'sign', 'invite', 'valid', 'team'].includes(ds.k);
  R[ds.k] = bin ? (R[ds.k] ? 0 : 1) : ((R[ds.k] || 0) + 1) % 3;
  logA('', 'a modifié les droits de ' + personne(ds.p).n + ' (' + RK.find(x => x[0] === ds.k)[1] + ')');
  render();
});
function cabParams() {
  const R = [
    ['TVA', 'Le régime simplifié (CA12 annuelle et acomptes) est supprimé depuis le 1er janvier 2027. Toutes les entreprises redevables déposent des CA3.', 'Piliqi ne prépare plus de CA12. La dernière, pour 2026, devait être déposée au plus tard le 4 mai 2027.'],
    ['TVA', 'CA3 trimestrielle par défaut si le chiffre d’affaires de l’année précédente ne dépasse pas 1 000 000 € HT (et 1 100 000 € pour l’année en cours). CA3 mensuelle au-delà ou sur option.', 'SAS Atelier Morel : mensuelle sur option. SARL Hôtel des Tilleuls : mensuelle (plus de 1 M€). Le Dr A. K. est exonéré.'],
    ['Facturation électronique', 'Réception obligatoire pour toutes les entreprises depuis le 1er septembre 2026. Émission et e-reporting obligatoires pour les PME et micro-entreprises depuis le 1er septembre 2027.', 'Les factures d’achat arrivent de la plateforme agréée en données structurées, sans OCR. Les ventes créées dans Piliqi sont émises par la plateforme.'],
    ['Impôt sur les sociétés', 'Taux réduit de 15 % jusqu’à 42 500 € de bénéfice pour les PME qui remplissent les conditions, 25 % au-delà. Acomptes les 15 mars, 15 juin, 15 septembre et 15 décembre.', 'Estimation de l’IS 2027 et conseil sur le 4e acompte dans l’onglet « Conseil et IS ».'],
    ['Liasse et 2035', 'Exercice clos le 31/12/2027 : dépôt au plus tard le 3 mai 2028 (deuxième jour ouvré après le 1er mai), délai supplémentaire de 15 jours en EDI (18 mai 2028). Solde de l’IS le 15 mai 2028.', 'Échéancier calculé pour chaque dossier.'],
    ['Social', 'DSN le 15 du mois suivant pour les entreprises de moins de 50 salariés, reportée au jour ouvré suivant : la DSN de décembre est due le lundi 17 janvier 2028.', 'Paie et DSN de SAS Atelier Morel.'],
    ['Fiscalité locale', 'Solde de la CFE au 15 décembre.', 'Rappel dans l’échéancier des trois clients.'],
    ['Comptabilité', 'Plan comptable général issu du règlement ANC n° 2022-06, applicable aux exercices ouverts depuis le 1er janvier 2025.', 'Comptes et présentation des états financiers.'],
  ];
  return pageHead('Règles 2027', 'Le paramétrage légal du millésime 2027. Il est mis à jour par l’éditeur à chaque loi de finances : le cabinet n’a rien à régler.') +
    card('Ce qui s’applique depuis le 1er janvier 2027', `<ul class="rules">${R.map(r => `<li><span class="rk">${r[0]}</span><div><b>${r[1]}</b><p>${r[2]}</p></div></li>`).join('')}</ul>`) +
    clair('Démonstration : la date du jour est simulée au vendredi 3 décembre 2027. Les montants et les personnes sont fictifs.');
}
const JUR = {
  '0427': { forme: 'SAS', cap: '20 000 €', dir: 'J. Morel, président', ass: 'J. Morel (85 %) et A. Morel (15 %)', ag: '2027-06-24', aff: 'Bénéfice 2026 de 58 640 € affecté en autres réserves', dep: '2027-07-15', mode: 'Décisions des associés' },
  '0512': { forme: 'SARL', cap: '50 000 €', dir: 'S. Renaud, gérant majoritaire', ass: 'S. Renaud (60 %) et M. Renaud (40 %)', ag: '2027-06-28', aff: 'Bénéfice 2026 de 64 300 € : 44 300 € en réserves, 20 000 € de dividendes', dep: '2027-07-22', mode: 'Assemblée générale ordinaire' },
};
function cabJur() {
  const L = DLIST.filter(d => DOS[d].kind === 'is');
  return pageHead('Juridique', 'Approbation des comptes, dépôt au greffe et registres des sociétés clientes.') +
    card('Approbation des comptes', table([
      { h: 'Société', k: d => `<button class="lnk strong" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d, t: 'juridique' }))}">${dchip(d)} ${esc(DOS[d].nom)}</button>` },
      { h: 'Dirigeant', k: d => esc(JUR[d].dir) },
      { h: 'Comptes 2026', k: d => `Approuvés le ${fd(JUR[d].ag)} · déposés le ${fd(JUR[d].dep)}` },
      { h: 'Comptes 2027', k: d => S.jur[d].ag ? chip('Approbation prévue le ' + fd(S.jur[d].ag), 'ok') : chip('À programmer avant le 30/06/2028', 'warn') },
      { h: '', k: d => goBtn('Ouvrir', { v: 'dos', d, t: 'juridique' }, 'q s') },
    ], L)) + card('Dernières actions', logList(S.log.filter(x => L.includes(x.d) && (personne(x.by) && x.by === 'marc' || /assembl|approbation|juridique/i.test(x.tx))).slice(0, 6), true));
}

/* ------------------------------------------------------------------ dossier */
function dosTabsBase(d) {
  const D = DOS[d], L = S.L[d], T = [{ k: 'syn', l: 'Synthèse' }];
  const prod = can('prod', 1);
  if (prod && D.kind === 'is') {
    const np = S.PC.filter(p => p.d === d && p.st === 'todo' && pieceVisible(p)).length;
    const nb = bankOn(d) ? bankLines(d).filter(b => b.st !== 'ok').length : 0;
    const nc = controls(d).filter(c => c.st === 'bad').length;
    T.push({ k: 'pieces', l: 'Pièces', n: np }, { k: 'banque', l: 'Banque', n: nb, w: !bankOn(d) }, { k: 'ecr', l: 'Écritures' }, { k: 'comptes', l: 'Comptes' }, { k: 'tva', l: 'TVA', w: tvaSt(d) === 'okc' }, { k: 'ctrl', l: 'Contrôles', n: nc, bad: 1 });
  }
  if (prod && D.kind === 'bnc') {
    const sh = L.st === 'liee' && L.sh.banque;
    T.push({ k: 'banque', l: 'Recettes et dépenses', n: sh ? bnc(d).todo : 0 }, { k: 'bnc', l: 'Déclaration 2035' }, { k: 'ctrl', l: 'Contrôles' });
  }
  if (d === '0427' && can('paie', 1)) T.push({ k: 'paie', l: 'Paie et DSN' });
  if (D.kind === 'is' && can('jur', 1)) T.push({ k: 'juridique', l: 'Juridique' });
  if (D.kind === 'is' && prod) T.push({ k: 'conseil', l: 'Conseil et IS' });
  T.push({ k: 'mission', l: 'Mission' });
  T.push({ k: 'echanges', l: 'Échanges', n: S.req.filter(q => q.d === d && q.st === 'answered').length });
  return T;
}
function cabDos(r) {
  const d = r.d; if (!DOS[d]) return pageIntrouvable();
  const tabs = dosTabs(d); let t = r.t || 'syn';
  if (!tabs.some(x => x.k === t)) t = 'syn';
  const V = { syn: tSyn, pieces: tPieces, banque: tBanque, ecr: tEcr, comptes: tComptes, tva: tTva, ctrl: tCtrl, paie: tPaie, juridique: tJurD, conseil: tConseil, bnc: tBnc, mission: tMission, echanges: tEch };
  return dosHead(d, tabs, t) + `<div class="tabp">${V[t](d, r)}</div>`;
}
function dosHead(d, tabs, t) {
  const D = DOS[d], L = S.L[d];
  const lk = L.st === 'liee' ? chip(ic('link', 13) + 'Espace relié depuis le ' + fd(L.since), 'ok') + (D.kind === 'is' && !L.sh.banque ? chip('Banque non partagée', 'warn') : '')
    : L.st === 'inv' ? chip('Invitation envoyée ' + ftime(L.invAt), 'info') : chip('Espace client non relié', 'bad');
  return `<div class="dhead">
    <div class="crumb">${goLink('Tableau de bord', { v: 'home' })}<span aria-hidden="true">›</span><span>Dossier ${d}</span></div>
    <div class="dtop"><span class="dcode c-${D.color}">${d}</span><div class="dtt"><h1>${esc(D.nom)}</h1><p class="sub">${esc(D.act)} · ${D.kind === 'is' ? 'IS · TVA ' + (D.tvaPer === 'T' ? 'trimestrielle' : 'mensuelle') + ' (CA3)' : 'BNC (2035) · exonéré de TVA'}</p></div>
</div>
    <div class="dmeta">${lk}<span class="team">${Object.values(D.team).map(p => av(p, 'sm')).join('')}</span></div>
    <nav class="tabs" aria-label="Onglets du dossier">${tabs.map(x => `<button class="tab${x.k === t ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d, t: x.k }))}"${x.k === t ? ' aria-current="page"' : ''}>${x.l}${x.n ? `<span class="tn${x.bad ? ' bad' : ''}">${x.n}</span>` : x.w ? '<span class="tdot" title="Action attendue"></span>' : ''}</button>`).join('')}</nav>
  </div>`;
}

/* ------------------------------------------------------------------ synthèse */
function shareCallout(d) {
  const q = S.req.find(x => x.d === d && x.ty === 'share' && x.st === 'open'), qs = S.req.find(x => x.d === d && x.ty === 'stmt' && x.st === 'open');
  if (S.L[d].pdf) return callout('info', 'Relevé de novembre reçu en PDF', 'La banque de novembre est rapprochée à partir du relevé déposé par le gérant. En décembre, il faudra de nouveau attendre le relevé : le partage en lecture seule l’éviterait.',
    q ? chip('Proposition de partage envoyée ' + ftime(q.at), 'info') : can('prod') ? btn(ic('send', 16) + 'Proposer le partage', 'share', { d }, 'q s') : '');
  return callout('warn', 'Banque non partagée', 'Le relevé de novembre n’est pas arrivé : la banque ne peut pas être rapprochée et les paiements par carte restent sans contrepartie. Le dirigeant peut partager son compte en lecture seule depuis son espace Piliqi.',
    (q ? chip('Proposition envoyée ' + ftime(q.at) + ' · en attente de ' + esc(personne(DOS[d].dir).n), 'info') : can('prod') ? btn(ic('send', 16) + 'Proposer le partage', 'share', { d }, 'p s') : '') +
    (qs ? chip('Relevé PDF demandé ' + ftime(qs.at) + ' · en attente', 'info') : can('prod') ? btn('Demander le relevé en PDF', 'askstmt', { d }, 'q s') : ''));
}
function ctrlSummary(d) {
  const C = controls(d), bad = C.filter(c => c.st === 'bad'), warn = C.filter(c => c.st === 'warn');
  return `<div class="cs"><span>${stIcon('ok')} ${C.filter(c => c.st === 'ok').length} satisfaisants</span><span>${stIcon('warn')} ${warn.length} à surveiller</span><span>${stIcon('bad')} ${bad.length} anomalie${bad.length > 1 ? 's' : ''}</span></div>` +
    (bad.concat(warn).length ? `<ul class="ctl sm">${bad.concat(warn).slice(0, 3).map(c => `<li class="${c.st}">${stIcon(c.st)}<div><b>${esc(c.ti)}</b><p>${esc(c.tx)}</p></div></li>`).join('')}</ul>` : '') +
    (can('prod', 1) ? goLink('Voir tous les contrôles', { v: 'dos', d, t: 'ctrl' }) : '');
}
function tSyn(d) {
  const D = DOS[d], L = S.L[d];
  if (D.kind === 'bnc') return synBnc(d);
  const K = kpis(d, '2027-11-30'), ca = monthly(d, '70', -1);
  const prev = d === '0427' ? SEED.S2026.map(v => v * 100) : null;
  const c11 = ca.slice(0, 11).reduce((s, v) => s + v, 0), p11 = prev ? prev.slice(0, 11).reduce((s, v) => s + v, 0) : 0;
  const evo = prev ? (c11 / p11 - 1) * 100 : null;
  let h = '';
  if (D.kind === 'is' && !L.sh.banque) h += shareCallout(d);
  h += `<div class="tiles">${tile('Chiffre d’affaires 2027', eur0(K.ca), prev ? (evo >= 0 ? '+' : '−') + NF1.format(Math.abs(evo)) + ' % sur 11 mois par rapport à 2026' : 'De janvier à novembre')}${tile('Résultat provisoire', eur0(K.res), 'Au 30/11, avant amortissements et impôt')}${tile('Trésorerie', eur0(K.treso), 'Banque et caisse en comptabilité')}${tile('Clients à encaisser', eur0(K.cli), 'Factures non réglées')}${tile('Fournisseurs à payer', eur0(K.fou), 'Factures non réglées')}${tile('TVA ' + perNom(d), eur0(tvaDue(d)), perOpen(d) ? 'Estimation : période en cours' : TVA_ST[tvaSt(d)][0])}</div>`;
  h += grid('g2w', card('Chiffre d’affaires par mois', barChart('ca-' + d, ca, prev), prev ? '<span class="muted small">2026 dans l’info-bulle et le tableau</span>' : ''),
    col(card('Avancement de novembre', avancementHtml(d)), card('Prochaines échéances', echList(echeances(d).filter(e => e.st !== 'done').slice(0, 4), false), goLink('Tout voir', { v: 'ech' }))));
  h += grid('g3', card('Équipe du dossier', teamHtml(d)), card('Contrôles en continu', ctrlSummary(d)), card('Mission 2027', `<ul class="ticks">${D.mission.map(m => `<li>${esc(m)}</li>`).join('')}</ul><p class="muted small">${esc(D.honTxt)}</p>`));
  h += card('Activité sur le dossier', logList(S.log.filter(x => x.d === d).slice(0, 8)));
  return h;
}
function inviteBlock(d) {
  const L = S.L[d];
  let act;
  if (L.st === 'autonome') act = can('invite', 1) ? btn(ic('send', 16) + 'Inviter le Dr A. K. à relier son espace', 'invite', { d }, 'p') : `<span class="muted">${ic('lock', 14)} Paul R. ou Claire D. peuvent envoyer l’invitation.</span>`;
  else if (L.st === 'inv') act = chip('Invitation envoyée ' + ftime(L.invAt), 'info') + (can('invite', 1) ? btn('Relancer', 'invite', { d, re: 1 }, 'q s') : '');
  else act = chip('Espace relié, banque non partagée', 'warn');
  return `<section class="hero-co"><div class="hci">${ic('link', 26)}</div><div class="hct">
    <h2>${L.st === 'inv' ? 'Invitation envoyée : en attente du Dr A. K.' : L.st === 'liee' ? 'Banque non partagée' : 'Le Dr A. K. n’a pas encore relié son espace Piliqi'}</h2>
    <p>Le dossier 2027 est ouvert, mais rien n’arrive automatiquement au cabinet : aucun relevé bancaire depuis janvier, aucune recette ni dépense. Sans liaison, il faudrait réclamer onze relevés et tout saisir au printemps.</p>
    <ul class="ticks"><li>Une fois relié, les onze mois de relevés arrivent d’un coup et sont catégorisés automatiquement : Assurance maladie, Urssaf, CARMF, loyer…</li><li>Le médecin choisit ce qu’il partage et peut arrêter à tout moment. Le cabinet ne peut faire aucun paiement.</li><li>La déclaration 2035 se prépare au fil de l’eau au lieu d’être faite en urgence en avril.</li></ul>
    <div class="coa">${act}</div></div></section>`;
}
function bncMonthly(d) {
  const rec = Array(12).fill(0);
  S.B.filter(b => b.d === d && bankVisible(b, true) && b.st === 'ok' && b.cat && CATS[b.cat][1] === 'rec').forEach(b => { rec[+b.dt.slice(5, 7) - 1] += b.m; });
  return rec;
}
function synBnc(d) {
  const L = S.L[d], D = DOS[d];
  const side = col(card('Prochaines échéances', echList(echeances(d).filter(e => e.st !== 'done').slice(0, 3), false)), card('Équipe du dossier', teamHtml(d)));
  if (!(L.st === 'liee' && L.sh.banque)) return inviteBlock(d) + grid('g2', card('Mission 2027', `<ul class="ticks">${D.mission.map(m => `<li>${esc(m)}</li>`).join('')}</ul><p class="muted small">${esc(D.honTxt)} · lettre de mission à signer après la liaison</p>`), side) + card('Activité sur le dossier', logList(S.log.filter(x => x.d === d).slice(0, 6)));
  const B = bnc(d);
  return `<div class="tiles">${tile('Recettes encaissées', eur0(B.rec), 'De janvier à novembre 2027')}${tile('Dépenses professionnelles', eur0(B.dep), 'Hors prélèvements personnels')}${tile('Bénéfice estimé', eur0(B.res), 'Avant les écritures de clôture')}${tile('Prélèvements personnels', eur0(B.perso), 'Hors déclaration 2035')}</div>` +
    grid('g2w', card('Recettes par mois', barChart('rec-' + d, bncMonthly(d), null)), col(card('Avancement de novembre', avancementHtml(d)), side)) +
    card('Activité sur le dossier', logList(S.log.filter(x => x.d === d).slice(0, 8)));
}
A.invite = ecrit('transition.l', ds => {
  if (!can('invite', 1)) return toast('Votre rôle ne permet pas d’inviter un client.', 'warn');
  const L = S.L[ds.d]; L.st = 'inv'; L.invAt = stamp(); L.invBy = S.per;
  notify('soc:' + ds.d, qui().n + ' (Cabinet Exemple) vous invite à relier votre espace Piliqi', { v: 'mc', t: 'over' });
  logA(ds.d, ds.re ? 'a relancé l’invitation à relier l’espace Piliqi' : 'a invité le Dr A. K. à relier son espace Piliqi'); tick(2);
  toast(ds.re ? 'Invitation relancée' : 'Invitation envoyée au Dr A. K. : elle apparaît dans son espace Piliqi.', 'ok'); render();
});
A.share = ecrit('transition.req', ds => {
  const d = ds.d;
  S.req.unshift({ id: uid('q'), d, ty: 'share', by: S.per, at: stamp(), st: 'open', due: '2027-12-10', ti: 'Partager votre compte bancaire avec le cabinet',
    tx: 'Bonjour, pour rapprocher novembre sans attendre le relevé, vous pouvez partager votre compte en lecture seule : nous voyons les opérations, nous ne pouvons faire aucun paiement, et vous pouvez arrêter quand vous voulez.' });
  notify('soc:' + d, qui().n + ' vous propose de partager votre compte bancaire', { v: 'mc', t: 'todo' });
  logA(d, 'a proposé au dirigeant de partager son compte bancaire'); tick(2); toast('Proposition envoyée à ' + personne(DOS[d].dir).n, 'ok'); render();
});
A.askstmt = ecrit('transition.req', ds => {
  const d = ds.d;
  S.req.unshift({ id: uid('q'), d, ty: 'stmt', by: S.per, at: stamp(), st: 'open', due: '2027-12-08', ti: 'Relevé bancaire de novembre', tx: 'Bonjour, pouvez-vous déposer le relevé de novembre (PDF) ? Il nous manque pour rapprocher la banque.' });
  notify('soc:' + d, qui().n + ' vous demande le relevé bancaire de novembre', { v: 'mc', t: 'todo' });
  logA(d, 'a demandé le relevé bancaire de novembre'); tick(1); toast('Demande envoyée', 'ok'); render();
});

/* ------------------------------------------------------------------ pièces */
const pieceAmt = p => (p.kind === 'z' || p.kind === 'zt') ? p.z.tot : p.kind === 'paie' ? p.tot.brut : (p.ttc || 0);
function tPieces(d, r) {
  const all = S.PC.filter(p => p.d === d && pieceVisible(p));
  const f = r.f || 'todo';
  const cnt = k => all.filter(p => p.st === k).length;
  const list = all.filter(p => f === 'all' || p.st === f).sort((a, b) => (a.st === 'todo' ? 0 : 1) - (b.st === 'todo' ? 0 : 1) || (b.at || b.recu || '').localeCompare(a.at || a.recu || ''));
  const sel = (r.x && all.find(p => p.id === r.x)) || list[0];
  const auto = S.E.filter(e => e.d === d && e.s === 'd' && !e.pc && (e.src === 'pa' || e.src === 'piliqi') && e.dt >= '2027-11-01').length;
  let h = `<div class="bar">${fchips(f, [['todo', 'À traiter', cnt('todo')], ['ok', 'Comptabilisées', cnt('ok')], ['rej', 'Rejetées', cnt('rej')], ['all', 'Toutes', all.length]], k => ({ v: 'dos', d, t: 'pieces', f: k }))}<span class="sp"></span><span class="muted small">${ic('bolt', 14)} ${plural(auto, 'facture')} de novembre déjà comptabilisée${auto > 1 ? 's' : ''} automatiquement (plateforme agréée, ventes Piliqi)</span></div>`;
  if (!sel) return h + empty(f === 'todo' ? 'Toutes les pièces reçues sont comptabilisées.' : 'Aucune pièce dans ce filtre');
  h += `<div class="split${r.x ? ' has-sel' : ''}"><div class="plist">${list.map(p => pieceRow(p, sel, f)).join('') || empty('Aucune pièce dans ce filtre')}</div><div class="pdet">${pieceDetail(sel, f)}</div></div>`;
  return h;
}
function pieceRow(p, sel, f) {
  const s = SRCL[p.src] || SRCL.client;
  const fl = [p.dup && p.st === 'todo' ? chip('Doublon', 'bad s') : '', p.immo ? chip('Immobilisation', 'info s') : '', p.conf != null && p.conf < 90 && p.src !== 'pa' ? chip('Lecture ' + p.conf + ' %', 'warn s') : '', p.kind === 'avoir' ? chip('Avoir', 's') : '', p.st === 'ok' ? chip('Comptabilisée', 'ok s') : '', p.st === 'rej' ? chip('Rejetée', 's') : '', p.cmt ? chip(ic('chat', 12) + 'Commentaire', 's') : ''].join('');
  return `<button class="pr2${sel && sel.id === p.id ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d: p.d, t: 'pieces', f, x: p.id }))}"><span class="srci" title="${s[0]}">${ic(s[1], 16)}</span><span class="pm"><b>${esc(p.four)}</b><small>${esc(p.num)} · ${fds(p.dt)} · ${s[0]}</small><span class="fl">${fl}</span></span><span class="amt">${eur(pieceAmt(p))}</span></button>`;
}
function pieceDetail(p, f) {
  const d = p.d, s = SRCL[p.src] || SRCL.client;
  let h = `<div class="pdh"><button class="b q s only-m" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d, t: 'pieces', f }))}">${ic('chev', 14)} Toutes les pièces</button>
    <h2>${esc(p.four)} <span class="muted">${esc(p.num)}</span></h2><p class="sub">${ic(s[1], 14)} ${s[0]} · ${p.src === 'pa' ? 'reçue' : 'envoyée par ' + esc(p.by)} le ${fd(p.recu)} · <span class="mono small">${esc(p.fn)}</span></p></div>`;
  if (p.dup && p.st === 'todo') { const e = S.E.find(x => x.id === p.dup); if (e) h += callout('bad', 'Cette facture est déjà comptabilisée', `Même fournisseur, même numéro, même montant que l’écriture du ${fd(e.dt)} (${esc(e.p)}, ${eur(entryTotal(e) - (e.l.find(l => l.a === '445660') ? 0 : 0))} au total des lignes) reçue par la plateforme agréée. ${esc(p.by)} l’a aussi envoyée en PDF : c’est un doublon, à rejeter.`); }
  if (p.cmt) h += callout('info', 'Commentaire de ' + esc(p.by), '« ' + esc(p.cmt) + ' »');
  h += `<div class="pgrid"><div class="pdoc">${docPreview(p)}</div><div class="pprop">${p.st === 'todo' ? proposal(p) : bookedInfo(p)}</div></div>`;
  return h;
}
function docPreviewBase(p) {
  const d = p.d;
  if (p.kind === 'z') {
    const z = p.z, R = { '706100': ['Hébergement', 10], '706200': ['Restauration', 10], '707100': ['Boissons sans alcool', 10], '707200': ['Boissons alcoolisées', 20], '706300': ['Locations de salles', 20] };
    let b10 = 0, b20 = 0; Object.entries(z.parts).forEach(([a, v]) => { if (R[a][1] === 10) b10 += v; else b20 += v; });
    return `<div class="ticket"><div class="tk-h"><b>HÔTEL DES TILLEULS</b><small>Rapport Z n°${z.n} · ${esc(z.per)}</small></div><dl>${Object.entries(z.parts).map(([a, v]) => `<dt>${R[a][0]} HT</dt><dd>${n2(v)}</dd>`).join('')}<dt>TVA 10 %</dt><dd>${n2(tvr(b10, 10))}</dd><dt>TVA 20 %</dt><dd>${n2(tvr(b20, 20))}</dd><dt>Taxe de séjour</dt><dd>${n2(z.taxe)}</dd><dt class="tt">TOTAL TTC</dt><dd class="tt"><mark>${n2(z.tot)}</mark></dd><dt>dont espèces</dt><dd>${n2(z.esp)}</dd><dt>dont carte bancaire</dt><dd>${n2(z.cb)}</dd></dl></div><p class="muted small">${ic('mobile', 14)} Photo envoyée depuis l’application mobile · lecture ${p.conf} %</p>`;
  }
  if (p.kind === 'paie') {
    const t = p.tot;
    return `<div class="paper"><div class="pp-h"><b>Journal de paie · novembre 2027</b><span>14 salariés</span></div><table class="pp-t"><tbody><tr><td>Salaires bruts</td><td class="num">${n2(t.brut)}</td></tr><tr><td>Cotisations Urssaf (salariales et patronales)</td><td class="num">${n2(t.urssaf)}</td></tr><tr><td>Retraite complémentaire et prévoyance</td><td class="num">${n2(t.retraite)}</td></tr><tr><td>Prélèvement à la source</td><td class="num">${n2(t.pas)}</td></tr><tr><td><b>Net à payer</b></td><td class="num"><mark>${n2(t.net)}</mark></td></tr></tbody></table></div><p class="muted small">${ic('upload', 14)} PDF du prestataire de paie déposé par ${esc(p.by)}</p>`;
  }
  const lines = p.l.map((l, i) => `<tr><td>${i === 0 ? esc(p.lib) : esc(accLab(l.a))}</td><td class="num">${n2(l.ht)}</td><td class="num">${String(l.r).replace('.', ',')} %</td></tr>`).join('');
  const ht = p.l.reduce((s, l) => s + l.ht, 0), tv = p.l.reduce((s, l) => s + tvr(l.ht, l.r), 0);
  const M = x => p.src === 'pa' ? x : `<mark>${x}</mark>`;
  return `<div class="paper ${p.src}">${p.src === 'pa' ? `<div class="einv">${ic('bolt', 14)} Données structurées reçues de la plateforme agréée : rien à lire ni à ressaisir</div>` : p.src === 'mobile' ? `<div class="photo-h">${ic('mobile', 14)} Photo prise avec l’application mobile</div>` : ''}
    <div class="pp-h"><b>${esc(p.four)}</b><span>${p.kind === 'avoir' ? 'AVOIR' : p.src === 'mobile' ? 'TICKET' : 'FACTURE'} n° ${M(esc(p.num))}</span></div>
    <div class="pp-m"><span>Date : ${M(fd(p.dt))}</span>${p.ech && p.ech !== p.dt ? `<span>Échéance : ${fd(p.ech)}</span>` : ''}<span>Client : ${esc(DOS[d].nom)}</span></div>
    <table class="pp-t"><thead><tr><th>Désignation</th><th class="num">HT</th><th class="num">TVA</th></tr></thead><tbody>${lines}</tbody></table>
    <div class="pp-tot"><span>Total HT</span><b>${n2(ht)}</b><span>TVA</span><b>${n2(tv)}</b><span>Total TTC</span><b>${M(n2(p.ttc))}</b></div>
    ${p.paid ? '<div class="stamp">PAYÉ PAR CARTE</div>' : ''}</div>
    ${p.src !== 'pa' ? `<p class="muted small">${ic('eye', 14)} Lecture automatique : ${p.conf} % de confiance. Les zones surlignées ont été lues sur l’image.</p>` : ''}`;
}
function propTotals(L, ttc) {
  const ht = L.reduce((s, l) => s + l.ht, 0), tv = L.reduce((s, l) => s + tvr(l.ht, l.r), 0), tt = ht + tv;
  return `<div class="kv3"><span>Total HT</span><b>${eur(ht)}</b><span>TVA déductible</span><b>${eur(tv)}</b><span>Total TTC</span><b>${eur(tt)}</b></div>` +
    (tt === ttc ? `<p class="okline">${ic('check', 14)} Concorde avec le total du document</p>` : `<p class="badline">${ic('warn', 14)} Écart de ${eur(tt - ttc)} avec le total du document (${eur(ttc)})</p>`);
}
function immoBox(p) {
  const i = p.immo, ht = p.l.reduce((s, l) => s + l.ht, 0);
  if (!i.mes) return `<div class="immo">${ic('brief', 18)}<div><b>Immobilisation en cours : ${esc(i.lib)}</b><p>Travaux non terminés (situation de chantier) : inscrits en immobilisation en cours, amortis à partir de la réception des travaux, sur ${i.duree} ans.</p></div></div>`;
  const j = days(i.mes, '2027-12-31'), dot = rnd(ht / i.duree * j / 360);
  return `<div class="immo">${ic('brief', 18)}<div><b>Immobilisation proposée : ${esc(i.lib)}</b><p>Plus de 500 € HT : amortissement linéaire sur ${i.duree} ans à partir de la mise en service le ${fd(i.mes)}. Dotation 2027 estimée : ${eur(dot)} (${j} jours).</p></div></div>`;
}
function bankFor(p) { return S.B.find(b => b.d === p.d && b.st !== 'ok' && b.sg && b.sg.k === 'piece' && b.sg.pc === p.id && bankVisible(b, true)); }
function bkCheck(p) {
  const bk = bankFor(p);
  if (bk) return `<label class="chk"><input type="checkbox" name="bk" value="${bk.id}" checked><span>Rapprocher aussi l’opération bancaire du ${fd(bk.dt)} « ${esc(bk.lib)} » (${eur(bk.m)})</span></label>`;
  if (p.paid === 'cb') return `<p class="muted small">${ic('info', 14)} Payée par carte : elle sera rapprochée dès que l’opération bancaire sera visible.</p>`;
  return '';
}
function proposalBase(p) {
  const d = p.d, w = can('prod');
  const dupBtn = p.dup ? 'q' : 'p';
  const acts = `<div class="acts"><button class="b ${dupBtn}" type="submit"${w ? '' : ' disabled'}>${ic('check', 16)}${p.dup ? 'Comptabiliser quand même' : 'Valider l’écriture'}</button>${btn(p.dup ? 'Rejeter le doublon' : 'Rejeter', 'rejpc', { id: p.id }, p.dup ? 'p' : 'q', !w)}${p.src !== 'pa' ? btn('Poser une question', 'askpc', { id: p.id }, 'g', !w) : ''}</div>`;
  if (p.kind === 'z') {
    const z = p.z, R = { '706100': 10, '706200': 10, '707100': 10, '707200': 20, '706300': 20 };
    let b10 = 0, b20 = 0; Object.entries(z.parts).forEach(([a, v]) => { if (R[a] === 10) b10 += v; else b20 += v; });
    const t10 = tvr(b10, 10), t20 = tvr(b20, 20), tot = b10 + b20 + t10 + t20 + z.taxe;
    const L = [{ a: '530000', d: z.esp }, { a: '511500', d: z.cb }].concat(Object.entries(z.parts).map(([a, v]) => ({ a, c: v })), [{ a: '445711', c: t10 }, { a: '445712', c: t20 }, { a: '467100', c: z.taxe }]);
    return `<form class="prop" data-f="book"><input type="hidden" name="pid" value="${p.id}"><h3>Écriture proposée · journal des ventes</h3>${entryLines({ d, l: L })}
      ${tot === z.tot ? `<p class="okline">${ic('check', 14)} Équilibrée et conforme au total du Z (${eur(z.tot)})</p>` : `<p class="badline">${ic('warn', 14)} Écart avec le total du Z</p>`}
      <p class="muted small">${ic('spark', 14)} Ventilation reprise du Z : hébergement, restauration et boissons sans alcool à 10 %, alcool et salles à 20 %, taxe de séjour à reverser à la commune.</p>${bkCheck(p)}${acts}</form>`;
  }
  if (p.kind === 'paie') {
    const L = p.lines;
    return `<form class="prop" data-f="book"><input type="hidden" name="pid" value="${p.id}"><h3>Écriture proposée · journal de paie</h3>${entryLines({ d, l: L })}<p class="okline">${ic('check', 14)} Net à payer (${eur(p.tot.net)}) identique au virement des salaires</p>${bkCheck(p)}${acts}</form>`;
  }
  const accOpts = a => ACC_CHG.map(k => `<option value="${k}"${k === a ? ' selected' : ''}>${k} · ${esc(accLab(k))}</option>`).join('');
  const rOpts = r => [0, 5.5, 10, 20].map(v => `<option value="${v}"${v === r ? ' selected' : ''}>${v === 0 ? 'Sans TVA' : String(v).replace('.', ',') + ' %'}</option>`).join('');
  const rows = p.l.map((l, i) => `<div class="pl-row"><label class="fl"><span>Compte</span><select name="a${i}" data-i="pcalc">${accOpts(l.a)}</select></label><label class="fl sm"><span>Montant HT</span><input name="ht${i}" inputmode="decimal" value="${inEur(l.ht)}" data-i="pcalc" autocomplete="off"></label><label class="fl xs"><span>TVA</span><select name="r${i}" data-i="pcalc">${rOpts(l.r)}</select></label></div>`).join('');
  const tacc = p.l.some(l => l.a.startsWith('2')) ? '404000' : '401000';
  return `<form class="prop" data-f="book"><input type="hidden" name="pid" value="${p.id}"><h3>Écriture proposée · journal des achats</h3>${rows}
    <div class="pl-meta"><span>Fournisseur : <b>${esc(tiLab(d, p.t))}</b> <span class="muted">(${p.t} · compte ${tacc})</span></span><span>Date ${fd(p.dt)}${p.ech && p.ech !== p.dt ? ' · échéance ' + fd(p.ech) : ''}</span></div>
    <div class="pc-tot">${propTotals(p.l, p.ttc)}</div>${p.immo ? immoBox(p) : ''}${bkCheck(p)}${p.note ? `<p class="muted small">${ic('spark', 14)} ${esc(p.note)}</p>` : ''}${acts}</form>`;
}
function bookedInfoBase(p) {
  if (p.st === 'rej') return callout('', 'Pièce rejetée', `Rejetée ${ftime(p.rej.at)} par ${esc(pname(p.rej.by))} : ${esc(p.rej.why)}.${p.rej.tx ? ' « ' + esc(p.rej.tx) + ' »' : ''} Le client a été prévenu.`);
  const e = S.E.find(x => x.id === p.e);
  return callout('ok', 'Comptabilisée', `Validée ${ftime(p.at)} par ${esc(pname(p.byc))}.${p.src !== 'pa' ? ' Le client voit le statut « Comptabilisé » dans ses documents.' : ''}`) + (e ? `<h3>Écriture ${esc(e.p)} du ${fd(e.dt)}</h3>${entryLines(e)}` : '');
}
I.pcalc = affichage(el => {
  const f = el.closest('form'), p = S.PC.find(x => x.id === f.querySelector('[name=pid]').value); if (!p) return;
  const L = p.l.map((_, i) => ({ a: f.querySelector(`[name=a${i}]`).value, ht: pc2(f.querySelector(`[name=ht${i}]`).value), r: +f.querySelector(`[name=r${i}]`).value }));
  f.querySelector('.pc-tot').innerHTML = propTotals(L, p.ttc);
});
F.book = ecrit('transition.b', fd => {
  if (!can('prod')) return toast('Votre rôle ne permet pas de comptabiliser.', 'warn');
  const p = S.PC.find(x => x.id === fd.get('pid')); if (!p || p.st !== 'todo') return;
  const ov = {};
  if (p.kind === 'achat' || p.kind === 'avoir') {
    ov.l = p.l.map((_, i) => ({ a: fd.get('a' + i), ht: pc2(fd.get('ht' + i)), r: +fd.get('r' + i) }));
    if (!ov.l.some(l => l.ht)) return toast('Saisissez le montant hors taxes.', 'warn');
  }
  const e = bookPiece(p, ov);
  S.req.filter(q => q.ans && q.ans.pc === p.id && q.st === 'answered').forEach(q => { q.st = 'closed'; });
  let msg = `Écriture <b>${esc(e.p)}</b> enregistrée`;
  const bid = fd.get('bk');
  if (bid) { const b = S.B.find(x => x.id === bid); if (b && applyBank(b)) msg += ' et paiement rapproché'; }
  logA(p.d, 'a comptabilisé ' + (p.kind === 'z' ? 'le Z de caisse du ' + p.z.per : p.kind === 'paie' ? 'le journal de paie de novembre' : p.four + ' ' + p.num) + (bid ? ' et rapproché le paiement' : ''));
  if (p.src !== 'pa') notify('soc:' + p.d, 'Votre document « ' + p.fn + ' » a été comptabilisé', { v: 'mc', t: 'docs' });
  tick(2); toast(msg, 'ok');
  const nx = S.PC.find(x => x.d === p.d && x.st === 'todo' && pieceVisible(x));
  go({ v: 'dos', d: p.d, t: 'pieces', f: 'todo', x: nx ? nx.id : undefined });
});
A.rejpc = affichage(ds => {
  const p = S.PC.find(x => x.id === ds.id);
  const why = ['Doublon d’une facture déjà comptabilisée', 'Document illisible', 'Facture au nom d’une autre société', 'Dépense personnelle', 'Autre motif'];
  openModal('Rejeter la pièce', `<form data-f="rejpc" id="f-rej"><input type="hidden" name="pid" value="${p.id}"><p><b>${esc(p.four)} ${esc(p.num)}</b> · ${eur(pieceAmt(p))}</p>
    <label class="fl"><span>Motif</span><select name="why">${why.map((w, i) => `<option${(p.dup ? i === 0 : i === 4) ? ' selected' : ''}>${w}</option>`).join('')}</select></label>
    <label class="fl"><span>Message au client (facultatif)</span><textarea name="tx" rows="3">${p.dup ? 'Cette facture nous était déjà parvenue par la plateforme : inutile de l’envoyer en PDF.' : ''}</textarea></label></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-rej">Rejeter</button>`);
});
F.rejpc = ecrit('transition.pc', fd => {
  const p = S.PC.find(x => x.id === fd.get('pid'));
  p.st = 'rej'; p.rej = { why: fd.get('why'), tx: fd.get('tx'), by: S.per, at: stamp() };
  notify('soc:' + p.d, 'Document « ' + p.fn + ' » non retenu : ' + p.rej.why.toLowerCase(), { v: 'mc', t: 'docs' });
  logA(p.d, 'a rejeté ' + p.four + ' ' + p.num + ' (' + p.rej.why.toLowerCase() + ')'); tick(1); closeModal(); toast('Pièce rejetée, le client est prévenu', 'ok');
  const nx = S.PC.find(x => x.d === p.d && x.st === 'todo' && pieceVisible(x));
  go({ v: 'dos', d: p.d, t: 'pieces', f: 'todo', x: nx ? nx.id : undefined });
});
A.askpc = affichage(ds => {
  const p = S.PC.find(x => x.id === ds.id);
  openModal('Poser une question au client', `<form data-f="askpc" id="f-askpc"><input type="hidden" name="pid" value="${p.id}"><p>À propos de <b>${esc(p.four)} ${esc(p.num)}</b> (${eur(pieceAmt(p))})</p>
    <label class="fl"><span>Question</span><textarea name="tx" rows="4" required>Bonjour, pouvez-vous préciser l’objet de cette dépense (${esc(p.four)}, ${eur(pieceAmt(p))}) ?</textarea></label>
    <label class="fl"><span>Réponse attendue avant le</span><input type="date" name="due" value="2027-12-10"></label></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-askpc">${ic('send', 16)}Envoyer</button>`);
});
F.askpc = ecrit('transition.req', fd => {
  const p = S.PC.find(x => x.id === fd.get('pid'));
  S.req.unshift({ id: uid('q'), d: p.d, ty: 'question', pc: p.id, by: S.per, at: stamp(), st: 'open', due: fd.get('due'), ti: 'Question sur ' + p.four + ' ' + p.num, tx: fd.get('tx') });
  notify('soc:' + p.d, qui().n + ' vous pose une question sur ' + p.four + ' ' + p.num, { v: 'mc', t: 'todo' });
  logA(p.d, 'a posé une question au client sur ' + p.four + ' ' + p.num); tick(1); closeModal(); toast('Question envoyée : elle apparaît dans « À faire » chez le client.', 'ok'); render();
});

/* ------------------------------------------------------------------ banque */
function sgText(b) {
  const d = b.d;
  if (b.st === 'ok') { const e = S.E.find(x => x.id === b.e); return `<span class="okc">${ic('check', 12)} ${e ? esc(e.lib) : (b.cat ? esc(CATS[b.cat][0]) : 'Rapprochée')}${b.byc ? ' · ' + esc(pname(b.byc)) : ''}</span>`; }
  const sg = b.sg;
  if (!sg) { const q = S.req.find(x => x.bk === b.id); return `<span class="warnc">${ic('warn', 12)} ${q ? (q.st === 'open' ? 'Justificatif demandé au client ' + ftime(q.at) : 'Le client a répondu') : 'Aucune facture ni pièce correspondante'}</span>`; }
  if (sg.k === 'let') { const inv = S.E.find(x => x.d === d && x.p === sg.inv); const tl = inv && inv.l.find(l => l.t); return `${ic('link', 12)} Facture ${esc(sg.inv)}${tl ? ' · ' + esc(tiLab(d, tl.t)) : ''} : lettrage automatique`; }
  if (sg.k === 'piece') { const p = S.PC.find(x => x.id === sg.pc); return p && p.st === 'ok' ? `${ic('link', 12)} Pièce comptabilisée : ${esc(p.four)} ${esc(p.num)}` : `${ic('clip', 12)} Pièce reçue, à comptabiliser d’abord : ${esc(p ? p.four + ' ' + p.num : '')}`; }
  if (sg.k === 'rule') return `${ic('spark', 12)} ${esc(sg.lab)} → ${sg.a} ${esc(accLab(sg.a))}`;
  if (sg.k === 'loan') return `${ic('spark', 12)} ${esc(sg.lab)} : capital ${eur(sg.cap)}, intérêts ${eur(sg.it)}`;
  return '';
}
const byDateDesc = (a, b) => b.dt.localeCompare(a.dt) || (+b.id.slice(1)) - (+a.id.slice(1));
function bankAct(b) {
  const w = can('prod');
  if (b.st === 'ok') return chip('Rapprochée', 'ok');
  let a = '';
  if (bankReady(b)) a = btn(ic('check', 14) + 'Valider', 'bkok', { id: b.id }, 'p s', !w);
  else if (b.sg && b.sg.k === 'piece') a = goBtn('Voir la pièce', { v: 'dos', d: b.d, t: 'pieces', f: 'todo', x: b.sg.pc }, 'q s');
  else { const q = S.req.find(x => x.bk === b.id); a = q ? (q.st === 'open' ? chip('Demandé', 'info') : goBtn('Voir la réponse', { v: 'dos', d: b.d, t: 'echanges' }, 'q s')) : btn('Demander au client', 'bkask', { id: b.id }, 'q s', !w); }
  return a + (b.sg && b.sg.k === 'piece' ? '' : btn('Affecter', 'bkman', { id: b.id }, 'g s', !w, 'Choisir le compte vous-même'));
}
function tBanque(d, r) {
  const D = DOS[d], L = S.L[d];
  if (D.kind === 'bnc') return tRecDep(d, r);
  if (!bankOn(d)) return bankNotShared(d);
  const R = rappro(d), all = bankLines(d).sort(byDateDesc);
  const f = r.f || (all.some(b => b.st !== 'ok') ? 'todo' : 'all');
  const list = all.filter(b => f === 'all' || (f === 'todo' ? b.st !== 'ok' : b.st === 'ok'));
  const ready = all.filter(bankReady);
  const calc = R.stmt - R.todoSum + R.boSum, gap = calc - R.book;
  const rap = `<div class="rap"><div class="rr"><span>Solde du relevé bancaire au 30/11/2027</span><b>${eur(R.stmt)}</b></div>
    <div class="rr"><span>Opérations du relevé pas encore comptabilisées (${R.todo.length})</span><b>${eur(-R.todoSum)}</b></div>
    <div class="rr"><span>Chèques émis, pas encore débités (${R.bookOnly.length})</span><b>${eur(R.boSum)}</b></div>
    <div class="rr tot"><span>Solde du compte 512 « Banque » en comptabilité</span><b>${eur(R.book)}</b></div>
    <div class="rr ${gap ? 'bad' : 'ok'}"><span>${gap ? 'Écart à expliquer' : 'Écart inexpliqué'}</span><b>${eur(gap)} ${gap ? ic('warn', 14) : ic('check', 14)}</b></div></div>` +
    clair(R.todo.length ? 'Le relevé et la comptabilité concordent : la différence vient seulement des opérations encore à traiter' + (R.bookOnly.length ? ' et des chèques émis, pas encore encaissés' : '') + '.' : 'Toutes les opérations de novembre sont comptabilisées.' + (R.bookOnly.length ? ' Seuls restent les chèques émis, pas encore encaissés : c’est normal.' : ''));
  let h = (L.sh.banque ? '' : shareCallout(d)) + grid('g2w', card('Opérations bancaires' + (L.sh.banque ? '' : ' ' + chip('Relevé PDF importé', 'info s')), `<div class="bar">${fchips(f, [['todo', 'À traiter', all.filter(b => b.st !== 'ok').length], ['ok', 'Rapprochées', all.filter(b => b.st === 'ok').length], ['all', 'Toutes', all.length]], k => ({ v: 'dos', d, t: 'banque', f: k }))}<span class="sp"></span>${ready.length ? btn(ic('check', 16) + 'Valider les ' + ready.length + ' propositions prêtes', 'bkall', { d }, 'p s', !can('prod')) : ''}</div>` +
    (list.length ? `<ul class="bk">${list.map(b => `<li class="${b.st}"><span class="bkd">${fds(b.dt)}</span><span class="bkl"><b>${esc(b.lib)}</b><small>${sgText(b)}</small></span><span class="bkm amt ${b.m > 0 ? 'pos' : ''}">${b.m > 0 ? '+' : '−'}${eur(Math.abs(b.m))}</span><span class="bka">${bankAct(b)}</span></li>`).join('')}</ul>` : empty('Tout est rapproché.'))),
    card('État de rapprochement', rap));
  return h;
}
function bankNotShared(d) {
  const rows = MOIS.slice(0, 10).map((m, i) => ({ m, i }));
  return shareCallout(d) + grid('g2', card('Pourquoi partager la banque ?', `<ul class="ticks"><li>Les opérations arrivent chaque jour : plus besoin d’attendre le relevé PDF du mois.</li><li>Piliqi rapproche automatiquement les factures, les Z de caisse, les remises de carte et les échéances de prêt.</li><li>Accès en lecture seule : le cabinet ne peut faire aucun paiement.</li><li>Le gérant peut arrêter le partage à tout moment depuis son espace.</li></ul>`),
    d !== '0512' ? card('Historique', '<p>Le partage de la banque a été arrêté par la société : les opérations ne remontent plus au cabinet. Les mois déjà rapprochés restent dans la comptabilité.</p>') : card('Relevés reçus en 2027', table([{ h: 'Mois', k: x => x.m.replace(/^./, c => c.toUpperCase()) }, { h: 'Relevé', k: x => 'PDF reçu le ' + String(3 + (x.i % 4)).padStart(2, '0') + '/' + String(x.i + 2).padStart(2, '0') }, { h: '', k: () => chip('Rapproché', 'ok') }], rows, { cls: 'compact' }) + `<p class="badline">${ic('warn', 14)} Novembre : relevé non reçu</p>`));
}
A.bkok = ecrit('transition.b', ds => {
  if (!can('prod')) return toast('Votre rôle ne permet pas de rapprocher.', 'warn');
  const b = S.B.find(x => x.id === ds.id);
  if (applyBank(b)) { logA(b.d, 'a rapproché « ' + b.lib + ' »'); tick(1); toast('Opération rapprochée : écriture créée et facture lettrée', 'ok'); render(); }
});
A.bkall = ecrit('transition.b', ds => {
  if (!can('prod')) return;
  let n = 0; bankLines(ds.d).filter(bankReady).forEach(b => { if (applyBank(b)) n++; });
  logA(ds.d, 'a validé ' + plural(n, 'rapprochement') + ' proposé' + (n > 1 ? 's' : '') + ' par Piliqi'); tick(2);
  toast(plural(n, 'opération rapprochée', 'opérations rapprochées') + ' en un clic', 'ok'); render();
});
A.bkask = affichage(ds => {
  const b = S.B.find(x => x.id === ds.id), d = b.d, bnc_ = DOS[d].kind === 'bnc';
  const tx = bnc_ ? `Bonjour Docteur, nous voyons un paiement de ${eur(-b.m)} « ${b.lib} » le ${fd(b.dt)}. S’agit-il d’une dépense professionnelle (merci de joindre la facture) ou personnelle ?`
    : `Bonjour, nous voyons une opération de ${eur(Math.abs(b.m))} « ${b.lib} » le ${fd(b.dt)} sans facture correspondante. Pouvez-vous déposer le justificatif ?`;
  openModal('Demander un justificatif', `<form data-f="bkask" id="f-bkask"><input type="hidden" name="id" value="${b.id}"><p>Opération du ${fd(b.dt)} : <b>${esc(b.lib)}</b> (${eur(b.m)})</p>
    <label class="fl"><span>Message</span><textarea name="tx" rows="4">${esc(tx)}</textarea></label><label class="fl"><span>Réponse attendue avant le</span><input type="date" name="due" value="2027-12-10"></label></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-bkask">${ic('send', 16)}Envoyer la demande</button>`);
});
F.bkask = ecrit('transition.req', fd => {
  const b = S.B.find(x => x.id === fd.get('id')), d = b.d;
  S.req.unshift({ id: uid('q'), d, ty: 'bank', bk: b.id, by: S.per, at: stamp(), st: 'open', due: fd.get('due'), ti: 'Justificatif : ' + b.lib.replace(/^(CB|PRLV SEPA|VIR SEPA|VIR|PRLV) /, '') + ' (' + eur(Math.abs(b.m)) + ', le ' + fds(b.dt) + ')', tx: fd.get('tx') });
  notify('soc:' + d, qui().n + ' vous demande un justificatif pour une opération de ' + eur(Math.abs(b.m)), { v: 'mc', t: 'todo' });
  logA(d, 'a demandé un justificatif pour « ' + b.lib + ' »'); tick(1); closeModal(); toast('Demande envoyée : elle apparaît dans « À faire » chez le client.', 'ok'); render();
});
const ACC_MAN = Object.keys(ACC).filter(a => /^(4[0-6]|6|7|108|455)/.test(a));
A.bkman = affichage(ds => {
  const b = S.B.find(x => x.id === ds.id);
  if (DOS[b.d].kind === 'bnc') return toast('Choisissez la catégorie dans la liste de la ligne.', 'info');
  openModal('Affecter l’opération', `<form data-f="bkman" id="f-bkman"><input type="hidden" name="id" value="${b.id}"><p>${fd(b.dt)} · <b>${esc(b.lib)}</b> · ${eur(b.m)}</p>
    <label class="fl"><span>Compte</span><select name="a">${ACC_MAN.map(a => `<option value="${a}"${a === (b.m < 0 ? '606300' : '471000') ? ' selected' : ''}>${a} · ${esc(accLab(a))}</option>`).join('')}</select></label>
    ${b.m < 0 ? `<label class="fl"><span>TVA récupérable</span><select name="r"><option value="0" selected>Sans TVA (pas de facture)</option><option value="20">20 %</option><option value="10">10 %</option><option value="5.5">5,5 %</option></select></label>` : '<input type="hidden" name="r" value="0">'}
    <label class="fl"><span>Libellé de l’écriture</span><input name="lab" value="${esc(b.lib)}"></label><p class="muted small">${ic('info', 14)} Sans justificatif, la TVA ne devrait pas être récupérée : préférez « Demander au client » si vous n’avez pas la facture.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-bkman">Enregistrer</button>`);
});
F.bkman = ecrit('transition.b', fd => {
  const b = S.B.find(x => x.id === fd.get('id'));
  const e = ruleEntry(b.d, b, fd.get('a'), b.m < 0 ? +fd.get('r') : 0, fd.get('lab') || b.lib);
  b.st = 'ok'; b.e = e.id; b.byc = S.per; b.at = stamp();
  S.req.filter(q => q.bk === b.id && q.st === 'open').forEach(q => { q.st = 'closed'; });
  logA(b.d, 'a affecté « ' + b.lib + ' » au compte ' + fd.get('a')); tick(1); closeModal(); toast('Opération comptabilisée et rapprochée', 'ok'); render();
});
function catSelect(b) {
  const G = [['rec', 'Recettes'], ['dep', 'Dépenses professionnelles'], ['perso', 'Personnel']];
  return `<select class="cat" data-c="bkcat" data-id="${b.id}" aria-label="Catégorie"${can('prod') ? '' : ' disabled'}>${b.cat ? '' : '<option value="">À catégoriser…</option>'}${G.map(([k, l]) => `<optgroup label="${l}">${Object.entries(CATS).filter(([, v]) => v[1] === k).map(([c, v]) => `<option value="${c}"${c === b.cat ? ' selected' : ''}>${esc(v[0])}</option>`).join('')}</optgroup>`).join('')}</select>`;
}
function tRecDep(d, r) {
  const L = S.L[d];
  if (!(L.st === 'liee' && L.sh.banque)) return inviteBlock(d);
  const B = bnc(d), f = r.f || 'nov';
  const nov = S.B.filter(b => b.d === d && !b.s && bankVisible(b, true)).sort(byDateDesc);
  const cu = S.B.filter(b => b.d === d && b.s === 'cu').sort(byDateDesc);
  const list = f === 'nov' ? nov : cu;
  let h = `<div class="tiles">${tile('Recettes', eur0(B.rec), 'Janvier à novembre')}${tile('Dépenses professionnelles', eur0(B.dep))}${tile('Prélèvements personnels', eur0(B.perso), 'Non déductibles')}${tile('À catégoriser', B.todo, B.todo ? 'Une question au client suffit' : 'Tout est catégorisé', B.todo ? 'warn' : '')}</div>`;
  h += card('Opérations du compte professionnel', `<div class="bar">${fchips(f, [['nov', 'Novembre (détail)', nov.length], ['cu', 'Janvier à octobre (récapitulatif mensuel)', cu.length]], k => ({ v: 'dos', d, t: 'banque', f: k }))}</div>
    <ul class="bk">${list.map(b => `<li class="${b.st}"><span class="bkd">${fds(b.dt)}</span><span class="bkl"><b>${esc(b.lib)}</b><small>${b.st === 'ok' ? (b.auto ? `${ic('spark', 12)} Catégorisée automatiquement` : `${ic('check', 12)} Catégorisée par ${esc(pname(b.byc || 'paul'))}`) : sgText(b)}</small></span><span class="bkm amt ${b.m > 0 ? 'pos' : ''}">${b.m > 0 ? '+' : '−'}${eur(Math.abs(b.m))}</span><span class="bka">${catSelect(b)}${b.st !== 'ok' && !S.req.some(q => q.bk === b.id) ? btn('Demander', 'bkask', { id: b.id }, 'q s', !can('prod')) : ''}</span></li>`).join('')}</ul>`);
  return h + clair('Chaque catégorie correspond à une rubrique de la déclaration 2035 : en changeant une catégorie, la déclaration se met à jour immédiatement.');
}
CH.bkcat = ecrit('transition.b', el => {
  if (!can('prod')) return;
  const b = S.B.find(x => x.id === el.dataset.id); if (!el.value) return;
  b.cat = el.value; b.st = 'ok'; b.auto = 0; b.byc = S.per; b.at = stamp();
  S.req.filter(q => q.bk === b.id && q.st !== 'closed').forEach(q => { q.st = 'closed'; });
  logA(b.d, 'a catégorisé « ' + b.lib + ' » : ' + CATS[b.cat][0]); tick(1); toast('Catégorie enregistrée : la 2035 est à jour', 'ok'); render();
});
