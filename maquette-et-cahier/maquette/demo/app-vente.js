'use strict';
/* ==================================================================================================
   Formulaires de vente de l’établissement, tels que PILIQI les montre (lecture du dépôt, sans rien y changer) :
   DevisResource::form et FactureResource::form, AjouteDesLignesDeVente (douchette, lignes en Repeater de
   9 colonnes, « Ajouter un produit » et « Ajouter un service »), ChoisitLaNatureDeLOperation (nature,
   date de l'opération, section « Livraison »), SaisitLesPrixDeLigne::totauxDuDocument(parTaux: true),
   ClientResource (création rapide, « Chercher un client »), SelecteurDeProduits, SelecteurDeClients.
   ================================================================================================== */
Object.assign(ICONS, {
  'h-qr': '<path d="M3.75 4.875c0-.621.504-1.125 1.125-1.125h4.5c.621 0 1.125.504 1.125 1.125v4.5c0 .621-.504 1.125-1.125 1.125h-4.5A1.125 1.125 0 0 1 3.75 9.375v-4.5ZM3.75 14.625c0-.621.504-1.125 1.125-1.125h4.5c.621 0 1.125.504 1.125 1.125v4.5c0 .621-.504 1.125-1.125 1.125h-4.5a1.125 1.125 0 0 1-1.125-1.125v-4.5ZM13.5 4.875c0-.621.504-1.125 1.125-1.125h4.5c.621 0 1.125.504 1.125 1.125v4.5c0 .621-.504 1.125-1.125 1.125h-4.5A1.125 1.125 0 0 1 13.5 9.375v-4.5Z"/><path d="M6.75 6.75h.75v.75h-.75v-.75ZM6.75 16.5h.75v.75h-.75v-.75ZM16.5 6.75h.75v.75h-.75v-.75ZM13.5 13.5h.75v.75h-.75v-.75ZM13.5 19.5h.75v.75h-.75v-.75ZM19.5 13.5h.75v.75h-.75v-.75ZM19.5 19.5h.75v.75h-.75v-.75ZM16.5 16.5h.75v.75h-.75v-.75Z"/>',
  'h-updown': '<path d="M3 7.5 7.5 3m0 0L12 7.5M7.5 3v13.5m13.5 0L16.5 21m0 0L12 16.5m4.5 4.5V7.5"/>',
  'h-checkc': '<path d="M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"/>',
});

/* ------------------------------------------------------------------ natures de l'opération (NatureOperation) */
const NATURES_OP = {
  vente_france: { l: 'Vente en France', m: null, c: 'TVA française, quel que soit le client : tickets, remises dans l’établissement, livraisons en France, en Corse ou à Monaco.' },
  export_hors_ue: { l: 'Export hors UE expédié par l’établissement', m: 'Exonération de TVA, article 262 I du CGI', c: 'Des biens expédiés par l’établissement hors de l’Union européenne, avec une adresse de livraison complète ; la preuve d’export (MRN ou CN23) est à conserver.', biens: 1 },
  livraison_dom: { l: 'Livraison vers un DOM', m: 'Exonération de TVA en application de l’article 294 du Code général des impôts', c: 'Des biens expédiés vers la Guadeloupe, la Martinique, la Guyane, La Réunion ou Mayotte, avec une adresse de livraison complète.', biens: 1 },
  livraison_intracommunautaire: { l: 'Livraison intracommunautaire à un professionnel', m: 'Exonération de TVA, article 262 ter I du CGI', c: 'Des biens livrés dans un autre État membre à un professionnel dont le n° de TVA de cet État est valide sur VIES le jour de l’émission, avec l’adresse et la date de livraison.', biens: 1, pro: 1 },
  prestation_ue_autoliquidation: { l: 'Prestation à un professionnel de l’UE (autoliquidation)', m: 'Autoliquidation', c: 'Des services à un professionnel établi dans un autre État membre, au n° de TVA valide sur VIES le jour de l’émission ; il autoliquide la TVA de son pays.', pro: 1 },
  prestation_hors_ue: { l: 'Prestation à un professionnel hors UE', m: 'TVA non applicable – article 259-1° du CGI', c: 'Des services à un professionnel établi hors de l’Union européenne, identifié par son n° de TVA ou un autre identifiant.', pro: 1 },
};
const TRANSPORT_PAR = [['etablissement', 'Expédié par l’établissement ou pour son compte'], ['acquereur', 'Enlevé par le client ou son transporteur']];
const AUTORISATION_PRIX = 'demande l’autorisation « accorder des remises et fixer le prix d’un service »';
const aideSansAutorisation = geste => geste + ' ' + AUTORISATION_PRIX + ' : demandez à un responsable.';
const INFORMATION_ACOMPTE = 'Un acompte reçu avant la facture ne s’enregistre pas encore dans PILIQI.';
const LIBELLES_VENTE = { devis: { titre: 'Devis', modele: 'Devis', liste: 'devis', cle: 'devis:new' }, facture: { titre: 'Facture', modele: 'Facture', liste: 'factures', cle: 'fact:new' } };

/* ce que la société et l’établissement permettent */
const franchiseDuEtab = d => typeof franchiseCh === 'function' && franchiseCh(d);
const aDesArticlesEtab = M => (M.produits || []).length > 0 || !M.sansArticles;
function naturesProposees(d, M, cl) {
  if (franchiseDuEtab(d)) return ['vente_france'];
  const pro = !!(cl && cl.type === 'pro'), articles = aDesArticlesEtab(M);
  return Object.keys(NATURES_OP).filter(k => (pro || !NATURES_OP[k].pro) && (articles || !NATURES_OP[k].biens));
}
const sansTvaFrancaise = nat => !!nat && nat !== 'vente_france';
const aideDeLaNature = nat => { const N = NATURES_OP[nat] || NATURES_OP.vente_france; return N.m ? 'Mention : « ' + N.m + ' ». ' + N.c : N.c; };
const peutCreerUnClient = D => !!(D && !D.cab && (D.prop || D.resp || D.admin || D.vend || D.ecritClients));
const peutCreerUnService = D => !!(D && !D.cab && (D.prop || D.resp || D.admin));
const vendSansStock = D => !!(D && (D.resp || D.sansStock));
const enChamp = c => (c / 100).toFixed(2);
const tauxEnChamp = t => String(t);
const lireNombre = v => { const n = parseFloat(String(v == null ? '' : v).replace(',', '.').replace(/\s/g, '')); return isNaN(n) ? null : n; };

/* le brouillon d'un formulaire : ce que la page garde entre deux affichages, comme l'état Livewire */
function etatVente(M, kind) {
  /* la caisse : le panier du compte, une vente en France sans nature (Caisse::form) */
  if (kind === 'caisse') {
    const P = Object.assign(panier(M), { kind: 'caisse', nat: 'vente_france' }); P.liv = P.liv || {}; P.err = P.err || {};
    /* une erreur s'efface dès que sa cause a disparu : le prix saisi, une ligne ajoutée */
    Object.keys(P.err).forEach(k => { if (k === 'lignes' ? P.L.length : /^pu\d+$/.test(k) && (P.L[+k.slice(2)] || {}).pu != null) delete P.err[k]; });
    return P;
  }
  const B = brouillonDe(M, LIBELLES_VENTE[kind].cle);
  if (!B.nat) Object.assign(B, { nat: 'vente_france', liv: {}, err: {}, L: B.L || [] });
  B.err = B.err || {}; B.liv = B.liv || {};
  return B;
}
/* une ligne du Repeater : produit ou service, comme ligneSchema() */
function ligneDuProduitVente(p) { return { k: p.id, kind: 'p', ref: p.ref, nom: p.nom, q: 1, pu: p.pu, t: p.t, rem: 0 }; }
/* le calcul de la vente, depuis les prix TTC ligne par ligne ; sans TVA française, au prix hors taxe, sans TVA */
function lignesCalculees(B) {
  if (!sansTvaFrancaise(B.nat)) return B.L;
  return B.L.map(l => (l.kind === 's' || l.pu == null ? Object.assign({}, l, { t: 0 }) : Object.assign({}, l, { pu: puHt(l), t: 0 })));
}
function totauxVente(B) { return calcDoc(lignesCalculees(B).filter(l => l.pu != null && l.q >= 1)); }

/* ------------------------------------------------------------------ la page « Créer » */
/**
 * Le jour de la saisie d'un devis, au calendrier de l'établissement (documents-de-vente.md, « Devis, états » : un devis
 * n'accepte ni une date de validité ni une date prévue de la livraison ou de la prestation antérieure au jour de sa
 * saisie, au calendrier de l'établissement) : le jour que l'instant de la démonstration (Horloge.maintenant) donne au
 * territoire de l'établissement de la base (Calendrier.jour). Il est le minimum des champs de date du devis (attribut
 * min, qui ne change que l'affichage, sans appel au serveur) et la borne du refus de validerLaVente, qui reste : le
 * navigateur ne garantit rien.
 */
