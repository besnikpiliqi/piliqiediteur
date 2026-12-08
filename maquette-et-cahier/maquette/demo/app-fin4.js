'use strict';
/* ==================================================================
   Piliqi · maquette unique — fiche dossier complète et création d'un
   client de tout type : société à l'IS, commerce avec caisse, EI au
   réel, profession libérale, SCI, location meublée, association.
   Le cabinet crée le dossier ; Piliqi propose les régimes, le plan
   comptable, les journaux, la lettre de mission et l'échéancier.
   ================================================================== */

const PCG_TXT = 'Plan comptable général (règlement ANC 2014-03 modifié, dont le règlement ANC 2022-06)';
const NTY = {
  is:   { l: 'Société commerciale à l’IS', s: 'SAS, SASU, SARL, EURL, SELARL…', imp: 'Impôt sur les sociétés', cat: 'BIC', plan: PCG_TXT, jx: ['Achats', 'Ventes', 'Banque', 'Opérations diverses'], base: 35000, tva: 'auto', m: ['tenue', 'comptes', 'fisc', 'jur'] },
  shop: { l: 'Commerce avec caisse', s: 'boutique, boulangerie, restaurant…', imp: 'Impôt sur les sociétés', cat: 'BIC', plan: PCG_TXT, jx: ['Achats', 'Ventes · Z de caisse', 'Caisse', 'Banque', 'Opérations diverses'], base: 45000, tva: 'auto', m: ['tenue', 'comptes', 'fisc', 'jur'] },
  ei:   { l: 'Entreprise individuelle au réel (BIC)', s: 'artisan, commerçant', imp: 'Impôt sur le revenu', cat: 'BIC', plan: PCG_TXT, jx: ['Achats', 'Ventes', 'Banque', 'Opérations diverses'], base: 22000, tva: 'auto', m: ['tenue', 'comptes', 'fisc'] },
  bnc:  { l: 'Profession libérale (BNC)', s: 'santé, conseil, création…', imp: 'Impôt sur le revenu', cat: 'BNC', plan: 'Comptabilité de trésorerie : recettes et dépenses', jx: ['Recettes', 'Dépenses', 'Banque'], base: 18000, tva: 'F', m: ['tenue', 'fisc'] },
  sci:  { l: 'SCI à l’impôt sur le revenu', s: 'immobilier loué nu', imp: 'Impôt sur le revenu des associés', cat: 'Revenus fonciers', plan: 'Plan comptable général simplifié, suivi par bien loué', jx: ['Loyers', 'Charges', 'Banque', 'Opérations diverses'], base: 9000, tva: 'X', m: ['tenue', 'fisc', 'jur'] },
  lmnp: { l: 'Location meublée non professionnelle', s: 'LMNP au régime réel', imp: 'Impôt sur le revenu', cat: 'BIC', plan: PCG_TXT, jx: ['Loyers', 'Charges', 'Banque', 'Opérations diverses'], base: 6000, tva: 'X', m: ['tenue', 'comptes', 'fisc'] },
  asso: { l: 'Association loi 1901', s: 'activité non lucrative', imp: 'Non imposable (gestion désintéressée)', cat: 'Non lucratif', plan: 'Plan comptable des associations (règlement ANC 2018-06)', jx: ['Recettes', 'Dépenses', 'Banque', 'Opérations diverses'], base: 15000, tva: 'N', m: ['tenue', 'comptes', 'jur'] },
};
const NDECL = { is: 'Liasse 2065 et annexes', shop: 'Liasse 2065 et annexes', ei: 'Liasse 2031 et annexes 2033', bnc: 'Déclaration 2035 et annexes', sci: 'Déclaration 2072', lmnp: 'Liasse 2031 et annexes 2033', asso: 'Comptes annuels approuvés en assemblée générale' };
const TVAL = { auto: 'Automatique selon le chiffre d’affaires', T: 'CA3 trimestrielle', M: 'CA3 mensuelle', F: 'Franchise en base : pas de TVA facturée', X: 'Exonérée', N: 'Non assujettie' };
const ORIGL = { creation: 'Création d’entreprise', reprise: 'Reprise d’un autre cabinet', piliqi: 'La société tient déjà sa gestion dans Piliqi' };
const PAIEL = { none: 'Aucun salarié', cab: 'Bulletins et DSN faits par le cabinet', presta: 'Prestataire de paie : le cabinet comptabilise' };
const MISL = { tenue: 'Tenue de la comptabilité', comptes: 'Présentation des comptes annuels', fisc: 'Déclarations fiscales (TVA, liasse, CFE)', paie: 'Paie et DSN', jur: 'Juridique annuel (approbation des comptes)', conseil: 'Conseil et prévisionnel' };
const NCOL = ['h', 'i', 'j', 'k', 'l', 'm'];

/* annuaire de démonstration (entreprises fictives) */
const DIRX = [
  { siren: '111 222 337', nom: 'SAS Garage des Quatre Routes', court: 'Garage des Quatre Routes', forme: 'SAS au capital de 10 000 €', ape: '45.20A · Entretien et réparation de véhicules automobiles légers', adr: '14 route de Lyon, Villeurbanne', cre: '2019-03-11', dir: 'R. Benali', q: 'président', ty: 'is', ca: 78000000, eff: 6, orig: 'reprise', act: 'Garage : mécanique, carrosserie, vente de pièces' },
  { siren: '222 333 445', nom: 'SARL Boulangerie Fournier', court: 'Boulangerie Fournier', forme: 'SARL au capital de 7 500 €', ape: '10.71C · Boulangerie et boulangerie-pâtisserie', adr: '2 rue du Marché, Vienne', cre: '2015-09-01', dir: 'A. Fournier', q: 'gérant', ty: 'shop', ca: 69000000, eff: 9, orig: 'piliqi', act: 'Boulangerie-pâtisserie, deux points de vente' },
  { siren: '333 444 552', nom: 'EI L. Martin, graphiste', court: 'L. Martin, graphiste', forme: 'Entreprise individuelle', ape: '74.10Z · Activités spécialisées de design', adr: '8 impasse des Ateliers, Lyon 7e', cre: '2024-02-05', dir: 'L. Martin', q: 'entrepreneur individuel', ty: 'bnc', ca: 6200000, eff: 0, orig: 'reprise', act: 'Graphisme et identité visuelle' },
  { siren: '444 555 668', nom: 'SCI Les Acacias', court: 'SCI Les Acacias', forme: 'SCI au capital de 1 000 €', ape: '68.20B · Location de terrains et d’autres biens immobiliers', adr: '5 allée des Acacias, Caluire-et-Cuire', cre: '2012-06-18', dir: 'P. Roux', q: 'gérant', ty: 'sci', ca: 3840000, eff: 0, orig: 'reprise', act: 'Trois appartements loués nus' },
  { siren: '555 666 775', nom: 'Association Lire Ensemble', court: 'Lire Ensemble', forme: 'Association déclarée (loi 1901)', ape: '94.99Z · Autres organisations fonctionnant par adhésion volontaire', adr: '1 place de la Médiathèque, Bron', cre: '2008-10-02', dir: 'M. Diallo', q: 'président', ty: 'asso', ca: 8500000, eff: 1, orig: 'reprise', act: 'Ateliers de lecture ; cotisations et subventions' },
  { siren: '666 777 883', nom: 'D. Lemaire, loueur en meublé', court: 'D. Lemaire · LMNP', forme: 'Entreprise individuelle · loueur en meublé non professionnel', ape: '68.20A · Location de logements', adr: '12 rue des Remparts, Annecy', cre: '2023-01-09', dir: 'D. Lemaire', q: 'loueur en meublé', ty: 'lmnp', ca: 2160000, eff: 0, orig: 'reprise', act: 'Deux studios meublés loués à l’année' },
  { siren: '777 888 991', nom: 'SASU Nova Conseil', court: 'Nova Conseil', forme: 'SASU au capital de 1 000 €', ape: '70.22Z · Conseil pour les affaires et autres conseils de gestion', adr: '30 avenue de la Gare, Lyon 2e', cre: '2027-11-22', dir: 'K. Laurent', q: 'président', ty: 'is', ca: 12000000, eff: 0, orig: 'creation', act: 'Conseil en organisation · société créée en novembre 2027' },
];
const normTx = s => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

