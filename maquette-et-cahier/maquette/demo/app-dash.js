'use strict';
/* ==================================================================
   TABLEAU DE BORD DE L’ÉTABLISSEMENT — refonte
   Rien n'est retiré de l'écran d'avant : le bonjour et la déconnexion, « À faire » (mêmes phrases, mêmes liens),
   le chiffre d'affaires ou « Mes ventes » (cette semaine, ce mois-ci, cette année), les factures à encaisser,
   le graphique du chiffre d'affaires HT par mois avec « Voir les chiffres ».
   S'ajoutent : les raccourcis selon les droits, « Aujourd'hui » (ventes, encaissements par mode, panier moyen,
   caisse), l'écart avec la période précédente, les filtres d'« À faire », les dernières ventes, le stock à surveiller,
   le livre de police de l’établissement, et le choix Barres / Lignes du graphique (il était affiché sans effet).
   Le cabinet qui consulte un établissement voit le même écran, sans raccourci ni geste d'écriture, et seulement les liens
   vers ce que le client lui ouvre.
   ================================================================== */

/* ce que la personne peut ouvrir depuis le tableau de bord (le cabinet : selon ce que le client lui ouvre) */
const DB_VOIR = { factures: 'factures', ventes: 'factures', devis: 'devis', avoirs: 'avoirs', paiements: 'paiements', achats: 'achats', produits: 'produits', clients: 'clients', releves: 'clotures', clotures: 'clotures', fournisseurs: 'fournisseurs', avf: 'avf' };
const dbVoit = (D, t) => !D.cab || (!!DB_VOIR[t] && !!(D.voir || {})[DB_VOIR[t]]);
const dbJours = (a, b) => Math.round((new Date(b + 'T12:00:00') - new Date(a + 'T12:00:00')) / 864e5);
const dbLundi = j => { while (new Date(j + 'T12:00:00').getDay() !== 1) j = addDays(j, -1); return j; };
/* le même jour du mois précédent (le 31 devient le dernier jour d'un mois plus court) */
function dbMoisAvant(j) {
  let y = +j.slice(0, 4), m = +j.slice(5, 7) - 1; if (!m) { m = 12; y--; }
  const der = new Date(y, m, 0).getDate(), dd = Math.min(+j.slice(8, 10), der), p = n => String(n).padStart(2, '0');
  return { du: `${y}-${p(m)}-01`, au: `${y}-${p(m)}-${p(dd)}` };
}

/* les ventes nettes d'une période : comme avant (documents émis visibles, moins les avoirs ; avant le détail des ventes, le chiffre déclaré de l’établissement) */
function dbNet(d, g, D, M, du, au) {
  const docs = M.docs.filter(x => x.st !== 'brouillon' && x.at >= du && x.at <= au && voitLeDoc(D, x)), avs = M.avoirs.filter(a => a.at >= du && a.at <= au && (D.toutes || a.par === D.nom));
  const r = { ht: docs.reduce((s, x) => s + x.ht, 0) - avs.reduce((s, a) => s + a.ht, 0), ttc: docs.reduce((s, x) => s + x.ttc, 0) - avs.reduce((s, a) => s + a.ttc, 0), nf: docs.length, na: avs.length, docs };
  if (du < DEBUT_DES_VENTES) {
    const tous = M.docs.filter(x => x.st !== 'brouillon'), htT = tous.reduce((s, x) => s + x.ht, 0) || 1, part = tous.filter(x => voitLeDoc(D, x)).reduce((s, x) => s + x.ht, 0) / htT, kTtc = tous.reduce((s, x) => s + x.ttc, 0) / htT, kN = tous.length / htT;
    for (let ym = du.slice(0, 7); ym < DEBUT_DES_VENTES.slice(0, 7); ym = addDays(ym + '-28', 5).slice(0, 7)) { const v = caDuMoisEtab(d, ym, g) * part; r.ht += Math.round(v); r.ttc += Math.round(v * kTtc); r.nf += Math.round(v * kN); }
  }
  return r;
}
/* l'écart avec la période précédente, en pour cent, signe et mot (jamais la couleur seule) */
function dbEcart(a, b, quoi) {
  if (!(b > 0)) return `<p class="db-ev eq">${esc(quoi)} : pas de chiffre à comparer</p>`;
  const p = Math.round((a - b) * 100 / b), s = p > 0 ? 'up' : p < 0 ? 'down' : 'eq';
  const mot = p > 0 ? 'en hausse de ' + p + ' %' : p < 0 ? 'en baisse de ' + -p + ' %' : 'stable';
  return `<p class="db-ev ${s}"><span class="f" aria-hidden="true">${p > 0 ? '↑' : p < 0 ? '↓' : '='}</span><span><b>${p > 0 ? '+' : ''}${p} %</b> <span class="sr">(${mot})</span> ${esc(quoi)}</span></p>`;
}

