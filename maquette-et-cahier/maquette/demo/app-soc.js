'use strict';
/* ===================================================================
   Espace société : Accueil, Ventes, Achats, Banque et menu « Mon cabinet »
   =================================================================== */
const OPEN0 = { '0388': 1234000 };
const addDays = (iso, n) => new Date(Date.parse(iso + 'T12:00:00') + n * 864e5).toISOString().slice(0, 10);
function bankBal(d) { return (OPEN0[d] != null ? OPEN0[d] : SEED.STMT[d]) + S.B.filter(b => b.d === d).reduce((s, b) => s + b.m, 0); }
const mcHead = (ti, sub = '', extra = '') => `<div class="eyebrow">${ic('brief', 14)} Mon cabinet${S.L[PER[S.per].d].st === 'liee' ? ' · Cabinet Exemple' : ''}</div>` + pageHead(ti, sub, extra);
const SOC_ST = { answered: ['Répondu · en cours au cabinet', 'info'], done: ['Fait', 'ok'], closed: ['Traité par le cabinet', 'ok'], cancel: ['Annulé par le cabinet', ''] };
const htFrom = (ttc, r) => { const h = rnd(ttc * 100 / (100 + r)); for (const k of [0, -1, 1, -2, 2]) if (h + k + tvr(h + k, r) === ttc) return h + k; return h; };
function newTiers(d, nom) {
  S.ti[d] = S.ti[d] || {};
  const ex = Object.entries(Object.assign({}, TI[d], S.ti[d])).find(([k, v]) => k[0] === 'F' && v.toLowerCase() === nom.toLowerCase());
  if (ex) return ex[0];
  const k = 'F9' + String(S.nid++).padStart(3, '0'); S.ti[d][k] = nom; return k;
}
function makePiece(d, def, fn, src = 'client', extra = {}) {
  const ttc = def.l.reduce((s, l) => s + l.ht + tvr(l.ht, l.r), 0);
  const p = Object.assign({ id: uid('pc'), d, src, by: PER[S.per].n, recu: TODAY, fn, four: def.four, t: def.t || newTiers(d, def.four), num: def.num, dt: def.dt, ech: def.ech || def.dt,
    l: clone(def.l), ttc, conf: def.conf, st: 'todo', kind: 'achat', lib: def.lib }, extra);
  S.PC.push(p); return p;
}
function genericPiece(d, o) {
  const r = o.r != null ? o.r : 20, ht = o.ttc ? htFrom(o.ttc, r) : 0, four = o.four || 'Fournisseur à identifier';
  return makePiece(d, { four, num: o.num || 'Sans numéro', dt: o.dt || TODAY, lib: o.lib || 'Dépense à préciser', l: [{ a: o.a || '606300', ht, r }], conf: o.ttc ? 80 : 0 }, o.fn, 'client',
    Object.assign({ note: o.ttc ? 'Montant et nature indiqués par ' + PER[S.per].n + ' au dépôt : à vérifier sur le document.' : 'Montant non indiqué au dépôt : à lire sur le document.' }, o.extra || {}));
}

/* ------------------------------------------------------------------ routeur société */
function viewSoc(r) {
  const d = PER[S.per].d;
  switch (r.v) {
    case 'acc': return socAcc(d);
    case 'ventes': return socVentes(d, r);
    case 'achats': return socAchats(d, r);
    case 'banque': return socBanque(d, r);
    default: return mcView(d, r);
  }
}
function mcView(d, r) {
  const L = S.L[d], t = r.t || 'over';
  if (t === 'liaison') return mcLiaison(d);
  if (L.st !== 'liee') return mcHead('Vue d’ensemble', L.st === 'inv' ? 'Une invitation de votre expert-comptable vous attend.' : 'Aucun cabinet n’est encore relié à votre espace Piliqi.') + mcNotLinked(d);
  const V = { over: mcOver, todo: mcTodo, msg: mcMsg, docs: mcDocs, compta: mcCompta, decl: mcDecl, paie: mcPaie, jur: mcJur, mission: mcMission };
  const ok = V[t] && (t !== 'paie' || d === '0427') && (t !== 'jur' || DOS[d].kind === 'is');
  return (ok ? V[t] : mcOver)(d, r);
}

/* ------------------------------------------------------------------ non relié : invitation */
function mcNotLinked(d, short = false) {
  const L = S.L[d];
  if (L.st === 'inv') {
    return `<section class="hero-co inv"><div class="hci">${ic('mail', 26)}</div><div class="hct"><h2>Le Cabinet Exemple vous invite à relier votre espace</h2>
      <p>${esc(pname(L.invBy))}, chef de mission, vous a envoyé une invitation ${ftime(L.invAt)}. Une fois relié, vous retrouvez ici tout ce que le cabinet fait pour vous : demandes, documents, déclarations, échéances.</p>
      ${short ? '' : `<ul class="ticks"><li>Vous choisissez ce que vous partagez : compte bancaire, justificatifs, factures électroniques.</li><li>Lecture seule : le cabinet ne peut faire aucun paiement. Vous pouvez arrêter le partage à tout moment.</li><li>Vos relevés depuis janvier arrivent au cabinet d’un coup : plus rien à envoyer au printemps pour la 2035.</li></ul>`}
      <div class="coa">${btn(ic('check', 16) + 'Accepter et choisir ce que je partage', 'accept', {}, 'p')}</div></div></section>`;
  }
  return `<section class="hero-co"><div class="hci">${ic('link', 26)}</div><div class="hct"><h2>Aucun cabinet relié</h2>
    <p>Votre expert-comptable utilise Piliqi ? Une fois relié, vous voyez ici tout son travail sur votre dossier, et il reçoit vos relevés et justificatifs sans que vous ayez rien à envoyer.</p>
    ${short ? '' : `<ul class="ticks"><li>Fini les relevés envoyés par e-mail : le cabinet voit votre compte professionnel en lecture seule.</li><li>Vos dépenses sont classées au fil de l’année : la 2035 est prête dès le printemps.</li><li>Demandes, documents et échéances (URSSAF, CFE, 2035) réunis au même endroit.</li><li>Vous choisissez ce que vous partagez, et vous pouvez arrêter à tout moment.</li></ul>`}
    <div class="coa">${L.ask ? chip('Demande envoyée au Cabinet Exemple ' + ftime(L.ask), 'info') : btn(ic('send', 16) + 'Demander une invitation au Cabinet Exemple', 'askinv', {}, 'q')}</div></div></section>`;
}
A.askinv = ecrit('transition.l', () => {
  const d = PER[S.per].d; S.L[d].ask = stamp();
  notify('cab:' + d, PER[S.per].n + ' souhaite relier son espace Piliqi au cabinet', { v: 'dos', d, t: 'syn' });
  logA(d, 'a demandé à relier son espace Piliqi au cabinet'); tick(1); toast('Le Cabinet Exemple est prévenu', 'ok'); render();
});
A.accept = affichage(() => {
  const d = PER[S.per].d;
  const it = [['banque', 'Mon compte bancaire professionnel', 'En lecture seule : opérations depuis le 1er janvier 2027, puis chaque jour.', 1], ['pieces', 'Mes justificatifs', 'Les factures et photos que je dépose dans Piliqi.', 1], ['fact', 'Mes factures électroniques', 'Factures d’achat reçues par la plateforme agréée.', 1]];
  openModal('Relier mon espace au Cabinet Exemple', `<form data-f="accept" id="f-acc"><p>Choisissez ce que le cabinet peut voir. Vous pourrez changer d’avis à tout moment dans « Liaison et partage ».</p>
    <ul class="shl">${it.map(([k, l, tx, on]) => `<li><label class="tog"><input type="checkbox" name="${k}" value="1"${on ? ' checked' : ''}><span class="sw" aria-hidden="true"></span><span class="sr">${l}</span></label><div><b>${l}</b><p>${tx}</p></div></li>`).join('')}</ul>
    <p class="muted small">${ic('lock', 14)} Le cabinet ne peut faire aucun paiement, ni modifier vos données.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-acc">${ic('link', 16)}Relier mon espace</button>`);
});
F.accept = ecrit('transition.l', fd => {
  const d = PER[S.per].d, L = S.L[d];
  L.st = 'liee'; L.since = TODAY; L.sh = { banque: fd.get('banque') ? 1 : 0, pieces: fd.get('pieces') ? 1 : 0, fact: fd.get('fact') ? 1 : 0 };
  const parts = [L.sh.banque && 'compte bancaire', L.sh.pieces && 'justificatifs', L.sh.fact && 'factures électroniques'].filter(Boolean);
  S.lh.unshift({ d, by: S.per, at: stamp(), tx: 'Espace relié au Cabinet Exemple' + (parts.length ? ' · partage : ' + parts.join(', ') : '') });
  notify('cab:' + d, PER[S.per].n + ' a relié son espace Piliqi' + (L.sh.banque ? ' et partagé son compte bancaire' : ''), { v: 'dos', d, t: L.sh.banque ? 'bnc' : 'syn' });
  logA(d, 'a accepté l’invitation et relié son espace Piliqi' + (parts.length ? ' (partage : ' + parts.join(', ') + ')' : ''));
  tick(2); closeModal(); toast('Votre espace est relié au Cabinet Exemple', 'ok'); go({ v: 'mc', t: 'over' });
});