/* ------------------------------------------------------------------ dossiers créés dans la démo */
const NLIST = () => Object.keys(S.newd || {});
function regNew() { S.newd = S.newd || {}; S.onb = S.onb || {}; for (const [k, v] of Object.entries(S.newd)) { if (!DOS[k] || !DOS[k].onb) DOS[k] = v; if (!S.onb[k]) S.onb[k] = { mand: {} }; if (!S.L[k]) S.L[k] = { st: 'autonome', sh: {} }; } }
/* enregistre aussitôt l'état quand la page se ferme ou se recharge (l'enregistrement normal est différé) */
ecouter('fenetre', 'pagehide', ecrit('transition.tout', () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* stockage indisponible */ } }));
const tvaRes = (tva, ca) => tva === 'auto' ? (ca > 100000000 ? 'M' : 'T') : tva;
/* franchise en base : 85 000 € (ventes) ou 37 500 € (prestations de services, professions libérales, location) */
const frLim = ty => ['is', 'shop', 'ei'].includes(ty) ? 8500000 : 3750000;
/* minuscule initiale, sauf sigle (SAS, SARL, CA3…) */
const lcf = s => /^[A-Z0-9]{2,}(?![a-zà-ÿ])/.test(s) ? s : s.charAt(0).toLowerCase() + s.slice(1);
/* SIREN : 9 chiffres et clé de Luhn */
const sirenOk = s => /^\d{9}$/.test(s) && [...s].reverse().reduce((t, c, i) => { const x = +c * (i % 2 ? 2 : 1); return t + (x > 9 ? x - 9 : x); }, 0) % 10 === 0;
function honProp(v) {
  let h = NTY[v.ty].base + (v.paie === 'cab' ? (+v.eff || 0) * 3500 : 0) + (v.m.jur ? 4000 : 0) + (v.m.conseil ? 6000 : 0) + (tvaRes(v.tva, v.ca) === 'M' ? 4000 : 0);
  if (v.orig === 'piliqi') h *= 0.85;
  return Math.round(h / 500) * 500;
}
function exOf(v) {
  const c27 = (v.cre || '') >= '2027-01-01', soc = v.ty === 'is' || v.ty === 'shop';
  if (c27 && soc && v.cre >= '2027-07-01') return { tx: fd(v.cre) + ' – 31/12/2028 (premier exercice)', long: 1 };
  return { tx: (c27 ? fd(v.cre) : '01/01/2027') + ' – 31/12/2027', long: 0 };
}
/* échéancier généré à partir du type, de la TVA, de l'effectif et de l'origine */
function ncOblig(v) {
  const L = [], add = (dt, k, ti, sub) => L.push({ dt, k, ti, sub });
  const tv = tvaRes(v.tva, v.ca), c27 = (v.cre || '') >= '2027-01-01', soc = v.ty === 'is' || v.ty === 'shop', ex = exOf(v);
  const pro = ['is', 'shop', 'ei', 'bnc', 'lmnp'].includes(v.ty);
  if (pro && c27) add('2027-12-31', '31/12/2027', 'Déclaration initiale de CFE (1447-C)', 'Année de création : pas de CFE à payer en 2027');
  if (pro && !c27) add('2027-12-15', '15/12/2027', 'CFE 2027 (solde)', 'Avis dans l’espace professionnel · prélèvement à l’échéance');
  if (v.eff > 0) add('2028-01-15', '15/01/2028', 'DSN de décembre et cotisations sociales', v.paie === 'cab' ? 'Préparée et déposée par le cabinet' : 'Déposée par le prestataire de paie');
  if (tv === 'M') add('2028-01-19', '19/01/2028', 'TVA de décembre 2027 (CA3)', 'Puis chaque mois · télétransmise après l’accord du client');
  if (tv === 'T') add('2028-01-19', '19/01/2028', 'TVA du 4e trimestre 2027 (CA3)', 'Puis chaque trimestre · télétransmise après l’accord du client');
  if (soc) add('2028-03-15', '15/03/2028', c27 ? 'Pas d’acompte d’impôt sur les sociétés' : 'Acompte d’impôt sur les sociétés n°1', c27 ? 'Les acomptes commencent après le premier exercice' : 'Puis le 15/06, le 15/09 et le 15/12');
  if (NDECL[v.ty] && v.ty !== 'asso' && !ex.long) add('2028-05-03', '03/05/2028', NDECL[v.ty] + ' · exercice 2027', 'Télétransmise par le cabinet · 15 jours de plus en EDI');
  if (soc && !ex.long) add('2028-05-15', '15/05/2028', 'Solde de l’impôt sur les sociétés 2027', 'Relevé 2572, calculé avec la liasse');
  if (['ei', 'bnc', 'lmnp'].includes(v.ty)) add('2028-05-20', 'mai–juin 2028', 'Déclaration de revenus (2042-C-PRO)', 'Date selon le département · résultat reporté automatiquement');
  if ((soc || v.ty === 'sci') && !ex.long) add('2028-06-30', '30/06/2028', 'Approbation des comptes 2027', v.ty === 'sci' ? 'Assemblée des associés de la SCI' : 'Dans les six mois de la clôture, puis dépôt au greffe');
  if (v.ty === 'asso') add('2028-06-30', '1er semestre 2028', 'Assemblée générale : approbation des comptes 2027', 'Selon les statuts de l’association');
  if (ex.long) add('2029-05-03', '03/05/2029', 'Première liasse fiscale', 'Premier exercice clos le 31/12/2028');
  return L.sort((a, b) => a.dt.localeCompare(b.dt));
}
const obList = L => L.length ? `<ul class="obl">${L.map(o => `<li><span class="obd">${esc(o.k)}</span><span><b>${esc(o.ti)}</b><small class="blk muted">${esc(o.sub)}</small></span></li>`).join('')}</ul>` : empty('Aucune obligation dans les douze prochains mois');