/* ------------------------------------------------------------------ l'écran */
function pgEtabDash(d, g, D, M) {
  S.dbF = S.dbF || {};
  const p = PER[S.per], f = etabFiche(d, g), cab = !!D.cab, k = S.per + '|' + g, role = libelleDuRoleDansLeEtablissement(d, g, D);
  let h = '';

  /* 1. le bonjour, la date, les raccourcis selon les droits, la déconnexion */
  const rac = cab ? '' : [
    D.vente ? fiBtn('Caisse', 'go', { r: RM('caisse') }, { icon: 'cart' }) : '',
    D.vente ? fiBtn('Nouvelle facture', 'go', { r: RM('factures', { x: 'new' }) }, { c: 'gray', icon: 'plus' }) : '',
    fiBtn('Nouveau devis', 'go', { r: RM('devis', { x: 'new' }) }, { c: 'gray', icon: 'doc' }),
    D.achats ? fiBtn('Facture d’achat', 'go', { r: RM('achats', { x: 'new' }) }, { c: 'gray', icon: 'truck' }) : '',
  ].join('');
  h += `<section class="db-hero" aria-label="Bienvenue">
    <div class="db-hi">${av(S.per)}<div class="t"><p class="db-date">${esc(ucf(fdl(TODAY)))}</p><h2>Bonjour ${esc(p.n)}</h2><p class="db-role">${esc(role.includes(f.nom) || role.includes(etabLab(d, g)) ? role : role + ' · ' + f.nom)}</p>${cab ? `<p class="db-ro">${hi('lock', 14)}Consultation par le cabinet : lecture seule</p>` : ''}</div></div>
    <div class="db-acts">${rac ? `<div class="db-rac" role="group" aria-label="Raccourcis">${rac}</div>` : ''}${fiBtn('Déconnexion', 'umout', {}, { c: 'gray', icon: 'logout', sz: 'sm' })}</div>
  </section>`;

  /* 2. aujourd'hui : ventes, encaissements, panier moyen, caisse */
  const J = dbNet(d, g, D, M, TODAY, TODAY), nT = J.docs.filter(x => x.ty === 'ticket').length, nF = J.nf - nT, brut = J.docs.reduce((s_, x) => s_ + x.ttc, 0);
  const P = M.pays.filter(x => x.at === TODAY && (D.toutes || x.par === D.nom)), enc = P.reduce((s, x) => s + x.m, 0), parMode = {};
  P.forEach(x => { parMode[x.mode] = (parMode[x.mode] || 0) + x.m; });
  const modes = Object.entries(parMode).sort((a, b) => b[1] - a[1]);
  const clot = M.clotJour.includes(TODAY), ouvertes = caissesOuvertes(d, g).filter(n => D.toutes || n === D.nom);
  const lienCaisse = dbVoit(D, 'releves') ? lienM(D.toutes ? 'Les caisses' : 'Ma caisse', 'releves') : '';
  const tuile = (ic_, lab, val, sub, extra = '') => `<div class="db-k"><span class="db-kic">${hi(ic_, 20)}</span><div class="db-kt"><span class="l">${lab}</span><span class="v">${val}</span><span class="s">${sub}</span>${extra}</div></div>`;
  const caisseTx = clot ? ['Journée clôturée', 'La caisse rouvre demain.'] : ouvertes.length
    ? [D.toutes ? plur(ouvertes.length, 'caisse ouverte', 'caisses ouvertes') : 'Votre caisse est ouverte', D.toutes ? esc(ouvertes.join(', ')) + ' · fermée d’elle-même à la clôture de la journée' : 'Fermée d’elle-même à la clôture de la journée.']
    : [D.toutes ? 'Aucune caisse ouverte' : 'Pas encore ouverte', 'Une caisse s’ouvre à la première vente du jour.'];
  h += `<section class="db-today" aria-labelledby="db-today-t"><div class="db-hd"><h3 id="db-today-t">${hi('sparkles', 20)}Aujourd’hui</h3>${bulleInfo('Les ventes émises aujourd’hui ' + (D.toutes ? 'dans cet établissement' : 'par vous') + ', nettes des avoirs, et les paiements reçus aujourd’hui, par mode.', 'aujourd’hui')}</div>
    <div class="db-ks">
      ${tuile('receipt', D.toutes ? 'Ventes du jour' : 'Mes ventes du jour', enEuros(J.ttc) + ' <small>TTC</small>', `${enEuros(J.ht)} HT · ${plur(nT, 'ticket', 'tickets')}, ${plur(nF, 'facture', 'factures')}${J.na ? ' · ' + plur(J.na, 'avoir déduit', 'avoirs déduits') + ' (' + enEuros(brut - J.ttc) + ')' : ''}`)}
      ${tuile('banknotes', 'Encaissé', enEuros(enc), modes.length ? modes.map(([m, v]) => `${esc((MODES_PAIEMENT[m] || [m])[0])} ${enEuros(v)}`).join(' · ') : 'Aucun paiement reçu pour le moment')}
      ${tuile('cart', 'Panier moyen', J.nf ? enEuros(Math.round(brut / J.nf)) : '—', J.nf ? 'TTC, sur ' + plur(J.nf, 'vente', 'ventes') : 'Pas encore de vente aujourd’hui')}
      ${tuile(clot ? 'lock' : 'calc', D.toutes ? 'Caisses' : 'Ma caisse', caisseTx[0], caisseTx[1], lienCaisse ? `<span class="db-kl">${lienCaisse}</span>` : '')}
    </div></section>`;

  /* 3. le chiffre d'affaires (FacturesApercu) : de toute l'équipe, ou « Mes ventes » ; et l'écart avec la période précédente */
  const lundi = dbLundi(TODAY), ma = dbMoisAvant(TODAY);
  const per = [
    ['Cette semaine', 'depuis lundi', lundi, [addDays(lundi, -7), addDays(TODAY, -7)], 'vs semaine dernière, mêmes jours'],
    ['Ce mois-ci', 'depuis le 1er', TODAY.slice(0, 8) + '01', [ma.du, ma.au], 'vs le mois dernier à la même date'],
    ['Cette année', 'depuis le 1er janvier', TODAY.slice(0, 5) + '01-01', null, ''],
  ];
  const stat = ([lab, depuis, du, avant, quoi]) => {
    const n = dbNet(d, g, D, M, du, TODAY), b = avant ? dbNet(d, g, D, M, avant[0], avant[1]) : null;
    return `<div class="pg-ch db-ca"><div class="l">${lab} <span class="db-dep">${depuis}</span></div><div class="v">${enEuros(n.ht)} HT</div><div class="p">${hi('euro', 16)} ${enEuros(n.ttc)} TTC · ${n.nf} ${n.nf > 1 ? 'factures' : 'facture'}${n.na ? ', ' + n.na + (n.na > 1 ? ' avoirs' : ' avoir') : ''}</div>${b ? dbEcart(n.ht, b.ht, quoi) : `<p class="db-ev eq"><span>Cumul de l’année, avoirs déduits</span></p>`}</div>`;
  };
  h += `<section class="pg-stats db-stats"><div class="db-hd"><h3>${D.toutes ? 'Chiffre d’affaires' : 'Mes ventes'}</h3>${bulleInfo('Les ventes HT émises' + (D.toutes ? ' dans cet établissement' : ' par vous') + ', moins les avoirs émis. L’écart compare avec la période précédente arrêtée au même jour.', 'le chiffre d’affaires')}</div><div class="pg-chs t3">${per.map(stat).join('')}</div></section>`;

  /* 4. deux colonnes : à gauche « À faire » et les dernières ventes ; à droite l'argent à encaisser et le stock (le livre de police reste au menu) */
  let gauche = dbAFaire(d, g, D, k);
  if (dbVoit(D, 'factures')) gauche += dbDernieresVentes(D, M);
  let droite = '';
  if (D.toutes) droite += dbAEncaisser(D, M);
  if (D.achats || (cab && dbVoit(D, 'produits'))) droite += dbStock(D, M);
  h += `<div class="db-cols"><div class="db-col">${gauche}</div>${droite ? `<div class="db-col">${droite}</div>` : ''}</div>`;

  /* 5. le graphique (propriétaire, administrateur, ou responsable dont la case est cochée) */
  if (D.graph) h += graphiquesDuEtablissement(d, g);
  return fiPage('Tableau de bord', `<div class="db">${h}</div>`);
}

