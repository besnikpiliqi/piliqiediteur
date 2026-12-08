'use strict';
/* ==================================================================
   LIVRE DE POLICE (registre des objets mobiliers) — écran proposé
   Les règles (code pénal, art. 321-7, 321-8 et R. 321-1 à R. 321-12) :
   - la société qui rachète des objets d'occasion à des particuliers fait
     d'abord une déclaration préalable à la préfecture de son établissement
     principal ; elle garde le récépissé ;
   - elle tient UN livre PAR établissement ouvert au public, jour par jour,
     au moment du rachat ; chaque ligne a un numéro d'ordre, reporté sur l'objet ;
   - tenu dans un logiciel, le livre doit garantir l'intégrité et l'intangibilité
     des données : une ligne ne se modifie pas, une correction s'ajoute en mention datée ;
   - tenu dans un logiciel, chaque ligne se conserve dix ans après son inscription
     (un livre papier : cinq ans après sa clôture) ; présenté à toute réquisition des autorités.
   Dans PILIQI : la société ouvre et clôt les livres ; l’établissement inscrit les rachats
   (le responsable, ou un vendeur que la société autorise) ; le cabinet contrôle et
   demande, il n'écrit jamais dans le livre.
   ================================================================== */

/* ------------------------------------------------------------------ les données de départ */
/* Mobile Express : un livre par établissement, donc une numérotation par établissement */
(function () {
  const L = SEED.LPX['0641'] || [], R = SEED.REG['0641'] || [], map = {}, base = { PAR: 41, MTR: 77, VIN: 29 };
  for (const g of Object.keys(base)) L.filter(y => y.mg === g).sort((a, b) => (a.dt + a.h).localeCompare(b.dt + b.h)).forEach((y, i) => { const n = g + '-' + String(base[g] + i).padStart(3, '0'); map[y.n] = n; y.n = n; });
  for (const o of R) if (o.lp && map[o.lp]) { o.lp = map[o.lp]; o.ref = 'LP ' + o.lp; }
  for (const y of SEED.LPX['0633'] || []) y.mg = y.mg || 'LYN';
  for (const y of SEED.LPX['0655'] || []) y.mg = y.mg || 'NTE';
  const mtr = L.filter(y => y.mg === 'MTR').sort((a, b) => (a.dt + a.h).localeCompare(b.dt + b.h)).pop();
  if (mtr) mtr.sig = 0;
  for (const d of Object.keys(SEED.LPX)) for (const y of SEED.LPX[d]) if (y.sig && !y.bon) y.bon = { f: 'bon-rachat-' + y.n + (y.n.charCodeAt(y.n.length - 1) % 3 ? '.pdf' : '.jpg'), at: y.dt + 'T' + y.h, by: '' };
})();
/* la déclaration préalable : une par société, à la préfecture de l'établissement principal */
const DECL_PREALABLE0 = {
  '0633': { num: '69-2027-00418', dt: '2027-01-04', pref: 'Préfecture du Rhône', piece: { f: 'recepisse-declaration-69-2027-00418.pdf', at: '2027-01-08T09:12', by: 'N. Lebrun' } },
  '0641': { num: 'PP-2027-01173', dt: '2027-01-03', pref: 'Préfecture de police de Paris', piece: { f: 'recepisse-PP-2027-01173.jpg', at: '2027-01-05T10:40', by: 'S. Haddad' } },
  '0655': { num: '44-2027-00262', dt: '2027-01-26', pref: 'Préfecture de la Loire-Atlantique' },
};
/* les livres tenus dans PILIQI ; l'ancien livre papier, clos la veille, reste conservé cinq ans */
const LIVRES0 = {
  '0633': [{ mg: 'LYN', ouv: '2027-01-08', papier: '2027-01-07', papLieu: 'À l’établissement, armoire fermée du bureau', by: 'N. Lebrun' }],
  '0641': [{ mg: 'PAR', ouv: '2027-01-05', papier: '2027-01-04', papLieu: 'Au siège, archives', by: 'S. Haddad' }, { mg: 'MTR', ouv: '2027-01-05', papier: '2027-01-04', papLieu: 'À l’établissement, coffre de la réserve', by: 'S. Haddad' }, { mg: 'VIN', ouv: '2027-01-05', papier: '2027-01-04', papLieu: 'À l’établissement, armoire fermée du bureau', by: 'S. Haddad' }],
  '0655': [{ mg: 'NTE', ouv: '2027-02-01', papier: '2027-01-31', papLieu: 'À l’établissement, bureau du responsable', by: 'J. Masson' }],
};
/* les vendeurs que la société autorise à inscrire un rachat */
const RACHAT_AUTORISE0 = { '0641': { tgirard: 1 } };

const plusAns = (dt, n) => (+dt.slice(0, 4) + n) + dt.slice(4);
/* tenu dans un logiciel, chaque ligne se garde dix ans après son inscription : le livre se garde jusqu'à dix ans après la dernière */
const finConservation = (d, mg) => { const L = livreDe(d, mg), ds = lignesDu(d, mg).map(y => y.dt).filter(Boolean).sort(); return plusAns(ds.length ? ds[ds.length - 1] : (L && (L.clos || L.ouv)) || TODAY, 10); };
const rachete = d => ['tel', 'occ'].includes((DOS[d] || {}).shop);
const declDe = d => { S.decl = S.decl || {}; if (S.decl[d] === undefined) S.decl[d] = DECL_PREALABLE0[d] ? clone(DECL_PREALABLE0[d]) : null; return S.decl[d]; };
const livresDe = d => { S.livres = S.livres || {}; if (!S.livres[d]) S.livres[d] = clone(LIVRES0[d] || []).map(l => Object.assign({ st: 'ouvert' }, l)); return S.livres[d]; };
const livreDe = (d, mg) => livresDe(d).find(l => l.mg === mg);
const autorisesDe = d => { S.rachatOk = S.rachatOk || {}; if (!S.rachatOk[d]) S.rachatOk[d] = clone(RACHAT_AUTORISE0[d] || {}); return S.rachatOk[d]; };
function etablissementsDe(d) {
  const ex = ((S && S.etabx && S.etabx[d]) || []).map(m => [m.code, m.nom, m.ville]);
  return [...(ETABS[d] || []), ...ex.filter(m => !(ETABS[d] || []).some(x => x[0] === m[0]))];
}
const libEtab = (d, g) => { const m = etablissementsDe(d).find(x => x[0] === g); return m ? m[1] : g; };
const lignesDu = (d, mg) => ((S.lpx || {})[d] || []).filter(y => (y.mg || (etablissementsDe(d)[0] || [])[0]) === mg).sort((a, b) => a.n.localeCompare(b.n, 'fr', { numeric: true }));
function prochainNumero(d, mg) {
  const L = lignesDu(d, mg);
  if (!L.length) return mg + '-001';
  const m = L[L.length - 1].n.match(/^(.*?)(\d+)$/);
  return m[1] + String(+m[2] + 1).padStart(m[2].length, '0');
}

/* ------------------------------------------------------------------ les droits */
const socDe = d => isSoc() && !MIRV && scope().d === d;
/* ouvrir un livre : le propriétaire et les administrateurs de toute la société ; le clore : le propriétaire */
const ouvreLesLivres = d => socDe(d) && scope().stock === 'all';
const clotLesLivres = d => socDe(d) && scope().role === 'prop';
const vendeurAutorise = d => socDe(d) && scope().role === 'vend' && !!autorisesDe(d)[S.per];
function inscritDansLeLivre(d, mg) {
  if (!socDe(d)) return false;
  const sc = scope(), dansSonEtablissement = !sc.mgs || sc.mgs.includes(mg);
  if (sc.stock === 'all') return true;
  if (sc.stock === 'etab') return dansSonEtablissement;
  return vendeurAutorise(d) && dansSonEtablissement;
}

/* ------------------------------------------------------------------ l'écran : un livre par établissement */
function lpView(d, lp, mode, mir, multi, seul) {
  const cab = mode === 'cab', sc = scope();
  const vus = etablissementsDe(d).filter(m => seul ? m[0] === seul : cab || mir || inEtab(d, m[0], mode));
  S.lpSel = S.lpSel || {};
  const avecLivre = vus.filter(m => livreDe(d, m[0]));
  let sel = S.lpSel[d] && vus.some(m => m[0] === S.lpSel[d]) ? S.lpSel[d] : ((avecLivre[0] || vus[0]) || [])[0];
  const decl = declDe(d);
  let h = '';
  /* la liste des livres : un bouton par établissement */
  if (!seul) h += `<div class="lpb" role="group" aria-label="Livres de police">${vus.map(([g, lab]) => {
    const L = livreDe(d, g), n = L ? lignesDu(d, g).length : 0;
    const etat = !L ? 'Pas de livre' : L.st === 'clos' ? 'Clos le ' + fd(L.clos) : plural(n, 'ligne');
    return `<button type="button" class="lpb-i${g === sel ? ' on' : ''}${!L ? ' vide' : ''}" data-a="lpsel" data-d="${d}" data-g="${g}" aria-pressed="${g === sel}">${ic('book', 18)}<span><b>${esc(lab)}</b><small>${esc(etat)}</small></span></button>`;
  }).join('')}${!cab && !mir && ouvreLesLivres(d) && etablissementsDe(d).some(m => !livreDe(d, m[0])) ? btn(ic('plus', 16) + 'Ouvrir un livre', 'lpouvrir', { d }, 'q s') : ''}</div>`;
  const L = sel ? livreDe(d, sel) : null;
  if (!L) {
    return h + card('Pas de livre de police pour ' + esc(libEtab(d, sel)), `<p class="muted">Cet établissement ne rachète pas encore d’objets à des particuliers. Avant le premier rachat, la société ouvre son livre de police${decl ? '' : ', après la déclaration préalable à la préfecture'}.</p>`
      + (!cab && !mir && ouvreLesLivres(d) ? `<div class="acts">${btn(ic('plus', 16) + 'Ouvrir le livre de cet établissement', 'lpouvrir', { d, g: sel }, 'p')}</div>` : `<p class="muted small">${cab ? 'Seule la société ouvre un livre de police : le cabinet ne fait que le contrôler.' : 'Le propriétaire ou un administrateur de toute la société ouvre le livre.'}</p>`)) + reglesDuLivre(cab);
  }
  const lignes = lignesDu(d, sel), noid = lignes.filter(sansPieceLp);
  const peut = !cab && !mir && L.st === 'ouvert' && inscritDansLeLivre(d, sel);
  /* l'en-tête du livre choisi */
  const acts = [peut ? btn(ic('plus', 16) + 'Nouveau rachat', 'lpnew', { d, g: sel }, 'p') : '', btn(hi('doc-text', 16) + 'Présenter le livre', 'lppres', { d, g: sel }, 'q'), !cab && !mir && L.st === 'ouvert' && clotLesLivres(d) ? btn('Clore', 'lpclore', { d, g: sel }, 'q') : ''].join('');
  h += `<div class="lph" data-livre="${sel}"><div><h3>${ic('book', 20)} Livre de police · ${esc(libEtab(d, sel))}</h3>${faitsDuLivre(d, sel, L, cab, mir)}</div><div class="acts">${acts}</div></div>`;
  if (noid.length) h += callout('bad', plural(noid.length, 'rachat') + ' sans pièce d’identité', 'La pièce d’identité du vendeur est obligatoire pour tout objet acheté à un particulier (art. R. 321-3 du code pénal).' + (cab ? ' La société a été sollicitée.' : ' Ajoutez-la en mention datée : la ligne d’origine reste visible.'));
  if (!cab && !mir && ouvreLesLivres(d)) h += vendeursAutorisesHtml(d, sel);
  const canFix = !cab && (mir || inscritDansLeLivre(d, sel));
  const ctl = y => {
    if (sansPieceLp(y)) return canFix ? btn('Compléter', 'lpid', { d, n: y.n }, 'p s') : chip('Pièce manquante', 'bad s');
    if (y.chk) return `<span title="Contrôlé par le cabinet">${stIcon('ok')}<span class="sr">Contrôlé</span></span>`;
    return cab && can('prod') ? btn('Marquer contrôlé', 'lpchk', { d, n: y.n }, 'q s') : chip('À contrôler', 'warn s');
  };
  const PAY = { esp: 'Espèces', vir: 'Virement', chq: 'Chèque' };
  const cols = [
    { h: 'N° d’ordre', c: 'lp-nc', k: y => `<button type="button" class="lk mono lp-nlk" data-a="lpfiche" data-d="${d}" data-n="${esc(y.n)}" title="Voir la fiche du rachat">${esc(y.n)}</button>` },
    { h: 'Date', k: y => fds(y.dt) + `<small class="blk muted">${esc(y.h || '')}</small>` },
    { h: 'Objet', k: y => `<b>${esc(y.obj)}</b>${horsService(d, y)}<small class="blk muted">${[y.imei ? 'IMEI ' + esc(y.imei) : y.sn ? 'N° de série ' + esc(y.sn) : '', esc(y.etat || ''), esc(y.prov || '')].filter(Boolean).join(' · ')}</small>${y.lot ? `<small class="blk lp-lot">${hi('cube', 12)} Lot de ${y.lot.nb} objets · n° ${esc(y.lot.de)} à ${esc(y.lot.a)} · ${eur(y.lot.total)} payés en une fois</small>` : ''}${actionsObjet(d, y, canFix && !mir)}` },
    { h: 'Prix', c: 'num', k: y => eur(y.prix) + (y.lot ? '<small class="blk muted">part du lot</small>' : '') },
    { h: 'Paiement et bon', k: y => (PAY[y.pay] || esc(y.pay || '')) + celluleBon(d, y, canFix && !mir) },
    { h: 'Vendeur', k: y => y.v.pro ? vendeurProHtml(y) : vendeurPartHtml(y) },
    { h: 'Pièce d’identité ou facture', k: y => (y.v.pro ? factureHtml(d, y) : y.v.pid ? celluleDeLaPiece(d, y) : chip('Manquante', 'bad s')) + (y.compl || []).filter(m => !/bon de rachat|numéro ajouté|photo|pièce d’identité ajoutée/.test(m.tx)).map(m => `<small class="blk lp-mention">${ic('pen', 12)} Mention du ${fd(m.at.slice(0, 10))} par ${esc(m.by)} : ${esc(m.tx)}</small>`).join('') },
    { h: 'Contrôle', k: ctl },
    { h: 'Fiche', c: 'lp-fic', k: y => `<button type="button" class="cx-ib lp-fib" data-a="lpfiche" data-d="${d}" data-n="${esc(y.n)}" title="Voir et imprimer la fiche du rachat" aria-label="Fiche du rachat n° ${esc(y.n)}">${hi('eye', 18)}</button>` },
  ];
  h += filtresDuLivre(d, sel, lignes);
  const clairLp = clair('Chaque ligne est inscrite au moment du rachat et ne se modifie plus : une correction s’ajoute en mention datée. Le numéro d’ordre est reporté sur l’objet. Le cabinet rapproche chaque mois le livre du registre des objets et des achats comptabilisés.');
  lpTableauCourant = () => tableauDesRachats(d, sel, lignes, cols, clairLp);
  h += `<div id="lp-rachats">${lpTableauCourant()}</div>`;
  return h + reglesDuLivre(cab);
}
function vendeursAutorisesHtml(d, g) {
  const V = Object.entries(PER).filter(([k, p]) => p.sp === 'soc' && p.d === d && p.role === 'vend' && (!p.mgs || p.mgs.includes(g)));
  if (!V.length) return '';
  const A_ = autorisesDe(d);
  return `<div class="lpv" data-vendeurs-autorises><span class="muted small">Vendeurs de cet établissement qui inscrivent un rachat :</span>${V.map(([k, p]) => `<label class="lpv-i"><input type="checkbox" data-c="lpvend" data-d="${d}" data-p="${k}"${A_[k] ? ' checked' : ''}> ${esc(p.n)}</label>`).join('')}<span class="muted small">Le responsable de l’établissement inscrit toujours les rachats de son établissement.</span></div>`;
}
function reglesDuLivre(cab) {
  return `<details class="lpr"><summary>${ic('info', 16)} Qui fait quoi, selon la loi</summary><ul>
    <li><b>La société</b> déclare l’activité à la préfecture de son établissement principal avant le premier rachat, puis ouvre <b>un livre par établissement</b> ouvert au public.</li>
    <li><b>L’établissement</b> inscrit chaque rachat le jour même, au moment où il a lieu : identité, qualité (particulier ou professionnel) et domicile du vendeur, nature, numéro, date et autorité de sa pièce d’identité, description et état de l’objet avec son IMEI ou son numéro de série (un appareil hors service, acheté en l’état, peut ne pas en avoir de lisible : il s’ajoute plus tard en mention datée), prix et mode de règlement. Le numéro d’ordre est reporté sur l’objet.</li>
    <li><b>Le cabinet</b> contrôle le livre et demande les corrections ; il n’y écrit jamais : il n’a pas vu le vendeur ni sa pièce.</li>
    <li><b>Un professionnel</b> qui vend à l’établissement le fait avec sa facture : on la lie à la facture d’achat déjà saisie, ou on la joint. Elle remplace la pièce d’identité et le bon de rachat ; sa TVA dit si l’objet se revend sur la marge ou en TVA normale.</li>
    <li><b>Le bon de rachat</b> reprend la ligne (vendeur, pièce d’identité, objets, prix et mode de règlement) ; le vendeur y certifie être propriétaire des objets et le signe. Sa photo ou son PDF est joint à la ligne : c’est la preuve de l’achat à un particulier. S’il manque, il se joint plus tard en mention datée.</li>
    <li><b>Une ligne ne se modifie pas</b> : tenu dans un logiciel, le livre garantit l’intégrité des données ; une correction s’ajoute en mention datée.</li>
    <li><b>Les autorités</b> (police, gendarmerie) peuvent demander le livre à tout moment. Tenu dans un logiciel, chaque ligne est conservée dix ans après son inscription (un livre papier : cinq ans après sa clôture).</li>
    <li>Ne pas tenir le livre est puni de six mois d’emprisonnement et de 30 000 € d’amende (art. 321-7 du code pénal).</li>
  </ul></details>`;
}
/* le livre seul, pour un vendeur autorisé (il ne voit pas le registre des objets ni les marges) */
function pgLivreSeul(d, r) {
  return pageHead('Livre de police', 'Inscrivez chaque rachat à un particulier au moment où il a lieu.') + lpView(d, (S.lpx || {})[d] || [], 'soc', false, false);
}

