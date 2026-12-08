'use strict';
/* ==================================================================
   CHARGES : la page réelle de PILIQI (App\Filament\PageDesCharges,
   modèle C1). La même page sert la société (propriétaire,
   administrateurs), le cabinet lié (« pour le comptable ») et le
   responsable d'un établissement (« Charges de l’établissement »). Textes, champs,
   aides, colonnes, gestes, refus et notifications repris du dépôt.
   ================================================================== */
CHG_TYPES.autres = 'Autres';
NDF.tp = 1;
const TYPES_PILIQI = ['loyer', 'electricite', 'gaz', 'eau', 'telephone_internet', 'assurances', 'honoraires', 'entretien_reparations', 'fournitures', 'carburant', 'vehicule_tourisme', 'hebergement',
  'repas_receptions', 'cadeaux', 'transport_personnes', 'frais_bancaires', 'publicite', 'transport_marchandises', 'sous_traitance', 'location_materiel', 'formation', 'abonnements_logiciels', 'autres'];
const TYPES_BIENS = ['eau', 'fournitures', 'carburant', 'vehicule_tourisme', 'cadeaux'];
/* EtatDeLaCharge : valeur, symbole, libellé, couleur, avancement */
const ETAT_CH = {
  sc: { v: 'piece_sans_chiffres', s: '◦', l: 'Pièce sans chiffres', c: 'gray', rg: 1 },
  av: { v: 'a_valider', s: '!', l: 'À valider', c: 'warning', rg: 2 },
  ok: { v: 'validee', s: '✓', l: 'Validée', c: 'success', rg: 3 },
  renv: { v: 'renvoyee', s: '↩', l: 'Renvoyée au client', c: 'danger', rg: 0 },
};
const ORIGINE_CH = { client: 'Saisie du client', cab: 'Saisie du comptable', pa: 'Plateforme agréée' };
const VALIDEE_PAR = { cabinet: 'Validée par le cabinet', expert: 'Validée par l’expert-comptable', prop: 'Validée par le propriétaire' };
const TAUX_CH = [[20, '20 %'], [10, '10 %'], [8.5, '8,5 %'], [5.5, '5,5 %'], [2.1, '2,1 %'], [0, '0 % ou sans TVA']];
const VUES_CH = { toutes: 'Toutes les charges', a_valider: 'À valider', renvoyees: 'Renvoyées au client' };
const TX_CH = {
  PIECE: 'Facultative pour l’enregistrer, obligatoire pour la valider : une TVA ne se déduit pas sans pièce. Elle remplace la pièce d’avant.',
  FOUR: 'Texte libre, ou un fournisseur de vos établissements ou de vos charges ; aucune fiche de fournisseur n’est créée.',
  NUM: 'Facultatif pour un ticket.',
  MOIS: 'Calculé par défaut depuis les dates ; le comptable fixe le mois définitif.',
  HF: 'Autoliquidation : la ligne se saisit HT, sa TVA est à la fois due et déductible, sans effet sur la TVA à payer.',
  UTIL: 'Sinon véhicule de tourisme (80 % de la TVA déductible).',
  A_CONFIRMER: 'À confirmer au paiement : la TVA d’une prestation de services se déduit en principe au mois de son paiement, sauf si le fournisseur a opté pour les débits.',
  CADEAUX: 'Déductible seulement pour un cadeau de 73 € TTC au plus par bénéficiaire et par an : à corriger par le comptable si c’est le cas.',
  CONSIGNE_ECARTS: 'Pour garder les montants de la pièce, confirmez-les : la ligne sera marquée « TVA à vérifier ».',
  CONSIGNE_DOUBLON: 'Vérifiez que ce n’est pas la même pièce, puis confirmez pour l’enregistrer quand même.',
  REFUS_SANS_RIEN: 'Déposez la pièce de la charge, ou écrivez ses chiffres.',
  REFUS_COMPTABLE_SANS_PIECE: 'Une charge que vous ajoutez est validée à l’enregistrement : joignez sa pièce, une TVA ne se déduit pas sans pièce.',
  REFUS_DEDUCTIBLE: 'La TVA déductible d’une ligne ne dépasse jamais sa TVA.',
  REFUS_DEUX_LIGNES: 'Une charge n’a qu’une ligne par taux de TVA.',
  REFUS_DATE: 'La date de la pièce n’est pas un jour valable.',
  REFUS_FOURNISSEUR: 'Écrivez le fournisseur de la pièce avec ses chiffres.',
  REFUS_DOUBLON: 'Une charge de ce fournisseur porte déjà ce numéro de pièce dans la société : elle est déjà saisie.',
  REFUS_TYPE: 'Ce type de charge n’est pas proposé dans cette société.',
  REFUS_SANS_PIECE_SAISIE: 'Cette charge n’a pas de pièce : déposez-la, ou écrivez ses chiffres.',
  REFUS_VALIDEE_SAISIE: 'Cette charge est validée : seul votre comptable la corrige encore, avec un motif.',
  REFUS_VALIDER_DROIT: 'Seul votre comptable valide les charges, ou le propriétaire d’une société qui n’a aucun comptable.',
  REFUS_VALIDER_ETAT: 'Seule une charge à valider, avec ses chiffres, se valide.',
  REFUS_SANS_PIECE: 'Cette charge n’a pas de pièce : une TVA ne se déduit pas sans pièce.',
  REFUS_RENVOI_DROIT: 'Seul votre comptable renvoie une charge au client.',
  REFUS_SANS_MOT: 'Écrivez au client pourquoi vous lui renvoyez cette charge.',
  REFUS_CORR_DROIT: 'Seul un compte qui valide les charges corrige une charge validée.',
  REFUS_SANS_MOTIF: 'Écrivez le motif de la correction.',
  REFUS_SANS_CHIFFRES: 'Une charge validée garde ses chiffres : écrivez au moins une ligne.',
  REFUS_SUPPR_DROIT: 'Seuls la personne qui a déposé cette charge et votre comptable la suppriment.',
  REFUS_VALIDEE: 'Une charge validée ne s’efface jamais : votre comptable la corrige.',
  REFUS_TYPES_DROIT: 'Vous ne gérez pas les types de charge de cette société.',
  REFUS_NOM: 'Écrivez le nom du type de charge.',
  REFUS_DEJA: 'Ce type de charge existe déjà dans la société.',
  REFUS_DE_PILIQI: 'Ce type de charge est déjà dans la liste de PILIQI.',
  REFUS_UTILISE: 'Ce type de charge est déjà porté par une charge : il ne se supprime pas, il s’archive.',
  REFUS: 'Vous n’êtes pas, ou plus, autorisé à faire cela sur les charges de cette société.',
};
const RAISON_DEDUCTION = {
  vehicule_tourisme: 'TVA non déductible : véhicule de tourisme (achat, location, entretien).',
  hebergement: 'TVA non déductible : hébergement du dirigeant ou du personnel.',
  transport_personnes: 'TVA non déductible : transport de personnes.',
  cadeaux: TX_CH.CADEAUX,
  carburant: 'Carburant d’un véhicule de tourisme : 80 % de la TVA se déduisent (100 % pour un véhicule utilitaire).',
};
/* textes du crédit de TVA (TextesDuCreditDeTva, MessagesDuCreditDeTva, CreditsDeTva) */
const TX_CR = {
  SANS_LES_REMBOURSEMENTS: 'Sans les remboursements de crédit de TVA demandés : ils se noteront avec l’état de TVA.',
  SANS_LE_REPORT: 'Sans le report du crédit de TVA, qui ne se calcule que sur toute la société, tous ses établissements et ses charges compris : chaque mois montre sa seule TVA.',
  TITRE: 'Votre crédit de TVA',
  CONSEIL: 'Faites vérifier ce montant par votre expert-comptable : il figure à la ligne « Crédit de TVA à reporter » de votre déclaration. Une erreur fausse toute la TVA à payer qui suit.',
  REFUS_POSITIF: 'Une TVA à payer de votre déclaration a été payée avec elle : elle ne se reporte pas. Saisissez votre crédit en négatif, ou 0 € si vous n’en avez pas.',
  REFUS_DEJA_DECLAREE: 'Le crédit de cette période est déjà indiqué : changez-le sur sa ligne.',
  REFUS_UN_SEUL: 'Le crédit de TVA est déjà indiqué : changez-le avec « Modifier » (ou « Corriger » pour le comptable) sur sa ligne.',
  REFUS: 'Seuls le propriétaire de la société et son comptable indiquent son crédit de TVA.',
  REFUS_MODIF_DROIT: 'Seul le propriétaire modifie le crédit de TVA indiqué : votre comptable le corrige avec un motif.',
  REFUS_MODIF_INCHANGE: 'Ce crédit de TVA est déjà de ce montant.',
  REFUS_CONF_DROIT: 'Seul le comptable de la société vérifie son crédit de TVA.',
  REFUS_DEJA_VERIFIE: 'Ce crédit de TVA est déjà vérifié.',
  REFUS_CORR_DROIT: 'Seul le comptable de la société corrige son crédit de TVA : le propriétaire le modifie.',
  REFUS_CORR_MOTIF: 'Dites pourquoi vous corrigez ce crédit de TVA.',
  REFUS_CORR_INCHANGE: 'Le montant n’a pas changé : confirmez plutôt ce crédit de TVA.',
};

/* ------------------------------------------------------------------ types de charge (TypesDeCharge) */
function typesCh(d) {
  S.ctypes = S.ctypes || {};
  if (!S.ctypes[d]) S.ctypes[d] = { hab: TYPES_PILIQI.filter(k => ['loyer', 'electricite'].includes(k) || chargesOf(d).some(x => x.ty === k)), soc: d === '0702' ? [{ id: 'ty1', l: 'Dégustations dans l’établissement', nat: 'services', arch: 0 }] : d === '0641' ? [{ id: 'ty2', l: 'Réparations sous-traitées (écrans)', nat: 'services', arch: 0 }, { id: 'ty3', l: 'Location de stand (salons)', nat: 'services', arch: 1 }] : [] };
  return S.ctypes[d];
}
function socTypeLab(k) {
  if (!k || !String(k).startsWith('societe:')) return null;
  const id = k.slice(8);
  for (const T of Object.values(S.ctypes || {})) { const t = (T.soc || []).find(x => x.id === id); if (t) return t.l; }
  return 'Type de la société';
}
const typeChLab = k => CHG_TYPES[k] || socTypeLab(k) || (k === 'nc' ? 'À classer' : k || '—');
const typeSoc = (d, k) => String(k || '').startsWith('societe:') ? typesCh(d).soc.find(x => 'societe:' + x.id === k) : null;
function natureCh(d, k) { const t = typeSoc(d, k); return t ? t.nat : TYPES_BIENS.includes(k) ? 'biens' : 'services'; }
function partDeduite(k, util) { return ['vehicule_tourisme', 'hebergement', 'transport_personnes', 'cadeaux'].includes(k) ? 0 : k === 'carburant' ? (util ? 1 : 0.8) : 1; }
function raisonDeduction(k, util) { return k === 'carburant' && util ? null : RAISON_DEDUCTION[k] || null; }
/* le mois de TVA proposé (PropositionsDeTva::moisDeTva) */
function moisPropose(d, k, dt, dp) { if (!dt) return ''; return natureCh(d, k) === 'biens' ? dt.slice(0, 7) : (dp || dt).slice(0, 7); }
function typeOptionsCh(d, cur) {
  const T = typesCh(d), soc = T.soc.filter(t => !t.arch || 'societe:' + t.id === cur).sort((a, b) => a.l.localeCompare(b.l));
  const o = { 'Liste de PILIQI': TYPES_PILIQI.map(k => [k, CHG_TYPES[k]]) };
  if (soc.length) o['Types de la société'] = soc.map(t => ['societe:' + t.id, t.l]);
  return o;
}

/* ------------------------------------------------------------------ accès (AccesAuxCharges, DroitsSurLesCharges) */
const aUnComptable = d => !!(S.L[d] && S.L[d].st === 'liee');
function accesCh(d, mode) {
  const sc = scope(), all = (ETABS[d] || []).map(m => m[0]);
  if (mode === 'cab' || mode === 'mir') {
    const act = mode === 'cab' && !MIRV && can('prod');
    return { comptable: true, voit: true, etabs: null, soc: true, ajoute: act, saisit: act, valide: act, renvoie: act, types: act, prop: false, credit: act ? 'verifie' : 'voit', complete: true, ecran: 'cab', act };
  }
  if (mode === 'etab') {
    const g = (route() || {}).g || (sc.mgs || [])[0];
    return { comptable: false, voit: true, etabs: [g], soc: false, ajoute: true, saisit: true, valide: false, renvoie: false, types: false, prop: false, credit: null, complete: false, ecran: 'etab', act: true };
  }
  const prop = sc.role === 'prop', toute = ['prop', 'admin'].includes(sc.role), act = !MIRV;
  return { comptable: false, voit: true, etabs: toute ? null : (sc.mgs || []), soc: true, ajoute: act, saisit: act, valide: act && prop && !aUnComptable(d), renvoie: false, types: act && ['prop', 'admin', 'adminp'].includes(sc.role), prop,
    credit: prop && act ? 'declare' : toute ? 'voit' : null, complete: toute, ecran: 'soc', act };
}
const voitLaCharge = (A_, x) => (x.mg ? (!A_.etabs || A_.etabs.includes(x.mg)) : A_.soc);

/* ------------------------------------------------------------------ les charges de la société, telles que la page les lit */
function lignesCh(x, p) {
  if (p && (p.l || []).length) return p.l.map(l => { const tva = l.tva != null ? l.tva : tvr(l.ht, l.r); return { r: l.r, ht: l.ht, tva, ded: l.ded != null ? l.ded : p.rc ? tva : rnd(tva * partDeduite(p.ty || x.ty, p.util)), verif: !!l.verif }; });
  if (x.e && x.e.ch && x.e.ch.lines) return x.e.ch.lines;
  if (x.st === 'sc') return [];
  const r = [20, 10, 8.5, 5.5, 2.1, 0].find(v => tvr(x.ht, v) === x.tva);
  return [{ r: r == null ? 20 : r, ht: x.ht, tva: x.tva, ded: x.ded, verif: false }];
}
function chargesCh(d) {
  const out = [];
  for (const x of chargesOf(d)) {
    if (!(TYPES_PILIQI.includes(x.ty) || String(x.ty).startsWith('societe:'))) continue;
    const c = x.e && x.e.ch, p = x.p || (x.e && x.e.pc ? S.PC.find(y => y.id === x.e.pc) : null);
    const L = lignesCh(x, p), hf = !!((p && p.rc) || (c && c.hf));
    const ht = L.reduce((s, l) => s + l.ht, 0), tva = L.reduce((s, l) => s + l.tva, 0), ded = L.reduce((s, l) => s + l.ded, 0);
    const ym = x.st === 'ok' ? (c && c.mtva) || x.ym : (p && p.mtva) || moisPropose(d, x.ty, x.dt, p && p.dp) || x.ym;
    out.push({ k: x.k, id: p ? p.id : x.e ? x.e.id : x.k, p, e: x.e, ty: x.ty, mg: x.mg || null, four: (c && c.four) || x.four || (p && p.four) || '', num: (c && c.num) || (p && p.num) || (x.e && !x.recap ? x.num : '') || '',
      dt: x.dt, dp: (p && p.dp) || (c && c.dp) || null, ym, ht, tva, ttc: x.st === 'sc' ? 0 : hf ? ht : ht + tva, ded, L, hf, st: x.st, or: x.or === 'pa' ? 'pa' : x.or === 'client' ? 'client' : 'cab', by: x.by || (p && p.by) || null,
      byPer: p ? p.byPer || null : null, v: c ? c.v || 'cabinet' : null, vby: c ? c.vby : null, vat: c ? c.vat : null, renv: p && p.renv && x.st === 'renv' ? p.renv : null, verif: L.some(l => l.verif), fn: (p && p.fn) || (c && c.fn) || null,
      note: (p && p.note) || (c && c.note) || '', util: !!((p && p.util) || (c && c.util)) });
  }
  return out;
}
const etatCh = x => ETAT_CH[x.st];
function descEtat(x) {
  if (x.st === 'renv' && x.renv) return 'Mot du comptable : ' + (x.renv.motif || '');
  if (x.st === 'ok') return VALIDEE_PAR[x.v] || VALIDEE_PAR.cabinet;
  return '';
}