/* ------------------------------------------------------------------ assistant « Nouveau client » */
A.newcli = affichage(() => {
  if (!can('invite', 1)) return toast('La création d’un dossier est réservée aux experts-comptables et chefs de mission.', 'warn');
  const opt = (o, v) => Object.entries(o).map(([k, l]) => `<option value="${k}"${k === v ? ' selected' : ''}>${esc(l)}</option>`).join('');
  const team = (role, def) => Object.keys(AUTEURS).filter(k => personne(k).sp === 'cab' && (role === 'cm' ? ['claire', 'paul'].includes(k) : ['ines', 'paul'].includes(k))).map(k => `<option value="${k}"${k === def ? ' selected' : ''}>${esc(personne(k).n)}</option>`).join('');
  const body = `<form data-f="newcli" id="f-newcli" class="ncf" data-i="ncprev" data-c="ncprev">
  <div class="ncgrid"><div class="ncl">
    <div class="nsec"><b>1</b> L’entreprise</div>
    <div class="ncs"><label class="fl grow"><span>SIREN ou nom</span><input name="q" placeholder="Ex. 111 222 333 ou Garage" autocomplete="off"></label>${btn(ic('search', 16) + 'Rechercher', 'ncfind', {}, 'q')}</div>
    <p class="muted small">${ic('info', 14)} Annuaire de démonstration : identité, forme, activité et siège se remplissent seuls.</p>
    <div class="dirx">${DIRX.map((x, i) => `<button type="button" class="chip s" data-a="ncpick" data-i="${i}">${esc(x.court)}</button>`).join('')}</div>
    <div class="fg2"><label class="fl"><span>Dénomination</span><input name="nom" required></label><label class="fl"><span>Forme juridique</span><input name="forme" required></label>
    <label class="fl"><span>SIREN</span><input name="siren" inputmode="numeric" required></label><label class="fl"><span>Activité (code NAF)</span><input name="ape"></label>
    <label class="fl"><span>Siège</span><input name="adr"></label><label class="fl"><span>Date de création</span><input type="date" name="cre" value="2027-11-22" max="${TODAY}"></label>
    <label class="fl"><span>Dirigeant</span><input name="dir" placeholder="Initiale et nom"></label><label class="fl"><span>Qualité</span><input name="q2" placeholder="président, gérant…"></label></div>
    <div class="nsec"><b>2</b> Le type de dossier</div>
    <label class="fl"><span>Type</span><select name="ty" data-c="nctype">${Object.entries(NTY).map(([k, t]) => `<option value="${k}">${esc(t.l)} · ${esc(t.s)}</option>`).join('')}</select></label>
    <div class="fg2"><label class="fl"><span>Chiffre d’affaires ou recettes annuels (€)</span><input name="ca" inputmode="decimal" value="120 000"></label><label class="fl"><span>Salariés</span><input name="eff" type="number" min="0" value="0"></label>
    <label class="fl"><span>TVA</span><select name="tva">${opt(TVAL, 'auto')}</select></label><label class="fl"><span>Paie</span><select name="paie">${opt(PAIEL, 'none')}</select></label>
    <label class="fl"><span>Origine du dossier</span><select name="orig">${opt(ORIGL, 'creation')}</select></label><label class="fl"><span>Espace Piliqi du client</span><select name="lk"><option value="inv">Inviter le client dès la création</option><option value="none">Plus tard</option></select></label></div>
    <div class="nsec"><b>3</b> La mission</div>
    <div class="ckl">${Object.entries(MISL).map(([k, l]) => `<label class="ck"><input type="checkbox" name="m_${k}"${NTY.is.m.includes(k) ? ' checked' : ''}> ${esc(l)}</label>`).join('')}</div>
    <div class="fg2"><label class="fl"><span>Chef de mission</span><select name="cm">${team('cm', 'paul')}</select></label><label class="fl"><span>Comptable au quotidien</span><select name="col">${team('col', 'ines')}</select></label></div>
  </div><aside class="ncr" id="ncprev">${ncPreview(ncVals(null))}</aside></div></form>`;
  openModal('Nouveau client', body, btn('Annuler', 'mclose', {}, 'q') + `<button class="b p" type="submit" form="f-newcli">${ic('plus', 16)}Créer le dossier</button>`, 'wide scroll');
});
function ncVals(f) {
  const g = (n, d) => { if (!f) return d; const el = f.elements[n]; return el ? (el.type === 'checkbox' ? el.checked : el.value) : d; };
  const ty = g('ty', 'is'), m = {};
  for (const k of Object.keys(MISL)) m[k] = f ? !!g('m_' + k, false) : NTY.is.m.includes(k);
  return { ty, nom: g('nom', ''), forme: g('forme', ''), siren: g('siren', ''), ape: g('ape', ''), adr: g('adr', ''), cre: g('cre', '2027-11-22'), dir: g('dir', ''), q: g('q2', ''),
    ca: Math.max(0, pc2(g('ca', '120000')) || 0), eff: +g('eff', 0) || 0, tva: g('tva', 'auto'), paie: g('paie', 'none'), orig: g('orig', 'creation'), lk: g('lk', 'inv'), m, cm: g('cm', 'paul'), col: g('col', 'ines') };
}
function ncPreview(v) {
  const T = NTY[v.ty], tv = tvaRes(v.tva, v.ca), hon = honProp(v), ex = exOf(v);
  const mis = Object.keys(MISL).filter(k => v.m[k]);
  return `<div class="nsec"><b>${ic('refresh', 14)}</b> Ce que Piliqi paramètre seul</div>
  <ul class="kv sm"><li><span>Imposition</span><span>${esc(T.imp)} · ${esc(T.cat)}</span></li><li><span>TVA</span><span>${esc(TVAL[tv])}${v.tva === 'auto' ? ' <small class="muted">(jusqu’à 1 M€ : trimestrielle)</small>' : ''}${v.tva === 'F' && v.ca > frLim(v.ty) ? '<small class="blk warnc">Franchise impossible au-delà de ' + eur0(frLim(v.ty)) + ' : choisissez « Automatique » ou une CA3.</small>' : ''}</span></li>
  <li><span>Exercice</span><span>${esc(ex.tx)}</span></li><li><span>Plan comptable</span><span>${esc(T.plan)}</span></li><li><span>Journaux</span><span>${esc(T.jx.join(', '))}${v.eff > 0 && v.paie !== 'none' ? ', Paie' : ''}</span></li>
  <li><span>Déclaration annuelle</span><span>${esc(NDECL[v.ty])}</span></li><li><span>Honoraires proposés</span><b>${eur0(hon)} HT / mois</b></li></ul>
  ${v.orig === 'piliqi' ? `<p class="muted small">${ic('link', 14)} Déjà sur Piliqi : ventes, achats et caisse arrivent classés à la liaison, d’où des honoraires plus bas.</p>` : ''}
  <div class="nsec"><b>${ic('cal', 14)}</b> Échéancier généré</div>${obList(ncOblig(v).slice(0, 6))}
  <p class="muted small">${ic('shield', 14)} Règles ${RULES_V} du ${fd(RULES_DT)} · ${plural(mis.length, 'mission')} cochée${mis.length > 1 ? 's' : ''}.</p>`;
}
I.ncprev = affichage(f => { const el = $('#ncprev'); if (el) el.innerHTML = ncPreview(ncVals(f)); });
CH.ncprev = affichage(f => I.ncprev(f));
CH.nctype = affichage(el => {
  const f = el.form, t = NTY[el.value];
  for (const k of Object.keys(MISL)) { const c = f.elements['m_' + k]; if (c) c.checked = t.m.includes(k) || (k === 'paie' && f.elements.paie.value === 'cab'); }
  f.elements.tva.value = t.tva === 'F' && pc2(f.elements.ca.value) > frLim(el.value) ? 'auto' : t.tva;
  if (el.value === 'bnc' && /^86/.test(f.elements.ape.value)) f.elements.tva.value = 'X';
  I.ncprev(f);
});
function ncFill(x) {
  const f = $('#f-newcli'); if (!f) return;
  const set = (n, v) => { if (f.elements[n]) f.elements[n].value = v; };
  set('nom', x.nom); set('forme', x.forme); set('siren', x.siren); set('ape', x.ape); set('adr', x.adr); set('cre', x.cre); set('dir', x.dir); set('q2', x.q);
  set('ca', (x.ca / 100).toLocaleString('fr-FR')); set('ty', x.ty); CH.nctype(f.elements.ty);
  set('eff', x.eff); set('orig', x.orig);
  set('paie', x.eff > 0 ? (x.ty === 'shop' || x.ty === 'asso' ? 'presta' : 'cab') : 'none');
  if (f.elements.m_paie) f.elements.m_paie.checked = f.elements.paie.value === 'cab';
  set('q', x.siren + ' · ' + x.nom);
  I.ncprev(f);
  toast('Trouvée dans l’annuaire : <b>' + esc(x.nom) + '</b>', 'ok');
}
A.ncpick = affichage(ds => ncFill(DIRX[+ds.i]));
A.ncfind = affichage(() => {
  const f = $('#f-newcli'), q = normTx(f.elements.q.value).replace(/\s/g, '');
  if (!q) return toast('Saisissez un SIREN ou un nom.', 'warn');
  const x = DIRX.find(e => e.siren.replace(/\s/g, '').includes(q) || normTx(e.nom).replace(/\s/g, '').includes(q));
  if (!x) return toast('Aucune entreprise trouvée dans l’annuaire de démonstration : complétez les champs à la main.', 'warn');
  ncFill(x);
});
F.newcli = ecrit('transition.l', (fd_, f) => {
  const v = ncVals(f);
  if (!v.nom.trim() || !v.siren.trim()) throw new Error('Indiquez au moins la dénomination et le SIREN.');
  const sn = v.siren.replace(/\s/g, '');
  const twin = DLIST.concat(NLIST()).find(x => DOS[x] && String(DOS[x].siren || '').replace(/\s/g, '') === sn);
  if (twin) throw new Error('Ce SIREN est déjà suivi par le cabinet : dossier ' + twin + ' · ' + DOS[twin].nom + '.');
  if (!sirenOk(sn)) throw new Error('SIREN invalide : il faut 9 chiffres avec une clé de contrôle exacte. Vérifiez la saisie ou cherchez l’entreprise dans l’annuaire.');
  if (!/^\d{4}-\d{2}-\d{2}$/.test(v.cre) || v.cre > TODAY) throw new Error('Indiquez une date de création passée, au plus tard le ' + fd(TODAY) + '.');
  if (!/^\d+([.,]\d{1,2})?$/.test(String(f.elements.ca.value).replace(/[\s€]/g, ''))) throw new Error('Indiquez le chiffre d’affaires annuel en euros, sans signe moins (par exemple 120 000).');
  if (v.tva === 'F' && v.ca > frLim(v.ty)) throw new Error('La franchise en base de TVA n’est possible que jusqu’à ' + eur0(frLim(v.ty)) + (frLim(v.ty) > 3750000 ? ' de chiffre d’affaires (ventes)' : ' de recettes (prestations de services)') + ' : choisissez « Automatique » ou une CA3.');
  S.newd = S.newd || {}; S.onb = S.onb || {};
  const used = new Set(DLIST.concat(NLIST()));
  let n = 715; while (used.has(String(n).padStart(4, '0'))) n++;
  const d = String(n).padStart(4, '0'), T = NTY[v.ty], tv = tvaRes(v.tva, v.ca), ex = exOf(v), dx = DIRX.find(x => x.siren === v.siren);
  const mis = Object.keys(MISL).filter(k => v.m[k]), hon = honProp(v);
  const nom = v.nom.trim(), court = dx ? dx.court : nom.replace(/^(SAS|SASU|SARL|EURL|SCI|SELARL|EI|SA)\s+/i, '').slice(0, 26);
  const D = { id: d, onb: 1, ty: v.ty, nom, court, forme: v.forme.trim(), siren: v.siren.trim(), ape: v.ape.trim(), adr: v.adr.trim(), cre: v.cre, dirn: v.dir.trim(), dirq: v.q.trim(),
    act: dx ? dx.act : T.l, ca: v.ca, eff: v.eff, tva: tv, paie: v.eff > 0 ? v.paie : 'none', orig: v.orig, m: mis, mission: mis.map(k => MISL[k]), hon, honTxt: eur0(hon) + ' HT par mois', ex: ex.tx,
    regime: T.imp + ' · ' + T.cat + ' · TVA : ' + lcf(TVAL[tv]), kind: 'new', team: { ec: 'claire', cm: v.cm, col: v.col }, budget: Math.round(hon * 12 / 9000), temps: 0,
    color: NCOL[NLIST().length % NCOL.length], created: stamp(), by: S.per };
  S.newd[d] = D; DOS[d] = D;
  S.onb[d] = { lcb: null, lm: 0, conf: 0, fec: 0, mand: {}, bank: 0 };
  S.L[d] = v.lk === 'inv' ? { st: 'inv', invAt: stamp(), invBy: S.per, sh: {} } : { st: 'autonome', sh: {} };
  logA(d, 'a créé le dossier ' + d + ' · ' + nom + ' (' + lcf(T.l) + ')');
  if (v.lk === 'inv') logA(d, 'a invité ' + (v.dir || 'le dirigeant') + ' à relier son espace Piliqi');
  closeModal(); toast('Dossier <b>' + d + '</b> créé : plan comptable, journaux, TVA et échéancier sont prêts', 'ok');
  go({ v: 'dos', d, t: 'onb' });
});