function jourDeSaisieDuDevis(d, g) {
  return Calendrier.jour(etablissementLuIci(d, g), Horloge.maintenant());
}
function pgVenteForm(kind, d, g, D, M, r) {
  const Lb = LIBELLES_VENTE[kind], B = etatVente(M, kind), clients = M.clients.filter(c => !c.arch), cl = clients.find(c => c.id === B.cl);
  /* Pour un devis, aucune date passée ne se choisit dans le calendrier du champ (G8) ; une facture garde ses champs. */
  const jourMinimum = kind === 'devis' ? jourDeSaisieDuDevis(d, g) : null;
  const natures = naturesProposees(d, M, cl);
  if (!natures.includes(B.nat)) B.nat = 'vente_france';
  const N = NATURES_OP[B.nat], err = k => (B.err[k] ? `<span class="er" role="alert">${esc(B.err[k])}</span>` : '');
  const cle = Lb.cle;
  /* Section « Devis » / « Facture » */
  const credit = cl ? soldeCrediteur(M, cl.id) : 0;
  const champClient = `<div class="fi-fld" data-champ="client"><span class="lb" id="lb-client">Client<sup aria-hidden="true">*</sup></span>
    <div class="fi-in pv-sel${B.err.cl ? ' pv-err' : ''}"><button type="button" class="pv-choix" data-a="pvclpick" data-cle="${cle}" aria-haspopup="listbox" aria-labelledby="lb-client">${cl ? `<span>${esc(cl.nom)}</span>` : '<span class="ph">Sélectionnez une option</span>'}${hi('chevd', 20)}</button>
      ${peutCreerUnClient(D) ? `<button type="button" class="pv-sfx" data-a="pvclnew" data-cle="${cle}" title="Créer" aria-label="Créer">${hi('plus', 20)}</button>` : ''}
      <button type="button" class="pv-sfx" data-a="pvclcherche" data-cle="${cle}" title="Chercher un client" aria-label="Chercher un client">${hi('search', 20)}</button></div>
    ${credit > 0 ? `<span class="hp"><span class="pv-evid">Crédit disponible pour ce client : ${enEuros(credit)} (sera appliqué automatiquement).</span></span>` : ''}${err('cl')}</div>`;
  const delai = cl && cl.delai != null ? cl.delai : (M.params || {}).delai || 30;
  const second = kind === 'devis'
    ? fx.text('val', 'Valide jusqu’au', { type: 'date', val: B.val || '', min: jourMinimum, i: 'pvsync', after: err('val') })
    : fx.ph('Échéance', esc('Fixée à l’émission : date d’émission + ' + delai + ' jour' + (delai > 1 ? 's' : '')));
  const champNature = natures.length > 1 ? `<label class="fi-fld full">${fLab('Nature de l’opération', true)}<span class="fi-in"><select name="nat" data-c="pvnat" data-cle="${cle}" required>${natures.map(k => `<option value="${k}"${k === B.nat ? ' selected' : ''}>${esc(NATURES_OP[k].l)}</option>`).join('')}</select></span>${fHelp(esc(aideDeLaNature(B.nat)))}</label>` : '';
  const intra = B.nat === 'livraison_intracommunautaire';
  const dates = fx.text('dfin', kind === 'devis' ? 'Date prévue de la livraison ou de la prestation' : 'Date de la livraison ou de la prestation', { type: 'date', val: B.dfin || '', req: intra, min: jourMinimum, i: 'pvsync',
      help: kind === 'devis' ? 'Facultative : imprimée sur le devis, la facture tirée du devis la reprend. Pour une prestation de plusieurs jours, son dernier jour.' : 'Imprimée sur la facture quand elle n’est pas le jour de son émission ; obligatoire pour une livraison intracommunautaire. Pour une prestation de plusieurs jours, son dernier jour.', after: err('dfin') })
    + fx.text('ddeb', 'Premier jour de la prestation', { type: 'date', val: B.ddeb || '', min: jourMinimum, i: 'pvsync', help: 'Seulement pour une prestation de plusieurs jours : la date devient la période « du premier au dernier jour ».', after: err('ddeb') });
  let h = fiSec(Lb.titre, `<div class="fi-grid" style="--cols:2">${champClient}${second}${champNature}${dates}
    ${fx.ta('cond', 'Conditions de paiement', { val: B.cond || '', max: 1000, i: 'pvsync', help: INFORMATION_ACOMPTE })}${fx.ta('notes', 'Notes', { val: B.notes || '', i: 'pvsync' })}</div>`);
  /* Section « Livraison », pour une nature qui porte sur des biens */
  if (N.biens) {
    const v = B.liv;
    h += fiSec('Livraison', `<div class="fi-grid" style="--cols:2">${fx.text('liv_adr', 'Adresse', { val: v.adr || '', max: 255, full: 1, i: 'pvsync' })}${fx.text('liv_comp', 'Complément d’adresse', { val: v.comp || '', max: 255, full: 1, i: 'pvsync' })}
      ${fx.text('liv_cp', 'Code postal', { val: v.cp || '', max: 10, i: 'pvsync' })}${fx.text('liv_ville', 'Ville', { val: v.ville || '', max: 100, i: 'pvsync' })}
      ${fx.text('liv_pays', 'Pays', { val: v.pays || '', max: 2, req: 1, up: 1, i: 'pvsync', help: 'Code du pays à deux lettres : DE, US, GP...', after: err('liv_pays') })}
      ${intra ? fx.radio('liv_tr', 'Transport', TRANSPORT_PAR, { val: v.tr || '', req: 1 }) + err('liv_tr') : ''}</div>`, { d: 'Où partent les biens : la destination décide de l’exonération.' });
  }
  /* Section « Lignes » : douchette, lignes, deux boutons d'ajout, totaux */
  let lignes = '';
  if (aDesArticlesEtab(M)) lignes += `<label class="fi-fld">${fLab('Scanner ou taper une référence')}<span class="fi-in"><span class="pv-pfx">${hi('qr', 20)}</span><input name="douchette" type="text" placeholder="Code-barres ou référence exacte, puis Entrée" autocomplete="off" data-scan="${cle}"></span></label>`;
  lignes += `<ul class="pv-rep" data-repeteur="${cle}">${B.L.map((l, j) => itemDeLigne(kind, d, D, M, B, l, j, cle)).join('')}</ul>${err('lignes')}`;
  lignes += `<div class="pv-acts">${aDesArticlesEtab(M) ? fiBtn('Ajouter un produit', 'pvprod', { cle }, { c: 'gray', sz: 'sm' }) : ''}${M.services.some(s => s.actif && (s.pu != null || D.remise)) || peutCreerUnService(D) ? fiBtn('Ajouter un service', 'pvserv', { cle }, { c: 'gray', sz: 'sm' }) : ''}</div>`;
  lignes += fx.ph('Totaux', totauxEnTexte(B), { full: 1 });
  h += fiSec('Lignes', `<div class="pg-stack">${lignes}</div>`);
  const form = `<form data-f="pvcree" class="fi-form pg-stack" novalidate>${fx.hid('kind', kind)}${h}
    <div class="pg-btns">${fiBtn('Créer', '', {}, { submit: 1 })}${fiBtn('Créer & Ajouter un autre', 'pvautre', { kind }, { c: 'gray' })}${fiBtn('Annuler', 'go', { r: RM(Lb.liste) }, { c: 'gray' })}</div></form>`;
  return fiPage('Créer ' + Lb.modele, form, { bc: [[kind === 'devis' ? 'Devis' : 'Factures', JSON.parse(RM(Lb.liste))], ['Créer', null]] });
}
function totauxEnTexte(B) {
  const c = totauxVente(B), rangees = c.taux.length > 1 ? c.taux.map(T => 'À ' + tauxTxt(T.t) + ' : ' + enEuros(T.ht) + ' HT + ' + enEuros(T.tva) + ' de TVA = ' + enEuros(T.ttc) + ' TTC') : [];
  rangees.push('Total HT ' + enEuros(c.ht) + ' · TVA ' + enEuros(c.tva) + ' · Total TTC ' + enEuros(c.ttc));
  return rangees.map(esc).join('<br>');
}
/* un élément du Repeater : en-tête « Produit » ou « Service », puis les champs sur 9 colonnes */
function itemDeLigne(kind, d, D, M, B, l, j, cle) {
  const service = l.kind === 's', sans = sansTvaFrancaise(B.nat), franchise = franchiseDuEtab(d), q = { cle, j };
  const champ = (lab, html, span, help, cls = '', bulle = null, bcls = '') => `<div class="fi-fld pv-c${cls}" style="--span:${span}">${bulle ? fLab(lab.replace(/\*$/, ''), /\*$/.test(lab)).replace('<span class="lb">', '<span class="lb lb-b"><span class="lb-t">').replace(/<\/span>$/, '</span>' + bulleInfo(bulle, lab.replace(/\*$/, ''), bcls) + '</span>') : fLab(lab.replace(/\*$/, ''), /\*$/.test(lab))}${html}${fHelp(help)}</div>`;
  const nb = (name, val, o = {}) => `<span class="fi-in${o.dis ? ' dis' : ''}"><input type="number" name="${name}" value="${esc(val)}"${o.step ? ` step="${o.step}"` : ''}${o.min != null ? ` min="${o.min}"` : ''}${o.max != null ? ` max="${o.max}"` : ''}${o.dis ? ' disabled' : ''}${o.c ? ` data-c="${o.c}" data-cle="${cle}" data-j="${j}"` : ''}${o.lab ? ` aria-label="${esc(o.lab)}"` : ''}></span>`;
  let stock = null, stockDepasse = false;
  if (kind === 'devis' && !service) { const p = M.produits.find(x => x.id === l.k); if (p && p.suivi) stockDepasse = l.q > p.stock, stock = l.q <= p.stock ? 'Stock disponible : ' + p.stock + '.' : 'Stock disponible : ' + p.stock + '. La quantité dépasse le stock : le devis ne réserve rien, la facture le contrôlera.'; }
  let c = champ(service ? 'Service' : 'Produit', `<span class="fi-in dis"><input type="text" value="${esc(l.nom)}" disabled></span>`, service ? 5 : 4, service ? null : 'Référence : ' + esc(l.ref));
  c += champ('Quantite*', nb('q' + j, l.q, { min: 1, step: 1, c: 'pvq', lab: 'Quantite' }), 1, null, '', stock, stockDepasse ? 'wa' : '');
  if (!service) c += champ('PU HT', nb('puht' + j, enChamp(puHt(l)), { dis: 1 }), 1);
  const erPu = B.err['pu' + j] ? `<span class="er" role="alert">${esc(B.err['pu' + j])}</span>` : '';
  const puLab = service && sans ? 'Prix (sans TVA)*' : 'PU TTC*';
  c += champ(puLab, nb('pu' + j, l.pu == null ? '' : enChamp(l.pu), { min: 0, step: '0.01', dis: !D.remise, c: 'pvpu', lab: puLab.replace('*', '') }) + erPu, 1, null, '', D.remise ? null : (service ? 'Prix de référence du service. ' : 'Prix de la fiche du produit. ') + aideSansAutorisation('Un autre prix'));
  if (!(service && (franchise || sans))) {
    const aide = franchise ? 'TVA non applicable' : sans ? 'Sans TVA française : retirée du prix, aucune TVA facturée' : !service ? 'Taux de la fiche du produit : il se change sur la fiche.' : (D.remise ? null : 'Taux du prix de référence du service. ' + aideSansAutorisation('Un autre taux'));
    c += champ(service ? 'TVA %*' : 'TVA %', nb('t' + j, franchise ? '0' : tauxEnChamp(l.t), { min: 0, max: 100, step: '0.1', dis: !service || !D.remise, c: 'pvt', lab: 'TVA %' }), 1, null, '', aide);
  }
  c += champ('Remise %', nb('rem' + j, String(l.rem || 0), { min: 0, max: 100, step: '0.01', dis: !D.remise, c: 'pvrem', lab: 'Remise %' }), 1, null, '', D.remise ? null : aideSansAutorisation('Une remise'));
  return `<li class="pv-item" data-ligne="${j}" draggable="false"><div class="pv-item-h"><button type="button" class="pv-ic pv-drag" title="Déplacer" aria-label="Déplacer" data-glisse="${cle}" data-j="${j}">${hi('updown', 16)}</button><span class="pv-lab">${service ? 'Service' : 'Produit'}</span><span class="pv-sp"></span>
    <button type="button" class="pv-ic pv-del" title="Supprimer" aria-label="Supprimer" data-a="pvdel" data-cle="${cle}" data-j="${j}">${hi('trash', 16)}</button></div><div class="pv-grid">${c}</div></li>`;
}