/* ------------------------------------------------------------------ filtres de la page */
function filtresCh(d) {
  S.chf = S.chf || {};
  const f = S.chf[d] || (S.chf[d] = { per: 'a2027', vue: 'toutes', mg: '', ty: null, ym: null, tvm: '2027-11' });
  return f;
}
function moisDeLaPeriode(per) { const y = per.slice(1); return Array.from({ length: 12 }, (_, i) => y + '-' + String(i + 1).padStart(2, '0')); }
function etablissementsDuFiltre(d, A_) {
  const L = (ETABS[d] || []).filter(m => !A_.etabs || A_.etabs.includes(m[0]));
  const o = [];
  if (A_.soc && L.length) o.push(['', 'Toute la société et tous les établissements'], ['_soc', 'Toute la société seulement']);
  else if (A_.soc) o.push(['', 'Toute la société']);
  L.forEach(m => o.push([m[0], m[1]]));
  return o;
}
function chargesVues(d, A_, f, sansCase) {
  const ms = moisDeLaPeriode(f.per);
  return chargesCh(d).filter(x => voitLaCharge(A_, x) && ms.includes(x.ym)
    && (f.vue === 'toutes' || (f.vue === 'a_valider' ? ['av', 'sc'].includes(x.st) : x.st === 'renv'))
    && (!f.mg || (f.mg === '_soc' ? !x.mg : x.mg === f.mg))
    && (sansCase || !f.ty || (x.ty === f.ty && x.ym === f.ym)));
}
CH.chfper = affichage(el => { const f = filtresCh(el.dataset.d); f.per = el.value; f.ty = f.ym = null; f.tvm = f.per === 'a2027' ? '2027-11' : f.per.slice(1) + '-12'; render(); });
CH.chfvue = affichage(el => { const f = filtresCh(el.dataset.d); f.vue = el.value; render(); });
CH.chfmg = affichage(el => { const f = filtresCh(el.dataset.d); f.mg = el.value; render(); });
CH.chftvm = affichage(el => { const f = filtresCh(el.dataset.d); f.tvm = el.value; render(); });

/* ------------------------------------------------------------------ les totaux de l'année : toutes les charges vues de la période, quelle que soit la vue choisie */
function totauxDeLAnneeCh(d, A_, f) {
  const ms = moisDeLaPeriode(f.per), an = f.per.slice(1);
  const L = chargesCh(d).filter(x => voitLaCharge(A_, x) && ms.includes(x.ym) && (!f.mg || (f.mg === '_soc' ? !x.mg : x.mg === f.mg)));
  const ok = L.filter(x => x.st === 'ok'), n = st => L.filter(x => st.includes(x.st)).length, som = (T, k) => T.reduce((s, x) => s + x[k], 0);
  const ht = som(ok, 'ht'), ded = som(ok, 'ded'), nonRec = som(ok, 'tva') - ded, av = n(['av', 'sc']), sc = n(['sc']), renv = n(['renv']), pc = A_.comptable;
  const tuile = (k, lab, v, s, cls = '') => `<div class="piliqi-charges__tuile" data-total="${k}"><dt>${lab}</dt><dd class="v${cls ? ' ' + cls : ''}">${v}</dd><dd class="s">${s}</dd></div>`;
  return `<dl class="piliqi-charges__tuiles pc-totaux" data-totaux-de-l-annee="${an}">`
    + tuile('validees', 'Charges validées en ' + an, enEuros(ht), 'Hors taxes · ' + plur(ok.length, 'charge validée', 'charges validées'))
    + tuile('tva', 'TVA récupérée', enEuros(ded), nonRec > 0 ? enEuros(nonRec) + ' non récupérables (règles appliquées)' : 'Sur les charges validées')
    + tuile('a_valider', pc ? 'À valider' : 'À valider par le cabinet', String(av), sc ? 'dont ' + plur(sc, 'pièce sans chiffres', 'pièces sans chiffres') : av ? (pc ? 'Déposées, à vous de valider' : 'Déposées par la société') : 'Aucune', av ? 'pc-wa' : '')
    + tuile('renvoyees', pc ? 'Renvoyées à la société' : 'Renvoyées par le cabinet', String(renv), renv ? 'En attente d’une correction' : 'Aucune', renv ? 'pc-da' : '')
    + '</dl>';
}

/* ------------------------------------------------------------------ TVA du mois (TvaDeLaPeriode) */
function tvaDuMoisCh(d, ym, rows) {
  /* le mois en cours n'a pas encore d'écritures dans la maquette : sa TVA s'estime sur les ventes et les achats de ses premiers jours */
  let c = ca3(d, ym);
  if (ym === TODAY.slice(0, 7) && !c.L16) { const v = caDuMois(d, ym); c = { L16: Math.round(v * 0.2), L19: 0, L20: Math.round(v * 0.2 * 0.58) }; }
  const ok = rows.filter(x => x.st === 'ok' && x.ym === ym), av = rows.filter(x => x.st === 'av' && x.ym === ym);
  const dedCh = ok.reduce((s, x) => s + x.ded, 0), dedAll = c.L19 + c.L20, dedAch = Math.max(0, dedAll - dedCh);
  const autoOk = ok.filter(x => x.hf).reduce((s, x) => s + x.tva, 0), avDed = av.reduce((s, x) => s + x.ded, 0), avAuto = av.filter(x => x.hf).reduce((s, x) => s + x.tva, 0);
  const coll = c.L16, ded = dedAch + dedCh;
  return { coll, dedAch, dedCh, ded, autoOk, avDed, avAuto, reelle: coll - ded, estimee: coll + avAuto - ded - avDed };
}
const franchiseCh = d => /franchise en base/i.test((DOS[d] || {}).regime || '');
/* sans TVA à déclarer : la franchise en base, ou une activité exonérée (soins médicaux) : ni TVA affichée, ni crédit de TVA */
const sansTvaCh = d => franchiseCh(d) || /TVA : exonération/i.test((DOS[d] || {}).regime || '');
const cadenceT = d => (DOS[d] || {}).tvaPer === 'T';
const nomPeriode = d => cadenceT(d) ? 'trimestre' : 'mois';
function periodeDuMois(d, ym) { return cadenceT(d) ? ym.slice(0, 4) + '-T' + Math.ceil(+ym.slice(5, 7) / 3) : ym; }
function libPeriode(d, p) { return /-T\d$/.test(p) ? perLab(p) : nomDuMois(p); }
function deLaPeriode(d, p) { return /-T\d$/.test(p) ? 'du ' + perLab(p) : apresDe(nomDuMois(p)); }
function arriveeCh(d) { return ({ '0633': '2027-01-08', '0641': '2027-01-05', '0655': '2027-02-01', '0702': '2027-01-04' })[d] || (S.L[d] && S.L[d].since) || '2027-01-01'; }
function periodesCh(d, jusquA) {
  const out = [], p0 = periodeDuMois(d, arriveeCh(d).slice(0, 7)), fin = periodeDuMois(d, jusquA);
  if (cadenceT(d)) { let y = +p0.slice(0, 4), q = +p0.slice(-1); for (;;) { const p = y + '-T' + q; out.push(p); if (p >= fin || out.length > 40) break; q++; if (q > 4) { q = 1; y++; } } }
  else { let y = +p0.slice(0, 4), m = +p0.slice(5, 7); for (;;) { const p = y + '-' + String(m).padStart(2, '0'); out.push(p); if (p >= fin || out.length > 120) break; m++; if (m > 12) { m = 1; y++; } } }
  return out;
}
const periodeFinie = p => perEnd(p) < TODAY;
/* les déclarations du crédit de TVA (CreditsDeTva) */
function creditsCh(d) {
  S.credD = S.credD || {};
  if (!S.credD[d]) {
    S.credD[d] = d === '0655' ? [{ id: 'cr1', per: '2027-T3', solde: -60000, by: 'J. Masson', comme: 'prop', at: '2027-10-04', v: 0, ref: -61389 }]
      : d === '0702' ? [{ id: 'cr2', per: '2027-01', solde: -125000, by: 'C. Ferrand', comme: 'prop', at: '2027-02-20', v: 1, vby: 'Paul R.', vat: '2027-02-24' }]
      : d === '0641' ? [{ id: 'cr3', per: '2027-09', solde: 0, by: 'Paul R.', comme: 'cab', at: '2027-10-21', v: 1, vby: 'Paul R.', vat: '2027-10-21' }] : [];
  }
  return S.credD[d];
}
const deLaCadence = (d, c) => /-T\d$/.test(c.per) === cadenceT(d);
const creditEnCours = d => creditsCh(d).some(c => deLaCadence(d, c));
function ancreCh(d) { return creditsCh(d).filter(c => deLaCadence(d, c)).sort((a, b) => b.per.localeCompare(a.per))[0] || null; }
function etatCredit(d, c) { return c.v ? 'verifie' : aUnComptable(d) ? 'a_verifier' : 'non_verifie'; }
const ETAT_CREDIT = { verifie: ['Vérifié par le comptable', 'success'], a_verifier: ['À vérifier par votre comptable', 'info'], non_verifie: ['Non vérifié par un comptable', 'warning'] };
const soldeDeclare = (d, c) => (c.solde === 0 ? 'aucun crédit' : enEuros(c.solde)) + ' (déclaration ' + deLaPeriode(d, c.per) + ')';
/* le report du crédit : chaque période depuis l'arrivée, réelle et estimation */
function reportCh(d, rows) {
  const anc = ancreCh(d), out = {}; let cr = 0, ce = 0;
  for (const p of periodesCh(d, TODAY.slice(0, 7))) {
    const m = perMonths(p).filter(ym => ym <= TODAY.slice(0, 7)).map(ym => tvaDuMoisCh(d, ym, rows));
    const s = k => m.reduce((t, x) => t + x[k], 0);
    const mt = { coll: s('coll'), ded: s('ded'), avDed: s('avDed'), avAuto: s('avAuto'), reelle: s('reelle'), estimee: s('estimee') };
    if (anc && p === anc.per) { const cred = -anc.solde; out[p] = { p, st: 'declaree', mt, r: { tva: mt.reelle, cr: 0, aPayer: null, credit: cred }, e: null }; cr = ce = cred; continue; }
    const st = !anc || p < anc.per ? 'sans' : 'calculee';
    const nr = mt.reelle - cr, ne = mt.estimee - ce;
    const r = { tva: mt.reelle, cr, aPayer: Math.max(0, nr), credit: Math.max(0, -nr) }, e = { tva: mt.estimee, cr: ce, aPayer: Math.max(0, ne), credit: Math.max(0, -ne) };
    out[p] = { p, st, mt, r, e: (e.aPayer !== r.aPayer || e.credit !== r.credit) ? e : null };
    cr = r.credit; ce = e.credit;
  }
  return out;
}
function calculDuReport(d, P) {
  const r = P.r;
  if (P.st === 'declaree') return 'Déclaration ' + deLaPeriode(d, P.p) + ' : ' + (r.credit > 0 ? enEuros(r.credit) + ' de crédit à reporter déclaré.' : 'aucun crédit à reporter déclaré.');
  const calc = 'TVA du ' + nomPeriode(d) + ' ' + enEuros(r.tva) + ' − crédit reporté ' + enEuros(r.cr);
  if (P.st === 'sans' && r.cr === 0) return calc + ' (non déclaré)' + (r.credit > 0 ? ' = ' + enEuros(r.credit) + ' de crédit à reporter' : '') + '.';
  return calc + ' = ' + (r.credit > 0 ? enEuros(r.credit) + ' de crédit à reporter' : enEuros(r.aPayer || 0) + ' à payer') + '.';
}
/* le message de la TVA (MessagesDuCreditDeTva) */
function messageTva(d, pourLeComptable, geste) {
  const anc = ancreCh(d), nom = nomPeriode(d), prem = periodesCh(d, TODAY.slice(0, 7))[0], bouton = l => geste ? l : null;
  if (!anc) {
    const decl = deLaPeriode(d, prem), arrivee = (cadenceT(d) ? 'du trimestre d’arrivée (' : 'du mois d’arrivée (') + libPeriode(d, prem) + ') ou d’un ' + nom + ' suivant';
    if (!periodesCh(d, TODAY.slice(0, 7)).some(periodeFinie)) return { etat: 'attente', c: 'warning', titre: pourLeComptable ? 'En attente de la déclaration du crédit de TVA de la société' : 'En attente de la déclaration de votre crédit de TVA',
      texte: (pourLeComptable ? 'PILIQI calcule déjà sa TVA depuis son arrivée, le ' : 'PILIQI calcule déjà votre TVA depuis le ') + fd(arriveeCh(d)) + '. Pour qu’elle soit exacte, ' + (pourLeComptable ? 'il lui faut le crédit de TVA de l’une de ses déclarations, ' : 'indiquez le crédit de TVA de l’une de vos déclarations, ') + arrivee + '.', bouton: bouton(pourLeComptable ? 'Indiquer le crédit de TVA' : 'Indiquer mon crédit de TVA'), dis: true };
    return { etat: 'a_saisir', c: 'warning', titre: pourLeComptable ? 'Crédit de TVA de la déclaration ' + decl + ', ou d’une plus récente, à indiquer' : 'Indiquez le crédit de TVA de votre déclaration ' + decl + ', ou d’une plus récente',
      texte: pourLeComptable ? 'Tant qu’il manque, le montant à payer de la société est une estimation sans crédit : il peut changer. Il se déclare pour n’importe quel ' + nom + ' depuis son arrivée (' + libPeriode(d, prem) + ').' : 'Tant qu’il manque, le montant à payer est une estimation sans crédit : il peut changer. Vous pouvez le déclarer pour n’importe quel ' + nom + ' depuis votre arrivée.',
      bouton: bouton(pourLeComptable ? 'Indiquer le crédit de TVA' : 'Indiquer mon crédit de TVA') };
  }
  const st = etatCredit(d, anc), solde = soldeDeclare(d, anc), saisi = 'Saisi par ' + anc.by + ' le ' + fd(anc.at) + '. Il compte déjà dans la TVA' + (geste ? ' : confirmez-le, ou corrigez-le avec un motif.' : '.');
  if (st === 'verifie') return { etat: 'verifie', c: 'success', titre: (pourLeComptable ? 'Crédit de TVA vérifié le ' : 'Crédit de TVA vérifié par votre comptable le ') + fd(anc.vat || anc.at),
    texte: anc.solde === 0 ? 'Aucun crédit à reporter de la déclaration ' + deLaPeriode(d, anc.per) + '.' : 'Crédit reporté de la déclaration ' + deLaPeriode(d, anc.per) + ' : ' + enEuros(-anc.solde) + '.', bouton: bouton(pourLeComptable ? 'Voir' : 'Modifier') };
  if (st === 'a_verifier') return { etat: 'a_verifier', c: 'info', titre: pourLeComptable ? 'Crédit de TVA de départ à vérifier : ' + solde : 'Crédit de TVA saisi : ' + solde + ', à vérifier par votre comptable',
    texte: pourLeComptable ? saisi : 'Il compte déjà dans votre TVA. Votre comptable le confirme ou le corrige.', bouton: bouton(pourLeComptable ? 'Vérifier' : 'Modifier') };
  return { etat: 'non_verifie', c: 'warning', titre: 'Crédit de TVA saisi : ' + solde + ', non vérifié par un comptable', texte: pourLeComptable ? saisi : TX_CR.CONSEIL, bouton: bouton(pourLeComptable ? 'Vérifier' : 'Modifier') };
}
function messageTvaHtml(m) {
  return `<div class="piliqi-credit__message piliqi-credit__message--${m.c}" role="status" data-message-de-la-tva="${m.etat}"><p class="piliqi-credit__titre">${esc(m.titre)}</p><p>${esc(m.texte)}</p>${m.bouton ? `<div class="piliqi-credit__actions">${m.dis ? fiBtn(esc(m.bouton), '', {}, { sz: 'sm', c: 'gray', dis: 1 }) : fiBtn(esc(m.bouton), 'chcredgo', {}, { sz: 'sm' })}</div>` : ''}</div>`;
}

