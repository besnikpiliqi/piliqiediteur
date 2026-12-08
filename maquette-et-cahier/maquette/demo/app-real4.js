'use strict';
/* ==================================================================
   ESPACE DE LA SOCIÉTÉ (suite) : Télécharger les documents, Cabinet
   comptable, Comptes (MembreResource), Établissements (EtablissementResource),
   Journal d'audit (JournalAuditResource), et le menu de l'espace.
   ================================================================== */

Object.assign(ICONS, {
  'h-list': '<path d="M8.25 6.75h12M8.25 12h12m-12 5.25h12M3.75 6.75h.007v.008H3.75V6.75Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0ZM3.75 12h.007v.008H3.75V12Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm-.375 5.25h.007v.008H3.75v-.008Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Z"/>',
  'h-dots': '<path d="M8.625 12a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H8.25m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H12m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0h-.375M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"/>',
  'h-play': '<path d="M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"/><path d="M15.91 11.672a.375.375 0 0 1 0 .656l-5.603 3.113a.375.375 0 0 1-.557-.328V8.887c0-.286.307-.466.557-.327l5.603 3.112Z"/>',
  'h-chevu': '<path d="m4.5 15.75 7.5-7.5 7.5 7.5"/>',
  'h-inbox': '<path d="M2.25 13.5h3.86a2.25 2.25 0 0 1 2.012 1.244l.256.512a2.25 2.25 0 0 0 2.013 1.244h3.218a2.25 2.25 0 0 0 2.013-1.244l.256-.512a2.25 2.25 0 0 1 2.013-1.244h3.859m-19.5.338V18a2.25 2.25 0 0 0 2.25 2.25h15A2.25 2.25 0 0 0 21.75 18v-4.162c0-.224-.034-.447-.1-.661L19.24 5.338a2.25 2.25 0 0 0-2.15-1.588H6.911a2.25 2.25 0 0 0-2.15 1.588L2.35 13.177a2.25 2.25 0 0 0-.1.661Z"/>',
  'h-unlink': '<path d="M13.181 8.68a4.503 4.503 0 0 1 1.903 6.405m-9.768-2.782L3.56 14.06a4.5 4.5 0 0 0 6.364 6.365l3.129-3.129m5.614-5.615 1.757-1.757a4.5 4.5 0 0 0-6.364-6.365l-4.5 4.5c-.258.26-.479.541-.661.84m1.903 6.405a4.495 4.495 0 0 1-1.242-.88 4.483 4.483 0 0 1-1.062-1.683m6.587 2.345 5.907 5.907m-5.907-5.907L8.898 8.898M2.991 2.99 8.898 8.9"/>',
  'h-magnify': '<path d="m21 21-5.197-5.197m0 0A7.5 7.5 0 1 0 5.196 5.196a7.5 7.5 0 0 0 10.607 10.607Z"/>',
});