/* ------------------------------------------------------------------ garder ce qui est tapé, comme l'état Livewire */
const kindDeCle = cle => (cle === 'devis:new' ? 'devis' : cle === 'caisse' ? 'caisse' : 'facture');
function lireLeFormulaireVente(B) {
  const f = document.querySelector('main form[data-f="pvcree"]'); if (!f) return;
  const v = n => (f.elements[n] ? f.elements[n].value : undefined);
  ['val', 'dfin', 'ddeb', 'cond', 'notes'].forEach(k => { if (v(k) !== undefined) B[k] = v(k); });
  [['liv_adr', 'adr'], ['liv_comp', 'comp'], ['liv_cp', 'cp'], ['liv_ville', 'ville'], ['liv_pays', 'pays']].forEach(([n, k]) => { if (v(n) !== undefined) B.liv[k] = v(n); });
  const tr = f.querySelector('input[name="liv_tr"]:checked'); if (tr) B.liv.tr = tr.value;
}
function avecLaVente(cle, fn) {
  const { M, d, g } = ctxEtab(), kind = kindDeCle(cle), B = etatVente(M, kind), D = droitsEtab(d, g);
  lireLeFormulaireVente(B);
  const r = fn(B, M, D, d, kind);
  if (r !== false) render();
  return r;
}
I.pvsync = ecrit('transition.md', el => { const f = el.form; if (!f) return; const kind = f.elements.kind ? f.elements.kind.value : 'devis'; const { M } = ctxEtab(); lireLeFormulaireVente(etatVente(M, kind)); });
CH.pvsync = I.pvsync;
/* le client change les natures proposées ; une livraison encore vide prend son adresse */
function ajusterLaNatureAuClient(B, M, d) {
  const cl = M.clients.find(c => c.id === B.cl);
  if (!naturesProposees(d, M, cl).includes(B.nat)) { const avant = B.nat; B.nat = 'vente_france'; convertirLesPrixDesServices(B, avant); }
  preremplirLaLivraison(B, cl);
}
function preremplirLaLivraison(B, cl) {
  if (!NATURES_OP[B.nat].biens || !cl) return;
  const v = B.liv; if (v.adr || v.cp || v.ville || v.pays) return;
  Object.assign(v, { adr: cl.adr || '', comp: '', cp: cl.cp || '', ville: cl.ville || '', pays: cl.pays || 'FR' });
}
/* la vente entre dans la TVA française ou en sort : le prix saisi de ses services se convertit */
function convertirLesPrixDesServices(B, avant) {
  const a = sansTvaFrancaise(avant), b = sansTvaFrancaise(B.nat); if (a === b) return;
  const S_ = B.L.filter(l => l.kind === 's'); if (!S_.length) return;
  S_.forEach(l => { l.pu = b ? puHt(l) : Math.round(l.pu * (100 + l.t) / 100); });
  fiNotify('Le prix des services est converti : ' + (b ? 'la vente sort de la TVA française, il est maintenant sans TVA.' : 'la vente entre dans la TVA française, il comprend maintenant la TVA.') + ' Vérifiez-le.', 'warning');
}
A.pvclset = ecrit('transition.md', ds => { closePop(); avecLaVente(ds.cle, (B, M, D, d) => { B.cl = ds.id || null; delete B.err.cl; ajusterLaNatureAuClient(B, M, d); if (B.kind === 'caisse') preselectionnerLeModePrefere(B, M); }); });
CH.pvnat = ecrit('transition.md', el => avecLaVente(el.dataset.cle, B => { const avant = B.nat; B.nat = el.value; convertirLesPrixDesServices(B, avant); const { M } = ctxEtab(); preremplirLaLivraison(B, M.clients.find(c => c.id === B.cl)); }));