/* ------------------------------------------------------------------ vue d’ensemble */
function socTiles(d) {
  if (DOS[d].kind === 'bnc') { const B = bnc(d, false); return `<div class="tiles s3">${tile('Recettes 2027', eur0(B.rec), 'Encaissées de janvier à novembre')}${tile('Dépenses professionnelles', eur0(B.dep))}${tile('Bénéfice estimé', eur0(B.res), 'Avant les écritures de clôture')}</div>`; }
  const K = kpis(d, '2027-11-30');
  return `<div class="tiles s3">${tile('Chiffre d’affaires 2027', eur0(K.ca), 'De janvier à novembre')}${tile('Résultat provisoire', eur0(K.res), 'Avant amortissements et impôt')}${tile('Trésorerie en comptabilité', eur0(K.treso), 'Banque et caisse au 30/11')}</div>`;
}
function openReqs(d) { return S.req.filter(q => q.d === d && q.st === 'open').sort((a, b) => (a.due || '').localeCompare(b.due || '')); }
function reqMini(L) { return `<ul class="tasks">${L.map(q => `<li>${chip(REQ_TY[q.ty] || 'Demande', 's')}<span>${esc(q.ti)}<small class="blk muted">${esc(pname(q.by))}${q.due ? ' · avant le ' + fds(q.due) : ''}</small></span>${goBtn('Répondre', { v: 'mc', t: 'todo' }, 'p s')}</li>`).join('')}</ul>`; }
function mcOver(d) {
  const D = DOS[d], L = S.L[d], open = openReqs(d), adv = S.adv[d];
  let h = mcHead('Vue d’ensemble', `Votre dossier n° ${d} : tout le travail du cabinet sur ${esc(D.nom)}, en temps réel.`);
  if (adv) h += callout('ok', 'Conseil de ' + esc(pname(adv.by)) + ' · ' + ftime(adv.pub), esc(adv.tx), goBtn('Voir mes déclarations', { v: 'mc', t: 'decl' }, 'q s'));
  if (D.kind === 'is' && !L.sh.banque) h += callout('info', 'Votre compte bancaire n’est pas partagé avec le cabinet', 'Le cabinet attend votre relevé chaque mois pour rapprocher la banque. En partageant votre compte en lecture seule, il travaille au fil de l’eau et vous sollicite moins. Il ne peut faire aucun paiement, et vous pouvez arrêter à tout moment.', btn(ic('link', 16) + 'Partager mon compte', 'shareon', {}, 'p s') + goBtn('En savoir plus', { v: 'mc', t: 'liaison' }, 'q s'));
  h += grid('g2', `<div class="col">${card('Ce que le cabinet attend de vous', open.length ? reqMini(open.slice(0, 4)) + (open.length > 4 ? goLink('Voir les ' + open.length + ' demandes', { v: 'mc', t: 'todo' }) : '') : empty('Rien à faire : le cabinet a tout ce qu’il lui faut.'), open.length ? chip(open.length + ' en attente', 'warn') : '')}
    ${card('Où en est votre comptabilité', avancementHtml(d) + `<p class="muted small">${ic('info', 14)} Novembre est en cours de traitement : ce suivi se met à jour à chaque action du cabinet.</p>`)}</div>`,
    `<div class="col">${card('Votre équipe au cabinet', teamHtml(d) + `<div class="acts">${goBtn(ic('chat', 16) + 'Écrire un message', { v: 'mc', t: 'msg' }, 'q s')}</div>`)}
    ${card('Prochaines échéances', echList(echeances(d).filter(e => e.st !== 'done').slice(0, 4), false), goLink('Mes déclarations', { v: 'mc', t: 'decl' }))}</div>`);
  h += card('Vos chiffres, tenus par le cabinet', socTiles(d) + `<p class="muted small">Comptabilité à jour au 30/11/2027. Le détail est dans « ${D.kind === 'bnc' ? 'Recettes et dépenses' : 'Comptabilité'} ».</p>`);
  h += card('Fil d’activité du dossier', logList(S.log.filter(x => x.d === d).slice(0, 8)) + clair('Vous voyez ici chaque action faite sur votre dossier, par le cabinet comme par vous.'));
  return h;
}