/* ------------------------------------------------------------------ les gestes */
A.lpsel = affichage(ds => { S.lpSel = S.lpSel || {}; S.lpSel[ds.d] = ds.g; render(); });
CH.lpvend = ecrit('transition.rachat_ok', el => {
  const d = el.dataset.d; if (!ouvreLesLivres(d)) return;
  const A_ = autorisesDe(d), p = el.dataset.p;
  if (el.checked) A_[p] = 1; else delete A_[p];
  logA(d, (el.checked ? 'a autorisé ' : 'a retiré à ') + PER[p].n + (el.checked ? ' à inscrire' : ' le droit d’inscrire') + ' les rachats au livre de police');
  toast(el.checked ? PER[p].n + ' peut inscrire les rachats de son établissement' : PER[p].n + ' n’inscrit plus de rachats', 'ok'); render();
});
const PIECES = ['Carte nationale d’identité', 'Passeport', 'Titre de séjour', 'Permis de conduire'];
A.lpnew = ecrit('transition.lpx', ds => {
  const d = ds.d, g = ds.g, L = livreDe(d, g);
  if (!L || L.st !== 'ouvert' || !inscritDansLeLivre(d, g)) return toast('Vous n’inscrivez pas de rachat dans ce livre.', 'warn');
  const n = prochainNumero(d, g);
  openModal('Nouveau rachat · ' + esc(libEtab(d, g)), `<form data-f="lpnew" id="f-lpnew" class="stack" novalidate><input type="hidden" name="d" value="${d}"><input type="hidden" name="g" value="${g}">
    <p class="lp-num" data-lp-base="${esc(n)}">${ic('book', 16)} <span class="lp-nums">Numéro d’ordre <b class="mono">${esc(n)}</b></span> · ${fd(TODAY)} à ${clock()} <span class="muted small lp-rep">(à reporter sur l’objet)</span></p>
    <fieldset class="lpf"><legend>Le vendeur</legend>
      ${choixVendeur()}
      <div data-lp-part class="lpf-in"><div class="fgrid"><label class="fl"><span>Nom</span><input name="nom" required autocomplete="off"></label><label class="fl"><span>Prénoms</span><input name="pre" required autocomplete="off"></label></div>
      <label class="fl"><span>Domicile</span><input name="dom" required placeholder="Numéro, rue, code postal, ville"></label></div>
      ${blocPro(d, g)}
    </fieldset>
    <fieldset class="lpf" data-lp-part><legend>Sa pièce d’identité</legend>
      <div class="fgrid"><label class="fl"><span>Nature</span><select name="nat">${PIECES.map(x => `<option>${x}</option>`).join('')}</select></label><label class="fl"><span>Numéro</span><input name="num" required></label></div>
      <div class="fgrid"><label class="fl sm"><span>Délivrée le</span><input type="date" name="pdt" required max="${TODAY}"></label><label class="fl"><span>Par</span><input name="aut" required placeholder="Préfecture, mairie, consulat…"></label></div>
      ${champCopiePid(false)}
    </fieldset>
    <fieldset class="lpf"><legend>Les objets rachetés</legend>
      <div class="lp-objets" data-lp-objets>${lpObjetHtml(1, n)}</div>
      <div class="lp-lotbar"><button type="button" class="b q s" data-a="lpobjadd">${ic('plus', 14)}Ajouter un objet au lot</button><span class="muted small lp-lotaide">Un vendeur vous cède plusieurs objets en une fois : chacun a sa ligne, son numéro d’ordre et sa part du prix.</span></div>
      <label class="fl"><span>Provenance déclarée par le vendeur</span><input name="prov" placeholder="Achat neuf avec facture, cadeau…"></label>
    </fieldset>
    <fieldset class="lpf"><legend>Le prix</legend>
      <div class="fgrid"><label class="fl sm"><span class="lp-prixlab">Prix d’achat (€)</span><input name="prix" required inputmode="decimal" placeholder="0,00" data-i="lppo"></label><label class="fl"><span>Mode de règlement</span><select name="pay"><option value="vir">Virement</option><option value="chq">Chèque</option><option value="esp">Espèces (1 000 € au plus)</option></select><small class="lp-aide">Au-delà de 1 000 €, tout le prix se paie par virement ou chèque, sans aucune partie en espèces (code monétaire et financier, art. L. 112-6 et D. 112-3).</small></label></div>
      <p class="lp-reste" data-lp-reste hidden></p>
      <div class="lp-bon" data-lp-bon data-lp-part>
        <div class="lp-bon-l"><label class="fi-chk"><input type="checkbox" name="sig" value="1" checked data-c="lpsig"> Le vendeur a signé le bon de rachat</label>${bulleInfo(AIDE_BON, 'le bon de rachat')}<button type="button" class="b q s lp-bon-imp" data-a="lpbonvoir" aria-expanded="false">${hi('doc-text', 16)}Voir et imprimer le bon</button></div>
        <div class="lp-bonv" data-lp-bonv hidden></div>
        <div class="lp-bon-pj" data-lp-bonpj><span class="lb">Bon signé <i class="req" aria-hidden="true">*</i></span>${champBon()}</div>
        <p class="lp-bon-sans" data-lp-bonsans hidden>${ic('warn', 14)} Sans bon signé, la ligne portera « Bon manquant » jusqu’à ce qu’on le joigne.</p>
      </div>
    </fieldset>
    <p class="muted small">${ic('shield', 14)} La ligne ne se modifie plus une fois inscrite. Données personnelles : visibles par la société et son cabinet, conservées dix ans après l’inscription, puis effacées.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lpnew">${ic('check', 16)}Inscrire le rachat</button>`, 'wide');
});
/* ------------------------------------------------------------------ un rachat en lot : plusieurs objets, un vendeur, un prix payé en une fois */
const numeroPlus = (n, k) => { const m = String(n).match(/^(.*?)(\d+)$/); return m ? m[1] + String(+m[2] + k).padStart(m[2].length, '0') : n + '-' + (k + 1); };
const lpObjetHtml = (i, num) => `<div class="lp-o" data-o="${i}"><div class="lp-oh"><b>Objet ${i}</b><span class="mono lp-on">${esc(num)}</span>${i > 1 ? `<button type="button" class="lk lp-odel" data-a="lpobjdel" aria-label="Retirer l’objet ${i}">${ic('x', 14)}Retirer</button>` : ''}</div>
  <label class="fl"><span>Nature et description</span><input name="obj" required placeholder="Smartphone, marque, modèle, capacité, couleur"></label>
  <div class="fgrid"><label class="fl lp-ser"><span>IMEI ou numéro de série<em class="lp-fac" hidden> · facultatif (hors service)</em></span><input name="ser" required inputmode="numeric" placeholder="15 chiffres pour un IMEI"></label><label class="fl sm lp-po"><span>Sa part du prix (€)</span><input name="po" inputmode="decimal" placeholder="0,00" data-i="lppo"></label></div>
  <div class="fl lp-etat"><span class="lp-etat-l">État${bulleInfo(AIDE_ETAT, 'l’état')}</span>
    <div class="lp-chips" role="group" aria-label="État général (un seul choix)">${ETATS_GEN.map(e => caseEtat(e, 1)).join('')}</div>
    <div class="lp-chips" role="group" aria-label="Défauts (plusieurs choix)">${ETATS_DEF.map(e => caseEtat(e, 0)).join('')}</div>
    <input name="etat" placeholder="Précisions : rayure sur un coin, tiroir SIM absent…" aria-label="Précisions sur l’état"><input type="hidden" name="etg" value=""><input type="hidden" name="hs" value="0"></div>
  ${champPhotos()}</div>`;
/* un montant saisi en centimes ; vide ou illisible : NaN (centimes() de app-real.js rend null pour un champ vide) */
const centimesLp = t => { const c = centimes(t); return c == null ? NaN : c; };
function lpRenum(form) {
  const base = form.querySelector('[data-lp-base]').dataset.lpBase, O = [...form.querySelectorAll('.lp-o')], nb = O.length;
  O.forEach((o, i) => { o.dataset.o = i + 1; o.querySelector('.lp-oh b').textContent = 'Objet ' + (i + 1); o.querySelector('.lp-on').textContent = numeroPlus(base, i); const del = o.querySelector('.lp-odel'); if (del) del.setAttribute('aria-label', 'Retirer l’objet ' + (i + 1)); });
  form.querySelector('.lp-nums').innerHTML = nb > 1 ? `Lot de ${nb} objets · numéros d’ordre <b class="mono">${esc(base)}</b> à <b class="mono">${esc(numeroPlus(base, nb - 1))}</b>` : `Numéro d’ordre <b class="mono">${esc(base)}</b>`;
  form.querySelector('.lp-rep').textContent = nb > 1 ? '(chaque numéro sur son objet)' : '(à reporter sur l’objet)';
  form.querySelector('.lp-prixlab').textContent = nb > 1 ? 'Prix total du lot (€)' : 'Prix d’achat (€)';
  form.classList.toggle('lp-enlot', nb > 1);
  lpReste(form);
  form.dispatchEvent(new Event('input'));
}
function lpReste(form) {
  const out = form.querySelector('[data-lp-reste]'), O = form.querySelectorAll('.lp-o');
  if (O.length < 2) { out.hidden = true; return; }
  const tot = centimesLp(form.querySelector('[name="prix"]').value), parts = [...form.querySelectorAll('[name="po"]')].map(x => centimesLp(x.value)).filter(x => !isNaN(x)), somme = parts.reduce((a, b) => a + b, 0);
  out.hidden = false;
  if (isNaN(tot)) { out.className = 'lp-reste'; out.textContent = 'Indiquez le prix total du lot, puis la part de chaque objet : la marge de chaque objet se calcule sur sa part.'; return; }
  const r = tot - somme;
  out.className = 'lp-reste ' + (r === 0 ? 'ok' : 'wa');
  out.innerHTML = r === 0 ? `${ic('check', 14)} Les parts font bien ${eur(tot)}.` : r > 0 ? `Reste à répartir : <b>${eur(r)}</b> sur ${eur(tot)}.` : `Les parts dépassent le prix du lot de <b>${eur(-r)}</b>.`;
}
A.lpobjadd = affichage((ds, el) => { const form = el.closest('form'), box = form.querySelector('[data-lp-objets]'), nb = box.querySelectorAll('.lp-o').length; if (nb >= 20) return toast('Vingt objets au plus par rachat : inscrivez la suite dans un second rachat du même vendeur.', 'warn'); box.insertAdjacentHTML('beforeend', lpObjetHtml(nb + 1, '')); lpRenum(form); box.lastElementChild.querySelector('[name="obj"]').focus(); });
A.lpobjdel = affichage((ds, el) => { const form = el.closest('form'); el.closest('.lp-o').remove(); lpRenum(form); });
I.lppo = affichage(el => { const form = el.closest('form'); if (form) lpReste(form); });
const imeiValide = s => /^\d{15}$/.test(s) && [...s].reverse().reduce((t, c, i) => { let x = +c; if (i % 2) { x *= 2; if (x > 9) x -= 9; } return t + x; }, 0) % 10 === 0;
F.lpnew = ecrit('transition.lpx', f => {
  const d = f.get('d'), g = f.get('g'), L = livreDe(d, g), v = k => (f.get(k) || '').toString().trim();
  if (!L || L.st !== 'ouvert' || !inscritDansLeLivre(d, g)) { closeModal(); return toast('Vous n’inscrivez pas de rachat dans ce livre.', 'warn'); }
  const pro = f.get('vq') === 'pro', vpro = pro ? vendeurPro(f, d, g) : null;
  if (pro && typeof vpro === 'string') return toast(vpro, 'warn');
  if (!pro) for (const [k, lab] of [['nom', 'le nom du vendeur'], ['pre', 'ses prénoms'], ['dom', 'son domicile'], ['num', 'le numéro de sa pièce d’identité'], ['pdt', 'la date de délivrance de la pièce'], ['aut', 'l’autorité qui l’a délivrée']]) if (!v(k)) return toast('Indiquez ' + lab + ' : le livre de police l’exige.', 'warn');
  if (!pro && v('pdt') > TODAY) return toast('La date de délivrance de la pièce ne peut pas être future.', 'warn');
  const tous = k => f.getAll(k).map(x => String(x).trim());
  const objs = tous('obj'), sers = tous('ser'), parts = tous('po'), etgs = tous('etg'), precs = tous('etat'), hss = tous('hs'), nb = objs.length, lot = nb > 1;
  const etats = objs.map((x, i) => [etgs[i], precs[i]].filter(Boolean).join(' · ')), phs = tous('phn').map(lirePhotos);
  const de = i => lot ? ' de l’objet ' + (i + 1) : ' de l’objet';
  const O = [], vus = new Set(), deja = (S.lpx || {})[d] || [];
  for (let i = 0; i < nb; i++) {
    if (!objs[i]) return toast('Indiquez la description' + de(i) + ' : le livre de police l’exige.', 'warn');
    if (!sers[i] && hss[i] !== '1') return toast('Indiquez l’IMEI ou le numéro de série' + de(i) + '. Si l’appareil est hors service et le numéro illisible, cochez « Hors service » dans l’état.', 'warn');
    if (!sers[i]) { O.push({ obj: objs[i], ser: '', estImei: false, etat: etats[i], po: centimesLp(parts[i]), hs: 1, ph: phs[i] }); continue; }
    const ser = sers[i].replace(/[\s-]/g, ''), estImei = /^\d+$/.test(ser);
    if (estImei && !imeiValide(ser)) return toast((lot ? 'Objet ' + (i + 1) + ' : cet' : 'Cet') + ' IMEI n’est pas valide : il faut 15 chiffres avec une clé de contrôle exacte (tapez *#06# sur le téléphone).', 'warn');
    if (vus.has(ser)) return toast('Objet ' + (i + 1) + ' : ce numéro est déjà saisi dans ce lot.', 'warn');
    const y0 = deja.find(y => numeroDe(y) === ser);
    if (y0) return toast((lot ? 'Objet ' + (i + 1) + ' : cet' : 'Cet') + ' objet est déjà inscrit au livre (n° ' + y0.n + ') : vérifiez qu’il ne s’agit pas du même appareil.', 'warn');
    vus.add(ser); O.push({ obj: objs[i], ser, estImei, etat: etats[i], po: centimesLp(parts[i]), hs: hss[i] === '1' ? 1 : 0, ph: phs[i] });
  }
  const prix = centimesLp(v('prix'));
  if (!(prix > 0)) return toast(lot ? 'Indiquez le prix total payé pour le lot.' : 'Indiquez le prix d’achat en euros.', 'warn');
  if (pro && prix > vpro.fac.reste) return toast('Il reste ' + eur(vpro.fac.reste) + ' à inscrire sur le lot de la facture ' + esc(vpro.fac.num) + ' : le prix du rachat ne peut pas dépasser ce montant.', 'warn');
  if (lot) {
    const k = O.findIndex(o => !(o.po > 0));
    if (k >= 0) return toast('Indiquez la part du prix de l’objet ' + (k + 1) + ' : la marge de chaque objet se calcule sur sa part.', 'warn');
    const somme = O.reduce((t, o) => t + o.po, 0);
    if (somme !== prix) return toast('Les parts des objets font ' + eur(somme) + ' pour un lot payé ' + eur(prix) + ' : elles doivent être égales.', 'warn');
  }
  if (v('pay') === 'esp' && prix > 100000) return toast(lot ? 'Ce lot coûte ' + eur(prix) + ' : au-delà de 1 000 €, un professionnel ne paie pas en espèces, même si chaque objet vaut moins. Choisissez le virement ou le chèque.' : 'Au-delà de 1 000 €, un professionnel ne paie pas en espèces, même une partie du prix : choisissez le virement ou le chèque.', 'warn');
  const sig = !pro && !!f.get('sig'), fic = f.get('bon'), nomBon = fic && fic.name ? String(fic.name) : '';
  const ficPid = !pro ? f.get('pidf') : null, nomPid = ficPid && ficPid.name ? String(ficPid.name) : '';
  if (nomPid && !BON_OK.test(nomPid)) return toast('La copie de la pièce d’identité se joint en PDF ou en photo (JPG, PNG, HEIC).', 'warn');
  if (sig && !nomBon) return toast('Joignez le bon de rachat signé : une photo ou un PDF. Si le vendeur ne l’a pas signé, décochez la case.', 'warn');
  if (sig && !BON_OK.test(nomBon)) return toast('Le bon signé se joint en PDF ou en photo (JPG, PNG, HEIC).', 'warn');
  const h = clock(), vend = pro ? vpro.vend : { nom: v('nom').toUpperCase(), pre: v('pre'), qual: 'Particulier', dom: v('dom'), pid: { nat: v('nat'), num: v('num'), dt: v('pdt'), aut: v('aut') } };
  if (nomPid) vend.pid.copie = { f: nomPid, at: stamp(), by: PER[S.per] ? PER[S.per].n : S.per };
  const n0 = prochainNumero(d, g), nDer = numeroPlus(n0, nb - 1), lotInfo = lot ? { de: n0, a: nDer, nb, total: prix } : null;
  S.lpx = S.lpx || {}; S.regx = S.regx || {};
  const Z = [];
  O.forEach((o, i) => {
    const n = numeroPlus(n0, i), pa = lot ? o.po : prix;
    const y = { n, dt: TODAY, h, mg: g, obj: o.obj, imei: o.ser && o.estImei ? o.ser : null, sn: o.ser && !o.estImei ? o.ser : null, etat: o.etat, prov: v('prov'), prix: pa, pay: v('pay'), sig: sig ? 1 : 0, v: Object.assign({}, vend, vend.pid ? { pid: Object.assign({}, vend.pid) } : {}, vend.rep ? { rep: Object.assign({}, vend.rep, vend.rep.pid ? { pid: Object.assign({}, vend.rep.pid) } : {}) } : {}), by: PER[S.per].n, at: stamp() };
    if (lotInfo) y.lot = Object.assign({}, lotInfo);
    if (sig) y.bon = { f: nomBon, at: y.at, by: y.by };
    if (o.hs) y.hs = 1;
    if (pro) y.fac = Object.assign({}, vpro.fac);
    if (o.ph && o.ph.length) y.photos = o.ph.map(f => ({ f, at: y.at, by: y.by }));
    (S.lpx[d] = S.lpx[d] || []).push(y);
    const ob = { id: uid('o'), imei: y.imei, sn: y.sn, mod: y.obj, hs: y.hs ? 1 : 0, sansNum: y.imei || y.sn ? 0 : 1, orig: pro ? 'pro' : 'part', ref: 'LP ' + n, lp: n, dtA: TODAY, pa, fr: 0, st: 'stock', reg: pro && vpro.fac.tva === 'normal' ? 'normal' : 'marge', mg: g };
    (S.regx[d] = S.regx[d] || []).push(ob); Z.push({ y, o: ob });
  });
  if (pro) inscrireLePro(d, g, vpro, n0, nDer);
  /* chaque objet entre en stock, une seule fois : par la facture d'achat que crée l'inscription (particulier) ou par le lot de la facture du professionnel */
  const achat = entrerEnStock(d, g, Z, { fac: pro ? vpro.fac : null, prix, vend, bon: sig ? nomBon : null, pay: v('pay') });
  const stockTx = achat ? ' ' + (nb > 1 ? 'Les ' + nb + ' objets entrent' : 'L’objet entre') + ' en stock dans « Produits » (facture d’achat ' + esc(achat.num) + (pro ? '' : ', créée') + ') : fixez ' + (nb > 1 ? 'leur' : 'son') + ' prix de vente.' : '';
  logA(d, lot ? 'a inscrit un rachat en lot de ' + nb + ' objets (n° ' + n0 + ' à ' + nDer + ', ' + eur(prix).replace(/<[^>]+>/g, '') + ') au livre de police de ' + libEtab(d, g) : 'a inscrit le rachat n° ' + n0 + ' au livre de police de ' + libEtab(d, g)); tick(2);
  closeModal();
  toast((lot ? 'Lot de ' + nb + ' objets inscrit : n° <b>' + esc(n0) + '</b> à <b>' + esc(nDer) + '</b>. Reportez chaque numéro sur son objet ; chacun entre au registre des objets avec sa part du prix.' : 'Rachat n° <b>' + esc(n0) + '</b> inscrit : reportez ce numéro sur l’objet. Il entre au registre des objets, ' + (pro && vpro.fac.tva === 'normal' ? 'en TVA normale.' : 'en TVA sur marge.') + (sig || pro ? '' : ' Joignez le bon signé dès que possible.')) + stockTx, sig || pro ? 'ok' : 'warn');
  render();
});
/* ------------------------------------------------------------------ l'en-tête d'un livre : trois informations, et qui les saisit
   - « Tenu dans PILIQI » : écrit par PILIQI à l'ouverture du livre (date, et qui l'a ouvert) ; ne change plus ;
   - « Déclaration préalable » : le récépissé que la préfecture remet à la société (une seule pour toute la société),
     saisi à l'ouverture de son premier livre ; un nouveau récépissé le remplace, l'ancien reste dans l'historique ;
   - « Ancien livre papier » : indiqué à l'ouverture quand l’établissement tenait un livre papier (sa clôture, où il est rangé),
     conservé cinq ans après sa clôture.
   Le propriétaire et les administrateurs de toute la société les saisissent, chaque geste au journal d'audit ;
   l’établissement et le cabinet les lisent. */