/* le menu du client : recherche dans la liste, comme un Select searchable de Filament */
A.pvclpick = ecrit('transition.md', (ds, el) => {
  const { M } = ctxEtab(), L = M.clients.filter(c => !c.arch).sort((a, b) => a.nom.localeCompare(b.nom));
  openPop(`<div class="pv-pop"><div class="fi-in"><input type="search" placeholder="Commencer à taper pour rechercher…" data-i="pvclq" aria-label="Rechercher un client" autocomplete="off"></div><div class="pv-pop-l" role="listbox">${ds.cle === 'caisse' ? `<button type="button" role="option" data-a="pvclset" data-cle="caisse" data-id="" data-n="client comptoir">Client comptoir</button>` : ''}${L.map(c => `<button type="button" role="option" data-a="pvclset" data-cle="${ds.cle}" data-id="${c.id}" data-n="${esc(pnorm([c.nom, c.siren, c.ville].filter(Boolean).join(' ')))}">${esc(c.nom)}</button>`).join('')}<p class="pv-vide" hidden>Aucun résultat</p></div></div>`, el.closest('.pv-sel'), 'pv-popw');
  setTimeout(() => { const i = document.querySelector('#pop input[data-i="pvclq"]'); if (i) i.focus(); }, 20);
});
I.pvclq = affichage(el => { const q = pnorm(el.value.trim()); let n = 0; document.querySelectorAll('#pop [data-a="pvclset"]').forEach(b => { const ok = !q || b.dataset.n.includes(q); b.hidden = !ok; if (ok) n++; }); const v = document.querySelector('#pop .pv-vide'); if (v) v.hidden = n > 0; });

/* « Nouveau client » : ClientResource::creationRapideSchema() */
function champsCreationRapide(v = {}) {
  const pro = v.type === 'pro', fr = !v.pays || v.pays.toUpperCase() === 'FR';
  let h = fx.text('nom', 'Nom', { req: 1, max: 150, val: v.nom, full: 1 });
  h += fx.radio('type', 'Type de client', [['part', 'Particulier'], ['pro', 'Professionnel']], { val: pro ? 'pro' : 'part', req: 1, c: 'pvcltype' });
  if (pro) {
    h += fx.text('pays', 'Pays', { req: 1, max: 2, up: 1, val: v.pays || 'FR', help: 'Code du pays à deux lettres : FR, BE, CH...', c: 'pvcltype' });
    h += fx.tg('fr', 'Établi en France', { on: fr || v.fr, help: fr ? 'Son adresse est en France : il y est établi, et son SIREN l’identifie.' : 'Cochez pour une entreprise étrangère qui a un établissement en France : son SIREN remplace alors son n° de TVA ou un autre identifiant.' }).replace('<input', fr ? '<input disabled' : '<input');
    h += fx.text('siren', 'SIREN', { max: 9, mode: 'numeric', val: v.siren }) + fx.text('siret', 'SIRET', { max: 14, mode: 'numeric', val: v.siret }) + fx.text('numtva', 'N° TVA intracommunautaire', { max: 20, val: v.numtva });
    if (!fr) h += fx.text('autreid', 'Autre identifiant (entreprise étrangère)', { max: 50, val: v.autreid });
    h += fx.text('adr', 'Adresse', { max: 255, full: 1, val: v.adr }) + fx.text('comp', 'Complément d’adresse', { max: 255, full: 1, val: v.comp }) + fx.text('cp', 'Code postal', { max: 10, val: v.cp }) + fx.text('ville', 'Ville', { max: 100, val: v.ville });
  }
  h += fx.text('tel', 'Telephone', { type: 'tel', max: 30, val: v.tel }) + fx.text('email', 'Email', { type: 'email', max: 150, val: v.email });
  return `<div class="fi-grid" style="--cols:2">${h}</div>`;
}
A.pvclnew = ecrit('transition.md', ds => { const { d, g } = ctxEtab(); if (!peutCreerUnClient(droitsEtab(d, g))) return fiRefuse('Créer un client demande l’autorisation « Clients : créer ».'); fiModal({ f: 'pvclnew', h: 'Nouveau client', w: 'w3', submit: 'Créer', hid: { cle: ds.cle }, body: champsCreationRapide({}) }); });
CH.pvcltype = affichage(el => { const f = el.form, v = {}; ['nom', 'pays', 'siren', 'siret', 'numtva', 'autreid', 'adr', 'comp', 'cp', 'ville', 'tel', 'email'].forEach(k => { if (f.elements[k]) v[k] = f.elements[k].value; }); const t = f.querySelector('input[name="type"]:checked'); v.type = t ? t.value : 'part'; const body = f.querySelector('.fi-grid'); if (body) body.outerHTML = champsCreationRapide(v); });
F.pvclnew = ecrit('transition.md', f => {
  const { M } = ctxEtab(), nom = fval(f, 'nom'), type = fval(f, 'type') || 'part', pays = (fval(f, 'pays') || 'FR').toUpperCase(), siren = fval(f, 'siren').replace(/\s/g, ''), siret = fval(f, 'siret').replace(/\s/g, ''), email = fval(f, 'email').toLowerCase();
  if (!nom) return fiRefuse('Le champ nom est obligatoire.');
  if (type === 'pro') {
    if (!/^[A-Za-z]{2}$/.test(pays)) return fiRefuse('Le code du pays compte deux lettres : FR, BE, CH...');
    if (siren && !/^\d{9}$/.test(siren)) return fiRefuse('Le SIREN compte 9 chiffres, sans espace.');
    if (siret && !/^\d{14}$/.test(siret)) return fiRefuse('Le SIRET compte 14 chiffres, sans espace.');
    if (siren && siret && !siret.startsWith(siren)) return fiRefuse('Le SIRET commence par les 9 chiffres du SIREN.');
    if ((pays === 'FR' || f.get('fr')) && !siren && !siret) return fiRefuse('Le SIREN (ou le SIRET) est obligatoire pour un client professionnel établi en France.');
  }
  if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return fiRefuse('Cette adresse e-mail n’est pas valide.');
  const c = { id: 'cl' + uid('n'), nom, type, siren: siren || (siret ? siret.slice(0, 9) : null), siret: siret || null, numtva: fval(f, 'numtva'), email, tel: fval(f, 'tel'), adr: fval(f, 'adr'), cp: fval(f, 'cp'), ville: fval(f, 'ville'), pays: type === 'pro' ? pays : 'FR', delai: null, mode: 'carte_bancaire', cree: TODAY, arch: false, fr: true };
  M.clients.push(c); closeModal();
  avecLaVente(fval(f, 'cle'), (B, M_, D, d) => { B.cl = c.id; delete B.err.cl; ajusterLaNatureAuClient(B, M_, d); });
});

/* « Chercher un client » : SelecteurDeClients, sur tout l'écran */
let rechercheClients = '';
function tableauDesClients(cle) {
  const { M, d, g } = ctxEtab(), D = droitsEtab(d, g), q = pnorm(rechercheClients.trim());
  const L = M.clients.filter(c => !c.arch && (!q || pnorm([c.nom, c.siren, c.siret, c.numtva, c.email, c.tel, c.ville].filter(Boolean).join(' ')).includes(q))).sort((a, b) => a.nom.localeCompare(b.nom));
  const dernier = c => { const x = M.docs.filter(y => y.cl === c.id && y.st !== 'brouillon').map(y => y.at).sort().pop(); return x ? fd(x) : '—'; };
  return `<div class="pg-tw pv-sel-t"><table class="pg-t"><thead><tr><th>Nom</th><th>Type</th><th>SIREN ou SIRET</th><th>N° de TVA</th><th>E-mail</th><th>Téléphone</th><th>Ville</th><th class="r">Crédit d’avoir</th><th>Dernier achat</th></tr></thead><tbody>${cle === 'caisse' ? `<tr class="pv-rang" data-a="pvclset2" data-cle="caisse" data-id="" tabindex="0"><td><b>Client comptoir</b></td><td colspan="8" class="pg-gris">Vente anonyme : le client par défaut de la caisse</td></tr>` : ''}${L.length ? L.map(c => `<tr class="pv-rang" data-a="pvclset2" data-cle="${cle}" data-id="${c.id}" tabindex="0"><td><b>${esc(c.nom)}</b></td><td>${fiBadge(c.type === 'pro' ? 'Professionnel' : 'Particulier', c.type === 'pro' ? 'info' : 'gray')}</td><td>${esc(c.siret || c.siren || '—')}</td><td>${esc(c.numtva || '—')}</td><td>${esc(c.email || '—')}</td><td>${esc(c.tel || '—')}</td><td>${esc(c.ville || '—')}</td><td class="r">${enEuros(soldeCrediteur(M, c.id))}</td><td>${dernier(c)}</td></tr>`).join('') : `<tr><td colspan="9" class="pv-vide-t">Aucun client ne correspond.</td></tr>`}</tbody></table></div>`;
}
A.pvclcherche = ecrit('transition.md', ds => {
  rechercheClients = '';
  fiModal({ h: 'Chercher un client', w: 'pv-plein', d: 'Cliquez sur le client de la vente.', body: `<div class="pv-fenetre"><div class="pv-tb"><div class="fi-in pv-srch">${hi('search', 20)}<input type="search" placeholder="Nom, SIREN, n° de TVA, e-mail, téléphone, ville..." data-i="pvclq2" data-cle="${ds.cle}" aria-label="Rechercher"></div></div><div class="pv-defile" id="pv-clients">${tableauDesClients(ds.cle)}</div></div>`, foot: `<button type="button" class="fi-btn gray" data-a="mclose">Fermer</button>` });
});
I.pvclq2 = ecrit('transition.md', el => { rechercheClients = el.value; const box = document.getElementById('pv-clients'); if (box) box.innerHTML = tableauDesClients(el.dataset.cle); });
A.pvclset2 = ecrit('transition.md', ds => { closeModal(); A.pvclset(ds); });