/* ------------------------------------------------------------------ mise en place d'un nouveau dossier */
function mandList(d) {
  const D = DOS[d], L = [];
  if (D.ty !== 'asso') L.push(['edi', 'Mandat de télétransmission (EDI) sur impots.gouv']);
  if (['is', 'shop', 'ei', 'bnc', 'lmnp'].includes(D.ty)) L.push(['pro', 'Accès à l’espace professionnel (avis de CFE, compte fiscal)']);
  L.push(['sepa', 'Mandat SEPA pour les honoraires']);
  if (D.eff > 0) L.push(['urssaf', 'Habilitation net-entreprises (DSN, URSSAF)']);
  return L;
}
function onbSteps(d) {
  const D = DOS[d], O = S.onb[d] || (S.onb[d] = { mand: {} }), L = S.L[d], st = [];
  const lmTx = O.lm === 'signed' ? 'Signée électroniquement le ' + fd(O.lmAt.slice(0, 10)) : O.lm === 'sent' ? 'Envoyée pour signature électronique' : '';
  st.push({ k: 'lcb', ti: 'Identification du client (vigilance LCB-FT)', tx: 'Pièce d’identité du dirigeant, bénéficiaires effectifs, niveau de risque : à faire avant d’accepter la mission.', ok: !!O.lcb,
    done: O.lcb && 'Vérifiée le ' + fd(O.lcb.dt) + ' par ' + pname(O.lcb.by) + ' · vigilance standard', act: btn(ic('shield', 15) + 'Vérifier l’identité', 'onbdo', { d, k: 'lcb' }, 'p s') });
  st.push({ k: 'lm', ti: 'Lettre de mission', tx: 'Générée à partir du type de dossier et des missions cochées, signée électroniquement par le client.', ok: O.lm === 'signed', done: lmTx,
    act: O.lm === 'sent' ? chip('Envoyée · en attente', 'info s') + btn('Signée par le client (démo)', 'onbdo', { d, k: 'lmsig' }, 'q s') : goBtn('Relire', { v: 'dos', d, t: 'mission' }, 'q s') + btn(ic('send', 15) + 'Envoyer pour signature', 'onbdo', { d, k: 'lm' }, 'p s', !O.lcb, O.lcb ? '' : 'Identifiez d’abord le client') });
  if (D.orig === 'reprise') st.push({ k: 'conf', ti: 'Lettre au confrère', tx: 'Le cabinet prévient le confrère qui suivait le dossier avant d’accepter la mission (code de déontologie).', ok: !!O.conf,
    done: O.conf && 'Envoyée le ' + fd(O.conf.slice(0, 10)), act: btn(ic('send', 15) + 'Envoyer la lettre', 'onbdo', { d, k: 'conf' }, 'p s') });
  if (D.orig === 'reprise') st.push({ k: 'fec', ti: 'Reprise de la comptabilité', tx: 'Import du fichier des écritures comptables (FEC) de l’exercice précédent : balance d’ouverture, tiers' + (['T', 'M'].includes(D.tva) ? ', crédit de TVA à reporter' : '') + '.', ok: !!O.fec,
    done: O.fec && O.fec.n + ' écritures reprises · balance d’ouverture de ' + eur0(O.fec.tot), act: btn(ic('upload', 15) + 'Importer le FEC', 'onbfec', { d }, 'p s') });
  else if (D.orig === 'piliqi') st.push({ k: 'fec', ti: 'Comptabilité déjà dans Piliqi', tx: 'Ventes, achats et caisse sont déjà dans Piliqi : tout arrive classé à la liaison, sans import.', ok: L.st === 'liee',
    done: 'Données de la société reçues à la liaison', act: `<span class="muted small">${ic('link', 14)} Se fait seul à la liaison</span>` });
  else st.push({ k: 'fec', ti: 'Bilan d’ouverture', tx: 'Apport du capital, frais de constitution, compte courant du dirigeant : les écritures de création sont proposées.', ok: !!O.fec,
    done: O.fec && 'Écritures de création passées le ' + fd(O.fec.dt), act: btn(ic('book', 15) + 'Passer les écritures de création', 'onbdo', { d, k: 'open' }, 'p s') });
  const ML = mandList(d), mok = ML.every(([k]) => O.mand[k]);
  st.push({ k: 'mand', ti: 'Mandats et accès', tx: 'Ce que le client confie au cabinet pour déclarer et payer à sa place.', ok: mok, done: mok && 'Tous les mandats sont en place',
    act: `<div class="ckl">${ML.map(([k, l]) => `<label class="ck"><input type="checkbox" data-c="onbm" data-d="${d}" data-k="${k}"${O.mand[k] ? ' checked' : ''}> ${esc(l)}</label>`).join('')}</div>`, wide: 1 });
  st.push({ k: 'lk', ti: 'Espace Piliqi du client', tx: 'Le client relie son espace : pièces, factures et messages se synchronisent avec le cabinet.', ok: L.st === 'liee',
    done: L.st === 'liee' && 'Relié le ' + fd(L.since), act: L.st === 'inv' ? chip('Invitation envoyée', 'info s') + btn('Acceptée par le client (démo)', 'onbdo', { d, k: 'acc' }, 'q s') : btn(ic('link', 15) + 'Inviter le client', 'onbdo', { d, k: 'inv' }, 'p s') });
  st.push({ k: 'bank', ti: 'Banque', tx: 'Partage du compte bancaire (DSP2) depuis l’espace du client : relevés quotidiens et rapprochements automatiques.', ok: O.bank === 'on',
    done: O.bank === 'on' && 'Compte partagé · relevés reçus chaque jour', act: L.st !== 'liee' ? `<span class="muted small">${ic('lock', 14)} Après la liaison</span>` : O.bank === 'asked' ? chip('Demande envoyée', 'info s') + btn('Partagé par le client (démo)', 'onbdo', { d, k: 'bankon' }, 'q s') : btn(ic('bank', 15) + 'Demander le partage', 'onbdo', { d, k: 'bank' }, 'p s') });
  return st;
}
const onbLeft = d => onbSteps(d).filter(s => !s.ok).length;
function onbDos(d, r) {
  const D = DOS[d], L = S.L[d], st = onbSteps(d), left = st.filter(s => !s.ok).length;
  const t = ['onb', 'fiche', 'mission'].includes(r.t) ? r.t : 'onb';
  const tabs = [{ k: 'onb', l: 'Mise en place', n: left }, { k: 'fiche', l: 'Fiche du dossier' }, { k: 'mission', l: 'Lettre de mission' }];
  const lk = L.st === 'liee' ? chip(ic('link', 13) + 'Espace relié depuis le ' + fd(L.since), 'ok') : L.st === 'inv' ? chip('Invitation envoyée ' + ftime(L.invAt), 'info') : chip('Espace client non relié', 'bad');
  const head = `<div class="dhead">
    <div class="crumb">${goLink('Clients', { v: 'c', t: 'clients' })}<span aria-hidden="true">›</span><span>Dossier ${d}</span></div>
    <div class="dtop"><span class="dcode c-${D.color}">${d}</span><div class="dtt"><h1>${esc(D.nom)}</h1><p class="sub">${esc(D.act)} · ${esc(NTY[D.ty].l)} · créé le ${fd(D.created.slice(0, 10))} par ${esc(pname(D.by))}</p></div></div>
    <div class="dmeta">${left ? chip('Mise en place · ' + (st.length - left) + '/' + st.length, 'warn') : chip(ic('check', 13) + 'Dossier prêt', 'ok')}${lk}<span class="team">${equipeDuDossier(d).map(m => avMembre(m, 'sm')).join('')}</span></div>
    <nav class="tabs" aria-label="Onglets du dossier">${tabs.map(x => `<button class="tab${x.k === t ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d, t: x.k }))}"${x.k === t ? ' aria-current="page"' : ''}>${x.l}</button>`).join('')}</nav>
  </div>`;
  return head + `<div class="tabp">${t === 'fiche' ? pgFiche(d) : t === 'mission' ? onbLM(d) : onbView(d, st)}</div>`;
}
function onbView(d, st) {
  const D = DOS[d], T = NTY[D.ty], n = st.filter(s => s.ok).length;
  let h = `<div class="ph2"><div><h2>Mise en place du dossier</h2><p class="sub">Piliqi a déjà paramétré le dossier ; il reste les étapes qui demandent le client ou le cabinet.</p></div></div>`;
  h += n === st.length ? callout('ok', 'Dossier prêt', 'La production démarre avec les premières pièces : elles arriveront dans « Pièces » dès que le client les dépose dans son espace Piliqi.')
    : `<div class="onbm">${meter(n / st.length * 100)}<span><b>${n} sur ${st.length}</b> étapes faites</span></div>`;
  const list = `<ol class="onbl">${st.map((s, i) => `<li class="${s.ok ? 'ok' : ''}${s.wide ? ' wide' : ''}"><span class="obn">${s.ok ? ic('check', 15) : i + 1}</span><div class="obt"><b>${esc(s.ti)}</b><p>${esc(s.tx)}</p>${s.ok && s.done ? `<p class="okline">${ic('check', 14)} ${esc(s.done)}</p>` : ''}</div>${s.ok ? '' : `<div class="oba">${s.act}</div>`}</li>`).join('')}</ol>`;
  const auto = `<ul class="kv sm"><li><span>Plan comptable</span><span>${esc(T.plan)}</span></li><li><span>Journaux</span><span>${esc(T.jx.concat(D.eff > 0 && D.paie !== 'none' ? ['Paie'] : []).join(', '))}</span></li><li><span>TVA</span><span>${esc(TVAL[D.tva])}</span></li><li><span>Déclaration annuelle</span><span>${esc(NDECL[D.ty])}</span></li><li><span>Exercice</span><span>${esc(D.ex)}</span></li></ul>
    ${['T', 'M', 'F'].includes(D.tva) ? `<p class="muted small">${ic('file', 14)} Facturation électronique : réception depuis le 01/09/2026, émission et e-reporting depuis le 01/09/2027, par la plateforme agréée reliée à Piliqi.</p>` : ''}<p class="muted small">${ic('shield', 14)} Règles ${RULES_V} : les changements de loi s’appliquent seuls à ce dossier.</p>`;
  return h + grid('g2w', card('Étapes', list), '<div>' + card('Paramétré automatiquement', auto, chip(ic('check', 13) + 'Fait', 'ok s')) + card('Prochaines obligations', obList(ncOblig(D).slice(0, 7))) + '</div>');
}
A.onbdo = ecrit('transition.l', ds => {
  const d = ds.d, D = DOS[d], O = S.onb[d], L = S.L[d], k = ds.k, me = S.per;
  if (!O) return;
  const prodK = ['open', 'bank'].includes(k), ok = prodK ? can('prod') : ['lmsig', 'acc', 'bankon'].includes(k) ? can('invite', 1) || can('prod') : can('invite', 1);
  if (!ok) return toast('Cette étape est réservée ' + (prodK ? 'aux collaborateurs comptables du dossier' : 'aux experts-comptables et chefs de mission') + '.', 'warn');
  if (k === 'lcb') { O.lcb = { dt: TODAY, by: me }; logA(d, 'a vérifié l’identité du client et ses bénéficiaires effectifs (vigilance LCB-FT)'); toast('Identification enregistrée dans le dossier permanent', 'ok'); }
  if (k === 'lm') { if (!O.lcb) return toast('Identifiez d’abord le client (LCB-FT).', 'warn'); O.lm = 'sent'; O.lmSent = stamp(); logA(d, 'a envoyé la lettre de mission pour signature électronique'); toast('Lettre de mission envoyée pour signature', 'ok'); }
  if (k === 'lmsig') { O.lm = 'signed'; O.lmAt = stamp(); logA(d, 'a signé électroniquement la lettre de mission', D.dirn || 'Le client'); toast('Lettre de mission signée : elle rejoint le dossier permanent', 'ok'); }
  if (k === 'conf') { O.conf = stamp(); logA(d, 'a envoyé la lettre d’information au confrère'); toast('Lettre au confrère envoyée', 'ok'); }
  if (k === 'open') { O.fec = { dt: TODAY, n: 4, tot: 100000 }; logA(d, 'a passé les écritures de création (apport du capital, frais de constitution)'); toast('Écritures de création passées', 'ok'); }
  if (k === 'inv') { S.L[d] = { st: 'inv', invAt: stamp(), invBy: me, sh: {} }; logA(d, 'a invité le client à relier son espace Piliqi'); toast('Invitation envoyée', 'ok'); }
  if (k === 'acc') { Object.assign(L, { st: 'liee', since: TODAY, sh: { fact: 1, pieces: 1, banque: 0, paie: D.eff > 0 ? 1 : 0, jur: 1 } }); logA(d, 'a accepté l’invitation et relié son espace Piliqi', D.dirn || 'Le client'); toast('Espace relié : les documents se synchronisent', 'ok'); }
  if (k === 'bank') { O.bank = 'asked'; logA(d, 'a demandé le partage du compte bancaire'); toast('Demande de partage envoyée au client', 'ok'); }
  if (k === 'bankon') { O.bank = 'on'; L.sh.banque = 1; logA(d, 'a partagé son compte bancaire avec le cabinet', D.dirn || 'Le client'); toast('Compte bancaire partagé', 'ok'); }
  render();
});
CH.onbm = ecrit('transition.onb', el => { const O = S.onb[el.dataset.d]; if (!O) return; if (!can('invite', 1)) { toast('Les mandats sont enregistrés par un expert-comptable ou un chef de mission.', 'warn'); return render(); } O.mand[el.dataset.k] = el.checked ? TODAY : 0; logA(el.dataset.d, (el.checked ? 'a enregistré : ' : 'a retiré : ') + mandList(el.dataset.d).find(x => x[0] === el.dataset.k)[1].toLowerCase()); render(); });
A.onbfec = affichage(ds => {
  if (!can('prod')) return toast('La reprise de la comptabilité est réservée aux collaborateurs comptables du dossier.', 'warn');
  const d = ds.d, D = DOS[d], n = Math.max(180, Math.round(D.ca / 60000)), tot = Math.round(D.ca * 0.62 / 100) * 100, cr = ['T', 'M'].includes(D.tva) ? Math.round(D.ca * 0.0016 / 100) * 100 : 0;
  const fn = 'FEC-' + D.siren.replace(/\s/g, '') + '-20261231.txt';
  openModal('Reprise de la comptabilité', `<div class="fecbox">${ic('file', 22)}<div><b class="mono">${esc(fn)}</b><small class="blk muted">Fichier des écritures comptables de l’exercice 2026, transmis par le confrère</small></div></div>
    <ul class="ctl sm">${[['Format conforme (article A47 A-1 du livre des procédures fiscales)', 'ok'], ['Écritures équilibrées, débit = crédit', 'ok'], ['Numérotation continue, dates dans l’exercice', 'ok'], [Math.round(n * 0.11) + ' comptes reconnus, 3 rapprochés automatiquement du plan du cabinet', 'ok']].map(([t, s]) => `<li>${stIcon(s)}<div>${esc(t)}</div></li>`).join('')}</ul>
    <ul class="kv sm"><li><span>Écritures</span><b>${n.toLocaleString('fr-FR')}</b></li><li><span>Balance d’ouverture au 01/01/2027</span><b>${eur(tot)}</b></li>${cr ? `<li><span>Crédit de TVA à reporter (dernière CA3)</span><b>${eur(cr)}</b></li>` : ''}</ul>
    ${cr ? `<p class="muted small">${ic('info', 14)} Le crédit est reporté en ligne 22 de la première déclaration faite dans Piliqi, comme pour le crédit de départ des autres dossiers.</p>` : ''}`,
    btn('Annuler', 'mclose', {}, 'q') + btn(ic('check', 16) + 'Reprendre la balance d’ouverture', 'onbfecok', { d, n, tot, cr }, 'p'));
});
A.onbfecok = ecrit('transition.onb', ds => {
  if (!can('prod')) return;
  const d = ds.d, O = S.onb[d]; O.fec = { dt: TODAY, n: +ds.n, tot: +ds.tot, cr: +ds.cr };
  logA(d, 'a repris la comptabilité 2026 (' + ds.n + ' écritures, FEC du confrère)'); closeModal(); toast('Balance d’ouverture reprise', 'ok'); render();
});
function onbLM(d) {
  const D = DOS[d], O = S.onb[d] || {}, T = NTY[D.ty];
  const st = O.lm === 'signed' ? chip(ic('check', 13) + 'Signée le ' + fd(O.lmAt.slice(0, 10)), 'ok') : O.lm === 'sent' ? chip('Envoyée · en attente de signature', 'info') : chip('Brouillon généré', 'warn');
  const mis = (D.m || []).map(k => `<li><b>${esc(MISL[k])}</b>${k === 'comptes' ? ' · norme professionnelle de présentation des comptes (NP 2300) de l’Ordre des experts-comptables' : k === 'tenue' ? ' · à partir des pièces déposées dans Piliqi et des relevés bancaires' : k === 'paie' ? ' · bulletins, DSN mensuelle, déclarations sociales' : k === 'fisc' ? ' · ' + esc(NDECL[D.ty]) + (['T', 'M'].includes(D.tva) ? ', déclarations de TVA' : '') : ''}</li>`).join('');
  return `<div class="ph2"><div><h2>Lettre de mission</h2><p class="sub">Générée automatiquement, modifiable avant l’envoi ; signée électroniquement par le client depuis son espace Piliqi.</p></div>${st}</div>
  <article class="lmdoc"><header><b>Cabinet Exemple</b><span>Société d’expertise comptable inscrite au tableau de l’Ordre</span></header>
  <h3>Lettre de mission · ${esc(D.nom)}</h3>
  <p>Entre le Cabinet Exemple et ${esc(D.nom)}${D.forme ? ', ' + esc(lcf(D.forme)) : ''}, SIREN ${esc(D.siren)}, représentée par ${esc(D.dirn || 'son dirigeant')}${D.dirq ? ', ' + esc(D.dirq) : ''}.</p>
  <h4>Missions confiées</h4><ul>${mis || '<li>À compléter</li>'}</ul>
  <h4>Exercice et régimes</h4><p>${esc(D.ex)} · ${esc(T.imp)} (${esc(T.cat)}) · TVA : ${esc(lcf(TVAL[D.tva]))}.</p>
  <h4>Qui fait quoi</h4><p>Le client dépose ses pièces et répond aux demandes dans son espace Piliqi ; le cabinet saisit, contrôle, prépare les déclarations et ne les télétransmet qu’après l’accord du client.</p>
  <h4>Honoraires</h4><p>${esc(D.honTxt)}, révisables chaque année, prélevés par mandat SEPA.</p>
  <h4>Équipe</h4><p>${Object.entries(D.team).map(([k, p]) => esc(personne(p).n) + ' (' + esc(ROLE[k].toLowerCase()) + ')').join(', ')}.</p>
  <footer>Conditions générales de l’Ordre des experts-comptables · vigilance contre le blanchiment (LCB-FT) · protection des données (RGPD)</footer></article>
  ${O.lm === 'signed' ? '' : `<div class="acts">${O.lm === 'sent' ? btn('Signée par le client (démo)', 'onbdo', { d, k: 'lmsig' }, 'q') : btn(ic('send', 16) + 'Envoyer pour signature', 'onbdo', { d, k: 'lm' }, 'p', !O.lcb, O.lcb ? '' : 'Identifiez d’abord le client')}</div>`}`;
}