/* ------------------------------------------------------------------ « À faire », avec ses filtres (Tout, Urgent, En attente, Pour information) */
function dbAFaire(d, g, D, k) {
  const L = chosesDuEtablissement(d, g, D), F = S.dbF[k] || '', vus = F ? L.filter(c => c.u === F) : L;
  const pills = [['', 'Tout', L.length], ...['rouge', 'orange', 'gris'].map(u => [u, URGENCE[u][0], L.filter(c => c.u === u).length])]
    .map(([u, lab, n]) => { const on = F === u; return `<button type="button" class="db-pill${on ? ' on' : ''}${u ? ' ' + u : ''}" data-a="dbfilt" data-k="${esc(k)}" data-v="${u}" aria-pressed="${on}"${!on && !n ? ' disabled' : ''}>${lab}<span class="n">${n}</span></button>`; }).join('');
  const bouton = c => {
    return dbVoit(D, c.r[0]) ? fiBtn(c.bouton, 'go', { r: RM(c.r[0], c.r[1] || {}) }, { sz: 'sm', c: 'gray' }) : '';
  };
  const ligne = c => `<li class="${c.u}"><span class="u" aria-hidden="true"></span><div class="t"><div class="hd">${fiBadge(...URGENCE[c.u])}<span class="gr">${esc(c.groupe)}</span></div><p class="ph">${esc(c.phrase)}</p></div>${bouton(c)}</li>`;
  const corps = !L.length ? `<p class="db-vide">${hi('checkc', 20)}Rien à faire pour le moment.</p>`
    : `<div class="db-pills" role="group" aria-label="Filtrer « À faire »">${pills}</div><ul class="db-todo">${vus.map(ligne).join('')}</ul>`;
  return `<section class="db-card" aria-labelledby="db-afaire-t"><div class="db-hd"><h3 id="db-afaire-t">${hi('clipboard', 20)}À faire</h3></div>${corps}</section>`;
}
A.dbfilt = affichage(ds => { S.dbF = S.dbF || {}; S.dbF[ds.k] = S.dbF[ds.k] === ds.v ? '' : (ds.v || ''); render(); });
/* ------------------------------------------------------------------ les dernières ventes */
function dbDernieresVentes(D, M) {
  const L = M.docs.filter(x => x.st !== 'brouillon' && voitLeDoc(D, x)).sort((a, b) => (b.at + (b.h || '')).localeCompare(a.at + (a.h || '')) || String(b.num).localeCompare(String(a.num))).slice(0, 6);
  const quand = x => x.at === TODAY ? 'Aujourd’hui' + (x.h ? ' à ' + esc(x.h) : '') : x.at === addDays(TODAY, -1) ? 'Hier' + (x.h ? ' à ' + esc(x.h) : '') : fd(x.at);
  const corps = L.length ? `<ul class="db-list">${L.map(x => `<li><span class="db-li">${hi(x.ty === 'ticket' ? 'receipt' : 'doc-text', 18)}</span><div class="t">${lienM(esc(x.num), 'factures', { x: x.id })}<span class="s">${esc(nomClient(M, x.cl))} · ${quand(x)}${D.toutes ? ' · ' + esc(x.par || '') : ''}</span></div><div class="m"><b>${enEuros(x.ttc)}</b>${badgeFact(M, x)}</div></li>`).join('')}</ul>`
    : `<p class="db-vide">${hi('receipt', 20)}Aucune vente pour le moment.</p>`;
  return `<section class="db-card" aria-labelledby="db-dv-t"><div class="db-hd"><h3 id="db-dv-t">${hi('receipt', 20)}${D.toutes ? 'Dernières ventes' : 'Mes dernières ventes'}</h3>${lienM('Toutes les factures', 'factures')}</div>${corps}</section>`;
}