/* ------------------------------------------------------------------ À faire */
const BANK_ATT = {
  b31: { fn: 'facture-marketplace-pro-MP-88412.pdf', tx: 'Voici la facture : serre-joints et gabarits de pose pour l’atelier.', four: 'Marketplace Pro', t: 'F0120', num: 'MP-88412', dt: '2027-11-25', lib: 'Serre-joints et gabarits de pose', l: [{ a: '606300', ht: 53542, r: 20 }], conf: 93 },
  b56: { fn: 'facture-proxi-distrib-PD-261127.pdf', tx: 'Achat de dépannage pour le petit-déjeuner, en attendant la livraison de Primeurs du Val.', four: 'Proxi Distrib', t: 'F0030', num: 'PD-261127', dt: '2027-11-26', lib: 'Denrées pour le petit-déjeuner', l: [{ a: '601100', ht: 27147, r: 5.5 }], conf: 91 },
};
function sampleForBase(q) {
  if (q.ty === 'bank' && BANK_ATT[q.bk]) return { fn: BANK_ATT[q.bk].fn, tx: BANK_ATT[q.bk].tx, def: BANK_ATT[q.bk] };
  if (q.ty === 'bank' && DOS[q.d].kind === 'bnc') return { tx: 'Achat personnel (lave-linge pour la maison), payé par erreur avec la carte du cabinet.' };
  if (q.ty === 'stmt') return { fn: 'releve-novembre-2027.pdf', tx: 'Voici le relevé de novembre.' };
  if (q.id === 'q1') return { fn: 'avenant-credit-bail-fourgon.pdf', tx: 'Voici l’avenant signé : le loyer passe à 412 € HT par mois depuis octobre.' };
  return null;
}
function answerForm(q) {
  const smp = sampleFor(q), bncBank = q.ty === 'bank' && DOS[q.d].kind === 'bnc';
  return `<form class="stack ansf" data-f="answer"><input type="hidden" name="id" value="${q.id}">
    ${bncBank ? `<fieldset class="seg"><legend>Cette dépense est…</legend><label><input type="radio" name="nat" value="perso" checked><span>Personnelle</span></label><label><input type="radio" name="nat" value="pro"><span>Professionnelle</span></label></fieldset>` : ''}
    <label class="fl"><span>Votre réponse</span><textarea name="tx" rows="3" placeholder="Écrire une réponse…">${esc(smp && smp.tx || '')}</textarea></label>
    <div class="attrow"><label class="b q s filebtn">${ic('clip', 16)}Joindre un fichier<input type="file" name="file" accept=".pdf,image/*" data-c="upfile"></label><span class="fname muted small"></span>
    ${smp && smp.fn ? `<label class="chk"><input type="checkbox" name="sample" value="1" checked><span>Joindre l’exemple « ${esc(smp.fn)} »</span></label>` : ''}</div>
    <div class="acts"><button class="b p" type="submit">${ic('send', 16)}Envoyer la réponse</button></div></form>`;
}
function tvaClient(d, c, due) {
  return `<div class="tvabox"><div class="big-amt"><small>${c.L25 ? 'Crédit de TVA' : 'À payer le ' + fd(due)}</small><b>${eur(c.L32 || c.L25)}</b></div><ul class="kv">
    <li><span>Vos ventes de novembre, hors taxes</span><b>${eur(c.A1)}</b></li><li><span>TVA facturée à vos clients</span><b>${eur(c.L16)}</b></li>
    <li><span>− TVA payée sur vos achats et frais</span><b>${eur(c.L20)}</b></li>${c.L19 ? `<li><span>− TVA payée sur vos investissements</span><b>${eur(c.L19)}</b></li>` : ''}
    <li class="tot"><span>= TVA à reverser à l’État</span><b>${eur(c.L32)}</b></li></ul></div>`;
}
function reqBodyBase(q) {
  const d = q.d;
  if (q.ty === 'tva') {
    const T = S.tva[d][q.ym], c = T.snap, due = perDue(d);
    return tvaClient(d, c, due) + clair('La TVA que vous facturez à vos clients ne vous appartient pas : vous la reversez chaque mois, moins celle que vous avez payée sur vos dépenses. Le montant sera prélevé sur votre compte le ' + fd(due) + '.') +
      `<details class="more"><summary>Voir la déclaration complète (CA3), ligne par ligne</summary>${ca3Table(d, c)}</details>
      <div class="acts">${btn(ic('check', 16) + 'Donner mon accord', 'tvaok', { id: q.id }, 'p')}${goBtn('Poser une question', { v: 'mc', t: 'msg' }, 'q')}</div>`;
  }
  if (q.ty === 'sign') return `<div class="lm"><b>${esc(LMD[d].nl || 'Lettre de mission')}</b><ul class="ticks">${DOS[d].mission.map(m => `<li>${esc(m)}</li>`).join('')}</ul><p class="muted small">${esc(DOS[d].honTxt)}</p></div>${signState(q.k)}<div class="acts">${btn(ic('pen', 16) + 'Lire et signer', 'signcli', { id: q.id }, 'p')}</div>`;
  if (q.ty === 'share') return `<ul class="ticks"><li>Lecture seule : le cabinet voit les opérations, il ne peut faire aucun paiement.</li><li>Plus besoin d’envoyer le relevé chaque mois : la banque est rapprochée au fil de l’eau.</li><li>Vous arrêtez le partage quand vous voulez, dans « Liaison et partage ».</li></ul><div class="acts">${btn(ic('link', 16) + 'Partager mon compte en lecture seule', 'shareon', {}, 'p')}${goBtn('Voir les réglages', { v: 'mc', t: 'liaison' }, 'q')}</div>`;
  if (q.ty === 'relance') return `<form class="stack" data-f="relsend"><input type="hidden" name="id" value="${q.id}"><label class="fl"><span>Courriel à ${esc(tiLab(d, q.tt))}</span><textarea name="draft" rows="9">${esc(q.draft)}</textarea></label><div class="acts"><button class="b p" type="submit">${ic('send', 16)}Envoyer la relance</button>${btn('Pas nécessaire', 'reqdecl', { id: q.id }, 'q')}</div></form>`;
  return answerForm(q);
}
function reqSoc(q) {
  const late = q.due && q.due < TODAY;
  return `<section class="card rqc"><div class="rqh">${chip(REQ_TY[q.ty] || 'Demande', 's')}${q.due ? chip((late ? 'En retard · ' : 'Avant le ') + fds(q.due), late ? 'bad s' : days(TODAY, q.due) <= 7 ? 'warn s' : 's') : ''}<span class="muted small">${av(q.by, 'xs')} ${esc(pname(q.by))} · ${ftime(q.at)}</span></div>
    <h3 class="rqt">${esc(q.ti)}</h3><p>${esc(q.tx)}</p>${reqBody(q)}</section>`;
}
function mcTodo(d) {
  const open = openReqs(d);
  const past = S.req.filter(q => q.d === d && q.st !== 'open').sort((a, b) => ((b.ans && b.ans.at) || b.at).localeCompare((a.ans && a.ans.at) || a.at)).slice(0, 8);
  let h = mcHead('À faire', open.length ? plural(open.length, 'demande') + ' du cabinet. Répondez ici : le cabinet est prévenu aussitôt.' : 'Aucune demande en attente.');
  h += open.length ? open.map(reqSoc).join('') : card('', empty('Rien à faire pour le moment : le cabinet a tout ce qu’il lui faut.'));
  if (past.length) h += card('Déjà traité', `<ul class="rql">${past.map(q => { const s = SOC_ST[q.st] || SOC_ST.done; return `<li class="rq"><div class="rqh">${chip(REQ_TY[q.ty] || 'Demande', 's')}${chip(s[0], s[1] + ' s')}<span class="muted small">${ftime(q.ans ? q.ans.at : q.at)}</span></div><b>${esc(q.ti)}</b>${q.ans ? `<p class="muted">${esc(pname(q.ans.by))} : ${esc(q.ans.tx)}</p>${(q.ans.att || []).map(a => `<span class="att">${ic('clip', 12)} ${esc(a)}</span>`).join('')}` : ''}</li>`; }).join('')}</ul>`);
  return h;
}
F.answer = ecrit('transition.b', fd => {
  const q = S.req.find(x => x.id === fd.get('id')); if (!q || q.st !== 'open') return;
  const d = q.d, f = fd.get('file'), smp = fd.get('sample') ? sampleFor(q) : null;
  const att = [f && f.name ? f.name : '', smp && smp.fn ? smp.fn : ''].filter(Boolean);
  const nat = fd.get('nat') || '', tx = (fd.get('tx') || '').trim();
  if (!tx && !att.length && !nat) return toast('Écrivez une réponse ou joignez un document.', 'warn');
  q.ans = { by: S.per, at: stamp(), tx: tx || (nat ? (nat === 'perso' ? 'Dépense personnelle.' : 'Dépense professionnelle.') : 'Document joint.'), att };
  if (nat) q.ans.nat = nat;
  q.st = 'answered';
  if (q.ty === 'bank' && DOS[d].kind !== 'bnc' && att.length) {
    const b = S.B.find(x => x.id === q.bk);
    const p = smp && smp.def ? makePiece(d, smp.def, smp.fn, 'client', { paid: 'cb' }) : genericPiece(d, { fn: att[0], ttc: Math.abs(b.m), four: b.lib.replace(/^(CB|PRLV SEPA|PRLV|VIR SEPA|VIR) /, '').replace(/ \d\d\/\d\d$/, ''), dt: b.dt, extra: { paid: 'cb' } });
    b.sg = { k: 'piece', pc: p.id }; q.ans.pc = p.id;
  }
  if (q.ty === 'stmt' && att.length) S.L[d].pdf = '2027-11-30';
  if (q.ty === 'question' && att.length) att.forEach(a => S.docs.unshift({ id: uid('d'), d, dt: TODAY, ti: a, k: 'Dépôt', by: S.per }));
  notify('cab:' + d, PER[S.per].n + ' a répondu : « ' + q.ti + ' »', { v: 'dos', d, t: 'echanges' });
  logA(d, 'a répondu à la demande « ' + q.ti + ' »' + (att.length ? ' et joint ' + plural(att.length, 'document') : ''));
  tick(2); toast('Réponse envoyée : le cabinet est prévenu', 'ok'); render();
});
A.tvaok = ecrit('transition.req', ds => {
  const q = S.req.find(x => x.id === ds.id), d = q.d, T = S.tva[d][q.ym];
  if (!T || T.st !== 'sent') { toast('Le cabinet a modifié cette déclaration : elle vous sera renvoyée.', 'warn'); return render(); }
  T.st = 'okc'; T.okAt = stamp(); T.okBy = S.per; q.st = 'done'; q.ans = { by: S.per, at: stamp(), tx: 'Accord donné pour ' + eur(T.snap.L32) + '.' };
  notify('cab:' + d, PER[S.per].n + ' a donné son accord sur la TVA de novembre (' + eur(T.snap.L32) + ') : à télétransmettre', { v: 'dos', d, t: 'tva' }, 'tva');
  logA(d, 'a donné son accord sur la TVA de novembre (' + eur(T.snap.L32) + ')'); tick(1); toast('Accord transmis : le cabinet télétransmet votre déclaration', 'ok'); render();
});
A.signcli = affichage(ds => {
  const q = S.req.find(x => x.id === ds.id), d = q.d, D = DOS[d];
  openModal(esc(LMD[d].nl || 'Lettre de mission'), `<form data-f="signcli" id="f-sign"><input type="hidden" name="id" value="${q.id}"><div class="paper lmdoc"><div class="pp-h"><b>Cabinet Exemple · Expertise comptable</b><span>${esc(LMD[d].nl || 'Lettre de mission')}</span></div>
    <p><b>Client :</b> ${esc(D.nom)} · SIREN ${D.siren}</p><p><b>Missions confiées :</b></p><ul class="ticks">${D.mission.map(m => `<li>${esc(m)}</li>`).join('')}</ul>
    <p><b>Honoraires :</b> ${esc(D.honTxt)}, prélevés le 25 de chaque mois.</p><p><b>Vos engagements :</b> transmettre les pièces au fil de l’eau, répondre aux demandes du cabinet, donner votre accord sur les déclarations.</p>
    <p class="muted small">Signée par Claire D., expert-comptable, ${ftime(S.sign[q.k].cab)}.</p></div>
    <label class="fl"><span>Votre nom, pour signer</span><input name="nom" value="${esc(PER[S.per].n)}" required></label>
    <label class="chk"><input type="checkbox" name="ok" value="1" required><span>J’ai lu la lettre de mission et j’accepte les conditions générales du cabinet.</span></label></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-sign">${ic('pen', 16)}Signer électroniquement</button>`, 'wide');
});
F.signcli = ecrit('transition.sign', fd => {
  const q = S.req.find(x => x.id === fd.get('id')), d = q.d;
  S.sign[q.k].cli = stamp(); q.st = 'done'; q.ans = { by: S.per, at: stamp(), tx: 'Signée électroniquement par ' + fd.get('nom') + '.' };
  S.docs.unshift({ id: uid('d'), d, dt: TODAY, ti: (LMD[d].nl || 'Lettre de mission') + ' (signée par les deux parties)', k: 'Mission' });
  notify('cab:' + d, PER[S.per].n + ' a signé la ' + (LMD[d].nl || 'lettre de mission').toLowerCase(), { v: 'dos', d, t: 'mission' });
  logA(d, 'a signé électroniquement la ' + (LMD[d].nl || 'lettre de mission').toLowerCase()); tick(1); closeModal(); toast('Lettre de mission signée : elle est rangée dans vos documents', 'ok'); render();
});
function shareBank(d, on) {
  const L = S.L[d]; L.sh.banque = on ? 1 : 0; if (on) L.shAt = stamp();
  S.lh.unshift({ d, by: S.per, at: stamp(), tx: on ? 'Partage du compte bancaire activé (lecture seule)' : 'Partage du compte bancaire arrêté' });
  if (on) S.req.filter(q => q.d === d && q.ty === 'share' && q.st === 'open').forEach(q => { q.st = 'done'; q.ans = { by: S.per, at: stamp(), tx: 'Partage activé.' }; });
  if (on) S.req.filter(q => q.d === d && q.ty === 'stmt' && q.st === 'open').forEach(q => { q.st = 'done'; q.ans = { by: S.per, at: stamp(), tx: 'Plus nécessaire : le compte bancaire est désormais partagé avec le cabinet.' }; });
  notify('cab:' + d, PER[S.per].n + (on ? ' partage désormais son compte bancaire (lecture seule)' : ' a arrêté le partage de son compte bancaire'), { v: 'dos', d, t: 'banque' });
  logA(d, on ? 'a activé le partage de son compte bancaire en lecture seule' : 'a arrêté le partage de son compte bancaire'); tick(1);
}
A.shareon = ecrit('transition.req', () => { const d = PER[S.per].d; shareBank(d, true); toast('Compte partagé en lecture seule : le cabinet voit vos opérations dès maintenant', 'ok'); render(); });
F.relsend = ecrit('transition.req', fd => {
  const q = S.req.find(x => x.id === fd.get('id')), d = q.d, cl = tiLab(d, q.tt);
  q.st = 'done'; q.draft = fd.get('draft'); q.ans = { by: S.per, at: stamp(), tx: 'Relance envoyée à ' + cl + '.' };
  notify('cab:' + d, PER[S.per].n + ' a envoyé la relance à ' + cl, { v: 'dos', d, t: 'comptes', x: 'cli' });
  logA(d, 'a envoyé la relance de la facture ' + q.inv + ' à ' + cl); tick(1); toast('Relance envoyée à ' + esc(cl), 'ok'); render();
});
A.reqdecl = ecrit('transition.req', ds => {
  const q = S.req.find(x => x.id === ds.id); q.st = 'closed'; q.ans = { by: S.per, at: stamp(), tx: 'Pas nécessaire pour le moment.' };
  notify('cab:' + q.d, PER[S.per].n + ' ne souhaite pas relancer ' + tiLab(q.d, q.tt) + ' pour le moment', { v: 'dos', d: q.d, t: 'echanges' });
  logA(q.d, 'a choisi de ne pas relancer ' + tiLab(q.d, q.tt) + ' pour le moment'); tick(1); render();
});
CH.upfile = affichage(el => {
  const f = el.files && el.files[0], out = el.closest('form').querySelector('.fname');
  if (out) out.textContent = f ? f.name : (el.closest('.drop') ? 'PDF ou photo · facture, ticket, note de frais' : '');
  const dz = el.closest('.drop'); if (dz) dz.classList.toggle('has', !!f);
});

/* ------------------------------------------------------------------ messages */
function mcMsg(d) {
  S.rd['msg:' + S.per] = S.msg.filter(m => m.d === d).map(m => m.id);
  return mcHead('Messages', 'Vos échanges avec le cabinet : toute l’équipe affectée à votre dossier les voit.') + grid('g2w', card('Conversation avec le Cabinet Exemple', thread(d)), card('Votre équipe', teamHtml(d)));
}