/* ------------------------------------------------------------------ Télécharger les documents (TelechargerLesDocuments, telecharger-les-documents) */
const TYPES_DL = [['ventes', 'Ventes (factures et tickets)', 'Vente'], ['avoirs', 'Avoirs des clients', 'Avoir client'], ['achats', 'Factures d’achat', 'Facture d’achat'], ['avf', 'Avoirs fournisseur', 'Avoir fournisseur'], ['clotures', 'Clôtures du jour (tickets Z)', 'Clôture du jour'], ['enc', 'Relevé des encaissements', 'Relevé des encaissements'], ['charges', 'Charges (pièces)', 'Charge']];
const RACCOURCIS = [['ce_mois', 'Ce mois'], ['mois_dernier', 'Mois dernier'], ['trimestre', 'Trimestre en cours'], ['trimestre_dernier', 'Trimestre dernier'], ['exercice', 'Exercice en cours'], ['exercice_precedent', 'Exercice précédent']];
const finDuMois = ym => { const [y, m] = ym.split('-').map(Number); return ym + '-' + String(new Date(y, m, 0).getDate()).padStart(2, '0'); };
function bornesDuRaccourci(k) {
  const y = +TODAY.slice(0, 4), m = +TODAY.slice(5, 7), q = Math.ceil(m / 3), ym = (yy, mm) => yy + '-' + String(mm).padStart(2, '0');
  switch (k) {
    case 'ce_mois': return [ym(y, m) + '-01', finDuMois(ym(y, m))];
    case 'mois_dernier': { const yy = m === 1 ? y - 1 : y, mm = m === 1 ? 12 : m - 1; return [ym(yy, mm) + '-01', finDuMois(ym(yy, mm))]; }
    case 'trimestre': return [ym(y, q * 3 - 2) + '-01', finDuMois(ym(y, q * 3))];
    case 'trimestre_dernier': { const yy = q === 1 ? y - 1 : y, qq = q === 1 ? 4 : q - 1; return [ym(yy, qq * 3 - 2) + '-01', finDuMois(ym(yy, qq * 3))]; }
    case 'exercice': return [y + '-01-01', y + '-12-31'];
    default: return [(y - 1) + '-01-01', (y - 1) + '-12-31'];
  }
}
function etatDL(d) {
  S.dl = S.dl || {}; const k = S.per + ':' + d;
  if (!S.dl[k]) { const [du, au] = bornesDuRaccourci('mois_dernier'); S.dl[k] = { du, au, types: TYPES_DL.map(t => t[0]), orig: 'toutes', pm: false, chst: 'validees', socCh: true, etabs: etablissementsDeLaPortee(d), sel: [], fmt: 'zip', page: 1 }; }
  return S.dl[k];
}
const JOURS_OUVRES = (du, au) => { const out = []; for (let j = du; j <= au && j <= TODAY; j = addDays(j, 1)) if (new Date(j + 'T12:00:00').getDay() !== 0) out.push(j); return out; };
function documentsTrouves(d) {
  const E = etatDL(d), out = [];
  if (!E.du || !E.au || E.du > E.au) return out;
  const an = E.du.slice(0, 4);
  const jours = JOURS_OUVRES(E.du, E.au), tiers = Object.entries((SEED.TI || {})[d] || {}).filter(([k]) => k.startsWith('C')).map(([, v]) => v);
  for (const g of E.etabs) {
    if (!etablissementsDeLaPortee(d).includes(g)) continue;
    const nm = etabLab(d, g);
    jours.forEach((j, i) => {
      const s = d + g + j;
      if (E.types.includes('clotures')) out.push({ k: 'Z' + g + j, ty: 'clotures', mg: nm, num: 'Z-' + g + '-' + an + '-' + String(tirage(g + an, 200, 260) + i).padStart(4, '0'), j, tiers: null, ttc: tirage(s + 'z', 90000, 420000) });
      if (E.types.includes('ventes')) for (let n = 0; n < tirage(s + 'nf', 0, 2); n++) out.push({ k: 'F' + g + j + n, ty: 'ventes', mg: nm, num: 'FAC-' + g + '-' + an + '-' + String(tirage(g + an + 'f', 380, 420) + i * 2 + n).padStart(6, '0'), j, tiers: n % 2 ? 'Client comptoir' : (tiers[tirage(s + 'c' + n, 0, Math.max(0, tiers.length - 1))] || 'Client comptoir'), ttc: tirage(s + 'f' + n, 2490, 89900) });
      if (E.types.includes('avoirs') && tirage(s + 'av', 0, 9) === 0) out.push({ k: 'A' + g + j, ty: 'avoirs', mg: nm, num: 'AV-' + g + '-' + an + '-' + String(tirage(g + an + 'a', 20, 40) + i).padStart(6, '0'), j, tiers: 'Client comptoir', ttc: -tirage(s + 'avm', 990, 14900) });
    });
    if (E.types.includes('enc') && jours.length) out.push({ k: 'E' + g + E.du, ty: 'enc', mg: nm, num: 'Encaissements ' + fd(E.du) + ' – ' + fd(E.au > TODAY ? TODAY : E.au), j: E.au > TODAY ? TODAY : E.au, tiers: null, ttc: jours.length * tirage(g + 'enc', 150000, 300000) });
  }
  const FOURS = Object.entries((SEED.TI || {})[d] || {}).filter(([k]) => k.startsWith('F')).map(([, v]) => v);
  if (FOURS.length && (E.types.includes('achats') || E.types.includes('avf'))) for (const g of E.etabs) {
    if (!etablissementsDeLaPortee(d).includes(g)) continue;
    const nm = etabLab(d, g);
    jours.forEach((j, i) => {
      const s = d + g + j + 'ach';
      if (tirage(s, 0, 6) !== 0) return;
      const auto = tirage(s + 'o', 0, 2) === 0, pm = !auto && tirage(s + 'p', 0, 4) === 0, avf = tirage(s + 'v', 0, 7) === 0, ty = avf ? 'avf' : 'achats';
      if (!E.types.includes(ty)) return;
      if (E.orig === 'manuelle' && auto || E.orig === 'auto' && !auto) return;
      if (E.pm && !pm) return;
      const four = FOURS[tirage(s + 'f', 0, FOURS.length - 1)];
      out.push({ k: 'H' + g + j, ty, mg: nm, num: (avf ? 'AVF-' : 'ACH-') + g + '-' + an + '-' + String(tirage(g + an + ty, 60, 90) + i).padStart(6, '0'), j, tiers: four, ttc: (avf ? -1 : 1) * tirage(s + 'm', 4900, 380000), origine: auto ? 'Reçue automatiquement' : 'Saisie manuelle', pm });
    });
  }
  if (E.types.includes('charges')) chargesCh(d).filter(x => (E.chst === 'toutes' || x.st === 'ok') && (x.mg ? E.etabs.includes(x.mg) : E.socCh) && x.ym >= E.du.slice(0, 7) && x.ym <= E.au.slice(0, 7))
    .forEach(x => out.push({ k: 'C' + x.id, ty: 'charges', mg: x.mg ? etabLab(d, x.mg) : 'Toute la société', num: x.num || '—', j: x.dt || x.ym + '-01', tiers: x.four || null, ttc: x.ttc || 0, pm: !x.fn }));
  return out.sort((a, b) => a.j.localeCompare(b.j) || a.num.localeCompare(b.num));
}
function pgTelecharger(d) {
  const E = etatDL(d), docs = documentsTrouves(d), PER_PAGE = 25, pages = Math.max(1, Math.ceil(docs.length / PER_PAGE)), page = Math.min(E.page, pages), vue = docs.slice((page - 1) * PER_PAGE, page * PER_PAGE);
  const sel = E.sel.filter(k => docs.some(x => x.k === k)), tot = docs.filter(x => sel.includes(x.k)).reduce((s, x) => s + x.ttc, 0), valide = E.du && E.au && E.du <= E.au;
  const lab = t => TYPES_DL.find(x => x[0] === t)[2];
  let h = fiSec('Période et documents', `<div class="pg-per"><label><span>Du</span><span class="fi-in"><input type="date" value="${esc(E.du)}" data-c="dldu"></span></label><label><span>Au</span><span class="fi-in"><input type="date" value="${esc(E.au)}" data-c="dlau"></span></label></div>
    <div class="pg-btns pg-mt">${RACCOURCIS.map(([k, l]) => fiBtn(l, 'dlracc', { k }, { sz: 'sm', c: 'gray' })).join('')}</div>
    ${valide ? '' : '<p class="pg-err">Choisissez une période : son premier jour, puis son dernier, au plus tard le même.</p>'}
    <p class="pg-gris pg-mt">Les jours sont ceux du calendrier de chaque établissement : le jour d’émission d’une vente ou d’un avoir, la date de la facture du fournisseur d’un achat, la journée d’une clôture, le jour d’enregistrement d’un paiement. Les charges se choisissent par leur mois de TVA : celles des mois que la période touche, même en partie.</p>
    <fieldset class="pg-fs"><legend>Types de documents</legend><div class="pg-cols2">${TYPES_DL.map(([k, l]) => `<label class="fi-chk n"><input type="checkbox" data-c="dltype" value="${k}"${E.types.includes(k) ? ' checked' : ''}><span>${esc(l)}</span></label>`).join('')}</div></fieldset>
    <fieldset class="pg-fs"><legend>Origine des factures d’achat et des avoirs fournisseurs</legend><div class="pg-row">${[['toutes', 'Toutes'], ['manuelle', 'Saisie manuelle'], ['auto', 'Reçues automatiquement']].map(([k, l]) => `<label class="fi-chk n"><input type="radio" name="dlorig" data-c="dlorig" value="${k}"${E.orig === k ? ' checked' : ''}><span>${l}</span></label>`).join('')}</div><label class="fi-chk n pg-mt"><input type="checkbox" data-c="dlpm"${E.pm ? ' checked' : ''}><span>Seulement ceux dont la pièce du fournisseur manque</span></label></fieldset>
    <fieldset class="pg-fs"><legend>Charges</legend><div class="pg-row">${[['validees', 'Seulement les charges validées'], ['toutes', 'Toutes les charges, quel que soit leur état']].map(([k, l]) => `<label class="fi-chk n"><input type="radio" name="dlchst" data-c="dlchst" value="${k}"${E.chst === k ? ' checked' : ''}><span>${l}</span></label>`).join('')}</div></fieldset>
    <fieldset class="pg-fs"><legend>Établissements</legend><div class="pg-cols2"><label class="fi-chk n"><input type="checkbox" data-c="dlsoc"${E.socCh ? ' checked' : ''}><span>Toute la société (charges sans établissement)</span></label>${etabsVus(d).map(([g, n]) => `<label class="fi-chk n"><input type="checkbox" data-c="dletab" value="${g}"${E.etabs.includes(g) ? ' checked' : ''}><span>${esc(n)} (${esc(g)})</span></label>`).join('')}</div></fieldset>`);
  const table = docs.length ? `<div class="pg-tw"><table class="pg-t"><thead><tr><th><span class="sr">Choisir</span></th><th>Type</th><th>Établissement</th><th>Numéro</th><th>Date</th><th>Tiers</th><th class="r">TTC</th></tr></thead><tbody>${vue.map(x => `<tr><td><input type="checkbox" data-c="dlsel" value="${esc(x.k)}"${sel.includes(x.k) ? ' checked' : ''} aria-label="Choisir ${esc(x.num)}"></td><td>${esc(lab(x.ty))}${x.origine ? ' (' + esc(x.origine) + ')' : ''}${x.pm ? `<br>${fiBadge(x.ty === 'charges' ? 'Pièce manquante' : 'Pièce du fournisseur manquante', 'warning')}` : ''}</td><td>${esc(x.mg)}</td><td>${esc(x.num)}</td><td>${fd(x.j)}</td><td>${esc(x.tiers || '—')}</td><td class="r">${enEuros(x.ttc)}</td></tr>`).join('')}</tbody></table></div>${pages > 1 ? `<div class="pg-btns pg-mt">${fiBtn('Page précédente', 'dlpage', { p: page - 1 }, { sz: 'sm', c: 'gray', dis: page <= 1 })}<span class="pg-gris">Page ${page} sur ${pages}</span>${fiBtn('Page suivante', 'dlpage', { p: page + 1 }, { sz: 'sm', c: 'gray', dis: page >= pages })}</div>` : ''}` : '<p>Aucun document pour cette recherche.</p>';
  h += fiSec('Documents trouvés : ' + docs.length, table + `<p class="pg-mt" data-selection><b>Sélection : ${sel.length} document${sel.length > 1 ? 's' : ''}, ${enEuros(tot)} TTC</b></p>`, { acts: fiBtn('Tout sélectionner', 'dltout', {}, { sz: 'sm', c: 'gray', dis: !docs.length }) + fiBtn('Tout désélectionner', 'dlrien', {}, { sz: 'sm', c: 'gray', dis: !sel.length }) });
  h += fiSec('Format et téléchargement', `<div class="pg-row">${[['zip', 'PDF (ZIP)'], ['csv', 'Récapitulatif (CSV)']].map(([k, l]) => `<label class="fi-chk n"><input type="radio" name="dlfmt" data-c="dlfmt" value="${k}"${E.fmt === k ? ' checked' : ''}><span>${l}</span></label>`).join('')}${fiBtn('Télécharger', 'dlgo', {}, { icon: 'download', dis: !sel.length })}</div><p class="pg-gris pg-mt">Le fichier se prépare en arrière-plan : une notification vous prévient quand il est prêt, et son lien vaut sept jours, pour vous seul.</p>`);
  const H = ((S.dlh || {})[d] || []).filter(x => x.by === S.per && x.at >= addDays(TODAY, -7));
  h += fiSec('Vos téléchargements des sept derniers jours', H.length ? `<ul class="pg-ul">${H.map(x => `<li>Du ${fd(x.du)} au ${fd(x.au)}, ${x.fmt === 'zip' ? 'PDF (ZIP)' : 'Récapitulatif (CSV)'} : prêt, ${plur(x.n, 'document', 'documents')}, <button class="fi-lk" data-a="dlfich">Télécharger</button></li>`).join('')}</ul>` : '<p>Aucun téléchargement.</p>');
  return fiPage('Télécharger les documents', h);
}
const dlRe = fn => el => { const E = etatDL(qui().d); fn(E, el); E.page = Math.max(1, E.page); render(); };
CH.dldu = affichage(dlRe((E, el) => { E.du = el.value; E.page = 1; }));
CH.dlau = affichage(dlRe((E, el) => { E.au = el.value; E.page = 1; }));
CH.dltype = affichage(dlRe((E, el) => { E.types = el.checked ? [...new Set([...E.types, el.value])] : E.types.filter(x => x !== el.value); E.page = 1; }));
CH.dlorig = affichage(dlRe((E, el) => { E.orig = el.value; }));
CH.dlpm = affichage(dlRe((E, el) => { E.pm = el.checked; }));
CH.dlchst = affichage(dlRe((E, el) => { E.chst = el.value; }));
CH.dlsoc = affichage(dlRe((E, el) => { E.socCh = el.checked; }));
CH.dletab = affichage(dlRe((E, el) => { E.etabs = el.checked ? [...new Set([...E.etabs, el.value])] : E.etabs.filter(x => x !== el.value); E.page = 1; }));
CH.dlsel = affichage(dlRe((E, el) => { E.sel = el.checked ? [...new Set([...E.sel, el.value])] : E.sel.filter(x => x !== el.value); }));
CH.dlfmt = affichage(dlRe((E, el) => { E.fmt = el.value; }));
A.dlracc = affichage(ds => { const E = etatDL(qui().d); [E.du, E.au] = bornesDuRaccourci(ds.k); E.page = 1; render(); });
A.dlpage = affichage(ds => { const E = etatDL(qui().d); E.page = Math.max(1, +ds.p); render(); });
A.dltout = affichage(() => { const d = qui().d, E = etatDL(d); E.sel = documentsTrouves(d).map(x => x.k); render(); });
A.dlrien = affichage(() => { etatDL(qui().d).sel = []; render(); });
A.dlgo = ecrit('transition.dlh', () => {
  const d = qui().d, E = etatDL(d), n = E.sel.filter(k => documentsTrouves(d).some(x => x.k === k)).length;
  if (!n) return fiRefuse('Choisissez au moins un document.');
  S.dlh = S.dlh || {}; S.dlh[d] = S.dlh[d] || [];
  S.dlh[d].unshift({ by: S.per, at: TODAY, du: E.du, au: E.au, fmt: E.fmt, n });
  audit(d, 'Opérations', 'Documents téléchargés par période', { apres: { du: fd(E.du), au: fd(E.au), format: E.fmt === 'zip' ? 'PDF (ZIP)' : 'Récapitulatif (CSV)', documents: n } });
  notify(S.per, 'Votre téléchargement du ' + fd(E.du) + ' au ' + fd(E.au) + ' est prêt.', { v: 's', t: 'dl' });
  render(); fiNotify('Votre téléchargement se prépare : une notification vous préviendra quand il sera prêt.');
});
A.dlfich = affichage(() => fiNotify('Dans la maquette, aucun fichier n’est produit.', 'info'));