const CHAMP_DECL = { num: 'N° du récépissé', dt: 'Du', pref: 'Préfecture' };
function faitsDuLivre(d, g, L, cab, mir) {
  const decl = declDe(d), gere = !cab && !mir && ouvreLesLivres(d);
  const lien = (lab, a, titre) => (gere ? `<button type="button" class="fi-lk lp-chg" data-a="${a}" data-d="${d}" data-g="${g}" title="${esc(titre)}">${lab}</button>` : '');
  const anc = (decl && decl.hist) || [];
  const rangs = [
    ['Tenu dans PILIQI', `depuis le ${fd(L.ouv)}${L.by ? ' · ouvert par ' + esc(L.by) : ''}`],
    ['Déclaration préalable', (decl ? `récépissé n° ${esc(decl.num)} du ${fd(decl.dt)}, ${esc(decl.pref)}${anc.length ? ` <small class="muted">· ${plural(anc.length, 'récépissé précédent', 'récépissés précédents')}</small>` : ''}` : '<span class="lp-manque">récépissé pas encore indiqué</span>') + (decl ? lienRecepisse(d, decl, gere) : '') + lien(decl ? 'Changer' : 'Indiquer', 'lpdecl', decl ? 'Indiquer un nouveau récépissé de la préfecture' : 'Indiquer le récépissé de la déclaration préalable')],
    ['Ancien livre papier', (L.papier ? `clos le ${fd(L.papier)}, conservé jusqu’au ${fd(plusAns(L.papier, 5))}${L.papLieu ? ' · ' + esc(L.papLieu) : ''}` : 'aucun : l’établissement n’en tenait pas avant PILIQI') + (L.papHist && L.papHist.length ? ` <small class="muted">· modifié le ${fd(L.papHist[L.papHist.length - 1].at.slice(0, 10))} par ${esc(L.papHist[L.papHist.length - 1].par)}</small>` : '') + lien(L.papier ? 'Modifier' : 'Indiquer', 'lppap', 'L’ancien livre papier de cet établissement')],
  ];
  if (L.st === 'clos') rangs.push(['Clos', `le ${fd(L.clos)} : ses lignes sont conservées dix ans après leur inscription, jusqu’au ${fd(finConservation(d, g))}`]);
  return `<dl class="lp-faits">${rangs.map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join('')}</dl>
    <details class="lp-comment"><summary>${ic('info', 14)} D’où viennent ces informations ?</summary><ul>
      <li><b>Tenu dans PILIQI</b> : PILIQI l’écrit seul quand le propriétaire ou un administrateur de toute la société ouvre le livre de cet établissement (« Ouvrir un livre »). Cette date ne change plus : les rachats d’avant sont dans l’ancien livre papier.</li>
      <li><b>Déclaration préalable</b> : avant le premier rachat, la société déclare son activité de revendeur d’objets mobiliers à la préfecture de son établissement principal (à Paris, la préfecture de police), en ligne ou par le formulaire cerfa n° 11733*02. La préfecture lui remet un récépissé : son numéro, sa date et la préfecture se saisissent une seule fois pour toute la société, à l’ouverture de son premier livre. Le récépissé lui-même (PDF ou photo) se joint aussi : on le garde, on le revoit et on l’imprime quand il faut le montrer. Si la préfecture remet un nouveau récépissé, on le saisit par « Changer » ; l’ancien, avec son fichier, reste dans l’historique.</li>
      <li><b>Ancien livre papier</b> : si l’établissement tenait un livre papier avant PILIQI, on indique à l’ouverture le jour de sa clôture (sa dernière ligne) et l’endroit où il est rangé. Il se garde cinq ans après sa clôture et se présente aux autorités comme celui-ci.</li>
      <li>Seuls le propriétaire et les administrateurs de toute la société saisissent ces informations ; chaque saisie est inscrite au journal d’audit. Le responsable, les vendeurs et le cabinet les lisent.</li>
    </ul></details>`;
}
/* « Indiquer » ou « Changer » le récépissé de la déclaration préalable (une seule pour la société) */
A.lpdecl = ecrit('transition.decl', ds => {
  const d = ds.d; if (!ouvreLesLivres(d)) return toast('Seuls le propriétaire et les administrateurs de toute la société indiquent la déclaration préalable.', 'warn');
  const decl = declDe(d), anc = (decl && decl.hist) || [];
  openModal(decl ? 'Changer le récépissé de la déclaration préalable' : 'Indiquer la déclaration préalable', `<form data-f="lpdecl" id="f-lpdecl" class="stack" novalidate><input type="hidden" name="d" value="${d}">
    <p class="fi-desc">Une seule déclaration pour toute la société, faite à la préfecture de son établissement principal (à Paris, la préfecture de police), en ligne ou par le formulaire cerfa n° 11733*02. Indiquez le récépissé reçu : il vaut pour les livres de tous ses établissements.</p>
    ${decl ? `<p class="muted small">${ic('check', 14)} Récépissé actuel : n° ${esc(decl.num)} du ${fd(decl.dt)}, ${esc(decl.pref)}${decl.by ? ` · indiqué par ${esc(decl.by)}` : ''}.</p>` : ''}
    <div class="fgrid"><label class="fl"><span>${CHAMP_DECL.num}</span><input name="rnum" required maxlength="60" value=""></label><label class="fl sm"><span>${CHAMP_DECL.dt}</span><input type="date" name="rdt" required max="${TODAY}"></label></div>
    <label class="fl"><span>${CHAMP_DECL.pref}</span><input name="rpref" required maxlength="120" placeholder="Préfecture de …" value="${esc(decl ? decl.pref : '')}"></label>
    ${champRecepisse(decl)}
    ${decl ? `<fieldset class="lp-pap"><legend>Pourquoi ce changement ?</legend>
      <label class="lp-ck"><input type="radio" name="motif" value="nouveau" checked> La préfecture a remis un nouveau récépissé</label>
      <label class="lp-ck"><input type="radio" name="motif" value="erreur"> Corriger une erreur de saisie</label></fieldset>` : ''}
    ${anc.length ? `<div><p class="muted small" style="margin:0 0 6px">Récépissés précédents</p><ul class="lp-hist">${anc.slice().reverse().map(x => `<li>n° ${esc(x.num)} du ${fd(x.dt)}, ${esc(x.pref)} · remplacé le ${fd(x.fin)} par ${esc(x.par)} (${x.motif === 'erreur' ? 'erreur de saisie corrigée' : 'nouveau récépissé'})${x.piece ? `<small class="blk">${ic('clip', 12)} ${esc(x.piece.f)}</small>` : ''}</li>`).join('')}</ul></div>` : ''}
    <p class="muted small">${ic('shield', 14)} Rien ne s’efface : l’ancien récépissé reste dans l’historique, et le changement est inscrit au journal d’audit.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lpdecl">${ic('check', 16)}Enregistrer</button>`);
});
F.lpdecl = ecrit('transition.decl', f => {
  const d = f.get('d'); if (!ouvreLesLivres(d)) { closeModal(); return; }
  const num = (f.get('rnum') || '').trim(), dt = f.get('rdt') || '', pref = (f.get('rpref') || '').trim(), motif = f.get('motif') || 'nouveau', avant = declDe(d);
  if (!num || !dt || !pref) return toast('Indiquez le numéro, la date et la préfecture du récépissé.', 'warn');
  if (dt > TODAY) return toast('La date du récépissé ne peut pas être future.', 'warn');
  const pj = fichierRecepisse(f); if (typeof pj === 'string') return toast(pj, 'warn');
  if (avant && avant.num === num && avant.dt === dt && avant.pref === pref) {
    if (!pj) return toast('C’est déjà le récépissé enregistré.', 'info');
    return joindreRecepisse(d, avant, pj);
  }
  const hist = avant ? [...(avant.hist || []), { num: avant.num, dt: avant.dt, pref: avant.pref, fin: TODAY, par: PER[S.per].n, motif, piece: avant.piece || null }] : [];
  S.decl[d] = { num, dt, pref, by: PER[S.per].n, at: stamp(), hist, piece: pj || (motif === 'erreur' && avant && avant.piece) || null };
  logA(d, avant ? 'a changé le récépissé de la déclaration préalable (n° ' + avant.num + ' → n° ' + num + ', ' + (motif === 'erreur' ? 'erreur de saisie corrigée' : 'nouveau récépissé') + ')' : 'a indiqué le récépissé de la déclaration préalable n° ' + num); tick(1);
  closeModal(); toast(avant ? 'Récépissé changé : l’ancien reste dans l’historique.' : 'Déclaration préalable indiquée : elle vaut pour les livres de tous les établissements.', 'ok'); render();
});
/* « Indiquer » ou « Modifier » l'ancien livre papier d'un établissement */
const champsDuLivrePapier = (avait, dt, lieu, max) => `<fieldset class="lp-pap"><legend>Ancien livre papier de cet établissement</legend>
  <label class="lp-ck"><input type="checkbox" name="pap" value="1" data-c="lppapck"${avait ? ' checked' : ''}> Cet établissement tenait un livre de police papier avant PILIQI</label>
  <div data-lp-pap${avait ? '' : ' hidden'}><div class="fgrid"><label class="fl sm"><span>Clos le</span><input type="date" name="papdt" max="${max}" value="${esc(dt || '')}" data-i="lppapdt"></label><label class="fl"><span>Où il est rangé</span><input name="paplieu" maxlength="120" value="${esc(lieu || '')}" placeholder="Ex. : à l’établissement, armoire fermée du bureau"></label></div>
  <p class="muted small" data-lp-papfin>${dt ? 'Il se garde jusqu’au ' + fd(plusAns(dt, 5)) + ', cinq ans après sa clôture, et se présente aux autorités comme le livre de PILIQI.' : 'Il se garde cinq ans après sa clôture et se présente aux autorités comme le livre de PILIQI.'}</p></div></fieldset>`;
CH.lppapck = affichage(el => { const box = el.closest('fieldset').querySelector('[data-lp-pap]'); if (box) box.hidden = !el.checked; });
I.lppapdt = affichage(el => { const p = el.closest('fieldset').querySelector('[data-lp-papfin]'); if (p) p.textContent = /^\d{4}-\d{2}-\d{2}$/.test(el.value) ? 'Il se garde jusqu’au ' + fd(plusAns(el.value, 5)) + ', cinq ans après sa clôture, et se présente aux autorités comme le livre de PILIQI.' : 'Il se garde cinq ans après sa clôture et se présente aux autorités comme le livre de PILIQI.'; });
function lireLeLivrePapier(f, max) {
  if (!f.get('pap')) return { ok: true, papier: null, papLieu: '' };
  const dt = f.get('papdt') || '', lieu = (f.get('paplieu') || '').trim();
  if (!dt) return { ok: false, msg: 'Indiquez le jour où l’ancien livre papier a été clos : il se garde cinq ans à partir de cette date.' };
  if (dt > max) return { ok: false, msg: 'L’ancien livre papier se clôt au plus tard le jour où le livre de PILIQI s’ouvre.' };
  if (!lieu) return { ok: false, msg: 'Indiquez où l’ancien livre papier est rangé : il doit pouvoir être présenté aux autorités.' };
  return { ok: true, papier: dt, papLieu: lieu };
}
A.lppap = ecrit('transition.livres', ds => {
  const d = ds.d, L = livreDe(d, ds.g); if (!L || !ouvreLesLivres(d)) return toast('Seuls le propriétaire et les administrateurs de toute la société renseignent l’ancien livre papier.', 'warn');
  openModal('Ancien livre papier · ' + esc(libEtab(d, ds.g)), `<form data-f="lppap" id="f-lppap" class="stack" novalidate><input type="hidden" name="d" value="${d}"><input type="hidden" name="g" value="${ds.g}">
    <p class="fi-desc">Les rachats inscrits avant le ${fd(L.ouv)} sont dans l’ancien livre papier de l’établissement, s’il en tenait un. Il n’entre pas dans PILIQI : on note seulement sa clôture et l’endroit où il est rangé, pour le retrouver le jour d’un contrôle.</p>
    ${champsDuLivrePapier(!!L.papier, L.papier, L.papLieu, L.ouv)}
    ${L.papHist && L.papHist.length ? `<div><p class="muted small" style="margin:0 0 6px">Avant</p><ul class="lp-hist">${L.papHist.slice().reverse().map(x => `<li>${x.papier ? 'clos le ' + fd(x.papier) + (x.papLieu ? ', ' + esc(x.papLieu) : '') : 'aucun livre papier'} · changé le ${fd(x.at.slice(0, 10))} par ${esc(x.par)}</li>`).join('')}</ul></div>` : ''}
    <p class="muted small">${ic('shield', 14)} Chaque changement est inscrit au journal d’audit ; l’ancienne valeur reste visible ici.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lppap">${ic('check', 16)}Enregistrer</button>`);
});
F.lppap = ecrit('transition.livres', f => {
  const d = f.get('d'), g = f.get('g'), L = livreDe(d, g); if (!L || !ouvreLesLivres(d)) { closeModal(); return; }
  const r = lireLeLivrePapier(f, L.ouv); if (!r.ok) return toast(r.msg, 'warn');
  if ((L.papier || null) === r.papier && (L.papLieu || '') === r.papLieu) return toast('Rien n’a changé.', 'info');
  L.papHist = [...(L.papHist || []), { papier: L.papier || null, papLieu: L.papLieu || '', at: stamp(), par: PER[S.per].n }];
  L.papier = r.papier; L.papLieu = r.papLieu;
  logA(d, r.papier ? 'a indiqué l’ancien livre papier de ' + libEtab(d, g) + ' (clos le ' + fd(r.papier) + ')' : 'a indiqué que ' + libEtab(d, g) + ' ne tenait pas de livre papier'); tick(1);
  closeModal(); toast('Ancien livre papier enregistré.', 'ok'); render();
});
A.lpouvrir = affichage(ds => {
  const d = ds.d; if (!ouvreLesLivres(d)) return toast('Seuls le propriétaire et les administrateurs de toute la société ouvrent un livre.', 'warn');
  const libres = etablissementsDe(d).filter(m => !livreDe(d, m[0])); if (!libres.length) return toast('Chaque établissement a déjà son livre de police.', 'info');
  const decl = declDe(d);
  openModal('Ouvrir un livre de police', `<form data-f="lpouvrir" id="f-lpouvrir" class="stack" novalidate><input type="hidden" name="d" value="${d}">
    <label class="fl"><span>Établissement</span><select name="g">${libres.map(m => `<option value="${m[0]}"${m[0] === ds.g ? ' selected' : ''}>${esc(m[1])}</option>`).join('')}</select></label>
    ${decl ? `<p class="muted small">${ic('check', 14)} Déclaration préalable de la société : récépissé n° ${esc(decl.num)} du ${fd(decl.dt)}, ${esc(decl.pref)}.</p>`
      : `<p class="fi-desc">Avant le premier rachat, la société déclare son activité à la préfecture de son établissement principal (formulaire cerfa n° 11733). Indiquez le récépissé reçu.</p>
      <div class="fgrid"><label class="fl"><span>N° du récépissé</span><input name="rnum" required></label><label class="fl sm"><span>Du</span><input type="date" name="rdt" required max="${TODAY}"></label></div>
      <label class="fl"><span>Préfecture</span><input name="rpref" required placeholder="Préfecture de …"></label>${champRecepisse(null)}`}
    ${champsDuLivrePapier(false, '', '', TODAY)}
    <p class="muted small">${ic('book', 14)} Un livre par établissement ouvert au public. Tenu dans PILIQI, il ne demande ni cote ni paraphe : ses lignes ne se modifient plus et toute correction s’ajoute en mention datée. Il commence aujourd’hui, le ${fd(TODAY)}, au nom de ${esc(PER[S.per].n)}.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lpouvrir">${ic('book', 16)}Ouvrir le livre</button>`);
});
F.lpouvrir = ecrit('transition.decl', f => {
  const d = f.get('d'), g = f.get('g'); if (!ouvreLesLivres(d) || livreDe(d, g)) { closeModal(); return; }
  if (!declDe(d)) {
    const num = (f.get('rnum') || '').trim(), dt = f.get('rdt') || '', pref = (f.get('rpref') || '').trim();
    if (!num || !dt || !pref) return toast('Indiquez le récépissé de la déclaration préalable : sans elle, pas de rachat à des particuliers.', 'warn');
    if (dt > TODAY) return toast('La date du récépissé ne peut pas être future.', 'warn');
  }
  const pap = lireLeLivrePapier(f, TODAY); if (!pap.ok) return toast(pap.msg, 'warn');
  const pj = declDe(d) ? null : fichierRecepisse(f); if (typeof pj === 'string') return toast(pj, 'warn');
  if (!declDe(d)) { S.decl[d] = { num: f.get('rnum').trim(), dt: f.get('rdt'), pref: f.get('rpref').trim(), by: PER[S.per].n, at: stamp(), hist: [], piece: pj || null }; logA(d, 'a indiqué le récépissé de la déclaration préalable n° ' + S.decl[d].num); }
  livresDe(d).push({ mg: g, ouv: TODAY, by: PER[S.per].n, st: 'ouvert', papier: pap.papier, papLieu: pap.papLieu });
  S.lpSel = S.lpSel || {}; S.lpSel[d] = g;
  logA(d, 'a ouvert le livre de police de ' + libEtab(d, g)); tick(1);
  closeModal(); toast('Livre de police de ' + esc(libEtab(d, g)) + ' ouvert : l’établissement peut inscrire ses rachats.', 'ok'); render();
});
A.lpclore = ecrit('transition.lpx', ds => {
  if (!clotLesLivres(ds.d)) return toast('Seul le propriétaire clôt un livre de police.', 'warn');
  openModal('Clore le livre de police', `<form data-f="lpclore" id="f-lpclore" class="stack"><input type="hidden" name="d" value="${ds.d}"><input type="hidden" name="g" value="${ds.g}"><p>Le livre de <b>${esc(libEtab(ds.d, ds.g))}</b> ne recevra plus de rachat. Il reste consultable : chaque ligne est conservée dix ans après son inscription, jusqu’au ${fd(finConservation(ds.d, ds.g))} pour la dernière.</p><p class="muted small">À faire quand l’établissement ferme ou cesse les rachats. Rien n’est effacé.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lpclore">Clore le livre</button>`);
});
F.lpclore = ecrit('transition.livres', f => {
  const d = f.get('d'), g = f.get('g'), L = livreDe(d, g); if (!L || !clotLesLivres(d)) { closeModal(); return; }
  L.st = 'clos'; L.clos = TODAY; logA(d, 'a clos le livre de police de ' + libEtab(d, g)); tick(1);
  closeModal(); toast('Livre clos : conservé jusqu’au ' + fd(finConservation(d, g)) + ', dix ans après la dernière inscription', 'ok'); render();
});
A.lppres = ecrit('transition.lpx', ds => presenterLeLivre(ds.d, ds.g));
/* compléter une pièce manquante : une mention datée ; la ligne d'origine reste visible */
const lpidAvantMention = F.lpid;
F.lpid = affichage(f => {
  const d = f.get('d'), y = ((S.lpx || {})[d] || []).find(z => z.n === f.get('n'));
  const avant = y && y.v && y.v.pid;
  lpidAvantMention(f);
  if (y && !avant && y.v.pid) y.compl = (y.compl || []).concat({ at: stamp(), by: PER[S.per] ? PER[S.per].n : S.per, tx: 'pièce d’identité ajoutée (' + y.v.pid.nat.toLowerCase() + ')' });
  render();
});