/* ------------------------------------------------------------------ documents */
const NAT = [['601000', 'Matières et marchandises', 20], ['602200', 'Fournitures', 20], ['606300', 'Petit matériel, outillage', 20], ['606140', 'Carburant', 20], ['625700', 'Repas, réceptions', 10], ['625100', 'Déplacements, parking', 20], ['615500', 'Entretien, réparations', 20], ['606800', 'Produits d’accueil et d’entretien', 20], ['601100', 'Denrées alimentaires', 5.5]];
const NATD = { '0427': ['601000', '602200', '606300', '606140', '625700', '625100', '615500'], '0512': ['601100', '606800', '615500', '602200', '606300', '625100'] };
const UPS = {
  '0427': [
    { k: 'cvp', lab: 'Facture Colles & Vernis Pro · 583,80 €', fn: 'facture-colles-vernis-CVP-2027-4471.pdf', src: 'client', def: { four: 'Colles & Vernis Pro', t: 'F0081', num: 'CVP-2027-4471', dt: '2027-11-30', ech: '2027-12-30', lib: 'Colles, vernis et abrasifs', l: [{ a: '602200', ht: 48650, r: 20 }], conf: 96 } },
    { k: 'park', lab: 'Ticket de parking (photo) · 14,40 €', fn: 'photo-ticket-parking.jpg', src: 'mobile', def: { four: 'Parking Gare Centre', num: 'PK-301127-88', dt: '2027-11-30', lib: 'Stationnement, rendez-vous de chantier', l: [{ a: '625100', ht: 1200, r: 20 }], conf: 88 }, paid: 'cb' },
  ],
  '0512': [{ k: 'hhp', lab: 'Facture Hygiène Hôtel Pro · 412,80 €', fn: 'facture-hygiene-hotel-pro-HHP-7731.pdf', src: 'client', def: { four: 'Hygiène Hôtel Pro', num: 'HHP-7731', dt: '2027-11-29', ech: '2027-12-29', lib: 'Produits d’accueil et d’entretien', l: [{ a: '606800', ht: 34400, r: 20 }], conf: 94 } }],
  '0388': [{ k: 'fmp', lab: 'Facture de fournitures médicales · 128,40 €', fn: 'facture-fournitures-medicales-novembre.pdf' }],
};
function uploadCard(d) {
  const bncK = DOS[d].kind === 'bnc', nat = NAT.filter(n => (NATD[d] || []).includes(n[0]));
  const sm = (UPS[d] || []).map(s => btn(ic('file', 14) + esc(s.lab), 'upsample', { k: s.k }, 'q s')).join('');
  return card('Déposer un justificatif', `<form class="upf" data-f="upload"><label class="drop"><input type="file" name="file" accept=".pdf,image/*" data-c="upfile" aria-label="Choisir un fichier"><span class="dz">${ic('upload', 22)}<b>Glissez un fichier ici ou cliquez pour le choisir</b><small class="fname">PDF ou photo · facture, ticket, note de frais</small></span></label>
    ${bncK ? '' : `<div class="fgrid"><label class="fl"><span>Fournisseur</span><input name="four" placeholder="Ex. : Quincaillerie Martel" autocomplete="off"></label><label class="fl"><span>Montant TTC (€)</span><input name="ttc" inputmode="decimal" placeholder="0,00" autocomplete="off"></label><label class="fl"><span>Nature</span><select name="a"><option value="">Je ne sais pas</option>${nat.map(n => `<option value="${n[0]}">${n[1]}</option>`).join('')}</select></label></div>`}
    <label class="fl"><span>Un mot pour le cabinet (facultatif)</span><input name="cmt" placeholder="Ex. : repas avec un client, chantier Lumen" autocomplete="off"></label>
    <div class="acts"><button class="b p" type="submit">${ic('send', 16)}Envoyer au cabinet</button><span class="muted small">${ic('mobile', 14)} Avec l’application mobile, une photo suffit.</span></div></form>
    ${sm ? `<div class="samples"><span class="muted small">Pas de fichier sous la main ? Essayez avec un exemple :</span>${sm}</div>` : ''}`);
}
/* Documents → Charges : la page des charges, et sa fenêtre « Ajouter une charge » ouverte */
A.mcch = affichage(() => { const d = PER[S.per].d; go({ v: 'fin', t: 'charges' }); A.chadd({ d, m: '' }); });
function afterUpload(d, fn, p) {
  notify('cab:' + d, PER[S.per].n + ' a déposé « ' + fn + ' »', p ? { v: 'dos', d, t: 'pieces', f: 'todo', x: p.id } : { v: 'dos', d, t: 'syn' });
  logA(d, 'a déposé le justificatif « ' + fn + ' »'); tick(1);
  toast(p ? 'Charge déposée avec sa pièce : le cabinet la reçoit aussitôt' : 'Document envoyé : le cabinet le reçoit immédiatement', 'ok'); render();
}
F.upload = ecrit('transition.pc', (fd, form) => {
  const d = PER[S.per].d, f = fd.get('file');
  if (!f || !f.name) return toast('Choisissez d’abord un fichier, ou essayez avec un exemple.', 'warn');
  const cmt = (fd.get('cmt') || '').trim();
  if (DOS[d].kind === 'bnc') { S.docs.unshift({ id: uid('d'), d, dt: TODAY, ti: f.name, k: 'Dépôt', by: S.per, cmt }); return afterUpload(d, f.name); }
  const a = fd.get('a'), N = NAT.find(n => n[0] === a);
  const p = genericPiece(d, { fn: f.name, four: (fd.get('four') || '').trim(), ttc: pc2(fd.get('ttc')), a: a || '606300', r: N ? N[2] : 20, lib: N ? N[1] : 'Dépense à préciser', extra: { demo: 1, cmt: cmt || undefined } });
  void form; afterUpload(d, f.name, p);
});
A.upsample = ecrit('transition.pc', ds => {
  const d = PER[S.per].d, s = (UPS[d] || []).find(x => x.k === ds.k); if (!s) return;
  if (!s.def) { S.docs.unshift({ id: uid('d'), d, dt: TODAY, ti: s.fn, k: 'Dépôt', by: S.per }); return afterUpload(d, s.fn); }
  const p = makePiece(d, s.def, s.fn, s.src, { demo: 1, paid: s.paid }); afterUpload(d, s.fn, p);
});
const pst = p => p.st === 'ok' ? chip('Comptabilisé', 'ok s') : p.st === 'rej' ? chip('Non retenu', 'warn s') : chip('Reçu par le cabinet', 'info s');
function pieceSoc(p) {
  const e = p.e && S.E.find(x => x.id === p.e), s = SRCL[p.src] || SRCL.client;
  const body = p.st === 'ok' ? `<p class="okline">${ic('check', 14)} Comptabilisé ${ftime(p.at)} par ${esc(pname(p.byc))}</p>${e ? entryLines(e) : ''}`
    : p.st === 'rej' ? `<p class="badline">${ic('info', 14)} Non retenu par ${esc(pname(p.rej.by))} : ${esc(p.rej.why)}.</p>${p.rej.tx ? `<p class="muted">« ${esc(p.rej.tx)} »</p>` : ''}`
    : `<p class="muted">${ic('info', 14)} Le cabinet l’a bien reçu. ${esc(pname(DOS[p.d].team.col))} le vérifiera et le comptabilisera.</p>`;
  return `<details class="er dr"><summary><span class="erd">${fds(p.recu)}</span><span class="erl"><b>${esc(p.fn)}</b><small>${ic(s[1], 12)} ${esc(p.four)} · ${eur(pieceAmt(p))}</small></span>${pst(p)}</summary>${body}</details>`;
}
const DOCI = { Déclaration: 'receipt', Paie: 'pay', Juridique: 'gavel', Comptes: 'book', Mission: 'brief', Dépôt: 'upload' };
function mcDocs(d) {
  const mine = S.PC.filter(p => p.d === d && p.src !== 'pa').sort((a, b) => (b.recu || '').localeCompare(a.recu || '') || idn(b) - idn(a));
  const dep = S.docs.filter(x => x.d === d && x.k === 'Dépôt');
  const cab = S.docs.filter(x => x.d === d && x.k !== 'Dépôt').sort((a, b) => b.dt.localeCompare(a.dt));
  const pa = S.E.filter(e => e.d === d && e.src === 'pa' && e.s === 'd').length + S.PC.filter(p => p.d === d && p.src === 'pa').length;
  const docRow = x => `<li>${ic(DOCI[x.k] || 'file', 18)}<span><b>${esc(x.ti)}</b><small>${x.k === 'Dépôt' ? 'Déposé par vous · ' : esc(x.k) + ' · '}${fd(x.dt)}</small></span>${btn('Ouvrir', 'docview', { id: x.id }, 'q s')}</li>`;
  let h = mcHead('Documents', 'Ce que vous envoyez au cabinet, et ce qu’il vous renvoie : déclarations, bulletins, procès-verbaux, comptes annuels.');
  /* une facture ou un ticket de dépense se dépose dans « Charges », avec sa pièce : pas de second dépôt ici */
  const depot = DOS[d].kind === 'is' ? card('Une facture, un ticket de dépense ?', `<p>Ils se déposent dans « Charges », avec leur pièce : le cabinet les reçoit aussitôt et les valide. Une seule entrée pour toutes vos dépenses.</p><div class="acts">${btn(ic('plus', 16) + 'Ajouter une charge', 'mcch', {}, 'p')}${goBtn('Ouvrir les charges', { v: 'fin', t: 'charges' }, 'q')}</div>`) : uploadCard(d);
  h += grid('g2', col(depot, card('Vos dépôts', (mine.length ? `<div class="erl-list">${mine.map(pieceSoc).join('')}</div>` : '') + (dep.length ? `<ul class="docl">${dep.map(docRow).join('')}</ul>` : '') + (mine.length || dep.length ? '' : empty('Aucun document déposé pour le moment', 'upload')) +
      (pa ? `<p class="muted small">${ic('bolt', 14)} ${plural(pa, 'facture')} fournisseur reçue${pa > 1 ? 's' : ''} directement par la plateforme agréée en 2027 : rien à déposer pour celles-là.</p>` : ''))),
    card('Documents du cabinet', cab.length ? `<ul class="docl">${cab.map(docRow).join('')}</ul>` : empty('Le cabinet n’a pas encore déposé de document', 'file')));
  return h;
}
A.docview = affichage(ds => {
  const x = S.docs.find(z => z.id === ds.id); if (!x) return;
  const D = DOS[x.d];
  const tx = { Déclaration: 'Dépôt accepté par l’administration. Accusé de réception conservé par le cabinet.', Paie: 'Bulletins de paie du mois, mis à disposition des salariés dans leur coffre-fort numérique.', Juridique: 'Document juridique établi par le cabinet.', Comptes: 'Bilan, compte de résultat et annexe, avec l’attestation de présentation de l’expert-comptable.', Mission: 'Lettre de mission signée électroniquement.', Dépôt: 'Document déposé dans Piliqi et transmis au cabinet.' }[x.k] || '';
  openModal(esc(x.ti), `<div class="paper"><div class="pp-h"><b>${esc(x.ti)}</b><span>${fd(x.dt)}</span></div><p>${esc(D.nom)} · SIREN ${D.siren}</p><p>${esc(tx)}</p>${x.cmt ? `<p class="muted">« ${esc(x.cmt)} »</p>` : ''}</div><p class="muted small">${ic('info', 14)} Aperçu de démonstration : dans Piliqi, le document s’ouvre ici en PDF.</p>`, btn('Fermer', 'mclose', {}, 'q'));
});