/* ------------------------------------------------------------------ Cabinet comptable (CabinetComptable, côté de la société) */
/* le cabinet ne voit que les pièces comptables des établissements (onglet « Ventes et achats ») et les charges : ni clients, ni fournisseurs, ni produits, et il ne saisit rien dans un établissement */
const CONSULTATIONS_CAB = ['Factures : voir toutes celles de l’établissement', 'Paiements : voir', 'Avoirs : voir', 'Clôtures de caisse : voir toutes celles de l’établissement', 'Factures d’achat : voir', 'Avoirs fournisseur : voir', 'Charges : voir, ajouter, saisir et valider'];
const DL_CAB = ['Documents : télécharger les documents par période (ZIP ou CSV)'];
const AIDE_TELECHARGEMENTS = 'Jamais accordé par défaut : vous seul le cochez. Votre cabinet n’y reçoit que les documents que ses autres autorisations lui laissent voir.';
const TEXTE_JAMAIS = 'Votre cabinet ne voit que les pièces comptables de vos établissements : jamais vos clients, vos fournisseurs ni vos produits, ni la vente, la caisse, les comptes ou les réglages de la société.';
const TEXTE_DE_LA_DECLARATION = 'Votre expert-comptable n’a pas encore d’espace PILIQI ? Déclarez-le par le SIREN de son cabinet : PILIQI crée un compte pour chaque personne que vous nommez, qui choisit son mot de passe par un lien valable 7 jours envoyé à son adresse professionnelle. Le jour où son cabinet ouvre son espace et est vérifié, il est relié à votre société avec les mêmes autorisations, et ces comptes se ferment.';
const CABINETS_VERIFIES = [{ id: 'cabex', nom: NOM_CABINET, siren: '009900119', cp: '69002', ville: 'Lyon' }, { id: 'cab2', nom: 'ATLANTIQUE EXPERTISE COMPTABLE', siren: '794512036', cp: '44000', ville: 'Nantes' }, { id: 'cab3', nom: 'FIDUCIAIRE DES HALLES', siren: '532918470', cp: '75001', ville: 'Paris' }, { id: 'cab4', nom: 'COMPTA ANTILLES CONSEIL', siren: '488203915', cp: '97200', ville: 'Fort-de-France' }];
function autorisationsCab(d) { S.Lauth = S.Lauth || {}; if (!S.Lauth[d]) S.Lauth[d] = { portee: 'tous', etabs: [], cons: CONSULTATIONS_CAB.slice(), achats: [], dl: [] }; return S.Lauth[d]; }
function demandesEnvoyees(d) { return ((S.demCab || {})[d] || []).filter(x => x.st === 'envoyee'); }
function pgSocCabinet(d) {
  const L = S.L[d], lie = L.st === 'liee', ro = MIRV, Au = ((S.cabDraft || {})[d]) || autorisationsCab(d);
  let h = '';
  if (lie) {
    const form = `<form data-f="cabauth" id="f-cabauth" class="fi-form" novalidate>${fx.radio('portee', 'Établissements que voit votre cabinet', [['tous', 'Tous les établissements, présents et futurs'], ['selection', 'Seulement les établissements cochés ci-dessous']], { val: Au.portee, req: 1, c: 'cabportee' })}
      ${Au.portee === 'selection' ? fx.cbl('etabs', 'Établissements choisis', etabsVus(d).map(m => [m[0], m[1]]), { vals: Au.etabs, cols: 2 }) + fHelp('Votre cabinet ne voit pas les pièces d’un établissement non coché. Les mêmes autorisations valent dans chaque établissement coché.') : ''}
      ${fx.cbl('cons', 'Consulter', CONSULTATIONS_CAB.map(x => [x, x]), { vals: Au.cons, cols: 2 })}${fx.cbl('dl', 'Téléchargement des documents par période', DL_CAB.map(x => [x, x]), { vals: Au.dl })}${fHelp(AIDE_TELECHARGEMENTS)}<p class="pg-mt">${TEXTE_JAMAIS}</p></form>`;
    const equipeDuCabinet = Object.values(AUTEURS).filter(x => x.sp === 'cab').map(x => x.n);
    h += fiSec(`${hi('briefcase', 24)} Votre cabinet : ${NOM_CABINET}`, `<p>SIREN 009900119 · Lyon · inscrit à l’Ordre sous le n° 14-0042871</p><p>Lié depuis le ${fd(L.since)}.</p><p>Ont accès à votre société : ${esc(equipeDuCabinet.join(', ').replace(/\.?$/, '.'))}</p><div class="pg-mt">${form}</div><div class="pg-btns pg-mt">${ro ? '' : fiBtn('Enregistrer', '', {}, { submit: 1, form: 'f-cabauth' }) + fiBtn('Mettre fin au lien', 'cabfin', {}, { c: 'danger', icon: 'unlink' })}</div>`);
  }
  const dem = demandesEnvoyees(d);
  if (dem.length) h += fiSec(`${hi('inbox', 24)} Demandes en cours`, dem.map(x => `<div class="pg-ligne"><p>Votre demande à ${esc(x.nom)} · SIREN ${esc(x.siren)} · envoyée le ${fd(x.at)}, expire le ${fd(addDays(x.at, 7))}</p>${ro ? '' : fiBtn('Retirer', 'cabretire', { id: x.id }, { sz: 'sm', c: 'danger' })}</div>`).join(''));
  h += fiSec(`${hi('id', 24)} Déclarer votre expert-comptable`, `<p>${TEXTE_DE_LA_DECLARATION}</p><div class="pg-mt">${ro ? '' : fiBtn(lie ? 'Déclarer un autre expert-comptable' : 'Déclarer votre expert-comptable', 'cabdecl')}</div>`);
  S.cabq = S.cabq || {};
  const q = (S.cabq[d] || '').trim(), res = q.length >= 2 ? CABINETS_VERIFIES.filter(c => pnorm(c.nom + ' ' + c.siren).includes(pnorm(q))).slice(0, 20) : [];
  h += fiSec(`${hi('magnify', 24)} Désigner votre cabinet`, `<span class="fi-in pg-recherche"><input type="search" value="${esc(q)}" placeholder="SIREN ou nom du cabinet" data-c="cabq" aria-label="SIREN ou nom du cabinet"></span>${res.map(c => `<div class="pg-ligne"><p>${esc(c.nom)} · SIREN ${esc(c.siren)} · ${esc(c.cp)} ${esc(c.ville)}</p>${ro || (lie && c.id === 'cabex') ? '' : fiBtn('Demander le lien', 'cabdem', { id: c.id }, { sz: 'sm' })}</div>`).join('')}<p class="pg-mt6">Votre expert-comptable n’est pas encore sur PILIQI ?</p><div class="pg-mt">${ro ? '' : fiBtn('L’inviter à créer son espace', 'cabinv', {}, { c: 'gray' })}</div>`, { d: 'Cherchez un cabinet d’expertise comptable vérifié par son SIREN ou par son nom.' });
  return fiPage('Cabinet comptable', h);
}
CH.cabq = affichage(el => { S.cabq = S.cabq || {}; S.cabq[qui().d] = el.value; render(); const i = document.querySelector('[data-c="cabq"]'); if (i) { i.focus(); i.setSelectionRange(i.value.length, i.value.length); } });
F.cabauth = ecrit('transition.lauth', f => {
  const d = qui().d, Au = autorisationsCab(d), av = JSON.stringify(Au);
  const portee = fval(f, 'portee') || 'tous', etabs = fall(f, 'etabs');
  if (portee === 'selection' && !etabs.length) return fiRefuse('Cochez au moins un établissement.');
  Object.assign(Au, { portee, etabs: portee === 'selection' ? etabs : [], cons: fall(f, 'cons'), achats: [], dl: fall(f, 'dl') });
  if (S.cabDraft) delete S.cabDraft[d];
  if (JSON.stringify(Au) !== av) audit(d, 'Accès', 'Autorisations du cabinet lié modifiées', { objet: 'Lien avec un cabinet ou déclaration de l’expert-comptable', avant: JSON.parse(av), apres: clone(Au) });
  render(); fiNotify('Les autorisations de votre cabinet sont enregistrées.');
});
/* le choix « Tous les établissements / une sélection » redessine le formulaire, comme le champ live() de Filament : le brouillon garde les cases déjà touchées */
CH.cabportee = affichage(el => { const f = new FormData(el.form), d = qui().d; S.cabDraft = S.cabDraft || {}; S.cabDraft[d] = { portee: el.value, etabs: fall(f, 'etabs'), cons: fall(f, 'cons'), achats: [], dl: fall(f, 'dl') }; render(); });
A.cabfin = affichage(() => fiConfirm({ f: 'cabfin', h: 'Mettre fin au lien', icon: 'h-unlink', ic: 'danger', sc: 'danger', submit: 'Confirmer', body: '<p class="fi-desc">L’accès de votre cabinet à votre société s’arrête aussitôt ; il en est prévenu.</p>' }));
F.cabfin = ecrit('transition.l', () => {
  const d = qui().d;
  S.L[d].st = 'autonome';
  audit(d, 'Accès', 'Fin du lien avec le cabinet', { objet: 'Lien avec un cabinet ou déclaration de l’expert-comptable', avant: { cabinet: NOM_CABINET } });
  notify('cab:' + d, rsoc(d) + ' a mis fin au lien avec votre cabinet.', { v: 'home' });
  closeModal(); render(); fiNotify('Le lien avec votre cabinet a pris fin.');
});
A.cabdem = affichage(ds => {
  const c = CABINETS_VERIFIES.find(x => x.id === ds.id); if (!c) return;
  fiConfirm({ f: 'cabdem', h: 'Demander le lien', icon: 'h-send', submit: 'Confirmer', hid: { id: c.id }, body: `<p class="fi-desc">Le propriétaire de ce cabinet reçoit votre demande et y répond dans les 7 jours ; tant qu’il ne l’a pas acceptée, il n’a aucun accès à votre société.${S.L[qui().d].st === 'liee' ? ' S’il l’accepte, le lien avec votre cabinet actuel prendra fin.' : ''}</p>` });
});
F.cabdem = ecrit('transition.dem_cab', f => {
  const d = qui().d, c = CABINETS_VERIFIES.find(x => x.id === fval(f, 'id'));
  S.demCab = S.demCab || {}; S.demCab[d] = S.demCab[d] || [];
  if (S.demCab[d].some(x => x.cid === c.id && x.st === 'envoyee')) { closeModal(); return fiRefuse('Une demande à ce cabinet attend déjà sa réponse.'); }
  S.demCab[d].push({ id: uid('dc'), cid: c.id, nom: c.nom, siren: c.siren, at: TODAY, st: 'envoyee' });
  audit(d, 'Accès', 'Demande de lien envoyée à un cabinet', { apres: { cabinet: c.nom, siren: c.siren } });
  closeModal(); render(); fiNotify('Votre demande est envoyée : le cabinet a 7 jours pour l’accepter.');
});
A.cabretire = affichage(ds => fiConfirm({ f: 'cabretire', h: 'Retirer', icon: 'h-x', ic: 'danger', sc: 'danger', submit: 'Confirmer', hid: { id: ds.id }, body: '<p class="fi-desc">Votre demande ne vaudra plus.</p>' }));
F.cabretire = ecrit('transition.dem_cab', f => { const d = qui().d, x = (S.demCab[d] || []).find(y => y.id === fval(f, 'id')); if (x) { x.st = 'retiree'; audit(d, 'Accès', 'Demande de lien retirée', { avant: { cabinet: x.nom } }); } closeModal(); render(); fiNotify('Votre demande est retirée.'); });
A.cabinv = affichage(() => fiModal({ f: 'cabinv', h: 'L’inviter à créer son espace', submit: 'Envoyer', body: `<p class="fi-desc">Un e-mail l’invite à inscrire son cabinet : le type « Cabinet d’expertise comptable » est définitif, et son cabinet sera vérifié (code d’activité 69.20Z, inscription à l’Ordre) avant tout lien.</p>${fx.text('email', 'Son adresse e-mail', { type: 'email', req: 1, max: 255 })}` }));
F.cabinv = ecrit('transition.aud', f => { const e = fval(f, 'email').toLowerCase(); if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e)) return fiRefuse('Saisissez une adresse e-mail valide.'); audit(qui().d, 'Accès', 'Invitation de l’expert-comptable à créer son espace'); closeModal(); fiNotify('L’invitation est envoyée.'); });
A.cabdecl = affichage(() => {
  const d = qui().d, lie = S.L[d].st === 'liee';
  fiModal({ f: 'cabdecl', h: 'Déclarer votre expert-comptable', w: 'w3', submit: 'Déclarer', body: `<p class="fi-desc">${TEXTE_DE_LA_DECLARATION}</p>${fx.text('siren', 'SIREN de son cabinet', { req: 1, max: 9, mode: 'numeric' })}${fx.text('name', 'Nom de la personne', { req: 1, max: 255 })}${fx.text('email', 'Son adresse e-mail professionnelle', { type: 'email', req: 1, max: 255, help: 'Le lien part à cette adresse. La personne qui le suit voit les pièces comptables de vos établissements, selon les autorisations ci-dessous.' })}${fx.text('email2', 'Confirmez cette adresse', { type: 'email', req: 1, max: 255 })}${fx.cbl('cons', 'Consulter', CONSULTATIONS_CAB.map(x => [x, x]), { vals: CONSULTATIONS_CAB, cols: 2 })}${fx.cbl('dl', 'Téléchargement des documents par période', DL_CAB.map(x => [x, x]))}${fHelp(AIDE_TELECHARGEMENTS)}${lie ? fx.chk('remplacer', 'Ce cabinet remplacera ' + NOM_CABINET + ', votre cabinet lié : le lien prendra fin.') : ''}${fx.text('mdp', 'Votre mot de passe', { type: 'password', req: 1 })}` });
});
F.cabdecl = affichage(f => {
  const d = qui().d, siren = fval(f, 'siren').replace(/\s/g, '');
  if (!/^\d{9}$/.test(siren)) return fiRefuse('Le SIREN compte 9 chiffres.');
  if (CABINETS_VERIFIES.some(c => c.siren === siren)) return fiRefuse('Ce cabinet est déjà vérifié sur PILIQI : désignez-le dans « Désigner votre cabinet ».');
  if (!fval(f, 'name')) return fiRefuse('Saisissez le nom de la personne.');
  if (fval(f, 'email').toLowerCase() !== fval(f, 'email2').toLowerCase() || !fval(f, 'email')) return fiRefuse('Les deux adresses ne sont pas les mêmes.');
  if (S.L[d].st === 'liee' && !f.get('remplacer')) return fiRefuse('Cochez la case qui confirme le remplacement de votre cabinet lié.');
  if (!fval(f, 'mdp')) return fiRefuse('Saisissez votre mot de passe.');
  return fiRefuse('Le répertoire Sirene de la maquette ne connaît pas ce SIREN comme celui d’un cabinet d’expertise comptable (69.20Z).', 'warning');
});