/* ------------------------------------------------------------------ la page */
function pgCharges(d, r, mode0) {
  const mode = mode0 || '', A_ = accesCh(d, mode0), f = filtresCh(d);
  if (f.mg && !etablissementsDuFiltre(d, A_).some(o => o[0] === f.mg)) f.mg = '';
  const tous = chargesVues(d, A_, f, true), ms = moisDeLaPeriode(f.per);
  const etabOpts = etablissementsDuFiltre(d, A_);
  /* les totaux de l'année, en haut ; puis les filtres et le téléchargement */
  let h = totauxDeLAnneeCh(d, A_, f) + `<div class="pc-filt">
    ${fx.sel('per', 'Période', [['a2027', 'Année 2027'], ['a2026', 'Année 2026']], { val: f.per, c: 'chfper' }).replace('<select', `<select data-d="${d}"`)}
    ${fx.sel('vue', 'Vue', Object.entries(VUES_CH), { val: f.vue, c: 'chfvue' }).replace('<select', `<select data-d="${d}"`)}
    ${etabOpts.length > 1 ? fx.sel('mg', 'Établissement', etabOpts, { val: f.mg, c: 'chfmg' }).replace('<select', `<select data-d="${d}"`) : ''}
    <div class="pc-dl">${fiBtn('Télécharger', 'chetat', { d, m: mode }, { c: 'gray', icon: 'download' })}</div></div>`;
  /* les gestes de la page, juste sous les filtres */
  h += actionsCh(d, A_, mode);
  /* côté société : des pièces d'exemple, pour essayer sans fichier (elles entrent comme toute charge déposée) */
  /* tableau « type de charge × mois » : une ligne par type coché dans « Types de charge » */
  const tys = typesDuTableau(d, tous);
  const grid = tys.length ? tys.map(ty => `<tr data-type-de-charge="${esc(ty)}"><td class="tl">${esc(typeChLab(ty))}</td>${ms.map(ym => {
      const L = tous.filter(x => x.ty === ty && x.ym === ym);
      if (!L.length) return A_.ajoute
        ? `<td><button type="button" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="${d}" data-m="${mode}" data-ty="${esc(ty)}" data-ym="${ym}" title="${esc('Rien de saisi : ajouter une charge ' + typeChLab(ty).toLowerCase() + ', ' + nomDuMois(ym))}" aria-label="${esc(typeChLab(ty) + ', ' + nomDuMois(ym) + ' : rien de saisi, ajouter une charge')}">·</button></td>`
        : `<td><span class="piliqi-charges__rien" title="Rien de saisi" aria-hidden="true">·</span></td>`;
      const e = L.map(etatCh).sort((a, b) => a.rg - b.rg)[0], n = L.length, lab = e.l + (n > 1 ? ' (' + n + ' charges)' : '');
      return `<td><button type="button" class="piliqi-charges__case piliqi-charges__case--${e.v}" data-a="chcase" data-d="${d}" data-m="${mode}" data-ty="${esc(ty)}" data-ym="${ym}" title="${esc(lab)}" aria-label="${esc(typeChLab(ty) + ', ' + nomDuMois(ym) + ' : ' + lab)}" data-case="${e.v}">${e.s}${n > 1 ? `<span>${n}</span>` : ''}</button></td>`;
    }).join('')}</tr>`).join('') : `<tr><td colspan="13" class="pc-vide">${A_.types && A_.act ? 'Aucun type de charge coché : choisissez vos lignes dans « Types de charge ».' : 'Aucune charge sur cette période.'}</td></tr>`;
  const leg = `<div class="piliqi-charges__legende">${['sc', 'av', 'ok', 'renv'].map(k => `<span><span class="piliqi-charges__case piliqi-charges__case--${ETAT_CH[k].v}" aria-hidden="true">${ETAT_CH[k].s}</span>${ETAT_CH[k].l}</span>`).join('')}<span><span class="piliqi-charges__rien" aria-hidden="true">·</span>Rien de saisi</span></div>`;
  h += fiSec('Ce qui est déjà saisi', `<div class="pc-grid"><table data-tableau-des-mois><thead><tr><th class="tl">Type</th>${ms.map(ym => `<th>${ABR[+ym.slice(5, 7) - 1]}</th>`).join('')}</tr></thead><tbody>${grid}</tbody></table></div>${leg}`,
    { d: 'Une case par charge du mois : verte quand elle est validée, orange quand elle attend sa validation, grise quand la pièce est déposée sans ses chiffres, rouge quand elle est renvoyée au client. Cliquez sur une case pour ouvrir ses charges' + (A_.ajoute ? ', sur un point pour en ajouter une à ce mois.' : '.') });
  /* la liste des charges d'un mois, mois par mois */
  h += listeDuMoisCh(d, A_, f, tous, ms, tys, mode);
  /* la TVA du mois (le crédit de TVA, lui, est sur la page TVA) */
  h += sectionTvaCh(d, A_, f, ms);
  if (A_.ecran === 'soc') return fiPage('Charges', h);
  if (A_.ecran === 'etab') return fiPage('Charges de l’établissement', h);
  return `<div class="fi-stack">${h}</div>`;
}
/* la liste du mois : toutes ses charges, type par type, avec leurs gestes ; le mois se choisit par ses boutons, ou par une case du tableau */
function moisDeLaListe(f, tous, ms) {
  if (f.lm && ms.includes(f.lm)) return f.lm;
  const passes = ms.filter(ym => ym <= TODAY.slice(0, 7)), avec = passes.filter(ym => tous.some(x => x.ym === ym));
  return avec.length ? avec[avec.length - 1] : passes.length ? passes[passes.length - 1] : ms[0];
}
function listeDuMoisCh(d, A_, f, tous, ms, tys, mode) {
  const ym = moisDeLaListe(f, tous, ms), rang = ty => { const i = tys.indexOf(ty); return i < 0 ? tys.length : i; };
  const L = tous.filter(x => x.ym === ym).sort((a, b) => rang(a.ty) - rang(b.ty) || typeChLab(a.ty).localeCompare(typeChLab(b.ty)) || ETAT_CH[a.st].rg - ETAT_CH[b.st].rg || (a.mg || '').localeCompare(b.mg || '') || (a.four || '').localeCompare(b.four || ''));
  const mois = ms.map(m => { const vide = !tous.some(x => x.ym === m), lab = ucf(nomDuMois(m));
    return `<button type="button" class="pc-mois-b${m === ym ? ' on' : ''}${vide ? ' vide' : ''}" data-a="chlm" data-d="${d}" data-ym="${m}" aria-pressed="${m === ym}" aria-label="${esc(lab + (vide ? ', aucune charge' : ''))}" title="${esc(lab + (vide ? ' : aucune charge' : ''))}">${ABR[+m.slice(5, 7) - 1]}</button>`; }).join('');
  const corps = L.length ? `<div class="pcl">${tableauListeCh(d, A_, L, mode)}</div>`
    : `<p class="pc-liste-vide">Aucune charge en ${esc(nomDuMois(ym))}${f.vue !== 'toutes' ? ' dans la vue « ' + esc(VUES_CH[f.vue].toLowerCase()) + ' »' : ''}${f.mg ? ' pour ce filtre d’établissement' : ''}.</p>`;
  return fiSec(esc('Charges de ' + nomDuMois(ym)), `<div class="pc-mois" role="group" aria-label="Mois de la liste">${mois}</div>${corps}`,
    { cls: 'pc-liste', id: 'liste-des-charges', attr: `data-liste-du-mois="${ym}"`, d: 'Toutes les charges du mois, type par type, avec leurs gestes. Choisissez le mois ici ; un clic sur une case du tableau le choisit aussi.' });
}
A.chlm = affichage(ds => { filtresCh(ds.d).lm = ds.ym; render(); });
function ligneListeCh(d, A_, x, mode, avecEtab) {
  const e = etatCh(x), q = { d, id: x.id, k: x.k, m: mode }, sc = x.st === 'sc', ds = descEtat(x);
  const vide = t => `<span class="chx-ph">${t}</span>`, m = v => sc ? vide('—') : enEuros(v);
  const piece = x.fn || x.p ? `<button type="button" class="chx-ib" data-a="chview" ${dataAttrs(q)} aria-label="${esc('Voir la pièce' + (x.fn ? ' : ' + x.fn : ''))}" title="${esc('Voir la pièce' + (x.fn ? ' : ' + x.fn : ''))}">${hi('doc', 18)}</button>` : '';
  return `<tr class="chx-r" data-charge="${esc(x.id)}">
    <td class="chx-et"><span class="piliqi-charges__etat"><span class="piliqi-charges__case piliqi-charges__case--${e.v}" aria-hidden="true">${e.s}</span>${e.l}</span>${ds ? `<small${x.st === 'renv' ? ' class="chx-bad"' : ''}>${esc(ds)}</small>` : ''}${x.verif ? '<small class="chx-wa">TVA à vérifier</small>' : ''}</td>
    <td class="chx-d pcl-ty" data-l="Type et date"><b>${esc(typeChLab(x.ty))}</b><small>${x.dt ? 'Pièce du ' + fd(x.dt) : 'Date de la pièce non renseignée'}</small></td>
    <td class="chx-four" data-l="Fournisseur et n°"><b>${x.four ? esc(x.four) : vide('Fournisseur non renseigné')}</b><small>${x.num ? 'N° ' + esc(x.num) : 'Sans n° de pièce'}${x.hf ? ' · établi hors de France' : ''}</small><small>${esc([ORIGINE_CH[x.or], x.by].filter((v, i, a) => v && a.indexOf(v) === i).join(' · '))}</small></td>
    ${avecEtab ? `<td class="chx-d" data-l="Établissement">${x.mg ? esc(etabLab(d, x.mg)) : 'Toute la société'}</td>` : ''}
    <td class="r chx-ttc" data-l="TTC"><b>${m(x.ttc)}</b></td>
    <td class="r chx-d" data-l="TVA déductible">${m(x.ded)}${!sc && x.tva > x.ded ? `<small>sur ${enEuros(x.tva)}</small>` : ''}</td>
    <td class="chx-a"><span>${piece}${gestesLigneCh(d, A_, x, mode)}</span></td>
  </tr>`;
}
function tableauListeCh(d, A_, L, mode) {
  const avecEtab = A_.ecran !== 'etab' && L.some(x => x.mg), chiffrees = L.filter(x => x.st !== 'sc'), som = k => chiffrees.reduce((s, x) => s + x[k], 0);
  const head = ['État', 'Type et date', 'Fournisseur et n°', avecEtab ? 'Établissement' : null, 'TTC|r', 'TVA déductible|r', '<span class="sr">Gestes</span>|chx-a'].filter(Boolean);
  const avant = head.indexOf('TTC|r');
  const tot = L.length > 1 ? `<tfoot><tr><td class="chx-tl" colspan="${avant}">Total du mois${chiffrees.length < L.length ? ` <small>${plur(chiffrees.length, 'charge chiffrée', 'charges chiffrées')} sur ${L.length}</small>` : ''}</td><td class="r" data-l="TTC">${enEuros(som('ttc'))}</td><td class="r" data-l="TVA déductible">${enEuros(som('ded'))}</td><td class="chx-a"></td></tr></tfoot>` : '';
  return `<div class="chx-tw"><table class="chx-t pcl-t"><thead><tr>${head.map(h => { const [l, c] = h.split('|'); return `<th${c ? ` class="${c}"` : ''}>${l}</th>`; }).join('')}</tr></thead><tbody>${L.map(x => ligneListeCh(d, A_, x, mode, avecEtab)).join('')}</tbody>${tot}</table></div>`;
}
function sectionTvaCh(d, A_, f, ms) {
  if (sansTvaCh(d)) return '';
  const all = chargesCh(d).filter(x => voitLaCharge(A_, x)), ym = ms.includes(f.tvm) ? f.tvm : ms[ms.length - 1], m = tvaDuMoisCh(d, ym, all);
  const sel = `<div class="pc-tvm">${fx.sel('tvm', 'Mois', ms.map(x => [x, ucf(nomDuMois(x))]), { val: ym, c: 'chftvm' }).replace('<select', `<select data-d="${d}"`)}</div>`;
  if (!A_.complete) {
    return fiSec('La TVA du mois', sel + `<dl class="piliqi-charges__tuiles">
      <div class="piliqi-charges__tuile"><dt>TVA déductible</dt><dd class="v">${enEuros(m.dedCh)}</dd><dd class="s">charges validées ${enEuros(m.dedCh)}</dd></div>
      <div class="piliqi-charges__tuile"><dt>TVA déductible des charges à valider</dt><dd class="v">${enEuros(m.avDed)}</dd><dd class="s">elle ne compte qu’en estimation tant qu’elles ne sont pas validées</dd></div></dl>`,
      { d: 'Les seules charges que vous voyez, sans les ventes ni les achats, que vous ne voyez pas.' });
  }
  let b = sel + `<dl class="piliqi-charges__tuiles">
    <div class="piliqi-charges__tuile"><dt>TVA collectée</dt><dd class="v">${enEuros(m.coll)}</dd><dd class="s">ventes nettes des avoirs${m.autoOk > 0 ? ', dont ' + enEuros(m.autoOk) + ' autoliquidés' : ''}</dd></div>
    <div class="piliqi-charges__tuile"><dt>TVA déductible</dt><dd class="v">${enEuros(m.ded)}</dd><dd class="s">achats ${enEuros(m.dedAch)} + charges validées ${enEuros(m.dedCh)}</dd></div>
    <div class="piliqi-charges__tuile"><dt>TVA du mois (réelle)</dt><dd class="v">${enEuros(m.reelle)}</dd><dd class="s">avec les seules charges validées, avant le report du crédit</dd></div>
    <div class="piliqi-charges__tuile"><dt>TVA du mois (estimation)</dt><dd class="v">${enEuros(m.estimee)}</dd><dd class="s">avec ${enEuros(m.avDed)} de TVA de charges à valider</dd></div></dl>`;
  const touteLaSociete = !f.mg && !A_.etabs;
  if (touteLaSociete) {
    const R = reportCh(d, chargesCh(d)), P = R[periodeDuMois(d, ym)];
    if (P) {
      const dec = P.st === 'declaree', tp = cadenceT(d) ? 'du trimestre' : 'du mois';
      const ligne = (lab, s, coll, ded, k) => `<tr data-ligne-du-report="${k}"><th scope="row">${lab}</th><td class="piliqi-credit__montant" data-l="TVA collectée">${enEuros(coll)}</td><td class="piliqi-credit__montant" data-l="TVA déductible">${enEuros(ded)}</td><td class="piliqi-credit__montant" data-l="TVA ${tp}">${enEuros(s.tva)}</td><td class="piliqi-credit__montant" data-l="Crédit reporté de la période d’avant">${dec ? '—' : enEuros(s.cr)}</td><td class="piliqi-credit__montant" data-l="TVA à payer">${dec ? 'déclarée' : enEuros(s.aPayer || 0)}</td><td class="piliqi-credit__montant" data-l="Crédit de TVA à reporter">${enEuros(s.credit)}</td></tr>`;
      b += `<div class="pc-rep"><table><caption>TVA ${tp} après le report du crédit : ${esc(ucf(libPeriode(d, P.p)))}</caption><thead><tr><th></th><th>TVA collectée</th><th>TVA déductible</th><th>TVA ${tp}</th><th>Crédit reporté de la période d’avant</th><th>TVA à payer</th><th>Crédit de TVA à reporter</th></tr></thead><tbody>
        ${ligne('Réelle', P.r, P.mt.coll, P.mt.ded, 'reelle')}${P.e && !dec ? ligne('Estimation, avec les charges à valider', P.e, P.mt.coll + P.mt.avAuto, P.mt.ded + P.mt.avDed, 'estimee') : ''}</tbody></table></div>
        <p class="pc-calc">${esc(calculDuReport(d, P))}</p><p class="pc-note">${esc(TX_CR.SANS_LES_REMBOURSEMENTS)}</p>`;
    } else b += `<p class="pc-note">Ce mois vient avant l’arrivée de la société dans PILIQI, ou n’est pas encore commencé : il n’a pas de report du crédit de TVA.</p>`;
  } else b += `<p class="pc-note">${esc(TX_CR.SANS_LE_REPORT)}</p>`;
  return fiSec('La TVA du mois', b, { d: 'Telle que votre tableau de bord la compte : les ventes, les achats et les charges validées, puis l’estimation avec les charges à valider.' });
}
function blocCreditCh(d, A_) {
  const pc = A_.comptable, nom = nomPeriode(d), prem = periodesCh(d, TODAY.slice(0, 7))[0], anc = ancreCh(d);
  const intro = (pc ? 'Indiquez le crédit de TVA de l’une des déclarations déposées de la société, ' : 'Indiquez le crédit de TVA de l’une de vos déclarations déposées, ') + (cadenceT(d) ? 'du trimestre d’arrivée (' : 'du mois d’arrivée (') + libPeriode(d, prem) + ') ou d’un ' + nom + ' suivant. PILIQI calcule ' + (pc ? 'sa' : 'votre') + ' TVA à partir du ' + nom + ' qui suit celui de la déclaration.';
  const conseil = pc ? ['Vérifiez ce montant sur la déclaration de la société.', 'Il figure à la ligne « Crédit de TVA à reporter » de sa déclaration. Une erreur fausse toute la TVA à payer qui suit.'] : ['Faites vérifier ce montant par votre expert-comptable.', 'Il figure à la ligne « Crédit de TVA à reporter » de votre déclaration. Une erreur fausse toute la TVA à payer qui suit.'];
  const L = creditsCh(d).slice().sort((a, b) => b.per.localeCompare(a.per));
  let b = `<div class="piliqi-credit__message piliqi-credit__message--info"><p class="piliqi-credit__titre">${conseil[0]}</p><p>${conseil[1]}</p></div>`;
  if (!L.length) b += `<p class="pc-txt">Aucun crédit de TVA indiqué pour le moment : tant qu’il manque, la TVA à payer est une estimation sans crédit.</p>`;
  else b += `<div class="pc-rep"><table data-declarations-du-credit><thead><tr><th>Déclaration</th><th class="num">Solde</th><th>État</th><th>Gestes</th><th><span class="sr">Actions</span></th></tr></thead><tbody>${L.map(c => {
      const st = etatCredit(d, c), lab = st === 'a_verifier' && pc ? 'À vérifier' : ETAT_CREDIT[st][0], dc = deLaCadence(d, c);
      const gestes = ['Saisi par ' + c.by + (c.comme === 'prop' ? ' (propriétaire)' : '') + ' le ' + fd(c.at) + '.'];
      if (c.v && c.vat) gestes.push((c.motif ? 'Corrigé par ' : 'Vérifié par ') + c.vby + ' le ' + fd(c.vat) + (c.motif ? ', motif : ' + c.motif : '.'));
      const acts = dc ? [A_.credit === 'declare' ? fiBtn('Modifier', 'crmod', { d, id: c.id }, { sz: 'sm', c: 'gray', icon: 'pencil' }) : '', A_.credit === 'verifie' && !c.v ? fiBtn('Confirmer', 'credok', { d, id: c.id }, { sz: 'sm', c: 'success', icon: 'check' }) : '', A_.credit === 'verifie' ? fiBtn('Corriger', 'credfix', { d, id: c.id }, { sz: 'sm', c: 'gray', icon: 'wrench' }) : ''].join('') : '';
      return `<tr data-declaration="${c.id}"><td><b>${esc(ucf(libPeriode(d, c.per)))}</b>${anc && anc.id === c.id ? '<small class="blk">point de départ du report</small>' : !dc ? '<small class="blk">d’un autre rythme de déclaration, gardée en historique</small>' : ''}</td><td class="piliqi-credit__montant">${c.solde === 0 ? 'Aucun crédit (0,00 €)' : enEuros(c.solde)}</td><td>${fiBadge(lab, ETAT_CREDIT[st][1])}</td><td class="pc-gestes">${gestes.map(g => `<span>${esc(g)}</span>`).join('')}</td><td><div class="pc-acts">${acts}</div></td></tr>`;
    }).join('')}</tbody></table></div>`;
  b += `<p class="pc-note">Un montant positif est refusé : « ${esc(TX_CR.REFUS_POSITIF)} »${creditEnCours(d) ? (A_.credit === 'verifie' ? ' Pour changer de déclaration ou de montant, utilisez « Corriger ».' : A_.credit === 'declare' ? ' Pour changer de déclaration ou de montant, utilisez « Modifier ».' : '') : ''}</p>`;
  if (!creditEnCours(d) && (A_.credit === 'declare' || A_.credit === 'verifie')) b += `<div class="pc-acts" style="margin-top:12px">${fiBtn(pc ? 'Indiquer le crédit de TVA' : 'Indiquer mon crédit de TVA', 'crdecl', { d }, { icon: 'plus' })}</div>`;
  return `<div id="credit-de-tva">${fiSec(pc ? 'Le crédit de TVA de la société' : TX_CR.TITRE, b, { d: esc(intro) })}</div>`;
}
/* les lignes du tableau : les types habituels cochés, les types actifs de la société, et ceux qui ont encore une charge à traiter */
function typesDuTableau(d, tous) {
  /* comme ChargesDeLaSociete::tableauDesMois() : les types habituels, même sans charge, puis chaque type qui a une charge sur ces mois, quel que soit son état */
  const T = typesCh(d);
  return [...new Set([...T.hab.filter(k => TYPES_PILIQI.includes(k)), ...tous.map(x => x.ty)])]
    .sort((a, b) => { const ia = TYPES_PILIQI.indexOf(a), ib = TYPES_PILIQI.indexOf(b); return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || typeChLab(a).localeCompare(typeChLab(b)); });
}
/* les gestes de la page, sous les filtres : les mêmes pour la société et pour son cabinet */
function actionsCh(d, A_, mode) {
  const acts = [];
  if (A_.ajoute) acts.push(fiBtn('Ajouter une charge', 'chadd', { d, m: mode }, { icon: 'plus' }));
  if (A_.types && A_.act) {
    acts.push(fiBtn('Types de charge', 'chtypes', { d, m: mode }, { c: 'gray', icon: 'tag' }), fiBtn('Ajouter un type', 'chtyadd', { d, m: mode }, { c: 'gray', icon: 'plus' }));
    if (typesSupprimables(d).length) acts.push(fiBtn('Supprimer un type', 'chtydel', { d, m: mode }, { c: 'gray', icon: 'trash' }));
  }
  return acts.length ? `<div class="pc-actions" data-gestes-des-charges>${acts.join('')}</div>` : '';
}
/* les gestes d'une charge (ceux de l'ancienne liste) */
function gestesCh(d, A_, x, mode) {
  const o = [], q = { d, id: x.id, k: x.k, m: mode }, mien = x.by === PER[S.per].n;
  if (!A_.act) return x.fn || x.p ? fiBtn('Voir la pièce', 'chview', q, { sz: 'sm', c: 'gray', icon: 'eye' }) : '';
  if (x.st !== 'ok' && x.p && A_.saisit) o.push(fiBtn('Écrire les chiffres', 'chsc', q, { sz: 'sm', c: 'gray', icon: 'pencil' }));
  if (x.st === 'av' && A_.valide) o.push(fiBtn('Valider', 'chval', q, { sz: 'sm', c: 'success', icon: 'check' }));
  if (A_.renvoie && x.p && ['av', 'sc'].includes(x.st)) o.push(fiBtn('Renvoyer au client', 'chrenv', q, { sz: 'sm', c: 'danger', icon: 'uturn' }));
  if (x.st === 'ok' && A_.valide && x.e) o.push(fiBtn('Corriger', 'chcorr', q, { sz: 'sm', c: 'gray', icon: 'wrench' }));
  if (x.fn || x.p) o.push(fiBtn('Voir la pièce', 'chview', q, { sz: 'sm', c: 'gray', icon: 'eye' }));
  if (x.st !== 'ok' && x.p && (mien || A_.valide || A_.prop)) o.push(fiBtn('Supprimer', 'chdel', q, { sz: 'sm', c: 'danger', icon: 'trash' }));
  return o.join('');
}
/* la case cliquée, en tableau large : une charge par ligne, toutes ses données et ses gestes sur la ligne, le total en bas */
const tauxCh = x => x.L.length ? [...new Set(x.L.map(l => (l.r === 0 ? '0 %' : String(l.r).replace('.', ',') + ' %')))].join(', ') : '';
/* les gestes d'une charge sur sa ligne (mêmes règles que gestesCh) : en toutes lettres pour saisir, valider et corriger, en icône pour renvoyer et supprimer */
function gestesLigneCh(d, A_, x, mode) {
  if (!A_.act) return '';
  const o = [], q = { d, id: x.id, k: x.k, m: mode }, mien = x.by === PER[S.per].n;
  const ib = (a, icon, l) => `<button type="button" class="chx-ib danger" data-a="${a}" ${dataAttrs(q)} title="${l}" aria-label="${l}">${hi(icon, 18)}</button>`;
  const ibg = (a, icon, l) => `<button type="button" class="chx-ib" data-a="${a}" ${dataAttrs(q)} title="${l}" aria-label="${l}">${hi(icon, 18)}</button>`;
  /* « Écrire les chiffres » en toutes lettres quand c'est le geste attendu (pièce sans chiffres), en icône à côté de « Valider » */
  if (x.st !== 'ok' && x.p && A_.saisit) o.push(x.st === 'av' && A_.valide ? ibg('chsc', 'pencil', 'Écrire les chiffres') : fiBtn('Écrire les chiffres', 'chsc', q, { sz: 'sm', c: 'gray', icon: 'pencil' }));
  if (x.st === 'av' && A_.valide) o.unshift(fiBtn('Valider', 'chval', q, { sz: 'sm', c: 'success', icon: 'check' }));
  if (x.st === 'ok' && A_.valide && x.e) o.push(fiBtn('Corriger', 'chcorr', q, { sz: 'sm', c: 'gray', icon: 'wrench' }));
  if (A_.renvoie && x.p && ['av', 'sc'].includes(x.st)) o.push(ib('chrenv', 'uturn', 'Renvoyer au client'));
  if (x.st !== 'ok' && x.p && (mien || A_.valide || A_.prop)) o.push(ib('chdel', 'trash', 'Supprimer'));
  return o.join('');
}
function ligneCaseCh(d, A_, x, mode) {
  const e = etatCh(x), q = { d, id: x.id, k: x.k, m: mode }, sc = x.st === 'sc', ds = descEtat(x), mg = A_.ecran !== 'etab';
  const vide = t => `<span class="chx-ph">${t}</span>`, m = v => sc ? vide('—') : enEuros(v);
  const piece = x.fn || x.p ? `<button type="button" class="chx-pc" data-a="chview" ${dataAttrs(q)} title="Voir la pièce${x.fn ? ' : ' + esc(x.fn) : ''}">${hi('doc', 16)}<span>${x.fn ? esc(x.fn) : 'Voir la pièce'}</span></button>` : vide('Aucune');
  return `<tr class="chx-r" data-charge="${esc(x.id)}">
    <td class="chx-et"><span class="piliqi-charges__etat"><span class="piliqi-charges__case piliqi-charges__case--${e.v}" aria-hidden="true">${e.s}</span>${e.l}</span>${ds ? `<small${x.st === 'renv' ? ' class="chx-bad"' : ''}>${esc(ds)}</small>` : ''}${x.verif ? '<small class="chx-wa">TVA à vérifier</small>' : ''}</td>
    ${mg ? `<td class="chx-d" data-l="Établissement">${x.mg ? esc(etabLab(d, x.mg)) : 'Toute la société'}</td>` : ''}
    <td class="chx-four"><b>${x.four ? esc(x.four) : vide('Fournisseur non renseigné')}</b><small>${x.num ? 'N° ' + esc(x.num) : 'Sans n° de pièce'}${x.hf ? ' · établi hors de France' : ''}</small>${x.note ? `<small class="chx-note" title="${esc(x.note)}">${esc(x.note)}</small>` : ''}</td>
    <td class="chx-nw chx-d" data-l="Date de la pièce">${x.dt ? fd(x.dt) : vide('—')}<small>${x.dp ? 'Payée le ' + fd(x.dp) : 'Paiement non renseigné'}</small></td>
    <td class="chx-d" data-l="Origine">${esc(ORIGINE_CH[x.or])}${x.by ? `<small>${esc(x.by)}</small>` : ''}</td>
    <td class="chx-pcc chx-d" data-l="Pièce">${piece}</td>
    <td class="r chx-d" data-l="HT">${sc ? vide('Sans chiffres') : enEuros(x.ht)}</td>
    <td class="r chx-d" data-l="TVA">${m(x.tva)}${!sc && tauxCh(x) ? `<small>${esc(tauxCh(x))}</small>` : ''}</td>
    <td class="r chx-ttc" data-l="TTC"><b>${m(x.ttc)}</b></td>
    <td class="r chx-d" data-l="TVA déductible">${m(x.ded)}</td>
    <td class="chx-a"><span>${gestesLigneCh(d, A_, x, mode)}</span></td>
  </tr>`;
}
function tableauCaseCh(d, A_, L, mode) {
  const chiffrees = L.filter(x => x.st !== 'sc'), som = k => chiffrees.reduce((s, x) => s + x[k], 0), mg = A_.ecran !== 'etab';
  const nomEtat = { sc: ['pièce sans chiffres', 'pièces sans chiffres'], av: ['à valider', 'à valider'], ok: ['validée', 'validées'], renv: ['renvoyée au client', 'renvoyées au client'] };
  const puces = ['renv', 'sc', 'av', 'ok'].map(k => [k, L.filter(x => x.st === k).length]).filter(([, n]) => n).map(([k, n]) => `<span class="chx-pu"><span class="piliqi-charges__case piliqi-charges__case--${ETAT_CH[k].v}" aria-hidden="true">${ETAT_CH[k].s}</span>${n} ${nomEtat[k][n > 1 ? 1 : 0]}</span>`).join('');
  const head = ['État', mg ? 'Établissement' : null, 'Fournisseur et n°', 'Date de la pièce', 'Origine', 'Pièce', 'HT|r', 'TVA|r', 'TTC|r', 'TVA déductible|r', '<span class="sr">Gestes</span>|chx-a'].filter(Boolean);
  const avant = head.indexOf('HT|r');
  const tot = L.length > 1 ? `<tfoot><tr><td class="chx-tl" colspan="${avant}">Total${chiffrees.length < L.length ? ` <small>${plur(chiffrees.length, 'charge chiffrée', 'charges chiffrées')} sur ${L.length}</small>` : ''}</td><td class="r" data-l="HT">${enEuros(som('ht'))}</td><td class="r" data-l="TVA">${enEuros(som('tva'))}</td><td class="r" data-l="TTC"><b>${enEuros(som('ttc'))}</b></td><td class="r" data-l="TVA déductible">${enEuros(som('ded'))}</td><td class="chx-a"></td></tr></tfoot>` : '';
  return `<div class="chx-pus">${puces}</div><div class="chx-tw"><table class="chx-t"><thead><tr>${head.map(h => { const [l, c] = h.split('|'); return `<th${c ? ` class="${c}"` : ''}>${l}</th>`; }).join('')}</tr></thead><tbody>${L.map(x => ligneCaseCh(d, A_, x, mode)).join('')}</tbody>${tot}</table></div>`;
}
/* la case cliquée : ses charges en fenêtre ; après un geste, la fenêtre revient */
let caseOuverte = null;
function ouvrirLaCase(d, ty, ym, mode) {
  const m = mode || (isSoc() ? 'soc' : 'cab'), A_ = accesCh(d, m), f = filtresCh(d);
  const L = chargesVues(d, A_, f, true).filter(x => x.ty === ty && x.ym === ym).sort((a, b) => ETAT_CH[a.st].rg - ETAT_CH[b.st].rg || (a.mg || '').localeCompare(b.mg || '') || (a.four || '').localeCompare(b.four || ''));
  if (!L.length) { caseOuverte = null; return false; }
  caseOuverte = { d, ty, ym, m };
  const foot = (A_.ajoute ? `<button type="button" class="fi-btn" data-a="chadd" data-d="${d}" data-m="${m}" data-ty="${esc(ty)}" data-ym="${ym}">${hi('plus', 20)}Ajouter une charge</button>` : '') + `<button type="button" class="fi-btn gray" data-a="chcasefin">Fermer</button>`;
  fiModal({ h: esc(typeChLab(ty) + ' · ' + nomDuMois(ym)), w: 'wx', d: esc(plur(L.length, 'charge', 'charges') + (f.vue !== 'toutes' ? ' (vue « ' + VUES_CH[f.vue].toLowerCase() + ' »)' : '') + (f.mg ? ', filtre d’établissement de la page' : '') + '.'), body: `<div class="chx" data-case-ouverte="${esc(ty + '|' + ym)}">${tableauCaseCh(d, A_, L, m)}</div>`, foot });
  return true;
}
A.chcase = affichage(ds => { const f = filtresCh(ds.d); if (f.lm !== ds.ym) { f.lm = ds.ym; render(); } ouvrirLaCase(ds.d, ds.ty, ds.ym, ds.m); });
A.chcasefin = affichage(() => { caseOuverte = null; closeModal(); });
/* ------------------------------------------------------------------ télécharger l'état des charges */
A.chetat = affichage((ds, el) => openPop(`<div class="fi-ddl"><button data-a="chetatf" data-d="${ds.d}" data-f="pdf">${hi('doc', 20)}PDF : état des charges</button><button data-a="chetatf" data-d="${ds.d}" data-f="xlsx">${hi('doc-text', 20)}Excel : état des charges</button></div>`, el));
A.chetatf = ecrit('transition.log', ds => {
  closePop(); const f = filtresCh(ds.d);
  logA(ds.d, 'a téléchargé l’état des charges (' + (f.per === 'a2027' ? 'année 2027' : 'année 2026') + ', vue « ' + VUES_CH[f.vue].toLowerCase() + ' », ' + (ds.f === 'pdf' ? 'PDF' : 'Excel') + ')');
  fiNotify('État des charges ' + (ds.f === 'pdf' ? 'en PDF' : 'en Excel') + ' téléchargé', 'success', 'Avec les filtres de la page. Dans la maquette, aucun fichier n’est produit.');
});