/* ------------------------------------------------------------------ comptabilité */
function resTable(d) {
  const b = balances(d, '2027-11-30'), K = kpis(d, '2027-11-30');
  const R = [['Chiffre d’affaires', -sumPre(b, '70'), 'Vos ventes hors taxes de janvier à novembre.'], ['Autres produits', -(sumPre(b, '7') - sumPre(b, '70')), ''],
    ['− Achats consommés', sumPre(b, '60'), d === '0512' ? 'Denrées, boissons, produits d’accueil.' : 'Bois, panneaux, quincaillerie, petit matériel.'], ['− Services extérieurs', sumPre(b, '61') + sumPre(b, '62'), 'Loyers, crédit-bail, honoraires, assurances, télécoms.'],
    ['− Impôts et taxes', sumPre(b, '63'), 'CFE, taxe foncière.'], ['− Salaires et charges sociales', sumPre(b, '64'), ''], ['− Charges financières', sumPre(b, '66'), 'Intérêts des emprunts.']].filter(r => r[1]);
  return `<div class="tw"><table class="t"><tbody>${R.map(r => `<tr><td><b>${r[0]}</b>${r[2] ? `<small class="blk ex">${r[2]}</small>` : ''}</td><td class="num">${eur(r[1])}</td></tr>`).join('')}<tr class="tot"><td><b>Résultat provisoire</b><small class="blk ex">Avant amortissements, écritures d’inventaire et impôt sur les sociétés.</small></td><td class="num">${eur(K.res)}</td></tr></tbody></table></div>`;
}
function lateClients(d) {
  const L = openItems(d, '411000').filter(o => o.amt > 0 && o.ech < TODAY);
  return table([{ h: 'Client', k: o => `<b>${esc(tiLab(d, o.t))}</b>` }, { h: 'Facture', k: o => `<span class="mono">${esc(o.e.p)}</span>` }, { h: 'Montant', c: 'num', k: o => eur(o.amt) }, { h: 'Retard', k: o => chip(plural(days(o.ech, TODAY), 'jour'), days(o.ech, TODAY) > 30 ? 'warn s' : 's') },
    { h: '', k: o => { const q = S.req.find(z => z.d === d && z.ty === 'relance' && z.inv === o.e.p); return q ? (q.st === 'open' ? goBtn('Relance proposée', { v: 'mc', t: 'todo' }, 'q s') : chip('Relancé', 'ok s')) : ''; } }], L, { empty: 'Aucun client en retard de paiement' });
}
function mcCompta(d) {
  const D = DOS[d];
  if (D.kind === 'bnc') {
    const B = bnc(d, false), todo = S.B.filter(b => b.d === d && b.st !== 'ok');
    return mcHead('Recettes et dépenses', 'Votre compte professionnel, catégorisé par le cabinet pour la déclaration 2035.') +
      `<div class="tiles">${tile('Recettes', eur0(B.rec), 'Janvier à novembre')}${tile('Dépenses professionnelles', eur0(B.dep))}${tile('Bénéfice estimé', eur0(B.res))}${tile('Prélèvements personnels', eur0(B.perso), 'Hors déclaration')}</div>` +
      grid('g2w', card('Votre déclaration 2035, en continu', r2035Table(d, false)), col(card('Opérations à expliquer', todo.length ? `<ul class="bk">${todo.map(b => `<li class="todo"><span class="bkd">${fds(b.dt)}</span><span class="bkl"><b>${esc(b.lib)}</b><small>${S.req.some(q => q.bk === b.id && q.st === 'open') ? 'Le cabinet vous a posé la question' : 'En cours d’analyse au cabinet'}</small></span><span class="bkm amt">${eur(b.m)}</span></li>`).join('')}</ul>` : empty('Tout est catégorisé')),
        card('En clair', clair('Chaque opération de votre compte est rangée dans une rubrique de la 2035. Le bénéfice estimé se met à jour à chaque nouvelle opération : vous savez où vous en êtes toute l’année.')))) ;
  }
  const K = kpis(d, '2027-11-30'), ca = monthly(d, '70', -1), prev = d === '0427' ? SEED.S2026.map(v => v * 100) : null;
  const recent = S.E.filter(e => e.d === d && e.s === 'd' && e.dt >= '2027-11-01').sort((a, b) => (b.at || b.dt).localeCompare(a.at || a.dt) || idn(b) - idn(a)).slice(0, 10);
  return mcHead('Comptabilité', 'Tenue par le cabinet, consultable par vous à tout moment. Les chiffres se mettent à jour à chaque écriture.') +
    `<div class="tiles">${tile('Chiffre d’affaires 2027', eur0(K.ca), 'De janvier à novembre')}${tile('Résultat provisoire', eur0(K.res))}${tile('Trésorerie', eur0(K.treso), 'Banque et caisse')}${tile('Clients à encaisser', eur0(K.cli))}${tile('Fournisseurs à payer', eur0(K.fou))}</div>` +
    grid('g2w', card('Chiffre d’affaires par mois', barChart('mc-ca-' + d, ca, prev), prev ? '<span class="muted small">2026 dans l’info-bulle et le tableau</span>' : ''), card('Compte de résultat simplifié au 30/11', resTable(d))) +
    grid('g2', card('Clients en retard de paiement', lateClients(d)), card('Dernières écritures du cabinet', `<div class="erl-list">${recent.map(e => `<details class="er"><summary><span class="erd">${fds(e.dt)}</span><span class="erj">${e.j}</span><span class="erl"><b>${esc(e.lib)}</b><small>${esc(srcLab(e))}</small></span><span class="amt">${eur(entryTotal(e))}</span></summary>${entryLines(e)}</details>`).join('')}</div>`));
}

/* ------------------------------------------------------------------ déclarations */
const TVA_CLI = {
  todo: 'Le cabinet prépare votre déclaration à partir de la comptabilité de novembre. Vous la recevrez pour accord.',
  prep: 'Préparée par le cabinet : elle vous sera envoyée pour accord.',
  sent: 'Le cabinet attend votre accord pour la télétransmettre.',
  okc: 'Vous avez donné votre accord : le cabinet la télétransmet.',
  edi: 'Transmission à la DGFiP en cours.',
};
function isClient(d) {
  const adv = S.adv[d], a = ACPT[d];
  const rows = [['15/03/2027', '1er acompte', a, chip('Payé', 'ok s')], ['15/06/2027', '2e acompte', a, chip('Payé', 'ok s')], ['15/09/2027', '3e acompte', a, chip('Payé', 'ok s')],
    ['15/12/2027', '4e acompte', adv ? adv.a4 : a, adv ? (adv.dispense ? chip('Dispense possible', 'info s') : adv.mod ? chip('Limité sur conseil du cabinet', 'info s') : chip('À payer', 'warn s')) : chip('À payer', 'warn s')],
    ['15/05/2028', 'Solde de l’impôt 2027', adv ? Math.max(0, adv.solde) : null, adv ? chip('Estimé', 'info s') : chip('Calculé à la clôture', 's')]];
  return table([{ h: 'Date', k: r => r[0] }, { h: 'Paiement', k: r => `<b>${r[1]}</b>` }, { h: 'Montant', c: 'num', k: r => r[2] != null ? eur(r[2]) : '—' }, { h: '', k: r => r[3] }], rows, { cls: 'compact' }) +
    (adv ? callout('ok', 'Estimation de ' + esc(pname(adv.by)) + ' · ' + ftime(adv.pub), esc(adv.tx)) : clair('Avant le 15 décembre, le cabinet estime votre impôt 2027 pour vous dire si le 4e acompte est nécessaire. Taux : 15 % jusqu’à 42 500 € de bénéfice, 25 % au-delà.'));
}
function mcDecl(d) {
  const D = DOS[d];
  if (D.kind === 'bnc') {
    const B = bnc(d, false);
    return mcHead('Déclarations', 'Ce que le cabinet déclare pour vous, et quand.') + grid('g2', card('Déclaration 2035 des revenus 2027', `<div class="big-amt"><small>Bénéfice estimé au 30/11</small><b>${eur0(B.res)}</b></div><ul class="kv"><li><span>Préparation</span><span>Au fil de l’eau, à partir de votre compte partagé</span></li><li><span>Dépôt par le cabinet</span><span>Au plus tard le 18/05/2028 (télétransmission)</span></li><li><span>Votre déclaration de revenus</span><span>Le bénéfice est reporté sur la 2042 C PRO</span></li></ul>`),
      card('Échéances', echList(echeances(d), false))) + clair('Vous êtes exonéré de TVA pour vos actes de soins : vous n’avez aucune déclaration de TVA à déposer.');
  }
  const T = S.tva[d]['2027-11'] || { st: 'todo' }, st = T.st, due = '2027-12-' + D.tvaDay;
  const c = T.snap || ca3(d, '2027-11');
  const tv = card('TVA de novembre 2027 · CA3', steps(st === 'acc' ? '*' : st, TSTEPS) + (st === 'acc' ? callout('ok', 'Déposée et acceptée par la DGFiP', 'Accusé de réception n° ' + esc(T.acc) + ' · ' + eur(c.L32) + ' prélevés le ' + fd(due) + '.') : `<p>${TVA_CLI[st]}</p>`) +
    (st === 'sent' ? `<div class="acts">${goBtn(ic('check', 16) + 'Donner mon accord', { v: 'mc', t: 'todo' }, 'p')}</div>` : '') + (T.snap ? tvaClient(d, c, due) : `<p class="muted small">${ic('info', 14)} Estimation provisoire : ${eur(c.L32)} (le montant définitif vous sera soumis).</p>`));
  return mcHead('Déclarations', 'Ce que le cabinet déclare pour vous, et quand. Rien ne part sans votre accord pour la TVA.') +
    grid('g2', tv, card('Impôt sur les sociétés 2027', isClient(d))) +
    grid('g2', card('Vos déclarations de TVA 2027', tvaHist(d)), card('Autres échéances', echList(echeances(d).filter(e => !/TVA de novembre/.test(e.ti)), false))) +
    clair(d === '0427' ? 'Depuis le 1er janvier 2027, le régime simplifié de TVA (CA12 annuelle et acomptes) n’existe plus. Jusqu’à 1 M€ de chiffre d’affaires, la CA3 est trimestrielle par défaut : vous avez choisi de déclarer chaque mois, ce qui lisse vos paiements.' : 'Depuis le 1er janvier 2027, le régime simplifié de TVA (CA12) n’existe plus. Avec plus de 1 M€ de chiffre d’affaires, votre TVA est déclarée chaque mois (CA3).');
}