/* ------------------------------------------------------------------ factures à encaisser (toute l'équipe) */
function dbAEncaisser(D, M) {
  const aEnc = M.docs.filter(x => x.ty === 'facture' && x.st === 'emise' && etatFact(M, x).reste > 0), ret = aEnc.filter(x => etatFact(M, x).st === 'retard');
  const tot = aEnc.reduce((s, x) => s + etatFact(M, x).reste, 0), tRet = ret.reduce((s, x) => s + etatFact(M, x).reste, 0), pc = tot ? Math.round(tRet * 100 / tot) : 0;
  const lePire = ret.slice().sort((a, b) => (a.ech || '').localeCompare(b.ech || '')).slice(0, 3);
  let corps = `<p class="db-big">${enEuros(tot)}<span>restant dû</span></p>
    <p class="db-sub"><b>${aEnc.length}</b> ${aEnc.length > 1 ? 'factures' : 'facture'}, dont ${ret.length} en retard (${enEuros(tRet)})</p>`;
  if (tot) corps += `<div class="db-split" role="img" aria-label="${esc(enEuros(tRet) + ' en retard, ' + enEuros(tot - tRet) + ' à échoir')}"><i class="r" style="width:${pc}%"></i><i class="e" style="width:${100 - pc}%"></i></div>
    <p class="db-leg"><span><i class="r"></i>En retard ${enEuros(tRet)}</span><span><i class="e"></i>À échoir ${enEuros(tot - tRet)}</span></p>`;
  if (lePire.length) corps += `<ul class="db-list db-ret">${lePire.map(x => { const j = dbJours(x.ech, TODAY); return `<li><div class="t">${dbVoit(D, 'factures') ? lienM(esc(x.num), 'factures', { x: x.id }) : `<b>${esc(x.num)}</b>`}<span class="s">${esc(nomClient(M, x.cl))} · ${plur(j, 'jour', 'jours')} de retard</span></div><div class="m"><b>${enEuros(etatFact(M, x).reste)}</b></div></li>`; }).join('')}</ul>`;
  if (dbVoit(D, 'factures')) corps += `<div class="db-btns">${fiBtn('Voir les factures à encaisser', 'go', { r: RM('factures', { f: 'encaisser' }) }, { c: 'gray', sz: 'sm' })}</div>`;
  return `<section class="db-card" aria-labelledby="db-enc-t"><div class="db-hd"><h3 id="db-enc-t">${hi('euro', 20)}Factures à encaisser</h3></div>${corps}</section>`;
}