/* ------------------------------------------------------------------ les gestes d'une ligne */
const surLaLigne = fn => el => avecLaVente(el.dataset.cle, (B, M, D) => { const l = B.L[+el.dataset.j]; if (!l) return false; return fn(l, el, B, M, D); });
CH.pvq = ecrit('transition.md', surLaLigne((l, el, B, M, D) => {
  const q = Math.round(lireNombre(el.value) || 0);
  if (q < 1) { fiRefuse('Le champ quantite doit être supérieur ou égal à 1.'); return; }
  if ((l.rem || (l.kind === 'p' && l.pu !== (M.produits.find(p => p.id === l.k) || {}).pu)) && !D.remise) { fiRefuse('« ' + l.nom + ' » a une remise sur sa ligne : demandez à un responsable de changer sa quantité.'); return; }
  l.q = q;
}));
CH.pvpu = ecrit('transition.md', surLaLigne((l, el, B, M, D) => { if (!D.remise) return false; const v = lireNombre(el.value); if (v == null || v < 0) { fiRefuse('Le champ PU TTC doit être supérieur ou égal à 0.'); return; } l.pu = Math.round(v * 100); reunirLesLignesIdentiques(B, l); }));
CH.pvt = ecrit('transition.md', surLaLigne((l, el, B, M, D) => { if (!D.remise || l.kind !== 's') return false; const v = lireNombre(el.value); if (v == null || v < 0 || v > 100) { fiRefuse('Le champ TVA % doit être compris entre 0 et 100.'); return; } l.t = v; reunirLesLignesIdentiques(B, l); }));
CH.pvrem = ecrit('transition.md', surLaLigne((l, el, B, M, D) => { if (!D.remise) return false; const v = lireNombre(el.value); if (v == null || v < 0 || v > 100) { fiRefuse('Le champ remise % doit être compris entre 0 et 100.'); return; } l.rem = v; if (l.kind === 's') reunirLesLignesIdentiques(B, l); }));
/* deux lignes du même service au même prix et au même taux se réunissent */
function reunirLesLignesIdentiques(B, l) {
  if (l.kind !== 's') return;
  const j = B.L.findIndex(x => x !== l && x.kind === 's' && x.k === l.k && x.pu === l.pu && x.t === l.t && (x.rem || 0) === (l.rem || 0));
  if (j < 0) return;
  B.L[j].q += l.q; B.L.splice(B.L.indexOf(l), 1);
  fiNotify('Déjà sur une ligne : « ' + l.nom + ' » (' + B.L[j > B.L.length - 1 ? B.L.length - 1 : j].q + '), sa quantité a augmenté.');
}
A.pvdel = ecrit('transition.md', ds => avecLaVente(ds.cle, B => { B.L.splice(+ds.j, 1); }));
A.pvmove = ecrit('transition.md', ds => avecLaVente(ds.cle, B => { const j = +ds.j, k = j + +ds.s; if (k < 0 || k >= B.L.length) return false; [B.L[j], B.L[k]] = [B.L[k], B.L[j]]; }));
/* glisser une ligne par sa poignée, comme le Repeater : le dépôt déplace la ligne par A.pvglisse, marqué comme A.pvmove */
A.pvglisse = ecrit('transition.md', ds => avecLaVente(ds.cle, B => { const de = +ds.de, vers = +ds.vers; const [x] = B.L.splice(de, 1); B.L.splice(vers, 0, x); }));
ecouter(document, 'pointerdown', affichage(e => {
  const h = e.target.closest && e.target.closest('[data-glisse]'); if (!h) return;
  const li = h.closest('.pv-item'); if (li) li.draggable = true;
}));
ecouter(document, 'dragstart', affichage(e => { const li = e.target.closest && e.target.closest('.pv-item'); if (!li) return; e.dataTransfer.effectAllowed = 'move'; e.dataTransfer.setData('text/plain', li.dataset.ligne); li.classList.add('pv-glisse'); }));
ecouter(document, 'dragover', affichage(e => { if (e.target.closest && e.target.closest('.pv-item')) e.preventDefault(); }));
ecouter(document, 'drop', aiguillage(e => {
  const li = e.target.closest && e.target.closest('.pv-item'); if (!li) return; e.preventDefault();
  const de = +e.dataTransfer.getData('text/plain'), vers = +li.dataset.ligne, cle = li.closest('[data-repeteur]').dataset.repeteur;
  if (de === vers || isNaN(de)) return;
  A.pvglisse({ cle, de: String(de), vers: String(vers) });
}));
ecouter(document, 'dragend', affichage(e => { const li = e.target.closest && e.target.closest('.pv-item'); if (li) { li.draggable = false; li.classList.remove('pv-glisse'); } }));

/* ajouter des produits à la vente : un produit n'a qu'une ligne, choisi de nouveau, sa quantité augmente */
function ajouterLesProduits(B, M, D, choisis) {
  const completees = [];
  for (const [id, n] of choisis) {
    const p = M.produits.find(x => x.id === id); if (!p) continue;
    const ro = refusObjet(p, B, n); if (ro) { fiRefuse(ro); return false; }
    if (p.suivi && p.stock <= 0 && !vendSansStock(D) && B.kind !== 'devis') { fiRefuse('« ' + p.nom + ' » est épuisé : seule une personne autorisée à vendre sans stock peut le vendre.'); return false; }
    const l = B.L.find(x => x.kind === 'p' && x.k === id);
    if (!l) { B.L.push(Object.assign(ligneDuProduitVente(p), { q: n })); continue; }
    if ((l.rem || l.pu !== p.pu) && !D.remise) { fiRefuse(l.rem ? '« ' + l.nom + ' » a une remise sur sa ligne : demandez à un responsable de changer sa quantité.' : '« ' + l.nom + ' » est sur sa ligne au prix enregistré sur ce brouillon, différent de celui de sa fiche : demandez à un responsable de changer sa quantité.'); return false; }
    l.q += n; completees.push('« ' + l.nom + ' » (' + l.q + ')');
  }
  if (completees.length) fiNotify(completees.length === 1 ? 'Déjà sur une ligne : ' + completees[0] + ', sa quantité a augmenté.' : 'Déjà sur une ligne, leur quantité a augmenté : ' + completees.join(', ') + '.');
  return true;
}
/* la douchette : Entrée ajoute le produit du code-barres ou de la référence exacte (A.pvscan), sans valider la page */
A.pvscan = ecrit('transition.md', (ds, el) => {
  const code = el.value.trim(); if (!code) return;
  const { M } = ctxEtab(), L = M.produits.filter(p => !p.arch && ((p.cb && p.cb === code) || p.ref.toUpperCase() === code.toUpperCase()));
  if (L.length !== 1) { fiNotify(L.length ? 'Plusieurs produits ont le code « ' + esc(code) + ' » : choisissez le bon dans le tableau des produits.' : 'Aucun produit de l’établissement n’a le code-barres ni la référence « ' + esc(code) + ' ».', 'warning'); return; }
  avecLaVente(ds.scan, (B, M_, D, d, kind) => { B.kind = kind; return ajouterLesProduits(B, M_, D, [[L[0].id, 1]]) ? undefined : false; });
  setTimeout(() => { const i = document.querySelector('main input[data-scan]'); if (i) { i.value = ''; i.focus(); } }, 0);
});
ecouter(document, 'keydown', aiguillage(e => {
  const el = e.target; if (e.key !== 'Enter' || !el || !el.dataset || el.dataset.scan == null) return;
  e.preventDefault(); e.stopPropagation();
  A.pvscan(el.dataset, el);
}), true);

/* ------------------------------------------------------------------ « Ajouter un produit » : la fenêtre « Ajouter des produits » (SelecteurDeProduits)
   Au modèle proposé sur la toile : le tableau des produits à gauche (recherche, tri, filtres en pastilles,
   colonnes au choix), « Votre sélection » à droite (une carte par produit, sa quantité en − / +, son total),
   les totaux et « Ajouter les N produits » en bas. Mêmes règles que PILIQI : chaque clic sur une rangée en
   ajoute un ; un produit épuisé ne se choisit que par une personne autorisée à vendre sans stock (sauf sur un
   devis, qui ne réserve rien) ; un produit déjà sur une ligne en augmente la quantité. */