/* ------------------------------------------------------------------ paie */
const DEFV = { lg: { prime: 50000 }, tb: { prime: 30000, hs: 6 }, kd: { prime: 30000, abs: 1 }, mp: { prime: 30000 }, nf: { prime: 30000, hs: 4 }, cr: { prime: 30000 } };
function varsForm(d) {
  return `<form class="stack" data-f="vars"><input type="hidden" name="d" value="${d}"><div class="tw"><table class="t vars"><thead><tr><th>Salarié</th><th class="num">Prime (€)</th><th class="num">Heures sup.</th><th class="num">Absences (jours)</th></tr></thead><tbody>${SEED.EMP.map(e => { const v = DEFV[e.id] || {}; return `<tr><td><b>${esc(e.n)}</b><small class="blk muted">${esc(e.poste)}</small></td><td class="num"><input name="p_${e.id}" inputmode="decimal" value="${v.prime ? inEur(v.prime) : ''}" aria-label="Prime de ${esc(e.n)}" autocomplete="off"></td><td class="num"><input name="h_${e.id}" inputmode="decimal" value="${v.hs || ''}" aria-label="Heures supplémentaires de ${esc(e.n)}" autocomplete="off"></td><td class="num"><input name="a_${e.id}" inputmode="decimal" value="${v.abs || ''}" aria-label="Jours d’absence de ${esc(e.n)}" autocomplete="off"></td></tr>`; }).join('')}</tbody></table></div>
    <label class="fl"><span>Message pour Sarah V.</span><textarea name="note" rows="2">Prime de fin d’année pour l’équipe. Atelier fermé du 24 au 31 décembre (congés payés).</textarea></label>
    <div class="acts"><button class="b p" type="submit">${ic('send', 16)}Envoyer les variables de décembre</button><span class="muted small">Avant le 20/12 · bulletins le 23/12 · virements le 29/12</span></div></form>`;
}
function mcPaie(d) {
  const P = S.paie[d], NB = SEED.NOVB, T = paieTot(NB), dec = P.dec, dsn = P.nov.dsn;
  let decB;
  if (dec.st === 'pub') decB = callout('ok', 'Bulletins de décembre disponibles', 'Publiés ' + ftime(dec.pubAt) + ' par Sarah V. Vos salariés les reçoivent dans leur coffre-fort numérique. Net à virer le 29/12 : ' + eur(paieTot(dec.buls).net) + '.') + bulTable(dec.buls, true);
  else if (dec.vars) decB = callout('ok', 'Variables envoyées ' + ftime(dec.vars.at), dec.st === 'calc' ? 'Sarah V. a calculé les bulletins : elle les contrôle avant de les publier.' : 'Sarah V. prépare les bulletins de décembre.') + varsTable(dec.vars);
  else decB = varsForm(d);
  return mcHead('Paie', '7 salariés · bulletins, DSN et charges sociales gérés par Sarah V.') +
    grid('g2', card('Décembre 2027 : vos variables', decB), card('Novembre 2027', `<ul class="kv"><li><span>Bulletins</span><span>7 bulletins publiés le 26/11</span></li><li><span>Net versé le 29/11</span><b>${eur(T.net)}</b></li><li><span>DSN de novembre</span><span>${dsn === 'dep' ? chip('Déposée ' + ftime(P.nov.at), 'ok s') : chip('Prête · dépôt avant le 15/12', 'info s')}</span></li><li class="tot"><span>Charges sociales prélevées le 15/12</span><b>${eur(T.urssaf + T.retraite + T.pas)}</b></li></ul>` + clair('Le 15 décembre, l’Urssaf, la caisse de retraite et la DGFiP (prélèvement à la source) prélèvent les montants déclarés dans la DSN de novembre.'))) +
    card('Bulletins de novembre 2027', bulTable(NB));
}
F.vars = ecrit('transition.paie', fd => {
  const d = fd.get('d'), e = {};
  SEED.EMP.forEach(x => { e[x.id] = { prime: pc2(fd.get('p_' + x.id)), hs: parseFloat(String(fd.get('h_' + x.id) || '0').replace(',', '.')) || 0, abs: parseFloat(String(fd.get('a_' + x.id) || '0').replace(',', '.')) || 0 }; });
  S.paie[d].dec.vars = { e, note: (fd.get('note') || '').trim(), at: stamp(), by: S.per };
  notify('cab:' + d, PER[S.per].n + ' a envoyé les variables de paie de décembre', { v: 'dos', d, t: 'paie' }, 'paie');
  logA(d, 'a envoyé les variables de paie de décembre'); tick(2); toast('Variables envoyées à Sarah V.', 'ok'); render();
});

/* ------------------------------------------------------------------ juridique */
function mcJur(d) {
  const J = JUR[d], ag = S.jur[d].ag, D = DOS[d];
  const docs = S.docs.filter(x => x.d === d && x.k === 'Juridique');
  return mcHead('Juridique', 'La vie de votre société : approbation des comptes, dépôt au greffe, registres.') +
    grid('g2', card('Votre société', `<ul class="kv"><li><span>Forme</span><span>${J.forme} au capital de ${J.cap}</span></li><li><span>Dirigeant</span><span>${esc(J.dir)}</span></li><li><span>Associés</span><span>${esc(J.ass)}</span></li><li><span>SIREN</span><span>${D.siren}</span></li><li><span>Siège</span><span>${esc(D.adr)}</span></li></ul>`),
      card('Approbation des comptes', table([{ h: 'Étape', k: r => `<b>${r[0]}</b>` }, { h: 'Date', k: r => r[1] }, { h: '', k: r => r[2] }], [
        ['Comptes 2026 approuvés', fd(J.ag), chip('Fait', 'ok s')], ['Affectation du résultat 2026', esc(J.aff), ''], ['Dépôt au greffe', fd(J.dep), chip('Fait', 'ok s')],
        ['Approbation des comptes 2027', ag ? fd(ag) : 'Avant le 30/06/2028', ag ? chip('Programmée par Marc L.', 'ok s') : chip('À programmer par le cabinet', 's')]]) + clair('Le cabinet prépare les documents (rapport, procès-verbal, texte des décisions) et dépose les comptes au greffe : vous signez en ligne.'))) +
    card('Documents juridiques', docs.length ? `<ul class="docl">${docs.map(x => `<li>${ic('gavel', 18)}<span><b>${esc(x.ti)}</b><small>${fd(x.dt)}</small></span>${btn('Ouvrir', 'docview', { id: x.id }, 'q s')}</li>`).join('')}</ul>` : empty('Aucun document', 'file'));
}

/* ------------------------------------------------------------------ mission */
const WHO = {
  '0427': [['Comptabilité et rapprochement bancaire', 'TVA mensuelle (CA3), déposée après votre accord', 'Bulletins de paie et DSN', 'Comptes annuels, liasse fiscale, impôt sur les sociétés', 'Approbation des comptes et dépôt au greffe'],
    ['Émettre vos factures dans Piliqi (envoyées par la plateforme agréée)', 'Déposer ou photographier les justificatifs papier', 'Envoyer les variables de paie avant le 20 du mois', 'Répondre aux demandes du cabinet dans « À faire »', 'Donner votre accord sur chaque déclaration de TVA']],
  '0512': [['Tenue complète : Z de caisse, factures, banque', 'TVA mensuelle (CA3), déposée après votre accord', 'Comptabilisation du journal de paie de votre prestataire', 'Comptes annuels, liasse fiscale, impôt sur les sociétés', 'Assemblée générale et dépôt au greffe'],
    ['Photographier les Z de caisse chaque semaine', 'Déposer les factures papier des fournisseurs', 'Envoyer le relevé bancaire, ou partager votre compte', 'Transmettre le journal de paie de votre prestataire', 'Répondre aux demandes du cabinet']],
  '0388': [['Catégorisation de vos recettes et dépenses', 'Déclaration 2035 et ses annexes', 'Aide à votre déclaration de revenus (2042 C PRO)', 'Suivi de vos cotisations Urssaf et CARMF'],
    ['Partager votre compte professionnel', 'Dire si une dépense est personnelle ou professionnelle', 'Déposer les factures de vos achats importants', 'Indiquer vos kilomètres professionnels en fin d’année']],
};
function mcMission(d) {
  const D = DOS[d], M = LMD[d], W = WHO[d];
  const months = d === '0388' ? [] : Array.from({ length: 11 }, (_, i) => i + 1).filter(m => d === '0427' || m >= 3);
  let sign = '';
  if (M.next) {
    const s = S.sign[M.next], q = S.req.find(x => x.d === d && x.ty === 'sign' && x.k === M.next && x.st === 'open');
    sign = card(M.nl, signState(M.next) + (q ? `<div class="acts">${goBtn(ic('pen', 16) + 'Lire et signer', { v: 'mc', t: 'todo' }, 'p s')}</div>` : !s.cab ? `<p class="muted small">${ic('info', 14)} Le cabinet vous l’enverra pour signature électronique.</p>` : ''));
  }
  return mcHead('Mission et honoraires', 'Ce que le cabinet fait pour vous, ce qu’il attend de vous, et ce que cela coûte.') +
    grid('g2', col(card('Votre lettre de mission', `<ul class="ticks">${D.mission.map(m => `<li>${esc(m)}</li>`).join('')}</ul><ul class="kv"><li><span>Honoraires</span><span>${esc(D.honTxt)}</span></li><li><span>Lettre 2027</span><span>${M.s27 ? 'Signée le ' + fd(M.s27) : 'À signer'}</span></li></ul>`), sign),
      card('Qui fait quoi', `<div class="who-g"><div><h4>${ic('brief', 16)} Le cabinet</h4><ul class="ticks">${W[0].map(x => `<li>${esc(x)}</li>`).join('')}</ul></div><div><h4>${ic('users', 16)} Vous</h4><ul class="ticks">${W[1].map(x => `<li>${esc(x)}</li>`).join('')}</ul></div></div>`)) +
    grid('g2', card('Votre équipe', teamHtml(d)), card('Vos factures d’honoraires', months.length ? table([{ h: 'Facture', k: m => `<span class="mono">CE-2027-${String(m).padStart(2, '0')}-${d}</span>` }, { h: 'Mois', k: m => MOIS[m - 1] }, { h: 'Montant TTC', c: 'num', k: () => eur(D.hon * 1.2) }, { h: '', k: () => chip('Prélevée le 25', 'ok s') }], months.slice(-5).reverse(), { cls: 'compact' }) : empty('Première facture après la signature de la lettre de mission', 'file')));
}