/* ------------------------------------------------------------------ dans l'espace d'un établissement : le livre de Cet établissement, pour qui y inscrit les rachats
   (le responsable de l’établissement, un vendeur que la société autorise, le propriétaire et les administrateurs) */
Object.assign(ICONS, { 'h-book-open': '<path d="M12 6.042A8.967 8.967 0 0 0 6 3.75c-1.052 0-2.062.18-3 .512v14.25A8.987 8.987 0 0 1 6 18c2.305 0 4.408.867 6 2.292m0-14.25a8.966 8.966 0 0 1 6-2.292c1.052 0 2.062.18 3 .512v14.25A8.987 8.987 0 0 0 18 18a8.967 8.967 0 0 0-6 2.292m0-14.25v14.25"/>' });
const livreAuEtablissement = (d, g) => !!d && !estCab() && isSoc() && rachete(d) && etabsVus(d).some(m => m[0] === g) && inscritDansLeLivre(d, g);
const sideEtabAvantLivre = sideEtab;
sideEtab = function (r) {
  const h = sideEtabAvantLivre(r), d = (PER[S.per] || {}).d, g = r.g;
  if (!livreAuEtablissement(d, g)) return h;
  const item = `<div class="ng">Occasions</div>` + fiNav('Livre de police', 'book-open', { v: 'm', g, t: 'police' }, r);
  const i = h.indexOf('<div class="ng">Paramètres</div>');
  return i < 0 ? h + item : h.slice(0, i) + item + h.slice(i);
};
const viewEtabAvantLivre = viewEtab;
viewEtab = function (r) {
  if (r.t !== 'police' || estCab()) return viewEtabAvantLivre(r);
  const d = (PER[S.per] || {}).d, g = r.g;
  if (!livreAuEtablissement(d, g)) return fi403();
  return fiPage('Livre de police', `<div class="lp-etab" data-livre-du-etablissement="${g}">${lpView(d, (S.lpx || {})[d] || [], 'soc', false, false, g)}</div>`,
    { sub: 'Inscrivez chaque rachat à un particulier au moment où il a lieu, avec sa pièce d’identité.' });
};
/* ------------------------------------------------------------------ le bon de rachat
   Préparé à partir du formulaire (ou de la ligne inscrite) : l’établissement l'imprime, le vendeur le signe,
   puis sa photo ou son PDF est joint à la ligne. Une seule pièce pour un lot. Rien ne s'efface :
   un bon joint plus tard s'ajoute en mention datée. */
Object.assign(ICONS, { 'h-printer': '<path d="M6.72 13.829c-.24.03-.48.062-.72.096m.72-.096a42.415 42.415 0 0 1 10.56 0m-10.56 0L6.34 18m10.94-4.171c.24.03.48.062.72.096m-.72-.096L17.66 18m0 0 .229 2.523a1.125 1.125 0 0 1-1.12 1.227H7.231c-.662 0-1.18-.568-1.12-1.227L6.34 18m11.318 0h1.091A2.25 2.25 0 0 0 21 15.75V9.456c0-1.081-.768-2.015-1.837-2.175a48.055 48.055 0 0 0-1.913-.247M6.34 18H5.25A2.25 2.25 0 0 1 3 15.75V9.456c0-1.081.768-2.015 1.837-2.175a48.041 48.041 0 0 1 1.913-.247m10.5 0a48.536 48.536 0 0 0-10.5 0m10.5 0V3.375c0-.621-.504-1.125-1.125-1.125h-8.25c-.621 0-1.125.504-1.125 1.125v3.659M18 10.5h.008v.008H18V10.5Zm-3 0h.008v.008H15V10.5Z"/>' });
const AIDE_BON = 'Imprimez le bon prérempli, faites-le signer par le vendeur, puis joignez-en la photo ou le PDF : il reste attaché à la ligne et prouve l’achat. Le vendeur y certifie être propriétaire des objets.';
const BON_OK = /\.(pdf|jpe?g|png|heic|heif)$/i;
const PAY_BON = { esp: 'en espèces', vir: 'par virement', chq: 'par chèque' };
const champBon = () => `<label class="fi-file lp-file"><input type="file" name="bon" accept=".pdf,.jpg,.jpeg,.png,.heic" data-c="fifile" aria-label="Bon de rachat signé : photo ou PDF"><span>${ic('clip', 16)} Photo ou PDF du bon signé · <b>Parcourir</b></span></label>`;
const aRemplir = t => t ? esc(t) : '<span class="lp-bonp-vide">à remplir</span>';
function bonHtml(b) {
  const lot = b.objets.length > 1, D = DOS[b.d] || {};
  const nums = lot ? `n° ${esc(b.objets[0].n)} à ${esc(b.objets[b.objets.length - 1].n)}` : `n° ${esc(b.objets[0].n)}`;
  const pid = b.pid && (b.pid.num || b.pid.nat) ? `${esc(b.pid.nat)} n° ${aRemplir(b.pid.num)}, délivrée le ${b.pid.dt ? fd(b.pid.dt) : aRemplir('')} par ${aRemplir(b.pid.aut)}` : aRemplir('');
  return `<article class="lp-bonp" aria-label="Bon de rachat">
    <header><div><b>Bon de rachat</b><span>${lot ? 'Lot de ' + b.objets.length + ' objets · ' : ''}${nums} au livre de police</span></div><div class="lp-bonp-soc"><b>${esc(D.nom || '')}</b><span>${esc(libEtab(b.d, b.g))}${D.siren ? ' · SIREN ' + esc(D.siren) : ''}</span></div></header>
    <p class="lp-bonp-dt">Le ${fd(b.dt)} à ${esc(b.h)}</p>
    <h4>Le vendeur</h4>
    <dl><div><dt>Nom et prénoms</dt><dd>${aRemplir([b.vend.nom, b.vend.pre].filter(Boolean).join(' '))}</dd></div><div><dt>Qualité</dt><dd>${aRemplir(b.vend.qual)}</dd></div><div><dt>Domicile</dt><dd>${aRemplir(b.vend.dom)}</dd></div><div><dt>Pièce d’identité</dt><dd>${pid}</dd></div></dl>
    <h4>${lot ? 'Les objets' : 'L’objet'}</h4>
    <table><thead><tr><th>N° d’ordre</th><th>Objet</th><th>IMEI ou n° de série</th><th>État</th><th class="num">Prix</th></tr></thead><tbody>${b.objets.map(o => `<tr><td class="mono">${esc(o.n)}</td><td>${aRemplir(o.obj)}</td><td${o.sans ? '' : ' class="mono"'}>${o.sans ? '<span class="lp-bonp-ill">Illisible (hors service)</span>' : aRemplir(o.ser)}</td><td>${o.etat ? esc(o.etat) : '—'}${o.ph ? `<small class="blk lp-bonp-ph">${plur(o.ph, 'photo jointe', 'photos jointes')}</small>` : ''}</td><td class="num">${o.prix > 0 ? eur(o.prix) : aRemplir('')}</td></tr>`).join('')}</tbody></table>
    <p class="lp-bonp-tot">${lot ? 'Prix total du lot' : 'Prix'} : <b>${b.prix > 0 ? eur(b.prix) : aRemplir('')}</b>, payé ${PAY_BON[b.pay] || ''}.${b.prov ? ' Provenance déclarée : ' + esc(b.prov) + '.' : ''}</p>
    <p class="lp-bonp-att">Le vendeur certifie être propriétaire ${lot ? 'de ces objets' : 'de cet objet'}, qu’${lot ? 'ils ne sont' : 'il n’est'} ni volé${lot ? 's' : ''}, ni gagé${lot ? 's' : ''}, ni loué${lot ? 's' : ''}, et ${lot ? 'les' : 'le'} céder à l’établissement au prix indiqué.${b.objets.some(o => o.hs) ? (lot ? ' Les objets hors service sont achetés en l’état.' : ' L’objet, hors service, est acheté en l’état.') : ''}</p>
    <footer><div><span>Signature du vendeur</span><i></i></div><div><span>Pour l’établissement : ${esc(b.par || '')}</span><i></i></div></footer>
    ${annexePhotos(b.objets, lot)}
    <small>Identité relevée pour le livre de police (art. R. 321-3 du code pénal). Données visibles par la société et son cabinet, conservées dix ans, puis effacées.</small>
  </article>`;
}
function bonDuFormulaire(form) {
  const v = k => ((form.querySelector(`[name="${k}"]`) || {}).value || '').trim(), d = v('d'), g = v('g');
  const base = form.querySelector('[data-lp-base]').dataset.lpBase, O = [...form.querySelectorAll('.lp-o')], lot = O.length > 1, prix = centimesLp(v('prix'));
  return { d, g, dt: TODAY, h: clock(), par: (PER[S.per] || {}).n || '', pay: v('pay'), prov: v('prov'), prix,
    vend: { nom: v('nom').toUpperCase(), pre: v('pre'), qual: 'Particulier', dom: v('dom') }, pid: { nat: v('nat'), num: v('num'), dt: v('pdt'), aut: v('aut') },
    objets: O.map((o, i) => { const q = k => ((o.querySelector(`[name="${k}"]`) || {}).value || '').trim(); const hs = q('hs') === '1', ser = q('ser').replace(/[\s-]/g, ''); return { n: numeroPlus(base, i), obj: q('obj'), ser, hs, sans: hs && !ser, ph: lirePhotos(q('phn')).length, phs: lirePhotos(q('phn')), etat: [q('etg'), q('etat')].filter(Boolean).join(' · '), prix: lot ? centimesLp(q('po')) : prix }; }) };
}
/* les lignes d'un même rachat : la ligne seule, ou tout son lot */
const lignesDuRachat = (d, y) => y.lot ? ((S.lpx || {})[d] || []).filter(z => z.lot && z.lot.de === y.lot.de && z.mg === y.mg).sort((a, b) => a.n.localeCompare(b.n, 'fr', { numeric: true })) : [y];
function bonDeLaLigne(d, y) {
  const Y = lignesDuRachat(d, y);
  return { d, g: y.mg, dt: y.dt, h: y.h || '', par: y.by || '', pay: y.pay, prov: y.prov || '', prix: y.lot ? y.lot.total : y.prix, vend: y.v, pid: y.v.pid,
    objets: Y.map(z => ({ n: z.n, obj: z.obj, ser: numeroDe(z) || '', hs: !!z.hs, sans: !numeroDe(z), ph: (z.photos || []).length, phs: (z.photos || []).map(p => p.f), etat: z.etat, prix: z.prix })) };
}
function celluleBon(d, y, peutJoindre) {
  if (y.v && y.v.pro) return '<small class="blk muted">Facture du vendeur</small>';
  const m = (y.compl || []).find(c => /bon de rachat/.test(c.tx));
  if (y.bon) return `<button type="button" class="lk lp-bonlk" data-a="lpbon" data-d="${d}" data-n="${esc(y.n)}">${ic('clip', 12)}Bon signé${y.lot ? ' (lot)' : ''}</button>` + (m ? `<small class="blk lp-mention">${ic('pen', 12)} Mention du ${fd(m.at.slice(0, 10))} par ${esc(m.by)} : bon joint</small>` : '');
  return `<span class="blk lp-bonko">${chip('Bon manquant', 'warn s')}${peutJoindre ? btn('Joindre', 'lpbonadd', { d, n: y.n }, 'q s') : ''}</span>`;
}
/* imprimer un bloc seul : il est copié dans une zone dédiée, le reste de la page ne s'imprime pas ; plusieurs pages possibles */
function imprimerBloc(html) {
  if (!html) return;
  let z = document.getElementById('impression');
  if (!z) { z = document.createElement('div'); z.id = 'impression'; document.body.appendChild(z); }
  z.innerHTML = html; document.body.classList.add('imprime');
  try { window.print(); } catch (e) { /* la maquette continue */ }
  setTimeout(() => { document.body.classList.remove('imprime'); z.innerHTML = ''; }, 400);
}
const imprimerBon = el => { const zone = (el && el.closest('.lp-bonv, .lp-bonv-d, #modal')) || document, b = zone.querySelector('.lp-bonp'); imprimerBloc(b ? b.outerHTML : ''); };
/* le formulaire : la case cochée exige le fichier ; décochée, on prévient */
CH.lpsig = affichage(el => { const box = el.closest('[data-lp-bon]'); box.querySelector('[data-lp-bonpj]').hidden = !el.checked; box.querySelector('[data-lp-bonsans]').hidden = el.checked; });
A.lpbonvoir = affichage((ds, el) => {
  const form = el.closest('form'), box = form.querySelector('[data-lp-bonv]');
  if (!box.hidden) { box.hidden = true; el.setAttribute('aria-expanded', 'false'); return; }
  const dessine = () => { box.innerHTML = bonHtml(bonDuFormulaire(form)) + `<div class="lp-bonv-a"><span class="muted small">Le bon se remplit avec le formulaire.</span><button type="button" class="b q s" data-a="lpbonprint">${hi('printer', 16)}Imprimer</button></div>`; };
  dessine(); box.hidden = false; el.setAttribute('aria-expanded', 'true');
  if (!form.dataset.bonSuit) { form.dataset.bonSuit = '1'; ecouter(form, 'input', affichage(() => { if (!box.hidden) dessine(); })); ecouter(form, 'change', affichage(e => { if (!box.hidden && e.target.name !== 'bon') dessine(); })); }
  box.scrollIntoView({ block: 'nearest' });
});
A.lpbonprint = affichage((ds, el) => imprimerBon(el));
/* voir le bon joint à une ligne */
A.lpbon = ecrit('transition.lpx', ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y || !y.bon) return;
  const m = (y.compl || []).find(c => /bon de rachat/.test(c.tx));
  openModal('Bon de rachat · ' + (y.lot ? 'lot n° ' + esc(y.lot.de) + ' à ' + esc(y.lot.a) : 'n° ' + esc(y.n)), `<div class="stack">
    <p class="lp-bonf">${ic('clip', 16)}<span><b>${esc(y.bon.f)}</b><small class="blk muted">${m ? 'Joint plus tard, en mention datée du ' + fd(m.at.slice(0, 10)) + ' par ' + esc(m.by) : 'Joint à l’inscription' + (y.bon.by ? ' par ' + esc(y.bon.by) : '') + ', le ' + fd(y.bon.at.slice(0, 10))}${y.lot ? ' · une seule pièce pour les ' + y.lot.nb + ' objets du lot' : ''}</small></span>${btn('Ouvrir le fichier', 'pdf', {}, 'q s')}</p>
    ${bonHtml(bonDeLaLigne(ds.d, y))}</div>`,
    btn('Fermer', 'mclose', {}, 'q') + `<button type="button" class="b p" data-a="lpbonprint">${hi('printer', 16)}Imprimer</button>`, 'wide');
});
/* joindre plus tard un bon signé : une mention datée, la ligne d'origine reste telle quelle */
A.lpbonadd = ecrit('transition.lpx', ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y || y.bon) return;
  if (estCab() || !inscritDansLeLivre(ds.d, y.mg)) return toast('Seul l’établissement qui a fait le rachat joint son bon signé.', 'warn');
  const Y = lignesDuRachat(ds.d, y);
  openModal('Joindre le bon de rachat signé', `<form data-f="lpbonadd" id="f-lpbonadd" class="stack" novalidate><input type="hidden" name="d" value="${ds.d}"><input type="hidden" name="n" value="${esc(y.n)}">
    ${lpRowMini(y)}${y.lot ? `<p class="muted small">${hi('cube', 14)} Lot de ${y.lot.nb} objets : le bon vaut pour les ${Y.length} lignes (n° ${esc(y.lot.de)} à ${esc(y.lot.a)}).</p>` : ''}
    <div class="lp-bon-pj"><span class="lb">Bon signé <i class="req" aria-hidden="true">*</i></span>${champBon()}</div>
    <details class="lp-bonv-d"><summary>${hi('doc-text', 16)} Voir le bon à faire signer</summary>${bonHtml(bonDeLaLigne(ds.d, y))}<div class="lp-bonv-a"><button type="button" class="b q s" data-a="lpbonprint">${hi('printer', 16)}Imprimer</button></div></details>
    <p class="muted small">${ic('shield', 14)} Le bon s’ajoute en mention datée : la ligne d’origine ne change pas.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lpbonadd">${ic('check', 16)}Joindre</button>`, 'wide');
});
F.lpbonadd = ecrit('transition.lpx', f => {
  const d = f.get('d'), y = ((S.lpx || {})[d] || []).find(z => z.n === f.get('n'));
  if (!y || y.bon || estCab() || !inscritDansLeLivre(d, y.mg)) { closeModal(); return; }
  const fic = f.get('bon'), nom = fic && fic.name ? String(fic.name) : '';
  if (!nom) return toast('Choisissez la photo ou le PDF du bon signé.', 'warn');
  if (!BON_OK.test(nom)) return toast('Le bon signé se joint en PDF ou en photo (JPG, PNG, HEIC).', 'warn');
  const at = stamp(), by = PER[S.per] ? PER[S.per].n : S.per, Y = lignesDuRachat(d, y);
  Y.forEach(z => { z.bon = { f: nom, at, by }; z.sig = 1; z.compl = (z.compl || []).concat({ at, by, tx: 'bon de rachat signé joint (' + nom + ')' }); });
  /* la facture d'achat créée par l'inscription reçoit le bon signé comme pièce */
  const Mb = etabData(d, y.mg), ach = y.ach && Mb.achats.find(a => a.id === y.ach); if (ach && !ach.piece) { ach.piece = nom; garderLeEtablissement(d, y.mg, Mb); }
  notify('cab:' + d, by + ' a joint le bon de rachat signé ' + (y.lot ? 'du lot n° ' + y.lot.de + ' à ' + y.lot.a : 'du rachat n° ' + y.n), { v: 'dos', d, t: 'stock', x: 'lp' });
  logA(d, 'a joint le bon de rachat signé ' + (y.lot ? 'du lot n° ' + y.lot.de + ' à ' + y.lot.a : 'du rachat n° ' + y.n) + ' au livre de police'); tick(1);
  closeModal(); toast('Bon signé joint en mention datée : la ligne d’origine reste visible.', 'ok'); render();
});

