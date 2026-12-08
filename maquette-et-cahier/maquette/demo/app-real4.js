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
const dlRe = fn => el => { const E = etatDL(PER[S.per].d); fn(E, el); E.page = Math.max(1, E.page); render(); };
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
A.dlracc = affichage(ds => { const E = etatDL(PER[S.per].d); [E.du, E.au] = bornesDuRaccourci(ds.k); E.page = 1; render(); });
A.dlpage = affichage(ds => { const E = etatDL(PER[S.per].d); E.page = Math.max(1, +ds.p); render(); });
A.dltout = affichage(() => { const d = PER[S.per].d, E = etatDL(d); E.sel = documentsTrouves(d).map(x => x.k); render(); });
A.dlrien = affichage(() => { etatDL(PER[S.per].d).sel = []; render(); });
A.dlgo = ecrit('transition.dlh', () => {
  const d = PER[S.per].d, E = etatDL(d), n = E.sel.filter(k => documentsTrouves(d).some(x => x.k === k)).length;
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
    const qui = Object.values(PER).filter(x => x.sp === 'cab').map(x => x.n);
    h += fiSec(`${hi('briefcase', 24)} Votre cabinet : ${NOM_CABINET}`, `<p>SIREN 009900119 · Lyon · inscrit à l’Ordre sous le n° 14-0042871</p><p>Lié depuis le ${fd(L.since)}.</p><p>Ont accès à votre société : ${esc(qui.join(', ').replace(/\.?$/, '.'))}</p><div class="pg-mt">${form}</div><div class="pg-btns pg-mt">${ro ? '' : fiBtn('Enregistrer', '', {}, { submit: 1, form: 'f-cabauth' }) + fiBtn('Mettre fin au lien', 'cabfin', {}, { c: 'danger', icon: 'unlink' })}</div>`);
  }
  const dem = demandesEnvoyees(d);
  if (dem.length) h += fiSec(`${hi('inbox', 24)} Demandes en cours`, dem.map(x => `<div class="pg-ligne"><p>Votre demande à ${esc(x.nom)} · SIREN ${esc(x.siren)} · envoyée le ${fd(x.at)}, expire le ${fd(addDays(x.at, 7))}</p>${ro ? '' : fiBtn('Retirer', 'cabretire', { id: x.id }, { sz: 'sm', c: 'danger' })}</div>`).join(''));
  h += fiSec(`${hi('id', 24)} Déclarer votre expert-comptable`, `<p>${TEXTE_DE_LA_DECLARATION}</p><div class="pg-mt">${ro ? '' : fiBtn(lie ? 'Déclarer un autre expert-comptable' : 'Déclarer votre expert-comptable', 'cabdecl')}</div>`);
  S.cabq = S.cabq || {};
  const q = (S.cabq[d] || '').trim(), res = q.length >= 2 ? CABINETS_VERIFIES.filter(c => pnorm(c.nom + ' ' + c.siren).includes(pnorm(q))).slice(0, 20) : [];
  h += fiSec(`${hi('magnify', 24)} Désigner votre cabinet`, `<span class="fi-in pg-recherche"><input type="search" value="${esc(q)}" placeholder="SIREN ou nom du cabinet" data-c="cabq" aria-label="SIREN ou nom du cabinet"></span>${res.map(c => `<div class="pg-ligne"><p>${esc(c.nom)} · SIREN ${esc(c.siren)} · ${esc(c.cp)} ${esc(c.ville)}</p>${ro || (lie && c.id === 'cabex') ? '' : fiBtn('Demander le lien', 'cabdem', { id: c.id }, { sz: 'sm' })}</div>`).join('')}<p class="pg-mt6">Votre expert-comptable n’est pas encore sur PILIQI ?</p><div class="pg-mt">${ro ? '' : fiBtn('L’inviter à créer son espace', 'cabinv', {}, { c: 'gray' })}</div>`, { d: 'Cherchez un cabinet d’expertise comptable vérifié par son SIREN ou par son nom.' });
  return fiPage('Cabinet comptable', h);
}
CH.cabq = affichage(el => { S.cabq = S.cabq || {}; S.cabq[PER[S.per].d] = el.value; render(); const i = document.querySelector('[data-c="cabq"]'); if (i) { i.focus(); i.setSelectionRange(i.value.length, i.value.length); } });
F.cabauth = ecrit('transition.lauth', f => {
  const d = PER[S.per].d, Au = autorisationsCab(d), av = JSON.stringify(Au);
  const portee = fval(f, 'portee') || 'tous', etabs = fall(f, 'etabs');
  if (portee === 'selection' && !etabs.length) return fiRefuse('Cochez au moins un établissement.');
  Object.assign(Au, { portee, etabs: portee === 'selection' ? etabs : [], cons: fall(f, 'cons'), achats: [], dl: fall(f, 'dl') });
  if (S.cabDraft) delete S.cabDraft[d];
  if (JSON.stringify(Au) !== av) audit(d, 'Accès', 'Autorisations du cabinet lié modifiées', { objet: 'Lien avec un cabinet ou déclaration de l’expert-comptable', avant: JSON.parse(av), apres: clone(Au) });
  render(); fiNotify('Les autorisations de votre cabinet sont enregistrées.');
});
/* le choix « Tous les établissements / une sélection » redessine le formulaire, comme le champ live() de Filament : le brouillon garde les cases déjà touchées */
CH.cabportee = affichage(el => { const f = new FormData(el.form), d = PER[S.per].d; S.cabDraft = S.cabDraft || {}; S.cabDraft[d] = { portee: el.value, etabs: fall(f, 'etabs'), cons: fall(f, 'cons'), achats: [], dl: fall(f, 'dl') }; render(); });
A.cabfin = affichage(() => fiConfirm({ f: 'cabfin', h: 'Mettre fin au lien', icon: 'h-unlink', ic: 'danger', sc: 'danger', submit: 'Confirmer', body: '<p class="fi-desc">L’accès de votre cabinet à votre société s’arrête aussitôt ; il en est prévenu.</p>' }));
F.cabfin = ecrit('transition.l', () => {
  const d = PER[S.per].d;
  S.L[d].st = 'autonome';
  audit(d, 'Accès', 'Fin du lien avec le cabinet', { objet: 'Lien avec un cabinet ou déclaration de l’expert-comptable', avant: { cabinet: NOM_CABINET } });
  notify('cab:' + d, rsoc(d) + ' a mis fin au lien avec votre cabinet.', { v: 'home' });
  closeModal(); render(); fiNotify('Le lien avec votre cabinet a pris fin.');
});
A.cabdem = affichage(ds => {
  const c = CABINETS_VERIFIES.find(x => x.id === ds.id); if (!c) return;
  fiConfirm({ f: 'cabdem', h: 'Demander le lien', icon: 'h-send', submit: 'Confirmer', hid: { id: c.id }, body: `<p class="fi-desc">Le propriétaire de ce cabinet reçoit votre demande et y répond dans les 7 jours ; tant qu’il ne l’a pas acceptée, il n’a aucun accès à votre société.${S.L[PER[S.per].d].st === 'liee' ? ' S’il l’accepte, le lien avec votre cabinet actuel prendra fin.' : ''}</p>` });
});
F.cabdem = ecrit('transition.dem_cab', f => {
  const d = PER[S.per].d, c = CABINETS_VERIFIES.find(x => x.id === fval(f, 'id'));
  S.demCab = S.demCab || {}; S.demCab[d] = S.demCab[d] || [];
  if (S.demCab[d].some(x => x.cid === c.id && x.st === 'envoyee')) { closeModal(); return fiRefuse('Une demande à ce cabinet attend déjà sa réponse.'); }
  S.demCab[d].push({ id: uid('dc'), cid: c.id, nom: c.nom, siren: c.siren, at: TODAY, st: 'envoyee' });
  audit(d, 'Accès', 'Demande de lien envoyée à un cabinet', { apres: { cabinet: c.nom, siren: c.siren } });
  closeModal(); render(); fiNotify('Votre demande est envoyée : le cabinet a 7 jours pour l’accepter.');
});
A.cabretire = affichage(ds => fiConfirm({ f: 'cabretire', h: 'Retirer', icon: 'h-x', ic: 'danger', sc: 'danger', submit: 'Confirmer', hid: { id: ds.id }, body: '<p class="fi-desc">Votre demande ne vaudra plus.</p>' }));
F.cabretire = ecrit('transition.dem_cab', f => { const d = PER[S.per].d, x = (S.demCab[d] || []).find(y => y.id === fval(f, 'id')); if (x) { x.st = 'retiree'; audit(d, 'Accès', 'Demande de lien retirée', { avant: { cabinet: x.nom } }); } closeModal(); render(); fiNotify('Votre demande est retirée.'); });
A.cabinv = affichage(() => fiModal({ f: 'cabinv', h: 'L’inviter à créer son espace', submit: 'Envoyer', body: `<p class="fi-desc">Un e-mail l’invite à inscrire son cabinet : le type « Cabinet d’expertise comptable » est définitif, et son cabinet sera vérifié (code d’activité 69.20Z, inscription à l’Ordre) avant tout lien.</p>${fx.text('email', 'Son adresse e-mail', { type: 'email', req: 1, max: 255 })}` }));
F.cabinv = ecrit('transition.aud', f => { const e = fval(f, 'email').toLowerCase(); if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e)) return fiRefuse('Saisissez une adresse e-mail valide.'); audit(PER[S.per].d, 'Accès', 'Invitation de l’expert-comptable à créer son espace'); closeModal(); fiNotify('L’invitation est envoyée.'); });
A.cabdecl = affichage(() => {
  const d = PER[S.per].d, lie = S.L[d].st === 'liee';
  fiModal({ f: 'cabdecl', h: 'Déclarer votre expert-comptable', w: 'w3', submit: 'Déclarer', body: `<p class="fi-desc">${TEXTE_DE_LA_DECLARATION}</p>${fx.text('siren', 'SIREN de son cabinet', { req: 1, max: 9, mode: 'numeric' })}${fx.text('name', 'Nom de la personne', { req: 1, max: 255 })}${fx.text('email', 'Son adresse e-mail professionnelle', { type: 'email', req: 1, max: 255, help: 'Le lien part à cette adresse. La personne qui le suit voit les pièces comptables de vos établissements, selon les autorisations ci-dessous.' })}${fx.text('email2', 'Confirmez cette adresse', { type: 'email', req: 1, max: 255 })}${fx.cbl('cons', 'Consulter', CONSULTATIONS_CAB.map(x => [x, x]), { vals: CONSULTATIONS_CAB, cols: 2 })}${fx.cbl('dl', 'Téléchargement des documents par période', DL_CAB.map(x => [x, x]))}${fHelp(AIDE_TELECHARGEMENTS)}${lie ? fx.chk('remplacer', 'Ce cabinet remplacera ' + NOM_CABINET + ', votre cabinet lié : le lien prendra fin.') : ''}${fx.text('mdp', 'Votre mot de passe', { type: 'password', req: 1 })}` });
});
F.cabdecl = affichage(f => {
  const d = PER[S.per].d, siren = fval(f, 'siren').replace(/\s/g, '');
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
const AUTS_SOCIETE = { ETABLISSEMENTS_GERER: 'Établissements : créer (avec tous les établissements), modifier, fermer et rouvrir', RESPONSABLES_NOMMER: 'Responsables : nommer et retirer les responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits de son établissement)', PARAMETRES_GERER: 'Paramètres de la société : identité légale, siège, TVA et fin d’exercice (avec tous les établissements)', ACCES_REDONNER: 'Accès : redonner l’accès aux vendeurs et aux observateurs de ses établissements (la personne présente choisit son mot de passe ; absente, il redevient son identifiant)', PLATEFORME_SUIVRE: 'Plateforme agréée : être prévenu d’une facture de ses établissements que la plateforme n’a pas reçue après toutes les tentatives automatiques, et la relancer' };
const ROLES_ETAB = { resp: 'Responsable', vend: 'Vendeur', obs: 'Observateur' };
const ROLE_SOC = { prop: ['Propriétaire', 'primary'], admin: ['Administrateur', 'info'], membre: ['Membre', 'gray'], ec: ['Expert-comptable de la société', 'warning'] };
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
const peut = (d, k) => estProprietaire() || ((moi(d) || {}).soc || []).includes(k);
function porteeDe(d, m) { return m.role === 'prop' || (m.role === 'admin' && m.portee === 'tous') ? (ETABS[d] || []).map(x => x[0]) : m.role === 'admin' ? m.portee : [m.mg]; }
function membresVisibles(d) {
  if (estProprietaire()) return membres(d);
  const P = etablissementsDeLaPortee(d), me = moi(d);
  return membres(d).filter(m => m === me || (m.role === 'membre' && P.includes(m.mg)));
}
function resumeDesEtablissements(d, m) {
  if (m.role === 'prop') return 'Tous les établissements (propriétaire)';
  if (m.role === 'admin') return m.portee === 'tous' ? 'Tous les établissements (administrateur)' : m.portee.map(g => etabLab(d, g)).join(', ') + ' (administrateur)';
  return etabLab(d, m.mg) + ' (' + ROLES_ETAB[m.rm] + ')';
}
const voitLIdentifiant = (d, m) => estProprietaire() || m.per === S.per;
function signaux(m) { return [m.mdpId ? 'Mot de passe : l’identifiant' : null, !m.last ? 'Jamais connecté' : null].filter(Boolean); }
function pgComptes(d) {
  const L = membresVisibles(d), prop = estProprietaire();
  S.memf = S.memf || {}; const f = S.memf[S.per] || {};
  const rows = L.filter(m => (!f.role || m.role === f.role) && (!f.st || m.st === f.st) && (!f.mdp || m.mdpId));
  const acts = (prop || peut(d, 'RESPONSABLES_NOMMER') ? fiBtn('Nommer un responsable', 'memnom', {}, { c: 'gray' }) : '') + (prop ? fiBtn('Créer un membre', 'memcree') + fiBtn('Créer un administrateur', 'admcree') : '');
  const filtres = `<div class="pg-filtres pg-mb"><label><span>Rôle</span><span class="fi-in"><select data-c="memfr"><option value="">Tous</option>${Object.entries(ROLE_SOC).map(([k, [l]]) => `<option value="${k}"${f.role === k ? ' selected' : ''}>${l}</option>`).join('')}</select></span></label><label><span>Statut</span><span class="fi-in"><select data-c="memfs"><option value="">Tous</option>${Object.entries(STATUT).map(([k, [l]]) => `<option value="${k}"${f.st === k ? ' selected' : ''}>${l}</option>`).join('')}</select></span></label><label class="fi-chk"><input type="checkbox" data-c="memfm"${f.mdp ? ' checked' : ''}><span>Mot de passe encore l’identifiant</span></label></div>`;
  const cols = [{ h: 'Nom', k: m => esc(m.n), s: m => m.n }, { h: 'Identifiant', k: m => voitLIdentifiant(d, m) ? esc(m.ident) : '<span class="ph">—</span>' }, { h: 'Rôle', k: m => fiBadge(...ROLE_SOC[m.role]) }, { h: 'Établissement', k: m => esc(resumeDesEtablissements(d, m)), s: m => resumeDesEtablissements(d, m) }, { h: 'Statut', k: m => fiBadge(...STATUT[m.st]) }];
  if (prop) cols.push({ h: 'À surveiller', k: m => { const s = signaux(m); return s.length ? s.map(x => fiBadge(x, 'warning')).join(' ') : '<span class="ph">—</span>'; } });
  return fiPage('Comptes', filtres + fiTable({ cols, rows, search: 1, id: 'liste-des-comptes', ra: m => fiLink('Fiche', 'go', { r: JSON.stringify({ v: 'soc', t: 'roles', x: m.id }) }, { icon: 'eye' }), empty: 'Aucun compte', per: 25 }), { acts });
}
CH.memfr = affichage(el => { S.memf = S.memf || {}; S.memf[S.per] = Object.assign(S.memf[S.per] || {}, { role: el.value }); render(); });
CH.memfs = affichage(el => { S.memf = S.memf || {}; S.memf[S.per] = Object.assign(S.memf[S.per] || {}, { st: el.value }); render(); });
CH.memfm = affichage(el => { S.memf = S.memf || {}; S.memf[S.per] = Object.assign(S.memf[S.per] || {}, { mdp: el.checked }); render(); });
function pgMembre(d, r) {
  const m = membres(d).find(x => x.id === r.x), prop = estProprietaire(), lui = m && m.per === S.per;
  if (!m || !membresVisibles(d).includes(m)) return fi403();
  const acts = [];
  if (!MIRV) {
    if (prop && m.nomPar && !m.nomGardee && m.st !== 'retire') acts.push(fiBtn('Garder', 'nomgarde', { id: m.id }, { c: 'success', icon: 'check' }), fiBtn('Annuler la nomination', 'nomannule', { id: m.id }, { c: 'danger' }));
    if (prop && m.role === 'membre' && m.st !== 'retire') acts.push(fiBtn('Rôle dans son établissement', 'memrole', { id: m.id }, { c: 'gray' }));
    if (prop && ['membre', 'admin'].includes(m.role) && m.st !== 'retire') acts.push(fiBtn('Changer de rôle', 'memchg', { id: m.id }, { c: 'gray' }));
    if (prop && m.role === 'admin' && m.st !== 'retire') acts.push(fiBtn('Modifier sa portée et ses autorisations', 'admmod', { id: m.id }, { c: 'gray' }), fiBtn('Transmettre la propriété', 'proptr', { id: m.id }, { c: 'gray' }));
    if (prop && m.st === 'retire') acts.push(fiBtn('Réintégrer', 'memreint', { id: m.id }));
    const redonne = m.role !== 'prop' && !lui && m.st === 'actif' && (prop || (m.role === 'membre' && m.rm !== 'resp' && peut(d, 'ACCES_REDONNER')) || (m.role === 'membre' && m.rm === 'resp' && peut(d, 'RESPONSABLES_NOMMER')));
    if (redonne) acts.push(fiBtn('Redonner l’accès', 'memacces', { id: m.id }, { c: 'gray' }));
    if (!voitLIdentifiant(d, m) && m.role === 'membre') acts.push(fiBtn('Afficher l’identifiant', 'memident', { id: m.id }, { c: 'gray' }));
    if (prop && m.role !== 'prop' && m.st === 'actif') acts.push(fiBtn('Suspendre', 'memsusp', { id: m.id }, { c: 'warning' }));
    if (prop && m.st === 'suspendu') acts.push(fiBtn('Réactiver', 'memreact', { id: m.id }, { c: 'success' }));
    if (m.role !== 'prop' && m.st !== 'retire' && !lui && (prop || (m.role === 'membre' && m.rm === 'resp' && peut(d, 'RESPONSABLES_NOMMER') && m.st === 'actif'))) acts.push(fiBtn('Retirer de la société', 'memretire', { id: m.id }, { c: 'danger' }));
  }
  const labMail = m.role === 'prop' ? 'Adresse e-mail de connexion' : m.role === 'ec' ? 'Adresse e-mail professionnelle (reçoit les liens de son mot de passe)' : 'Adresse e-mail de contact';
  let h = fiSec('', fiIl([['Nom', esc(m.n)], ['Identifiant de connexion', voitLIdentifiant(d, m) ? esc(m.ident) : null, '—'], [labMail, esc(m.email || ''), 'Non renseignée'], ['Rôle dans la société', fiBadge(...ROLE_SOC[m.role])], ['Statut', fiBadge(...STATUT[m.st])], ['Mot de passe', m.mdpId ? 'Encore l’identifiant' : 'Choisi par la personne'], ['Dernière connexion', m.last ? 'Le ' + dhm(m.last) : null, 'Jamais connecté'], ['Accès redonné', m.redonne ? esc(m.redonne) : null, '—']], 2));
  if (m.role === 'membre') h += fiSec('Établissement', fiTable({ cols: [{ h: 'Établissement', k: x => esc(etabLab(d, x.mg)) }, { h: 'Rôle', k: x => ROLES_ETAB[x.rm] }, { h: 'Autorisations', k: x => x.rm === 'resp' ? 'Tous les droits de l’établissement, sans case' : (x.auts || []).map(esc).join('<br>') || '<span class="ph">—</span>' }, { h: 'Nomination', k: x => x.nomPar ? 'Nommé le ' + dhm(x.nomLe) + ' par ' + esc(x.nomPar) + (x.nomGardee ? ' · gardée' : '') : '<span class="ph">—</span>' }], rows: [m], foot: false }));
  if (m.role === 'admin') h += fiSec('Établissement', fiTable({ cols: [{ h: 'Établissement', k: g => esc(etabLab(d, g)) }, { h: 'Rôle', k: () => 'Administrateur' }, { h: 'Autorisations', k: () => esc('Tous les droits de gestion de l’établissement, sans la vente') }, { h: 'Nomination', k: () => '<span class="ph">—</span>' }], rows: porteeDe(d, m), foot: false }))
    + fiSec('Autorisations de société', (m.soc || []).length ? `<ul class="pg-ul">${m.soc.map(k => `<li>${esc(AUTS_SOCIETE[k])}</li>`).join('')}</ul>` : '<p class="ph">Aucune</p>');
  return fiPage(esc(m.n), h, { bc: [['Comptes', { v: 'soc', t: 'roles' }], ['Fiche', null]], acts: acts.join('') });
}
const leMembre = id => membres(PER[S.per].d).find(x => x.id === id);
const geste = (cat, action, m, o = {}) => audit(PER[S.per].d, cat, action, Object.assign({ objet: 'Compte : ' + m.n }, o));
A.nomgarde = affichage(ds => { const m = leMembre(ds.id); fiConfirm({ f: 'nomgarde', h: 'Garder la nomination', icon: 'h-check', hid: { id: m.id }, body: `<p class="fi-desc">${esc(m.nomPar)} l’a nommé responsable. En la gardant, vous ne pourrez plus l’annuler en un clic : pour lui retirer ce rôle, vous changerez son rôle comme pour tout responsable.</p>` }); });
F.nomgarde = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')); m.nomGardee = true; geste('Accès', 'Nomination d’un responsable gardée', m); closeModal(); render(); fiNotify('La nomination est gardée.'); });
A.nomannule = affichage(ds => fiConfirm({ f: 'nomannule', h: 'Annuler la nomination', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: ds.id }, body: '<p class="fi-desc">Le rôle de responsable disparaît : la personne retrouve son rôle d’avant, ou, si la nomination avait créé son compte, perd son accès. Aucun document n’est touché.</p>' }));
F.nomannule = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')); geste('Accès', 'Nomination d’un responsable annulée', m, { avant: { role: 'Responsable' }, apres: { role: 'Vendeur' } }); m.rm = 'vend'; m.auts = AUTS_VENDEUR.slice(); delete m.nomPar; closeModal(); render(); fiNotify('La nomination est annulée.'); });
A.memrole = affichage(ds => { const m = leMembre(ds.id); fiModal({ f: 'memrole', h: 'Rôle dans son établissement', w: 'w4', hid: { id: m.id }, body: `<p class="fi-desc">Son établissement ne change pas : ${esc(etabLab(PER[S.per].d, m.mg))}.</p>${autorisationsDuCompte(PER[S.per].d, { roles: ['vend', 'obs', 'resp'], role: m.rm, vals: m.auts || [] })}` }); autPreparer(); });
F.memrole = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')), av = { role: ROLES_ETAB[m.rm] }; const avant = m.auts || []; m.rm = fval(f, 'rm') || m.rm; m.auts = autsSaisies(f, m.rm, avant); geste('Accès', 'Rôle et autorisations dans l’établissement modifiés', m, { portee: m.mg, avant: av, apres: { role: ROLES_ETAB[m.rm], autorisations: m.auts.length } }); closeModal(); render(); fiNotify('Son rôle est enregistré.'); });
A.memchg = affichage(ds => { const m = leMembre(ds.id), d = PER[S.per].d; fiModal({ f: 'memchg', h: 'Changer de rôle', hid: { id: m.id }, body: `<p class="fi-desc">Le compte garde son identifiant et son historique ; seuls son rôle et ses autorisations changent. Un administrateur ne garde aucune affectation de membre ; ses ventes passées restent à son nom.</p>${fx.sel('role', 'Nouveau rôle', m.role === 'admin' ? [['membre', 'Membre']] : [['admin', 'Administrateur']], { req: 1 })}${m.role === 'admin' ? fx.sel('mg', 'Son établissement, définitif', etabsVus(d).map(x => [x[0], x[1]]), { req: 1, help: 'Choisi une fois pour toutes, parmi les établissements ouverts : un compte de membre ne change jamais d’établissement.' }) : ''}${fx.radio('la', 'La personne est-elle là ?', [['present', 'Oui : elle choisit son mot de passe maintenant'], ['absent', 'Non : elle le choisira à sa prochaine connexion']], { val: 'absent' })}` }); });
F.memchg = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')), av = ROLE_SOC[m.role][0]; if (m.role === 'admin') { m.role = 'membre'; m.mg = fval(f, 'mg'); m.rm = 'vend'; m.auts = AUTS_VENDEUR.slice(); delete m.portee; delete m.soc; } else { m.role = 'admin'; m.portee = 'tous'; m.soc = []; delete m.mg; delete m.rm; } geste('Accès', 'Changement de rôle', m, { avant: { role: av }, apres: { role: ROLE_SOC[m.role][0] } }); closeModal(); render(); fiNotify('Son rôle est changé.'); });
function champsAdmin(d, m) { const P = m ? m.portee : 'tous'; return fx.radio('acces', 'Accès', [['tous', 'Tous les établissements, présents et futurs'], ['selection', 'Une sélection d’établissements']], { val: P === 'tous' ? 'tous' : 'selection', req: 1 }) + fx.cbl('etabs', 'Établissements de sa sélection', etabsVus(d).map(x => [x[0], x[1]]), { vals: P === 'tous' ? [] : P, cols: 2 }) + fx.cbl('soc', 'Autorisations de société', Object.entries(AUTS_SOCIETE), { vals: m ? m.soc : [] }) + `<div class="fi-fld full"><span class="lb" style="font-size:14px;font-weight:500">Autorisations dans ses établissements</span></div>` + autorisationsDuCompte(d, { role: 'admin', vals: m && m.auts ? m.auts : null, aide: 'Le modèle de l’administrateur les a précochées : toutes, sauf les paramètres de l’établissement, la vente et celles que vous seul cochez. Elles valent dans chaque établissement de sa portée.', aideVente: 'Jamais précochées pour un administrateur : sans elles, il n’a pas de caisse personnelle.' }); }
A.admmod = affichage(ds => { const m = leMembre(ds.id); fiModal({ f: 'admmod', h: 'Modifier sa portée et ses autorisations', w: 'w4', hid: { id: m.id }, body: champsAdmin(PER[S.per].d, m) }); autPreparer(); });
F.admmod = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')), acc = fval(f, 'acces'), etabs = fall(f, 'etabs'); if (acc === 'selection' && !etabs.length) return fiRefuse('Choisissez au moins un établissement.'); const av = { portee: m.portee, soc: (m.soc || []).length }; m.portee = acc === 'tous' ? 'tous' : etabs; m.soc = fall(f, 'soc'); m.auts = autsSaisies(f, 'admin', m.auts); geste('Accès', 'Portée et autorisations d’un administrateur modifiées', m, { avant: av, apres: { portee: m.portee, soc: m.soc.length } }); closeModal(); render(); fiNotify('Sa portée et ses autorisations sont enregistrées.'); });
A.proptr = affichage(ds => { const m = leMembre(ds.id); fiModal({ f: 'proptr', h: 'Transmettre la propriété', hid: { id: m.id }, submit: 'Transmettre', body: `<p class="fi-desc">Un lien, valable 24 heures, part à l’adresse que ${esc(m.n)} a renseignée dans son profil : la propriété ne passera que quand il l’aura suivi, connecté à son compte, et vous pourrez annuler d’ici là. Il deviendra alors le propriétaire de la société, avec son adresse pour adresse de connexion ; vous deviendrez administrateur, avec toutes les autorisations d’établissement sauf celles de vente et toutes celles de la société.</p>${fx.text('mdp', 'Votre mot de passe', { type: 'password', req: 1 })}` }); });
F.proptr = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')); if (!fval(f, 'mdp')) return fiRefuse('Saisissez votre mot de passe.'); if (!m.email) return fiRefuse('Cet administrateur n’a pas encore renseigné son adresse e-mail dans son profil.'); m.transmission = addDays(TODAY, 1); geste('Accès', 'Transmission de la propriété demandée', m); closeModal(); render(); fiNotify('Un lien a été envoyé à l’adresse de cet administrateur : la propriété ne passera que quand il l’aura suivi.'); });
A.memreint = affichage(ds => fiConfirm({ f: 'memreint', h: 'Réintégrer', icon: 'h-check', hid: { id: ds.id }, body: '<p class="fi-desc">Le compte retrouve son rôle et son établissement, avec son identifiant et son historique.</p>' }));
F.memreint = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')); m.st = 'actif'; geste('Accès', 'Compte réintégré', m, { avant: { statut: 'Retiré' }, apres: { statut: 'Actif' } }); closeModal(); render(); fiNotify('Le compte est réintégré : la personne se connecte avec son identifiant et son mot de passe.'); });
const AIDE_DU_MOT_DE_PASSE = 'Au moins 8 caractères ; ni son identifiant, ni un seul caractère répété, ni une suite de chiffres.';
A.memacces = affichage(ds => { const m = leMembre(ds.id); fiModal({ f: 'memacces', h: 'Redonner l’accès', hid: { id: m.id }, submit: 'Redonner l’accès', body: `<p class="fi-desc">Toutes ses sessions se ferment. À sa prochaine connexion, la personne verra que son accès a été redonné, par vous, en sa présence, en son absence ou par un lien.</p>${fx.radio('la', 'La personne est-elle là ?', [['present', 'La personne est là : elle tape elle-même son nouveau mot de passe'], ['absent', 'Elle est absente : son mot de passe redevient son identifiant']], { val: 'absent', req: 1 })}${fx.text('mdp1', 'Son nouveau mot de passe, tapé par elle', { type: 'password', help: AIDE_DU_MOT_DE_PASSE })}${fx.text('mdp2', 'Qu’elle le tape une seconde fois', { type: 'password' })}` }); });
F.memacces = ecrit('transition.mem', f => {
  const m = leMembre(fval(f, 'id')), la = fval(f, 'la') || 'absent';
  if (la === 'present') { const p = fval(f, 'mdp1'); if (p.length < 8 || p.includes(m.ident) || /^(.)\1*$/.test(p) || /^\d+$/.test(p) && '0123456789012345678909876543210'.includes(p)) return fiRefuse(AIDE_DU_MOT_DE_PASSE); if (p !== fval(f, 'mdp2')) return fiRefuse('Les deux mots de passe ne sont pas les mêmes.'); m.mdpId = false; }
  else m.mdpId = true;
  m.redonne = 'Le ' + dhm(stamp()) + ' par ' + PER[S.per].n + ', ' + (la === 'present' ? 'en sa présence' : 'en son absence');
  geste('Accès', 'Accès redonné', m, { apres: { mode: la === 'present' ? 'en sa présence' : 'en son absence' } });
  closeModal(); render();
  fiNotify(la === 'present' ? 'Accès redonné : la personne se connecte avec le mot de passe qu’elle vient de choisir.' : 'Accès redonné. Son identifiant, qui est de nouveau son mot de passe : ' + m.ident + '. Remettez-le-lui en main propre.');
});
A.memident = affichage(ds => fiConfirm({ f: 'memident', h: 'Afficher l’identifiant', icon: 'h-eye', hid: { id: ds.id }, body: '<p class="fi-desc">Ce geste s’inscrit au journal d’audit. Si le mot de passe de ce compte est encore son identifiant, le propriétaire en est prévenu.</p>' }));
F.memident = ecrit('transition.aud', f => { const m = leMembre(fval(f, 'id')), d = PER[S.per].d; geste('Accès', 'Identifiant affiché', m); if (m.mdpId) notify(DOS[d].dir, PER[S.per].n + ' a affiché l’identifiant de ' + m.n + ', dont le mot de passe est encore l’identifiant.', { v: 'soc', t: 'roles', x: m.id }); closeModal(); fiNotify('Identifiant de ' + esc(m.n) + ' : ' + m.ident, 'info'); });
A.memsusp = affichage(ds => fiConfirm({ f: 'memsusp', h: 'Suspendre', icon: 'h-warn', ic: 'warning', sc: 'warning', hid: { id: ds.id }, body: '<p class="fi-desc">La personne n’ouvre plus son établissement dès sa prochaine page, et ses sessions se ferment. Elle garde son rôle et ses autorisations pour sa réactivation.</p>' }));
F.memsusp = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')); m.st = 'suspendu'; geste('Accès', 'Compte suspendu', m, { avant: { statut: 'Actif' }, apres: { statut: 'Suspendu' } }); closeModal(); render(); fiNotify(esc(m.n) + ' est suspendu.'); });
A.memreact = affichage(ds => fiConfirm({ f: 'memreact', h: 'Réactiver', icon: 'h-check', hid: { id: ds.id }, body: '<p class="fi-desc">La personne retrouve son accès, avec son rôle et ses autorisations.</p>' }));
F.memreact = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')); m.st = 'actif'; geste('Accès', 'Compte réactivé', m, { avant: { statut: 'Suspendu' }, apres: { statut: 'Actif' } }); closeModal(); render(); fiNotify(esc(m.n) + ' est réactivé.'); });
A.memretire = affichage(ds => { const m = leMembre(ds.id); fiConfirm({ f: 'memretire', h: 'Retirer de la société', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: m.id }, body: `<p class="fi-desc">${esc(m.n)} perd aussitôt tout accès à la société et à son établissement. Son compte et son identifiant restent, avec son historique : la société pourra le réintégrer.</p>` }); });
F.memretire = ecrit('transition.mem', f => { const m = leMembre(fval(f, 'id')), av = STATUT[m.st][0]; m.st = 'retire'; geste('Accès', 'Compte retiré de la société', m, { avant: { statut: av }, apres: { statut: 'Retiré' } }); closeModal(); render(); fiNotify(esc(m.n) + ' est retiré de la société.'); });
/* créer un membre, un administrateur ; nommer un responsable */
function nouvelIdentifiant(d) { const pris = new Set(Object.values(S.mem || {}).flat().map(m => m.ident)); let i = 0, id; do { id = String(tirage(stamp() + d + i++, 10000000, 99999999)); } while (pris.has(id)); return id; }
A.memcree = affichage(() => { const d = PER[S.per].d; fiModal({ f: 'memcree', h: 'Créer un membre', w: 'w4', submit: 'Créer', body: fx.sel('mg', 'Établissement', etabsVus(d).map(x => [x[0], x[1]]), { req: 1, ph: 'Choisir', help: 'Un compte de membre ne vaut que pour cet établissement : une personne qui travaille dans plusieurs établissements a un compte dans chacun.' }) + fx.text('n', 'Nom complet', { req: 1, max: 255 }) + autorisationsDuCompte(d, { roles: ['vend', 'obs', 'resp'], role: 'vend' }) }); autPreparer(); });
F.memcree = ecrit('transition.mem', f => {
  const d = PER[S.per].d, mg = fval(f, 'mg'), n = fval(f, 'n'), rm = fval(f, 'rm') || 'vend';
  if (!mg) return fiRefuse('Choisissez l’établissement.'); if (!n) return fiRefuse('Saisissez le nom complet.');
  const m = mb(uid('mb'), null, n, nouvelIdentifiant(d), 'membre', { mg, rm, auts: autsSaisies(f, rm), mdpId: true, last: null });
  membres(d).push(m); geste('Accès', 'Compte créé', m, { portee: mg, apres: { role: ROLES_ETAB[rm] } });
  closeModal(); render(); compteCree(m, rm === 'resp' ? 'resp' : 'membre');
});
A.admcree = affichage(() => { fiModal({ f: 'admcree', h: 'Créer un administrateur', w: 'w4', submit: 'Créer', body: `<p class="fi-desc">Il choisira son propre mot de passe à sa première connexion, depuis un poste reconnu d’un établissement de sa portée, ou tout de suite, dans la fenêtre suivante, s’il est là.</p>${fx.text('n', 'Nom complet', { req: 1, max: 255 })}${champsAdmin(PER[S.per].d, null)}` }); autPreparer(); });
F.admcree = ecrit('transition.mem', f => {
  const d = PER[S.per].d, n = fval(f, 'n'), acc = fval(f, 'acces'), etabs = fall(f, 'etabs');
  if (!n) return fiRefuse('Saisissez le nom complet.'); if (acc === 'selection' && !etabs.length) return fiRefuse('Choisissez au moins un établissement.');
  const m = mb(uid('mb'), null, n, nouvelIdentifiant(d), 'admin', { portee: acc === 'selection' ? etabs : 'tous', soc: fall(f, 'soc'), auts: autsSaisies(f, 'admin'), mdpId: true, last: null });
  membres(d).push(m); geste('Accès', 'Compte créé', m, { apres: { role: 'Administrateur' } });
  closeModal(); render(); compteCree(m, 'admin');
});
function compteCree(m, genre) {
  const id = 'Identifiant : ' + m.ident + '. Mot de passe : le même que l’identifiant.';
  const msg = genre === 'admin' ? id + ' Il n’ouvre le compte que depuis un poste reconnu d’un établissement de sa portée, où la personne choisira son propre mot de passe à sa première connexion. À distance, ou si aucun établissement de sa portée n’a de poste reconnu, elle ne pourra pas se connecter avec son identifiant : si elle est là, qu’elle choisisse son mot de passe maintenant.'
    : genre === 'resp' ? id + ' Il n’ouvre le compte que depuis un poste reconnu de l’établissement, où la personne choisira son propre mot de passe à sa première connexion. Remettez-les en main propre ; elle pourra renseigner son adresse e-mail dans son profil.'
      : id + ' Il n’ouvre le compte que depuis un poste reconnu de l’établissement. Remettez-les en main propre ; la personne pourra changer son mot de passe et renseigner son adresse e-mail dans son profil.';
  fiModal({ f: 'comptecree', h: 'Compte créé', hid: { id: m.id }, submit: 'Valider', body: `<p class="fi-desc">${esc(msg)}</p>${fx.radio('ensuite', 'Et maintenant ?', [['remettre', 'Je remets l’identifiant à la personne'], ['present', 'La personne est là : elle choisit son mot de passe maintenant']], { val: 'remettre', req: 1 })}${fx.text('mdp1', 'Son nouveau mot de passe, tapé par elle', { type: 'password', help: AIDE_DU_MOT_DE_PASSE })}${fx.text('mdp2', 'Qu’elle le tape une seconde fois', { type: 'password' })}` });
}
F.comptecree = ecrit('transition.mem', f => {
  const m = leMembre(fval(f, 'id'));
  if (fval(f, 'ensuite') === 'present') { const p = fval(f, 'mdp1'); if (p.length < 8 || p.includes(m.ident) || /^(.)\1*$/.test(p)) return fiRefuse(AIDE_DU_MOT_DE_PASSE); if (p !== fval(f, 'mdp2')) return fiRefuse('Les deux mots de passe ne sont pas les mêmes.'); m.mdpId = false; closeModal(); render(); return fiNotify('Son mot de passe est enregistré : la personne se connecte avec son identifiant et ce mot de passe.'); }
  closeModal(); render(); fiNotify('Compte créé : remettez l’identifiant en main propre.');
});
A.memnom = affichage(() => { const d = PER[S.per].d, P = etablissementsDeLaPortee(d); fiModal({ f: 'memnom', h: 'Nommer un responsable', w: 'w3', submit: 'Nommer', body: `<p class="fi-desc">Un responsable a tous les droits dans son établissement, sans case, et ne vaut que pour cet établissement. Le propriétaire est prévenu de chaque responsable qu’un administrateur nomme, et peut annuler la nomination.</p>${fx.sel('mg', 'Établissement', etabsVus(d).map(x => [x[0], x[1]]), { req: 1, ph: 'Choisir' })}${fx.radio('qui', 'Qui ?', [['existant', 'Un vendeur ou un observateur de cet établissement'], ['nouveau', 'Une nouvelle personne : créer son compte']], { val: 'existant', req: 1 })}${fx.sel('id', 'Personne', membres(d).filter(m => m.role === 'membre' && P.includes(m.mg) && m.rm !== 'resp' && m.st === 'actif').map(m => [m.id, m.n + ' · ' + etabLab(d, m.mg)]), { ph: 'Choisir' })}${fx.text('n', 'Nom complet', { max: 255 })}` }); });
F.memnom = ecrit('transition.mem', f => {
  const d = PER[S.per].d, mg = fval(f, 'mg'), qui = fval(f, 'qui');
  if (!mg) return fiRefuse('Choisissez l’établissement.');
  let m;
  if (qui === 'nouveau') { const n = fval(f, 'n'); if (!n) return fiRefuse('Saisissez le nom complet.'); m = mb(uid('mb'), null, n, nouvelIdentifiant(d), 'membre', { mg, rm: 'resp', mdpId: true, last: null }); membres(d).push(m); }
  else { m = leMembre(fval(f, 'id')); if (!m) return fiRefuse('Choisissez la personne.'); if (m.mg !== mg) return fiRefuse('Cette personne n’a pas de compte dans cet établissement : un compte de membre ne change jamais d’établissement.'); m.rm = 'resp'; m.auts = []; }
  if (!estProprietaire()) { m.nomPar = PER[S.per].n; m.nomLe = stamp(); notify(DOS[d].dir, PER[S.per].n + ' a nommé ' + m.n + ' responsable de ' + etabLab(d, mg) + ' : gardez ou annulez cette nomination.', { v: 'soc', t: 'roles', x: m.id }); }
  geste('Accès', 'Responsable nommé', m, { portee: mg, apres: { role: 'Responsable' } });
  closeModal(); render(); fiNotify('Le responsable est nommé.');
});