/* ------------------------------------------------------------------ liaison et partage */
const SHK = [['banque', 'Compte bancaire, en lecture seule', 'Les opérations de votre compte professionnel, chaque jour. Aucun paiement possible.'], ['pieces', 'Justificatifs déposés', 'Les photos et PDF que vous déposez : tickets, factures papier, notes de frais.'],
  ['fact', 'Factures électroniques', 'Vos factures reçues et émises par la plateforme agréée.'], ['paie', 'Paie', 'Les variables du mois et les documents du personnel.'], ['jur', 'Juridique', 'Registres, procès-verbaux et statuts.']];
function mcLiaison(d) {
  const L = S.L[d], D = DOS[d];
  if (L.st !== 'liee') return mcHead('Liaison et partage', 'Reliez votre espace Piliqi à votre expert-comptable.') + mcNotLinked(d);
  const keys = SHK.filter(([k]) => k !== 'paie' || d === '0427').filter(([k]) => k !== 'jur' || D.kind === 'is');
  const hist = S.lh.filter(x => x.d === d);
  return mcHead('Liaison et partage', 'Vous décidez de ce que le cabinet voit. Chaque changement s’applique immédiatement.') +
    callout('ok', 'Espace relié au Cabinet Exemple depuis le ' + fd(L.since), 'Dossier n° ' + d + ' · expert-comptable : Claire D. · chef de mission : Paul R.') +
    grid('g2w', card('Ce que vous partagez', `<ul class="shl">${keys.map(([k, l, tx]) => `<li><label class="tog"><input type="checkbox" data-c="shtog" data-k="${k}"${L.sh[k] ? ' checked' : ''}><span class="sw" aria-hidden="true"></span><span class="sr">${l}</span></label><div><b>${l}</b><p>${tx}</p></div>${chip(L.sh[k] ? 'Partagé' : 'Non partagé', L.sh[k] ? 'ok s' : 's')}</li>`).join('')}</ul>`),
      col(card('Ce que le cabinet peut faire', `<ul class="ticks"><li>Voir ce que vous partagez, et rien d’autre.</li><li>Vous envoyer des demandes, des messages et des documents.</li><li>Préparer vos déclarations${D.kind === 'is' ? ' : la TVA n’est déposée qu’après votre accord' : ''}.</li></ul><ul class="ticks no"><li>Faire un paiement ou un virement.</li><li>Modifier vos factures émises.</li></ul>`),
        card('Historique', hist.length ? logList(hist) : `<p class="muted small">Espace relié le ${fd(L.since)}. Aucun changement depuis.</p>`)));
}
CH.shtog = ecrit('transition.req', el => {
  const d = PER[S.per].d, k = el.dataset.k, on = el.checked, lab = SHK.find(x => x[0] === k)[1];
  if (k === 'banque') { shareBank(d, on); toast(on ? 'Compte partagé en lecture seule' : 'Partage du compte arrêté', 'ok'); return render(); }
  S.L[d].sh[k] = on ? 1 : 0;
  S.lh.unshift({ d, by: S.per, at: stamp(), tx: (on ? 'Partage activé : ' : 'Partage arrêté : ') + lab.toLowerCase() });
  notify('cab:' + d, PER[S.per].n + (on ? ' partage désormais : ' : ' a arrêté le partage : ') + lab.toLowerCase(), { v: 'dos', d, t: 'syn' });
  logA(d, (on ? 'a activé le partage : ' : 'a arrêté le partage : ') + lab.toLowerCase()); tick(1); toast(on ? 'Partage activé' : 'Partage arrêté', 'ok'); render();
});

/* ------------------------------------------------------------------ Piliqi de la société : accueil */
function bncRecAll(d) { const r = Array(12).fill(0); S.B.filter(b => b.d === d && b.st === 'ok' && b.cat && CATS[b.cat][1] === 'rec').forEach(b => { r[+b.dt.slice(5, 7) - 1] += b.m; }); return r; }
function socAcc(d) {
  const p = PER[S.per], D = DOS[d], L = S.L[d], bal = bankBal(d);
  let h = pageHead('Bonjour ' + p.fn, fdl(TODAY) + ' · ' + esc(D.nom));
  if (D.kind === 'bnc') { const B = bnc(d, false); h += `<div class="tiles">${tile('Solde du compte professionnel', eur0(bal), 'Au ' + fd(TODAY))}${tile('Recettes 2027', eur0(B.rec), 'Janvier à novembre')}${tile('Dépenses professionnelles', eur0(B.dep))}${tile('Bénéfice estimé', eur0(B.res))}</div>`; }
  else { const K = kpis(d), ca = monthly(d, '70', -1); h += `<div class="tiles">${tile('Solde bancaire', eur0(bal), 'Au ' + fd(TODAY))}${tile('Ventes de novembre', eur0(ca[10]), 'Hors taxes')}${tile('Clients à encaisser', eur0(K.cli))}${tile('Fournisseurs à payer', eur0(K.fou))}</div>`; }
  const open = openReqs(d);
  const mc = L.st === 'liee' ? (open.length ? `<p>${plural(open.length, 'demande')} du cabinet vous attend${open.length > 1 ? 'ent' : ''} :</p>` + reqMini(open.slice(0, 3)) : empty('Rien à faire pour le cabinet.')) + (S.adv[d] ? callout('ok', 'Conseil de ' + esc(pname(S.adv[d].by)), esc(S.adv[d].tx)) : '') + `<div class="acts">${goBtn('Ouvrir « Mon cabinet »', { v: 'mc', t: 'over' }, 'q s')}</div>` : mcNotLinked(d, true);
  const series = D.kind === 'bnc' ? bncRecAll(d) : monthly(d, '70', -1);
  h += grid('g2', card('Mon cabinet', mc), card(D.kind === 'bnc' ? 'Recettes par mois' : 'Chiffre d’affaires par mois', barChart('acc-' + d, series, d === '0427' ? SEED.S2026.map(v => v * 100) : null)));
  if (L.st === 'liee') h += card('Prochaines échéances', echList(echeances(d).filter(e => e.st !== 'done').slice(0, 4), false));
  return h;
}