let selection = null;
const COLONNES_DU_SELECTEUR = [['stock', 'Stock restant'], ['ht', 'PV HT'], ['ttc', 'PV TTC'], ['tva', 'TVA'], ['benef', 'Bénéfice HT']];
const voitLaMarge = D => !!(D && (D.prop || D.resp || D.admin));
function colonnesVues(D) {
  S.pvCols = S.pvCols || {};
  return COLONNES_DU_SELECTEUR.filter(([k]) => S.pvCols[k] !== false && (k !== 'benef' || voitLaMarge(D))).map(([k]) => k);
}
function produitsDeLaSelection(M) {
  const q = pnorm(selection.q.trim());
  const L = M.produits.filter(p => !p.arch && !(p.occ && p.stock <= 0) && (!q || pnorm(p.nom + ' ' + p.ref + ' ' + (p.cb || '')).includes(q)) && (!selection.enStock || !p.suivi || p.stock > 0) && (!selection.horsStock || (p.suivi && p.stock <= 0)));
  return selection.tri === 'recents' ? L.slice().sort((a, b) => (b.cree || '').localeCompare(a.cree || '') || b.id.localeCompare(a.id)) : L.slice().sort((a, b) => a.nom.localeCompare(b.nom));
}
function pastilleDuStock(p) {
  if (!p.suivi) return '<span class="pv-pill n" title="Stock non suivi">—</span>';
  const seuil = p.seuil != null ? p.seuil : 3, bas = p.stock <= seuil;
  const note = p.stock < 0 ? 'À régulariser' : p.stock === 0 ? 'Épuisé' : bas ? 'À réapprovisionner' : '';
  return `<span class="pv-pill ${bas ? 'da' : 'ok'}">${p.stock}</span>${note ? `<small class="blk pv-rouge">${note}</small>` : ''}`;
}
function tableauDesProduits() {
  const { M, d, g } = ctxEtab(), D = droitsEtab(d, g), vSS = vendSansStock(D), C = colonnesVues(D);
  const L = produitsDeLaSelection(M), vus = L.slice(0, selection.n), epuise = p => p.suivi && p.stock <= 0 && !vSS && selection.kind !== 'devis';
  const th = { stock: '<th class="r">Stock restant</th>', ht: '<th class="r">PV HT</th>', ttc: '<th class="r">PV TTC</th>', tva: '<th class="r">TVA</th>', benef: '<th class="r">Bénéfice HT</th>' };
  const td = {
    stock: p => `<td class="r">${pastilleDuStock(p)}</td>`,
    ht: p => (p.pu == null ? '<td class="r pv-gris">Prix à fixer</td>' : `<td class="r">${enEuros(puHt(p))}</td>`),
    ttc: p => (p.pu == null ? '<td class="r pv-gris">Prix à fixer</td>' : `<td class="r">${enEuros(p.pu)}</td>`),
    tva: p => `<td class="r">${p.occ && p.occ.reg === 'marge' ? 'Marge' : tauxTxt(p.t)}</td>`,
    benef: p => { if (p.pu == null) return '<td class="r">—</td>'; const b = puHt(p) - (p.cmup || 0); return `<td class="r ${b >= 0 ? 'pv-vert' : 'pv-rouge'}">${enEuros(b)}</td>`; },
  };
  const lignes = vus.map(p => {
    const n = selection.ch[p.id];
    return `<tr class="pv-rang${n ? ' pv-choisi' : ''}${epuise(p) ? ' pv-gris' : ''}" data-a="pvpadd" data-id="${p.id}" tabindex="0" aria-label="${esc(p.nom)}${n ? ', choisi ' + n + ' fois' : ''}"><td class="pv-coche">${n ? `<span class="pv-x-q">${hi('checkc', 18)}× ${n}</span>` : ''}</td><td class="mono pv-ref">${esc(p.ref)}</td><td class="pv-nom">${esc(p.nom)}${epuise(p) ? '<small class="blk pg-gris">Épuisé : seule une personne autorisée à vendre sans stock le vend</small>' : ''}</td>${C.map(k => td[k](p)).join('')}</tr>`;
  }).join('');
  return `<table class="pg-t pv-t"><thead><tr><th class="pv-coche"><span class="sr">Choisi</span></th><th>Référence</th><th>Nom</th>${C.map(k => th[k]).join('')}</tr></thead><tbody>${lignes || `<tr><td colspan="${3 + C.length}" class="pv-vide-t">Aucun produit ne correspond.</td></tr>`}</tbody></table>${L.length > selection.n ? `<div class="pv-plus">${fiBtn('Voir 50 de plus', 'pvpplus', {}, { c: 'gray', sz: 'sm' })}</div>` : ''}`;
}
/* « Votre sélection » : une carte par produit choisi, puis les totaux et le bouton qui les ajoute */
function basDeLaSelection() {
  const { M } = ctxEtab(), ids = Object.keys(selection.ch), L = ids.map(id => Object.assign(ligneDuProduitVente(M.produits.find(p => p.id === id)), { q: selection.ch[id] }));
  const B = etatVente(M, selection.kind), avec = lignes => totauxVente(Object.assign({}, B, { L: lignes })), c = avec(L), n = ids.length;
  const cartes = n ? `<ul class="pv-sel-l">${L.map(l => `<li class="pv-sel-c"><div class="pv-sel-h"><div><b>${esc(l.nom)}</b><span class="mono">${esc(l.ref)}</span></div><button type="button" class="pv-ic" aria-label="Retirer ${esc(l.nom)}" data-a="pvpx" data-id="${l.k}">${hi('x', 18)}</button></div>
      <div class="pv-sel-b"><span class="pv-step"><button type="button" data-a="pvpn" data-id="${l.k}" data-n="-1" aria-label="Un ${esc(l.nom)} de moins"${l.q <= 1 ? ' disabled' : ''}>−</button><input type="number" min="1" step="1" value="${l.q}" aria-label="Quantité de ${esc(l.nom)}" data-c="pvpq" data-id="${l.k}"><button type="button" data-a="pvpn" data-id="${l.k}" data-n="1" aria-label="Un ${esc(l.nom)} de plus">+</button></span><b>${enEuros(avec([l]).ttc)}</b></div></li>`).join('')}</ul>`
    : `<div class="pv-sel-vide">${hi('cube', 28)}<p>Aucun produit sélectionné</p><small>Cliquez sur une rangée du tableau : chaque clic en ajoute un.</small></div>`;
  return `<div class="pv-sel-hd"><h3>Votre sélection</h3><span class="pv-sel-n">${plur(n, 'produit', 'produits')}</span></div>${cartes}
    <div class="pv-resume"><div class="pv-tl"><span>Total HT</span><span>${enEuros(c.ht)}</span></div><div class="pv-tt"><b>Total TTC</b><b>${enEuros(c.ttc)}</b></div>
      ${fiBtn(n <= 1 ? 'Ajouter le produit' : 'Ajouter les ' + n + ' produits', 'pvpok', {}, { c: 'pv-ok', dis: n === 0 })}<button type="button" class="fi-btn gray pv-fermer" data-a="mclose">Fermer</button></div>`;
}
function majSelection(tout) {
  const t = document.getElementById('pv-produits'), b = document.getElementById('pv-choisis');
  if (t && tout !== false) t.innerHTML = tableauDesProduits();
  if (b) b.innerHTML = basDeLaSelection();
  const { M } = ctxEtab(), nb = document.getElementById('pv-nb'); if (nb) nb.textContent = plur(produitsDeLaSelection(M).length, 'produit', 'produits');
  document.querySelectorAll('#modal [data-a="pvpst"]').forEach(x => x.setAttribute('aria-pressed', String(!!selection.enStock)));
  document.querySelectorAll('#modal [data-a="pvphs"]').forEach(x => x.setAttribute('aria-pressed', String(!!selection.horsStock)));
}
function casesDesColonnes(D) {
  const vues = colonnesVues(D);
  return COLONNES_DU_SELECTEUR.filter(([k]) => k !== 'benef' || voitLaMarge(D)).map(([k, lab]) => `<label class="fi-chk n"><input type="checkbox" data-c="pvpcol" data-k="${k}"${vues.includes(k) ? ' checked' : ''}><span>${lab}</span></label>`).join('');
}
A.pvprod = ecrit('transition.md', ds => {
  const kind = kindDeCle(ds.cle), { M, d, g } = ctxEtab(), D = droitsEtab(d, g); lireLeFormulaireVente(etatVente(M, kind));
  selection = { cle: ds.cle, kind, ch: {}, q: '', tri: 'nom', n: 50, enStock: false, horsStock: false };
  fiModal({ h: 'Ajouter des produits', w: 'pv-plein pv-prodw', d: 'Cliquez sur les produits à ajouter : chaque clic en ajoute un de plus. Réglez leurs quantités à droite, puis ajoutez-les tous d’un coup ; un produit déjà sur une ligne en augmente la quantité.',
    body: `<div class="pv-fen2"><div class="pv-gauche">
      <div class="pv-barre"><label class="fi-in pv-srch2">${hi('search', 18)}<input type="search" placeholder="Nom, référence ou code-barres" data-i="pvpq" aria-label="Rechercher" autocomplete="off"></label>
        <label class="pv-tri2">Trier<span class="fi-in"><select data-c="pvptri" aria-label="Trier"><option value="nom">Par nom</option><option value="recents">Plus récents d’abord</option></select></span></label>
        <button type="button" class="fi-btn gray" data-a="pvpfilt" aria-expanded="true" aria-controls="pv-filtres">${hi('funnel', 16)}Filtres</button>
        <button type="button" class="fi-btn gray" data-a="pvpcols" aria-expanded="false" aria-controls="pv-cols">Colonnes</button></div>
      <div class="pv-cols" id="pv-cols" hidden><span class="pg-gris">Colonnes affichées</span>${casesDesColonnes(D)}</div>
      <div class="pv-puces" id="pv-filtres"><button type="button" class="pv-puce" data-a="pvpst" aria-pressed="false">En stock seulement</button>${vendSansStock(D) ? '<button type="button" class="pv-puce" data-a="pvphs" aria-pressed="false">Hors stock seulement</button>' : ''}<span class="pv-nb" id="pv-nb">${plur(produitsDeLaSelection(M).length, 'produit', 'produits')}</span></div>
      <div class="pv-defile" id="pv-produits">${tableauDesProduits()}</div></div>
      <aside class="pv-droite" id="pv-choisis" aria-label="Votre sélection">${basDeLaSelection()}</aside></div>`,
    foot: '' });
  setTimeout(() => { const i = document.querySelector('#modal input[data-i="pvpq"]'); if (i) i.focus(); }, 30);
});
A.pvpadd = ecrit('transition.md', ds => { if (!selection) return; const { M, d, g } = ctxEtab(), p = M.produits.find(x => x.id === ds.id), D = droitsEtab(d, g); if (p.occ) { const ro = refusObjet(p, { L: [] }, (selection.ch[ds.id] || 0) + 1); if (ro) return fiRefuse(ro); } if (p.suivi && p.stock <= 0 && !vendSansStock(D) && selection.kind !== 'devis') return fiRefuse('« ' + p.nom + ' » est épuisé : seule une personne autorisée à vendre sans stock peut le vendre.'); selection.ch[ds.id] = (selection.ch[ds.id] || 0) + 1; majSelection(); });
A.pvpx = ecrit('transition.md', ds => { delete selection.ch[ds.id]; majSelection(); });
A.pvpn = ecrit('transition.md', ds => {
  const n = (selection.ch[ds.id] || 0) + +ds.n; if (n < 1) return;
  selection.ch[ds.id] = n; majSelection();
  const b = document.querySelector(`#pv-choisis [data-a="pvpn"][data-id="${ds.id}"][data-n="${ds.n}"]`); if (b && !b.disabled) b.focus();
});
CH.pvpq = ecrit('transition.md', el => { const n = Math.round(lireNombre(el.value) || 0); if (n < 1) delete selection.ch[el.dataset.id]; else selection.ch[el.dataset.id] = n; majSelection(); });
I.pvpq = ecrit('transition.md', el => { selection.q = el.value; majSelection(); });
CH.pvptri = ecrit('transition.md', el => { selection.tri = el.value; majSelection(); });
A.pvpfilt = affichage((ds, el) => { const f = document.getElementById('pv-filtres'); if (!f) return; f.hidden = !f.hidden; el.setAttribute('aria-expanded', String(!f.hidden)); });
A.pvpcols = affichage((ds, el) => { const f = document.getElementById('pv-cols'); if (!f) return; f.hidden = !f.hidden; el.setAttribute('aria-expanded', String(!f.hidden)); });
CH.pvpcol = ecrit('transition.md', el => { S.pvCols = S.pvCols || {}; S.pvCols[el.dataset.k] = el.checked; majSelection(); });
A.pvpst = ecrit('transition.md', () => { selection.enStock = !selection.enStock; if (selection.enStock) selection.horsStock = false; majSelection(); });
A.pvphs = ecrit('transition.md', () => { selection.horsStock = !selection.horsStock; if (selection.horsStock) selection.enStock = false; majSelection(); });
A.pvpplus = ecrit('transition.md', () => { selection.n += 50; majSelection(); });
A.pvpok = ecrit('transition.md', () => {
  const ids = Object.keys(selection.ch); if (!ids.length) return;
  const s = selection, ok = avecLaVente(s.cle, (B, M, D, d, kind) => { B.kind = kind; delete B.err.lignes; return ajouterLesProduits(B, M, D, ids.map(id => [id, s.ch[id]])) ? undefined : false; });
  if (ok !== false) { closeModal(); render(); }
});