/* ------------------------------------------------------------------ l'état d'un objet racheté : des cases toutes prêtes
   Un état général (un seul choix) et des défauts (plusieurs) ; les précisions en texte libre.
   « Hors service » : acheté en l'état ; le numéro peut être illisible, il devient facultatif
   (s'il est saisi, il reste contrôlé). Il s'ajoute plus tard en mention datée ; la ligne d'origine ne change pas. */
const ETATS_GEN = ['Comme neuf', 'Très bon état', 'Bon état', 'État correct', 'Hors service'];
const ETATS_DEF = ['Écran rayé', 'Écran cassé', 'Dos cassé', 'Batterie usée', 'Traces d’oxydation'];
const AIDE_ETAT = 'Cochez l’état général et les défauts, puis précisez si besoin. « Hors service » : l’appareil est acheté en l’état ; si son numéro est illisible, l’IMEI devient facultatif. Décrivez alors bien l’objet (marque, modèle, couleur, marques visibles) ; le numéro s’ajoute plus tard en mention datée s’il devient lisible.';
const caseEtat = (e, gen) => `<label class="lp-chip${e === 'Hors service' ? ' hs' : ''}"><input type="checkbox" data-c="lpet" value="${esc(e)}"${gen ? ' data-g="1"' : ''}>${ic('check', 12)}<span>${esc(e)}</span></label>`;
const numeroDe = y => y.imei || y.sn || (y.numAj && y.numAj.ser) || '';
CH.lpet = affichage(el => {
  const o = el.closest('.lp-o'), form = o.closest('form');
  if (el.dataset.g && el.checked) o.querySelectorAll('[data-c="lpet"][data-g]').forEach(x => { if (x !== el) x.checked = false; });
  o.querySelectorAll('[data-c="lpet"]').forEach(x => x.closest('.lp-chip').classList.toggle('on', x.checked));
  const on = [...o.querySelectorAll('[data-c="lpet"]:checked')].map(x => x.value), hs = on.includes('Hors service'), ser = o.querySelector('[name="ser"]');
  o.querySelector('[name="etg"]').value = on.join(', ');
  o.querySelector('[name="hs"]').value = hs ? '1' : '0';
  ser.required = !hs; ser.placeholder = hs ? 'S’il est lisible (tiroir SIM, étiquette)' : '15 chiffres pour un IMEI';
  o.querySelector('.lp-fac').hidden = !hs; o.classList.toggle('lp-o-hs', hs);
  o.querySelector('.lp-opt').hidden = hs; o.querySelector('.lp-conseil').hidden = !hs;
  form.dispatchEvent(new Event('input'));
});
function horsService(d, y) {
  const num = numeroDe(y);
  if (!y.hs && num) return '';
  const aj = y.numAj, m = aj && (y.compl || []).find(c => /numéro ajouté/.test(c.tx));
  return `<small class="blk lp-hsl">${y.hs ? chip('Hors service', 'warn s') : ''}${!y.imei && !y.sn ? chip('Sans numéro', 's') : ''}</small>`
    + (aj ? `<small class="blk lp-mention">${ic('pen', 12)} Mention du ${fd((m ? m.at : aj.at).slice(0, 10))} par ${esc(aj.by)} : ${aj.imei ? 'IMEI' : 'n° de série'} ${esc(aj.ser)} ajouté</small>` : '');
}
/* sous l'objet : ses photos, et ce qu'on peut encore ajouter (le numéro, des photos) */
function actionsObjet(d, y, peut) {
  const h = (!numeroDe(y) && peut ? btn('Ajouter le n°', 'lpnumadd', { d, n: y.n }, 'q s') : '') + photosDe(d, y, peut);
  return h ? `<div class="lp-oa">${h}</div>` : '';
}
A.lpnumadd = affichage(ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y || numeroDe(y)) return;
  if (estCab() || !inscritDansLeLivre(ds.d, y.mg)) return toast('Seul l’établissement qui a fait le rachat complète sa ligne.', 'warn');
  openModal('Ajouter le numéro de l’objet', `<form data-f="lpnumadd" id="f-lpnumadd" class="stack" novalidate><input type="hidden" name="d" value="${ds.d}"><input type="hidden" name="n" value="${esc(y.n)}">
    ${lpRowMini(y)}
    <label class="fl"><span>IMEI ou numéro de série</span><input name="ser" required inputmode="numeric" placeholder="15 chiffres pour un IMEI (*#06#)" autocomplete="off"></label>
    <p class="muted small">${ic('shield', 14)} Le numéro s’ajoute en mention datée : la ligne d’origine ne change pas.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lpnumadd">${ic('check', 16)}Ajouter</button>`);
});
F.lpnumadd = ecrit('transition.lpx', f => {
  const d = f.get('d'), y = ((S.lpx || {})[d] || []).find(z => z.n === f.get('n'));
  if (!y || numeroDe(y) || estCab() || !inscritDansLeLivre(d, y.mg)) { closeModal(); return; }
  const ser = String(f.get('ser') || '').replace(/[\s-]/g, ''), estImei = /^\d+$/.test(ser);
  if (!ser) return toast('Indiquez l’IMEI ou le numéro de série.', 'warn');
  if (estImei && !imeiValide(ser)) return toast('Cet IMEI n’est pas valide : il faut 15 chiffres avec une clé de contrôle exacte (tapez *#06# sur le téléphone).', 'warn');
  const y0 = ((S.lpx || {})[d] || []).find(z => z !== y && numeroDe(z) === ser);
  if (y0) return toast('Ce numéro est déjà inscrit au livre (n° ' + y0.n + ') : vérifiez qu’il ne s’agit pas du même appareil.', 'warn');
  const at = stamp(), by = PER[S.per] ? PER[S.per].n : S.per;
  y.numAj = { ser, imei: estImei, at, by };
  y.compl = (y.compl || []).concat({ at, by, tx: 'numéro ajouté : ' + (estImei ? 'IMEI ' : 'n° de série ') + ser });
  const o = ((S.regx || {})[d] || []).find(x => x.lp === y.n); if (o) { if (estImei) o.imei = ser; else o.sn = ser; o.sansNum = 0; }
  notify('cab:' + d, by + ' a ajouté le numéro de l’objet du rachat n° ' + y.n, { v: 'dos', d, t: 'stock', x: 'lp' });
  logA(d, 'a ajouté le numéro de l’objet du rachat n° ' + y.n + ' au livre de police'); tick(1);
  closeModal(); toast('Numéro ajouté en mention datée : la ligne d’origine reste visible.', 'ok'); render();
});

/* ------------------------------------------------------------------ les photos d'un objet racheté (facultatives)
   Elles prouvent l'état, surtout d'un appareil hors service ou dont le numéro est illisible.
   Dix au plus par objet. Ajoutées après l'inscription : en mention datée, la ligne d'origine ne change pas.
   Dans la maquette, seules les photos choisies pendant la visite s'affichent ; les autres montrent leur nom. */
Object.assign(ICONS, { 'h-camera': '<path d="M6.827 6.175A2.31 2.31 0 0 1 5.186 7.23c-.38.054-.757.112-1.134.175C2.999 7.58 2.25 8.507 2.25 9.574V18a2.25 2.25 0 0 0 2.25 2.25h15A2.25 2.25 0 0 0 21.75 18V9.574c0-1.067-.75-1.994-1.802-2.169a47.865 47.865 0 0 0-1.134-.175 2.31 2.31 0 0 1-1.64-1.055l-.822-1.316a2.192 2.192 0 0 0-1.736-1.039 48.774 48.774 0 0 0-5.232 0 2.192 2.192 0 0 0-1.736 1.039l-.821 1.316Z"/><path d="M16.5 12.75a4.5 4.5 0 1 1-9 0 4.5 4.5 0 0 1 9 0ZM18.75 10.5h.008v.008h-.008V10.5Z"/>' });
const PHOTOS_MAX = 10, PHOTO_OK = /\.(jpe?g|png|heic|heif|webp)$/i, PHOTOS_VUES = {};
const lirePhotos = t => { try { const a = JSON.parse(t || '[]'); return Array.isArray(a) ? a.map(String) : []; } catch (e) { return []; } };
const champPhotos = (cons = false) => `<div class="fl lp-photos"><span>Photos de l’objet <em class="lp-opt"${cons ? ' hidden' : ''}>· facultatif</em><em class="lp-conseil"${cons ? '' : ' hidden'}>· conseillé : elles prouvent l’état</em></span>
  <div class="lp-ph-l"><label class="lp-ph-add"><input type="file" accept="image/*,.heic" multiple data-c="lpph" aria-label="Ajouter des photos de l’objet">${hi('camera', 20)}<span>Ajouter</span></label></div>
  <input type="hidden" name="phn" value="[]"></div>`;
const vignette = (f, retirable) => `<figure class="lp-ph" data-f="${esc(f)}">${PHOTOS_VUES[f] ? `<img src="${PHOTOS_VUES[f]}" alt="">` : `<span class="lp-ph-vide">${hi('camera', 18)}</span>`}<figcaption>${esc(f)}</figcaption>${retirable ? `<button type="button" class="lp-ph-x" data-a="lpphdel" aria-label="Retirer la photo ${esc(f)}">${ic('x', 12)}</button>` : ''}</figure>`;
function photosDuChamp(box) { box.querySelector('[name="phn"]').value = JSON.stringify([...box.querySelectorAll('.lp-ph')].map(x => x.dataset.f)); const form = box.closest('form'); if (form) form.dispatchEvent(new Event('input')); }
CH.lpph = affichage(el => {
  const box = el.closest('.lp-photos'), liste = box.querySelector('.lp-ph-l'), add = liste.querySelector('.lp-ph-add');
  let n = liste.querySelectorAll('.lp-ph').length, refus = 0, trop = 0;
  for (const f of [...(el.files || [])]) {
    if (!(/^image\//.test(f.type) || PHOTO_OK.test(f.name))) { refus++; continue; }
    if (n >= PHOTOS_MAX) { trop++; continue; }
    try { PHOTOS_VUES[f.name] = URL.createObjectURL(f); } catch (e) { /* aperçu impossible : le nom suffit */ }
    add.insertAdjacentHTML('beforebegin', vignette(f.name, true)); n++;
  }
  el.value = '';
  if (refus) toast('Les photos se joignent en JPG, PNG ou HEIC.', 'warn');
  if (trop) toast('Dix photos au plus par objet.', 'warn');
  photosDuChamp(box);
});
A.lpphdel = affichage((ds, el) => { const box = el.closest('.lp-photos'); el.closest('.lp-ph').remove(); photosDuChamp(box); });
function photosDe(d, y, peut) {
  const P = y.photos || [];
  if (P.length) return `<button type="button" class="lk lp-bonlk lp-phlk" data-a="lpph" data-d="${d}" data-n="${esc(y.n)}">${hi('camera', 13)}${plur(P.length, 'photo', 'photos')}</button>`;
  return peut && (y.hs || !numeroDe(y)) ? btn(hi('camera', 14) + 'Ajouter des photos', 'lpphadd', { d, n: y.n }, 'q s') : '';
}
A.lpph = affichage(ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y || !(y.photos || []).length) return;
  const peut = !estCab() && !MIRV && inscritDansLeLivre(ds.d, y.mg), m = (y.compl || []).filter(c => /photo/.test(c.tx));
  openModal('Photos de l’objet · n° ' + esc(y.n), `<div class="stack"><p class="muted small" style="margin:0">${esc(y.obj)}${y.etat ? ' · ' + esc(y.etat) : ''}</p>
    <div class="lp-ph-l lp-ph-voir">${y.photos.map(p => vignette(p.f, false)).join('')}</div>
    <p class="muted small" style="margin:0">${y.photos[0].by ? 'Jointes à l’inscription par ' + esc(y.photos[0].by) + ', le ' + fd(y.photos[0].at.slice(0, 10)) : ''}${m.map(c => `<span class="blk">${ic('pen', 12)} Mention du ${fd(c.at.slice(0, 10))} par ${esc(c.by)} : ${esc(c.tx)}</span>`).join('')}</p></div>`,
    btn('Fermer', 'mclose', {}, 'q') + (peut && y.photos.length < PHOTOS_MAX ? btn(hi('camera', 16) + 'Ajouter des photos', 'lpphadd', { d: ds.d, n: y.n }, 'p') : ''), 'wide');
});
A.lpphadd = affichage(ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y) return;
  if (estCab() || !inscritDansLeLivre(ds.d, y.mg)) return toast('Seul l’établissement qui a fait le rachat ajoute des photos à sa ligne.', 'warn');
  openModal('Ajouter des photos de l’objet', `<form data-f="lpphadd" id="f-lpphadd" class="stack" novalidate><input type="hidden" name="d" value="${ds.d}"><input type="hidden" name="n" value="${esc(y.n)}">
    ${lpRowMini(y)}${champPhotos(!!(y.hs || !numeroDe(y)))}
    <p class="muted small">${ic('shield', 14)} Les photos s’ajoutent en mention datée : la ligne d’origine ne change pas.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lpphadd">${ic('check', 16)}Ajouter</button>`);
});
F.lpphadd = ecrit('transition.log', f => {
  const d = f.get('d'), y = ((S.lpx || {})[d] || []).find(z => z.n === f.get('n'));
  if (!y || estCab() || !inscritDansLeLivre(d, y.mg)) { closeModal(); return; }
  const P = lirePhotos(f.get('phn')), deja = (y.photos || []).length;
  if (!P.length) return toast('Choisissez au moins une photo.', 'warn');
  if (deja + P.length > PHOTOS_MAX) return toast('Dix photos au plus par objet : il en a déjà ' + deja + '.', 'warn');
  const at = stamp(), by = PER[S.per] ? PER[S.per].n : S.per;
  y.photos = (y.photos || []).concat(P.map(x => ({ f: x, at, by })));
  y.compl = (y.compl || []).concat({ at, by, tx: plur(P.length, 'photo ajoutée', 'photos ajoutées') });
  logA(d, 'a ajouté ' + plur(P.length, 'photo', 'photos') + ' de l’objet du rachat n° ' + y.n + ' au livre de police'); tick(1);
  closeModal(); toast(plur(P.length, 'photo ajoutée', 'photos ajoutées') + ' en mention datée.', 'ok'); render();
});