/* ------------------------------------------------------------------ le stock à surveiller (produits suivis à leur seuil ou dessous) */
function dbStock(D, M) {
  const bas = M.produits.filter(x => x.suivi && !x.arch && x.stock <= x.seuil).sort((a, b) => (a.stock - a.seuil) - (b.stock - b.seuil) || a.nom.localeCompare(b.nom));
  const corps = bas.length ? `<ul class="db-list db-stk">${bas.slice(0, 5).map(x => { const pc = x.seuil > 0 ? Math.max(0, Math.min(100, Math.round(x.stock * 100 / x.seuil))) : 0; return `<li><div class="t">${dbVoit(D, 'produits') ? lienM(esc(x.nom), 'produits', { x: x.id }) : `<b>${esc(x.nom)}</b>`}<span class="s">${esc(x.ref || '')}</span><span class="db-bar" aria-hidden="true"><i class="${x.stock <= 0 ? 'z' : ''}" style="width:${pc}%"></i></span></div><div class="m"><b>${x.stock}</b><span class="s">seuil ${x.seuil}</span></div></li>`; }).join('')}</ul>${bas.length > 5 ? `<p class="db-sub">et ${plur(bas.length - 5, 'autre produit', 'autres produits')}</p>` : ''}`
    : `<p class="db-vide">${hi('checkc', 20)}Aucun produit sous son seuil.</p>`;
  return `<section class="db-card" aria-labelledby="db-stk-t"><div class="db-hd"><h3 id="db-stk-t">${hi('cube', 20)}Stock à surveiller</h3>${bas.length && dbVoit(D, 'produits') ? lienM('Produits en stock bas', 'produits', { f: 'bas' }) : ''}</div>${corps}</section>`;
}

