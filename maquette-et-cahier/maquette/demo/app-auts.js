'use strict';
/* ==================================================================
   AUTORISATIONS D'UN COMPTE DANS UN ÉTABLISSEMENT — toutes celles de PILIQI
   (PermissionRegistry : libellés, familles, modèles des rôles), dans un
   écran plus rapide : une grille « domaine × geste », la vente à part,
   les cases réservées au propriétaire à part, un compteur, l'écart avec
   le modèle du rôle, une recherche. Tous les gestes de la grille ne
   changent que l'affichage : aucun appel, aucun rendu de la page.
   ================================================================== */
const AUT = {
  'client.view': 'Clients : voir', 'client.create': 'Clients : créer', 'client.update': 'Clients : modifier', 'client.archiver': 'Clients : archiver et restaurer',
  'fournisseur.view': 'Fournisseurs : voir', 'fournisseur.create': 'Fournisseurs : créer', 'fournisseur.update': 'Fournisseurs : modifier', 'fournisseur.archiver': 'Fournisseurs : archiver et restaurer',
  'produit.view': 'Produits : voir', 'produit.create': 'Produits : créer', 'produit.update': 'Produits : modifier', 'produit.archiver': 'Produits : archiver et restaurer',
  'produit.ajuster_stock': 'Produits : gérer le stock (alertes de stock bas ou négatif)', 'produit.voir_valeur_stock': 'Produits : voir la valeur totale du stock',
  'prix_vente.regler': 'Prix de vente : régler le barème automatique',
  'service.view': 'Services : voir', 'service.create': 'Services : créer', 'service.update': 'Services : modifier',
  'stock.vendre_sans_stock': 'Stock : vendre sans stock, après un avertissement', 'vente.remises_et_prix': 'Ventes : accorder des remises et fixer le prix d’un service',
  'devis.view': 'Devis : voir', 'devis.create': 'Devis : créer', 'devis.update': 'Devis : modifier, et supprimer un brouillon jamais envoyé', 'devis.envoyer': 'Devis : envoyer (numéroter, envoyer par e-mail)',
  'facture.view': 'Factures : voir (les siennes)', 'facture.view_toutes': 'Factures : voir celles de toute l’équipe', 'facture.create': 'Factures : créer', 'facture.emettre': 'Factures : émettre',
  'facture.envoyer': 'Factures : envoyer par e-mail et relancer', 'facture.justifier': 'Factures : noter les preuves d’exonération et les bordereaux de détaxe',
  'relances.regler': 'Relances : régler les relances automatiques', 'parametres.gerer': 'Paramètres de l’établissement : coordonnées, références d’acheteur, échéance et mentions des factures',
  'paiement.view': 'Paiements : voir', 'paiement.creer': 'Paiements : enregistrer', 'paiement.contre_passer': 'Paiements : contre-passer une saisie erronée',
  'avoir.view': 'Avoirs : voir', 'avoir.creer': 'Avoirs : créer', 'avoir.envoyer': 'Avoirs : envoyer par e-mail',
  'cloture_caisse.view': 'Clôture de caisse : voir (les siennes)', 'cloture_caisse.view_toutes': 'Clôture de caisse : voir celles de toute l’équipe', 'cloture_caisse.gerer': 'Clôture de caisse : clôturer manuellement',
  'facture_achat.view': 'Factures d’achat : voir', 'facture_achat.creer': 'Factures d’achat : créer', 'facture_achat.valider': 'Factures d’achat : valider',
  'avoir_fournisseur.view': 'Avoirs fournisseur : voir', 'avoir_fournisseur.creer': 'Avoirs fournisseur : créer',
  'caisse_securisee.consulter': 'Caisse sécurisée : consulter le registre et exporter le journal des événements',
  'documents.telecharger': 'Documents : télécharger les documents par période (ZIP ou CSV)', 'tableau_de_bord.graphiques': 'Tableau de bord : voir les graphiques',
  'charges.ajouter': 'Charges : ajouter (déposer leurs pièces et écrire leurs chiffres, sans les valider)',
};
const CLE_AUT = Object.fromEntries(Object.entries(AUT).map(([k, v]) => [v, k]));
/* la famille des articles : seulement dans une société « Commerce ou atelier » */
const AUT_ARTICLES = ['fournisseur.view', 'fournisseur.create', 'fournisseur.update', 'fournisseur.archiver', 'produit.view', 'produit.create', 'produit.update', 'produit.archiver', 'produit.ajuster_stock', 'produit.voir_valeur_stock', 'prix_vente.regler', 'stock.vendre_sans_stock', 'facture_achat.view', 'facture_achat.creer', 'facture_achat.valider', 'avoir_fournisseur.view', 'avoir_fournisseur.creer', 'facture.justifier'];
const AUT_VENTE = ['facture.create', 'facture.emettre', 'paiement.creer', 'stock.vendre_sans_stock'];
const AUT_PROPRIO = ['documents.telecharger', 'tableau_de_bord.graphiques', 'charges.ajouter'];
const AUT_JAMAIS_VO = ['tableau_de_bord.graphiques', 'charges.ajouter'];
const MODELE_AUT = {
  vend: ['client.view', 'client.create', 'client.update', 'produit.view', 'service.view', 'devis.view', 'devis.create', 'devis.update', 'devis.envoyer', 'facture.view', 'facture.create', 'facture.emettre', 'facture.envoyer', 'facture.justifier', 'paiement.view', 'paiement.creer'],
  obs: ['client.view', 'fournisseur.view', 'produit.view', 'service.view', 'devis.view', 'facture.view', 'facture_achat.view', 'avoir_fournisseur.view'],
};
/* la grille : un domaine par ligne ; voir, créer, modifier, archiver en colonnes ; les autres gestes à droite */
const AUT_COLS = [['voir', 'Voir'], ['creer', 'Créer'], ['modif', 'Modifier'], ['arch', 'Archiver']];
const AUT_DOMAINES = [
  { k: 'cli', t: 'Clients', i: 'users', p: { voir: 'client.view', creer: 'client.create', modif: 'client.update', arch: 'client.archiver' } },
  { k: 'devis', t: 'Devis', i: 'doc', p: { voir: 'devis.view', creer: 'devis.create', modif: 'devis.update' }, o: ['devis.envoyer'] },
  { k: 'fact', t: 'Factures', i: 'euro', p: { voir: 'facture.view' }, o: ['facture.view_toutes', 'facture.envoyer', 'facture.justifier'] },
  { k: 'pai', t: 'Paiements', i: 'banknotes', p: { voir: 'paiement.view' }, o: ['paiement.contre_passer'] },
  { k: 'avoir', t: 'Avoirs', i: 'refund', p: { voir: 'avoir.view', creer: 'avoir.creer' }, o: ['avoir.envoyer'] },
  { k: 'clot', t: 'Clôtures de caisse', i: 'calc', p: { voir: 'cloture_caisse.view' }, o: ['cloture_caisse.view_toutes', 'cloture_caisse.gerer'] },
  { k: 'reg', t: 'Caisse sécurisée', i: 'shield', p: { voir: 'caisse_securisee.consulter' } },
  { k: 'prod', t: 'Produits et stock', i: 'cube', p: { voir: 'produit.view', creer: 'produit.create', modif: 'produit.update', arch: 'produit.archiver' }, o: ['produit.ajuster_stock', 'produit.voir_valeur_stock'] },
  { k: 'serv', t: 'Services', i: 'wrench', p: { voir: 'service.view', creer: 'service.create', modif: 'service.update' } },
  { k: 'four', t: 'Fournisseurs', i: 'truck', p: { voir: 'fournisseur.view', creer: 'fournisseur.create', modif: 'fournisseur.update', arch: 'fournisseur.archiver' } },
  { k: 'ach', t: 'Factures d’achat', i: 'doc', p: { voir: 'facture_achat.view', creer: 'facture_achat.creer' }, o: ['facture_achat.valider'] },
  { k: 'avf', t: 'Avoirs fournisseur', i: 'refund', p: { voir: 'avoir_fournisseur.view', creer: 'avoir_fournisseur.creer' } },
  { k: 'regl', t: 'Prix et réglages', i: 'cog', p: {}, o: ['vente.remises_et_prix', 'prix_vente.regler', 'relances.regler', 'parametres.gerer'] },
];
const AUT_COURT = {
  'facture.view': 'Les siennes', 'facture.view_toutes': 'Celles de toute l’équipe', 'facture.envoyer': 'Envoyer et relancer', 'facture.justifier': 'Preuves d’exonération, détaxe',
  'cloture_caisse.view': 'Les siennes', 'cloture_caisse.view_toutes': 'Celles de toute l’équipe', 'cloture_caisse.gerer': 'Clôturer la journée',
  'devis.update': 'Modifier, supprimer un brouillon', 'devis.envoyer': 'Envoyer', 'paiement.contre_passer': 'Contre-passer', 'avoir.envoyer': 'Envoyer',
  'produit.ajuster_stock': 'Gérer le stock', 'produit.voir_valeur_stock': 'Valeur du stock', 'facture_achat.valider': 'Valider', 'caisse_securisee.consulter': 'Consulter, exporter',
  'vente.remises_et_prix': 'Remises et prix d’un service', 'prix_vente.regler': 'Barème des prix de vente', 'relances.regler': 'Relances automatiques', 'parametres.gerer': 'Paramètres de l’établissement',
  'facture.create': 'Créer un ticket ou une facture', 'facture.emettre': 'Émettre', 'paiement.creer': 'Enregistrer un encaissement', 'stock.vendre_sans_stock': 'Vendre sans stock',
  'documents.telecharger': 'Télécharger les documents par période', 'tableau_de_bord.graphiques': 'Voir les graphiques', 'charges.ajouter': 'Ajouter des charges',
};
/* ce que PILIQI dit de chaque case, au survol et pour les lecteurs d'écran */
const AUT_AIDE = {
  'facture.view': 'Sans « celles de toute l’équipe », la personne ne voit et n’encaisse que les factures qu’elle a créées ; son tableau de bord montre « Mes ventes ».',
  'cloture_caisse.view': 'Sans « celles de toute l’équipe », la personne ne voit que les clôtures qu’elle a déclenchées.',
  'cloture_caisse.gerer': 'Clôturer la journée de l’établissement. Chaque vendeur ferme toujours sa propre caisse, sans autorisation.',
  'produit.ajuster_stock': 'Reçoit les alertes de stock bas ou négatif.',
  'produit.voir_valeur_stock': 'Information sensible : aucun modèle ne la coche d’office.',
  'stock.vendre_sans_stock': 'Après un avertissement, qui se renouvelle si le stock a encore baissé. Aucun modèle ne la coche d’office.',
  'vente.remises_et_prix': 'Sur une ligne de ticket ou de facture, elle ne vaut que pour qui peut aussi la créer.',
  'facture.justifier': 'Une information ajoutée après l’émission, hors du document signé.',
  'paiement.contre_passer': 'Une erreur de saisie se corrige par une contre-passation, puis par le bon paiement.',
  'parametres.gerer': 'Coordonnées, références d’acheteur, échéance et mentions des factures. Aucun modèle ne la coche d’office.',
  'caisse_securisee.consulter': 'Le registre fiscal signé et le journal des événements, de quoi les montrer à l’administration fiscale.',
  'documents.telecharger': 'Ne donne que les documents que les autres autorisations laissent voir.',
  'tableau_de_bord.graphiques': 'Jamais à un vendeur ni à un observateur.',
  'charges.ajouter': 'Déposer les pièces et écrire les chiffres, jamais valider. Jamais à un vendeur ni à un observateur.',
};
const avecArticles = d => !!(DOS[d] || {}).shop;
const autsDuType = d => Object.keys(AUT).filter(k => avecArticles(d) || !AUT_ARTICLES.includes(k));
function modeleDuRole(d, role) {
  const T = autsDuType(d);
  if (role === 'admin') return T.filter(k => k !== 'parametres.gerer' && !AUT_VENTE.includes(k) && !AUT_PROPRIO.includes(k));
  return (MODELE_AUT[role] || []).filter(k => T.includes(k));
}
const ROLES_AUT = {
  vend: ['Vendeur', 'Vend et encaisse avec sa caisse personnelle ; ne voit que ses factures.'],
  obs: ['Observateur', 'Consulte les fiches et les documents, sans rien vendre.'],
  resp: ['Responsable', 'Tous les droits de l’établissement, sans case.'],
};