/* ------------------------------------------------------------------ le vendeur : un particulier, ou un professionnel avec sa facture
   Un professionnel vend avec une facture : elle se lie à une facture d'achat déjà saisie dans « Factures d'achat »,
   ou se joint (PDF ou photo, avec son numéro et sa date). Elle remplace la pièce d'identité et le bon de rachat.
   Sa TVA décide de la revente : pas de TVA (vendu sous le régime de la marge) → revente sur la marge ;
   TVA facturée → TVA déductible, revente en TVA normale. */
const AIDE_PRO = 'Un professionnel vend avec une facture : saisissez-la d’abord dans « Factures d’achat », avec une ligne « Lot d’occasion » (sa description et son total, même sans le nombre d’objets), validez-la, puis choisissez-la ici. Chaque objet inscrit y prend sa part du prix et entre en stock, une seule fois. Elle remplace la pièce d’identité et le bon de rachat.';
const AIDE_TVA_PRO = 'Pas de TVA sur la facture (le vendeur applique le régime de la marge) : l’objet se revend sur la marge. TVA facturée : elle se déduit, et l’objet se revend en TVA normale.';
const sansPieceLp = y => !(y.v && (y.v.pid || y.v.pro));
const etabDuLivre = (d, g) => etabData(d, g);
const choixVendeur = () => `<div class="lp-seg" role="radiogroup" aria-label="Le vendeur est">${[['part', 'Particulier'], ['pro', 'Professionnel']].map(([v, l], i) => `<label class="lp-segi${i ? '' : ' on'}"><input type="radio" name="vq" value="${v}"${i ? '' : ' checked'} data-c="lpvq">${l}</label>`).join('')}${bulleInfo(AIDE_PRO, 'un vendeur professionnel')}</div>`;
/* les lots à inscrire d'un fournisseur : une facture d'achat validée, sa ligne de lot, ce qui reste à inscrire */
function optionsFactures(d, g, four) {
  const M = etabDuLivre(d, g);
  return lotsAInscrire(M, four).sort((u, v) => (v.a.date || '').localeCompare(u.a.date || '')).map(({ a, l }) => `<option value="${esc(a.id + '|' + l.k)}" data-reste="${resteDuLot(l)}" data-tva="${l.t ? 'normal' : 'marge'}">${esc(a.num)} · n° ${esc(a.numF)} du ${fd(a.date)} · ${esc(l.nom)} · reste ${enEuros(resteDuLot(l))}${l.t ? '' : ' (sans TVA)'}</option>`).join('');
}
function blocPro(d, g) {
  const M = etabDuLivre(d, g), avec = new Set(lotsAInscrire(M).map(x => x.a.four)), F_ = M.fours.filter(x => !x.arch && avec.has(x.id));
  if (!F_.length) return `<div class="lp-pro" data-lp-pro hidden data-d="${d}" data-g="${g}"><p class="lp-provide">${ic('warn', 14)}<span>Aucune facture d’achat n’a de lot à inscrire. Saisissez d’abord la facture du professionnel dans « Factures d’achat », avec une ligne « Lot d’occasion », validez-la, puis inscrivez le lot ici.</span></p></div>`;
  return `<div class="lp-pro" data-lp-pro hidden data-d="${d}" data-g="${g}">
    <label class="fl"><span>Fournisseur</span><select name="four" data-c="lpfour">${F_.map(x => `<option value="${esc(x.id)}">${esc(x.nom)}</option>`).join('')}</select></label>
    ${blocRepresentant()}
    <label class="fl"><span class="lp-etat-l">Sa facture d’achat, avec le lot${bulleInfo(AIDE_PRO, 'la facture du professionnel')}</span><select name="fach" data-c="lplot">${optionsFactures(d, g, F_[0].id)}</select></label>
    <p class="lp-lotinfo" data-lp-lotinfo></p>
  </div>`;
}
/* le lot choisi : le prix du rachat est ce qui reste à inscrire (ou une partie, pour un gros lot inscrit en plusieurs fois) */
function lotChoisi(form) {
  const sel = form.querySelector('[name="fach"]'), info = form.querySelector('[data-lp-lotinfo]'), o = sel && sel.selectedOptions[0];
  if (!o || !info) return;
  const reste = +o.dataset.reste, prix = form.querySelector('[name="prix"]');
  if (prix) prix.value = n2(reste);
  info.innerHTML = `${ic('info', 14)} Reste à inscrire sur ce lot : <b>${eur(reste)}</b>${o.dataset.tva === 'normal' ? ' TTC (TVA facturée : revente en TVA normale)' : ' (sans TVA : revente sur la marge)'}. Chaque objet y prend sa part ; un gros lot peut s’inscrire en plusieurs fois.`;
  lpReste(form);
}
const segOn = el => el.closest('.lp-seg').querySelectorAll('.lp-segi').forEach(x => x.classList.toggle('on', x.querySelector('input').checked));
CH.lpvq = affichage(el => {
  const form = el.closest('form'), pro = el.value === 'pro' && el.checked;
  segOn(el);
  form.querySelectorAll('[data-lp-part]').forEach(x => { x.hidden = pro; });
  form.querySelectorAll('[data-lp-pro]').forEach(x => { x.hidden = !pro; });
  if (pro) lotChoisi(form);
  form.dispatchEvent(new Event('input'));
});
CH.lpfour = ecrit('transition.md', el => {
  const box = el.closest('[data-lp-pro]');
  box.querySelector('[name="fach"]').innerHTML = optionsFactures(box.dataset.d, box.dataset.g, el.value);
  lotChoisi(el.closest('form'));
});
CH.lplot = affichage(el => lotChoisi(el.closest('form')));
CH.lpfmode = affichage(el => {
  const box = el.closest('[data-lp-pro]'), pj = box.querySelector('[name="fmode"][value="pj"]').checked;
  segOn(el);
  box.querySelector('[data-lp-flien]').hidden = pj; box.querySelector('[data-lp-fpj]').hidden = !pj;
});
/* lit le vendeur professionnel : un message si quelque chose manque, sinon le vendeur, sa facture et le fournisseur à créer */
function vendeurPro(f, d, g) {
  const v = k => (f.get(k) || '').toString().trim(), M = etabDuLivre(d, g), four = M.fours.find(x => x.id === v('four'));
  if (!four) return 'Saisissez d’abord la facture d’achat du lot dans « Factures d’achat », validez-la, puis choisissez-la ici.';
  const rp = representantDu(f);
  if (typeof rp === 'string') return rp;
  const [ach, ligne] = v('fach').split('|'), a = M.achats.find(x => x.id === ach && x.four === four.id && x.st === 'validee'), l = a && a.L.find(x => x.k === ligne && estLot(x));
  if (!l || resteDuLot(l) <= 0) return 'Choisissez la facture d’achat du lot à inscrire.';
  const fac = { mode: 'lien', ach: a.id, ligne: l.k, lot: l.nom, reste: resteDuLot(l), num: a.num, numF: a.numF, date: a.date, ttc: a.ttc, four: four.id, fourNom: four.nom, tva: l.t ? 'normal' : 'marge' };
  return { vend: Object.assign({ pro: 1, nom: four.nom, pre: '', qual: 'Professionnel', dom: four.adr || four.ville || '', siret: four.siret || '', four: four.id }, rp ? { rep: rp } : {}), fac, creer: null };
}
/* à l'inscription : le fournisseur créé rejoint « Fournisseurs » ; la facture liée sait quelles lignes du livre elle couvre */
function inscrireLePro(d, g, vpro, n0, nDer) {
  const M = etabDuLivre(d, g);
  if (vpro.creer && !M.fours.some(x => x.id === vpro.creer.id)) M.fours.push(vpro.creer);
  if (vpro.fac.mode === 'lien') { const a = M.achats.find(x => x.id === vpro.fac.ach); if (a) a.livre = (a.livre || []).concat({ de: n0, a: nDer, mg: g }); }
}
const vendeurProHtml = y => `<b>${esc(y.v.nom)}</b> ${chip('Professionnel', 'info s')}<small class="blk muted">${esc([y.v.siret ? 'SIRET ' + y.v.siret : '', y.v.dom].filter(Boolean).join(' · '))}</small>${y.v.rep ? `<small class="blk lp-repl">${hi('user', 14)}Présent : ${esc(texteRepresentant(y.v.rep))}</small>` : ''}`;
function factureHtml(d, y) {
  const F_ = y.fac || {};
  return `<button type="button" class="lk lp-bonlk" data-a="lpfac" data-d="${d}" data-n="${esc(y.n)}">${ic('clip', 12)}${F_.mode === 'lien' ? 'Facture d’achat ' + esc(F_.num || 'brouillon') : 'Facture jointe'}</button><small class="blk muted">n° ${esc(F_.numF || '')} du ${F_.date ? fd(F_.date) : '—'} · ${F_.tva === 'normal' ? 'TVA déductible' : 'sans TVA (marge)'}</small>`;
}
A.lpfac = affichage(ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y || !y.fac) return;
  const F_ = y.fac, lien = F_.mode === 'lien', aller = lien && !estCab() && !MIRV && isSoc();
  openModal('Facture du vendeur · ' + (y.lot ? 'lot n° ' + esc(y.lot.de) + ' à ' + esc(y.lot.a) : 'n° ' + esc(y.n)), `<div class="stack">
    <p class="lp-bonf">${ic('clip', 16)}<span><b>${lien ? 'Facture d’achat ' + esc(F_.num || '(brouillon)') : esc(F_.f)}</b><small class="blk muted">${lien ? 'Liée à la facture déjà saisie dans « Factures d’achat »' : 'Jointe à l’inscription'}${y.by ? ' par ' + esc(y.by) : ''}, le ${fd(y.dt)}</small></span>${lien ? (aller ? `<button type="button" class="b q s" data-a="go" data-r="${esc(JSON.stringify({ v: 'm', g: y.mg, t: 'achats', x: F_.ach }))}">Ouvrir la facture d’achat</button>` : '') : btn('Ouvrir le fichier', 'pdf', {}, 'q s')}</p>
    <ul class="kv"><li><span>Fournisseur</span><b>${esc(F_.fourNom || y.v.nom)}</b></li><li><span>SIRET</span><span>${esc(y.v.siret || '—')}</span></li>${y.v.rep ? `<li><span>Représentant présent</span><span>${esc(texteRepresentant(y.v.rep))}</span></li>` : ''}<li><span>N° de sa facture</span><span>${esc(F_.numF || '')}</span></li><li><span>Du</span><span>${F_.date ? fd(F_.date) : '—'}</span></li>${lien ? `<li><span>Montant de la facture</span><span>${enEuros(F_.ttc)}</span></li>` : ''}<li><span>TVA</span><span>${F_.tva === 'normal' ? 'Facturée : déductible, revente en TVA normale' : 'Pas de TVA : revente sur la marge'}</span></li><li><span>Inscrit au livre</span><span>${y.lot ? 'n° ' + esc(y.lot.de) + ' à ' + esc(y.lot.a) + ' · ' + eur(y.lot.total) : 'n° ' + esc(y.n) + ' · ' + eur(y.prix)}</span></li></ul></div>`,
    btn('Fermer', 'mclose', {}, 'q'));
});

/* ------------------------------------------------------------------ le représentant présent d'un vendeur professionnel (facultatif)
   La facture du professionnel identifie le vendeur. La personne venue pour lui peut être notée en plus :
   nom, prénoms, fonction, et sa pièce d'identité si elle a été relevée. */
const AIDE_REP = 'Facultatif. La facture identifie le professionnel ; vous pouvez noter en plus la personne venue pour lui, et sa pièce d’identité si vous l’avez relevée.';
const blocRepresentant = () => `<div class="lp-rep">
    <div class="lp-bon-l"><label class="fi-chk"><input type="checkbox" name="rep" value="1" data-c="lprep"> Représentant présent</label><em class="lp-opt">facultatif</em>${bulleInfo(AIDE_REP, 'le représentant présent')}</div>
    <div class="lp-repf" data-lp-repf hidden>
      <div class="fgrid"><label class="fl"><span>Nom</span><input name="rnom" autocomplete="off"></label><label class="fl"><span>Prénoms</span><input name="rpre" autocomplete="off"></label></div>
      <div class="fgrid"><label class="fl"><span>Fonction</span><input name="rfn" placeholder="Gérant, salarié, livreur…"></label><label class="fl"><span>Sa pièce d’identité</span><select name="rnat" data-c="lprnat"><option value="">Non relevée</option>${PIECES.map(x => `<option>${x}</option>`).join('')}</select></label></div>
      <div class="fgrid" data-lp-rnum hidden><label class="fl"><span>N° de la pièce</span><input name="rnum" autocomplete="off"></label><span></span></div>
    </div>
  </div>`;
CH.lprep = affichage(el => { el.closest('.lp-rep').querySelector('[data-lp-repf]').hidden = !el.checked; });
CH.lprnat = affichage(el => { el.closest('.lp-repf').querySelector('[data-lp-rnum]').hidden = !el.value; });
/* lit le représentant : rien si la case n'est pas cochée, un message s'il manque quelque chose */
function representantDu(f) {
  if (!f.get('rep')) return null;
  const v = k => (f.get(k) || '').toString().trim();
  if (!v('rnom')) return 'Indiquez le nom du représentant présent, ou décochez la case.';
  const r = { nom: v('rnom').toUpperCase(), pre: v('rpre'), fn: v('rfn') };
  if (v('rnat')) {
    if (!v('rnum')) return 'Indiquez le numéro de sa pièce d’identité, ou choisissez « Non relevée ».';
    r.pid = { nat: v('rnat'), num: v('rnum') };
  }
  return r;
}
const texteRepresentant = r => [[r.nom, r.pre].filter(Boolean).join(' ') + (r.fn ? ', ' + r.fn : ''), r.pid ? r.pid.nat + ' n° ' + r.pid.num : ''].filter(Boolean).join(' · ');

/* ------------------------------------------------------------------ la fiche d'un rachat : tout ce qui a été saisi, à voir et à imprimer
   Un bouton sur chaque ligne du livre (et le n° d'ordre). Pour un lot, la fiche reprend tout le rachat :
   le vendeur, chaque objet avec ses photos, le prix payé en une fois. Les photos s'impriment avec la fiche,
   comme avec le bon de rachat. La fiche se lit seulement : une ligne du livre ne se modifie pas. */