/* ------------------------------------------------------------------ le graphique : chiffre d'affaires HT par mois, en barres ou en lignes */
function graphiquesDuEtablissement(d, g) {
  const mois = DOUZE_MOIS(), v = mois.map(ym => caDuMoisEtab(d, ym, g));
  S.grm = S.grm || {}; S.grmType = S.grmType || {};
  const k = S.per + g, ouvert = !!S.grm[k], type = S.grmType[k] === 'lignes' ? 'lignes' : 'barres';
  const total = v.reduce((s, x) => s + x, 0), vMax = Math.max(...v), iMax = v.lastIndexOf(vMax), enCours = mois[mois.length - 1] === TODAY.slice(0, 7);
  const meilleurs = mois.filter((ym, j) => v[j] === vMax).map(nomDuMois);
  const lib = (ym, j) => ucf(nomDuMois(ym)) + (enCours && j === mois.length - 1 ? ' (jusqu’au ' + fd(TODAY).slice(0, 5) + ')' : '');
  const sel = `<span class="fi-in db-sel"><select aria-label="Type du graphique" data-c="grmtype" data-k="${esc(k)}">${[['barres', 'Barres'], ['lignes', 'Lignes']].map(([x, l]) => `<option value="${x}"${type === x ? ' selected' : ''}>${l}</option>`).join('')}</select></span>`;
  return `<section class="pg-carte db-graph" data-type="${type}"><div class="hd"><h3>Chiffre d’affaires HT par mois</h3><div class="acts">${sel}</div></div>
    <p class="pg-gris">Les ventes HT émises, moins les avoirs émis, mois par mois, dans cet établissement.</p>
    <p class="db-gsum"><span>Sur 12 mois : <b>${enEuros(total)}</b> HT</span><span>${meilleurs.length > 1 ? 'Meilleurs mois' : 'Meilleur mois'} : <b>${esc(meilleurs.join(' et '))}</b> (${enEuros(vMax)}${meilleurs.length > 1 ? ' chacun' : ''})</span></p>
    ${dbCourbe(v, mois.map(ym => ABR[+ym.slice(5, 7) - 1]), mois.map(lib), type, iMax, enCours ? mois.length - 1 : -1)}
    ${enCours ? `<p class="db-gnote"><span class="k" aria-hidden="true"></span>${esc(ucf(nomDuMois(mois[mois.length - 1])))} : mois en cours, arrêté au ${fd(TODAY)}.</p>` : ''}
    <button class="fi-lk" data-a="grmvoir" data-k="${esc(k)}">${ouvert ? 'Masquer les chiffres' : 'Voir les chiffres'}</button>${ouvert ? `<div class="pg-tw"><table class="pg-t"><tbody>${mois.map((ym, j) => `<tr><td>${esc(lib(ym, j))}</td><td class="r">${enEuros(v[j])}</td></tr>`).join('')}</tbody></table></div>` : ''}</section>`;
}
CH.grmtype = affichage(el => { S.grmType = S.grmType || {}; S.grmType[el.dataset.k] = el.value === 'lignes' ? 'lignes' : 'barres'; render(); });
/* le tracé : colonnes HTML (cibles de survol pleine hauteur, info-bulle au survol et au clavier), courbe en SVG à trait de 2 px */
function dbCourbe(v, abr, libs, type, iMax, enCours = -1) {
  const max0 = Math.max(1, ...v), step = [1e5, 2e5, 5e5, 1e6, 2e6, 5e6, 1e7, 2e7, 5e7, 1e8].find(s => max0 / s <= 4) || 2e8, max = Math.ceil(max0 / step) * step;
  const pct = x => Math.max(0, x) / max * 100, n = v.length, euro = c => NF0.format(Math.round(c / 100)) + ' €';
  const grille = []; for (let t = 0; t <= max; t += step) grille.push(`<div class="gl" style="bottom:${t / max * 100}%"><span>${euro(t)}</span></div>`);
  const cols = v.map((x, i) => `<div class="bc db-c${i === iMax ? ' db-max' : ''}${i === enCours ? ' db-cours' : ''}" tabindex="0" data-tip="${esc(libs[i] + ' : ' + enEuros(x) + ' HT')}"><div class="bt">${type === 'lignes' ? `<b class="db-pt" style="bottom:${pct(x)}%"></b>` : `<i style="height:${Math.max(x ? 1.5 : 0, pct(x))}%"></i>`}${i === iMax ? `<span class="db-lab" style="bottom:${pct(x)}%">${keur(x)}</span>` : ''}</div><span class="bx"><span class="lg">${abr[i]}</span><span class="sh" aria-hidden="true">${abr[i][0]}</span></span></div>`).join('');
  const pt = i => (i + 0.5) + ',' + (100 - pct(v[i])).toFixed(2), fin = enCours > 0 ? enCours : n;
  const ligne = type === 'lignes' ? `<svg class="db-ln" viewBox="0 0 ${n} 100" preserveAspectRatio="none" aria-hidden="true"><polyline points="${v.slice(0, fin).map((x, i) => pt(i)).join(' ')}" vector-effect="non-scaling-stroke"/>${enCours > 0 ? `<polyline class="cours" points="${pt(enCours - 1)} ${pt(enCours)}" vector-effect="non-scaling-stroke"/>` : ''}</svg>` : '';
  return `<div class="chart db-chart"><div class="tip" hidden></div><div class="plot" role="group" aria-label="Chiffre d’affaires HT par mois, ${type === 'lignes' ? 'en lignes' : 'en barres'}">${grille.join('')}${ligne}<div class="bars">${cols}</div></div></div>`;
}