/* ------------------------------------------------------------------ la fenêtre d'une charge (champs de la charge) */
function fournisseursProposes(d) { return [...new Set([...Object.values(S.ti[d] || {}), ...Object.values((typeof TI !== 'undefined' && TI[d]) || {}), ...chargesCh(d).map(x => x.four)].filter(v => v && v.length < 60))].sort(); }
function ligneChHtml(d, l, i, A_, ty, util) {
  const ded = l.ded != null ? l.ded : rnd((l.tva || 0) * partDeduite(ty, util)), why = raisonDeduction(ty, util);
  return `<div class="fi-rep-i" data-ligne="${i}">
    ${fx.sel('r' + i, 'Taux', TAUX_CH.map(([v, t]) => [String(v), t]), { val: String(l.r), req: 1, i: 'chgl' })}
    ${fx.text('ht' + i, 'HT', { val: l.ht != null ? saisieEuros(l.ht) : '', mode: 'decimal', i: 'chgl' })}
    ${fx.text('tva' + i, 'TVA', { val: l.tva != null ? saisieEuros(l.tva) : '', mode: 'decimal', i: 'chgl' })}
    ${fx.text('ttc' + i, 'TTC', { val: l.ttc != null ? saisieEuros(l.ttc) : l.ht != null ? saisieEuros(l.ht + (l.tva || 0)) : '', mode: 'decimal', i: 'chgl' })}
    ${fx.text('ded' + i, A_.valide ? 'TVA déductible' : 'TVA déductible proposée', { val: l.ht != null ? saisieEuros(ded) : '', mode: 'decimal', dis: !A_.valide, help: why ? `<span class="why">${esc(why)}</span>` : '<span class="why"></span>', i: 'chgl' })}
    <button type="button" class="ib rm" data-a="chgldel" aria-label="Retirer cette ligne" title="Retirer cette ligne">${hi('trash', 18)}</button></div>`;
}
function formCh(d, A_, x, o = {}) {
  const p = x && x.p, ty = (x && x.ty) || o.ty || 'fournitures', dt = (x && x.dt) || o.dt || TODAY, dp = (x && x.dp) || '', util = !!(x && x.util), hf = !!(x && x.hf);
  const mtvaP = moisPropose(d, ty, dt, dp), mtva = (p && p.mtva) || (x && x.st === 'ok' ? x.ym : '') || mtvaP;
  const etabs = (ETABS[d] || []).filter(m => !A_.etabs || A_.etabs.includes(m[0])), mgOpts = (A_.soc ? [['', 'Toute la société']] : []).concat(etabs.map(m => [m[0], m[1]]));
  const lines = o.lines || (x && x.L && x.L.length ? x.L : [{ r: 20 }]);
  const ded = A_.valide ? '' : 'dis';
  const why = natureCh(d, ty) === 'services' && !dp ? ' ' + TX_CH.A_CONFIRMER : '';
  let b = '';
  if (o.piece !== false) b += fx.file('piece', 'La pièce (PDF, JPEG ou PNG)', { help: TX_CH.PIECE, cur: o.fn || (x && x.fn) || '' });
  b += fx.grid(3,
    fx.sel('ty', 'Type de charge', typeOptionsCh(d, ty), { val: ty, req: 1, c: 'chgty' }),
    fx.text('four', 'Fournisseur', { val: (x && x.four) || o.four || '', list: 'dl-four', max: 120, help: TX_CH.FOUR, after: `<datalist id="dl-four">${fournisseursProposes(d).map(v => `<option value="${esc(v)}">`).join('')}</datalist>` }),
    fx.text('num', 'N° de la pièce', { val: (x && x.num) || '', max: 60, help: TX_CH.NUM }),
    fx.text('dt', 'Date de la pièce', { type: 'date', val: dt, req: 1, c: 'chgty' }),
    fx.text('dp', 'Date de paiement', { type: 'date', val: dp, c: 'chgty' }),
    fx.text('mtva', A_.valide ? 'Mois de TVA' : 'Mois de TVA proposé', { type: 'month', val: mtva, dis: !A_.valide, i: 'chgmtva', help: `<span class="mtva-h">${A_.valide ? 'Proposé : ' + nomDuMois(mtvaP) + '.' : TX_CH.MOIS}${esc(why)}</span>` }),
    mgOpts.length > 1 || (mgOpts.length === 1 && mgOpts[0][0]) ? fx.sel('mg', 'Établissement concerné', mgOpts, { val: (x && x.mg) || (A_.soc ? '' : mgOpts[0][0]) }) : fx.hid('mg', (x && x.mg) || ''),
    fx.chk('hf', 'Fournisseur établi hors de France', { on: hf, help: TX_CH.HF, c: 'chgty', full: false }),
    `<div class="chg-util" ${ty === 'carburant' ? '' : 'hidden'}>${fx.chk('util', 'Véhicule utilitaire (100 %)', { on: util, help: TX_CH.UTIL, c: 'chgty', full: false })}</div>`);
  b += `<div class="chg-doublons full">${doublonsHtml(d, ty, mtva, x)}</div>`;
  b += `<div class="fi-fld full"><span class="lb">Une ligne par taux</span><div class="fi-rep" data-n="${lines.length}">${lines.map((l, i) => ligneChHtml(d, l, i, A_, ty, util)).join('')}</div><button type="button" class="fi-lk" data-a="chgladd">${hi('plus', 16)}Ajouter un autre taux</button></div>`;
  b += fx.hid('n', lines.length) + fx.hid('val', A_.valide ? 1 : 0) + fx.hid('d', d) + `<input type="hidden" name="mtva_touche" value="${p && p.mtva ? 1 : 0}">`;
  b += fx.ta('note', 'Note', { val: (x && x.note) || '', max: 1000, rows: 2 });
  if (o.motif) b += fx.ta('motif', 'Motif de la correction', { req: 1, max: 500, val: o.motifVal || '' });
  b += `<div class="chg-conf full" hidden></div>`;
  return b;
}
function doublonsHtml(d, ty, ym, x) {
  if (!ty || !ym) return '';
  const L = chargesCh(d).filter(y => y.ty === ty && y.ym === ym && (!x || y.k !== x.k));
  if (!L.length) return '';
  return `<div class="piliqi-charges__avertissement" data-doublon-de-charge><p><b>${L.length > 1 ? L.length + ' charges de ce type sont déjà saisies pour ' + esc(nomDuMois(ym)) + ' :' : 'Une charge de ce type est déjà saisie pour ' + esc(nomDuMois(ym)) + ' :'}</b></p><ul>${L.map(y => `<li>${esc(etatCh(y).s + ' ' + etatCh(y).l)}${y.four ? ' — ' + esc(y.four) : ''}${y.num ? ', pièce n° ' + esc(y.num) : ''}</li>`).join('')}</ul></div>`;
}
/* calculs en direct de la fenêtre (calculerDepuisLeHt, suivreLaDeductible) */
function formState(form) { const g = n => (form.querySelector(`[name="${n}"]`) || {}); return { d: g('d').value, ty: g('ty').value, hf: !!g('hf').checked, util: !!g('util').checked, dt: g('dt').value, dp: g('dp').value }; }
I.chgl = affichage(el => {
  const form = el.closest('form'), row = el.closest('[data-ligne]'), i = row.dataset.ligne, st = formState(form), q = n => row.querySelector(`[name="${n}${i}"]`);
  const k = el.name.replace(/\d+$/, ''), ht = centimes(q('ht').value), r = parseFloat(q('r').value) || 0;
  if (k === 'ht' || k === 'r') { if (ht == null || isNaN(ht)) return; const tva = tvr(ht, r); q('tva').value = saisieEuros(tva); q('ttc').value = saisieEuros(st.hf ? ht : ht + tva); q('ded').value = saisieEuros(st.hf ? tva : rnd(tva * partDeduite(st.ty, st.util))); }
  else if (k === 'tva') { const tva = centimes(q('tva').value); if (ht != null && !isNaN(ht) && tva != null && !isNaN(tva)) { q('ttc').value = saisieEuros(st.hf ? ht : ht + tva); q('ded').value = saisieEuros(st.hf ? tva : rnd(tva * partDeduite(st.ty, st.util))); } }
});
I.chgmtva = affichage(el => { const t = el.closest('form').querySelector('[name=mtva_touche]'); if (t) t.value = 1; });
CH.chgty = affichage(el => {
  const form = el.closest('form'); if (!form) return; const st = formState(form), A_ = { valide: form.querySelector('[name=val]').value === '1' };
  const u = form.querySelector('.chg-util'); if (u) u.hidden = st.ty !== 'carburant';
  const prop = moisPropose(st.d, st.ty, st.dt, st.dp), m = form.querySelector('[name=mtva]');
  if (m && (form.querySelector('[name=mtva_touche]').value !== '1' || !A_.valide)) m.value = prop;
  const h = form.querySelector('.mtva-h'); if (h) h.textContent = (A_.valide ? 'Proposé : ' + (prop ? nomDuMois(prop) : '—') + '.' : TX_CH.MOIS) + (natureCh(st.d, st.ty) === 'services' && !st.dp ? ' ' + TX_CH.A_CONFIRMER : '');
  const why = raisonDeduction(st.ty, st.util);
  form.querySelectorAll('[data-ligne]').forEach(row => { const w = row.querySelector('.why'); if (w) w.textContent = why || ''; const t = row.querySelector('[name^="tva"]'); if (t && t.value) I.chgl(t); });
  const db = form.querySelector('.chg-doublons'), id = form.querySelector('[name=id]'); if (db) db.innerHTML = doublonsHtml(st.d, st.ty, (m && m.value) || prop, id ? chargesCh(st.d).find(y => y.id === id.value) : null);
});
A.chgladd = affichage((ds, el) => {
  const form = el.closest('form'), rep = form.querySelector('.fi-rep'), st = formState(form), n = +rep.dataset.n;
  const used = [...rep.querySelectorAll('[name^="r"]')].map(s => parseFloat(s.value)), r = TAUX_CH.map(t => t[0]).find(v => !used.includes(v));
  rep.insertAdjacentHTML('beforeend', ligneChHtml(st.d, { r: r == null ? 0 : r }, n, { valide: form.querySelector('[name=val]').value === '1' }, st.ty, st.util));
  rep.dataset.n = n + 1; form.querySelector('[name=n]').value = n + 1;
});
A.chgldel = affichage((ds, el) => { const row = el.closest('[data-ligne]'), rep = row.parentNode; if (rep.querySelectorAll('[data-ligne]').length > 1) row.remove(); else row.querySelectorAll('input').forEach(i => { i.value = ''; }); });
/* lecture de la fenêtre, refus et confirmations (SaisieDeCharge, ChiffrageDUneCharge) */
function lireCh(f, form, d, A_, x) {
  const ty = fval(f, 'ty'), dt = fval(f, 'dt'), dp = fval(f, 'dp'), hf = !!f.get('hf'), util = ty === 'carburant' && !!f.get('util');
  if (!TYPES_PILIQI.includes(ty) && !(typeSoc(d, ty) && (!typeSoc(d, ty).arch || (x && x.ty === ty)))) return fiRefuse(TX_CH.REFUS_TYPE);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(dt)) return fiRefuse(TX_CH.REFUS_DATE);
  const lines = []; const seen = [];
  form.querySelectorAll('[data-ligne]').forEach(row => {
    const i = row.dataset.ligne, r = parseFloat(f.get('r' + i)) || 0, ht = centimes(f.get('ht' + i)), tvaS = centimes(f.get('tva' + i)), ttcS = centimes(f.get('ttc' + i)), dedS = centimes(f.get('ded' + i));
    if (ht == null && tvaS == null && ttcS == null) return;
    lines.push({ r, ht, tvaS, ttcS, dedS });
  });
  for (const l of lines) { if ([l.ht, l.tvaS, l.ttcS].some(v => v != null && isNaN(v)) || l.ht == null) return fiRefuse('Écrivez le HT de chaque ligne, en euros.'); if (seen.includes(l.r)) return fiRefuse(TX_CH.REFUS_DEUX_LIGNES); seen.push(l.r); }
  const fichier = f.get('piece'), fn = fichier && fichier.name ? fichier.name : (x && x.fn) || null;
  const four = fval(f, 'four'), num = fval(f, 'num');
  if (!lines.length && !fn) return fiRefuse(TX_CH.REFUS_SANS_RIEN);
  if (lines.length && !four) return fiRefuse(TX_CH.REFUS_FOURNISSEUR);
  /* écarts de plus d'un centime */
  const ecarts = [], L = lines.map(l => {
    const calc = l.r ? tvr(l.ht, l.r) : 0, tva = l.tvaS != null ? l.tvaS : calc, ttcC = hf ? l.ht : l.ht + tva, ttc = l.ttcS != null ? l.ttcS : ttcC, ph = [];
    if (Math.abs(tva - calc) > 1) ph.push('la TVA saisie, ' + enEuros(tva) + ', s’écarte de ' + enEuros(Math.abs(tva - calc)) + ' de celle que calcule PILIQI, ' + enEuros(calc));
    if (Math.abs(ttc - ttcC) > 1) ph.push('le TTC saisi, ' + enEuros(ttc) + ', s’écarte de ' + enEuros(Math.abs(ttc - ttcC)) + ' de ' + enEuros(ttcC));
    if (ph.length) ecarts.push('Ligne à ' + TAUX_CH.find(t => t[0] === l.r)[1] + ' : ' + ph.join(' ; ') + '.');
    const dedP = hf ? tva : rnd(tva * partDeduite(ty, util)), ded = A_.valide && l.dedS != null && !isNaN(l.dedS) ? l.dedS : dedP;
    return { a: CHG_ACC[ty] || '622800', r: l.r, ht: l.ht, tva, ttc, ded, verif: ph.length > 0 };
  });
  if (L.some(l => l.ded > l.tva)) return fiRefuse(TX_CH.REFUS_DEDUCTIBLE);
  const mtva = A_.valide ? (fval(f, 'mtva') || moisPropose(d, ty, dt, dp)) : moisPropose(d, ty, dt, dp);
  /* doublons dans la société */
  const autres = chargesCh(d).filter(y => !x || y.k !== x.k), ttcTot = L.reduce((s, l) => s + (hf ? l.ht : l.ht + l.tva), 0);
  if (num && four && autres.some(y => y.four && y.num && pnorm(y.four) === pnorm(four) && pnorm(y.num) === pnorm(num))) return fiRefuse(TX_CH.REFUS_DOUBLON);
  const conf = (form.dataset.ok || '').split(',').filter(Boolean), box = form.querySelector('.chg-conf');
  if (f.get('confirmer') && box && box.dataset.k && !conf.includes(box.dataset.k)) { conf.push(box.dataset.k); form.dataset.ok = conf.join(','); }
  const demande = (k, msg) => { box.hidden = false; box.dataset.k = k; box.innerHTML = fx.chk('confirmer', esc(msg)); box.scrollIntoView({ block: 'nearest' }); fiNotify('Une confirmation est demandée', 'warning', esc(msg)); return false; };
  if (ecarts.length && !conf.includes('ecarts')) return demande('ecarts', ecarts.join(' ') + ' ' + TX_CH.CONSIGNE_ECARTS);
  if (!num && four && L.length && autres.some(y => y.four && pnorm(y.four) === pnorm(four) && y.ym === mtva && y.ttc === ttcTot) && !conf.includes('doublon')) return demande('doublon', 'Une charge de ce fournisseur, du même mois et du même montant (' + enEuros(ttcTot) + ' TTC) est déjà saisie. ' + TX_CH.CONSIGNE_DOUBLON);
  const mg = fval(f, 'mg') || null;
  return { ty, dt, dp: dp || null, hf, util, four, num, fn, L, mtva, mg, note: fval(f, 'note') };
}
function appliquerCh(p, v, A_) {
  Object.assign(p, { ty: v.ty, dt: v.dt, ech: v.dp || v.dt, dp: v.dp, four: v.four || null, num: v.num || null, mg: v.mg, note: v.note, util: v.util, rc: v.hf ? 'ue' : null, nd: null, lib: typeChLab(v.ty), fn: v.fn || p.fn || null });
  p.l = v.L.map(l => ({ a: l.a, ht: l.ht, r: l.r, tva: l.tva, ded: l.ded, verif: l.verif }));
  p.ttc = v.L.length ? v.L.reduce((s, l) => s + (v.hf ? l.ht : l.ht + l.tva), 0) : null;
  p.sc = v.L.length ? null : 1;
  p.mtva = A_.valide ? v.mtva : null;
}
const libelleOrigine = A_ => A_.comptable ? 'cabinet' : 'client';