/* ------------------------------------------------------------------ « Ajouter un service » */
function listeDesServices(q, coches) {
  const { M, d, g } = ctxEtab(), D = droitsEtab(d, g), n = pnorm((q || '').trim());
  return M.services.filter(s => s.actif && (s.pu != null || D.remise) && (!n || pnorm(s.nom).includes(n) || coches.includes(s.id))).sort((a, b) => a.nom.localeCompare(b.nom));
}
function corpsDuService(q, coches, nouveau) {
  const { M, d, g } = ctxEtab(), D = droitsEtab(d, g), vendables = M.services.some(s => s.actif && (s.pu != null || D.remise)), L = listeDesServices(q, coches);
  let h = '';
  if (vendables) h += fx.text('recherche', 'Rechercher un service', { ph: 'Ex. : ecran', val: q, i: 'pvsq' });
  if (vendables) h += `<fieldset class="fi-fld full" style="border:0;padding:0;margin:0"><legend class="lb" style="font-size:14px;font-weight:500;line-height:24px;margin-bottom:8px">Services de l’établissement${peutCreerUnService(D) ? '' : '<sup style="color:var(--da600)">*</sup>'}</legend><div class="fi-cbl pv-choix-l" id="pv-services">${L.map(s => `<label class="fi-chk n${coches.includes(s.id) ? ' pv-coche-on' : ''}"><input type="checkbox" name="services" value="${s.id}"${coches.includes(s.id) ? ' checked' : ''} data-c="pvscoche"><span>${esc(s.nom)}</span></label>`).join('')}</div>${rechercheTapee(q) && !L.length ? '<p class="pg-gris">Aucun service ne correspond.</p>' : ''}${D.remise ? '' : '<span class="hp">Les services dont le prix n’est pas fixé ne sont pas proposés : demandez à un responsable.</span>'}</fieldset>`;
  if (peutCreerUnService(D)) {
    h += fx.text('nouveau', vendables ? 'Le service n’est pas dans la liste ?' : 'Nom du service', { ph: 'Ex. : Remplacement écran', max: 255, val: nouveau, req: !vendables, help: 'Il sera ajouté à la liste : la prochaine fois, il suffira de le cocher.', c: 'pvsnouv' });
    if (D.remise && nouveau) h += fx.text('prix_ttc', 'Prix de référence TTC', { mode: 'decimal', help: 'Le prix que prend une ligne de ce service. Vide : seul un membre autorisé à fixer les prix vend ce service, au prix qu’il saisit.' }).replace('<input', '<span class="pv-pfx">€</span><input') + fx.text('taux_tva', 'TVA % du prix de référence', { mode: 'decimal', val: String(tauxDuTerritoire(etabFiche(d, g).terr, false)) });
  }
  return `<div class="pg-stack" id="pv-serv-corps">${h}</div>`;
}
const rechercheTapee = q => !!(q && q.trim());
function etatDuService(f) { return { q: f.elements.recherche ? f.elements.recherche.value : '', coches: [...f.querySelectorAll('input[name="services"]:checked')].map(x => x.value), nouveau: f.elements.nouveau ? f.elements.nouveau.value : '' }; }
A.pvserv = ecrit('transition.md', ds => {
  const kind = kindDeCle(ds.cle), { M } = ctxEtab(); lireLeFormulaireVente(etatVente(M, kind));
  fiModal({ f: 'pvserv', h: 'Ajouter un service', w: 'lg', submit: 'Ajouter', hid: { cle: ds.cle }, d: 'Cochez les services réalisés : chacun devient une ligne, ou ajoute 1 à la quantité de sa ligne s’il y est déjà. Un service dont le prix n’est pas fixé arrive toujours sur une nouvelle ligne, où vous saisissez son prix ; saisi au prix d’une autre ligne de ce service, il la rejoint.', body: corpsDuService('', [], '') });
});
I.pvsq = ecrit('transition.md', el => { const f = el.form, e = etatDuService(f), box = document.getElementById('pv-services'); if (!box) return; const L = listeDesServices(e.q, e.coches); box.innerHTML = L.map(s => `<label class="fi-chk n${e.coches.includes(s.id) ? ' pv-coche-on' : ''}"><input type="checkbox" name="services" value="${s.id}"${e.coches.includes(s.id) ? ' checked' : ''} data-c="pvscoche"><span>${esc(s.nom)}</span></label>`).join('') || '<p class="pg-gris">Aucun service ne correspond.</p>'; });
CH.pvscoche = affichage(el => { const lab = el.closest('label'); if (lab) lab.classList.toggle('pv-coche-on', el.checked); });
CH.pvsnouv = ecrit('transition.md', el => { const f = el.form, e = etatDuService(f), box = document.getElementById('pv-serv-corps'); if (box) { box.outerHTML = corpsDuService(e.q, e.coches, e.nouveau); const i = f.elements.recherche; if (i) i.value = e.q; } });
F.pvserv = ecrit('transition.md', (f, form) => {
  const { M, d, g } = ctxEtab(), D = droitsEtab(d, g), coches = fall(f, 'services'), nom = fval(f, 'nouveau').replace(/\s+/g, ' ').trim();
  if (!coches.length && !nom) return fiRefuse('Cochez au moins un service, ou écrivez le nom d’un nouveau service.');
  const ids = coches.slice();
  if (nom) {
    if (!peutCreerUnService(D)) return fiRefuse('Créer un service demande l’autorisation « Services : créer ».');
    let s = M.services.find(x => pnorm(x.nom) === pnorm(nom));
    if (!s) {
      const prix = fval(f, 'prix_ttc'), pu = prix ? Math.round((lireNombre(prix) || 0) * 100) : null, t = lireNombre(fval(f, 'taux_tva'));
      s = { id: 's' + uid('n'), nom, pu: D.remise ? pu : null, t: t == null ? tauxDuTerritoire(etabFiche(d, g).terr, false) : t, actif: true, lieu: false, cree: TODAY }; M.services.push(s);
      fiNotify('Service « ' + esc(nom) + ' » ajouté à la liste', 'success', s.pu != null || D.remise ? 'La prochaine fois, il suffira de le cocher.' : 'Son prix n’est pas fixé : demandez à un responsable de le fixer pour pouvoir le vendre.');
    } else if (!s.actif) { s.actif = true; fiNotify('Service « ' + esc(s.nom) + ' » de nouveau proposé à la caisse'); }
    ids.push(s.id);
  }
  const ok = avecLaVente(fval(f, 'cle'), (B, M_) => {
    delete B.err.lignes; const completees = [];
    for (const id of [...new Set(ids)]) {
      const s = M_.services.find(x => x.id === id); if (!s) continue;
      const l = s.pu != null ? B.L.find(x => x.kind === 's' && x.k === id && x.pu === (sansTvaFrancaise(B.nat) ? puHt(s) : s.pu) && x.t === s.t && !x.rem) : null;
      if (l) { l.q += 1; completees.push('« ' + l.nom + ' » (' + l.q + ')'); continue; }
      B.L.push({ k: s.id, kind: 's', ref: 'Service', nom: s.nom, q: 1, pu: s.pu == null ? null : (sansTvaFrancaise(B.nat) ? puHt(s) : s.pu), t: s.t, rem: 0 });
    }
    if (completees.length) fiNotify(completees.length === 1 ? 'Déjà sur une ligne : ' + completees[0] + ', sa quantité a augmenté.' : 'Déjà sur une ligne, leur quantité a augmenté : ' + completees.join(', ') + '.');
  });
  if (ok !== false) { closeModal(); render(); }
});