const photoImprimable = f => `<figure class="lp-pp">${PHOTOS_VUES[f] ? `<img src="${PHOTOS_VUES[f]}" alt="Photo ${esc(f)}">` : `<span class="lp-pp-v">${hi('camera', 22)}</span>`}<figcaption>${esc(f)}</figcaption></figure>`;
const photosImprimables = P => P && P.length ? `<div class="lp-pp-l">${P.map(photoImprimable).join('')}</div>` : '';
function annexePhotos(objets, lot) {
  const O = objets.filter(o => (o.phs || []).length);
  if (!O.length) return '';
  return `<section class="lp-bonp-ann"><h4>Annexe : photos ${lot ? 'des objets' : 'de l’objet'}</h4>${O.map(o => `${lot ? `<p class="lp-pp-t"><span class="mono">n° ${esc(o.n)}</span> · ${esc(o.obj || '')}</p>` : ''}${photosImprimables(o.phs)}`).join('')}</section>`;
}
const PAY_FI = { esp: 'Espèces', vir: 'Virement', chq: 'Chèque' };
const pieceTexte = p => p ? `${esc(p.nat)} n° ${esc(p.num)}${p.dt ? ', délivrée le ' + fd(p.dt) : ''}${p.aut ? ' par ' + esc(p.aut) : ''}` : '';
function factureTexte(y) {
  const F_ = y.fac || {};
  return `${F_.mode === 'lien' ? 'Facture d’achat ' + esc(F_.num || '(brouillon)') + ', liée à « Factures d’achat »' : 'Jointe : ' + esc(F_.f || '')}<span class="blk">n° ${esc(F_.numF || '')} du ${F_.date ? fd(F_.date) : '—'}${F_.mode === 'lien' && F_.ttc != null ? ' · ' + enEuros(F_.ttc) : ''} · ${F_.tva === 'normal' ? 'TVA facturée : déductible, revente en TVA normale' : 'pas de TVA : revente sur la marge'}</span>`;
}
function ficheRachat(d, y) {
  const Y = lignesDuRachat(d, y), lot = Y.length > 1, D = DOS[d] || {}, v = y.v || {}, pro = !!v.pro;
  const L = (l, val) => val ? `<div><dt>${l}</dt><dd>${val}</dd></div>` : '';
  const ko = t => `<span class="lp-fi-ko">${t}</span>`;
  const nums = lot ? `n° ${esc(Y[0].n)} à ${esc(Y[Y.length - 1].n)}` : `n° ${esc(y.n)}`;
  const vend = pro
    ? L('Dénomination', esc(v.nom)) + L('Qualité', chip('Professionnel', 'info s')) + L('SIRET', esc(v.siret || '—')) + L('Siège', esc(v.dom || '—')) + (v.rep ? L('Représentant présent', esc(texteRepresentant(v.rep))) : '') + L('Sa facture', factureTexte(y))
    : L('Nom et prénoms', esc([v.nom, v.pre].filter(Boolean).join(' '))) + L('Qualité', chip(esc(v.qual || 'Particulier'), 'qp s')) + L('Domicile', esc(v.dom || '—')) + L('Pièce d’identité', v.pid ? pieceTexte(v.pid) + suiteDeLaPiece(v.pid) : ko('Manquante')) + (y.achNum ? L('Facture d’achat', esc(y.achNum) + '<span class="blk muted">Créée par l’inscription : son n° de facture est le n° de police</span>') : '');
  const ctl = z => z.chk ? 'Contrôlé par le cabinet' + (z.chkAt ? ' le ' + fd(String(z.chkAt).slice(0, 10)) : '') + (z.chkBy && PER[z.chkBy] ? ' (' + esc(PER[z.chkBy].n) + ')' : '') : sansPieceLp(z) ? ko('Pièce manquante') : 'À contrôler par le cabinet';
  const objet = z => {
    const num = z.imei || z.sn, P = (z.photos || []).map(p => p.f);
    const numTx = num ? `<span class="mono">${esc(num)}</span>` : 'Illisible au rachat (hors service)' + (z.numAj ? `<span class="blk">Ajouté le ${fd(z.numAj.at.slice(0, 10))} par ${esc(z.numAj.by)} : <span class="mono">${esc(z.numAj.ser)}</span></span>` : '');
    return `<section class="lp-fi-o"><div class="lp-fi-oh"><span class="mono">${esc(z.n)}</span><b>${esc(z.obj)}</b>${z.hs ? '<span class="lp-fi-tag">Hors service</span>' : ''}</div>
      <dl>${L(z.imei ? 'IMEI' : z.sn ? 'N° de série' : 'IMEI ou n° de série', numTx)}${L('État', esc(z.etat || '—'))}${lot ? L('Sa part du prix', eur(z.prix)) : ''}${L('Contrôle', ctl(z))}</dl>
      ${P.length ? `<p class="lp-pp-t">${plur(P.length, 'photo', 'photos')} de l’objet</p>${photosImprimables(P)}` : ''}</section>`;
  };
  const vus = new Set(), M = [];
  Y.forEach(z => (z.compl || []).forEach(c => { const k = c.at + '|' + c.tx; if (vus.has(k)) return; vus.add(k); M.push(Object.assign({ n: lot && !Y.every(w => (w.compl || []).some(x => x.at === c.at && x.tx === c.tx)) ? z.n : '' }, c)); }));
  M.sort((a, b) => String(a.at).localeCompare(String(b.at)));
  const bon = pro ? L('Bon de rachat', 'Remplacé par la facture du vendeur')
    : y.bon ? L('Bon signé', `${esc(y.bon.f)}<span class="blk">joint le ${fd(String(y.bon.at).slice(0, 10))}${y.bon.by ? ' par ' + esc(y.bon.by) : ''}${lot ? ', pour les ' + Y.length + ' objets du lot' : ''}</span>`)
    : L('Bon signé', ko('Manquant'));
  const qui = (PER[S.per] || {}).n || '';
  return `<article class="lp-bonp lp-fiche" aria-label="Fiche du rachat">
    <header><div><b>Fiche du rachat</b><span>${lot ? 'Lot de ' + Y.length + ' objets · ' : ''}${nums} au livre de police</span></div><div class="lp-bonp-soc"><b>${esc(D.nom || '')}</b><span>${esc(libEtab(d, y.mg))}${D.siren ? ' · SIREN ' + esc(D.siren) : ''}</span></div></header>
    <p class="lp-bonp-dt">Inscrit le ${fd(y.dt)}${y.h ? ' à ' + esc(y.h) : ''}${y.by ? ' par ' + esc(y.by) : ''}</p>
    <h4>Le vendeur</h4><dl>${vend}</dl>
    <h4>${lot ? 'Les objets' : 'L’objet'}</h4>${Y.map(objet).join('')}
    <h4>Le prix</h4><dl>${L(lot ? 'Prix total du lot' : 'Prix', eur(lot ? y.lot.total : y.prix))}${L('Règlement', PAY_FI[y.pay] || esc(y.pay || ''))}${L('Provenance déclarée', esc(y.prov || ''))}</dl>
    <h4>${pro ? 'La pièce du rachat' : 'Le bon de rachat'}</h4><dl>${bon}</dl>
    ${M.length ? `<h4>Mentions datées</h4><ul class="lp-fi-m">${M.map(c => `<li>Le ${fd(String(c.at).slice(0, 10))}${String(c.at).length > 15 ? ' à ' + String(c.at).slice(11, 16) : ''}, par ${esc(c.by)}${c.n ? ' (n° ' + esc(c.n) + ')' : ''} : ${esc(c.tx)}</li>`).join('')}</ul>` : ''}
    <small>Fiche tirée du livre de police le ${fd(TODAY)} à ${clock()}${qui ? ' par ' + esc(qui) : ''}. Une ligne du livre ne se modifie pas : toute correction y figure en mention datée. Données visibles par la société et son cabinet, conservées dix ans, puis effacées.</small>
  </article>`;
}
A.lpfiche = ecrit('transition.lpx', ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y) return;
  const pro = !!(y.v && y.v.pro);
  openModal('Fiche du rachat · ' + (y.lot ? 'lot n° ' + esc(y.lot.de) + ' à ' + esc(y.lot.a) : 'n° ' + esc(y.n)), `<div class="stack">${ficheRachat(ds.d, y)}</div>`,
    btn('Fermer', 'mclose', {}, 'q') + (pro ? '' : `<button type="button" class="b q" data-a="lpbonimp" data-d="${ds.d}" data-n="${esc(y.n)}">${hi('doc-text', 16)}Imprimer le bon de rachat</button>`) + `<button type="button" class="b p" data-a="lpficheimp">${hi('printer', 16)}Imprimer la fiche</button>`, 'wide');
});
A.lpficheimp = affichage(() => { const f = document.querySelector('#modal .lp-fiche'); if (f) imprimerBloc(f.outerHTML); });
A.lpbonimp = ecrit('transition.lpx', ds => { const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (y && !(y.v && y.v.pro)) imprimerBloc(bonHtml(bonDeLaLigne(ds.d, y))); });

/* ------------------------------------------------------------------ le récépissé de la déclaration préalable : le fichier
   Joint en PDF ou en photo, à la première saisie, au changement, ou plus tard (« Joindre le récépissé »).
   On le revoit et on l'imprime depuis l'en-tête du livre. Rien ne s'efface : un fichier remplacé reste dans l'historique.
   Dans la maquette, seuls les fichiers choisis pendant la visite s'affichent ; les autres montrent leur nom. */
const AIDE_RECEP = 'Joignez le récépissé remis par la préfecture : vous le retrouvez ici pour le montrer ou l’imprimer lors d’un contrôle.';
const RECEP_VUS = {}, IMAGE_VUE = /\.(jpe?g|png|webp)$/i;
const champRecepisse = decl => `<div class="lp-bon-pj"><span class="lb">Le récépissé <em class="lp-opt">· PDF ou photo, conseillé</em>${bulleInfo(AIDE_RECEP, 'le récépissé')}</span><label class="fi-file lp-file"><input type="file" name="rpj" accept=".pdf,.jpg,.jpeg,.png,.heic" data-c="fifile" aria-label="Récépissé de la déclaration préalable : PDF ou photo"><span>${ic('clip', 16)} PDF ou photo du récépissé · <b>Parcourir</b></span></label>${decl && decl.piece ? `<small class="muted">Fichier actuel : ${esc(decl.piece.f)}. Pour une erreur de saisie, il reste joint si vous n’en choisissez pas d’autre.</small>` : ''}</div>`;
/* lit le fichier choisi : rien, un message, ou la pièce à garder */
function fichierRecepisse(f) {
  const fic = f.get('rpj'), nom = fic && fic.name ? String(fic.name) : '';
  if (!nom) return null;
  if (!BON_OK.test(nom)) return 'Le récépissé se joint en PDF ou en photo (JPG, PNG, HEIC).';
  try { RECEP_VUS[nom] = URL.createObjectURL(fic); } catch (e) { /* aperçu impossible : le nom suffit */ }
  return { f: nom, at: stamp(), by: PER[S.per].n };
}
function joindreRecepisse(d, decl, pj) {
  const avant = decl.piece;
  if (avant) decl.piecesAvant = (decl.piecesAvant || []).concat(Object.assign({}, avant, { fin: TODAY, par: PER[S.per].n }));
  decl.piece = pj;
  logA(d, (avant ? 'a remplacé le fichier du récépissé de la déclaration préalable n° ' : 'a joint le récépissé de la déclaration préalable n° ') + decl.num + ' (' + pj.f + ')'); tick(1);
  closeModal(); toast(avant ? 'Fichier du récépissé remplacé : l’ancien reste dans l’historique.' : 'Récépissé joint : il se revoit et s’imprime depuis le livre.', 'ok'); render();
}
const lienRecepisse = (d, decl, gere) => decl.piece
  ? `<button type="button" class="fi-lk lp-chg" data-a="lpdeclvoir" data-d="${d}" title="Voir et imprimer le récépissé">${ic('clip', 13)}Voir le récépissé</button>`
  : gere ? `<button type="button" class="fi-lk lp-chg" data-a="lpdeclpj" data-d="${d}" title="Joindre le fichier du récépissé">${ic('clip', 13)}Joindre le récépissé</button>` : ' <small class="muted">· fichier pas encore joint</small>';