/* ------------------------------------------------------------------ Établissements (EtablissementResource : liste, création, gestion) */
const peutGererLesEtablissements = d => estProprietaire() || (peut(d, 'ETABLISSEMENTS_GERER') && (moi(d) || {}).portee === 'tous');
function pgEtabs(d) {
  const rows = etabsVus(d).map(([g]) => etabFiche(d, g));
  return fiPage('Établissements', fiTable({ id: 'liste-des-etablissements', search: 1, cols: [{ h: 'Nom', k: f => esc(f.nom), s: f => f.nom }, { h: 'Code', k: f => esc(f.code) }, { h: 'SIRET', k: f => esc(f.siret) }, { h: 'Ville', k: f => esc(f.ville || '—') }, { h: 'Territoire', k: f => esc(f.terr) }, { h: 'Répertoire Sirene', k: () => fiBadge('vérifié', 'success') }, { h: 'Principal', k: f => f.principal ? fiBadge('établissement principal', 'gray') : '' }, { h: 'État', k: f => esc(etatEtab(f)) }],
    rows, ra: f => fiLink('Gérer', 'go', { r: JSON.stringify({ v: 'soc', t: 'etabs', x: f.code }) }, { icon: 'pencil' }), empty: 'Aucun établissement pour le moment', emptyD: 'Créez votre premier établissement en le choisissant parmi ceux de votre SIREN au répertoire Sirene.', eicon: 'store' }),
    { acts: peutGererLesEtablissements(d) && !MIRV ? fiGo('Créer un établissement', JSON.stringify({ v: 'soc', t: 'etabs', x: 'new' })) : '' });
}
const nomPropose = e => e.ens ? e.ens.toLowerCase().replace(/(^|[\s-])\S/g, c => c.toUpperCase()) : 'Établissement ' + e.ville.toLowerCase().replace(/(^|[\s-])\S/g, c => c.toUpperCase());
const codePropose = nom => nom.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/^Établissement\s+/i, '').replace(/[^A-Za-z0-9]/g, '').toUpperCase().slice(0, 6);
function pgEtabNew(d) {
  if (!peutGererLesEtablissements(d) || MIRV) return fi403();
  S.etabNew = S.etabNew || {}; const N = S.etabNew[d] || (S.etabNew[d] = { et: '', nic: '', nom: '', code: '', email: '' });
  const F = FICHE_SOC[d], pris = Object.values(F.etabs).map(m => m.nic).concat(((S.etabx || {})[d] || []).map(m => m.nic));
  const liste = Object.values(F.etabs).map(m => ({ nic: m.nic, ens: null, adr: m.adr, cp: m.cp, ville: m.ville.toUpperCase(), pris: true })).concat(F.sirene.map(e => Object.assign({}, e, { pris: pris.includes(e.nic) })));
  const opts = liste.map(e => `<label class="pg-rad${e.pris ? ' dis' : ''}"><input type="radio" name="et" value="${e.nic}" data-c="etabnet"${N.et === e.nic ? ' checked' : ''}${e.pris ? ' disabled' : ''}><span><b>${esc(e.ens || ('Établissement ' + e.nic))} — SIRET ${sirenBrut(d)}${e.nic}</b><small>${esc(e.adr + ', ' + e.cp + ' ' + e.ville)}${e.pris ? ' — déjà un établissement de votre société' : ''}</small></span></label>`).join('')
    + `<label class="pg-rad"><input type="radio" name="et" value="autre" data-c="etabnet"${N.et === 'autre' ? ' checked' : ''}><span><b>Un autre établissement : saisir son NIC</b></span></label>`;
  const choisi = liste.find(e => e.nic === N.et);
  const body = fiSec('Répertoire Sirene', `<fieldset class="fi-fld full" style="border:0;padding:0;margin:0"><legend class="lb">Établissement du répertoire Sirene<sup>*</sup></legend><div class="pg-rads">${opts}</div></fieldset><div class="fi-grid pg-mt" style="--cols:2">${fx.text('nic', 'NIC de l’établissement', { req: 1, max: 5, val: choisi ? choisi.nic : N.nic, dis: !!choisi, mode: 'numeric', help: 'Les 5 derniers chiffres de son SIRET, après le SIREN.' })}${fx.ph('Adresse', choisi ? esc(choisi.adr + ', ' + choisi.cp + ' ' + choisi.ville) : 'Celle que le répertoire Sirene donne de l’établissement, reprise à la création.')}</div>`, { d: 'Les établissements actifs de votre SIREN ' + sirenBrut(d) + ' au répertoire Sirene de l’INSEE : choisissez celui que vous créez.' })
    + fiSec('Établissement', fx.grid(2, fx.text('nom', 'Nom de l’établissement', { req: 1, max: 150, val: N.nom }), fx.text('code', 'Code de l’établissement', { max: 8, val: N.code, help: 'Il figurera dans les numéros de tous ses documents (ex. FAC-LYON1-2026-000001) et ne changera plus après son premier document. Laissé vide, il est tiré du nom de l’établissement.' }), fx.text('email', 'Adresse e-mail de l’établissement', { type: 'email', max: 150, val: N.email })));
  return fiPage('Créer un établissement', `<form data-f="etabnew" id="f-etabnew" class="fi-form pg-stack" novalidate>${body}<div class="pg-btns">${fiBtn('Créer', '', {}, { submit: 1 })}${fiGo('Annuler', JSON.stringify({ v: 'soc', t: 'etabs' }), { c: 'gray' })}</div></form>`, { bc: [['Établissements', { v: 'soc', t: 'etabs' }], ['Créer', null]] });
}
CH.etabnet = ecrit('transition.etab_new', el => {
  const d = PER[S.per].d, N = S.etabNew[d], form = el.form, e = FICHE_SOC[d].sirene.find(x => x.nic === el.value);
  N.nom = form.nom.value; N.code = form.code.value; N.email = form.email.value; N.et = el.value;
  if (e) { N.nic = e.nic; if (!N.nom || N.auto) { N.nom = nomPropose(e); N.code = codePropose(N.nom); N.auto = true; } } else N.nic = '';
  render();
});
F.etabnew = ecrit('transition.etab_new', f => {
  const d = PER[S.per].d, N = S.etabNew[d], nic = N.et && N.et !== 'autre' ? N.et : fval(f, 'nic').replace(/\s/g, ''), nom = fval(f, 'nom');
  if (!N.et) return fiRefuse('Choisissez l’établissement dans la liste du répertoire Sirene.');
  if (!/^\d{5}$/.test(nic)) return fiRefuse('Le NIC compte 5 chiffres.');
  const e = FICHE_SOC[d].sirene.find(x => x.nic === nic);
  if (!e) return fiRefuse('Cet établissement n’est pas actif au répertoire Sirene, ou n’appartient pas à votre SIREN.');
  if (((S.etabx || {})[d] || []).some(m => m.nic === nic)) return fiRefuse('Ce SIRET est déjà celui d’un établissement de votre société.');
  if (!nom) return fiRefuse('Saisissez le nom de l’établissement.');
  const code = (fval(f, 'code') || codePropose(nom)).toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 8);
  if (!code || (ETABS[d] || []).some(m => m[0] === code)) return fiRefuse('Ce code est déjà celui d’un autre établissement de la société.');
  S.etabx = S.etabx || {}; S.etabx[d] = S.etabx[d] || [];
  S.etabx[d].push({ code, nom, nic, adr: e.adr, cp: e.cp, ville: e.ville.charAt(0) + e.ville.slice(1).toLowerCase(), email: fval(f, 'email') });
  delete S.etabNew[d];
  audit(d, 'Opérations', 'Établissement créé', { portee: code, objet: 'Établissement', apres: { nom, code, siret: sirenBrut(d) + nic } });
  appliquerReglagesSoc();
  go({ v: 'soc', t: 'etabs', x: code }); fiNotify('L’établissement ' + esc(nom) + ' est créé.');
});
function pgEtabEdit(d, r) {
  const g = r.x;
  if (!etablissementsDeLaPortee(d).includes(g)) return fi403();
  const f = etabFiche(d, g), ro = MIRV || !peutGererLesEtablissements(d) || f.cede, prop = estProprietaire(), acts = [];
  if (!MIRV && peutGererLesEtablissements(d) && !f.cede) {
    if (!f.ferme) acts.push(fiBtn('Changer de SIRET', 'etabsiret', { g }, { c: 'gray' }));
    acts.push(f.principal ? fiBtn('Ne plus l’indiquer comme établissement principal', 'etabprinc', { g, v: 0 }, { c: 'gray' }) : fiBtn('Indiquer comme établissement principal', 'etabprinc', { g, v: 1 }, { c: 'gray' }));
    acts.push(f.ferme ? fiBtn('Rouvrir l’établissement', 'etabrouvre', { g }, { c: 'success' }) : fiBtn('Fermer l’établissement', 'etabferme', { g }, { c: 'warning' }));
    if (prop) acts.push(fiBtn('Céder l’établissement', 'etabcede', { g }, { c: 'danger' }));
  }
  const body = fiSec('Répertoire Sirene', fx.grid(2, fx.ph('SIRET', esc(f.siret)), fx.ph('Établissement au répertoire Sirene', 'vérifié'), fx.ph('Territoire', esc(f.terr), { help: 'Lu au répertoire Sirene, à la commune de l’établissement, il fixe le taux de TVA proposé et l’heure de l’établissement, et ne change plus.' }), fx.text('nic', 'NIC de l’établissement', { val: f.nic, dis: true, help: 'Les 5 derniers chiffres du SIRET, après le SIREN : il se corrige tant que votre société n’est pas validée, contrôlé au répertoire Sirene.' }),
    fx.text('adr', 'Adresse', { val: f.adr, full: 1, max: 255, dis: ro }), fx.text('comp', 'Complément d’adresse', { val: f.comp || '', full: 1, max: 255, dis: ro }), fx.text('cp', 'Code postal', { val: f.cp, max: 10, dis: ro }), fx.text('ville', 'Ville', { val: f.ville, max: 100, dis: ro }), fx.text('pays', 'Pays', { val: 'FR', req: 1, max: 2, dis: ro })))
    + fiSec('Établissement', fx.grid(2, fx.text('nom', 'Nom de l’établissement', { val: f.nom, req: 1, max: 150, dis: ro }), fx.text('code', 'Code de l’établissement', { val: f.code, dis: true, help: 'Il figure déjà dans les numéros des documents de l’établissement : il ne change plus.' }), fx.text('email', 'Adresse e-mail de l’établissement', { type: 'email', val: f.email, max: 150, dis: ro })));
  return fiPage(esc(f.nom), `<form data-f="etabedit" class="fi-form pg-stack" novalidate>${fx.hid('g', g)}${body}${ro ? '' : `<div class="pg-btns">${fiBtn('Sauvegarder les modifications', '', {}, { submit: 1 })}${fiGo('Annuler', JSON.stringify({ v: 'soc', t: 'etabs' }), { c: 'gray' })}</div>`}</form>`, { sub: esc(etatEtab(f)), bc: [['Établissements', { v: 'soc', t: 'etabs' }], [f.nom, null]], acts: acts.join('') });
}
function majEtab(d, g, o) { S.etabst = S.etabst || {}; S.etabst[d] = S.etabst[d] || {}; S.etabst[d][g] = Object.assign(S.etabst[d][g] || {}, o); }
F.etabedit = ecrit('transition.fiche_soc', f => {
  const d = PER[S.per].d, g = fval(f, 'g'), nom = fval(f, 'nom');
  if (!nom) return fiRefuse('Saisissez le nom de l’établissement.');
  const x = ((S.etabx || {})[d] || []).find(m => m.code === g);
  if (x) Object.assign(x, { nom, adr: fval(f, 'adr'), cp: fval(f, 'cp'), ville: fval(f, 'ville'), email: fval(f, 'email') });
  else { const m = (ETABS_ORIG[d] || []).find(y => y[0] === g); if (m) m[1] = nom; const b = FICHE_SOC[d].etabs[g]; Object.assign(b, { adr: fval(f, 'adr'), comp: fval(f, 'comp'), cp: fval(f, 'cp'), ville: fval(f, 'ville'), email: fval(f, 'email') }); }
  audit(d, 'Opérations', 'Établissement modifié', { portee: g, objet: 'Établissement' }); appliquerReglagesSoc(); render(); fiNotify('Sauvegardé');
});
const motDePasse = () => fx.text('mdp', 'Votre mot de passe', { type: 'password', req: 1 });
A.etabsiret = affichage(ds => fiModal({ f: 'etabsiret', h: 'Changer de SIRET', hid: { g: ds.g }, submit: 'Confirmer', body: `<p class="fi-desc">L’établissement déménage : son nouveau SIRET, du même SIREN, est contrôlé au répertoire Sirene et prend effet aujourd’hui. L’établissement garde ses documents, son stock, son équipe et son historique ; l’ancien SIRET reste réservé et figure toujours sur les documents déjà émis. Un déménagement dans un autre territoire de TVA passe par un nouvel établissement.</p>${fx.text('nic', 'NIC du nouveau SIRET', { req: 1, max: 5, mode: 'numeric' })}${motDePasse()}` }));
F.etabsiret = affichage(f => { const d = PER[S.per].d, nic = fval(f, 'nic'); if (!/^\d{5}$/.test(nic)) return fiRefuse('Le NIC compte 5 chiffres.'); if (!fval(f, 'mdp')) return fiRefuse('Saisissez votre mot de passe.'); if (!FICHE_SOC[d].sirene.some(e => e.nic === nic)) return fiRefuse('Cet établissement n’est pas actif au répertoire Sirene, ou n’appartient pas à votre SIREN.'); return fiRefuse('Cet établissement est libre : dans la maquette, créez plutôt un nouvel établissement avec lui.', 'warning'); });
A.etabprinc = affichage(ds => fiConfirm({ f: 'etabprinc', h: +ds.v ? 'Indiquer comme établissement principal' : 'Ne plus l’indiquer comme établissement principal', icon: 'h-store', hid: { g: ds.g, v: ds.v }, body: +ds.v ? '<p class="fi-desc">Une simple information : l’établissement principal n’a aucun privilège sur vos autres établissements, ni effet sur vos réglages ou vos documents. L’établissement qui l’était ne l’est plus.</p>' : '' }));
F.etabprinc = ecrit('transition.etabst', f => { const d = PER[S.per].d, g = fval(f, 'g'), v = fval(f, 'v') === '1'; if (v) (ETABS[d] || []).forEach(m => majEtab(d, m[0], { principal: false })); majEtab(d, g, { principal: v }); audit(d, 'Opérations', v ? 'Établissement principal indiqué' : 'Établissement principal retiré', { portee: g }); closeModal(); render(); fiNotify(v ? 'L’établissement est indiqué comme établissement principal.' : 'L’établissement n’est plus indiqué comme établissement principal.'); });
A.etabferme = affichage(ds => fiModal({ f: 'etabferme', h: 'Fermer l’établissement', hid: { g: ds.g }, submit: 'Fermer l’établissement', sc: 'warning', body: `<p class="fi-desc">Ses journées de caisse en attente sont clôturées tout de suite, les caisses personnelles encore ouvertes sont fermées automatiquement, et l’établissement passe en lecture seule : plus aucune vente, aucun e-mail aux clients ni ticket Z tant qu’il est fermé. Ses documents, son stock et son équipe restent. Vous pourrez le rouvrir.</p>${fx.radio('motif', 'Motif', [['temporaire', 'Fermé temporairement', 'Travaux, congés, saison : seules ses journées sont clôturées.'], ['cessation', 'Cessation d’activité', 'L’activité de cet établissement s’arrête.']], { req: 1 })}${motDePasse()}` }));
F.etabferme = ecrit('transition.etabst', f => { const d = PER[S.per].d, g = fval(f, 'g'), mo = fval(f, 'motif'); if (!mo) return fiRefuse('Choisissez le motif.'); if (!fval(f, 'mdp')) return fiRefuse('Saisissez votre mot de passe.'); majEtab(d, g, { ferme: mo }); audit(d, 'Opérations', 'Établissement fermé', { portee: g, apres: { motif: mo === 'temporaire' ? 'Fermé temporairement' : 'Cessation d’activité' } }); closeModal(); render(); fiNotify('L’établissement ' + esc(etabLab(d, g)) + ' est fermé.'); });
A.etabrouvre = affichage(ds => fiModal({ f: 'etabrouvre', h: 'Rouvrir l’établissement', hid: { g: ds.g }, submit: 'Rouvrir l’établissement', sc: 'success', body: `<p class="fi-desc">Son établissement est contrôlé au répertoire Sirene. Sa caisse reprend au premier jour non clôturé, avec le même registre, les mêmes séries et les mêmes grands totaux ; aucun ticket Z n’est produit pour ses jours de fermeture. Une suspension décidée par l’éditeur reste en place.</p>${motDePasse()}` }));
F.etabrouvre = ecrit('transition.etabst', f => { const d = PER[S.per].d, g = fval(f, 'g'); if (!fval(f, 'mdp')) return fiRefuse('Saisissez votre mot de passe.'); majEtab(d, g, { ferme: null }); audit(d, 'Opérations', 'Établissement rouvert', { portee: g }); closeModal(); render(); fiNotify('L’établissement ' + esc(etabLab(d, g)) + ' est rouvert.'); });
A.etabcede = affichage(ds => { const d = PER[S.per].d, f = etabFiche(d, ds.g); fiModal({ f: 'etabcede', h: 'Céder l’établissement', hid: { g: ds.g }, submit: 'Céder l’établissement', sc: 'danger', body: `<p class="fi-desc">${f.ferme ? 'La cession est définitive : l’établissement, déjà fermé, ne se rouvrira plus, et il n’est ni rouvert ni recontrôlé au répertoire Sirene pour être cédé.' : 'La cession est définitive : l’établissement est fermé et ne se rouvrira pas. Ses journées en attente sont clôturées.'}</p>${fx.text('nom', 'Retapez le nom de l’établissement : ' + esc(f.nom), { req: 1 })}${motDePasse()}` }); });
F.etabcede = ecrit('transition.etabst', f => { const d = PER[S.per].d, g = fval(f, 'g'), nom = etabFiche(d, g).nom; if (fval(f, 'nom') !== nom) return fiRefuse('Le nom retapé n’est pas celui de l’établissement.'); if (!fval(f, 'mdp')) return fiRefuse('Saisissez votre mot de passe.'); majEtab(d, g, { ferme: 'cession', cede: true }); audit(d, 'Opérations', 'Établissement cédé', { portee: g }); notify(S.per, 'Cession de ' + nom + ' : la valeur HT de son stock sorti au coût moyen est de ' + enEuros(tirage(d + g + 'stock', 1800000, 6400000)) + '.', { v: 'soc', t: 'etabs', x: g }); closeModal(); render(); fiNotify('L’établissement ' + esc(nom) + ' est cédé : la valeur de son stock sorti vous est remise dans vos notifications.'); });