/* ------------------------------------------------------------------ fiche du dossier (tous les dossiers) */
function effOf(D) { if (D.eff != null) return D.eff; const m = /(\d+)\s+salarié/.exec(D.act || ''); return m ? +m[1] : 0; }
function pgFiche(d) {
  const D = DOS[d], J = (typeof JUR !== 'undefined' && JUR[d]) || null, L = S.L[d] || { st: 'autonome', sh: {} }, O = (S.onb || {})[d], cr = (S.cred || {})[d], N = !!D.onb, mir = MIRV;
  const eff = effOf(D), dirP = D.dir && personne(D.dir);
  const kvl = R => `<ul class="kv">${R.filter(Boolean).map(([k, v]) => `<li><span>${k}</span><span>${v}</span></li>`).join('')}</ul>`;
  const ident = kvl([['Dénomination', `<b>${esc(D.nom)}</b>`], ['Forme', esc(J ? J.forme + ' au capital de ' + J.cap : D.forme)], ['SIREN', `<span class="mono">${esc(D.siren)}</span>`], ['Activité', esc(D.ape)], ['Siège', esc(D.adr)],
    D.cre ? ['Création', fd(D.cre)] : null, ['Dirigeant', esc(J ? J.dir : N ? (D.dirn + (D.dirq ? ', ' + D.dirq : '')) : dirP ? dirP.n + ', ' + (D.kind === 'bnc' ? 'titulaire' : 'dirigeant') : '—')],
    J ? ['Associés', esc(J.ass)] : null, (ETABS[d] || []).length ? ['Établissements', esc(ETABS[d].map(m => m[1]).join(' · '))] : null]);
  const tva = N ? TVAL[D.tva] : D.kind === 'is' ? 'CA3 ' + (D.tvaPer === 'T' ? 'trimestrielle' : 'mensuelle') + ' · échéance le ' + D.tvaDay + ' du mois' : 'Exonérée (soins médicaux, art. L. 213-98 du CIBS)';
  const fisc = kvl([['Régime', esc(N ? NTY[D.ty].imp + ' · ' + NTY[D.ty].cat : D.kind === 'bnc' ? 'Impôt sur le revenu · BNC, déclaration contrôlée' : 'Impôt sur les sociétés · BIC')], ['TVA', esc(tva)], ['Exercice', esc(D.ex)], ['Déclaration annuelle', esc(N ? NDECL[D.ty] : D.kind === 'bnc' ? 'Déclaration 2035 et annexes' : 'Liasse 2065 et annexes')],
    cr ? ['Crédit de TVA de départ', eur(cr.st === 'a_verifier' ? cr.decl : cr.cabinet) + ' · ' + ({ a_verifier: 'à vérifier', verifie: 'vérifié', corrige: 'corrigé' })[cr.st]] : null]) +
    (D.feats ? `<div class="chips">${[D.feats.marge && 'Régime de la marge', D.feats.mandat && 'Recharges en mandat', D.feats.depot && 'Dépôt-vente', D.feats.dom && 'Taux des DOM', D.feats.oss && 'Guichet unique OSS', D.feats.aic && 'Achats dans l’Union', D.feats.exp && 'Exportations'].filter(Boolean).map(x => chip(x, 'info s')).join('')}</div>` : '');
  const paie = N ? PAIEL[D.paie] : d === '0427' ? 'Bulletins et DSN faits par le cabinet' : D.paieExt || (SEED.PAIEX || {})[d] ? 'Prestataire de paie : le cabinet comptabilise' : 'Aucun salarié';
  const soc = kvl([['Effectif', eff ? plural(eff, 'salarié') : 'Aucun salarié'], ['Paie', esc(paie)], eff ? ['DSN', 'Mensuelle, le 15'] : null]);
  const team = equipeFicheHtml(d, mir);
  const mis = `<ul class="ticks">${(D.mission || []).map(m => `<li>${esc(m)}</li>`).join('')}</ul>` + kvl([['Honoraires', esc(D.honTxt)], mir ? null : ['Budget temps', (D.temps || 0).toLocaleString('fr-FR') + ' h passées sur ' + D.budget + ' h prévues']]);
  const shN = { fact: 'Factures', pieces: 'Pièces', banque: 'Banque', paie: 'Paie', jur: 'Juridique' };
  const esp = L.st === 'liee' ? `<p>${chip(ic('link', 13) + 'Relié depuis le ' + fd(L.since), 'ok')}</p><div class="chips">${Object.entries(shN).map(([k, l]) => chip((L.sh || {})[k] ? ic('check', 12) + l : l + ' · non partagé', (L.sh || {})[k] ? 'ok s' : 's')).join('')}</div>`
    : L.st === 'inv' ? `<p>${chip('Invitation envoyée ' + ftime(L.invAt), 'info')}</p>` : `<p>${chip('Espace client non relié', 'bad')}</p>`;
  const DP = permDocs(d);
  const perm = `<ul class="ctl sm">${DP.map(x => `<li>${stIcon(x.ok ? 'ok' : 'warn')}<div><b>${esc(x.l)}</b>${x.s ? `<p>${esc(x.s)}</p>` : ''}</div></li>`).join('')}</ul>`;
  const obl = N ? obList(ncOblig(D).slice(0, 6)) : echList(echeances(d).filter(e => e.st !== 'done').slice(0, 6), false);
  return `<div class="ph2"><div><h2>Fiche du dossier</h2><p class="sub">${mir ? 'La fiche que tient votre cabinet, à l’identique.' : 'Identité, régimes, mission et dossier permanent, tenus à jour par l’annuaire des entreprises, la liaison Piliqi et les règles ' + RULES_V + '.'}</p></div></div>` +
    grid('g2', card('Identité', ident), card('Fiscalité', fisc)) + grid('g2', card('Mission et équipe', mis + team), '<div>' + card('Social', soc) + lienFicheHtml(d, esp, mir) + '</div>') +
    grid('g2', card('Dossier permanent', perm, chip(DP.filter(x => x.ok).length + '/' + DP.length, DP.every(x => x.ok) ? 'ok s' : 'warn s')), card('Prochaines obligations', obl));
}
function permDocs(d) {
  const D = DOS[d], O = (S.onb || {})[d], N = !!D.onb, soc = N ? ['is', 'shop', 'sci'].includes(D.ty) : D.kind === 'is';
  const ok = k => !N || !!(O && (k === 'lcb' ? O.lcb : k === 'lm' ? O.lm === 'signed' : k === 'edi' ? O.mand.edi : k === 'sepa' ? O.mand.sepa : k === 'fec' ? O.fec : 0));
  const L = [];
  if (soc) L.push({ l: 'Statuts à jour', ok: true, s: N ? 'Récupérés de l’annuaire des entreprises' : '' }, { l: 'Extrait Kbis de moins de trois mois', ok: true });
  else if (N && D.ty === 'asso') L.push({ l: 'Statuts et récépissé de déclaration en préfecture', ok: true });
  else L.push({ l: 'Avis de situation au répertoire SIRENE', ok: true });
  L.push({ l: 'Pièce d’identité du dirigeant et bénéficiaires effectifs', ok: ok('lcb'), s: N && !ok('lcb') ? 'Vigilance LCB-FT à faire' : '' });
  L.push({ l: 'Lettre de mission signée', ok: ok('lm'), s: N && !ok('lm') ? 'Signature électronique en attente' : '' });
  if (!N || D.ty !== 'asso') L.push({ l: 'Mandat de télétransmission (EDI)', ok: ok('edi') });
  L.push({ l: 'Mandat SEPA et relevé d’identité bancaire', ok: ok('sepa') });
  if (N && D.orig === 'reprise') L.push({ l: 'FEC et comptes de l’exercice précédent', ok: ok('fec'), s: ok('fec') ? '' : 'À reprendre du confrère' });
  if (!N && (D.shop || d === '0512')) L.push({ l: 'Bail commercial', ok: true });
  if (!N && (D.paieExt || (SEED.PAIEX || {})[d])) L.push({ l: 'Contrat du prestataire de paie', ok: true });
  return L;
}