/* le bloc entier : le rôle (sauf pour un administrateur), puis les cases */
function autorisationsDuCompte(d, o = {}) {
  const role = o.role || 'vend', T = autsDuType(d), prop = estProprietaire();
  const vals = new Set((o.vals || modeleDuRole(d, role).map(k => AUT[k])).map(l => CLE_AUT[l]).filter(Boolean));
  const modele = modeleDuRole(d, role);
  const cb = (k, cls = 'aut-c', lab, col) => {
    const aide = AUT_AIDE[k] ? ` title="${esc(AUT_AIDE[k])}"` : '';
    return `<label class="${cls}${modele.includes(k) ? ' aut-m' : ''}"${aide}><input type="checkbox" name="auts" value="${esc(AUT[k])}" data-c="autchk" data-p="${k}"${vals.has(k) ? ' checked' : ''}>${lab ? `<span>${esc(lab)}</span>` : `<span class="sr">${esc(AUT[k])}</span>${col ? `<span class="aut-cl" aria-hidden="true">${esc(col)}</span>` : ''}`}</label>`;
  };
  let h = `<div class="aut" data-aut data-d="${d}" data-role="${role}">`;
  if (o.roles) {
    h += `<fieldset class="aut-roles"><legend>Rôle <span class="req">*</span></legend>${o.roles.map(r => `<label class="aut-role"><input type="radio" name="rm" value="${r}" data-c="autrole"${r === role ? ' checked' : ''}><span><b>${ROLES_AUT[r][0]}</b><small>${ROLES_AUT[r][1]}</small></span></label>`).join('')}</fieldset>`;
    h += `<div class="aut-resp" ${role === 'resp' ? '' : 'hidden'}>${hi('shield', 20)}<p><b>Un responsable a toutes les autorisations de son établissement, sans case</b> : la vente, les remises et les prix, les avoirs, les achats, le stock, la caisse et les clôtures, les paramètres et l’équipe de l’établissement. Jamais celles de la société.${prop ? ' Seules les cases réservées au propriétaire se cochent pour lui.' : ''}</p></div>`;
  }
  /* la grille hors vente */
  const lignes = AUT_DOMAINES.map(D => {
    const ks = [...Object.values(D.p), ...(D.o || [])].filter(k => T.includes(k));
    if (!ks.length) return '';
    const cell = c => { const k = D.p[c]; return `<td data-col="${c}">${k && T.includes(k) ? cb(k, 'aut-c', null, (AUT_COLS.find(x => x[0] === c) || [])[1]) + (AUT_COURT[k] && c === 'voir' ? `<small class="aut-pr">${esc(AUT_COURT[k])}</small>` : c === 'modif' && AUT_COURT[k] ? `<small class="aut-pr">${esc(AUT_COURT[k])}</small>` : '') : '<span class="aut-na" aria-hidden="true">·</span>'}</td>`; };
    const autres = (D.o || []).filter(k => T.includes(k)).map(k => cb(k, 'aut-chip', AUT_COURT[k] || AUT[k].split(' : ')[1])).join('');
    const q = ks.map(k => AUT[k]).join(' ') + ' ' + D.t;
    return `<tr data-row="${D.k}" data-q="${esc(sansAccentsAut(q))}"><th scope="row"><label class="aut-dom"><input type="checkbox" data-c="autrow" aria-label="Tout ${esc(D.t)}">${hi(D.i, 18)}<span>${esc(D.t)}</span></label></th>${AUT_COLS.map(([c]) => cell(c)).join('')}<td class="aut-o">${autres || ''}</td></tr>`;
  }).join('');
  const nVente = AUT_VENTE.filter(k => T.includes(k)), nProp = AUT_PROPRIO.filter(k => T.includes(k));
  h += `<div class="aut-body"${role === 'resp' ? ' hidden' : ''}>
    <div class="aut-bar">
      <label class="aut-q">${hi('magnify', 16)}<input type="search" data-i="autq" placeholder="Chercher une autorisation" aria-label="Chercher une autorisation"></label>
      <span class="aut-n" aria-live="polite"></span>
      <span class="aut-diff"></span>
      <span class="aut-sp"></span>
      <button type="button" class="fi-lk" data-a="autmodele" hidden>${hi('uturn', 16)}Revenir au modèle</button>
    </div>
    <p class="aut-aide">${esc(o.aide || 'Le rôle choisi les a précochées : cochez ou décochez ce que cette personne peut voir et faire dans cet établissement. Un point bleu marque une case du modèle du rôle.')}</p>
    <div class="aut-wrap"><table class="aut-mx"><thead><tr><th scope="col">Domaine <span class="aut-tt"><button type="button" data-a="auttout" data-v="1">Tout cocher</button><button type="button" data-a="auttout" data-v="0">Tout décocher</button></span></th>${AUT_COLS.map(([c, t]) => `<th scope="col"><button type="button" data-a="autcol" data-col="${c}" title="Cocher ou décocher toute la colonne">${t}</button></th>`).join('')}<th scope="col">Autres gestes</th></tr></thead><tbody>${lignes}<tr class="aut-vide" hidden><td colspan="6">Aucune autorisation ne correspond à cette recherche.</td></tr></tbody></table></div>
    ${nVente.length ? `<section class="aut-grp aut-vente"><div class="aut-gh">${hi('cart', 18)}<div><b>Vente</b><small>${esc(o.aideVente || 'Créer et émettre un ticket ou une facture, enregistrer un encaissement, vendre sans stock : cette personne aura sa caisse personnelle.')}</small></div></div><div class="aut-chips">${nVente.map(k => cb(k, 'aut-chip', AUT_COURT[k])).join('')}</div></section>` : ''}
  </div>`;
  if (prop && nProp.length) h += `<section class="aut-grp aut-prop"><div class="aut-gh">${hi('lock', 18)}<div><b>Réservées au propriétaire</b><small>Vous seul les cochez, compte par compte : jamais précochées, pas même pour un responsable. Les graphiques et l’ajout des charges ne se cochent qu’à un responsable ou à un administrateur.</small></div></div><div class="aut-chips">${nProp.map(k => `<span data-jamais-vo="${AUT_JAMAIS_VO.includes(k) ? 1 : 0}">${cb(k, 'aut-chip', AUT_COURT[k])}</span>`).join('')}</div></section>`;
  return h + '</div>';
}
const sansAccentsAut = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