/* ------------------------------------------------------------------ Comptes (MembreResource) */
const AUTS_VENDEUR = MODELE_AUT.vend.map(k => AUT[k]);
const AUTS_OBSERVATEUR = MODELE_AUT.obs.map(k => AUT[k]);
const STATUT = { actif: ['Actif', 'success'], suspendu: ['Suspendu', 'warning'], retire: ['Retiré', 'danger'] };
const mb = (id, per, n, ident, role, o = {}) => Object.assign({ id, per, n, ident, role, st: 'actif', email: '', last: '2027-12-02T18:40', mdpId: false }, o);
const MEMBRES0 = {
  '0641': [
    mb('m41a', 'shaddad', 'S. Haddad', '48207913', 'prop', { email: 's.haddad@mobile-express.example', last: '2027-12-03T08:58' }),
    mb('m41b', 'lfontaine', 'L. Fontaine', '73019482', 'admin', { portee: 'tous', soc: ['ETABLISSEMENTS_GERER', 'RESPONSABLES_NOMMER', 'PARAMETRES_GERER', 'ACCES_REDONNER'], email: 'l.fontaine@mobile-express.example', last: '2027-12-02T18:20' }),
    mb('m41c', 'hperrin', 'H. Perrin', '26581430', 'membre', { mg: 'MTR', rm: 'resp', last: '2027-12-03T09:02' }),
    mb('m41d', 'tgirard', 'T. Girard', '90437215', 'membre', { mg: 'VIN', rm: 'vend', auts: AUTS_VENDEUR, last: '2027-12-03T09:05' }),
    mb('m41e', null, 'K. Benali', '57360928', 'membre', { mg: 'PAR', rm: 'resp', nomPar: 'L. Fontaine', nomLe: '2027-12-01T17:30', last: '2027-12-02T10:11' }),
    mb('m41f', null, 'A. Morin', '31872064', 'membre', { mg: 'PAR', rm: 'vend', auts: AUTS_VENDEUR, mdpId: true, last: null }),
    mb('m41g', null, 'R. Diallo', '84126537', 'membre', { mg: 'MTR', rm: 'vend', auts: AUTS_VENDEUR, last: '2027-12-02T19:31' }),
    mb('m41h', null, 'E. Caron', '62905318', 'membre', { mg: 'VIN', rm: 'obs', auts: AUTS_OBSERVATEUR, st: 'suspendu', last: '2027-10-14T16:40' }),
    mb('m41i', null, 'B. Lemaire', '19573640', 'membre', { mg: 'PAR', rm: 'vend', auts: AUTS_VENDEUR, st: 'retire', last: '2027-06-30T19:02' }),
  ],
  '0702': [
    mb('m72a', 'cferrand', 'C. Ferrand', '35719046', 'prop', { email: 'c.ferrand@maison-ferrand.example', last: '2027-12-03T07:44' }),
    mb('m72b', 'lferrand', 'L. Ferrand', '80264137', 'admin', { portee: ['FDF'], soc: ['ACCES_REDONNER'], last: '2027-12-02T14:05' }),
    mb('m72c', 'mjoseph', 'M. Joseph', '46091825', 'membre', { mg: 'LYO', rm: 'resp', last: '2027-12-03T08:31' }),
    mb('m72d', null, 'P. Lucien', '23758019', 'membre', { mg: 'FDF', rm: 'resp', last: '2027-12-02T17:55' }),
    mb('m72e', null, 'J. Marie-Rose', '67402981', 'membre', { mg: 'FDF', rm: 'vend', auts: AUTS_VENDEUR, last: '2027-12-02T18:12' }),
    mb('m72f', null, 'D. Roux', '91836240', 'membre', { mg: 'LYO', rm: 'vend', auts: AUTS_VENDEUR, mdpId: true, last: '2027-11-29T10:02' }),
  ],
  '0633': [
    mb('m33a', 'nlebrun', 'N. Lebrun', '52048617', 'prop', { email: 'n.lebrun@lebrun-mobile.example', last: '2027-12-03T08:12' }),
    mb('m33b', null, 'Y. Bernard', '78310264', 'membre', { mg: 'LYN', rm: 'resp', last: '2027-12-02T19:05' }),
    mb('m33c', null, 'S. Petit', '14692073', 'membre', { mg: 'LYN', rm: 'vend', auts: AUTS_VENDEUR, last: '2027-12-02T18:47' }),
  ],
  '0655': [
    mb('m55a', 'jmasson', 'J. Masson', '60471398', 'prop', { email: 'j.masson@troc-multimedia.example', last: '2027-12-02T21:10' }),
    mb('m55b', null, 'C. Guérin', '38926401', 'membre', { mg: 'NTE', rm: 'vend', auts: AUTS_VENDEUR, last: '2027-12-02T19:20' }),
    mb('m55c', null, 'L. Robin', '72150843', 'membre', { mg: 'NTE', rm: 'obs', auts: AUTS_OBSERVATEUR, mdpId: true, last: null }),
  ],
};
function membres(d) { S.mem = S.mem || {}; if (!S.mem[d]) S.mem[d] = clone(MEMBRES0[d] || []); return S.mem[d]; }
const membreDe = (d, per) => membres(d).find(m => m.per === per) || null;
const moi = d => membreDe(d, S.per);
const AIDE_DU_MOT_DE_PASSE = 'Au moins 8 caractères ; ni son identifiant, ni un seul caractère répété, ni une suite de chiffres.';