/* ------------------------------------------------------------------ gestes sur une charge */
const chargeDe = ds => chargesCh(ds.d).find(y => y.k === ds.k || y.id === ds.id);
A.chadd = ecrit('transition.ctypes', ds => {
  const d = ds.d || PER[S.per].d, A_ = accesCh(d, ds.m || (isSoc() ? 'soc' : 'cab'));
  if (!A_.ajoute) return fiRefuse(TX_CH.REFUS);
  const o = {};
  if (ds.ty && (TYPES_PILIQI.includes(ds.ty) || typeSoc(d, ds.ty))) o.ty = ds.ty;
  if (/^\d{4}-\d{2}$/.test(ds.ym || '')) o.dt = ds.ym === TODAY.slice(0, 7) ? TODAY : ds.ym + '-15';
  fiModal({ f: 'chadd', h: 'Ajouter une charge', w: 'w4', hid: { m: ds.m || '' }, submit: A_.comptable ? 'Enregistrer (validée)' : A_.valide ? 'Enregistrer (à valider)' : 'Enregistrer (à valider par le comptable)', body: formCh(d, A_, null, o) });
});
F.chadd = ecrit('transition.e', (f, form) => {
  const d = f.get('d'), A_ = accesCh(d, f.get('m') || (isSoc() ? 'soc' : 'cab'));
  const v = lireCh(f, form, d, A_, null); if (!v) return;
  if (A_.comptable && !v.fn) return fiRefuse(TX_CH.REFUS_COMPTABLE_SANS_PIECE);
  const p = { id: uid('pc'), d, kind: 'achat', src: A_.comptable ? 'cabinet' : 'client', by: PER[S.per].n, byPer: S.per, recu: TODAY, st: 'todo', conf: 100, demo: 1 };
  appliquerCh(p, v, A_); S.PC.push(p);
  if (A_.comptable && v.L.length) { p.vcomme = 'cabinet'; bookPiece(p); notify('soc:' + d, PER[S.per].n + ' a ajouté une charge validée : ' + (p.four || typeChLab(p.ty)), { v: 'fin', t: 'charges' }); }
  else notify('cab:' + d, PER[S.per].n + (v.L.length ? ' a déposé une charge : ' + p.four + ' (' + enEuros(p.ttc) + ')' : ' a déposé une pièce sans chiffres'), { v: 'dos', d, t: 'charges' });
  logA(d, (v.L.length ? 'Charge déposée : ' : 'Charge déposée (pièce sans chiffres) : ') + (p.four || typeChLab(p.ty)) + (p.ttc ? ', ' + enEuros(p.ttc) + ' TTC' : ''));
  tick(1); closeModal(); fiNotify('Charge enregistrée.'); render();
});
const SCPF_CH = { pc35: { four: 'Parking Saint-Ambroise', num: 'PSA-301127', ty: 'transport_personnes', dt: '2027-11-30', lines: [{ r: 20, ht: 1042, tva: 208 }] } };
A.chsc = ecrit('transition.ctypes', ds => {
  const d = ds.d || PER[S.per].d, x = chargeDe(Object.assign({ d }, ds)); if (!x || !x.p) return;
  const A_ = accesCh(d, ds.m || (isSoc() ? 'soc' : 'cab'));
  if (x.st === 'ok') return fiRefuse(TX_CH.REFUS_VALIDEE_SAISIE);
  if (!A_.saisit) return fiRefuse(TX_CH.REFUS);
  const pf = SCPF_CH[x.id];
  const xx = pf && !x.L.length ? Object.assign({}, x, { four: pf.four, num: pf.num, ty: pf.ty, dt: pf.dt, L: pf.lines }) : x;
  fiModal({ f: 'chsc', h: 'Écrire les chiffres', w: 'w4', hid: { id: x.id, m: ds.m || '' }, submit: A_.comptable ? 'Enregistrer et valider' : 'Enregistrer',
    d: x.renv ? '<b>Mot du comptable :</b> « ' + esc(x.renv.motif) + ' »' : '', body: formCh(d, A_, xx, {}) });
});
F.chsc = ecrit('transition.e', (f, form) => {
  const d = f.get('d'), A_ = accesCh(d, f.get('m') || (isSoc() ? 'soc' : 'cab')), x = chargesCh(d).find(y => y.id === f.get('id')); if (!x || !x.p) return;
  if (x.st === 'ok') return fiRefuse(TX_CH.REFUS_VALIDEE_SAISIE);
  const v = lireCh(f, form, d, A_, x); if (!v) return;
  if (!v.L.length && !v.fn) return fiRefuse(TX_CH.REFUS_SANS_PIECE_SAISIE);
  const p = x.p, wasRenv = p.st === 'renv'; appliquerCh(p, v, A_);
  if (wasRenv) { p.st = 'todo'; if (p.renv) p.renv.fix = { by: S.per, at: stamp(), tx: 'Chiffres écrits' }; S.req.filter(q => q.pc === p.id && q.st === 'open').forEach(q => { q.st = 'answered'; q.ans = { by: S.per, at: stamp(), tx: 'Charge corrigée.' }; }); }
  if (A_.comptable && v.L.length) {
    if (!v.fn) return fiRefuse(TX_CH.REFUS_SANS_PIECE);
    p.vcomme = 'cabinet'; bookPiece(p); logA(d, 'Chiffres d’une charge écrits et charge validée : ' + p.four);
  } else {
    logA(d, 'Chiffres d’une charge écrits : ' + (p.four || typeChLab(p.ty)) + (p.ttc ? ', ' + enEuros(p.ttc) + ' TTC' : ''));
    notify('cab:' + d, PER[S.per].n + ' a écrit les chiffres d’une charge : ' + (p.four || '') + (p.ttc ? ' (' + enEuros(p.ttc) + ')' : ''), { v: 'dos', d, t: 'charges' });
  }
  tick(1); closeModal(); fiNotify('Chiffres enregistrés.'); render();
});
A.chval = affichage(ds => {
  const d = ds.d || PER[S.per].d, x = chargeDe(Object.assign({ d }, ds)); if (!x) return;
  const A_ = accesCh(d, ds.m || (isSoc() ? 'soc' : 'cab'));
  if (!A_.valide) return fiRefuse(TX_CH.REFUS_VALIDER_DROIT);
  if (x.st === 'ok') return fiRefuse('Cette charge est déjà validée.');
  if (x.st !== 'av') return fiRefuse(TX_CH.REFUS_VALIDER_ETAT);
  fiConfirm({ f: 'chval', h: 'Valider la charge', d: 'Une fois validée, la charge et sa pièce ne s’effacent plus ; elle ne se corrige plus que par « Corriger », avec un motif.', submit: 'Valider', icon: 'h-check', ic: 'success', sc: 'success', hid: { d, id: x.id, m: ds.m || '' } });
});
F.chval = ecrit('transition.e', f => {
  const d = f.get('d'), A_ = accesCh(d, f.get('m') || (isSoc() ? 'soc' : 'cab')), x = chargesCh(d).find(y => y.id === f.get('id')); if (!x || !x.p) return;
  if (!A_.valide) return fiRefuse(TX_CH.REFUS_VALIDER_DROIT);
  if (x.st !== 'av') return fiRefuse(TX_CH.REFUS_VALIDER_ETAT);
  if (!x.fn) return fiRefuse(TX_CH.REFUS_SANS_PIECE);
  const p = x.p; if (!p.mtva) p.mtva = x.ym; p.vcomme = A_.comptable ? 'cabinet' : 'prop';
  if (!p.num) p.num = null;
  p.l.forEach(l => { if (l.tva == null) l.tva = tvr(l.ht, l.r); if (l.ded == null) l.ded = p.rc ? l.tva : rnd(l.tva * partDeduite(p.ty, p.util)); });
  bookPiece(p);
  S.req.filter(q => q.pc === p.id && q.st === 'open').forEach(q => { q.st = 'closed'; });
  notify('soc:' + d, PER[S.per].n + ' a validé la charge « ' + (p.four || typeChLab(p.ty)) + ' » (' + enEuros(p.ttc || 0) + ')', { v: 'fin', t: 'charges' }); S.nt[0].mg = p.mg || null;
  logA(d, 'Charge validée : ' + (p.four || typeChLab(p.ty)) + ', ' + enEuros(p.ttc || 0) + ' TTC');
  tick(2); closeModal(); fiNotify('Charge validée.'); render();
});
A.chrenv = affichage(ds => {
  const d = ds.d || PER[S.per].d, x = chargeDe(Object.assign({ d }, ds)); if (!x) return;
  const A_ = accesCh(d, ds.m || 'cab'); if (!A_.renvoie) return fiRefuse(TX_CH.REFUS_RENVOI_DROIT);
  fiModal({ f: 'chrenv', h: 'Renvoyer la charge au client', w: 'w2', submit: 'Renvoyer', sc: 'danger', hid: { d, id: x.id, m: ds.m || '' },
    body: fx.ta('mot', 'Votre mot au client', { req: 1, max: 500, help: 'Par exemple : « pièce illisible », « ce n’est pas la bonne facture ».', val: x.id === 'pc32' ? '' : '' }) });
});
F.chrenv = ecrit('transition.req', f => {
  const d = f.get('d'), A_ = accesCh(d, f.get('m') || 'cab'), x = chargesCh(d).find(y => y.id === f.get('id')); if (!x || !x.p) return;
  if (!A_.renvoie) return fiRefuse(TX_CH.REFUS_RENVOI_DROIT);
  if (!['av', 'sc'].includes(x.st)) return fiRefuse('Seule une charge à valider, ou une pièce sans chiffres, se renvoie au client.');
  const mot = fval(f, 'mot'); if (!mot) return fiRefuse(TX_CH.REFUS_SANS_MOT);
  const p = x.p; p.st = 'renv'; p.renv = { par: PER[S.per].n, by: S.per, dt: TODAY, at: stamp(), motif: mot };
  S.req.unshift({ id: uid('q'), d, ty: 'chg', pc: p.id, by: S.per, at: stamp(), st: 'open', due: addDays(TODAY, 7), ti: 'Charge renvoyée : ' + (p.four || 'pièce sans chiffres'), tx: mot });
  notify('soc:' + d, PER[S.per].n + ' vous a renvoyé une charge : « ' + mot + ' »', { v: 'fin', t: 'charges' }); S.nt[0].mg = p.mg || null;
  logA(d, 'Charge renvoyée au client : ' + (p.four || 'pièce sans chiffres') + ' (« ' + mot + ' »)');
  tick(1); closeModal(); fiNotify('Charge renvoyée au client.'); render();
});
A.chcorr = ecrit('transition.ctypes', ds => {
  const d = ds.d || PER[S.per].d, x = chargeDe(Object.assign({ d }, ds)); if (!x) return;
  const A_ = accesCh(d, ds.m || (isSoc() ? 'soc' : 'cab'));
  if (!A_.valide) return fiRefuse(TX_CH.REFUS_CORR_DROIT);
  if (x.st !== 'ok' || !x.e) return fiRefuse('Seule une charge validée se corrige ; avant sa validation, ses chiffres se modifient.');
  fiModal({ f: 'chcorr', h: 'Corriger une charge validée', w: 'w4', submit: 'Corriger', hid: { k: x.k, m: ds.m || '' }, d: 'La charge et sa pièce restent ; la correction et son motif s’inscrivent au journal d’audit.', body: formCh(d, A_, x, { piece: false, motif: true }) });
});
F.chcorr = ecrit('transition.e', (f, form) => {
  const d = f.get('d'), A_ = accesCh(d, f.get('m') || (isSoc() ? 'soc' : 'cab')), x = chargesCh(d).find(y => y.k === f.get('k')); if (!x || !x.e) return;
  if (!A_.valide) return fiRefuse(TX_CH.REFUS_CORR_DROIT);
  const motif = fval(f, 'motif'); if (!motif) return fiRefuse(TX_CH.REFUS_SANS_MOTIF);
  const v = lireCh(f, form, d, A_, x); if (!v) return;
  if (!v.L.length) return fiRefuse(TX_CH.REFUS_SANS_CHIFFRES);
  const e = x.e, c = e.ch || {}, avant = enEuros(x.ttc) + ', TVA déductible ' + enEuros(x.ded);
  const dt = declared(d, e.dt) ? TODAY : e.dt;
  const xt = addEntry(d, 'OD', dt, 'EXT-' + e.p, 'Extourne · ' + e.lib, e.l.map(l => { const o = Object.assign({}, l); delete o.x; delete o.ech; const dd = o.d; o.d = o.c; o.c = dd; if (!o.d) delete o.d; if (!o.c) delete o.c; return o; }), Object.assign({ xt: 1, orig: e.id }, e.mg ? { mg: e.mg } : {}));
  const t = (e.l.find(l => l.t) || {}).t;
  const tmp = { id: x.p ? x.p.id : 'c' + e.id, d, kind: 'achat', src: e.src, by: c.by || x.by, lib: typeChLab(v.ty), st: 'todo', fn: x.fn, vcomme: c.v || 'cabinet' };
  appliquerCh(tmp, v, A_); tmp.mtva = v.mtva;
  const ne = bookPiece(tmp, { motif, dt: v.mtva === dt.slice(0, 7) ? dt : undefined, t });
  if (ne.ch) { ne.ch.prev = e.id; ne.ch.by = c.by; ne.ch.vby = c.vby; ne.ch.vat = c.vat; ne.ch.v = c.v || 'cabinet'; }
  if (e.ch) e.ch.annul = { by: S.per, at: stamp(), motif, ne: ne.id, xt: xt.id }; else e.ch = { annul: { by: S.per, at: stamp(), motif, ne: ne.id, xt: xt.id } };
  if (x.p) x.p.e = ne.id;
  notify('soc:' + d, PER[S.per].n + ' a corrigé la charge « ' + (v.four || '') + ' » : ' + motif, { v: 'fin', t: 'charges' }); S.nt[0].mg = v.mg || null;
  logA(d, 'Charge validée corrigée : ' + (v.four || typeChLab(v.ty)) + ' (avant : ' + avant + ' ; motif : ' + motif + ')');
  tick(2); closeModal(); fiNotify('Charge corrigée.'); render();
});
A.chdel = affichage(ds => {
  const d = ds.d || PER[S.per].d, x = chargeDe(Object.assign({ d }, ds)); if (!x) return;
  if (x.st === 'ok') return fiRefuse(TX_CH.REFUS_VALIDEE);
  fiConfirm({ f: 'chdel', h: 'Supprimer la charge', d: 'La charge et sa pièce s’effacent ; la suppression s’inscrit au journal d’audit.', submit: 'Supprimer', icon: 'h-trash', ic: 'danger', sc: 'danger', hid: { d, id: x.id, m: ds.m || '' } });
});
F.chdel = ecrit('transition.log', f => {
  const d = f.get('d'), A_ = accesCh(d, f.get('m') || (isSoc() ? 'soc' : 'cab')), x = chargesCh(d).find(y => y.id === f.get('id')); if (!x || !x.p) return;
  if (x.st === 'ok') return fiRefuse(TX_CH.REFUS_VALIDEE);
  if (!(x.by === PER[S.per].n || A_.valide || A_.prop)) return fiRefuse(TX_CH.REFUS_SUPPR_DROIT);
  x.p.st = 'del'; x.p.del = { by: S.per, at: stamp() };
  logA(d, 'Charge supprimée : ' + (x.four || typeChLab(x.ty)) + (x.ttc ? ', ' + enEuros(x.ttc) + ' TTC' : ''));
  tick(1); closeModal(); fiNotify('Charge supprimée.'); render();
});
A.chview = affichage(ds => {
  const d = ds.d || PER[S.per].d, x = chargeDe(Object.assign({ d }, ds)); if (!x) return;
  const p = x.p, e = etatCh(x);
  const il = fiIl([['Type', esc(typeChLab(x.ty))], ['Établissement', x.mg ? esc(etabLab(d, x.mg)) : 'Toute la société'], ['Fournisseur', esc(x.four)], ['N° de la pièce', esc(x.num)], ['Date de la pièce', fd(x.dt)], ['Date de paiement', x.dp ? fd(x.dp) : ''], ['Mois de TVA', esc(ucf(nomDuMois(x.ym)))],
    ['État', `<span class="piliqi-charges__etat"><span class="piliqi-charges__case piliqi-charges__case--${e.v}" aria-hidden="true">${e.s}</span>${e.l}</span>`], ['HT', enEuros(x.ht)], ['TVA', enEuros(x.tva)], ['TTC', enEuros(x.ttc)], ['TVA déductible', enEuros(x.ded)], ['Origine', ORIGINE_CH[x.or]], ['Note', esc(x.note)]], 2);
  const doc = p && p.kind === 'achat' && typeof docPreview === 'function' ? docPreview(p) : `<div class="photo">${hi('doc', 36)}<b>${esc(x.fn || 'Pièce de la charge')}</b></div>`;
  fiModal({ h: esc(x.fn || 'La pièce'), w: 'w4', body: `<div class="pc-piece"><div class="pdoc">${doc}</div><div>${il}</div></div>`, foot: `<button type="button" class="fi-btn gray" data-a="mclose">Fermer</button>` });
});