/* ------------------------------------------------------------------ ventes */
const INV_NAT = { '0427': [['704000', 'Travaux d’agencement et de pose', 20], ['701000', 'Mobilier sur mesure', 20], ['706000', 'Études et plans', 20]], '0512': [['706300', 'Location de salle', 20], ['706100', 'Hébergement', 10], ['706200', 'Restauration', 10]] };
function nextInv(d) { const pre = ({ '0427': 'F2027-', '0512': 'H2027-' })[d] || ('V' + d + '-2027-'); let m = 0; S.E.forEach(e => { if (e.d === d && e.p.startsWith(pre)) m = Math.max(m, +e.p.slice(pre.length) || 0); }); return pre + String(m + 1).padStart(4, '0'); }
function invState(d, e) {
  const l = e.l.find(x => x.a === '411000'); if (!l) return chip('Encaissé', 'ok s');
  if (l.x) return chip('Payée', 'ok s');
  const n = days(l.ech || e.dt, TODAY);
  return n > 0 ? chip('En retard de ' + plural(n, 'jour'), n > 30 ? 'warn s' : 's') : chip('À échoir le ' + fds(l.ech || e.dt), 's');
}
function socVentes(d, r) {
  const D = DOS[d];
  if (D.kind === 'bnc') {
    const rows = MOIS.slice(0, 11).map((m, i) => { const mm = String(i + 1).padStart(2, '0'); const s = c => S.B.filter(b => b.d === d && b.cat === c && b.dt.slice(5, 7) === mm).reduce((t, b) => t + b.m, 0); return { m, am: s('REC_AM'), amc: s('REC_AMC'), pat: s('REC_PAT') }; });
    return pageHead('Recettes', 'Vos honoraires encaissés sur le compte professionnel, classés automatiquement par origine.') +
      card('Recettes 2027 par mois', table([{ h: 'Mois', k: x => x.m.replace(/^./, c => c.toUpperCase()) }, { h: 'Assurance maladie', c: 'num', k: x => eur(x.am) }, { h: 'Complémentaires', c: 'num', k: x => eur(x.amc) }, { h: 'Patients', c: 'num', k: x => eur(x.pat) }, { h: 'Total', c: 'num', k: x => `<b>${eur(x.am + x.amc + x.pat)}</b>` }], rows)) +
      clair('Les remboursements de l’Assurance maladie et des complémentaires arrivent par virement (tiers payant), les paiements des patients par carte ou chèque. Piliqi les reconnaît tout seul.');
  }
  const det = S.E.filter(e => e.d === d && e.j === 'VT' && e.s === 'd').sort((a, b) => b.dt.localeCompare(a.dt) || idn(b) - idn(a));
  const inv = det.filter(e => e.src !== 'z'), zs = det.filter(e => e.src === 'z');
  const nov = det.filter(e => e.dt.startsWith('2027-11')).reduce((s, e) => s + e.l.filter(l => l.a.startsWith('70')).reduce((t, l) => t + (l.c || 0) - (l.d || 0), 0), 0);
  const open = openItems(d, '411000').filter(o => o.amt > 0), late = open.filter(o => o.ech < TODAY);
  let h = pageHead('Ventes', d === '0512' ? 'Factures aux entreprises et Z de caisse de l’hôtel et du restaurant.' : 'Vos factures, émises par la plateforme agréée et comptabilisées automatiquement.', btn(ic('plus', 16) + 'Nouvelle facture', 'newinv', {}, 'p'));
  h += `<div class="tiles s3">${tile('Ventes de novembre', eur0(nov), 'Hors taxes')}${tile('À encaisser', eur0(open.reduce((s, o) => s + o.amt, 0)), plural(open.length, 'facture'))}${tile('En retard', eur0(late.reduce((s, o) => s + o.amt, 0)), plural(late.length, 'facture'), late.length ? 'warn' : '')}</div>`;
  h += card('Factures émises', table([{ h: 'N°', k: e => `<span class="mono">${esc(e.p)}</span>` }, { h: 'Date', k: e => fd(e.dt) }, { h: 'Client et objet', k: e => `<b>${esc(e.lib.split(' · ')[0])}</b><small class="blk muted">${esc(e.lib.split(' · ').slice(1).join(' · '))}</small>` }, { h: 'Montant TTC', c: 'num', k: e => eur((e.l.find(l => l.a === '411000') || {}).d || entryTotal(e)) }, { h: 'Paiement', k: e => invState(d, e) }, { h: 'Facture électronique', k: () => chip(ic('bolt', 12) + 'Transmise', 'ok s') }], inv.slice(0, 30), { empty: 'Aucune facture' }) +
    `<p class="muted small">${ic('info', 14)} Janvier à ${d === '0427' ? 'septembre' : 'octobre'} : ventes regroupées par mois dans cette démonstration.</p>`);
  if (zs.length) h += card('Z de caisse de novembre (ventes aux particuliers)', table([{ h: 'Z', k: e => `<span class="mono">${esc(e.p)}</span>` }, { h: 'Période', k: e => esc(e.lib.replace('Z de caisse du ', '').replace(/ \(.*\)$/, '')) }, { h: 'Total TTC', c: 'num', k: e => eur(entryTotal(e)) }, { h: 'E-reporting', k: () => chip('Transmis', 'ok s') }], zs) + clair('Vos ventes aux particuliers ne donnent pas lieu à une facture électronique : Piliqi transmet leur total à l’administration (e-reporting), obligatoire depuis le 1er septembre 2027.'));
  return h;
}
A.newinv = affichage(() => {
  const d = PER[S.per].d, cl = Object.entries(Object.assign({}, TI[d], S.ti[d] || {})).filter(([k]) => k[0] === 'C');
  openModal('Nouvelle facture', `<form data-f="newinv" id="f-inv"><div class="fgrid"><label class="fl wide"><span>Client</span><select name="t">${cl.map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join('')}</select></label>
    <label class="fl wide"><span>Désignation</span><input name="lib" required value="${d === '0427' ? 'Étagères murales sur mesure' : d === '0512' ? 'Séminaire de décembre : salle de réunion' : ''}"></label>
    <label class="fl"><span>Nature</span><select name="a">${INV_NAT[d].map((n, i) => `<option value="${i}">${n[1]} (${n[2] ? 'TVA ' + String(n[2]).replace('.', ',') + ' %' : 'sans TVA'})</option>`).join('')}</select></label>
    <label class="fl"><span>Montant HT (€)</span><input name="ht" inputmode="decimal" required value="${d === '0427' ? '2 450,00' : '1 280,00'}" autocomplete="off"></label></div>
    <p class="muted small">${ic('bolt', 14)} Numéro ${nextInv(d)} attribué automatiquement · échéance à 30 jours · envoyée par la plateforme agréée (facture électronique obligatoire pour les PME depuis le 1er septembre 2027) · comptabilisée aussitôt chez votre cabinet.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-inv">${ic('send', 16)}Émettre la facture</button>`);
});
F.newinv = ecrit('transition.e', fd => {
  const d = PER[S.per].d, t = fd.get('t'), N = INV_NAT[d][+fd.get('a')] || INV_NAT[d][0], a = N[0], r = N[2], ht = pc2(fd.get('ht'));
  if (ht <= 0) return toast('Indiquez le montant hors taxes.', 'warn');
  const tv = tvr(ht, r), num = nextInv(d), tacc = d === '0512' ? (r === 10 ? '445711' : '445712') : d === '0427' ? '445710' : (COLLA[r] || '445712');
  addEntry(d, 'VT', TODAY, num, tiLab(d, t) + ' · ' + (fd.get('lib') || '').trim(), [{ a: '411000', d: ht + tv, t, ech: addDays(TODAY, 30) }, { a, c: ht, r }].concat(tv ? [{ a: tacc, c: tv, r }] : []), Object.assign({ src: 'piliqi' }, N[3] ? { mg: N[3] } : {}));
  logA(d, 'a émis la facture ' + num + ' (' + tiLab(d, t) + ', ' + eur(ht + tv) + ') : envoyée par la plateforme agréée et comptabilisée automatiquement');
  tick(2); closeModal(); toast('Facture ' + num + ' émise : votre client la reçoit, et elle est déjà dans votre comptabilité', 'ok'); go({ v: 'ventes' });
});

/* ------------------------------------------------------------------ achats */
function socAchats(d) {
  const D = DOS[d];
  if (D.kind === 'bnc') {
    const L = S.B.filter(b => b.d === d && !b.s && b.m < 0).sort(byDateDesc);
    return pageHead('Dépenses', 'Les paiements de votre compte professionnel en novembre, classés pour la 2035.', goBtn(ic('upload', 16) + 'Déposer une facture', { v: 'mc', t: 'docs' }, 'q')) +
      card('Dépenses de novembre', `<ul class="bk">${L.map(b => `<li class="${b.st}"><span class="bkd">${fds(b.dt)}</span><span class="bkl"><b>${esc(b.lib)}</b><small>${b.cat ? esc(CATS[b.cat][0]) : 'À classer'}</small></span><span class="bkm amt">−${eur(-b.m)}</span><span class="bka">${b.st === 'ok' ? chip(CATS[b.cat][1] === 'perso' ? 'Personnel' : 'Professionnel', CATS[b.cat][1] === 'perso' ? 's' : 'ok s') : chip('À préciser', 'warn s')}</span></li>`).join('')}</ul>`);
  }
  const ac = S.E.filter(e => e.d === d && e.j === 'AC' && e.s === 'd').sort((a, b) => b.dt.localeCompare(a.dt) || idn(b) - idn(a));
  const todo = S.PC.filter(p => p.d === d && p.st === 'todo' && (p.kind === 'achat' || p.kind === 'avoir'));
  const rows = todo.map(p => ({ p })).concat(ac.map(e => ({ e })));
  const tl = x => x.e.l.find(l => /^40[14]/.test(l.a));
  return pageHead('Achats et dépenses', 'Factures fournisseurs reçues par la plateforme agréée, et justificatifs que vous déposez.', goBtn(ic('upload', 16) + 'Ajouter une charge', { v: 'fin', t: 'charges' }, 'p')) +
    card('Factures et justificatifs', table([
      { h: 'Date', k: x => fd(x.p ? x.p.dt : x.e.dt) },
      { h: 'Fournisseur', k: x => x.p ? `<b>${esc(x.p.four)}</b><small class="blk muted">${esc(x.p.num)}</small>` : `<b>${esc(tl(x) ? tiLab(d, tl(x).t) : x.e.lib)}</b><small class="blk muted">${esc(x.e.p)}</small>` },
      { h: 'Montant TTC', c: 'num', k: x => eur(x.p ? pieceAmt(x.p) : (tl(x) ? (tl(x).c || 0) - (tl(x).d || 0) : entryTotal(x.e))) },
      { h: 'Origine', k: x => { const s = x.p ? (SRCL[x.p.src] || SRCL.client) : (x.e.src === 'pa' ? SRCL.pa : SRCL.client); return `<span class="muted small">${ic(s[1], 12)} ${s[0]}</span>`; } },
      { h: 'Au cabinet', k: x => x.p ? chip('En cours de traitement', 'info s') : chip('Comptabilisée', 'ok s') },
    ], rows.slice(0, 40)) + `<p class="muted small">${ic('info', 14)} Janvier à octobre : achats regroupés par mois dans cette démonstration.</p>`);
}

/* ------------------------------------------------------------------ banque */
function socBkState(b) {
  const L = S.L[b.d], q = S.req.find(x => x.bk === b.id);
  if (q && q.st === 'open') return goBtn('Justificatif demandé · répondre', { v: 'mc', t: 'todo' }, 'p s');
  if (b.st === 'ok') return DOS[b.d].kind === 'bnc' ? chip(esc(CATS[b.cat][0]), 'ok s') : chip('Rapprochée par le cabinet', 'ok s');
  if (b.h && !bankVisible(b, true)) return chip(L.st === 'liee' ? 'Non partagée' : 'Pas de cabinet relié', 's');
  if (q) return chip('Réponse envoyée', 'info s');
  return chip('En cours au cabinet', 'info s');
}
function socBanque(d, r) {
  const D = DOS[d], L = S.L[d], bal = bankBal(d), n = r.n || 30;
  const all = S.B.filter(b => b.d === d && !b.s).sort(byDateDesc);
  const cu = S.B.filter(b => b.d === d && b.s === 'cu').length;
  const shared = L.st === 'liee' && !!L.sh.banque;
  let h = pageHead('Banque', 'Votre compte professionnel, synchronisé chaque jour.');
  h += `<section class="acct"><div><small>Compte courant professionnel · Banque Exemple</small><b class="mono">FR76 •••• •••• •••• ${d}1</b></div><div class="acct-b"><small>Solde au ${fd(TODAY)}</small><b>${eur(bal)}</b></div><div>${shared ? chip(ic('link', 12) + 'Partagé avec le cabinet · lecture seule', 'ok') : L.st === 'liee' ? chip('Non partagé avec le cabinet', 'warn') : chip('Aucun cabinet relié', '')}</div></section>`;
  if (L.st === 'liee' && !shared) h += callout('info', 'Le cabinet ne voit pas votre compte', L.pdf ? 'Il a rapproché novembre à partir du relevé PDF que vous avez envoyé. En partageant votre compte, vous n’aurez plus de relevé à envoyer.' : 'Il attend votre relevé chaque mois. En partageant votre compte en lecture seule, plus rien à envoyer : la banque est rapprochée au fil de l’eau.', btn(ic('link', 16) + 'Partager mon compte', 'shareon', {}, 'p s'));
  h += card('Opérations de novembre et décembre', `<ul class="bk">${all.slice(0, n).map(b => `<li class="${b.st}"><span class="bkd">${fds(b.dt)}</span><span class="bkl"><b>${esc(b.lib)}</b></span><span class="bkm amt ${b.m > 0 ? 'pos' : ''}">${b.m > 0 ? '+' : '−'}${eur(Math.abs(b.m))}</span><span class="bka">${socBkState(b)}</span></li>`).join('')}</ul>` +
    (all.length > n ? `<div class="acts">${goBtn('Afficher plus', { v: 'mc', t: 'banque', n: n + 30 }, 'q s')}</div>` : '') + (cu ? `<p class="muted small">${ic('info', 14)} Janvier à octobre : ${plural(cu, 'ligne')} récapitulatives par catégorie dans cette démonstration.</p>` : ''));
  return h;
}