A.lpdeclpj = affichage(ds => {
  const d = ds.d, decl = declDe(d); if (!decl) return;
  if (!ouvreLesLivres(d)) return toast('Seuls le propriétaire et les administrateurs de toute la société joignent le récépissé.', 'warn');
  openModal(decl.piece ? 'Remplacer le fichier du récépissé' : 'Joindre le récépissé', `<form data-f="lpdeclpj" id="f-lpdeclpj" class="stack" novalidate><input type="hidden" name="d" value="${d}">
    <p class="muted small">${ic('check', 14)} Récépissé n° ${esc(decl.num)} du ${fd(decl.dt)}, ${esc(decl.pref)}.</p>
    ${champRecepisse(null)}
    <p class="muted small">${ic('shield', 14)} ${decl.piece ? 'Le fichier actuel (' + esc(decl.piece.f) + ') reste dans l’historique.' : 'Le fichier se revoit et s’imprime depuis l’en-tête du livre.'} L’ajout est inscrit au journal d’audit.</p></form>`,
    btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lpdeclpj">${ic('check', 16)}Joindre</button>`);
});
F.lpdeclpj = ecrit('transition.decl', f => {
  const d = f.get('d'), decl = declDe(d); if (!decl || !ouvreLesLivres(d)) { closeModal(); return; }
  const pj = fichierRecepisse(f);
  if (!pj) return toast('Choisissez le PDF ou la photo du récépissé.', 'warn');
  if (typeof pj === 'string') return toast(pj, 'warn');
  joindreRecepisse(d, decl, pj);
});
function recepisseHtml(d, decl) {
  const D = DOS[d] || {}, P = decl.piece || {}, url = RECEP_VUS[P.f], image = url && IMAGE_VUE.test(P.f || '');
  const livres = livresDe(d).map(l => libEtab(d, l.mg) + (l.st === 'clos' ? ' (clos)' : ''));
  return `<article class="lp-bonp lp-recep" aria-label="Récépissé de la déclaration préalable">
    <header><div><b>Déclaration préalable</b><span>Revendeur d’objets mobiliers · art. 321-7 et R. 321-1 du code pénal</span></div><div class="lp-bonp-soc"><b>${esc(D.nom || '')}</b><span>${D.siren ? 'SIREN ' + esc(D.siren) : ''}${D.adr ? ' · ' + esc(D.adr) : ''}</span></div></header>
    <dl style="margin-top:12px"><div><dt>N° du récépissé</dt><dd>${esc(decl.num)}</dd></div><div><dt>Délivré le</dt><dd>${fd(decl.dt)}</dd></div><div><dt>Par</dt><dd>${esc(decl.pref)}</dd></div><div><dt>Vaut pour</dt><dd>${livres.length ? esc(livres.join(', ')) : 'les livres de tous les établissements'}</dd></div><div><dt>Fichier joint</dt><dd>${P.f ? esc(P.f) + `<span class="blk muted" style="font-weight:400">joint le ${fd(String(P.at).slice(0, 10))}${P.by ? ' par ' + esc(P.by) : ''}</span>` : '—'}</dd></div></dl>
    ${image ? `<figure class="lp-recep-img"><img src="${url}" alt="Récépissé n° ${esc(decl.num)}"></figure>` : `<div class="lp-recep-doc">${hi('doc-text', 28)}<span><b>${esc(P.f || '')}</b><small>${url ? 'Le PDF s’ouvre en grand et s’imprime depuis « Ouvrir le fichier ».' : 'Dans PILIQI, le fichier s’affiche ici et s’imprime avec cette page.'}</small></span></div>`}
    <small>Une seule déclaration pour toute la société, à la préfecture de son établissement principal. À présenter avec le livre de police lors d’un contrôle.</small>
  </article>`;
}
A.lpdeclvoir = ecrit('transition.decl', ds => {
  const d = ds.d, decl = declDe(d); if (!decl || !decl.piece) return;
  const url = RECEP_VUS[decl.piece.f], gere = !estCab() && !MIRV && ouvreLesLivres(d), av = decl.piecesAvant || [];
  openModal('Récépissé de la déclaration préalable', `<div class="stack">
    <p class="lp-bonf">${ic('clip', 16)}<span><b>${esc(decl.piece.f)}</b><small class="blk muted">Joint le ${fd(String(decl.piece.at).slice(0, 10))}${decl.piece.by ? ' par ' + esc(decl.piece.by) : ''}</small></span>${url ? `<a class="b q s" href="${url}" target="_blank" rel="noopener">Ouvrir le fichier</a>` : btn('Ouvrir le fichier', 'pdf', {}, 'q s')}</p>
    ${recepisseHtml(d, decl)}
    ${av.length ? `<div><p class="muted small" style="margin:0 0 6px">Fichiers remplacés</p><ul class="lp-hist">${av.slice().reverse().map(x => `<li>${ic('clip', 12)} ${esc(x.f)} · remplacé le ${fd(x.fin)} par ${esc(x.par)}</li>`).join('')}</ul></div>` : ''}</div>`,
    btn('Fermer', 'mclose', {}, 'q') + (gere ? btn('Remplacer le fichier', 'lpdeclpj', { d }, 'q') : '') + `<button type="button" class="b p" data-a="lpdeclimp">${hi('printer', 16)}Imprimer</button>`, 'wide');
});
A.lpdeclimp = affichage(() => { const r = document.querySelector('#modal .lp-recep'); if (r) imprimerBloc(r.outerHTML); });

/* ------------------------------------------------------------------ « Présenter le livre » : l'exemple du document produit pour un contrôle
   Une page de garde (la société, l’établissement, la déclaration préalable, l'ancien livre papier, la période),
   puis toutes les lignes dans l'ordre des numéros, avec leurs mentions datées. On choisit la période,
   on imprime ou on télécharge ; chaque production est inscrite au journal d'audit. */
function livrePresente(d, g, du, au) {
  const L = livreDe(d, g) || {}, D = DOS[d] || {}, decl = declDe(d), PAY = { esp: 'Espèces', vir: 'Virement', chq: 'Chèque' };
  const Y = lignesDu(d, g).filter(y => (!du || y.dt >= du) && (!au || y.dt <= au)).slice().sort((a, b) => a.n.localeCompare(b.n, 'fr', { numeric: true }));
  const vend = y => y.v.pro
    ? `<b>${esc(y.v.nom)}</b><span class="blk">Professionnel · SIRET ${esc(y.v.siret || '—')}</span><span class="blk">${esc(y.v.dom || '')}</span>${y.v.rep ? `<span class="blk">Présent : ${esc(texteRepresentant(y.v.rep))}</span>` : ''}`
    : `<b>${esc([y.v.nom, y.v.pre].filter(Boolean).join(' '))}</b><span class="blk">${esc(y.v.qual || 'Particulier')}</span><span class="blk">${esc(y.v.dom || '')}</span>`;
  const piece = y => y.v.pro ? `Facture n° ${esc((y.fac || {}).numF || '')} du ${(y.fac || {}).date ? fd(y.fac.date) : '—'}` : y.v.pid ? `${esc(y.v.pid.nat)}<span class="blk">n° ${esc(y.v.pid.num)}, ${fd(y.v.pid.dt)}</span><span class="blk">${esc(y.v.pid.aut)}</span>` : '<b class="lp-fi-ko">Manquante</b>';
  const objet = y => `<b>${esc(y.obj)}</b><span class="blk">${y.imei ? 'IMEI ' + esc(y.imei) : y.sn ? 'N° de série ' + esc(y.sn) : 'Sans numéro (hors service)'}</span>${y.etat ? `<span class="blk">${esc(y.etat)}</span>` : ''}${y.prov ? `<span class="blk">Provenance : ${esc(y.prov)}</span>` : ''}${y.lot ? `<span class="blk">Lot n° ${esc(y.lot.de)} à ${esc(y.lot.a)}</span>` : ''}${(y.photos || []).length ? `<span class="blk">${plur(y.photos.length, 'photo', 'photos')}</span>` : ''}`;
  const ment = y => (y.compl || []).map(c => `<span class="blk">${fd(String(c.at).slice(0, 10))}, ${esc(c.by)} : ${esc(c.tx)}</span>`).join('') || '—';
  const qui = (PER[S.per] || {}).n || '';
  const periode = `${du ? 'du ' + fd(du) : 'depuis l’ouverture'} ${au ? 'au ' + fd(au) : ''}`.trim();
  return `<article class="lp-bonp lp-livrep" aria-label="Livre de police présenté">
    <header><div><b>Livre de police · ${esc(libEtab(d, g))}</b><span>Registre des objets mobiliers achetés (art. 321-7 et R. 321-3 du code pénal)</span></div><div class="lp-bonp-soc"><b>${esc(D.nom || '')}</b><span>${D.siren ? 'SIREN ' + esc(D.siren) : ''}${D.adr ? ' · ' + esc(D.adr) : ''}</span></div></header>
    <dl class="lp-livrep-g"><div><dt>Déclaration préalable</dt><dd>${decl ? `récépissé n° ${esc(decl.num)} du ${fd(decl.dt)}, ${esc(decl.pref)}` : 'pas encore indiquée'}</dd></div><div><dt>Tenu dans PILIQI</dt><dd>depuis le ${L.ouv ? fd(L.ouv) : '—'}${L.by ? ', ouvert par ' + esc(L.by) : ''}${L.st === 'clos' ? ' · clos le ' + fd(L.clos) : ''}</dd></div><div><dt>Ancien livre papier</dt><dd>${L.papier ? 'clos le ' + fd(L.papier) + (L.papLieu ? ', ' + esc(L.papLieu) : '') : 'aucun'}</dd></div><div><dt>Période</dt><dd>${esc(periode)} · ${plural(Y.length, 'ligne')}${Y.length ? ` (n° ${esc(Y[0].n)} à ${esc(Y[Y.length - 1].n)})` : ''}</dd></div></dl>
    ${Y.length ? `<div class="lp-livrep-tw"><table><thead><tr><th>N° d’ordre</th><th>Date</th><th>Objet</th><th class="num">Prix</th><th>Règlement</th><th>Vendeur</th><th>Pièce d’identité ou facture</th><th>Mentions datées</th></tr></thead><tbody>${Y.map(y => `<tr><td class="mono">${esc(y.n)}</td><td>${fd(y.dt)}<span class="blk">${esc(y.h || '')}</span></td><td>${objet(y)}</td><td class="num">${eur(y.prix)}</td><td>${PAY[y.pay] || esc(y.pay || '')}</td><td>${vend(y)}</td><td>${piece(y)}</td><td>${ment(y)}</td></tr>`).join('')}</tbody></table></div>` : '<p class="lp-bonp-dt">Aucune ligne sur cette période.</p>'}
    <small>Produit par PILIQI le ${fd(TODAY)} à ${clock()}${qui ? ' par ' + esc(qui) : ''}. Chaque ligne est inscrite au moment du rachat et ne se modifie plus : toute correction figure en mention datée. À présenter sur demande aux services de police, de gendarmerie ou des douanes. Données conservées dix ans après leur inscription.</small>
  </article>`;
}
function presenterLeLivre(d, g) {
  const L = livreDe(d, g); if (!L) return;
  openModal('Présenter le livre · ' + esc(libEtab(d, g)), `<div class="stack lp-pres" data-d="${d}" data-g="${g}">
    <p class="lp-ex">${ic('info', 16)}<span><b>Exemple du document produit.</b> C’est ce que vous montrez ou remettez lors d’un contrôle : la page de garde, puis chaque ligne avec ses mentions datées. Choisissez la période, puis imprimez ou téléchargez.</span></p>
    <div class="fgrid"><label class="fl sm"><span>Du</span><input type="date" name="pdu" value="${esc(L.ouv || '')}" min="${esc(L.ouv || '')}" max="${TODAY}" data-c="lppresdt"></label><label class="fl sm"><span>Au</span><input type="date" name="pau" value="${esc(L.clos || TODAY)}" min="${esc(L.ouv || '')}" max="${TODAY}" data-c="lppresdt"></label></div>
    <div data-lp-pres>${livrePresente(d, g, L.ouv, L.clos || TODAY)}</div></div>`,
    btn('Fermer', 'mclose', {}, 'q') + btn(hi('download', 16) + 'Télécharger le PDF', 'lpprespdf', { d, g }, 'q') + `<button type="button" class="b p" data-a="lppresimp" data-d="${d}" data-g="${g}">${hi('printer', 16)}Imprimer</button>`, 'wide');
}
const periodePres = () => { const q = n => (document.querySelector(`#modal [name="${n}"]`) || {}).value || ''; return [q('pdu'), q('pau')]; };
CH.lppresdt = ecrit('transition.lpx', el => {
  const box = el.closest('.lp-pres'), [du, au] = periodePres();
  if (du && au && du > au) return toast('La période commence avant de finir : vérifiez les deux dates.', 'warn');
  box.querySelector('[data-lp-pres]').innerHTML = livrePresente(box.dataset.d, box.dataset.g, du, au);
});
const tracePres = (d, g, quoi) => { const [du, au] = periodePres(); logA(d, 'a ' + quoi + ' le livre de police de ' + libEtab(d, g) + ' pour le présenter (' + (du ? 'du ' + fd(du) : 'depuis l’ouverture') + (au ? ' au ' + fd(au) : '') + ')'); tick(1); };
A.lppresimp = ecrit('transition.log', ds => { const a = document.querySelector('#modal .lp-livrep'); if (!a) return; tracePres(ds.d, ds.g, 'imprimé'); imprimerBloc('<style>@page{size:A4 landscape;margin:10mm}</style>' + a.outerHTML); });
A.lpprespdf = ecrit('transition.log', ds => { tracePres(ds.d, ds.g, 'téléchargé'); A.pdf(ds); });

/* ------------------------------------------------------------------ le genre de vendeur en couleur, et les filtres du livre
   Particulier en violet, Professionnel en bleu : on reconnaît le vendeur d'un coup d'œil.
   Au-dessus des rachats : le vendeur (Tous, Particuliers, Professionnels), ce qui reste à regarder, et une recherche.
   Un filtre ne change rien au livre : il n'affiche que les lignes choisies, et « Tout afficher » les remet toutes. */
const vendeurPartHtml = y => `<b>${esc([y.v.nom, y.v.pre].filter(Boolean).join(' '))}</b> ${chip('Particulier', 'qp s')}<small class="blk muted">${esc([y.v.qual && y.v.qual !== 'Particulier' ? y.v.qual : '', y.v.dom].filter(Boolean).join(' · '))}</small>`;
const LP_TYPES = [['', 'Tous', ''], ['part', 'Particuliers', 'qp'], ['pro', 'Professionnels', 'pro']];
const LP_ETATS = [
  ['ctl', 'À contrôler', y => !sansPieceLp(y) && !y.chk],
  ['pid', 'Pièce manquante', y => sansPieceLp(y)],
  ['bon', 'Bon manquant', y => !(y.v && y.v.pro) && !y.bon],
  ['hs', 'Hors service', y => !!y.hs],
  ['num', 'Sans numéro', y => !numeroDe(y)],
];
let lpTableauCourant = null;
function filtreLp(d, g) { S.lpFil = S.lpFil || {}; const k = d + '|' + g; return (S.lpFil[k] = S.lpFil[k] || { q: '', e: '', s: '' }); }
const lpOkType = (y, q) => !q || (q === 'pro' ? !!(y.v && y.v.pro) : !(y.v && y.v.pro));
const lpOkEtat = (y, e) => { const t = e && LP_ETATS.find(x => x[0] === e); return !t || t[2](y); };
const lpTexte = y => sansAccents([y.n, y.obj, y.imei, y.sn, y.numAj && y.numAj.ser, y.etat, y.prov, y.v && y.v.nom, y.v && y.v.pre, y.v && y.v.dom, y.v && y.v.siret, y.v && y.v.pid && y.v.pid.num, y.v && y.v.rep && y.v.rep.nom, y.fac && y.fac.numF].filter(Boolean).join(' '));
function rachatsFiltres(d, g, lignes) {
  const F = filtreLp(d, g), mots = sansAccents((F.s || '').trim()).split(/\s+/).filter(Boolean);
  return lignes.filter(y => lpOkType(y, F.q) && lpOkEtat(y, F.e) && (!mots.length || mots.every(w => lpTexte(y).includes(w))));
}
function filtresDuLivre(d, g, lignes) {
  const F = filtreLp(d, g);
  const parType = q => lignes.filter(y => lpOkType(y, q) && lpOkEtat(y, F.e)).length;
  const parEtat = e => lignes.filter(y => lpOkType(y, F.q) && lpOkEtat(y, e)).length;
  const types = LP_TYPES.map(([v, lab, dot]) => { const on = F.q === v; return `<button type="button" class="${on ? 'on' : ''}" data-a="lpfilt" data-d="${d}" data-g="${g}" data-k="q" data-v="${v}" aria-pressed="${on}">${dot ? `<i class="lpfl-dot ${dot}" aria-hidden="true"></i>` : ''}${lab}<span class="n">${parType(v)}</span></button>`; }).join('');
  const etats = LP_ETATS.map(([v, lab]) => { const on = F.e === v, n = parEtat(v); return `<button type="button" class="lpfl-b${on ? ' on' : ''}" data-a="lpfilt" data-d="${d}" data-g="${g}" data-k="e" data-v="${v}" aria-pressed="${on}"${!on && !n ? ' disabled' : ''}>${lab}<span class="n">${n}</span></button>`; }).join('');
  return `<div class="lpfl" data-lp-filtres>
    <div class="cx-seg lpfl-t" role="group" aria-label="Le vendeur">${types}</div>
    <div class="lpfl-e" role="group" aria-label="À regarder">${etats}</div>
    <label class="cx-srch lpfl-s">${hi('search', 18)}<input type="search" value="${esc(F.s || '')}" placeholder="Nom, objet, IMEI, n° d’ordre…" aria-label="Rechercher dans le livre" data-i="lpq" data-d="${d}" data-g="${g}" autocomplete="off"></label>
  </div>`;
}
function tableauDesRachats(d, g, lignes, cols, clairLp = '') {
  const F = filtreLp(d, g), R = rachatsFiltres(d, g, lignes), filtre = !!(F.q || F.e || (F.s || '').trim());
  const ti = 'Les rachats · ' + (filtre ? R.length + ' sur ' + plural(lignes.length, 'ligne') : plural(lignes.length, 'ligne'));
  const raz = filtre ? btn(hi('x', 14) + 'Tout afficher', 'lpfilt', { d, g, k: 'raz' }, 'q s') : '';
  const corps = R.length ? table(cols, R.slice().reverse(), { cls: 'compact' })
    : filtre ? `<div class="lpfl-vide">${hi('funnel', 20)}<span>Aucun rachat ne correspond à ces filtres.</span>${btn('Tout afficher', 'lpfilt', { d, g, k: 'raz' }, 'q s')}</div>` : table(cols, [], { empty: 'Aucun rachat inscrit pour le moment.' });
  return card(ti, corps + clairLp, raz);
}
A.lpfilt = affichage(ds => {
  const F = filtreLp(ds.d, ds.g);
  if (ds.k === 'raz') { F.q = ''; F.e = ''; F.s = ''; }
  else if (ds.k === 'q') F.q = ds.v || '';
  else if (ds.k === 'e') F.e = F.e === ds.v ? '' : ds.v;
  render();
});
I.lpq = affichage(el => {
  filtreLp(el.dataset.d, el.dataset.g).s = el.value;
  const box = document.getElementById('lp-rachats');
  if (box && lpTableauCourant) box.innerHTML = lpTableauCourant(); else render();
});
/* un rachat qui vient d'être inscrit doit se voir : les filtres de ce livre s'effacent */
const lpnewAvantFiltres = F.lpnew;
F.lpnew = ecrit('transition.lpx', f => {
  const d = f.get('d'), g = f.get('g'), avant = lignesDu(d, g).length, r = lpnewAvantFiltres(f);
  if (lignesDu(d, g).length > avant && S.lpFil && S.lpFil[d + '|' + g]) { delete S.lpFil[d + '|' + g]; render(); }
  return r;
});

/* ------------------------------------------------------------------ la copie de la pièce d'identité du vendeur particulier
   - à l'inscription : facultative (le vendeur est là, la pièce est vue au comptoir) ;
   - quand on complète une pièce manquante : obligatoire, car elle prouve que la pièce a bien été vue après le rachat ;
   - la pièce complétée s'ajoute en mention datée : la ligne d'origine ne change pas ; la copie est vue par la société et son cabinet seulement */
const AIDE_COPIE_PID = 'La loi demande la nature, le numéro, la date et l’autorité de la pièce. Sa copie (photo ou PDF) le prouve : facultative au comptoir, elle est demandée quand la pièce est complétée après le rachat. Seuls la société et son cabinet la voient.';
const champCopiePid = req => `<div class="lp-bon-pj lp-pidpj"><span class="lb">Copie de la pièce${req ? ' <i class="req" aria-hidden="true">*</i>' : ' <span class="muted">(facultatif)</span>'} ${bulleInfo(AIDE_COPIE_PID, 'la copie de la pièce d’identité')}</span><label class="fi-file lp-file"><input type="file" name="pidf" accept=".pdf,.jpg,.jpeg,.png,.heic" data-c="fifile" aria-label="Copie de la pièce d’identité : photo ou PDF"><span>${ic('clip', 16)} Photo ou PDF de la pièce · <b>Parcourir</b></span></label></div>`;
const suiteDeLaPiece = p => (p.aj ? `<span class="blk">Ajoutée en mention le ${fd(String(p.aj.at).slice(0, 10))}${p.aj.by ? ' par ' + esc(p.aj.by) : ''}</span>` : '') + (p.copie ? `<span class="blk">Copie jointe : ${esc(p.copie.f)}</span>` : '');
function celluleDeLaPiece(d, y) {
  const p = y.v.pid;
  return `${esc(p.nat)}<small class="blk muted">n° ${esc(p.num)} · ${fd(p.dt)} · ${esc(p.aut)}</small>`
    + (p.aj ? `<small class="blk lp-mention">${ic('pen', 12)} Ajoutée en mention le ${fd(String(p.aj.at).slice(0, 10))}${p.aj.by ? ' par ' + esc(p.aj.by) : ''}</small>` : '')
    + (p.copie ? `<button type="button" class="lk small lp-pidlk" data-a="lppidvoir" data-d="${d}" data-n="${esc(y.n)}">${ic('clip', 12)} Copie de la pièce</button>` : '');
}
A.lppidvoir = affichage(ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y || !y.v || !y.v.pid || !y.v.pid.copie) return;
  const p = y.v.pid, c = p.copie;
  openModal('Copie de la pièce d’identité · n° ' + esc(y.n), `<div class="stack">
    <p class="lp-bonf">${ic('clip', 16)}<span><b>${esc(c.f)}</b><small class="blk muted">${p.aj ? 'Jointe en mention datée' : 'Jointe à l’inscription'}${c.by ? ' par ' + esc(c.by) : ''}, le ${fd(String(c.at).slice(0, 10))}</small></span>${btn('Ouvrir le fichier', 'pdf', {}, 'q s')}</p>
    <ul class="kv"><li><span>Vendeur</span><span>${esc([y.v.nom, y.v.pre].filter(Boolean).join(' '))}</span></li><li><span>Pièce</span><span>${pieceTexte(p)}</span></li></ul>
    <p class="muted small">${ic('shield', 14)} Données personnelles : visibles seulement par la société et son cabinet, effacées avec la ligne du livre.</p></div>`,
    btn('Fermer', 'mclose', {}, 'q'));
});
A.lpid = ecrit('transition.lpx', ds => {
  const y = ((S.lpx || {})[ds.d] || []).find(z => z.n === ds.n); if (!y || !sansPieceLp(y)) return;
  const pf = ds.n === '2027-147' ? { nat: 'Carte nationale d’identité', num: 'F4KZR29T7', dt: '2019-06-12', aut: 'Préfecture du Rhône' } : { nat: 'Carte nationale d’identité', num: '', dt: '', aut: '' };
  const Y = lignesDuRachat(ds.d, y);
  openModal('Compléter la pièce d’identité', `<form data-f="lpid" id="f-lpid" class="stack" novalidate><input type="hidden" name="d" value="${ds.d}"><input type="hidden" name="n" value="${esc(y.n)}">${lpRowMini(y)}
   ${y.lot ? `<p class="muted small">${hi('cube', 14)} Lot de ${y.lot.nb} objets : la pièce vaut pour les ${Y.length} lignes (n° ${esc(y.lot.de)} à ${esc(y.lot.a)}).</p>` : ''}
   <label class="fl"><span>Nature de la pièce</span><select name="nat">${PIECES.map(x => `<option${x === pf.nat ? ' selected' : ''}>${x}</option>`).join('')}</select></label>
   <div class="fgrid"><label class="fl"><span>Numéro</span><input name="num" value="${esc(pf.num)}" autocomplete="off"></label><label class="fl sm"><span>Délivrée le</span><input type="date" name="dt" value="${pf.dt}" max="${TODAY}"></label></div>
   <label class="fl"><span>Par</span><input name="aut" value="${esc(pf.aut)}" placeholder="Préfecture, mairie, consulat…"></label>
   ${champCopiePid(true)}
   <p class="muted small">${ic('shield', 14)} La pièce s’ajoute en mention datée : la ligne d’origine ne change pas. Données personnelles : visibles seulement par la société et son cabinet.</p></form>`,
   btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-lpid">${ic('check', 16)}Enregistrer</button>`);
});
F.lpid = ecrit('transition.req', f => {
  const d = f.get('d'), y = ((S.lpx || {})[d] || []).find(z => z.n === f.get('n')); if (!y || !sansPieceLp(y)) { closeModal(); return; }
  const nat = f.get('nat'), num = String(f.get('num') || '').trim(), dt = String(f.get('dt') || ''), aut = String(f.get('aut') || '').trim();
  if (!num) return toast('Indiquez le numéro de la pièce.', 'warn');
  if (!dt) return toast('Indiquez la date de délivrance de la pièce.', 'warn');
  if (dt > TODAY) return toast('La date de délivrance de la pièce ne peut pas être future.', 'warn');
  if (!aut) return toast('Indiquez l’autorité qui a délivré la pièce : préfecture, mairie, consulat…', 'warn');
  const fic = f.get('pidf'), nom = fic && fic.name ? String(fic.name) : '';
  if (!nom) return toast('Joignez la copie de la pièce d’identité, en photo ou en PDF : elle prouve que la pièce a été vue après le rachat.', 'warn');
  if (!BON_OK.test(nom)) return toast('La copie de la pièce d’identité se joint en PDF ou en photo (JPG, PNG, HEIC).', 'warn');
  const at = stamp(), by = PER[S.per] ? PER[S.per].n : S.per;
  const tx = 'pièce d’identité ajoutée : ' + nat + ' n° ' + num + ', délivrée le ' + fd(dt) + ' par ' + aut + ' ; copie jointe (' + nom + ')';
  lignesDuRachat(d, y).forEach(z => { z.v = Object.assign({}, z.v, { pid: { nat, num, dt, aut, aj: { at, by }, copie: { f: nom, at, by } } }); z.compl = (z.compl || []).concat({ at, by, tx }); });
  S.req.filter(q => q.d === d && q.st === 'open' && ((q.id === 'q7' && y.n === '2027-147') || q.lp === y.n)).forEach(q => { q.st = 'answered'; q.ans = { by: S.per, at, tx: 'Pièce d’identité complétée dans le livre de police (' + String(nat).toLowerCase() + '), copie jointe.' }; });
  notify('cab:' + d, by + ' a complété la pièce d’identité du rachat n° ' + y.n, { v: 'dos', d, t: 'stock', x: 'lp' });
  logA(d, 'a complété la pièce d’identité du rachat n° ' + y.n + ' au livre de police, copie jointe'); tick(1); closeModal();
  toast('Pièce d’identité ajoutée en mention datée, avec sa copie : la ligne d’origine reste visible. Le cabinet est prévenu.', 'ok'); render();
});