/* ------------------------------------------------------------------ types de charge de la société */
function typesUtilises(d) { const u = new Set(chargesCh(d).map(x => x.ty)); S.PC.filter(p => p.d === d && p.st !== 'del').forEach(p => p.ty && u.add(p.ty)); return u; }
function typesSupprimables(d) { const u = typesUtilises(d); return typesCh(d).soc.filter(t => !u.has('societe:' + t.id)); }
const modeTypes = m => m || (isSoc() ? 'soc' : 'cab');
A.chtypes = ecrit('transition.ctypes', ds => {
  const d = ds.d, m = modeTypes(ds.m), A_ = accesCh(d, m); if (!A_.types || !A_.act) return fiRefuse(TX_CH.REFUS_TYPES_DROIT);
  const T = typesCh(d), soc = T.soc.slice().sort((a, b) => a.l.localeCompare(b.l));
  fiModal({ f: 'chtypes', h: 'Types de charge', w: 'w4', hid: { d, m }, submit: 'Enregistrer', d: 'Les types habituels ont leur ligne dans le tableau même sans charge, pour voir les mois qui manquent. Un type de la société déjà utilisé ne se supprime pas : il s’archive et n’est plus proposé.',
    body: fx.cbl('hab', 'Types habituels (liste de PILIQI)', TYPES_PILIQI.map(k => [k, CHG_TYPES[k]]), { vals: T.hab, cols: 3 }) + (soc.length ? fx.cbl('archives', 'Types de la société archivés', soc.map(t => [t.id, t.l]), { vals: soc.filter(t => t.arch).map(t => t.id), cols: 2 }) : '') });
});
F.chtypes = ecrit('transition.ctypes', f => {
  const d = f.get('d'), T = typesCh(d); if (!accesCh(d, modeTypes(f.get('m'))).types) return fiRefuse(TX_CH.REFUS_TYPES_DROIT);
  T.hab = fall(f, 'hab').filter(k => TYPES_PILIQI.includes(k)); const archives = fall(f, 'archives'); T.soc.forEach(t => { t.arch = archives.includes(t.id) ? 1 : 0; });
  logA(d, 'Types de charge habituels choisis : ' + (T.hab.map(k => CHG_TYPES[k].toLowerCase()).join(', ') || 'aucun'));
  closeModal(); fiNotify('Types de charge enregistrés.'); render();
});
A.chtyadd = affichage(ds => {
  const d = ds.d, m = modeTypes(ds.m); if (!accesCh(d, m).types) return fiRefuse(TX_CH.REFUS_TYPES_DROIT);
  fiModal({ f: 'chtyadd', h: 'Ajouter un type de charge', w: 'w2', submit: 'Ajouter', hid: { d, m },
    body: fx.text('nom', 'Nom du type', { req: 1, max: 80 }) + fx.sel('nat', 'Nature', [['biens', 'Biens'], ['services', 'Services']], { val: 'services', req: 1, help: 'Biens : la TVA se déduit au mois de la pièce. Services : au mois du paiement, sauf si le fournisseur a opté pour les débits.' }) });
});
F.chtyadd = ecrit('transition.ctypes', f => {
  const d = f.get('d'), nom = fval(f, 'nom').replace(/\s+/g, ' '); if (!accesCh(d, modeTypes(f.get('m'))).types) return fiRefuse(TX_CH.REFUS_TYPES_DROIT);
  if (!nom) return fiRefuse(TX_CH.REFUS_NOM);
  if (TYPES_PILIQI.some(k => pnorm(CHG_TYPES[k]) === pnorm(nom))) return fiRefuse(TX_CH.REFUS_DE_PILIQI);
  const T = typesCh(d); if (T.soc.some(t => pnorm(t.l) === pnorm(nom))) return fiRefuse(TX_CH.REFUS_DEJA);
  T.soc.push({ id: uid('ty'), l: nom, nat: f.get('nat') === 'biens' ? 'biens' : 'services', arch: 0 });
  logA(d, 'Type de charge ajouté : ' + nom); closeModal(); fiNotify('Type ajouté.'); render();
});
A.chtydel = affichage(ds => {
  const d = ds.d, m = modeTypes(ds.m); if (!accesCh(d, m).types) return fiRefuse(TX_CH.REFUS_TYPES_DROIT);
  const L = typesSupprimables(d); if (!L.length) return fiRefuse(TX_CH.REFUS_UTILISE);
  fiModal({ f: 'chtydel', h: 'Supprimer un type de charge', w: 'w2', submit: 'Supprimer', sc: 'danger', hid: { d, m }, d: 'Seul un type de la société qu’aucune charge ne porte se supprime ; un type déjà utilisé s’archive, dans « Types de charge ».',
    body: fx.sel('ty', 'Type de la société', L.map(t => [t.id, t.l]), { req: 1, ph: 'Choisissez une option' }) });
});
F.chtydel = ecrit('transition.ctypes', f => {
  const d = f.get('d'), id = f.get('ty'), T = typesCh(d), t = T.soc.find(x => x.id === id);
  if (!accesCh(d, modeTypes(f.get('m'))).types) return fiRefuse(TX_CH.REFUS_TYPES_DROIT);
  if (!t) return fiRefuse('Ce type de charge n’existe pas dans cette société.');
  if (typesUtilises(d).has('societe:' + id)) return fiRefuse(TX_CH.REFUS_UTILISE);
  T.soc = T.soc.filter(x => x.id !== id); logA(d, 'Type de charge supprimé : ' + t.l); closeModal(); fiNotify('Type supprimé.'); render();
});

