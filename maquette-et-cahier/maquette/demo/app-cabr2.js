'use strict';
/* ==================================================================
   ESPACE DU CABINET (suite) : clients, collaborateurs, invitations et
   demandes, téléchargement, journal d'audit, et l’établissement d'un client
   ouvert par le cabinet, en consultation.
   ================================================================== */

/* ------------------------------------------------------------------ Clients (ClientDuCabinetResource) */
const nomDuProprietaire = d => { if (DOS[d].shop) { const p = membres(d).find(m => m.role === 'prop'); return p ? p.n : null; } return DOS[d].dir && personne(DOS[d].dir) ? personne(DOS[d].dir).n : null; };
function actionsClient(d) {
  const L = [fiLink('Ouvrir', 'go', { r: RC('clients', { x: d }) }, { icon: 'eye' })];
  if (etablissementsOuverts(d).length) L.push(fiLink('Graphiques', 'go', { r: RC('clients', { x: d, s: 'graph' }) }, { icon: 'chart' }));
  if (accordeLesCharges(d)) L.push(fiLink('Charges', 'go', { r: RC('clients', { x: d, s: 'charges' }) }, { icon: 'receipt' }));
  if (voitLaTvaDuClient(d)) L.push(fiLink('TVA', 'go', { r: RC('clients', { x: d, s: 'tva' }) }, { icon: 'scale' }));
  if (estProprietaireCab()) L.push(fiLink('Confier', 'cabconfier', { d }, { icon: 'user' }), fiLink('Mettre fin au lien', 'cabfinlien', { d }, { icon: 'unlink', c: 'danger' }));
  return `<span class="pg-ra">${L.join('')}</span>`;
}
function pgClientsCab() {
  const prop = estProprietaireCab(), L = liensOuverts().slice().sort((a, b) => (S.L[b].since || '').localeCompare(S.L[a].since || ''));
  const cols = [
    { h: 'Client', k: d => esc(rsClient(d)), s: d => rsClient(d) },
    { h: 'SIREN', k: d => esc(sirenClient(d)), s: d => sirenClient(d) },
    { h: 'Ville du siège', k: d => villeClient(d) ? esc(villeClient(d)) : '<span class="ph">—</span>' },
    { h: 'Lié depuis', k: d => fd(S.L[d].since) },
    { h: 'Établissements', k: d => String(etablissementsOuverts(d).length) },
  ];
  if (prop) cols.push({ h: 'Collaborateurs confiés', k: d => { const c = collaborateursConfies(d); return c.length ? c.map(esc).join('<br>') : '<span class="ph">Aucun</span>'; } });
  return fiPage('Clients', fiTable({ id: 'clients-du-cabinet', search: 1, per: 10, rows: L, cols, ra: actionsClient, empty: 'Aucun client', emptyD: prop ? 'Invitez vos clients par leur SIREN, dans « Invitations et demandes ».' : 'Le propriétaire du cabinet vous confie ses clients.', eicon: 'office' }));
}
const bcClient = (d, fin) => [['Clients', { v: 'c', t: 'clients' }], [rsClient(d), fin ? { v: 'c', t: 'clients', x: d } : null]].concat(fin ? [[fin, null]] : []);
function pgFicheClient(d) {
  const D = DOS[d], I = FICHE_SOC[d] ? identite(d) : null, prop = estProprietaireCab();
  const forme = I ? (I.autre || (FORMES.find(x => x[0] === I.forme) || [, ''])[1]) + (I.forme !== 'ei' && I.cap != null ? ' au capital de ' + NF0.format(I.cap) + ' €' : '') : D.forme;
  const siege = I ? [I.adr, I.comp, [I.cp, I.ville].filter(Boolean).join(' ')].filter(Boolean).join(', ') : D.adr;
  const tva = I ? I.tva : (D.kind === 'is' ? tvaIntra(d) : null);
  let h = fiSec(`${hi('id', 24)} Identité et réglages fiscaux`, fiIl([
    ['Dénomination', esc(rsClient(d)), 'Non renseignée'], ['SIREN', esc(sirenClient(d))], ['Forme juridique', forme ? esc(forme) : null, 'Non renseignée'], ['Type d’activité', esc(typeActivite(d))],
    ['Immatriculation', I && I.imm ? esc(I.imm) : null, 'Non renseignée'], ['N° de TVA', tva ? esc(tva) : null, 'Non renseigné'], ['Siège', siege ? esc(siege) : null, 'Non renseigné'],
    ['Régime de TVA', esc(regimeClient(d))], ['Mois de fin d’exercice', esc(ucf(finExercice(d)))], ['Statut', 'Validée']], 2));
  const Au = autorisationsListe(d);
  h += fiSec(`${hi('lock', 24)} Autorisations accordées à votre cabinet`, Au.length ? `<ul class="pg-ul">${Au.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : '<p>Ce client n’accorde aucune autorisation : votre cabinet ne voit aucune pièce de ses établissements et n’en télécharge aucune.</p>');
  const etabs = etablissementsOuverts(d).slice().sort((a, b) => a[1].localeCompare(b[1]));
  h += fiSec(`${hi('store', 24)} Établissements`, etabs.length ? etabs.map(([g, nom]) => { const f = etabFiche(d, g); return `<div class="pg-ligne" data-etablissement="${g}"><div><p class="pg-b">${esc(nom)} <span class="pg-gris">(${esc(g)})</span></p><p class="pg-gris">${esc(f.ville || 'Ville non renseignée')} · ${esc(etatEtab(f))}</p></div>${fiBtn('Ventes et achats', 'cabetab', { d, g }, { icon: 'arrowr' })}</div>`; }).join('') : '<p>Ce client n’a encore aucun établissement.</p>');
  if (prop) { const c = collaborateursConfies(d); h += fiSec(`${hi('users', 24)} Collaborateurs confiés`, `<p>${c.length ? esc(c.join(', ')) : 'Aucun : vous seul suivez ce client.'}</p>`); }
  const O = origineDuLien(d);
  h += fiSec(`${hi('arrows', 24)} Le lien`, `<p>${esc(((ORIGINE_DU_LIEN[O.orig] || O.orig) + ', actif depuis le ' + fd(S.L[d].since) + (O.par ? ' · demandé par ' + O.par : '') + (O.rep ? ' · accepté par ' + O.rep : '')).replace(/\.?$/, '.'))}</p><p class="pg-gris">${PROCHAINES_ETAPES}</p>`);
  const acts = (etabs.length ? fiBtn('Graphiques', 'go', { r: RC('clients', { x: d, s: 'graph' }) }, { c: 'gray', icon: 'chart' }) : '')
    + (accordeLesCharges(d) ? fiBtn('Charges', 'go', { r: RC('clients', { x: d, s: 'charges' }) }, { c: 'gray', icon: 'receipt' }) : '')
    + (voitLaTvaDuClient(d) ? fiBtn('TVA', 'go', { r: RC('clients', { x: d, s: 'tva' }) }, { c: 'gray', icon: 'scale' }) : '')
    + (prop ? fiBtn('Mettre fin au lien', 'cabfinlien', { d }, { c: 'danger', icon: 'unlink' }) : '');
  return fiPage(esc(rsClient(d)), h, { bc: [['Clients', { v: 'c', t: 'clients' }], ['Afficher', null]], acts });
}
function pgGraphiquesClient(d) {
  let h = '';
  if (voitLaTvaDuClient(d)) h += messageTvaHtml(messageTva(d, true, true));
  h += etablissementsOuverts(d).length ? grilleDesGraphiques(d) : fiSec('', `<p data-graphiques-sans-etablissement>${SANS_ETABLISSEMENT}</p>`);
  /* le crédit de TVA se voit sur la page TVA du client ; sans les charges, pas de lien */
  h = voitLaTvaDuClient(d) ? h.replace(/data-a="chcredgo"/g, `data-a="cabtva" data-d="${d}"`) : h.replace(/<button[^>]*data-a="chcredgo"[^>]*>[\s\S]*?<\/button>/g, '');
  return fiPage(esc('Tableau de bord de ' + rsClient(d)), h, { bc: bcClient(d, 'Graphiques') });
}
function pgChargesClient(d, r) { return fiPage(esc('Charges de ' + rsClient(d)), pgCharges(d, r, 'cab'), { bc: bcClient(d, 'Charges') }); }
/* la page TVA d'un client : son crédit de TVA, point de départ du report, comme sur la page TVA de la société ; la TVA du mois reste sur « Charges » */
const voitLaTvaDuClient = d => accordeLesCharges(d) && !sansTvaCh(d);
function pgTvaClient(d) {
  const h = messageCreditTva(d, 'cab') + blocCreditTva(d, 'cab')
    + `<p class="pg-gris pg-mt">La TVA du mois et le report du crédit se lisent sur la page « Charges » du client, sous le tableau.</p>`;
  return fiPage(esc('TVA de ' + rsClient(d)), h, { bc: bcClient(d, 'TVA'), acts: fiBtn('Charges', 'go', { r: RC('clients', { x: d, s: 'charges' }) }, { c: 'gray', icon: 'receipt' }) });
}

/* Confier : les collaborateurs qui suivent ce client */
const collaborateursNonRetires = () => etatCab().col.filter(c => c.st !== 'retire').sort((a, b) => a.n.localeCompare(b.n));
A.cabconfier = ecrit('transition.cab', ds => {
  const d = ds.d, vals = collaborateursNonRetires().filter(c => (etatCab().conf[c.id] || []).includes(d)).map(c => c.id);
  fiModal({ f: 'cabconfier', h: 'Confier', hid: { d }, body: fx.cbl('cols', 'Collaborateurs qui suivent ce client', collaborateursNonRetires().map(c => [c.id, c.n]), { vals }) });
});
F.cabconfier = ecrit('transition.cab', f => {
  const d = fval(f, 'd'), voulus = fall(f, 'cols'), C = etatCab();
  for (const c of collaborateursNonRetires()) {
    const avant = (C.conf[c.id] || []).slice(), apres = voulus.includes(c.id) ? [...new Set([...avant, d])] : avant.filter(x => x !== d);
    if (apres.length !== avant.length) { C.conf[c.id] = apres; audit('cab', 'Accès', 'Clients confiés à un collaborateur modifiés', { objet: c.n, avant: { clients: avant.map(rsClient).join(', ') || 'aucun' }, apres: { clients: apres.map(rsClient).join(', ') || 'aucun' } }); }
  }
  closeModal(); render(); fiNotify('Les collaborateurs de ce client sont enregistrés.');
});
/* Mettre fin au lien : pour tout le cabinet ; le client est prévenu */
A.cabfinlien = affichage(ds => fiConfirm({ f: 'cabfinlien', h: 'Mettre fin au lien', icon: 'h-unlink', ic: 'danger', sc: 'danger', hid: { d: ds.d }, body: `<p class="fi-desc">${CONFIRMATION_DE_LA_FIN}</p>` }));
F.cabfinlien = ecrit('transition.l', f => {
  const d = fval(f, 'd'), C = etatCab();
  if (!S.L[d] || S.L[d].st !== 'liee') { closeModal(); return fiRefuse('Ce lien n’est plus actif.'); }
  S.L[d].st = 'autonome'; S.L[d].fin = TODAY;
  for (const k of Object.keys(C.conf)) C.conf[k] = C.conf[k].filter(x => x !== d);
  audit('cab', 'Accès', 'Lien avec un cabinet terminé', { objet: rsClient(d) });
  audit(d, 'Accès', 'Lien avec un cabinet terminé', { objet: 'Lien avec un cabinet ou déclaration de l’expert-comptable', by: AUTEUR_CAB(), orig: 'autre_societe' });
  notify('soc:' + d, NOM_CABINET + ' a mis fin au lien avec votre société.', { v: 's', t: 'cab' });
  closeModal();
  const rb = routeBrute();
  if ((rb.v === 'c' && rb.x === d) || (rb.v === 'dos' && rb.d === d && !dosVisible(d))) go({ v: 'c', t: 'clients' }); else render();
  fiNotify('Le lien avec ce client a pris fin.');
});
/* Ouvrir l’établissement : le panneau des établissements, pour le compte du cabinet */
A.cabetab = affichage(ds => { if (!lienOuvert(ds.d) || !etablissementsOuverts(ds.d).some(m => m[0] === ds.g)) return fiRefuse('Cet établissement n’est pas ouvert à votre compte.'); ouvrirLeClient(ds.d); go({ v: 'm', g: ds.g, t: 'dash' }); });

/* ------------------------------------------------------------------ Collaborateurs (CollaborateurResource, ListCollaborateurs, FicheDuCollaborateur) */
const signauxCol = c => [c.mdpId ? 'Mot de passe : l’identifiant' : null, !c.last ? 'Jamais connecté' : null].filter(Boolean);
const confiesDe = c => (etatCab().conf[c.id] || []).filter(d => liensActifs().includes(d));
function pgCollaborateurs() {
  const L = etatCab().col.slice().sort((a, b) => a.n.localeCompare(b.n));
  return fiPage('Collaborateurs', fiTable({ id: 'collaborateurs', search: 1, per: 10, rows: L, cols: [
    { h: 'Nom', k: c => esc(c.n), s: c => c.n },
    { h: 'Identifiant', k: c => esc(c.ident) },
    { h: 'Statut', k: c => fiBadge(...STATUT[c.st]) },
    { h: 'Clients confiés', k: c => String(confiesDe(c).length) },
    { h: 'À surveiller', k: c => { const s = signauxCol(c); return s.length ? s.map(x => fiBadge(esc(x), 'warning')).join(' ') : '<span class="ph">—</span>'; } },
  ], ra: c => fiLink('Fiche', 'go', { r: RC('collab', { x: c.id }) }, { icon: 'eye' }), empty: 'Aucun collaborateur', eicon: 'users' }), { acts: fiBtn('Créer un collaborateur', 'colcree', {}, { icon: 'plus' }) });
}
function pgCollaborateur(r) {
  const c = etatCab().col.find(x => x.id === r.x);
  if (!c) return fiPage('Afficher collaborateur', fiSec('', '<p>Ce collaborateur n’existe pas.</p>'));
  const T = etatCab().transm, enAttente = !!(T && T.col === c.id), id = c.id, acts = [];
  if (c.st !== 'retire') acts.push(fiBtn('Redonner l’accès', 'colacces', { id }, { c: 'warning', icon: 'lock' }));
  if (c.st === 'actif') acts.push(fiBtn('Suspendre', 'colsusp', { id }, { c: 'warning' }));
  if (c.st === 'suspendu') acts.push(fiBtn('Réactiver', 'colreact', { id }, { c: 'success' }));
  if (c.st !== 'retire') acts.push(fiBtn('Retirer du cabinet', 'colretire', { id }, { c: 'danger' }), fiBtn('Clients confiés', 'colconf', { id }, { c: 'gray', icon: 'office' }));
  if (c.st === 'actif' && !T) acts.push(fiBtn('Transmettre la propriété du cabinet', 'coltransm', { id }, { c: 'danger' }));
  if (enAttente) acts.push(fiBtn('Renvoyer le lien de transmission', 'coltrenv', { id }, { c: 'gray' }), fiBtn('Annuler la transmission', 'coltrann', { id }, { c: 'danger' }));
  if (c.st === 'retire') acts.push(fiBtn('Réintégrer', 'colreint', { id }, { icon: 'arrows' }));
  const conf = confiesDe(c).map(d => rsClient(d) + ' · SIREN ' + sirenClient(d)).sort((a, b) => a.localeCompare(b));
  const h = fiSec('Compte', fiIl([['Nom', esc(c.n)], ['Identifiant de connexion', esc(c.ident)], ['Adresse e-mail de contact', c.email ? esc(c.email) : null, 'Non renseignée'], ['Statut', fiBadge(...STATUT[c.st])],
    ['Mot de passe', c.mdpId ? 'Encore l’identifiant : la personne ne peut pas se connecter avant de choisir le sien' : 'Choisi par la personne'], ['Clients confiés', conf.length ? conf.map(esc).join('<br>') : null, 'Aucun'],
    ['Dernière connexion', c.last ? fd(c.last) + ' à ' + c.last.slice(11, 16) : null, 'Jamais connecté']], 2));
  return fiPage('Afficher collaborateur', h, { bc: [['Collaborateurs', { v: 'c', t: 'collab' }], ['Afficher', null]], acts: acts.join('') });
}
const leCol = id => etatCab().col.find(c => c.id === id);
const champsDuMotDePasse = () => `<div data-mdp>${fx.text('mdp', 'Son nouveau mot de passe, tapé par elle', { type: 'password', req: 1, help: AIDE_DU_MOT_DE_PASSE })}${fx.text('mdp2', 'Qu’elle le tape une seconde fois', { type: 'password', req: 1 })}</div>`;
function motDePasseRefuse(f, c) {
  const m = String(f.get('mdp') || ''), m2 = String(f.get('mdp2') || '');
  if (!m) return 'Saisissez son nouveau mot de passe.';
  if (m.length < 8 || m === c.ident || /^(.)\1+$/.test(m) || (/^\d+$/.test(m) && [...m].every((x, i, a) => !i || +x - +a[i - 1] === +a[1] - +a[0]) && Math.abs(+m[1] - +m[0]) === 1)) return 'Ce mot de passe ne convient pas. ' + AIDE_DU_MOT_DE_PASSE;
  if (m !== m2) return 'Les deux saisies du mot de passe ne sont pas les mêmes.';
  return null;
}
CH.colmode = affichage(el => { const b = el.form && el.form.querySelector('[data-mdp]'); if (b) { b.hidden = el.value !== 'present'; b.querySelectorAll('input').forEach(i => { i.disabled = b.hidden; }); } });
A.colcree = affichage(() => fiModal({ f: 'colcree', h: 'Créer un collaborateur', submit: 'Créer', body: `<p class="fi-desc">Un compte par collaborateur du cabinet, qui ne voit que les clients que vous lui confiez. Faute de poste reconnu, il ne se connecte pas avec son identifiant : s’il est là, il choisit son mot de passe tout de suite, dans la fenêtre suivante.</p>${fx.text('name', 'Nom complet', { req: 1, max: 255 })}` }));
F.colcree = ecrit('transition.cab', f => {
  const n = fval(f, 'name');
  if (!n) return fiRefuse('Saisissez le nom complet.');
  const C = etatCab(), pris = new Set(C.col.map(c => c.ident));
  let ident = String(tirage(n + stamp() + C.col.length, 10000000, 99999999));
  while (pris.has(ident)) ident = String(+ident + 7);
  const c = colb(uid('k'), null, n, ident, { mdpId: true, last: null, creeLe: TODAY });
  C.col.push(c); C.conf[c.id] = [];
  audit('cab', 'Accès', 'Collaborateur du cabinet créé', { objet: n });
  closeModal(); render(); montrerLeCompteCree(c);
});
function montrerLeCompteCree(c) {
  fiModal({ f: 'colmdp', h: 'Compte créé', w: 'w3', hid: { id: c.id }, foot: `<button type="submit" class="fi-btn" form="f-colmdp">Terminé</button>`,
    body: `<p class="fi-desc" data-compte-cree>Identifiant : ${esc(c.ident)}. Un cabinet n’a pas de poste reconnu : avec son seul identifiant, le collaborateur ne se connecte pas. Il choisit son mot de passe maintenant, sur cet écran, ou plus tard, quand vous lui redonnerez l’accès en sa présence.</p>${fx.radio('mode', 'Et maintenant ?', [['present', 'La personne est là : elle choisit son mot de passe maintenant'], ['plus_tard', 'Plus tard : je lui redonnerai l’accès en sa présence']], { val: 'present', req: 1, c: 'colmode' })}${champsDuMotDePasse()}` });
}
F.colmdp = ecrit('transition.cab', f => {
  const c = leCol(fval(f, 'id'));
  if (!c) return closeModal();
  if (fval(f, 'mode') !== 'present') { closeModal(); render(); return fiNotify('Le compte est créé.'); }
  const refus = motDePasseRefuse(f, c); if (refus) return fiRefuse(refus);
  c.mdpId = false; audit('cab', 'Accès', 'Accès redonné', { objet: c.n });
  closeModal(); render(); fiNotify('Son mot de passe est enregistré : la personne se connecte avec son identifiant et ce mot de passe.');
});
A.colacces = affichage(ds => fiModal({ f: 'colacces', h: 'Redonner l’accès', w: 'w3', hid: { id: ds.id }, body: `<p class="fi-desc">Toutes ses sessions se ferment. À sa prochaine connexion, la personne verra que son accès a été redonné, par vous, en sa présence, en son absence ou par un lien.</p>${fx.radio('mode', 'La personne est-elle là ?', [['present', 'La personne est là : elle tape elle-même son nouveau mot de passe (un collaborateur ne se connecte jamais avec son identifiant)']], { val: 'present', req: 1 })}${champsDuMotDePasse()}` }));
F.colacces = ecrit('transition.cab', f => {
  const c = leCol(fval(f, 'id')); if (!c) return closeModal();
  const refus = motDePasseRefuse(f, c); if (refus) return fiRefuse(refus);
  c.mdpId = false; audit('cab', 'Accès', 'Accès redonné', { objet: c.n });
  closeModal(); render(); fiNotify('Accès redonné : la personne se connecte avec le mot de passe qu’elle vient de choisir.');
});
A.colsusp = affichage(ds => fiConfirm({ f: 'colsusp', h: 'Suspendre', icon: 'h-warn', ic: 'warning', sc: 'warning', hid: { id: ds.id }, body: '<p class="fi-desc">La personne n’ouvre plus son établissement dès sa prochaine page, et ses sessions se ferment. Elle garde son rôle et ses autorisations pour sa réactivation.</p>' }));
F.colsusp = ecrit('transition.cab', f => { const c = leCol(fval(f, 'id')); if (c && c.st === 'actif') { c.st = 'suspendu'; audit('cab', 'Accès', 'Compte suspendu', { objet: c.n }); } closeModal(); render(); });
A.colreact = affichage(ds => fiConfirm({ f: 'colreact', h: 'Réactiver', icon: 'h-check', ic: 'success', sc: 'success', hid: { id: ds.id }, body: '<p class="fi-desc">Voulez-vous vraiment faire cela ?</p>' }));
F.colreact = ecrit('transition.cab', f => { const c = leCol(fval(f, 'id')); if (c && c.st === 'suspendu') { c.st = 'actif'; audit('cab', 'Accès', 'Compte réactivé', { objet: c.n }); } closeModal(); render(); });
A.colretire = affichage(ds => { const c = leCol(ds.id); fiConfirm({ f: 'colretire', h: 'Retirer du cabinet', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: ds.id }, body: `<p class="fi-desc">${esc(c.n)} perd aussitôt tout accès à la société et à son établissement. Son compte et son identifiant restent, avec son historique : la société pourra le réintégrer.</p>` }); });
F.colretire = ecrit('transition.cab', f => {
  const c = leCol(fval(f, 'id')), C = etatCab();
  if (c && c.st !== 'retire') { c.st = 'retire'; c.retireLe = TODAY; C.conf[c.id] = []; if (C.transm && C.transm.col === c.id) C.transm = null; audit('cab', 'Accès', 'Compte retiré de la société', { objet: c.n }); }
  closeModal(); render();
});
A.colreint = affichage(ds => fiConfirm({ f: 'colreint', h: 'Réintégrer', icon: 'h-arrows', hid: { id: ds.id }, body: '<p class="fi-desc">Il retrouve son compte, sans aucun client confié.</p>' }));
F.colreint = ecrit('transition.cab', f => { const c = leCol(fval(f, 'id')); if (c && c.st === 'retire') { c.st = 'actif'; delete c.retireLe; etatCab().conf[c.id] = []; audit('cab', 'Accès', 'Compte réintégré', { objet: c.n }); } closeModal(); render(); });
A.colconf = affichage(ds => { const c = leCol(ds.id); fiModal({ f: 'colconf', h: 'Clients confiés', hid: { id: c.id }, body: fx.cbl('liens', 'Clients liés', liensActifs().slice().sort((a, b) => rsClient(a).localeCompare(rsClient(b))).map(d => [d, rsClient(d) + ' · SIREN ' + sirenClient(d)]), { vals: confiesDe(c) }) + fHelp('Il ouvre les établissements de chaque client coché, selon les autorisations que ce client accorde au cabinet.') }); });
F.colconf = ecrit('transition.cab', f => {
  const c = leCol(fval(f, 'id')); if (!c) return closeModal();
  const avant = confiesDe(c), apres = fall(f, 'liens').filter(d => liensActifs().includes(d));
  etatCab().conf[c.id] = apres;
  if (avant.slice().sort().join() !== apres.slice().sort().join()) audit('cab', 'Accès', 'Clients confiés à un collaborateur modifiés', { objet: c.n, avant: { clients: avant.map(rsClient).join(', ') || 'aucun' }, apres: { clients: apres.map(rsClient).join(', ') || 'aucun' } });
  closeModal(); render(); fiNotify('Les clients confiés sont enregistrés.');
});
A.coltransm = affichage(ds => { const c = leCol(ds.id); fiModal({ f: 'coltransm', h: 'Transmettre la propriété du cabinet', sc: 'danger', submit: 'Confirmer', hid: { id: c.id }, body: `<p class="fi-desc">Un lien, valable 24 heures, part à l’adresse que ${esc(c.n)} a renseignée dans son profil : la propriété ne passera que quand il l’aura suivi, connecté à son compte, et vous pourrez annuler d’ici là. Il deviendra alors le propriétaire du cabinet ; vous en deviendrez collaborateur, avec tous les clients du cabinet confiés. Il doit avoir choisi son propre mot de passe et renseigné lui-même son adresse.</p>${fx.text('mdp', 'Votre mot de passe', { type: 'password', req: 1 })}` }); });
F.coltransm = ecrit('transition.cab', f => {
  const c = leCol(fval(f, 'id')); if (!c) return closeModal();
  if (!fval(f, 'mdp')) return fiRefuse('Saisissez votre mot de passe.');
  if (c.mdpId || !c.email || !c.last) return fiRefuse('Ce collaborateur doit avoir choisi son propre mot de passe et renseigné lui-même son adresse.');
  etatCab().transm = { col: c.id, at: stamp() };
  audit('cab', 'Accès', 'Transmission de la propriété demandée', { objet: c.n });
  closeModal(); render(); fiNotify('Un lien a été envoyé à l’adresse de ce collaborateur : la propriété ne passera que quand il l’aura suivi.');
});
A.coltrenv = affichage(ds => fiConfirm({ f: 'coltrenv', h: 'Renvoyer le lien de transmission', icon: 'h-send', hid: { id: ds.id }, body: '<p class="fi-desc">Un nouveau lien, valable 24 heures, part à son adresse ; le précédent ne sert plus.</p>' }));
F.coltrenv = ecrit('transition.cab', () => { const T = etatCab().transm; if (T) T.at = stamp(); closeModal(); render(); fiNotify('Un nouveau lien a été envoyé à l’adresse de ce collaborateur.'); });
A.coltrann = affichage(ds => fiConfirm({ f: 'coltrann', h: 'Annuler la transmission', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: ds.id }, body: '<p class="fi-desc">Le lien envoyé ne sert plus ; rien n’a changé dans le cabinet.</p>' }));
F.coltrann = ecrit('transition.cab', f => { const c = leCol(fval(f, 'id')); etatCab().transm = null; audit('cab', 'Accès', 'Transmission de la propriété annulée', { objet: c ? c.n : '' }); closeModal(); render(); fiNotify('La transmission de la propriété est annulée.'); });

/* ------------------------------------------------------------------ Invitations et demandes (InvitationsEtDemandes) */
const invitationsVisibles = () => etatCab().inv.filter(i => i.etat === 'Ouverte' || (i.fin && i.fin >= addDays(TODAY, i.etat === 'Refusée' ? -7 : -2))).sort((a, b) => b.at.localeCompare(a.at));
const demandesEnvoyeesCab = () => etatCab().dem.filter(x => x.etat === 'En cours' || (x.fin && x.fin >= addDays(TODAY, -7))).sort((a, b) => b.at.localeCompare(a.at));
function demandesRecues() {
  const L = etatCab().recues.filter(x => x.st === 'envoyee' && x.exp >= TODAY).map(x => Object.assign({ src: 'cab' }, x));
  for (const [d, arr] of Object.entries(S.demCab || {})) for (const x of arr) if (x.cid === 'cabex' && x.st === 'envoyee' && addDays(x.at, 7) >= TODAY) L.push({ id: x.id, d, at: x.at, exp: addDays(x.at, 7), src: 'soc' });
  return L.filter(x => DOS[x.d] && !(S.L[x.d] && S.L[x.d].st === 'liee')).sort((a, b) => b.at.localeCompare(a.at));
}
function pgInvitations() {
  const inv = invitationsVisibles(), env = demandesEnvoyeesCab(), rec = demandesRecues();
  let h = fiSec(`${hi('send', 24)} Invitations`, inv.length ? inv.map(i => `<div class="pg-ligne" data-invitation="${i.id}"><div><p class="pg-b">SIREN ${esc(i.siren)} · ${esc(i.email)}</p><p class="pg-gris">Envoyée le ${fd(i.at)} par ${esc(i.par)} · expire le ${fd(i.exp)} · ${esc(i.etat)}</p></div>${i.etat === 'Ouverte' ? fiBtn('Retirer', 'cabinvret', { id: i.id }, { sz: 'sm', c: 'danger' }) : ''}</div>`).join('') : '<p>Aucune invitation.</p>',
    { d: 'Les entreprises pas encore inscrites que votre cabinet a invitées. Une invitation close disparaît 48 heures après sa fin, une invitation refusée 7 jours après.' });
  h += fiSec(`${hi('arrowr', 24)} Demandes de rattachement envoyées`, env.length ? env.map(x => `<div class="pg-ligne" data-demande-envoyee="${x.id}"><div><p class="pg-b">SIREN ${esc(x.siren)}</p><p class="pg-gris">Envoyée le ${fd(x.at)} · ${x.etat === 'En cours' ? 'expire le ' + fd(x.exp) + ' · En cours' : esc(x.etat) + ' le ' + fd(x.fin)}</p></div>${x.etat === 'En cours' ? fiBtn('Retirer', 'cabdemret', { id: x.id }, { sz: 'sm', c: 'danger' }) : ''}</div>`).join('') : '<p>Aucune demande.</p>',
    { d: 'Les SIREN déjà inscrits que votre cabinet a invités : leur propriétaire répond dans son espace. Vous n’en voyez que le SIREN saisi tant que le lien n’est pas actif. Une demande refusée, retirée ou expirée reste ici 7 jours, le temps pendant lequel ce SIREN ne peut pas recevoir de nouvelle demande.' });
  h += fiSec(`${hi('reply', 24)} Demandes reçues des clients`, rec.length ? rec.map(x => `<div class="pg-ligne" data-demande-recue="${x.id}"><div><p class="pg-b">${esc(rsClient(x.d))} · SIREN ${esc(sirenClient(x.d))}${villeClient(x.d) ? ' · ' + esc(villeClient(x.d)) : ''}</p><p class="pg-gris">Reçue le ${fd(x.at)} · expire le ${fd(x.exp)}</p></div><div class="pg-btns">${fiBtn('Accepter', 'cabacc', { id: x.id }, { sz: 'sm', c: 'success' })}${fiBtn('Refuser', 'cabref', { id: x.id }, { sz: 'sm', c: 'danger' })}</div></div>`).join('') : '<p>Aucune demande reçue.</p>',
    { d: 'Les entreprises qui ont désigné votre cabinet. Une demande sans réponse expire après 7 jours.' });
  return fiPage('Invitations et demandes', h, { acts: fiBtn('Inviter un client', 'cabinviter', {}, { icon: 'send' }) });
}
A.cabinviter = affichage(() => fiModal({ f: 'cabinviter', h: 'Inviter un client', submit: 'Envoyer', body: `<p class="fi-desc">Un SIREN libre reçoit une invitation à créer son espace, valable 7 jours ; un SIREN déjà inscrit, une demande de rattachement, que son propriétaire voit aussi dans son espace. Dans les deux cas, l’e-mail part à l’adresse que vous saisissez et nomme votre cabinet.</p>${fx.text('siren', 'SIREN du client', { req: 1, max: 9, mode: 'numeric' })}${fx.text('email', 'Adresse e-mail à laquelle part le lien', { type: 'email', req: 1, max: 255 })}${fx.text('mdp', 'Votre mot de passe', { type: 'password', req: 1 })}` }));
F.cabinviter = ecrit('transition.cab', f => {
  const siren = fval(f, 'siren').replace(/\s/g, ''), email = fval(f, 'email'), C = etatCab();
  if (!/^\d{9}$/.test(siren)) return fiRefuse('Le SIREN du client doit compter 9 chiffres.');
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return fiRefuse('Saisissez une adresse e-mail valide.');
  if (!fval(f, 'mdp')) return fiRefuse('Saisissez votre mot de passe.');
  const d = [...DLIST, ...NLIST()].find(k => DOS[k] && sirenClient(k) === siren);
  let msg;
  if (d && S.L[d] && S.L[d].st === 'liee') msg = 'Cette entreprise est déjà votre cliente.';
  else if (C.inv.some(i => i.siren === siren && i.etat === 'Ouverte')) msg = `Une invitation est déjà ouverte pour ce SIREN à ${email} : elle n’est pas renvoyée.`;
  else if (C.dem.some(x => x.siren === siren && x.etat === 'En cours')) msg = 'Une demande de rattachement est déjà en cours pour ce SIREN : son propriétaire la voit dans son espace.';
  else if (d) { C.dem.push({ id: uid('de'), siren, d, at: TODAY, exp: addDays(TODAY, 7), etat: 'En cours' }); audit('cab', 'Accès', 'Rattachement à un cabinet demandé', { objet: 'SIREN ' + siren }); msg = 'Cette entreprise est déjà inscrite sur PILIQI : une demande de rattachement est envoyée à cette adresse, et son propriétaire la voit dans son espace.'; }
  else { C.inv.push({ id: uid('iv'), siren, email, at: TODAY, par: qui().n, exp: addDays(TODAY, 7), etat: 'Ouverte' }); audit('cab', 'Accès', 'Invitation d’un client envoyée', { objet: 'SIREN ' + siren }); msg = `Invitation envoyée à ${email}.`; }
  closeModal(); render(); fiNotify(esc(msg));
});
A.cabinvret = affichage(ds => fiConfirm({ f: 'cabinvret', h: 'Retirer', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: ds.id }, body: '<p class="fi-desc">Le lien envoyé ne sert plus.</p>' }));
F.cabinvret = ecrit('transition.cab', f => { const i = etatCab().inv.find(x => x.id === fval(f, 'id')); if (i && i.etat === 'Ouverte') { i.etat = 'Retirée'; i.fin = TODAY; audit('cab', 'Accès', 'Invitation d’un client retirée', { objet: 'SIREN ' + i.siren }); } closeModal(); render(); fiNotify('L’invitation est retirée.'); });
A.cabdemret = affichage(ds => fiConfirm({ f: 'cabdemret', h: 'Retirer', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: ds.id }, body: '<p class="fi-desc">Le lien de l’e-mail ne sert plus.</p>' }));
F.cabdemret = ecrit('transition.cab', f => { const x = etatCab().dem.find(y => y.id === fval(f, 'id')); if (x && x.etat === 'En cours') { x.etat = 'Retirée'; x.fin = TODAY; audit('cab', 'Accès', 'Demande de rattachement retirée', { objet: 'SIREN ' + x.siren }); } closeModal(); render(); fiNotify('La demande est retirée.'); });
const laDemandeRecue = id => demandesRecues().find(x => x.id === id);
A.cabacc = affichage(ds => fiConfirm({ f: 'cabacc', h: 'Accepter', icon: 'h-check', ic: 'success', sc: 'success', hid: { id: ds.id }, body: '<p class="fi-desc">Ce client devient votre client, avec les autorisations de consultation par défaut, qu’il réglera ensuite. Vous le confierez à vos collaborateurs.</p>' }));
function repondreALaDemande(x, st) {
  if (x.src === 'cab') { const y = etatCab().recues.find(z => z.id === x.id); if (y) y.st = st; }
  else { const y = ((S.demCab || {})[x.d] || []).find(z => z.id === x.id); if (y) y.st = st; }
}
F.cabacc = ecrit('transition.l', f => {
  const x = laDemandeRecue(fval(f, 'id')); if (!x) { closeModal(); return fiRefuse('Cette demande n’attend plus de réponse.'); }
  const d = x.d;
  repondreALaDemande(x, 'acceptee');
  S.L[d] = Object.assign({}, S.L[d] || {}, { st: 'liee', since: TODAY, sh: (S.L[d] && S.L[d].sh && Object.keys(S.L[d].sh).length) ? S.L[d].sh : { fact: 1, pieces: 1, banque: 0, paie: 0, jur: 1 }, orig: 'desig', par: nomDuProprietaire(d), rep: qui().n });
  delete S.L[d].fin;
  audit('cab', 'Accès', 'Lien avec un cabinet actif', { objet: rsClient(d) });
  audit(d, 'Accès', 'Lien avec un cabinet actif', { objet: 'Lien avec un cabinet ou déclaration de l’expert-comptable', by: AUTEUR_CAB(), orig: 'autre_societe' });
  notify('soc:' + d, NOM_CABINET + ' a accepté votre demande : votre cabinet est lié.', { v: 's', t: 'cab' });
  closeModal(); render(); fiNotify('Le lien est actif.');
});
A.cabref = affichage(ds => fiConfirm({ f: 'cabref', h: 'Refuser', icon: 'h-x', ic: 'danger', sc: 'danger', hid: { id: ds.id }, body: '<p class="fi-desc">Voulez-vous vraiment faire cela ?</p>' }));
F.cabref = ecrit('transition.cab', f => {
  const x = laDemandeRecue(fval(f, 'id'));
  if (x) { repondreALaDemande(x, 'refusee'); audit('cab', 'Accès', 'Rattachement à un cabinet refusé', { objet: rsClient(x.d) }); notify('soc:' + x.d, NOM_CABINET + ' a refusé votre demande de lien.', { v: 's', t: 'cab' }); }
  closeModal(); render(); fiNotify('La demande est refusée.');
});

/* ------------------------------------------------------------------ Télécharger les documents (TelechargerLesDocuments du cabinet : un client, puis ses établissements) */
function clientsTelechargeables() { return liensOuverts().filter(d => autorisationsCab(d).dl.length && etablissementsOuverts(d).length).sort((a, b) => rsClient(a).localeCompare(rsClient(b))); }
function pgTelechargerCab() {
  const L = clientsTelechargeables();
  let d = clientOuvert();
  if (!L.includes(d)) { d = L[0]; ouvrirLeClient(d); }
  const choix = fiSec('', `<div class="pg-row pg-client-dl"><label for="client-des-documents" class="pg-b">Client</label><span class="fi-in"><select id="client-des-documents" data-c="cabdlcli">${L.map(x => `<option value="${x}"${x === d ? ' selected' : ''}>${esc(rsClient(x))} (${esc(sirenClient(x))})</option>`).join('')}</select></span></div>`);
  return pgTelecharger(d).replace('<div class="fi-stack">', '<div class="fi-stack">' + choix);
}
CH.cabdlcli = affichage(el => { ouvrirLeClient(el.value); render(); });
/* le téléchargement d'un compte du cabinet s'inscrit au journal du client, par l'autre société, et sa notification ramène à cette page */
const dlgoAvantCab = A.dlgo;
A.dlgo = ecrit('transition.aud', (ds, el) => {
  if (!estCab()) return dlgoAvantCab(ds, el);
  const d = qui().d, n0 = ((S.aud || {})[d] || []).length, t0 = S.nt.length;
  dlgoAvantCab(ds, el);
  if (((S.aud || {})[d] || []).length > n0) Object.assign(S.aud[d][0], { by: AUTEUR_CAB(), orig: 'autre_societe' });
  if (S.nt.length > t0) S.nt[0].r = routeBrute().v === 'm' ? { v: 'm', g: routeBrute().g, t: 'dl' } : { v: 'c', t: 'dl' };
  save();
});

/* ------------------------------------------------------------------ Journal d'audit du cabinet (JournalAuditDuCabinetResource, sans colonne Établissement) */
function auditDeDepartCab() {
  const A0 = [
    ['2027-12-01T10:20', 'Accès', 'Collaborateur du cabinet créé', 'Claire D.', 'membre', 'L. Garnier'],
    ['2027-11-30T18:12', 'Accès', 'Rattachement à un cabinet refusé', 'SIREN 402118539', 'client', 'SIREN 402118539'],
    ['2027-11-30T11:05', 'Accès', 'Rattachement à un cabinet demandé', 'Claire D.', 'membre', 'SIREN 531902774'],
    ['2027-11-29T09:31', 'Accès', 'Invitation d’un client envoyée', 'Claire D.', 'membre', 'SIREN 498127653'],
    ['2027-11-27T16:02', 'Accès', 'Invitation du cabinet refusée', 'SIREN 527340918', 'client', 'SIREN 527340918'],
    ['2027-11-20T10:14', 'Accès', 'Rattachement à un cabinet demandé', 'Claire D.', 'membre', 'SIREN 402118539'],
    ['2027-11-18T15:40', 'Accès', 'Invitation d’un client envoyée', 'Claire D.', 'membre', 'SIREN 527340918'],
    ['2027-09-30T17:15', 'Accès', 'Compte retiré de la société', 'Claire D.', 'membre', 'R. Blanc'],
    ...['0427', '0512', '0633', '0641', '0655', '0702'].map(d => { const O = origineDuLien(d), since = ({ '0427': '2027-01-11', '0512': '2027-03-15', '0633': '2027-01-08', '0641': '2027-01-05', '0655': '2027-02-01', '0702': '2027-01-04' })[d]; return [since + 'T09:40', 'Accès', 'Lien avec un cabinet actif', O.orig === 'desig' ? (O.par || 'Le client') + ' (' + rsClient(d) + ')' : 'Claire D.', O.orig === 'desig' ? 'client' : 'membre', rsClient(d)]; }),
    ...['Paul R.', 'Inès B.', 'Sarah V.', 'Marc L.'].map((n, i) => ['2027-01-04T11:0' + i, 'Accès', 'Clients confiés à un collaborateur modifiés', 'Claire D.', 'membre', n]),
    ...['Paul R.', 'Inès B.', 'Sarah V.', 'Marc L.', 'R. Blanc'].map((n, i) => ['2027-01-04T10:3' + i, 'Accès', 'Collaborateur du cabinet créé', 'Claire D.', 'membre', n]),
    ['2026-12-15T10:02', 'Vérification', 'Inscription à l’Ordre vérifiée', 'Le système', 'systeme', null],
    ['2026-12-15T09:58', 'Vérification', 'Code d’activité du cabinet contrôlé', 'L’éditeur', 'editeur', null],
    ['2026-12-14T08:47', 'Vérification', 'Société validée', 'Claire D.', 'membre', null],
  ];
  return A0.filter(x => x[0] <= stamp()).map(([at, cat, action, by, orig, objet], i) => ({ id: 'c0' + i, at, cat, action, portee: 'societe', by, orig, objet }));
}
/* Les mots du journal d'audit du cabinet (espace cabinet, module 13) ; celui de la société est lu dans la base (app-m1.js). */
const ORIGINES_AUDIT = { membre: 'Une personne', editeur: 'L’éditeur', systeme: 'Le système', autre_societe: 'L’autre société', client: 'Un client, par son lien' };
const CAT_AUDIT = { 'Opérations': 'info', 'Accès': 'warning', 'Vérification': 'success' };
const valeursLisibles = o => o && Object.keys(o).length ? `<dl class="pg-vals">${Object.entries(o).map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(typeof v === 'object' ? JSON.stringify(v) : String(v))}</dd>`).join('')}</dl>` : '<span class="ph">Aucune</span>';
function entreesAuditCab() { return (((S.aud || {}).cab) || []).concat(auditDeDepartCab()).sort((a, b) => b.at.localeCompare(a.at)).map((x, i, all) => Object.assign({ seq: all.length - i }, x)); }
function pgAuditCab() {
  S.audf = S.audf || {}; const f = S.audf.cab || {}, rows = entreesAuditCab().filter(x => (!f.cat || x.cat === f.cat) && (!f.orig || x.orig === f.orig));
  const filtres = `<div class="pg-filtres pg-mb"><label><span>Catégorie</span><span class="fi-in"><select data-c="cabaudc"><option value="">Toutes</option>${Object.keys(CAT_AUDIT).map(k => `<option${f.cat === k ? ' selected' : ''}>${k}</option>`).join('')}</select></span></label><label><span>Origine</span><span class="fi-in"><select data-c="cabaudo"><option value="">Toutes</option>${Object.entries(ORIGINES_AUDIT).map(([k, l]) => `<option value="${k}"${f.orig === k ? ' selected' : ''}>${esc(l)}</option>`).join('')}</select></span></label></div>`;
  return fiPage('Journal d’audit', filtres + fiTable({ id: 'journal-audit-cabinet', search: 1, per: 25, rows, cols: [{ h: 'Date (heure de Paris)', k: x => fd(x.at) + ' ' + x.at.slice(11, 16) }, { h: 'Catégorie', k: x => fiBadge(x.cat, CAT_AUDIT[x.cat]) }, { h: 'Action', k: x => esc(x.action), s: x => x.action + ' ' + (x.objet || '') }, { h: 'Auteur', k: x => esc(x.by), s: x => x.by }],
    ra: x => fiLink('Afficher', 'go', { r: RC('audit', { x: x.id }) }, { icon: 'eye' }), empty: 'Aucune entrée', eicon: 'clipboard' }));
}
CH.cabaudc = affichage(el => { S.audf = S.audf || {}; S.audf.cab = Object.assign(S.audf.cab || {}, { cat: el.value }); render(); });
CH.cabaudo = affichage(el => { S.audf = S.audf || {}; S.audf.cab = Object.assign(S.audf.cab || {}, { orig: el.value }); render(); });
function pgAuditCabView(r) {
  const x = entreesAuditCab().find(y => y.id === r.x);
  if (!x) return fiPage('Entrée du journal d’audit', fiSec('', '<p>Cette entrée n’existe pas.</p>'));
  const emp = Array.from({ length: 64 }, (_, i) => '0123456789abcdef'[tirage(x.id + x.at + i, 0, 15)]).join('');
  const h = fiSec('Entrée', fiIl([['Date (heure de Paris)', fd(x.at) + ' ' + x.at.slice(11, 16)], ['Catégorie', fiBadge(x.cat, CAT_AUDIT[x.cat])], ['Action', esc(x.action)], ['Auteur', esc(x.by)], ['Origine', esc(ORIGINES_AUDIT[x.orig] || x.orig)], ['Objet', x.objet ? esc(x.objet) : null, 'Aucun']], 2))
    + (x.avant || x.apres ? fiSec('Valeurs', fiIl([['Avant', valeursLisibles(x.avant)], ['Après', valeursLisibles(x.apres)]], 2)) : '')
    + fiSec('Trace technique', fiIl([['Adresse IP', x.orig === 'membre' ? '203.0.113.' + tirage(x.id, 2, 250) : null, 'Aucune (traitement automatique, procédure de l’éditeur, ou trace effacée)'], ['Navigateur', x.orig === 'membre' ? 'Firefox 147 · Windows' : null, 'Aucun (traitement automatique, procédure de l’éditeur, ou trace effacée)']], 2), { d: 'Hors de l’empreinte de l’entrée, effacée 12 mois après elle.' })
    + fiSec('Chaîne et conservation', fiIl([['Place dans sa chaîne', String(x.seq)], ['Conservée jusqu’au', fd(addDays(x.at.slice(0, 10), 6 * 365 + 1))], ['Empreinte', `<code class="pg-code">${emp}</code>`]], 2));
  return fiPage('Entrée du journal d’audit', h, { bc: [['Journal d’audit', { v: 'c', t: 'audit' }], ['Afficher', null]] });
}

/* ------------------------------------------------------------------ l’établissement d'un client, ouvert par le cabinet (panneau des établissements, autorisations du lien) */
const droitsEtabAvantCab = droitsEtab;
droitsEtab = function (d, g) {
  if (!estCab()) return droitsEtabAvantCab(d, g);
  const A_ = autorisationsCab(d), c = k => A_.cons.includes(k);
  const voir = { clients: c('Clients : voir'), fournisseurs: c('Fournisseurs : voir'), produits: c('Produits : voir'), services: c('Services : voir'), devis: c('Devis : voir'), factures: c('Factures : voir toutes celles de l’établissement'), paiements: c('Paiements : voir'), avoirs: c('Avoirs : voir'),
    clotures: c('Clôtures de caisse : voir toutes celles de l’établissement'), achats: c('Factures d’achat : voir'), avf: c('Avoirs fournisseur : voir'), registre: c('Caisse sécurisée : consulter le registre et exporter le journal des événements') };
  return { cab: true, voir, prop: false, admin: false, resp: false, vend: false, nom: qui().n, vente: false, toutes: true, remise: false, contre: false, achats: A_.achats.length > 0, valideAchats: A_.achats.includes('Factures d’achat : valider'),
    params: false, equipe: false, equipeVoit: false, nommer: false, redonne: false, graph: false, dl: A_.dl.length > 0, charges: false, cloture: false, preuves: false, archive: false, ecritClients: false };
};
const libelleDuRoleDansLeEtablissementAvantCab = libelleDuRoleDansLeEtablissement;
libelleDuRoleDansLeEtablissement = function (d, g, D) { return D && D.cab ? libelleDuRoleCab() : libelleDuRoleDansLeEtablissementAvantCab(d, g, D); };
const sideEtabAvantCab = sideEtab;
sideEtab = function (r) {
  if (!estCab()) return sideEtabAvantCab(r);
  const d = clientOuvert(), g = r.g;
  let h = fiNav('Espace du cabinet', 'briefcase', { v: 'c', t: 'clients', x: d || '' }, r);
  if (!d || !DOS[d] || !lienOuvert(d) || !etablissementsOuverts(d).some(m => m[0] === g)) return h;
  const D = droitsEtab(d, g), V = D.voir, f = etabFiche(d, g), nav = (lab, icon, t) => fiNav(lab, icon, { v: 'm', g, t }, r);
  h += `<button class="fi-ten" data-a="${etablissementsOuverts(d).length > 1 ? 'umenu' : 'go'}" data-r="${esc(RM('dash'))}"><span class="tav">${esc(g.slice(0, 2))}</span><span style="min-width:0"><b>${esc(f.nom)}</b><small>${esc(rsClient(d))} · ${esc(g)}</small></span></button>`;
  h += nav('Tableau de bord', 'home', 'dash');
  const ventes = (V.clients ? nav('Clients', 'users', 'clients') : '') + (V.devis ? nav('Devis', 'doc', 'devis') : '') + (V.factures ? nav('Factures', 'euro', 'factures') : '') + (V.avoirs ? nav('Avoirs', 'refund', 'avoirs') : '') + (V.paiements ? nav('Paiements', 'banknotes', 'paiements') : '')
    + (V.clotures ? nav('Les caisses', 'banknotes', 'releves') + nav('Clôtures de caisse', 'calc', 'clotures') : '') + (V.factures ? nav('E-reporting', 'send', 'ereporting') : '') + (V.registre ? nav('Caisse sécurisée', 'shield', 'registre') : '') + (D.dl ? nav('Télécharger les documents', 'download', 'dl') : '');
  if (ventes) h += `<div class="ng">Ventes</div>` + ventes;
  const cat = (V.produits ? nav('Produits', 'cube', 'produits') : '') + (V.services ? nav('Services', 'wrench', 'services') : '');
  if (cat) h += `<div class="ng">Catalogue</div>` + cat;
  const ach = (V.fournisseurs ? nav('Fournisseurs', 'truck', 'fournisseurs') : '') + (V.achats ? nav('Factures d’achat', 'doc', 'achats') : '') + (V.avf ? nav('Avoirs fournisseur', 'refund', 'avf') : '') + (V.produits && V.achats ? nav('Inventaire d’ouverture', 'clipboard', 'inventaire') : '');
  if (ach) h += `<div class="ng">Achats</div>` + ach;
  return h;
};
const viewEtabAvantCab = viewEtab;
viewEtab = function (r) {
  if (!estCab()) return viewEtabAvantCab(r);
  const d = clientOuvert(), g = r.g;
  if (!d || !DOS[d] || !lienOuvert(d) || !etablissementsOuverts(d).some(m => m[0] === g)) return fiPage('Accès refusé', fiSec('', '<p>Cet établissement n’est pas ouvert à votre compte.</p>'));
  const D = droitsEtab(d, g), V = D.voir, M = etabData(d, g), f = etabFiche(d, g), non = () => fi403();
  const ecritAchat = D.achats && ['achats', 'fournisseurs', 'avf', 'inventaire', 'produits'].includes(r.t);
  if ((r.x === 'new' || r.e) && !ecritAchat) return non();
  const P = {
    dash: () => pgEtabDash(d, g, D, M), clients: () => V.clients ? (r.x ? pgClient(d, g, D, M, r) : pgClients(d, g, D, M, r)) : non(),
    devis: () => V.devis ? (r.x ? pgDevisFiche(d, g, D, M, r) : pgDevisListe(d, g, D, M, r)) : non(), factures: () => V.factures ? (r.x ? pgFacture(d, g, D, M, r) : pgFactures(d, g, D, M, r)) : non(),
    ventes: () => V.factures ? pgFactures(d, g, D, M, Object.assign({ f: 'encaisser' }, r)) : non(), avoirs: () => V.avoirs ? (r.x ? pgAvoir(d, g, D, M, r) : pgAvoirs(d, g, D, M, r)) : non(),
    paiements: () => V.paiements ? (r.x ? pgPaiement(d, g, D, M, r) : pgPaiements(d, g, D, M, r)) : non(), releves: () => V.clotures ? pgReleves(d, g, D, M, r) : non(),
    clotures: () => V.clotures ? (r.x ? pgCloture(d, g, D, M, r) : pgClotures(d, g, D, M, r)) : non(), ereporting: () => V.factures ? (r.x ? pgEreport(d, g, D, M, r) : pgEreports(d, g, D, M, r)) : non(),
    registre: () => V.registre ? (r.x ? pgEnreg(d, g, D, M, r) : pgRegistre(d, g, D, M, r)) : non(), dl: () => D.dl ? pgTelecharger(d, r, 'etab') : non(),
    produits: () => V.produits ? (r.x ? pgProduit(d, g, D, M, r) : pgProduits(d, g, D, M, r)) : non(), services: () => V.services ? (r.x ? pgService(d, g, D, M, r) : pgServices(d, g, D, M, r)) : non(),
    fournisseurs: () => V.fournisseurs ? (r.x ? pgFournisseur(d, g, D, M, r) : pgFournisseurs(d, g, D, M, r)) : non(), achats: () => V.achats ? (r.x ? pgAchat(d, g, D, M, r) : pgAchats(d, g, D, M, r)) : non(),
    avf: () => V.avf ? (r.x ? pgAvf(d, g, D, M, r) : pgAvfs(d, g, D, M, r)) : non(), inventaire: () => V.produits && V.achats ? (r.x ? pgInventaire(d, g, D, M, r) : pgInventaires(d, g, D, M, r)) : non(),
  };
  const ro = f.ferme || f.cede ? `<div class="fi-banner warning">${hi('lock', 20)}<div><b>Cet établissement est ${f.cede ? 'cédé' : 'fermé'} : il est en lecture seule.</b> La consultation et les téléchargements restent possibles ; plus aucune vente ni aucun e-mail aux clients.</div></div>` : '';
  return ro + nettoyerPourLeCabinet((P[r.t] || P.dash)(), D);
};
/* le menu du compte, dans un établissement ouvert par le cabinet : le retour à l'espace du cabinet */
const umenuAvantCab = A.umenu;
A.umenu = affichage((ds, el) => {
  umenuAvantCab(ds, el);
  if (!cabConsulteUnEtablissement()) return;
  const box = document.querySelector('#pop .fi-ddl');
  if (box) box.insertAdjacentHTML('afterbegin', `<button data-a="go" data-r="${esc(RC('clients', { x: clientOuvert() }))}">${hi('briefcase', 20)}Espace du cabinet</button><div class="sep"></div>`);
});

/* ce que le cabinet peut faire dans un établissement : consulter ; écrire seulement les achats que le client lui accorde */
const GESTES_CAB = {
  A: new Set(['go', 'umenu', 'umout', 'theme', 'who', 'notifs', 'ntall', 'ntgo', 'palette', 'palrun', 'nav', 'navclose', 'mclose', 'mclose-bg', 'as', 'reset', 'resetok', 'introok', 'fifilt', 'pdf', 'clvies', 'grmvoir', 'regverif', 'tour', 'tourclose', 'tourgo', 'cabetab', 'lxt', 'lxf', 'lxtri', 'lxpage', 'lxvide', 'lxcols', 'bulle', 'lpbon', 'lpbonvoir', 'lpbonprint', 'lpph', 'lpfac', 'lpfiche', 'lpficheimp', 'lpbonimp', 'lpdeclvoir', 'lpdeclimp', 'lppres', 'lppresimp', 'lpprespdf', 'lpfilt', 'dbfilt']),
  F: new Set(['regverif', 'resetok']),
  CH: new Set(['whosel', 'pal', 'mfilt', 'mfiltc', 'regf', 'relj', 'theme', 'lxs', 'lxper', 'lxcol', 'lppresdt', 'grmtype']),
  I: new Set(['fisearch', 'pal', 'lxq', 'lpq']),
};
const GESTES_DL = { A: ['dlracc', 'dlpage', 'dltout', 'dlrien', 'dlgo', 'dlfich'], CH: ['dldu', 'dlau', 'dltype', 'dletab', 'dlsel', 'dlfmt', 'dlorig', 'dlpm', 'dlchst', 'dlsoc'] };
const GESTES_ACHATS = { A: ['achann', 'achpiece', 'achsupp', 'achx', 'avfnew', 'foarch', 'invnew'], F: ['achnew', 'achpiece', 'achsupp', 'avfnew', 'foarch', 'fosave', 'prsave'], CH: ['achadd', 'achf', 'achp', 'achq'] };
function gesteDuCabinetPermis(type, k, D) {
  if (GESTES_CAB[type] && GESTES_CAB[type].has(k)) return true;
  if (!D) { const d = clientOuvert(), g = routeBrute().g; D = d && g && DOS[d] ? droitsEtab(d, g) : null; }
  if (!D) return false;
  if (D.voir.registre && k === 'regexp') return true;
  if (D.dl && (GESTES_DL[type] || []).includes(k)) return true;
  if (D.achats && (GESTES_ACHATS[type] || []).includes(k)) return true;
  if (D.valideAchats && k === 'achval') return true;
  return false;
}
function nettoyerPourLeCabinet(html, D) {
  const t = document.createElement('template'); t.innerHTML = html;
  const C = t.content;
  C.querySelectorAll('[data-a]').forEach(el => {
    const k = el.dataset.a;
    if (k === 'go') { let r; try { r = JSON.parse(el.dataset.r); } catch (e) { return; } if (r.v === 'm' && (r.x === 'new' || r.e) && !(D.achats && ['achats', 'fournisseurs', 'avf', 'inventaire', 'produits'].includes(r.t))) el.remove(); return; }
    if (!gesteDuCabinetPermis('A', k, D)) el.remove();
  });
  C.querySelectorAll('form[data-f]').forEach(fm => {
    if (gesteDuCabinetPermis('F', fm.dataset.f, D)) return;
    fm.querySelectorAll('input,select,textarea').forEach(x => { x.disabled = true; });
    fm.querySelectorAll('button[type=submit]').forEach(b => b.remove());
    if (fm.id) C.querySelectorAll(`button[type=submit][form="${fm.id}"]`).forEach(b => b.remove());
  });
  C.querySelectorAll('[data-c]').forEach(el => { if (!gesteDuCabinetPermis('CH', el.dataset.c, D)) el.disabled = true; });
  return t.innerHTML;
}
/* filet de sécurité : un geste hors des autorisations est refusé, même s'il atteint la page */
const REFUS_DU_CABINET = 'Votre cabinet consulte cet établissement : ce geste n’est pas dans les autorisations que ce client lui accorde.';
for (const [O, type] of [[A, 'A'], [F, 'F'], [CH, 'CH'], [I, 'I']]) for (const k of Object.keys(O)) {
  const fn = O[k];
  O[k] = reprendreLaMarque(fn, function (...a) { if (cabConsulteUnEtablissement() && !gesteDuCabinetPermis(type, k)) { closeModal(); return fiRefuse(REFUS_DU_CABINET, 'warning'); } return fn(...a); });
}