/* ------------------------------------------------------------------ « Créer » et « Créer & Ajouter un autre » */
/* Les dates d'un devis (documents-de-vente.md, « Devis, états », G8) : ni la date de validité, ni la date prévue de la
   livraison ou de la prestation (son dernier jour, dfin, ou son premier jour, ddeb) ne sont antérieures au jour de la
   saisie, au calendrier de l'établissement (jourDeSaisieDuDevis) ; le jour même est permis. Le refus se lit sous son
   champ, que la date vienne du calendrier du champ ou d'une valeur écrite autrement (l'attribut min ne garantit rien). */
const DEVIS_VALIDITE_PASSEE = 'La date de validité ne peut pas être passée.';
const DEVIS_DATE_PREVUE_PASSEE = 'La date prévue de la livraison ou de la prestation ne peut pas être passée.';
function validerLaVente(B, M, d, g, kind) {
  const e = {}, N = NATURES_OP[B.nat];
  if (!B.cl || !M.clients.some(c => c.id === B.cl)) e.cl = 'Le champ client est obligatoire.';
  if (!B.L.length) e.lignes = 'Ajoutez au moins un produit ou un service.';
  if (B.nat === 'livraison_intracommunautaire' && !B.dfin) e.dfin = 'Le champ date de la livraison ou de la prestation est obligatoire.';
  if (B.ddeb && !B.dfin) e.ddeb = 'Indiquez aussi le dernier jour de la prestation : son premier jour seul ne date pas l’opération.';
  else if (B.ddeb && B.dfin && B.ddeb > B.dfin) e.ddeb = 'Le premier jour de la prestation doit précéder son dernier jour.';
  if (kind === 'devis') {
    const jour = jourDeSaisieDuDevis(d, g);
    if (B.val && B.val < jour) e.val = DEVIS_VALIDITE_PASSEE;
    if (B.dfin && B.dfin < jour) e.dfin = DEVIS_DATE_PREVUE_PASSEE;
    if (B.ddeb && B.ddeb < jour && !e.ddeb) e.ddeb = DEVIS_DATE_PREVUE_PASSEE;
  }
  if (N.biens) {
    if (!B.liv.pays) e.liv_pays = 'Le champ pays est obligatoire.';
    else if (!/^[A-Za-z]{2}$/.test(B.liv.pays)) e.liv_pays = 'Le code du pays compte deux lettres : DE, US, GP...';
    if (B.nat === 'livraison_intracommunautaire' && !B.liv.tr) e.liv_tr = 'Le champ transport est obligatoire.';
  }
  B.L.forEach((l, j) => { if (l.pu == null) e['pu' + j] = 'Le champ ' + (l.kind === 's' && sansTvaFrancaise(B.nat) ? 'prix (sans TVA)' : 'PU TTC') + ' est obligatoire.'; });
  B.err = e;
  return !Object.keys(e).length;
}
function creerLaVente(autre) {
  const f = document.querySelector('main form[data-f="pvcree"]'); if (!f) return;
  const kind = f.elements.kind.value, { M, d, g } = ctxEtab(), D = droitsEtab(d, g), B = etatVente(M, kind), Lb = LIBELLES_VENTE[kind];
  lireLeFormulaireVente(B);
  if (!validerLaVente(B, M, d, g, kind)) { render(); setTimeout(() => { const x = document.querySelector('main .er'); if (x) x.scrollIntoView({ block: 'center' }); }, 30); return; }
  const L = clone(lignesCalculees(B)).map(l => ({ k: l.k, ref: l.ref, nom: l.nom, q: l.q, pu: l.pu, t: l.t, rem: l.rem || 0 }));
  const commun = { cl: B.cl, L, nat: B.nat, dfin: B.dfin || null, ddeb: B.ddeb || null, liv: N_LIV(B), cond: B.cond || '', notes: B.notes || '', par: qui().n, ...calcDoc(L) };
  if (kind === 'devis') M.devis.push(Object.assign({ id: 'dv' + uid('n'), num: null, cree: TODAY, at: null, val: B.val || '', st: 'brouillon', acc: null, fact: null }, commun));
  else M.docs.push(Object.assign({ id: 'f' + uid('n'), num: null, ty: 'facture', at: TODAY, h: stamp().slice(11, 16), ech: null, st: 'brouillon', env: false, rel: 0 }, commun));
  delete M.br[Lb.cle];
  if (autre) render(); else go(JSON.parse(RM(Lb.liste)));
  fiNotify('Créé');
}
const N_LIV = B => (NATURES_OP[B.nat].biens ? Object.assign({}, B.liv, { pays: (B.liv.pays || '').toUpperCase() }) : null);
F.pvcree = ecrit('transition.md', () => creerLaVente(false));
A.pvautre = ecrit('transition.md', () => creerLaVente(true));

/* les pages « Créer » des devis et des factures */
function pgDevisForm(d, g, D, M, r) { return pgVenteForm('devis', d, g, D, M, r); }
function pgFactureForm(d, g, D, M, r) { if (!D.vente) return fi403(); return pgVenteForm('facture', d, g, D, M, r); }