/* ------------------------------------------------------------------ Journal d'audit (JournalAuditResource, AfficheLeJournalDAudit) */
const ORIGINES_AUDIT = { membre: 'Une personne', editeur: 'L’éditeur', systeme: 'Le système', autre_societe: 'L’autre société', client: 'Un client, par son lien' };
const CAT_AUDIT = { 'Opérations': 'info', 'Accès': 'warning', 'Vérification': 'success' };
function auditDeDepart(d) {
  const dir = PER[DOS[d].dir].n, g = (ETABS_ORIG[d][0] || [])[0], A0 = [
    ['2027-12-01T17:30', 'Accès', 'Responsable nommé', g, 'L. Fontaine', 'membre'],
    ['2027-11-30T19:12', 'Opérations', 'Charge déposée', 'societe', dir, 'membre'],
    ['2027-11-29T10:05', 'Opérations', 'Charge renvoyée au client', 'societe', 'Paul R. (' + NOM_CABINET + ')', 'autre_societe'],
    ['2027-11-16T10:02', 'Opérations', 'Charges validées', 'societe', 'Paul R. (' + NOM_CABINET + ')', 'autre_societe'],
    ['2027-11-03T09:00', 'Opérations', 'Clôture mensuelle du registre', g, 'Le système', 'systeme'],
    ['2027-10-21T11:40', 'Opérations', 'Crédit de TVA d’une déclaration vérifié', 'societe', 'Paul R. (' + NOM_CABINET + ')', 'autre_societe'],
    ['2027-10-04T18:40', 'Opérations', 'Crédit de TVA d’une déclaration indiqué', 'societe', dir, 'membre'],
    ['2027-06-30T19:05', 'Accès', 'Compte retiré de la société', g, dir, 'membre'],
    [S.L[d] && S.L[d].since ? S.L[d].since + 'T10:00' : '2027-01-05T10:00', 'Accès', 'Lien avec un cabinet accepté', 'societe', dir, 'membre'],
    [FICHE_SOC[d].valide + 'T09:12', 'Vérification', 'Code du courrier recommandé saisi : société validée', 'societe', dir, 'membre'],
  ];
  return A0.filter(x => x[0] <= stamp()).map(([at, cat, action, portee, by, orig], i) => ({ id: 'a0' + i, at, cat, action, portee, by, orig }));
}
function entreesAudit(d) {
  const L = ((S.aud || {})[d] || []).concat(auditDeDepart(d));
  S.log.filter(x => x.d === d && x.at >= '2027-11-01').forEach((x, i) => { const p = PER[x.by]; if (p) L.push({ id: 'lg' + i, at: x.at, cat: 'Opérations', action: ucf(x.tx), portee: 'societe', by: p.sp === 'cab' ? p.n + ' (' + NOM_CABINET + ')' : p.n, orig: p.sp === 'cab' ? 'autre_societe' : 'membre' }); });
  return L.sort((a, b) => b.at.localeCompare(a.at)).map((x, i, all) => Object.assign({ seq: all.length - i }, x));
}
const porteeAudit = (d, p) => p === 'societe' ? 'La société (hors établissement)' : etabLab(d, p);
function pgAudit(d) {
  S.audf = S.audf || {}; const f = S.audf[d] || {}, all = entreesAudit(d);
  const rows = all.filter(x => (!f.cat || x.cat === f.cat) && (!f.portee || x.portee === f.portee) && (!f.orig || x.orig === f.orig));
  const filtres = `<div class="pg-filtres pg-mb"><label><span>Catégorie</span><span class="fi-in"><select data-c="audfc"><option value="">Toutes</option>${Object.keys(CAT_AUDIT).map(k => `<option${f.cat === k ? ' selected' : ''}>${k}</option>`).join('')}</select></span></label><label><span>Établissement</span><span class="fi-in"><select data-c="audfp"><option value="">Tous</option><option value="societe"${f.portee === 'societe' ? ' selected' : ''}>La société (hors établissement)</option>${(ETABS[d] || []).map(m => `<option value="${m[0]}"${f.portee === m[0] ? ' selected' : ''}>${esc(m[1])}</option>`).join('')}</select></span></label><label><span>Origine</span><span class="fi-in"><select data-c="audfo"><option value="">Toutes</option>${Object.entries(ORIGINES_AUDIT).map(([k, l]) => `<option value="${k}"${f.orig === k ? ' selected' : ''}>${l}</option>`).join('')}</select></span></label></div>`;
  return fiPage('Journal d’audit', filtres + fiTable({ id: 'journal-audit', search: 1, per: 25, cols: [{ h: 'Date (heure de Paris)', k: x => fd(x.at) + ' ' + x.at.slice(11, 16) }, { h: 'Catégorie', k: x => fiBadge(x.cat, CAT_AUDIT[x.cat]) }, { h: 'Action', k: x => esc(x.action), s: x => x.action }, { h: 'Établissement', k: x => esc(porteeAudit(d, x.portee)) }, { h: 'Auteur', k: x => esc(x.by), s: x => x.by }], rows, ra: x => fiLink('Afficher', 'go', { r: JSON.stringify({ v: 'soc', t: 'audit', x: x.id }) }, { icon: 'eye' }), empty: 'Aucune entrée', eicon: 'clipboard' }));
}
['audfc:cat', 'audfp:portee', 'audfo:orig'].forEach(s => { const [k, champ] = s.split(':'); CH[k] = affichage(el => { const d = PER[S.per].d; S.audf = S.audf || {}; S.audf[d] = Object.assign(S.audf[d] || {}, { [champ]: el.value }); render(); }); });
const valeursLisibles = o => o && Object.keys(o).length ? `<dl class="pg-vals">${Object.entries(o).map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(typeof v === 'object' ? JSON.stringify(v) : String(v))}</dd>`).join('')}</dl>` : '<span class="ph">Aucune</span>';
function pgAuditView(d, r) {
  const x = entreesAudit(d).find(y => y.id === r.x);
  if (!x) return fiPage('Entrée du journal d’audit', fiSec('', '<p>Cette entrée n’existe pas.</p>'));
  const emp = Array.from({ length: 64 }, (_, i) => '0123456789abcdef'[tirage(x.id + x.at + i, 0, 15)]).join('');
  const h = fiSec('Entrée', fiIl([['Date (heure de Paris)', fd(x.at) + ' ' + x.at.slice(11, 16)], ['Catégorie', fiBadge(x.cat, CAT_AUDIT[x.cat])], ['Action', esc(x.action)], ['Établissement', esc(porteeAudit(d, x.portee))], ['Auteur', esc(x.by)], ['Origine', ORIGINES_AUDIT[x.orig]], ['Objet', x.objet ? esc(x.objet) : null, 'Aucun']], 2))
    + (x.avant || x.apres ? fiSec('Valeurs', fiIl([['Avant', valeursLisibles(x.avant)], ['Après', valeursLisibles(x.apres)]], 2)) : '')
    + fiSec('Trace technique', fiIl([['Adresse IP', x.orig === 'membre' ? '203.0.113.' + tirage(x.id, 2, 250) : null, 'Aucune (traitement automatique, procédure de l’éditeur, ou trace effacée)'], ['Navigateur', x.orig === 'membre' ? 'Firefox 147 · Windows' : null, 'Aucun (traitement automatique, procédure de l’éditeur, ou trace effacée)']], 2), { d: 'Hors de l’empreinte de l’entrée, effacée 12 mois après elle.' })
    + fiSec('Chaîne et conservation', fiIl([['Place dans sa chaîne', String(x.seq)], ['Conservée jusqu’au', fd(addDays(x.at.slice(0, 10), 6 * 365 + 1))], ['Empreinte', `<code class="pg-code">${emp}</code>`]], 2));
  return fiPage('Entrée du journal d’audit', h, { bc: [['Journal d’audit', { v: 'soc', t: 'audit' }], ['Afficher', null]] });
}