/* le compteur, les lignes à moitié cochées, l'écart avec le modèle, les cases interdites au rôle */
function autRafraichir(root) {
  if (!root) return;
  const d = root.dataset.d, role = root.dataset.role, modele = new Set(modeleDuRole(d, role));
  const vo = role === 'vend' || role === 'obs';
  root.querySelectorAll('[data-jamais-vo]').forEach(s => { const non = vo && s.dataset.jamaisVo === '1'; s.hidden = non; if (non) s.querySelector('input').checked = false; });
  const all = [...root.querySelectorAll('.aut-body input[data-c="autchk"]')];
  const on = all.filter(x => x.checked);
  root.querySelector('.aut-n').innerHTML = `<b>${on.length}</b> sur ${all.length} cochées`;
  let ecart = 0;
  all.forEach(x => { const diff = x.checked !== modele.has(x.dataset.p); x.closest('label').classList.toggle('diff', diff); if (diff) ecart++; });
  const lib = ROLES_AUT[role] ? ROLES_AUT[role][0] : 'Administrateur';
  root.querySelector('.aut-diff').innerHTML = ecart ? `${fiBadge('Modèle ' + lib + ' · ' + plural(ecart, 'changement'), 'warning')}` : fiBadge('Modèle ' + lib, 'gray');
  const back = root.querySelector('[data-a="autmodele"]'); if (back) back.hidden = !ecart;
  root.querySelectorAll('tr[data-row]').forEach(tr => {
    const xs = [...tr.querySelectorAll('input[data-c="autchk"]')], n = xs.filter(x => x.checked).length, t = tr.querySelector('[data-c="autrow"]');
    t.checked = n === xs.length && n > 0; t.indeterminate = n > 0 && n < xs.length;
  });
}
const autRacine = el => el.closest('[data-aut]');
const autCases = (root, sel = '') => [...root.querySelectorAll('.aut-body input[data-c="autchk"]' + sel)];
CH.autrole = affichage(el => {
  const root = autRacine(el), role = el.value; root.dataset.role = role;
  const resp = role === 'resp';
  root.querySelector('.aut-body').hidden = resp;
  const r = root.querySelector('.aut-resp'); if (r) r.hidden = !resp;
  /* comme dans PILIQI : changer de rôle précoche le modèle du nouveau rôle */
  const modele = new Set(modeleDuRole(root.dataset.d, role));
  autCases(root).forEach(x => { x.checked = modele.has(x.dataset.p); x.closest('label').classList.toggle('aut-m', modele.has(x.dataset.p)); });
  autRafraichir(root);
});
CH.autchk = affichage(el => autRafraichir(autRacine(el)));
CH.autrow = affichage(el => { const root = autRacine(el); el.closest('tr').querySelectorAll('input[data-c="autchk"]').forEach(x => { x.checked = el.checked; }); autRafraichir(root); });
A.autcol = affichage((ds, el) => { const root = autRacine(el), xs = [...root.querySelectorAll(`tr[data-row]:not([hidden]) td[data-col="${ds.col}"] input[data-c="autchk"]`)], tout = xs.every(x => x.checked); xs.forEach(x => { x.checked = !tout; }); autRafraichir(root); });
A.auttout = affichage((ds, el) => { const root = autRacine(el); root.querySelectorAll('.aut-mx tr[data-row]:not([hidden]) input[data-c="autchk"]').forEach(x => { x.checked = ds.v === '1'; }); autRafraichir(root); });
A.autmodele = affichage((ds, el) => { const root = autRacine(el), modele = new Set(modeleDuRole(root.dataset.d, root.dataset.role)); autCases(root).forEach(x => { x.checked = modele.has(x.dataset.p); }); autRafraichir(root); });
I.autq = affichage(el => {
  const root = autRacine(el), q = sansAccentsAut(el.value.trim());
  let n = 0;
  root.querySelectorAll('tr[data-row]').forEach(tr => { const vu = !q || tr.dataset.q.includes(q); tr.hidden = !vu; if (vu) n++; });
  root.querySelector('.aut-vide').hidden = n > 0;
});
/* à l'ouverture d'une fenêtre qui porte le bloc */
function autPreparer() { document.querySelectorAll('#modal [data-aut]').forEach(autRafraichir); }

/* ce que la fenêtre envoie : pour un responsable, seulement les cases réservées au propriétaire ;
   jamais les graphiques ni l'ajout des charges à un vendeur ou un observateur ; celles que le propriétaire
   est seul à cocher restent telles quelles quand un autre compte enregistre (AffectationsDesMembres::cases()) */
function autsSaisies(f, rm, avant = []) {
  let v = fall(f, 'auts').filter(l => CLE_AUT[l]);
  const k = l => CLE_AUT[l];
  if (rm === 'resp') v = v.filter(l => AUT_PROPRIO.includes(k(l)));
  if (rm === 'vend' || rm === 'obs') v = v.filter(l => !AUT_JAMAIS_VO.includes(k(l)));
  if (!estProprietaire()) v = [...v.filter(l => !AUT_PROPRIO.includes(k(l))), ...(avant || []).filter(l => AUT_PROPRIO.includes(k(l)))];
  return [...new Set(v)];
}