/* ------------------------------------------------------------------ branchements : accueil, recherche, tâches */
function cabHome2() {
  let h = cabHome();
  const rb = btn(ic('search', 16) + 'Rechercher', 'palette', {}, 'q');
  if (can('invite', 1)) h = h.replace(rb, btn(ic('plus', 16) + 'Nouveau client', 'newcli', {}, 'p') + rb);
  const NL = NLIST().filter(dosVisible);
  if (NL.length) {
    const c = card('Dossiers en mise en place', `<ul class="tasks">${NL.map(d => { const st = onbSteps(d), n = st.filter(x => x.ok).length; return `<li>${dchip(d)}<span><b>${esc(DOS[d].nom)}</b><small class="blk muted">${esc(NTY[DOS[d].ty].l)} · ${n} étape${n > 1 ? 's' : ''} sur ${st.length}</small></span>${meter(n / st.length * 100)}${goBtn('Ouvrir', { v: 'dos', d, t: 'onb' }, 'q s')}</li>`; }).join('')}</ul>`);
    const k = h.indexOf('<section class="card "><div class="ch"><h3>Portefeuille');
    h = k >= 0 ? h.slice(0, k) + c + h.slice(k) : h + c;
  }
  return h;
}
function sideNew(r) {
  let h = '';
  for (const d of NLIST().filter(dosVisible)) {
    const L = S.L[d] || {}, on = r.v === 'dos' && r.d === d;
    const dot = L.st === 'liee' ? '<span class="ld on" title="Espace relié"></span>' : L.st === 'inv' ? '<span class="ld inv" title="Invitation envoyée"></span>' : '<span class="ld" title="Non relié"></span>';
    h += `<button class="ni${on ? ' on' : ''}" data-a="go" data-r="${esc(JSON.stringify({ v: 'dos', d, t: on ? r.t : 'onb' }))}"><span class="dsq c-${DOS[d].color}" aria-hidden="true"></span><span class="nl"><span class="nd">${d}</span> ${esc(DOS[d].court)}</span>${dot}</button>`;
  }
  if (can('invite', 1)) h += `<button class="ni nadd" data-a="newcli">${ic('plus', 16)}<span class="nl">Nouveau client</span></button>`;
  return h;
}

/* ------------------------------------------------------------------ parcours guidé : un nouveau client */
const firstNew = () => { const d = NLIST()[0]; return d ? { v: 'dos', d, t: 'onb' } : { v: 'home' }; };
TOUR.push({ ti: 'Un nouveau client, de A à Z', steps: [
  { tx: 'Paul R. clique sur « Nouveau client » : le SIREN remplit l’identité ; Piliqi propose régimes, plan comptable, échéancier et honoraires.', p: 'paul', r: { v: 'home' }, ok: () => NLIST().length > 0 },
  { tx: 'Paul R. identifie le client (vigilance LCB-FT) et lui envoie la lettre de mission générée.', p: 'paul', get r() { return firstNew(); }, ok: () => NLIST().some(d => S.onb[d] && S.onb[d].lm) },
  { tx: 'Lettre au confrère, reprise du FEC, mandats, liaison Piliqi et banque : le dossier est prêt.', p: 'paul', get r() { return firstNew(); }, ok: () => NLIST().some(d => onbLeft(d) === 0) } ] });