/* ------------------------------------------------------------------ crédit de TVA : indiquer, modifier, confirmer, corriger */
function periodesDeclarables(d) { return periodesCh(d, TODAY.slice(0, 7)).filter(periodeFinie).reverse(); }
const champPeriodeCredit = (d, per) => { const L = periodesDeclarables(d); if (!L.includes(per)) L.unshift(per); return fx.sel('per', cadenceT(d) ? 'Trimestre de la déclaration' : 'Mois de la déclaration', L.map(p => [p, ucf(libPeriode(d, p))]), { req: 1, val: per }); };
const champSolde = (lab, val) => fx.text('solde', lab, { req: 1, max: 30, ph: '-1 250,00', mode: 'decimal', val: val == null ? '' : saisieEuros(val) });
function lireSolde(f) { const s = centimes(f.get('solde')); if (s == null || isNaN(s)) { fiRefuse('Écrivez le solde en euros, par exemple -1 250,00.'); return null; } if (s > 0) { fiRefuse(TX_CR.REFUS_POSITIF); return null; } return s; }
function credFait(d, log, nt) { if (S.cred && S.cred[d]) { const a = ancreCh(d); if (a) { S.cred[d].st = a.v ? (a.motif ? 'corrige' : 'verifie') : 'a_verifier'; S.cred[d].cabinet = -a.solde; S.cred[d].dtv = a.vat || S.cred[d].dtv; S.cred[d].par = a.vby || S.cred[d].par; } } logA(d, log); tick(1); closeModal(); fiNotify(nt); render(); }
const modeCredit = d => isSoc() ? (estProprietaire() ? 'declare' : null) : (can('prod') && !MIRV ? 'verifie' : null);
A.crdecl = affichage(ds => {
  const d = ds.d, m = modeCredit(d); if (!m) return fiRefuse(TX_CR.REFUS);
  if (creditEnCours(d)) return fiRefuse(TX_CR.REFUS_UN_SEUL);
  const L = periodesDeclarables(d), deja = creditsCh(d).map(c => c.per);
  fiModal({ f: 'crdecl', h: 'Votre crédit de TVA', w: 'w2', hid: { d }, d: esc(TX_CR.CONSEIL),
    body: fx.sel('per', cadenceT(d) ? 'Trimestre de cette déclaration' : 'Mois de cette déclaration', L.map(p => [p, ucf(libPeriode(d, p)) + (deja.includes(p) ? ' (déjà indiqué)' : '')]), { req: 1, val: L.find(p => !deja.includes(p)) || L[0] }) + champSolde('Solde de cette déclaration (négatif pour un crédit, 0 € si aucun)') });
});
F.crdecl = ecrit('transition.cred', f => {
  const d = f.get('d'), m = modeCredit(d); if (!m) return fiRefuse(TX_CR.REFUS);
  const per = f.get('per'); if (!periodesDeclarables(d).includes(per)) return fiRefuse('Cette période ne se déclare pas encore.');
  if (creditEnCours(d)) return fiRefuse(TX_CR.REFUS_UN_SEUL);
  const s = lireSolde(f); if (s == null) return;
  const cab = m === 'verifie';
  creditsCh(d).push({ id: uid('cr'), per, solde: s, by: PER[S.per].n, comme: cab ? 'cab' : 'prop', at: TODAY, v: cab ? 1 : 0, vby: cab ? PER[S.per].n : null, vat: cab ? TODAY : null });
  if (!cab) notify('cab:' + d, PER[S.per].n + ' a indiqué son crédit de TVA : ' + enEuros(s) + ' (déclaration ' + deLaPeriode(d, per) + ')', { v: 'dos', d, t: 'tva' });
  credFait(d, 'Crédit de TVA d’une déclaration indiqué : ' + enEuros(s) + ' (déclaration ' + deLaPeriode(d, per) + ')', 'Crédit de TVA enregistré.');
});
A.crmod = affichage(ds => {
  const d = ds.d, c = creditsCh(d).find(x => x.id === ds.id); if (!c) return;
  if (modeCredit(d) !== 'declare') return fiRefuse(TX_CR.REFUS_MODIF_DROIT);
  fiModal({ f: 'crmod', h: 'Modifier le crédit de TVA', w: 'w2', hid: { d, id: c.id }, d: 'Un crédit vérifié par votre comptable repasse « à vérifier ». ' + esc(TX_CR.CONSEIL), body: champPeriodeCredit(d, c.per) + champSolde('Solde de cette déclaration (négatif pour un crédit, 0 € si aucun)', c.solde) });
});
F.crmod = ecrit('transition.cred', f => {
  const d = f.get('d'), c = creditsCh(d).find(x => x.id === f.get('id')); if (!c) return;
  if (modeCredit(d) !== 'declare') return fiRefuse(TX_CR.REFUS_MODIF_DROIT);
  const per = f.get('per') || c.per; if (!periodesDeclarables(d).includes(per)) return fiRefuse('Cette période ne se déclare pas encore.');
  const s = lireSolde(f); if (s == null) return; if (s === c.solde && per === c.per) return fiRefuse(TX_CR.REFUS_MODIF_INCHANGE);
  const old = c.solde; Object.assign(c, { per, solde: s, by: PER[S.per].n, comme: 'prop', at: TODAY, v: 0, vby: null, vat: null, motif: null });
  notify('cab:' + d, PER[S.per].n + ' a modifié son crédit de TVA : ' + enEuros(s), { v: 'dos', d, t: 'tva' });
  credFait(d, 'Crédit de TVA d’une déclaration modifié : ' + enEuros(old) + ' → ' + enEuros(s), 'Crédit de TVA modifié.');
});
A.credok = ecrit('transition.cred_d', ds => {
  const d = ds.d, c = ds.id ? creditsCh(d).find(x => x.id === ds.id) : ancreCh(d); if (!c) return;
  if (modeCredit(d) !== 'verifie') return fiRefuse(TX_CR.REFUS_CONF_DROIT);
  if (c.v) return fiRefuse(TX_CR.REFUS_DEJA_VERIFIE);
  fiConfirm({ f: 'credok', h: 'Confirmer le crédit de TVA', d: 'Vous confirmez ce montant, lu à la ligne « Crédit de TVA à reporter » de la déclaration : il devient « vérifié par le comptable », avec votre nom et la date.', submit: 'Confirmer', icon: 'h-check', ic: 'success', sc: 'success', hid: { d, id: c.id } });
});
F.credok = ecrit('transition.cred', f => {
  const d = f.get('d'), c = creditsCh(d).find(x => x.id === f.get('id')); if (!c) return;
  if (modeCredit(d) !== 'verifie') return fiRefuse(TX_CR.REFUS_CONF_DROIT);
  Object.assign(c, { v: 1, vby: PER[S.per].n, vat: TODAY, motif: null });
  notify('soc:' + d, PER[S.per].n + ' a vérifié votre crédit de TVA : ' + enEuros(c.solde), { v: 'fin', t: 'tva' });
  credFait(d, 'Crédit de TVA vérifié : ' + enEuros(c.solde) + ' (déclaration ' + deLaPeriode(d, c.per) + ')', 'Crédit de TVA vérifié.');
});
A.credfix = ecrit('transition.cred_d', ds => {
  const d = ds.d, c = ds.id ? creditsCh(d).find(x => x.id === ds.id) : ancreCh(d); if (!c) return;
  if (modeCredit(d) !== 'verifie') return fiRefuse(TX_CR.REFUS_CORR_DROIT);
  const lu = c.ref != null ? c.ref : c.solde;
  fiModal({ f: 'credfix', h: 'Corriger le crédit de TVA', w: 'w2', hid: { d, id: c.id }, d: 'La correction et son motif s’inscrivent au journal d’audit de la société, avec l’ancien et le nouveau montant.',
    body: champPeriodeCredit(d, c.per) + champSolde('Solde corrigé (négatif pour un crédit, 0 € si aucun)', lu) + fx.ta('motif', 'Motif de la correction', { req: 1, max: 500, val: c.ref != null ? 'Ligne « Crédit de TVA à reporter » de la déclaration ' + deLaPeriode(d, c.per) + ' : ' + enEuros(-c.ref) + '.' : '' }) });
});
F.credfix = ecrit('transition.cred', f => {
  const d = f.get('d'), c = creditsCh(d).find(x => x.id === f.get('id')); if (!c) return;
  if (modeCredit(d) !== 'verifie') return fiRefuse(TX_CR.REFUS_CORR_DROIT);
  const s = lireSolde(f); if (s == null) return; const motif = fval(f, 'motif');
  if (!motif) return fiRefuse(TX_CR.REFUS_CORR_MOTIF);
  const per = f.get('per') || c.per; if (!periodesDeclarables(d).includes(per)) return fiRefuse('Cette période ne se déclare pas encore.');
  if (s === c.solde && per === c.per) return fiRefuse(TX_CR.REFUS_CORR_INCHANGE);
  const old = c.solde; Object.assign(c, { per, solde: s, v: 1, vby: PER[S.per].n, vat: TODAY, motif });
  notify('soc:' + d, PER[S.per].n + ' a corrigé votre crédit de TVA : ' + enEuros(s) + ' au lieu de ' + enEuros(old), { v: 'fin', t: 'tva' });
  credFait(d, 'Crédit de TVA corrigé : ' + enEuros(old) + ' → ' + enEuros(s) + ' (motif : ' + motif + ')', 'Crédit de TVA corrigé.');
});
/* la page TVA (société, dossier du cabinet, dossier vu par le cabinet, page TVA d'un client du cabinet) : seule place du bloc du crédit */
const accesCreditTva = (d, mode) => sansTvaCh(d) ? null : (A_ => A_.credit ? A_ : null)(accesCh(d, mode === 'cab' ? 'cab' : 'soc'));
function blocCreditTva(d, mode) { const A_ = accesCreditTva(d, mode); return A_ ? blocCreditCh(d, A_) : ''; }
function messageCreditTva(d, mode) {
  const A_ = accesCreditTva(d, mode); if (!A_) return '';
  const m = messageTva(d, A_.comptable, A_.credit === 'declare' || A_.credit === 'verifie');
  return m.etat === 'verifie' ? '' : `<div class="pc-credit-haut">${messageTvaHtml(m)}</div>`;
}

/* ------------------------------------------------------------------ comptabilisation d'une charge (garde la TVA et la déductible saisies) */
function bookPiece(pc, ov = {}) {
  const d = pc.d;
  if (pc.kind === 'zt') {
    const z = zNorm(pc.z), mg = pc.mg || z.mg || undefined;
    const e = addEntry(d, 'VT', pc.dt, pc.num, 'Z de caisse du ' + z.per + (mg ? ' · ' + etabLab(d, mg) : ''), zLines(pc.z), { src: 'z', pc: pc.id, mg });
    pc.st = 'ok'; pc.e = e.id; pc.at = stamp(); pc.byc = S.per; return e;
  }
  if (pc.kind === 'achat' && (pc.rc || pc.nd || pc.ty || pc.mg || DOS[d].shop || ov.nd != null)) {
    const src = ov.l || pc.l;
    if (!src || !src.length || !src.some(l => l.ht)) throw new Error('Pièce sans chiffres : complétez d’abord les montants.');
    const nd = ov.nd != null ? ov.nd : (NDF[pc.nd] || 0);
    const lines = []; let tot = 0, ht = 0, tva = 0, ded = 0;
    for (const l of src) {
      const t_ = l.tva != null ? l.tva : tvr(l.ht, l.r), imm = l.a.startsWith('2'); ht += l.ht; tva += t_;
      if (pc.rc && t_) {
        const da = { aic: '445662', ue: '445660', imp: '445663' }[pc.rc], du = { aic: '445201', ue: '445202', imp: '445203' }[pc.rc];
        lines.push({ a: l.a, d: l.ht, r: l.r }, { a: da, d: t_, r: l.r }, { a: du, c: t_, r: l.r, b: l.ht }); tot += l.ht; ded += t_;
      } else {
        const dd = l.ded != null ? l.ded : rnd(t_ * (1 - nd)), non = t_ - dd;
        lines.push(Object.assign({ a: l.a, d: l.ht + non }, l.r ? { r: l.r } : {}));
        if (dd) lines.push({ a: imm ? '445620' : '445660', d: dd, r: l.r });
        tot += l.ht + t_; ded += dd;
      }
    }
    const tacc = src.some(l => l.a.startsWith('2')) ? '404000' : '401000', t = pc.t || ov.t || ('X' + pc.id);
    if (!pc.t && !ov.t) { S.ti[d] = S.ti[d] || {}; S.ti[d][t] = pc.four || 'Fournisseur'; }
    lines.push({ a: tacc, c: tot, t, ech: pc.ech || pc.dt });
    const ty = ov.ty || pc.ty || accType(src[0].a), extra = { src: pc.src, pc: pc.id };
    if (pc.mg) extra.mg = pc.mg;
    const mtva = pc.mtva || (pc.dt || TODAY).slice(0, 7);
    if (ty && (accType(src[0].a) || String(ty).startsWith('societe:'))) extra.ch = { ty, mg: pc.mg || null, ht, tva, ded, four: pc.four, by: pc.by, v: pc.vcomme || 'cabinet', vby: S.per, vat: stamp(), corr: ov.motif ? { by: S.per, at: stamp(), motif: ov.motif } : null,
      num: pc.num || null, mtva, dp: pc.dp || null, hf: !!pc.rc, util: !!pc.util, note: pc.note || '', fn: pc.fn || null,
      lines: src.map(l => { const t2 = l.tva != null ? l.tva : tvr(l.ht, l.r); return { r: l.r, ht: l.ht, tva: t2, ded: l.ded != null ? l.ded : pc.rc ? t2 : rnd(t2 * (1 - nd)), verif: !!l.verif }; }) };
    /* la charge compte dans son mois de TVA */
    let dt = ov.dt || pc.dt;
    if (extra.ch && dt && dt.slice(0, 7) !== mtva) dt = mtva > dt.slice(0, 7) ? mtva + '-01' : perEnd(mtva);
    const e = addEntry(d, 'AC', dt, pc.num || 'PJ-' + pc.id, (pc.four || 'Pièce') + ' · ' + (pc.lib || typeChLab(ty)), lines, extra);
    autoLetter(d, t);
    pc.st = 'ok'; pc.e = e.id; pc.at = stamp(); pc.byc = S.per; return e;
  }
  return bookPieceBase(pc, ov);
}

/* la fenêtre d'une case reste le point de retour : un geste lancé depuis elle y revient une fois fait, ou annulé */
const laCaseEstAffichee = () => !!document.querySelector('#modal [data-case-ouverte]');
function revenirALaCase() {
  if (!caseOuverte || document.querySelector('#modal').innerHTML.trim()) return;
  const c = caseOuverte; if (!ouvrirLaCase(c.d, c.ty, c.ym, c.m)) caseOuverte = null;
}
['chadd', 'chsc', 'chval', 'chrenv', 'chcorr', 'chdel', 'chview'].forEach(k => {
  const a0 = A[k]; A[k] = reprendreLaMarque(a0, (ds, el, e) => { if (!laCaseEstAffichee()) caseOuverte = null; return a0(ds, el, e); });
  const f0 = F[k]; if (f0) F[k] = reprendreLaMarque(f0, (f, form) => { const r = f0(f, form); if (!document.querySelector('#modal').innerHTML.trim()) revenirALaCase(); return r; });
});
{
  const m0 = A.mclose, b0 = A['mclose-bg'];
  const fermer = () => { if (caseOuverte && !laCaseEstAffichee()) { closeModal(); revenirALaCase(); } else { caseOuverte = null; closeModal(); } };
  A.mclose = affichage((ds, el, e) => caseOuverte ? fermer() : m0(ds, el, e));
  A['mclose-bg'] = affichage((ds, el, e) => { if (!caseOuverte) return b0(ds, el, e); if (e && e.target === el) fermer(); });
}
